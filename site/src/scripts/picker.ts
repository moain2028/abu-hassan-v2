// Luxury in-page picker (from Tayf r9.1, re-skinned in Keif navy/gold): every <select> inside a form.order becomes a
// gold-rimmed button that opens ONE small shared popup (navy glass, scrollable list, search when long, 3-column grid
// for cities). The native <select> stays in the DOM (visually hidden) so FormData, the WhatsApp message and no-JS users
// keep working.
const forms = document.querySelectorAll<HTMLFormElement>('form.order');
if (forms.length) {
  const dlg = document.createElement('dialog');
  dlg.className = 'opk';
  dlg.setAttribute('aria-labelledby', 'opk-t');
  dlg.innerHTML = `
    <div class="opk-in">
      <div class="opk-top"><b id="opk-t"></b><button type="button" class="opk-x" aria-label="إغلاق">✕</button></div>
      <input class="opk-q" type="search" placeholder="ابحث…" aria-label="بحث" hidden />
      <ul class="opk-list" role="listbox" aria-labelledby="opk-t"></ul>
      <button type="button" class="opk-done" hidden>تم</button>
    </div>`;
  document.body.append(dlg);
  const title = dlg.querySelector<HTMLElement>('#opk-t')!;
  const list = dlg.querySelector<HTMLUListElement>('.opk-list')!;
  const q = dlg.querySelector<HTMLInputElement>('.opk-q')!;
  let cur: { sel: HTMLSelectElement; btn: HTMLButtonElement } | null = null;
  const done = dlg.querySelector<HTMLButtonElement>('.opk-done')!;
  const valOf = (sel: HTMLSelectElement) => {
    if (!sel.multiple) return sel.options[sel.selectedIndex]?.text || '';
    const on = [...sel.selectedOptions].map((o) => o.text);
    return on.length === 0 ? 'اختر الخدمات' : on.length <= 2 ? on.join('، ') : `${on[0]} + ${on.length - 1}`;
  };

  const close = () => { dlg.classList.remove('on'); setTimeout(() => dlg.open && dlg.close(), 180); };
  dlg.querySelector('.opk-x')!.addEventListener('click', close);
  dlg.querySelector('.opk-done')!.addEventListener('click', close);
  dlg.addEventListener('click', (e) => { if (e.target === dlg) close(); });
  dlg.addEventListener('cancel', (e) => { e.preventDefault(); close(); });
  dlg.addEventListener('close', () => { document.documentElement.classList.remove('opk-open'); cur?.btn.focus({ preventScroll: true }); });

  // Escape inside the search box only clears it in some browsers — always close the popup
  dlg.addEventListener('keydown', (e) => { if (e.key === 'Escape') { e.preventDefault(); close(); } });
  // forgiving Arabic search: أ/إ/آ=ا · ة=ه · ى=ي · drop «ال» and the plural/feminine tails, so «عرس» finds «الأعراس»
  const norm = (t: string) => t.replace(/[\u064B-\u0652]/g, '').replace(/[أإآ]/g, 'ا').replace(/ة/g, 'ه').replace(/ى/g, 'ي')
    .split(/\s+/).map((w) => w.replace(/^(و?ال)/, '').replace(/(ات|ون|ين)$/, '')).join(' ');
  q.addEventListener('input', () => {
    const t = norm(q.value.trim());
    const loose = t.replace(/ا/g, '');
    list.querySelectorAll<HTMLLIElement>('li').forEach((li) => {
      const n = norm(li.textContent!);
      li.hidden = !!t && !n.includes(t) && !n.replace(/ا/g, '').includes(loose);
    });
  });

  const open = (sel: HTMLSelectElement, btn: HTMLButtonElement, label: string) => {
    cur = { sel, btn };
    title.textContent = label;
    list.innerHTML = '';
    [...sel.options].forEach((o, i) => {
      const li = document.createElement('li');
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'opk-opt'; b.textContent = o.text;
      b.setAttribute('role', 'option'); b.setAttribute('aria-selected', String(sel.multiple ? o.selected : i === sel.selectedIndex));
      b.addEventListener('click', () => {
        if (sel.multiple) {
          o.selected = !o.selected; b.setAttribute('aria-selected', String(o.selected));
          sel.dispatchEvent(new Event('change', { bubbles: true }));
          btn.querySelector('.opk-v')!.textContent = valOf(sel);
          return;
        }
        sel.selectedIndex = i; sel.dispatchEvent(new Event('change', { bubbles: true }));
        btn.querySelector('.opk-v')!.textContent = o.text;
        close();
      });
      li.append(b); list.append(li);
    });
    const long = sel.options.length > 16; // search only on the long occasions list
    q.hidden = !long; q.value = '';
    // The shared dialog switches back to the correct layout on every open.
    dlg.classList.toggle('grid', sel.dataset.pk === 'grid');
    dlg.classList.toggle('occasions', sel.dataset.pk === 'occasion');
    dlg.classList.toggle('multi', sel.multiple);
    done.hidden = !sel.multiple;
    dlg.showModal();
    document.documentElement.classList.add('opk-open');
    requestAnimationFrame(() => {
      dlg.classList.add('on');
      const on = list.querySelector<HTMLElement>('[aria-selected="true"]');
      if (on) { list.scrollTop = on.offsetTop - list.clientHeight / 2 + on.clientHeight / 2; on.focus({ preventScroll: true }); }
    });
  };

  forms.forEach((f) => f.querySelectorAll<HTMLSelectElement>('select').forEach((sel) => {
    const label = sel.closest('label')?.querySelector('span')?.textContent?.trim() || '';
    const btn = document.createElement('button');
    btn.type = 'button'; btn.className = 'opk-btn';
    btn.setAttribute('aria-haspopup', 'listbox');
    btn.innerHTML = `<span class="opk-v"></span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>`;
    btn.querySelector('.opk-v')!.textContent = valOf(sel);
    btn.setAttribute('aria-label', `${label}: اختيار`);
    sel.classList.add('opk-native'); sel.tabIndex = -1; sel.setAttribute('aria-hidden', 'true');
    sel.after(btn);
    btn.addEventListener('click', (e) => { e.preventDefault(); open(sel, btn, label); });
    // label clicks would focus the hidden select — route them to the picker
    sel.closest('label')?.addEventListener('click', (e) => { if (e.target !== btn && !btn.contains(e.target as Node)) { e.preventDefault(); btn.click(); } });
  }));
}
