<!-- model: claude-opus-5-5 -->
# Task: deep analysis of /tmp/repos/keif-aldiafa-web

## Shared context (read first)
- Project: «طيف الضيافة» TAYF AL-DIAFA, tayfaldiafa.com — luxury Arabic RTL marketing site for a Saudi hospitality provider in the Eastern Province (coffee servers قهوجيين/صبابين/مباشرين + female staff قهوجيات/صبابات + event equipment rental). WhatsApp 0535412040. No prices anywhere. 95% of visitors are on phones.
- New site will be built with Astro 6 (static, minimal JS), Tailwind 4, CSS-first animation, GSAP only for signature moments.
- Owner's own previous repos are cloned read-only under /tmp/repos/. Do NOT modify them. Do NOT run npm install inside them. You may read any file, grep, and run small node/python scripts.
- Output language: Arabic for prose, keep code/paths/identifiers in English. Be concrete: cite file paths and line ranges. No fluff.
- Write ONLY the output file named in your task. Nothing else.

## Brief
Owner's keifaldiafa.com (Next 14). The structural reference ('the original'): 48 pages, heavy JSON-LD, per-page WhatsApp prefilled text, partners logos (public/images/partners, 49 files), catalog images, research/, audit/, lighthouserc, data/. Extract: full content/data model (data/*), the intent/WhatsApp message builder (src/lib/intent), local/city page generator (src/lib/local), JSON-LD builders, sitemap/image-sitemap, partners list with file names and entity names (we will show 10-20 partner logos as placeholders), occasions list (count them), offerings/menu data, uniform data, FAQ bank, research docs findings, Lighthouse setup. List exact file paths of the best partner logos (SVG/PNG quality) and the best catalog photos for placeholders.

## Deliverable
Write a thorough report to /home/user/webapp/docs/research/repos/r3-keif.md with sections:
1. ملخص (10 أسطر)  2. البنية والتقنية (stack, folders, build, deploy)  3. المحتوى والبيانات (data models, with exact file paths; quote small key data like occasion/menu/FAQ lists verbatim in compact form)  4. الأنظمة القابلة لإعادة الاستخدام (scripts/components with paths + what to port + how to adapt to Astro)  5. التصميم والحركة (tokens, fonts, animations, signature components)  6. السيو والأداء (JSON-LD, sitemap, meta, measured issues)  7. الأخطاء والعيوب التي نتجنبها  8. قائمة «انقل/أعد كتابة/اترك» table  9. أصول جاهزة كبدائل مؤقتة (exact file paths of images/logos usable as placeholders, with dimensions if you can get them via python PIL).
Be exhaustive but compact (target 400-900 lines). When done reply with the output path.

## WRITING PROTOCOL (mandatory — previous run failed)
The LLM proxy aborts any single tool call whose generation takes >150 s. A previous attempt died writing one huge file.
- Create the output file with ONLY the title + section 1 (≤ 80 lines) first.
- Then append EACH remaining section with a separate bash command: `cat >> <output> <<'EOF' ... EOF`, each chunk ≤ 100 lines.
- Never write more than ~100 lines in one tool call. Never use one giant Write.
- Limit exploration: you have ~25 minutes. Start writing by minute 12 at the latest, then keep appending.
