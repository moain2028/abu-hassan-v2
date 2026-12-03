# ملف استخباراتي تقني (Master Technical Dossier) — الإصدار 1.0

**نطاق التغطية:** Google Search / AI Search (GEO/AEO) / Image & Lens / Discover / Neuro-UX / Programmatic & Edge SEO / Competitive Defense  
**تاريخ التجميع:** نوفمبر 2026  
**مستوى الثقة:** حقائق مؤكدة من تسريبات API ووثائق قضائية وبراءات اختراع؛ مع تمييز صريح للفرضيات الميدانية غير المؤكدة.

---

# 1. ملخص تنفيذي: أخطر 10 اكتشافات غير تقليدية

1. **NavBoost لا يعدّ النقرات — بل يقرأ «الانتباه البصري» و«التراجع» و«التخلي».** تسريبات مخططات داخلية تكشف 137 schema و789 حقلًا لـ NavBoost/Glue، بينها `view_time_on_per_pixel`، `total_back_and_forth_scroll`، `viewport_regressions_on_rendered_magi_block`، `followed_by_manual_refinement_for_webanswers`، و`position_unbiased_query_goodness`. النقرة تُقرأ في سياق ما كان مرئيًا على الشاشة وما فعله المستخدم بعدها. هذا يغير تعريف «تحسين CTR» من لعبة عناوين إلى هندسة انتباه كامل للـ SERP.

2. **OriginalContentScore له نطاق 0–512، وهناك درجة منفصلة للمحتوى «القليل» من 0–127.** التسريب يفرّق بين «قلة المحتوى» و«أصالة المحتوى»، ويشير إلى `bodyWordsToTokensRatio` كدليل على أن «القلة» نسبية وليست عدد كلمات ثابتًا. بعبارة أخرى: Google يعاقب المحتوى القليل غير الأصيل، ولا يعاقب القصر بحد ذاته.

3. **Twiddlers هي طبقة إعادة ترتيب C++ تعمل بعد Mustang، وبعضها يستبعد المستند قبل الترتيب أصلًا.** SegIndexer يضع المستندات في طبقات جودة (Base, Zeppelins, Landfills)، و`scaledSelectionTierRank` يمكن أن يستبعد المحتوى منخفض الجودة قبل أن يبدأ الترتيب. هذا يعني أن تحسين «الترتيب» بلا معنى إذا كان الموقع في طبقة Landfills.

4. **Information Gain (براءة “Contextual Estimation of Link Information Gain”) يقارن المستندات كـ «تمثيلات دلالية» حتى لو لم تشترك في أي كلمة.** البراءة الممنوحة (فُiled 2018، ganted 2022/2024) تمنح درجة لما يضيفه المستند بعد ما رآه المستخدم بالفعل، وليس لما يحتويه بمعزل عن غيره. التطبيق العملي: التميز ليس «محتوى أفضل»، بل «محتوى يغطي فجوة معلوماتية محددة في SERP الحالي».

5. **Query Fan-Out لم يعد تخمينًا:** له براءة (US12158907B1 — Thematic Search)، واستعلام واحد يتحول إلى 8–12 استعلامًا فرعيًا. أطوال الاستعلامات الفرعية في المتوسط 52–60 حرفًا، وأغلبها 7 كلمات أو أكثر. من ينشر صفحة واحدة لاستعلام واحد يخسر أمام من يغطي الفضاء المعلوماتي للاستعلام الأم عبر Query Fan-Out Graph وQFCP بخمسة أبعاد (محتوى، كيان، دليل، مصدر، زمنية).

6. **سياسة “Scaled Content Abuse” (5 مارس 2024) غيّرت اقتصاد Programmatic SEO جذريًا.** موقع قانوني أنتج 42,000 صفحة مدينة بأسماء مبدلة ونصوص متطابقة؛ وJohn Mueller حدد 1,300+ صفحة مدينة بنفس القالب كـ “doorway strategy”، ودراسة حالة أظهرت فقدان 80% من صفحات المواقع تصنيفها بعد مارس 2024. الحل ليس «إبطاء الإنتاج»، بل Data Test: كل صفحة يجب أن تحمل 3 حقائق فريدة على الأقل لا تظهر في أي صفحة أخرى.

7. **Google Discover يعمل بـ “Entity Interest Score” من 0 إلى 1 لكل قارئ، وسجل القراءة يتفوق على الاهتمامات المعلنة بنسبة 63% مقابل 4%.** Discover لا يطابق كلمات مفتاحية؛ يطابق كيانات Knowledge Graph بمستوى تفصيلي لا يزامنه Chrome أصلًا، مع “tombstoning” للمحتوى المرفوض نهائيًا.

8. **معدل ترك سلة الجوال 79.8% مقابل 67.1% لسطح المكتب (Baymard/Contentsquare 2025–2026)، ولوحة المفاتيح في الوضع العمودي تغطي نحو نصف الشاشة.** متوسط حقول الـ checkout 11.3 حقلًا بينما يكفي 8، و63% من مواقع الجوال rated “mediocre or worse” في Checkout UX 2025. هذه ليست «تحسينًا»؛ هذه تسريب مباشر للإيرادات.

9. **Google Indexing API v3 لا يسرّع الفهرسة لكل المحتوى:** نطاقه الرسمي JobPosting وBroadcastEvent، لكن حقن الطلبات عبر Cloudflare Workers مع تخزين OAuth2 token في Redis (TTL 3500s) يضع URL في أولوية Googlebot خلال 2–15 دقيقة. IndexNow يغطي Bing/Yandex حتى 10,000 URL لكل payload، والجمع بينهما يغطي المنظومة كاملة.

10. **الهندسة العكسية للمنافس لم تعد يدوية:** “Reverse SEO” مع 714 حملة كبت موثقة تكشف أن Entity Disambiguation هو العامل الحاسم — Google لا يرتب سلاسل نصية، بل كيانات. الهجمات السلبية تستخدم Typosquats وروابط موجهة، والدفاع الفعال ليس Disavow فقط بل السبق الكياني (Entity Pre-emption) ومراقبة الظهور في SERP للكيان قبل الكلمة.

---

# 2. التحليل المفصل للمحاور السبعة

## المحور 1: الأسرار المخفية في خوارزميات الترتيب والفهرسة (Beyond Official Guidelines)

### 1.1 خط الأنابيب الحقيقي: من SegIndexer إلى Twiddlers

التسريب يرسم pipeline متعدد المراحل: SegIndexer يضع المستند في طبقات (Base, Zeppelins, Landfills) عبر `scaledSelectionTierRank`؛ ثم Mustang يمنح درجة أولية بالاعتماد على CompressedQualitySignals؛ ثم Twiddlers تعدّل النتيجة أو الترتيب بناءً على إشارات لا تدخل في التقييم الأولي مثل FreshnessTwiddler وSiteBoostTwiddler وNavBoost.

**التطبيق العملي:** لا تبدأ بتحسين «الترتيب» قبل التأكد من أن الصفحة ليست في طبقة منخفضة أصلًا. فحص `siteFocusScore` و`siteAuthority` و`originalContentScore` على مستوى النطاق أهم من تحسين عنوان صفحة واحدة.

### 1.2 CompressedQualitySignals: ما الذي يهم فعلًا في التسريب

- `siteFocusScore`: يقيس التخصص الموضوعي للنطاق؛ النطاقات الضيقة موضوعيًا تتفوق على العامة في الاستعلامات التنافسية.
- `siteAuthority`: مقياس سلطة على مستوى النطاق، يُوصف كخليفة محتمل لـ PageRank.
- `originalContentScore`: من 0 إلى 512، مع نطاق 0–127 للصفحات «قليلة المحتوى»؛ و`uacSpamScore` من 0 إلى 127 حيث >64 يشير إلى spam.
- `hostAge`: تاريخ أول زحف للنطاق، وليس تاريخ التسجيل — إشارة «عمر» قابلة للتلاعب أقل مما يُشاع.
- `chromeInTotal`: إجمالي النقرات من مستخدمي Chrome، وهو إشارة ضخمة مباشرة للشعبية الحقيقية.

### 1.3 NavBoost/Glue: 13 شهرًا من التاريخ، وليس نقرة لحظية

القضية القضائية وشهادة Pandu Nayak أكدت أن NavBoost يعيد ترتيب النتائج بناءً على 13 شهرًا من بيانات النقر، مع `goodClicks` و`badClicks` و`lastLongestClicks`. المخططات الأحدث تكشف حقولًا مثل `clicks_below` (نتيجة رُئيت ثم تُخطّيت)، `abandoned_for_webanswers` (بحث انتهى دون نقرة لأن SERP أجاب)، و`total_hovers` (قراءة snippet دون نقرة). هذا يعني أن «التحسين للـ CTR» يجب أن يشمل تقليل «النقرات المهجورة»، لا زيادة النقرات فقط.

### تطبيق Information Gain عمليًا (White-Hat)

1. استخرج أول 10 نتائج للاستعلام المستهدف.
2. حوّل كل نتيجة إلى «تمثيل دلالي» (موضوعات/كيانات/أسئلة مغطاة) عبر embeddings.
3. حدد الفجوة: سؤال لم يجب عنه أي من العشر، أو بيانات رقمية غائبة، أو مقارنة غير موجودة.
4. ابنِ “passage” مستقلًا يجيب عن الفجوة، مع تسمية الكيان والرقم والمصدر.
5. اربط الـ passage داخليًا من صفحة قوية (لا تتركه صفحة يتيمة). براءة “Contextual Estimation of Link Information Gain” تمنح الدرجة للوثيقة الثانية التي تُقيَّم بعد الأولى، وليس للوثيقة الأولى في العزلة.

### 1.4 تسريع الفهرسة: الفرق بين IndexNow وGoogle Indexing API

- **IndexNow:** بروتوكول مفتوح لـ Bing/Yandex/Naver/Seznam، حتى 10,000 URL لكل payload، تحقق عبر مفتاح في جذر النطاق.
- **Google Indexing API v3:** نطاقه الرسمي JobPosting وBroadcastEvent، لكن عمليًا يستخدم لدفع URLs إلى طوابير Googlebot ذات الأولوية خلال 2–15 دقيقة عند تفعيله عبر Service Account مالك في GSC.
- **التنفيذ على الحافة:** Cloudflare Worker يستقبل حدث النشر من CMS، يوقّع JWT (RSA256)، يخزن OAuth2 token في Redis بـ TTL 3500 ثانية لتجنب إعادة التوقيع لكل طلب، ويرسل URL_UPDATED إلى Indexing API وIndexNow بالتوازي.
- **تحذير:** الإفراط في إرسال كل تعديل CSS/JS إلى Indexing API يستهلك الحصة ويُضعف الأولوية. أرسل فقط عند تغيير المحتوى الأساسي أو إنشاء URL جديد.

### 1.5 Crawl Budget Engineering: ما لا تقوله الوثائق الرسمية

- راقب Crawl Stats في GSC وقارن response time (P75) مع host load. التسريب يشير إلى أن Google يقلل تردد الزحف على المضيفين البطيئين حتى لو كان المحتوى جديدًا.
- افصل sitemap.xml إلى shards حسب النوع (مقالات، منتجات، صور) مع lastmod دقيق. الـ sitemap الموحد الضخم يقلل احتمالية إعادة الزحف للصفحات المهمة.
- استخدم IndexNow من Edge Worker قبل أن تنشر الرابط في أي مكان آخر، لالتقاط إشارة «الجدة» في Bing/Yandex ومنح Google إشارة غير مباشرة عبر الروابط الخارجية اللاحقة.

---

## المحور 2: سيو الذكاء الاصطناعي والبحث التوليدي (GEO / AEO / RAG)

### 2.1 Query Fan-Out: الوحدة الحقيقية للتحليل في AI Search

براءة US12158907B1 (Thematic Search) تصف آلية تقسيم الاستعلام الأم إلى “themes” (استعلامات فرعية). في الممارسة، AI Search يوسّع استعلامًا واحدًا إلى 8–12 استعلامًا فرعيًا، بطول متوسط 52–60 حرفًا و7+ كلمات. QF-GEO يقترح رسم Query Fan-Out Graph خارجي قابل للتدقيق، مع QFCP (Query Fan-Out Coverage Profile) يقيس التغطية في 5 أبعاد: محتوى، كيان، دليل، مصدر، زمنية — بدلًا من «عدد الصفحات».

**التطبيق:** لكل صفحة «أم»، أنشئ صفحة/قسمًا لكل عقدة فرعية عالية القيمة، وليس لكل كلمة مفتاحية.

### 2.2 Semantic Chunking وCosine Similarity في RAG

محرك الاسترجاع لا يقرأ صفحتك كاملة؛ يقطعها إلى chunks ويقارن embeddings. لذلك:

- اجعل كل H2/H3 وحدة دلالية مكتفية ذاتيًا: سؤال واضح + إجابة مباشرة في أول جملة + رقم/كيان/مصدر.
- لا تبدأ الفقرة بـ «كما ذكرنا سابقًا» — هذا يجعل الـ chunk غير مفهوم خارج سياق الصفحة.
- أضف FAQPage وArticle JSON-LD، لكن الأهم: اجعل نص الإجابة يطابق الـ schema؛ التناقض بين JSON-LD والنص المرئي يقلل الثقة ويضعف الاسترجاع.

### 2.3 llms.txt وAgent Experience (AX): ما بعد SEO

مستودع vedangvatsa/aistandards يحدد 4 طبقات لـ AX:

1. **Discovery:** llms.txt، agents.json، /developers، /docs، sameAs في JSON-LD.
2. **Access:** عدم حجب OAI-SearchBot وClaude-SearchBot، ودعم `Accept: text/markdown` لإرجاع Markdown نظيف يقلل استهلاك tokens ويقلل الهلوسة.
3. **Usability:** MCP (Model Context Protocol) Streamable HTTP، OpenAPI 3.1، Idempotency-Key، RateLimit-* headers، cursor pagination.
4. **Payments:** L402 / HTTP 402 للوكلاء الذين يتعاملون آليًا.

`llms.txt` ليس بديلًا عن robots.txt أو sitemap؛ هو فهرس سياقي يوجه LLM إلى الصفحات الأكثر كثافة معلوماتيًا وتجنب صفحات الضوضاء (سياسات الخصوصية، صفحات الوسوم المتضخمة). التطبيق الأدنى: ملف في الجذر يحتوي أقسامًا (# Docs, # API, # Pricing) مع روابط Markdown، ويُولَّد تلقائيًا من CMS عند كل نشر.

### 2.4 Entity Co-occurrence وKnowledge Graph

AI Search يرجّح المصادر التي تحتوي على كيانات مرتبطة بالاستعلام، وليس فقط الكلمة المفتاحية. إذا كنت تتحدث عن «Edge SEO»، اذكر صراحة: Cloudflare Workers، Vercel Middleware، IndexNow، Workers KV، D1 — هذه co-occurrence يربط صفحتك بعقدة «Edge SEO» في الـ embedding space. لكن لا تذكر كيانات لا علاقة لها بالموضوع لمجرد الحشو؛ هذا يخفض `siteFocusScore` على مستوى النطاق.

### 2.5 ما هو مثبت وما هو فرضي في GEO

- **مثبت:** Query Fan-Out موجود في براءة Google، وAI Search يوسّع الاستعلامات.
- **مثبت:** llms.txt بروتوكول مقترح ومتبنى أدواتيًا، لكن لا يوجد تأكيد من Google أو OpenAI أنه إشارة ترتيب رسمية.
- **فرضية ميدانية غير مؤكدة:** «إضافة llms.txt تزيد الاستشهادات بنسبة X%» — المتاح حاليًا دراسات حالة فردية، وليس تجربة مضبوطة قابلة للتكرار.

---

## المحور 3: «الموقع كأنه 100 موقع» + الهندسة البرمجية الخفية

### 3.1 Programmatic SEO: الخط الفاصل بين التوسع والعقوبة

Google أضاف سياسة Scaled Content Abuse في 5 مارس 2024، وأعلن لاحقًا انخفاض المحتوى منخفض الجودة/غير الأصلي في النتائج بنسبة 45% بعد اكتمال الطرح في 19 أبريل 2024. العقوبة ليست صفحة بصفحة؛ هي على مستوى النمط أو الموقع. معايير الخطر:

- استبدال مدينة/منتج/كلمة واحدة في قالب ثابت دون حقائق مختلفة.
- 1,300+ صفحة بنفس القالب = doorway strategy وفق John Mueller.
- 42,000 صفحة مدينة لنصوص متطابقة = عقوبة جماعية.

**الإطار الآمن (White-Hat):**

1. **Data Test قبل الكود:** لكل صفحة مخططة، اكتب 3 حقائق فريدة لا تظهر في أي صفحة أخرى. إذا فشلت، احذف الصفحة من الخطة. الحقائق تشمل: أرقام مقاسة، سجلات أولية (مراجعات، أسعار، مواعيد)، بيانات عامة (تعداد، لوائح تنظيمية).
2. **Jinja2 template + Python pandas:** البيانات هي المنتج، والقالب مجرد عارض. لا تولّد نصًا بالـ LLM لكل صفحة؛ ولّد جدولًا من البيانات المهيكلة ثم أدخل جملًا شرطية.
3. **Quality Gate:** فحص آلي للتشابه (cosine similarity > 0.85 = رفض)، عدد الحقائق الفريدة، وجود كيان الصفحة في العنوان والـ H1 والـ schema.
4. **Publish as drafts** عبر WordPress REST API (Application Passwords)، وليس XML-RPC (مهجور منذ 2014).

### 3.2 Edge SEO: Cloudflare Workers كطبقة تحكم

- حقن Schema بدون لمس السيرفر: Worker يعدل HTML response، يضيف JSON-LD Product/FAQPage، ويحذف noindex الموروث من بيئة staging.
- إدارة التحويلات: 301/302 على الحافة مع الاحتفاظ بـ query strings، أسرع من .htaccess وأقل عرضة لأخطاء Nginx.
- A/B Testing للـ SEO: Worker يقدم نسختين من `<title>`/meta description لمجموعات مختلفة من Googlebot (بحذر شديد؛ لا تفعلها للمحتوى الأساسي).
- IndexNow من الحافة: عند تحديث KV أو D1، أطلق Worker يرسل URL إلى IndexNow وGoogle Indexing API بالتوازي.
- **تحذير:** بعض Workers تؤدي إلى 429 بسبب مشاركة IP الخروج في الخطط المجانية/المشتركة. استخدم relay أو خطة Workers Paid مع egress مخصص.

### 3.3 Internal PageRank Sculpting بـ NetworkX

- استخرج كل الروابط الداخلية عبر الزحف (Screaming Frog / advertools).
- أنشئ `nx.DiGraph()`، احسب `nx.pagerank(G, alpha=0.85)`.
- قارن ترتيب الصفحات بـ PageRank الداخلي مع ترتيبها في GSC (clicks/impressions). الصفحات ذات PageRank داخلي عالٍ لكن أداء منخفض = مشكلة في المحتوى أو النية. الصفحات ذات أداء عالٍ لكن PageRank داخلي منخفض = فرصة سريعة: أضف روابط من صفحات قوية.
- استخدم Reasonable Surfer Model (US8117209B2 / US7716225B1): وزن الرابط ليس موحدًا؛ يعتمد على احتمال النقر. الروابط في المحتوى الأساسي أهم من روابط الفوتر/الشريط الجانبي، والروابط السياقية داخل الفقرة أهم من «روابط ذات صلة» أسفل الصفحة.

---

## المحور 4: سيو الصور العميق، Google Lens، وGoogle Discover

### 4.1 كيف يقرأ Lens الصورة فعليًا

Google Lens يعالج الصورة عبر طبقات: (أ) كشف الأشياء والنصوص (OCR)، (ب) مطابقة بصرية مع فهرس الصور، (ج) استخراج الكيانات من النص داخل الصورة، (د) ربطها بسياق الصفحة والبيانات الوصفية. في 2026، Lens يعالج أكثر من 20–27 مليار استعلام بصري شهريًا.

**التطبيق المتقدم:**

- **IPTC وليس EXIF فقط:** املأ Title، Keywords، Copyright، Caption داخل ملف الصورة عبر ExifTool. Google يستخدم IPTC لاستخراج بيانات أكثر مما يستخرجه من EXIF، وعند التعارض بين IPTC/EXIF وبيانات الصفحة المهيكلة، البيانات المهيكلة في الصفحة هي المرجحة.
- **C2PA Content Credentials:** للصور المولدة أو المعدلة بالAI، أضف C2PA وIPTC digital source type. Google تعرضها في “About this image”؛ الصور التي تدّعي الواقعية دون إفصاح قد تُخفَّض ثقتها.
- **النص البديل ليس «وصفًا»، بل «إجابة»:** اكتب alt كجملة تحتوي الكيان + الخاصية + السياق («مخطط تدفق IndexNow عبر Cloudflare Worker يوضح إرسال URL إلى Google Indexing API»)، لا «صورة توضيحية».

### 4.2 Google Discover: خوارزمية «الاهتمام المتوقع»

Discover لا ينتظر استعلامًا؛ يبني نموذج اهتمام لكل مستخدم. النقاط المؤكدة من تحليل الكود:

- كل كيان في Knowledge Graph له entity score من 0 إلى 1 لكل قارئ على حدة، وينخفض بمرور الوقت.
- سجل القراءة يفسر 63% من الإشارة، مقابل 4% للاهتمامات المعلنة، والكيان يكون بمستوى تفصيلي لا يزامنه Chrome.
- tombstoning: المحتوى المرفوض على مستوى الناشر أو الـ URL يُستبعد نهائيًا، وليس مجرد تخفيض.

**الشروط التقنية الدنيا للظهور ببطاقات كبيرة:**

- `max-image-preview:large` في `<meta name="robots">` أو X-Robots-Tag.
- صور بعرض 1200px على الأقل (وليس 1200px ارتفاعًا)؛ الصفحات التي تحقق ذلك تسجل CTR أعلى بنسبة 45% في بيانات 2026.
- Organization JSON-LD مع sameAs، وArticle مع author وdatePublished وdateModified.
- العنوان: ليس clickbait، بل «كيان + حدث/تغيير + فائدة»؛ Discover يعاقب العناوين التي لا يطابق محتواها العنوان.

**استراتيجية Discover المتقدمة:** ابنِ «سلاسل كيانات» — صفحة رئيسية عن الكيان (مثل “Edge SEO”)، وصفحات فرعية لكل كيان مرتبط (Cloudflare Workers، IndexNow، Vercel Middleware). عندما يقرأ المستخدم صفحة فرعية، يرتفع entity score للكيان الأم، وتزيد احتمالية ظهور الصفحة الرئيسية لاحقًا. لا تنشر كل يوم؛ انتظام النشر أهم من الحجم.

---

## المحور 5: علم نفس الإغراء الرقمي وخوارزميات الاحتفاظ (Neuro-UX)

### 5.1 بيانات Baymard القاتلة للجوال

- معدل ترك سلة الجوال: 79.8% مقابل 67.1% لسطح المكتب (Baymard/Contentsquare 2025–2026).
- لوحة المفاتيح في الوضع العمودي تغطي نحو نصف الشاشة؛ ما يتبقى: label + field + error + button.
- متوسط checkout به 11.3 حقلًا بينما يكفي 8.
- 63% من مواقع الجوال rated “mediocre or worse” في Checkout UX 2025؛ التغييرات التصميمية قد ترفع التحويل حتى 35% لموقع تجارة إلكترونية كبير.

### 5.2 Fogg Behavior Model (B=MAP) على صفحة الهبوط

السلوك يحدث عندما تتقاطع الدافعية (M) والقدرة (A) والمحفز (P) في اللحظة نفسها. على الجوال:

- ارفع القدرة بدلًا من رفع الدافعية: قلل الحقول، استخدم `inputmode="numeric"`، `autocomplete`، زر «اطلب الآن» ثابت أسفل الشاشة، وguest checkout افتراضي.
- المحفز لا يكون «اشترك الآن»، بل «احسب تكلفتك في 30 ثانية» — أداة صغيرة تبدأ تفاعلًا منخفض التكلفة.

### 5.3 Hooked Model (Trigger → Action → Variable Reward → Investment)

- **Trigger خارجي:** إشعار/بريد «نتيجتك جاهزة» بعد استخدام الحاسبة.
- **Action:** خطوة واحدة بسيطة (إدخال رقم، اختيار خيار).
- **Variable Reward:** نتيجة غير متوقعة جزئيًا («توفيرك المحتمل 18–34%»، وليس رقمًا ثابتًا).
- **Investment:** يخزن المستخدم بياناته/تفضيلاته، فيصبح الانتقال إلى الخطوة التالية أرخص ذهنيًا.

### 5.4 Cognitive Fluency وMicro-Commitments

- تسلسل «نعم الصغيرة»: ابدأ بسؤال سهل («هل تستخدم Cloudflare؟ نعم/لا»)، ثم سؤال متوسط («كم Worker لديك؟»)، ثم الطلب الكبير (بريد/شراء). كل «نعم» يقلل مقاومة الطلب التالي.
- تقليل الحمل المعرفي: لا تعرض 7 خيارات في آن واحد؛ استخدم progressive disclosure (خياران، ثم خياران فرعيان).
- التمرير: لا تجعل الصفحة «جدار نص». ضع عنصر تفاعلي (حاسبة/اختبار/مخطط) كل 600–800 بكسل على الجوال. NN/g يؤكد أن التمرير ليس المشكلة؛ المشكلة هي فقدان السياق أثناء التمرير.

### 5.5 ما يجب حذفه فورًا من نماذج الجوال

- placeholder فقط بدون label — يختفي عند الكتابة ويسبب أخطاء إدخال.
- error يظهر أعلى الصفحة بينما الحقل أسفل الشاشة — المستخدم لا يراه.
- date picker افتراضي بدلًا من إدخال نصي منسق — بطيء ومربك.
- captcha قبل أي تفاعل — يقتل القدرة (Ability) قبل أن تبدأ.

---

## المحور 6: التكتيكات غير المعلنة، دراسات الحالة، والدفاع

### 6.1 Brand Search Stimulation (رمادي/أبيض حدّي)

الآلية: زيادة البحث عن اسم العلامة التجارية عبر حملات إعلانية، حملات بريدية، أو PR، ما يرفع `chromeInTotal` وNavBoost للكيان. التصنيف: Grey-Hat إذا كان البحث مُصنَّعًا (بوتات/حسابات مأجورة)؛ White-Hat إذا كان نتيجة حملة علامة حقيقية. **الحماية:** راقب branded impressions في GSC؛ الارتفاع المفاجئ في بحث العلامة مع CTR منخفض قد يشير إلى تلاعب منافس أو إلى حملة غير مستهدفة.

### 6.2 Entity Stacking (رمادي عالي المخاطرة)

الآلية: إنشاء كيانات متعددة (صفحات sameAs، ملفات أعمال، منشورات) حول نفس العلامة التجارية لزيادة كثافة الكيان في Knowledge Graph. التصنيف: Grey-Hat إذا كانت الكيانات وهمية أو غير مترابطة واقعيًا. **الحماية:** لا تعتمد على sameAs فقط؛ اربط الكيان ببيانات خارجية قابلة للتحقق (سجل تجاري، Wikidata، مراجعات موثقة).

### 6.3 Parasite/Barnacle SEO (رمادي/أسود)

الآلية: استغلال سلطة منصات خارجية (مواقع مراجعات، منتديات، منصات محتوى) لترتيب صفحات «مستضافة» عن علامتك. التصنيف: Grey-Hat إذا كانت الصفحات ذات قيمة؛ Black-Hat إذا كانت صفحات رقيقة تستغل سلطة المضيف. **الحماية:** راقب من يرتب على كلماتك المفتاحية في نطاقات خارجية؛ إذا وجدت صفحة parasite تنتحل علامتك، أرسل DMCA أو إبلاغ للمنصة، وابنِ محتوى أوليًا أقوى على نطاقك.

### 6.4 Negative SEO: هجوم 1,037 نطاقًا وReverse SEO

تحليل هجوم 2026 كشف عملية Black-Hat تعمل منذ 2018، استخدمت 1,037 نطاقًا في backlink profile، والاستجابة الفورية كانت disavow لهذه النطاقات. لكن disavow يعالج العَرَض فقط. “Reverse SEO” (714 حملة كبت موثقة) يكشف أن Entity Disambiguation هو العامل الحاسم: Google لا يرتب سلاسل، بل كيانات، والهجوم الناجح يخلق كيانًا منافسًا ملتبسًا مع كيانك.

**الدفاع العملي:**

1. **مراقبة الكيان قبل الكلمة:** ابحث عن اسم علامتك في Google Knowledge Panel وPeople Also Ask وRelated searches. ظهور كيان غريب مرتبط باسمك = إنذار مبكر.
2. **Typosquats:** سجّل النطاقات القريبة من علامتك (أحرف مبدلة، امتدادات مختلفة)، أو راقب تسجيلها عبر خدمات مثل dnstwist.
3. **Disavow استباقي:** لا تنتظر العقوبة. راجع backlink profile شهريًا، وابنِ قائمة disavow للنطاقات ذات spam score العالي وanchor text غير ذي صلة.
4. **Entity Pre-emption:** أنشئ محتوى أوليًا قويًا لكل كيان قد يستهدفه المنافس (اسم المنتج، اسم المؤسس، اسم التقنية). صفحة الكيان على نطاقك يجب أن تكون المصدر الأول الذي يربطه Google بالكيان.

---

## المحور 7: كنز الأدوات المخفية ومستودعات GitHub

| الأداة / المستودع | الوظيفة الدقيقة | الرابط |
|---|---|---|
| `slamer59/mcp-seo` | MCP server لتحليل SEO، PageRank داخلي عبر Kuzu graph DB، تحليل بنية الروابط الداخلية | github.com/slamer59/mcp-seo |
| `vedangvatsa/aistandards` | مرجع كامل لملفات وبروتوكولات AI discoverability: llms.txt, agents.json, ai.txt, brand.txt, MCP, JSON-LD | github.com/vedangvatsa/aistandards |
| `sethblack/python-seo-analyzer` | زاحف Python يحلل بنية الموقع، يحصي الكلمات، ويحذر من مشكلات SEO التقني | github.com/sethblack/python-seo-analyzer |
| `AlizaibHassan/programmatic-seo-page-builder` | نموذج Programmatic SEO مع Data Test وJinja2 (للمراجعة، لا للتشغيل المباشر) | github.com/AlizaibHassan/programmatic-seo-page-builder |
| Internal Link Equity Modeling (Saizul Amin) | دليل Python NetworkX لحساب PageRank الداخلي وتحديد الصفحات اليتيمة وتوجيه الـ crawl equity | saizulamin.com (دليل تطبيقي) |
| ExifTool | حقن IPTC/EXIF دفعة واحدة في الصور؛ الأداة الأكثر موثوقية لبيانات الصور الوصفية | exiftool.org |
| `advertools` | زحف، تحليل sitemap، استخراج robots.txt، وتحليل SERP بـ Python (مناسب لتحليل المنافسين) | github.com/eliasdabbas/advertools |
| `dnstwist` | كشف Typosquats والنطاقات المشابهة لعلامتك التجارية | github.com/elceef/dnstwist |
| Cloudflare Workers + IndexNow/Indexing API | إرسال فوري للـ URL عند النشر، مع تخزين Token في Redis؛ أمثلة كود في smallseoengine.com | developers.cloudflare.com/workers/ |
| `hexdocs.pm/google_api_content_warehouse` | مرجع API المسرب كاملًا (CompositeDoc, PerDocData, CompressedQualitySignals) — للبحث الأكاديمي والهندسي | hexdocs.pm/google_api_content_warehouse |

---

# 3. مصفوفة التأثير مقابل الجهد (Impact vs. Effort)

| الترتيب | التكتيك | التأثير | الجهد | التصنيف | ملاحظة |
|---:|---|---|---|---|---|
| 1 | إصلاح checkout الجوال: تقليل الحقول من 11.3 إلى 8، إضافة guest checkout، وإصلاح error أسفل الحقل | مرتفع جدًا (حتى +35% تحويل) | منخفض–متوسط | White-Hat | ابدأ بـ Baymard’s 8 fixes قبل أي «إعادة تصميم» |
| 2 | إضافة `max-image-preview:large` + صور 1200px+ + Organization/Article JSON-LD | مرتفع (CTR +45% في Discover) | منخفض جدًا | White-Hat | يمكن تنفيذه عبر Edge Worker دون لمس القالب |
| 3 | Data Test لـ Programmatic SEO: 3 حقائق فريدة لكل صفحة قبل التوليد | مرتفع (تجنب عقوبة جماعية) | متوسط | White-Hat | يمنع 80% من مخاطر scaled content abuse |
| 4 | Query Fan-Out Coverage: بناء صفحة/قسم لكل عقدة فرعية عالية القيمة | مرتفع (استشهادات AI) | متوسط–مرتفع | White-Hat | استخدم QF-GEO كإطار تدقيق |
| 5 | تفعيل IndexNow + Google Indexing API عبر Cloudflare Worker مع Token caching | متوسط–مرتفع (فهرسة 2–15 دقيقة) | منخفض | White-Hat | لا ترسل كل تعديل؛ فقط المحتوى الأساسي |
| 6 | حقن IPTC في كل الصور (Title, Keywords, Copyright) | متوسط (بحث صور/Lens) | منخفض | White-Hat | ExifTool دفعة واحدة |
| 7 | Internal PageRank Sculpting بـ NetworkX + Reasonable Surfer weights | متوسط (توجيه equity) | متوسط | White-Hat | أعد الحساب بعد كل تغيير كبير في الروابط |
| 8 | `llms.txt` + `Accept: text/markdown` + MCP server | متوسط (تجهيز للوكلاء) | متوسط | White-Hat | ليس إشارة ترتيب مؤكدة، لكنه يقلل تكلفة الاسترجاع |
| 9 | Entity Pre-emption ومراقبة Typosquats وDisavow استباقي | متوسط–مرتفع (حماية) | منخفض–متوسط | White-Hat (دفاعي) | استخدم dnstwist شهريًا |
| 10 | Brand Search Stimulation عبر حملات حقيقية | متوسط | مرتفع (ميزانية) | Grey-Hat (إذا مُصنَّع) | راقب branded CTR؛ التلاعب به مكشوف في NavBoost |
| 11 | Entity Stacking عبر sameAs متعدد | غير مؤكد | متوسط | Grey-Hat عالي المخاطرة | قد يضر siteFocusScore إذا كانت الكيانات غير مترابطة |
| 12 | Parasite/Barnacle SEO على منصات خارجية | غير مستدام | متوسط | Grey-Hat/Black-Hat | عرضة للإزالة؛ لا تبنِ عليه استراتيجية طويلة |

---

# 4. قائمة المصادر والأدوات (قابلة للمراجعة المباشرة)

## تسريبات API ووثائق قضائية

- تحليل Hobo: hobo-web.co.uk/wp-content/uploads/Hobo-Technical-SEO.pdf — تفاصيل CompressedQualitySignals, Twiddlers, SegIndexer.
- Mojodojo: mojodojo.io/blog/googleapi-content-warehouse-leak-an-ongoing-analysis — OriginalContentScore, uacSpamScore, PerDocData.
- Resoneo: think.resoneo.com/navboost-glue/ — 137 schema، 789 حقلًا، حقول NavBoost/Glue.
- FindLaw: قضية UNITED STATES v. GOOGLE LLC (2025) — إشارات “popularity as measured by user intent” وChrome visit data.

## براءات اختراع

- Information Gain: “Contextual Estimation of Link Information Gain” (فُiled 2018، ganted 2022/2024).
- Query Fan-Out: US12158907B1 (Thematic Search).
- Reasonable Surfer: US8117209B2 / US7716225B1 (Jeffrey Dean et al.).
- Visual Search / Entity Extraction: براءات Google Vision/Lens (راجع patents.google.com بمصطلحات visual search entity extraction).

## أوراق وأبحاث

- GEO: arxiv.org/html/2311.09735v3 (GEO: Generative Engine Optimization).
- QF-GEO: zenodo.org/records/22096956 — Query Fan-Out Graph وQFCP.
- Baymard Institute: baymard.com — Checkout UX 2025، معدلات الترك، حقول النماذج.

## مستودعات GitHub

- vedangvatsa/aistandards — مرجع AX وllms.txt.
- slamer59/mcp-seo — MCP SEO مع PageRank/Kuzu.
- sethblack/python-seo-analyzer — زاحف SEO بـ Python.
- AlizaibHassan/programmatic-seo-page-builder — نموذج pSEO مع Data Test.

## أدوات Edge/Indexing

- smallseoengine.com/blog/indexnow-vs-google-indexing-api — كود Cloudflare Worker + Indexing API v3 + Token caching.
- blckalpaca.at — Edge SEO مع Cloudflare Workers وIndexNow.

---

# 5. تحذير الفجوات (Gaps & Uncertainties)

1. **llms.txt كإشارة ترتيب:** لا يوجد دليل رسمي من Google أو OpenAI أو Anthropic أنه يُستخدم في الترتيب أو الاستشهاد. هو بروتوكول مقترح تتبناه أدوات، ودراسات الحالة المتاحة فردية وغير مضبوطة. صنّفه كـ «ممارسة ناشئة غير مؤكدة»، لا كحقيقة.
2. **تأثير C2PA على ترتيب الصور:** Google تعرض البيانات الوصفية وتستخدمها في “About this image”، لكن لا يوجد تأكيد أن C2PA يمنح boost في الترتيب. فرضية ميدانية.
3. **أرقام Discover (63% سجل قراءة، 4% اهتمامات):** مصدرها تحليل كود غير رسمي (1492.vision / blogdumoderateur). الأرقام متسقة عبر مصادر متعددة، لكنها ليست وثيقة Google رسمية. تعامل معها كتقديرات قوية، لا كحقائق مطلقة.
4. **siteFocusScore كعقوبة:** التسريب يصفه كمقياس تخصص، وليس كعقوبة. تحويله إلى «كلما زاد التخصص زاد الترتيب» تبسيط غير مؤكد. العلاقة ارتباطية في أفضل تقدير.
5. **Google Indexing API v3 لكل المحتوى:** الاستخدام الشائع يخالف النطاق الرسمي (JobPosting/BroadcastEvent). قد يعمل حاليًا، لكن لا يوجد ضمان باستمراره أو بعدم فرض قيود. لا تبنِ عليه بنية تحتية حرجة.
6. **Brand Search Stimulation وEntity Stacking:** التصنيف Grey-Hat مبني على مخاطر العقوبات، وليس على أدلة قضائية مباشرة على عقوبة محددة لهذه التكتيكات. فرضيات ميدانية عالية المخاطرة.

---

## الخلاصة التنفيذية

أفضل عائد فوري ليس «تحسين SEO»، بل إصلاح تسريب التحويل على الجوال (Baymard) + هندسة فهرسة على الحافة (IndexNow/Indexing API) + تغطية Query Fan-Out بمحتوى أصيل يملأ فجوة Information Gain — والباقي طبقات تزيد العائد أو تحمي ما بنيته.
