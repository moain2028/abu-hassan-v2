<!-- model: claude-opus-5-5 -->
# Task: deep analysis of /tmp/repos/Diafat-al-Kaif and /tmp/repos/Diafat-al-Kaif2

## Shared context (read first)
- Project: «طيف الضيافة» TAYF AL-DIAFA, tayfaldiafa.com — luxury Arabic RTL marketing site for a Saudi hospitality provider in the Eastern Province (coffee servers قهوجيين/صبابين/مباشرين + female staff قهوجيات/صبابات + event equipment rental). WhatsApp 0535412040. No prices anywhere. 95% of visitors are on phones.
- New site will be built with Astro 6 (static, minimal JS), Tailwind 4, CSS-first animation, GSAP only for signature moments.
- Owner's own previous repos are cloned read-only under /tmp/repos/. Do NOT modify them. Do NOT run npm install inside them. You may read any file, grep, and run small node/python scripts.
- Output language: Arabic for prose, keep code/paths/identifiers in English. Be concrete: cite file paths and line ranges. No fluff.
- Write ONLY the output file named in your task. Nothing else.

## Brief
Owner's newest Next 16 rebuild «ضيافة الكيف» (two near-identical variants; diff them and say which is newer/better). It has: 3D dallah + 3D wordmark (public/brand/3d), brand proposal-v3 (docs/brand), order builder «جهّز طلبك», cinematic quote section, ritual timeline, coverage map, image pipeline (scripts/img-src -> public/img/*), OG images (public/og), llms.txt route, guides/, areas/[city], services/[service], CONTRACT.md/AGENT_PROMPT.md/HANDOFF.md. Extract: component architecture of each home section (file paths), the order-builder logic (state, WhatsApp message composition), animation techniques (CSS/JS, reduced motion), image pipeline script, OG image generation, llms.txt, design tokens (colors/fonts/spacing), brand/logo files and how the 3D assets were made, SEO details (canonical bug: preview.local — find where), and performance problems (575KB JS — find the heavy client components).

## Deliverable
Write a thorough report to /home/user/webapp/docs/research/repos/r4-kaif.md with sections:
1. ملخص (10 أسطر)  2. البنية والتقنية (stack, folders, build, deploy)  3. المحتوى والبيانات (data models, with exact file paths; quote small key data like occasion/menu/FAQ lists verbatim in compact form)  4. الأنظمة القابلة لإعادة الاستخدام (scripts/components with paths + what to port + how to adapt to Astro)  5. التصميم والحركة (tokens, fonts, animations, signature components)  6. السيو والأداء (JSON-LD, sitemap, meta, measured issues)  7. الأخطاء والعيوب التي نتجنبها  8. قائمة «انقل/أعد كتابة/اترك» table  9. أصول جاهزة كبدائل مؤقتة (exact file paths of images/logos usable as placeholders, with dimensions if you can get them via python PIL).
Be exhaustive but compact (target 400-900 lines). When done reply with the output path.

## WRITING PROTOCOL (mandatory — previous run failed)
The LLM proxy aborts any single tool call whose generation takes >150 s. A previous attempt died writing one huge file.
- Create the output file with ONLY the title + section 1 (≤ 80 lines) first.
- Then append EACH remaining section with a separate bash command: `cat >> <output> <<'EOF' ... EOF`, each chunk ≤ 100 lines.
- Never write more than ~100 lines in one tool call. Never use one giant Write.
- Limit exploration: you have ~25 minutes. Start writing by minute 12 at the latest, then keep appending.
