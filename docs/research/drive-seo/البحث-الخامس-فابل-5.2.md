# الملف الاستخباراتي التقني
## الترتيب في Google ومحركات AI وDiscover والتحويل على الجوال

> **تنبيه منهجي:** لا يوجد تكتيك يضمن المركز الأول، والتسريب نفسه لا يحتوي أوزان الإشارات ولا دوال التسجيل، بل أسماء الخصائص ووصفها فقط [Source](https://ipullrank.com/google-algo-leak). كل ما لم أجد له مصدراً في هذا البحث وسمته بـ«فرضية ميدانية» أو «من معرفتي العامة».

---

# 1. أخطر 10 اكتشافات

1. **Google تمتلك مقياس سلطة للموقع كاملاً:** الخاصية `siteAuthority` مخزنة ضمن `CompressedQualitySignals` ومطبقة في نظام Q*، رغم النفي العلني المتكرر [Source](https://ipullrank.com/google-algo-leak).
2. **النقرات تعيد الترتيب فعلياً:** NavBoost يعمل منذ نحو 2005 على نافذة متحركة 13 شهراً (سابقاً 18)، بخصائص `goodClicks` و`badClicks` و`lastLongestClicks`، مقسمة حسب الدولة والجهاز [Source](https://ipullrank.com/google-algo-leak).
3. **الـ Sandbox موجود:** `hostAge` في `PerDocData` يُستخدم نصاً “to sandbox fresh spam in serving time” [Source](https://ipullrank.com/google-algo-leak).
4. **بيانات Chrome مخزنة على مستوى الموقع:** `chromeInTotal` معرّفة كـ“Site-level Chrome views” [Source](https://ipullrank.com/google-algo-leak).
5. **الترتيب في Top 10 لم يعد شرط الاقتباس في AI Overviews:** 38% فقط من الاستشهادات تأتي من أول 10 نتائج، نزولاً من 76% قبل عام (863 ألف SERP) [Source](https://ahrefs.com/blog/ai-overview-citations-top-10/).
6. **YouTube أكثر نطاق مُقتبَس في AI Overviews:** يشكل 18.2% من الاستشهادات غير المرتبة في Top 100 [Source](https://ahrefs.com/blog/ai-overview-citations-top-10/).
7. **Google تنفي رسمياً جدوى `llms.txt` والـ Chunking لبحثها:** وتعتبر إنشاء صفحة لكل استعلام fan-out بغرض التلاعب خرقاً لسياسة Scaled Content Abuse [Source](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).
8. **محركات AI منحازة بقوة للـ Earned Media:** تفضّل المصادر الطرف-ثالث على محتوى العلامة والمحتوى الاجتماعي، بخلاف Google الأكثر توازناً [Source](https://arxiv.org/abs/2509.08919).
9. **إضافة اقتباسات وإحصاءات ومصادر ترفع الظهور في المحركات التوليدية 30–40% نسبياً** [Source](https://arxiv.org/html/2311.09735v3).
10. **93% من مواقع الجوال الكبرى لا تستخدم رسائل خطأ تكيفية و54% بلا مدقق عناوين** [Source](https://baymard.com/research-articles/mobile-ux-ecommerce).

---

# 2. التحليل المفصل

## المحور 1: الترتيب والفهرسة

**البنية:** التسريب يضم 2,596 module و14,014 attribute. الترتيب الأولي يتم في Ascorer داخل Mustang، ثم تعمل Twiddlers كدوال إعادة ترتيب (NavBoost، QualityBoost، RealTimeBoost، WebImageBoost) [Source](https://ipullrank.com/google-algo-leak).

### إشارات مؤكدة الوجود (لا الوزن)

- **Squashing:** دالة تمنع إشارة واحدة كبيرة من الهيمنة، أي أن دفعات النقرات المفاجئة تُسطَّح [Source](https://ipullrank.com/google-algo-leak).
- **`contentEffort`:** معرّفة كـ“LLM-based effort estimation for article pages”؛ ربطها بنظام Helpful Content استنتاج محلل وليس نص التسريب [Source](https://www.hobo-web.co.uk/topical-authority/).
- **`OriginalContentScore`:** تظهر مع `contentEffort` في تحليل إشارات مراجعات المنتجات [Source](https://www.hobo-web.co.uk/googles-product-reviews-updates-signals-in-the-google-content-warehouse-api-leak/).
- **Demotions:** `exactMatchDomainDemotion` و`productReviewPDemoteSite` ضمن `CompressedQualitySignals` [Source](https://ipullrank.com/google-algo-leak).
- **معادلة Panda (براءة US8682892B1):** `M = IL/RQ`، أي الروابط المستقلة مقسومة على استعلامات المرجع، وتطبق على مستوى النطاق أو المجلد [Source](https://ipullrank.com/google-algo-leak).

**التطبيق:** وسّع عدد الاستعلامات التي تجلب نقرات ناجحة وطويلة، ونوّع النطاقات المُحيلة. صمّم الصفحة لتكون «آخر نقرة» في الجلسة، لأن `lastLongestClicks` يقيس نهاية البحث عندك.

### Information Gain (US11354342B2)

الدرجة تقيس المعلومات الإضافية في المستند مقارنة بما شاهده المستخدم سابقاً من مستندات الموضوع نفسه [Source](https://patents.google.com/patent/US11354342B2/en). عملياً:

1. استخرج الكيانات والحقائق من أول 10 نتائج.
2. أضف ما لا يملكه أحد: بيانات أولية، تجربة مباشرة، أرقام داخلية.
3. ضع الإضافة في الثلث الأول من الصفحة.

استخدام البراءة فعلياً في الإنتاج غير مؤكد.

### الفهرسة

- **304 Not Modified:** Google توصي بدعم `If-Modified-Since` لتوفير موارد الزحف، وتوضح أن سعة الزحف مشتركة بين كل زواحفها [Source](https://www.searchenginejournal.com/google-recommends-using-304-status-code-to-conserve-crawl-budget/584543/).
- **IndexNow:** Google أعلنت في 2021 أنها ستختبره [Source](https://www.searchenginejournal.com/google-will-be-testing-indexnow/426602/)؛ لم أجد دليلاً على اعتماده، فهو مفيد لـ Bing ومن يعتمد عليه.
- **Indexing API:** مخصص رسمياً لـ JobPosting وBroadcastEvent [Source](https://www.reddit.com/r/TechSEO/comments/1ho4smo/google_indexing_api_what_is_jobposting_and/). استخدامه لمحتوى عادي تجربة Grey-Hat متداولة على Reddit، مخالفة لشروط الاستخدام ونتائجها غير مضمونة [Source](https://www.reddit.com/r/TechSEO/comments/1so09pd/bypassing_the_discovered_currently_not_indexed/).

## المحور 2: GEO / AEO

### الآلية الرسمية

AI Overviews وAI Mode تعتمدان على RAG فوق فهرس البحث، مع Query Fan-Out يولد استعلامات فرعية متزامنة [Source](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide). براءة “Search with stateful chat” (US20240289407A1) تصف الجلسة ذات الذاكرة [Source](https://patents.google.com/patent/US20240289407A1/en).

### ما ثبت تجريبياً

- **أساليب GEO:** Cite Sources وQuotation Addition وStatistics Addition هي الأعلى أداءً [Source](https://arxiv.org/html/2311.09735v3).
- **فجوة الترتيب:** 12% فقط من الروابط التي تقتبسها ChatGPT وGemini وCopilot وPerplexity ترتب في Top 10 على Google للاستعلام نفسه [Source](https://ahrefs.com/blog/ai-search-overlap/).
- **ChatGPT وBing:** دراسة Seer وجدت تطابق 87% من استشهادات ChatGPT مع Top 20 في Bing (مصدر ثانوي) [Source](https://surfer.ai/blog/llm-citations/).

### خطوات التطبيق

1. ولّد استعلامات fan-out بأداة Qforia، ثم غطِّها كفقرات داخل صفحة واحدة قوية، لا كصفحات منفصلة [Source](https://ahrefs.com/blog/ai-overview-citations-top-10/).
2. اكتب كل فقرة مكتفية بذاتها: تعريف، رقم، مصدر.
3. استثمر في ذكر العلامة لدى أطراف ثالثة وYouTube (عنوان، وصف، transcript).
4. فعّل Bing Webmaster وIndexNow لأجل ChatGPT.

### المعايير الناشئة

- **`llms.txt`:** Google لا تستخدمه [Source](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide). أثره على محركات أخرى فرضية غير مؤكدة.
- **WebMCP:** مسودة W3C Community Group، في Origin Trial من Chrome 149 إلى 156، وانتقل الـ API إلى `document.modelContext`. الاعتماد قريب من الصفر ولا وكيل رئيسي يستهلكه حتى يوليو 2026 [Source](https://www.spronta.com/blog/state-of-webmcp-july-2026/).
- **Structured data:** ليست شرطاً لميزات AI، لكنها تبقى مفيدة للـ rich results [Source](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).

## المحور 3: Programmatic SEO وEdge SEO وPageRank

### الخط الفاصل

Scaled Content Abuse هو توليد صفحات كثيرة لغرض التلاعب بالترتيب لا لخدمة المستخدم [Source](https://developers.google.com/search/docs/essentials/spam-policies). النماذج المتداولة كناجحة هي صفحات تكاملات Zapier وتحويل العملات في Wise (مصدر ثانوي، أرقام الزيارات غير موثقة) [Source](https://serionflow.com/guides/programmatic-seo-examples).

**القاعدة العملية (استنتاجي):** كل صفحة تحتاج بيانات فريدة لكل صف في قاعدة البيانات، لا مجرد تبديل اسم المدينة أو الكلمة. ضع `noindex` على الصفوف الفقيرة بالبيانات.

### Edge SEO

`HTMLRewriter` يعدّل الـ HTML أثناء البث، فيصلح العناوين والـ canonical والـ JSON-LD دون لمس الأصل [Source](https://www.brightter.com/articles/edge-seo-cloudflare-workers).

```js
export default {
  async fetch(req) {
    const res = await fetch(req);
    const ld = { "@context":"https://schema.org", "@type":"Organization",
                 "name":"Brand", "url":"https://example.com" };
    return new HTMLRewriter()
      .on("head", { element(e) {
        e.append(`<script type="application/ld+json">${JSON.stringify(ld)}</script>`,
                 { html: true });
      }})
      .transform(res);
  }
};
```

### PageRank Sculpting

براءة Reasonable Surfer (US7716225B1) تعطي الروابط أوزاناً مختلفة حسب احتمال النقر عليها [Source](https://patents.google.com/patent/US7716225B1/en). لذلك روابط المحتوى الرئيسي أهم من روابط الـ footer.

```python
import pandas as pd
import networkx as nx

df = pd.read_csv("all_outlinks.csv")  # تصدير Screaming Frog
G = nx.from_pandas_edgelist(
    df, "Source", "Destination", create_using=nx.DiGraph
)
pr = pd.Series(nx.pagerank(G, alpha=0.85)).sort_values(ascending=False)
```

قارن ترتيب `pr` بقائمة الصفحات الربحية، ثم أضف روابط سياقية من أعلى الصفحات قيمة نحو الصفحات المتأخرة [Source](https://gist.github.com/pshapiro/616b64a4e4399326c82c34734885d5bd?permalink_comment_id=3439417).

## المحور 4: الصور وLens وDiscover

### ما يكشفه التسريب

- **OCR:** Google تشغّل أكثر من نظام OCR على الصور (مثل `ocrGoodoc`)، أي أن النص داخل الصورة مقروء ومفهرس [Source](https://www.hobo-web.co.uk/the-definitive-guide-to-image-seo-google-content-warehouse-imagedata-schema-analysis/).
- **النقرات:** `ImageQualityClickSignals` تقيس جودة الصورة بالنقر (usefulness, presentation, appealingness, engagingness) [Source](https://searchengineland.com/unpacking-googles-massive-search-documentation-leak-442716).
- **C2PA:** تظهر بياناته في “About this image” (مصدر ثانوي) [Source](https://petronellatech.com/ai-image-forensics/?srsltid=AYCX9vLmkqYDx92ogxKdsREfGrJLMjvpZhoAqXR9WIc25xC-Kd15RcwD).

**التطبيق:** صور أصلية للمنتج، نص مقروء داخل الصورة يطابق الكيان، وتحديد الصورة المفضلة عبر schema أو `og:image` مع أسماء ملفات وalt وصفية [Source](https://developers.google.com/search/docs/appearance/google-images).

### Discover (رسمياً)

- صورة بعرض 1200px على الأقل، أكثر من 300,000 بكسل، نسبة 16:9، مع `max-image-preview:large`.
- لا تستخدم الشعار ولا صوراً مثقلة بالنص كـ `og:image`.
- العناوين المضللة أو التي تحجب معلومة أساسية تقلل الأهلية.
- الزيارات متقلبة بطبيعتها ومرتبطة باهتمامات المستخدم [Source](https://developers.google.com/search/docs/appearance/google-discover).

صدر تحديث أساسي خاص بـ Discover في فبراير 2026 [Source](https://www.seroundtable.com/google-february-2026-discover-core-update-40887.html).

## المحور 5: Neuro-UX والتحويل على الجوال

### الثواني الأولى

57% من وقت المشاهدة فوق الطية و74% في أول شاشتين و81% في أول ثلاث. الدراسة eye-tracking على سطح المكتب (1920×1080)، فتعميمها على الجوال استقراء. النص المقطوع عند الطية يكسر «وهم الاكتمال» [Source](https://www.nngroup.com/articles/scrolling-and-attention/).

### النماذج

- متوسط الـ checkout هو 5.1 خطوات و11.3 حقلاً [Source](https://baymard.com/research-articles/checkout-flow-average-form-fields).
- يمكن اختزاله إلى 12 عنصراً (7 حقول)، ومعدل هجر السلة 70.19% [Source](https://baymard.com/research-articles/ecommerce-checkout-usability-report-and-benchmark).

### أخطاء صامتة على الجوال

[Source](https://baymard.com/research-articles/mobile-ux-ecommerce)

- 93% بلا رسائل خطأ تكيفية؛ يكفي 4–7 رسائل للحقول المعقدة (بطاقة، بريد، هاتف).
- 54% بلا مدقق عناوين.
- 27% بلا زر إرسال بجانب حقل البحث.
- 94% لا تبرز الموضع الحالي في القائمة.

يضاف إليها أن أكثر من نصف المواقع لا تستدعي لوحة المفاتيح المناسبة لحقول الهاتف والرمز البريدي والبطاقة (قياس 2015) [Source](https://baymard.com/research-articles/mobile-touch-keyboards).

### النماذج السلوكية

من معرفتي العامة، بلا مصدر مسترجع في هذا البحث: Fogg (B=MAP) يقول إن السلوك يحدث عند اجتماع الدافع والقدرة والمحفّز، فتقليل الاحتكاك أرخص من رفع الدافع. Micro-commitments تعني البدء بسؤال واحد سهل (حاسبة أو اختبار) قبل طلب البريد. تطبيق Variable Rewards من نموذج Hooked على صفحة ترويجية لا أعرف له دليلاً منشوراً، فهو فرضية.

## المحور 6: التكتيكات غير المعلنة والدفاع

| التكتيك | الآلية | التصنيف |
|---|---|---|
| Brand Search Stimulation | حملات تدفع الناس للبحث عن العلامة والنقر عليها، فتغذي NavBoost واستعلامات المرجع | White-Hat |
| Digital PR / Earned Media | ذكر طرف ثالث يرفع الروابط المستقلة واقتباسات AI | White-Hat |
| CTR bots | نقرات مصطنعة؛ الأثر يزول عند التوقف حسب شهادات المنتديات | Grey/Black-Hat |
| Parasite SEO | نشر على نطاق قوي مستأجر | عالي المخاطرة |
| Entity Stacking | ملفات تعريف مترابطة عبر `sameAs` | فرضية ميدانية غير مؤكدة |

- **CTR bots:** النقرات تغذي NavBoost نظرياً [Source](https://navboost.com/does-ctr-manipulation-work/)، لكن الممارسين أنفسهم يذكرون أن الترتيب يهبط فور إيقافها [Source](https://www.blackhatworld.com/seo/ctr-manipulation-underrated-search-engine-ranking-tactic.1579429/page-2). الـ squashing والتقسيم حسب الدولة والجهاز يحدّان من أثرها.
- **Parasite SEO:** سياسة Site Reputation Abuse تُنفَّذ بإجراءات يدوية منذ مايو 2024، ووُسّعت في نوفمبر 2024 لتشمل مشاركة الطرف الأول [Source](https://developers.google.com/search/blog/2024/11/site-reputation-abuse).
- **Negative SEO:** Mueller يقول إن روابط سبام التعليقات بلا أثر إيجابي أو سلبي [Source](https://ppc.land/google-confirms-comment-spam-cant-hurt-your-rankings/)، وإن أداة Disavow «لها تأثير» فعلي [Source](https://www.seroundtable.com/google-disavow-tool-effects-42004.html). **الدفاع العملي:** راقب الروابط الجديدة وcanonical والمحتوى المنسوخ وسجلات الخادم، واستخدم Disavow فقط عند إجراء يدوي أو نمط واضح.

**تفكيك المنافس:** ازحف موقعه واستخرج الـ JSON-LD وبنية الروابط الداخلية، وقارن `sitemap.xml` عبر الزمن لكشف القوالب البرمجية، وحلل الروابط حسب النطاقات المُحيلة لا العدد.

## المحور 7: الأدوات

| الأداة | الوظيفة | الرابط |
|---|---|---|
| advertools | زحف، تحليل logs وsitemaps وrobots إلى DataFrames | [Source](https://github.com/eliasdabbas/advertools) |
| Internal PageRank gist | حساب PageRank داخلي من تصدير Screaming Frog | [Source](https://gist.github.com/pshapiro/616b64a4e4399326c82c34734885d5bd?permalink_comment_id=3439417) |
| NetworkX topical graph | رسم بياني موضوعي للروابط الداخلية | [Source](https://importsem.com/create-a-topical-internal-link-graph-with-networkx-and-python/) |
| Briggsby link analysis | تحليل متقدم لرسم الروابط | [Source](https://www.briggsby.com/internal-link-analysis-with-python) |
| Unlighthouse | Lighthouse على كامل الموقع | [Source](https://unlighthouse.dev/) |
| cloudflare-redirects | آلاف تحويلات 301/302 ومراقبة 404 من Worker | [Source](https://github.com/redirhub/cloudflare-redirects) |
| awesome-cloudflare-workers | قائمة منتقاة لأكواد Workers | [Source](https://github.com/lukeed/awesome-cloudflare-workers) |
| Qforia | محاكاة Query Fan-Out | [Source](https://qforia.streamlit.app/) |
| WebMCP npm packages | مكتبات تسجيل أدوات WebMCP | [Source](https://github.com/WebMCP-org/npm-packages) |
| GEO Research Suite | قاعدة براءات وأوراق مشروحة | [Source](https://www.kopp-online-marketing.com/patents-papers/contextual-estimation-of-link-information-gain) |

---

# 3. مصفوفة التأثير مقابل الجهد

الترتيب تقديري مني بناءً على الأدلة أعلاه، لا قياس.

| # | التكتيك | التأثير | الجهد |
|---:|---|---|---|
| 1 | `max-image-preview:large` وصور 1200px 16:9 | عالٍ (Discover) | منخفض جداً |
| 2 | لوحات مفاتيح صحيحة، رسائل خطأ تكيفية، تقليص الحقول إلى نحو 7 | عالٍ (تحويل) | منخفض |
| 3 | إضافة إحصاءات واقتباسات ومصادر للصفحات الرئيسية | عالٍ (AI) | منخفض |
| 4 | دعم 304 وتنظيف الزحف | متوسط (للمواقع الكبيرة) | منخفض |
| 5 | إعادة توزيع الروابط الداخلية بـ NetworkX | متوسط إلى عالٍ | متوسط |
| 6 | تغطية fan-out داخل صفحات قائمة | عالٍ | متوسط |
| 7 | Edge SEO عبر Workers | متوسط | متوسط |
| 8 | YouTube وEarned Media | عالٍ جداً | عالٍ |
| 9 | Programmatic SEO ببيانات فريدة | عالٍ جداً | عالٍ |
| 10 | WebMCP | منخفض حالياً | متوسط |

---

# 4. تحذير الفجوات

- **الأوزان مجهولة:** وجود خاصية في التسريب لا يثبت استخدامها أو وزنها، وبعضها مهمل [Source](https://ipullrank.com/google-algo-leak).
- **لم أتحقق مباشرة** من وثائق DOJ الأصلية (شهادة Nayak) ولا من خصائص `siteFocusScore` و`siteRadius` و`clutterScore` و`NavBoostCrapsData`؛ اعتمدت على تحليلات ثانوية.
- **آلية Lens الداخلية** (embeddings، CLIP/MUM) لم أجد لها مصدراً أولياً؛ المؤكد فقط حقول OCR وإشارات النقر.
- **فرضيات ميدانية غير مؤكدة رسمياً:** Entity Stacking، أثر `llms.txt` خارج Google، توقيت النشر في Discover، Predictive Prefetching كعامل فهرسة.
- **أرقام دراسات الحالة** لـ Programmatic SEO من مدونات تسويقية، لا من بيانات الشركات.
- **لم أنفذ** استعلامات بحث بالعربية ولا بحثاً في X أو Hacker News أو ACM CHI/SIGIR؛ كل المصادر إنجليزية.
