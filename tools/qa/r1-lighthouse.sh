#!/bin/bash
# usage: lh.sh <outdir> <path>...  — mobile + desktop Lighthouse on the live preview (port 4321), prints scores
export PATH=/tmp/opencode/node-v24.23.0-linux-x64/bin:$PATH CHROME_PATH=/usr/bin/google-chrome
out=$1; shift; mkdir -p $out
for p in "$@"; do s=$(echo "$p" | tr -c 'a-z0-9\n' '-' | sed 's/^-*//;s/-*$//'); s=${s:-home}
  for mode in mobile desktop; do f=""; [ $mode = desktop ] && f="--preset=desktop"
    npx -y lighthouse@12 "http://127.0.0.1:4321$p" $f --chrome-flags="--headless=new --no-sandbox" --output json --output-path "$out/$s-$mode.json" --quiet >/dev/null 2>&1
    python3 -c "
import json,sys;d=json.load(open('$out/$s-$mode.json'));c=d['categories'];a=d['audits']
print('$p','$mode',*[round(c[k]['score']*100) for k in ['performance','accessibility','best-practices','seo']],'LCP',a['largest-contentful-paint']['displayValue'],'CLS',a['cumulative-layout-shift']['displayValue'])"
  done; done
