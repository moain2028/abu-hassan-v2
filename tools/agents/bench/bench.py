#!/usr/bin/env python3
"""Model benchmark for this project's sub-agent tasks (vision / Saudi copy / SEO reasoning).
Records genspark_usage.credits, latency, tokens and the raw answer. Key comes from env, never printed.
Usage: python3 tools/agents/bench/bench.py <task> <model> [<model> ...]   → results/<task>.jsonl
"""
import base64, json, os, sys, time, urllib.request, concurrent.futures as cf
from pathlib import Path
HERE = Path(__file__).parent; OUT = HERE / 'results'; OUT.mkdir(exist_ok=True)
BASE = os.environ['OPENAI_BASE_URL']; KEY = os.environ.get('OPENAI_API_KEY') or os.environ['GSK_API_KEY']

IMG = base64.b64encode(open('/tmp/bench.jpg', 'rb').read()).decode()
TASKS = {
 'vision': [{'role': 'user', 'content': [
   {'type': 'text', 'text': 'أنت مدقق صور لموقع شركة ضيافة سعودية. اسم الملف الحالي: qahwaji-black-daglah-pouring-tea-reception-table-jeddah.jpg\n'
    'أجب بـ JSON فقط بالمفاتيح: desc (وصف عربي دقيق جملة واحدة)، name_ok (true/false هل الاسم يطابق الصورة)، better_name (اسم لاتيني مقترح)، '
    'drink (قهوة أم شاي أم غير واضح)، uniform (وصف الزي بالمصطلح السعودي)، issues (قائمة: علامة مائية/وجه واضح/إضاءة/قص)، score (1-5 لصلاحيتها كبطاقة خدمة)، alt (نص بديل عربي ≤ 125 حرفاً).'},
   {'type': 'image_url', 'image_url': {'url': 'data:image/jpeg;base64,' + IMG}}]}],
 'copy': [{'role': 'user', 'content':
   'اكتب فقرة تعريفية (70–90 كلمة) لصفحة «قهوجي جدة» لشركة «كيف الشيوخ للضيافة والمناسبات». القواعد: لهجة سعودية بيضاء مهذبة وليست فصحى جامدة؛ '
   'استخدم صيغ البحث السعودية: «قهوجي» و«قهوجيين» و«صبابين» مرة واحدة على الأقل لكل منها بشكل طبيعي؛ القهوة «سعودية» بلونها الذهبي؛ الزي «دقلة» أو «زبون»؛ '
   'لا تذكر أسعاراً ولا أرقاماً غير «منذ 2001»؛ لا مبالغات مثل «الأفضل في المملكة». ثم سطر أخير: Title ≤ 60 حرفاً يبدأ بـ «قهوجي جدة».'}],
 'seo': [{'role': 'user', 'content':
   'شركة ضيافة في جدة تخدم: جدة، مكة، الرياض، الطائف، الشرقية. الخدمات: قهوجيين، قهوجيات، طاقم رسمي، كوش، بوفيه، ركن شعبي، تمور. '
   'المطلوب JSON فقط: مصفوفة pages من 8 عناصر لأهم صفحات «خدمة×مدينة» يجب بناؤها أولاً، كل عنصر {slug, h1, keyword, why} حيث keyword بصيغة البحث السعودية الفعلية '
   '(مثل «قهوجي جدة» بالمفرد إن كانت أشيع)، وwhy سبب مختصر مبني على حجم الطلب المتوقع والمنافسة. رتّبها بالأولوية.'}],
}

def call(task, model, max_tokens=int(os.environ.get('MAXTOK', 900))):
    body = json.dumps({'model': model, 'max_tokens': max_tokens, 'messages': TASKS[task]}).encode()
    req = urllib.request.Request(BASE + '/chat/completions', data=body, method='POST',
                                 headers={'Authorization': 'Bearer ' + KEY, 'Content-Type': 'application/json'})
    t = time.time()
    try:
        d = json.load(urllib.request.urlopen(req, timeout=240))
        msg = d['choices'][0]['message'].get('content') or ''
        u = d.get('usage', {})
        return dict(task=task, model=model, ok=True, s=round(time.time() - t, 1), credits=d.get('genspark_usage', {}).get('credits'),
                    pin=u.get('prompt_tokens'), pout=u.get('completion_tokens'), reasoning=(u.get('completion_tokens_details') or {}).get('reasoning_tokens'), out=msg)
    except urllib.error.HTTPError as e:
        return dict(task=task, model=model, ok=False, s=round(time.time() - t, 1), err=f'{e.code} {e.read().decode()[:200]}')
    except Exception as e:
        return dict(task=task, model=model, ok=False, s=round(time.time() - t, 1), err=str(e)[:200])

if __name__ == '__main__':
    task, models = sys.argv[1], sys.argv[2:]
    with cf.ThreadPoolExecutor(6) as ex, open(OUT / f'{task}.jsonl', 'a') as f:
        for r in ex.map(lambda m: call(task, m), models):
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
            print(f"{r['model']:32} ok={r['ok']} {r['s']}s credits={r.get('credits')} in={r.get('pin')} out={r.get('pout')} {('ERR '+r.get('err','')) if not r['ok'] else ''}")
