// Stacked-alpha video compositor (technique: jakearchibald.com/2024/video-with-transparency).
// The MP4 holds premultiplied colour in the top half and the alpha mask in the bottom half; a WebGL shader
// recombines them into a transparent frame — works on iOS Safari, Android and desktop.
//
// Smoothness decisions (owner reported stutter):
//  • requestAnimationFrame loop, NOT requestVideoFrameCallback — rVFC only fires for frames the browser
//    composites for display; our <video> is a hidden 1×1 decoder, so rVFC callbacks arrive irregularly
//    (visible as stutter). The reference component uses rAF too. We upload a texture only when the decoded
//    frame actually changed (currentTime), so 60 Hz rAF costs nothing on idle frames.
//  • no CSS filter on the canvas (a drop-shadow on an animating canvas re-rasterises every frame);
//  • pauses off-screen, in background tabs, and when the GL context is lost (poster comes back);
//  • starts after the page load event, in idle time — the poster image remains the LCP element;
//  • honours prefers-reduced-motion and Save-Data (poster only).
//  • NEVER-STALL loading: the whole clip (≈210 KB) is fetched once into memory and played from a blob: URL, so playback
//    never waits on the network (no range requests, no re-buffering at the loop seam, works on any host/CDN). Playback
//    starts only after `canplaythrough`; until then the poster (identical first frame) is shown — the user never sees a
//    frozen frame. A watchdog nudges the decoder if the clock ever stops advancing while it should be playing.

const VS = `attribute vec2 p;varying vec2 v;void main(){v=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}`;
const FS = `precision mediump float;uniform sampler2D t;varying vec2 v;
void main(){vec3 c=texture2D(t,vec2(v.x,v.y*.5)).rgb;float a=texture2D(t,vec2(v.x,.5+v.y*.5)).r;gl_FragColor=vec4(c,a);}`;

function mount(root: HTMLElement) {
  const video = root.querySelector('video')!;
  const canvas = root.querySelector('canvas')!;
  const gl = canvas.getContext('webgl', { premultipliedAlpha: true, alpha: true, antialias: false, depth: false, stencil: false, powerPreference: 'low-power' });
  if (!gl) return;
  const sh = (type: number, src: string) => { const s = gl.createShader(type)!; gl.shaderSource(s, src); gl.compileShader(s); return s; };
  const prog = gl.createProgram()!;
  gl.attachShader(prog, sh(gl.VERTEX_SHADER, VS));
  gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, FS));
  gl.linkProgram(prog);
  gl.useProgram(prog);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
  const loc = gl.getAttribLocation(prog, 'p');
  gl.enableVertexAttribArray(loc);
  gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
  for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
  gl.viewport(0, 0, canvas.width, canvas.height);
  gl.clearColor(0, 0, 0, 0);

  let raf = 0, last = -1, visible = false, still = 0, ready = false, loading = false;
  const draw = (t: number) => {
    raf = requestAnimationFrame(draw);
    if (video.readyState < 2 || video.currentTime === last) {
      // watchdog: playing but the clock froze for >1.2 s → nudge the decoder (seek in place + play)
      if (!video.paused && video.readyState >= 2) { if (!still) still = t; else if (t - still > 1200) { still = 0; video.currentTime = video.currentTime; video.play().catch(() => {}); } }
      return;                                                         // nothing new decoded → no GPU work
    }
    still = 0;
    last = video.currentTime;
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, video);
    gl.clear(gl.COLOR_BUFFER_BIT);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    if (root.dataset.ready !== 'true') root.dataset.ready = 'true';
  };
  const play = () => video.play().then(() => { if (!raf) raf = requestAnimationFrame(draw); }).catch(() => { /* autoplay refused (iOS Low Power) → poster stays */ });
  const load = async () => {
    if (loading) return; loading = true;
    const url = video.dataset.src!;
    let src = url;
    try {                                              // whole file into memory → zero network stalls during playback
      const r = await fetch(url, { cache: 'force-cache' });
      if (r.ok) src = URL.createObjectURL(await r.blob());
    } catch { /* offline / blocked → stream it directly */ }
    const go = () => { ready = true; run(); };
    video.addEventListener('canplaythrough', go, { once: true });
    setTimeout(() => { if (!ready && video.readyState >= 3) go(); }, 4000);
    video.preload = 'auto'; video.src = src; video.load();
  };
  const run = () => {
    if (!visible || document.hidden) { video.pause(); cancelAnimationFrame(raf); raf = 0; return; }
    if (!ready) { load(); return; }
    play();
  };
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; run(); }, { rootMargin: '80px' }).observe(root);
  document.addEventListener('visibilitychange', run);
  canvas.addEventListener('webglcontextlost', (e) => { e.preventDefault(); cancelAnimationFrame(raf); raf = 0; root.dataset.ready = 'false'; video.pause(); });
}

const saveData = (navigator as Navigator & { connection?: { saveData?: boolean } }).connection?.saveData;
if (!matchMedia('(prefers-reduced-motion: reduce)').matches && !saveData && !(matchMedia('(pointer: coarse)').matches && navigator.hardwareConcurrency <= 4)) {
  const go = () => document.querySelectorAll<HTMLElement>('[data-alpha-video]').forEach(mount);
  const idle = () => ('requestIdleCallback' in window ? requestIdleCallback(go, { timeout: 1200 }) : setTimeout(go, 200));
  document.readyState === 'complete' ? idle() : addEventListener('load', idle, { once: true });
}
