# المذكرة الاستخبارية الشاملة (Master Technical Dossier)

**الموضوع:** الآليات المخفية المدعومة بالأدلة لتصدُّر موقع ترويجي في Google Search، ومحركات الذكاء الاصطناعي (AI Overviews وLLMs)، وبحث الصور (Google Images & Lens)، وGoogle Discover، مع تعظيم التحويل على الهواتف.

**تاريخ الإصدار:** 26 نوفمبر 2026.

**المنهج:** بحث باللغة الإنجليزية على المصادر الأصلية ثم تسليم عربي. المصادر أولية: براءات Google، اشهادات محاكمة DOJ، تحليلات تسريب Google Content Warehouse API، أوراق arXiv، وثائق Google الرسمية، أبحاث Baymard وNN/g، دراسات حالة ميدانية، ومستودعات GitHub حية.

**قاعدة التصنيف:** كل تكتيك مصنّف: White-Hat آمن، أو Grey-Hat عالي المخاطرة، أو Black-Hat لا يُنفّذ.

---

## الملخص التنفيذي: أخطر 10 اكتشافات

**1) النقرات إشارة ترتيب مثبتة قضائياً.** شهادة Pandu Nayak تحت القسم في محاكمة US v. Google أكدت أن NavBoost "من أهم الإشارات"، وأنه يعيد ترتيب نتائج الويب بناءً على النقرات خلال نافذة دوّارة 13 شهراً، مقسّمة حسب الجغرافيا ونوع الجهاز. المصادر: [Hobo-Web](https://www.hobo-web.co.uk/google-vs-doj/)، [Mission Growth](https://missiongrowth.io/blog/navboost)، [نص المحاكمة PDF](https://thecapitolforum.com/wp-content/uploads/2023/10/101823-USA-v-Google-PM.pdf).

**2) جودة آخر نقرة أهم من كمية النقرات.** التسريب يعرّف الحقول clicks و goodClicks و badClicks و lastLongestClicks. الملاحظة الدقيقة: goodClicks و badClicks بلا وصف داخل السكيما، بينما lastLongestClicks فقط تحمل وصفاً موثقاً، وهي مؤشر الإشباع النهائي للمهمة. المصدر: [Szymon Slowik](https://www.szymonslowik.com/navboost/).

**3) خط أنابيب الترتيب متعدد الطبقات.** التقييم الابتدائي في Mustang (الأسّور)، ثم طبقات إعادة ترتيب اسمها Twiddlers (منها FreshnessTwiddler و QualityBoost)، ثم يُحسم الخرج في Superroot. المصادر: [Hobo-Web](https://www.hobo-web.co.uk/the-google-content-warehouse-leak-2024/)، [navboost.com](https://navboost.com/google-api-leak/).

**4) عقوبتان مسرّبتان بالاسم.** داخل وحدة CompressedQualitySignals تُخزن siteAuthority (quality_nsr.SiteAuthority، مطبقة في نظام Q*) و pandaDemotion و navDemotion. المصادر: [iPullRank](https://ipullrank.com/google-algo-leak)، [Hobo-Web](https://www.hobo-web.co.uk/the-google-content-warehouse-leak-2024/).

**5) سمات المحتوى الرقيق حية وحسابية.** من التسريب: originalContentScore (0-127 للصفحات القصيرة)، siteFocusScore (عقوبات تشتّت المواضيع)، clutterScore (عقوبات الفوضى على مستوى الموقع). المصادر: [iPullRank](https://ipullrank.com/google-algo-leak)، [Mojo Dojo](https://mojodojo.io/blog/googleapi-content-warehouse-leak-an-ongoing-analysis)، [Hobo-Web E-E-A-T](https://www.hobo-web.co.uk/eeat/).

**6) الـ Sandbox موجود باسم تقني.** وصف hostAge في السكيما: "to sandbox fresh spam in serving time". المصدر: [SERanking](https://seranking.com/blog/seo-news-google-api-data-leak/).

**7) براءة Information Gain هي الخريطة لتجاوز المتصدر.** براءة US11354342B2 (Contextual estimation of link information gain) تحسب المعلومة الإضافية التي تقدمها مقابل ما شاهده المستخدم سابقاً، وتُستخدم في إعادة الترتيب والمساعدات. المصدر: [Google Patents](https://patents.google.com/patent/US11354342B2/en).

**8) بحث الذكاء التوليدي مقاس عددياً.** ورقة GEO (arXiv 2311.09735، KDD 2024) على 10,000 استعلام: الاقتباسات والإحصاءات والمصادر رفعت الظهور حتى +40%، وحتى +37% على Perplexity الحقيقية، بينما حشو الكلمات خفّض الظهور. المصدر: [arXiv](https://arxiv.org/abs/2311.09735).

**9) سطر HTML واحد بقدر حملة إعلانية.** إضافة `<meta name="robots" content="max-image-preview:large">` رفعت نسبة النقر 79% في حالة Kirbie's Cravings و332% في النقرات خلال 6 أشهر لحساب Istoé (حالتان رسميتان من Google). المصدر: [Google Case Study](https://developers.google.com/search/case-studies/large-images-case-study).

**10) الروابط الداخلية لا توزع القوة بالتساوي.** براءة Reasonable Surfer (أُودعت 2004 وصدرت 2010): قيمة الرابط تتغير بحسب موقعه وحجم خطه ولونه وطول نصه وسياقه. المصادر: [Search Engine Land](https://searchengineland.com/seo-implications-of-googles-reasonable-surfer-patent-44222)، [SEO by the Sea](https://www.seobythesea.com/2010/05/googles-reasonable-surfer-how-the-value-of-a-link-may-differ-based-upon-link-and-document-features-and-user-data/).

---

## المحور 1: خوارزميات الترتيب والفهرسة

### 1.1 NavBoost و Glue

الآلية الموثقة:
- NavBoost نظام إعادة ترتيب (re-ranking) وليس نظام تقييم أولي. لن يدخل صفحتك فيه إلا بعد اجتياز التقييمها الأساسي.
- نافذة 13 شهراً دوّارة، مع فصل الإشارات حسب الجغرافيا ونوع الجهاز. هذا يفسر اختلاف ترتيب الموقع نفسه بين الدول والأجهزة.
- قنوات البيانات تشمل Chrome وtoolbar. أسماء مثل chrome_trans_clicks ظهرت في ملفات المحكمة ([Hobo-Web](https://www.hobo-web.co.uk/google-vs-doj/)).
- Glue يدير إشارات كل عناصر SERP الأخرى غير نتائج الويب (باقات الصور، الرسوم، عناصر المعرفة).

خطوات التطبيق (White-Hat):
1. صمّم الصفحة لترعى "الإشباع الواحد": إجابة واضحة مبكراً، ثم تفصيل، ثم CTA يكمل المهمة (شراء، تواصل، تحميل). هذا يرفع lastLongestClicks ويمنع badClicks.
2. لا تدفع المستخدم للنقر على نتيجتك ثم العودة سريعاً إلى نتائج البحث؛ الإجابة الواضحة وقيمة المضمون تمنع badClicks.
3. راقب في Google Search Console صفحات هبطت نسبة نقرها بعد موجة تحديث؛ انخفاض مستمر يعني أن الزوار يعودون سريعاً ويعاقب NavBoost موضعك تدريجياً.

### 1.2 Twiddlers

الآلية: طبقات إعادة ترتيب بين Mustang وSuperroot. أمثلة مسرّبة: FreshnessTwiddler و QualityBoost ([navboost.com](https://navboost.com/google-api-leak/)).
التكتيك:
1. التحديث ذو معنى فقط عند إضافة قيمة جديدة: بيانات حديثة، جداول، مصادر. تحديث التواريخ الشكلي لا يفيد لأن FreshnessTwiddler مبني على مقارنة محتوى فعلية.
2. قلل "التلميحات المساعدة" الصغيرة: موقع واضح التخصص (siteFocusScore مرتفع) يتحسن في Twiddlers أكثر من موقع هجين.

### 1.3 Information Gain: التطبيق العملي

1. لكل سؤال مستهدف، راجع نتائج Top 5 في Google وسجّل كل حقائقه وأرقامه وترتيبه.
2. احسب الفجوة: ما الغائب من جداول المقارنة، ودراسات الحالة، والإحصاءات الميدانية الأصيلة، والزوايا الحديثة.
3. املء الفجوة كمعلومة "إضافية" على مستوى البند (item) لا مجرد الصفحة؛ وهذا ما تفهمه البراءة في حساب المعلومة الإضافية ([Google Patents](https://patents.google.com/patent/US11354342B2/en)).
4. سجّل البيانات الجديدة بصيغة أرقام قابلة للاقتباس (أعداد، نسب، تواريخ) لأن أنظمة RAG تفضل الإحصاءات القابلة للنقل.

### 1.4 تسريع الفهرسة

- IndexNow يسرّع Bing وYandex بشكل حقيقي؛ 17% من نقرات Bing الجديدة قد تمر عبر IndexNow، أما Google لا يدعمها ([Rank Realm](https://www.rankrealm.io/post/what-is-indexnow-and-how-does-it-help-with-seo-2025)).
- Google Indexing API رسمي فقط لأنواع JobPosting وLivestream؛ محاولات استخدامها لأنواع صفحات أخرى تصنف عملاً خارج الدعم الرسمي بمخاطر، وتُدرج هنا للمعرفة فقط ([CrawlWP](https://crawlwp.com/indexnow-vs-google-indexing-api-vs-sitemaps/)).
- Sitemap XML: اجعل حقل lastmod تاريخ تغيير حقيقي فقط؛ التواريخ المصطنعة بلا تغيير فعلي تُهمل في أنظمة الترتيب.
- Crawl Budget Engineering: الوسائط الثقيلة والتجارات القوالبية (سلاسل params، ملفات كبيرة) قد تستهلك 40-50% من ميزانية الزحف؛ قللها لتحصل الصفحات المهمة على طاقة زحف أكبر، وعلماً أن سرعة الخادم حدد أولوية الزحف (تصريح Gary Illyes، 2025) ([KeyGroup](https://key-g.com/blog/website-indexing-using-google-indexing-api-and-yandex-indexnow), [Content Whale](https://content-whale.com/us/blog/seo-tactics-declining-crawl-rates/)).
- Server Log Analysis: المصدر الوحيد الحقيقي لمعرفة سلوك Googlebot الفعلي لكل URL (آخر زحف، التردد، حالة HTTP، زمن الاستجابة)؛ الفلترة عبر user-agent وربط النتائج بـ GSC تكشف الصفحات المهملة، ثم تمنح الصفحات المهمة روابط داخلية من الصفحات القوية.
- Edge caching: تقديم صفحات المهمّة من كاش الحواف يقلل زمن استجابة الزحف ويرفع تواتر مرور Googlebot على المحتوى الحديث ([Cloudflare](https://blog.cloudflare.com/diving-into-technical-seo-cloudflare-workers/)).

### 1.5 siteAuthority
ظهرت في التسريب صفتها: quality_nsr.SiteAuthority وتُطبق في نظام Q* ([iPullRank](https://ipullrank.com/google-algo-leak)). هذا يتناقض مع نفي Google المتكرر لوجود "site authority". التكتيك: بناء السلطة عبر Digital PR والإشارات الإعلامية على مستوى الكيان (Entity) بدلاً من ملاحقة صفحة صفحة.

---

## المحور 2: سيو الذكاء الاصطناعي (GEO / AEO / RAG)

### 2.1 أرقام ورقة GEO

ورقة GEO: Generative Engine Optimization (Princeton، Georgia Tech، Allen Institute، IIT Delhi؛ arXiv 2311.09735؛ KDD 2024) اختبرت 9 تحسينات على 10,000 استعلام عبر GEO-bench:
- Quotation Addition: إثراء أفضل (نحو 22% تحسين في Perplexity على مؤشر Position-Adjusted Word Count).
- Cite Sources + Statistics Addition: تحسينات تصل +9% و +37% على المؤشرين، ووصل الظهور حتى +40% في المحركات التوليدية ([arXiv PDF](https://arxiv.org/pdf/2311.09735), [arXiv HTML](https://arxiv.org/html/2311.09735v3)).
- Keyword Stuffing: خفّض الظهور في المحركات التوليدية.

طرق التطبيق مرتبة بالأثر:
1. أدرج إحصاءات محددة بأرقام (نسب، مبالغ، تواريخ) بدلاً من وصف عام.
2. اقتبس مقاطع قصيرة دقيقة من مصادر موثوقة.
3. اذكر مصادر صريحة في كل فقرة حجة.
4. اكتب بلغة سلسة مباشرة (Fluency Optimization) وتعريفات مبسطة.
5. أضف مصطلحًا تقنيًا خاصًا بقطاعك (Technical Terms) ومفردات فريدة.

### 2.2 Query Fan-Out

- Google AI Mode وAI Overviews قد يفكّك السؤال الواحد إلى عدة استعلامات فرعية ثم يجمع النتائج ([Digiday](https://digiday.com/media/wtf-is-query-fan-out-in-googles-ai-mode/), [Marie Haynes](https://www.mariehaynes.com/ai-mode-query-fan-out/)).
- تحليل Ahrefs لبراءات Google يحدد 7 أنواع للاستعلامات الفرعية ([Surfer](https://surfer.ai/blog/query-fan-out/)), وبراءات AI Mode تصف مجموعات مصادر مستقلة تجمع ثم تُقارن بدرجات ثقة ([Chad Wyatt](https://chad-wyatt.com/ai/how-google-ai-mode-selects-sources/)).
- التطبيق: قسّم صفحتك إلى كتل sub-intent: كل كتلة سؤال فرعي مع إجابة ذاتية الاكتفاء (self-contained) مدعومة بمصدر. هذا يجعل أي كتلة من صفحتك مرشحة لاسترداد أي استعلام فرعي يولّده الـ fan-out.

### 2.3 Semantic Chunking و Reranking

- أبحاث 2025-2026 (arXiv) تؤكد أن طريقة تقسيم الوثيقة (chunking) تحدد جودة الاسترجاع في RAG؛ التقسيم الثابت بالحروف أضعف من التقسيم الدلالي (semantic chunking) الذي يحترم حدود الأفكار ([Adaptive Chunking](https://arxiv.org/pdf/2603.25333), [Semantic Chunking & Hybrid Retrieval](https://arxiv.org/html/2611.08498)).
- القياس بين الاستعلام والكتلة يتم بألفة جيب التمام (Cosine Similarity) في فضاء embeddings، ثم يعاد ترتيب النتائج عبر reranker يقيّم الصلة السياقية ([Reconstructing Context](https://arxiv.org/pdf/2504.19754)).
- التطبيق: بنية صفحة بفقرات قصيرة (50-150 كلمة) تحت عنوان واضح، كل فقرة تجيب سؤالاً واحداً كاملاً وبتسمية مطابقة لصيغة السؤال البشري.

### 2.4 معايير الوكلاء الناشئة

- llms.txt: رفضه Google رسمياً (Gary Illyes، يوليو 2025) ووصفه Mueller بميزة meta keywords المنسية؛ ولا مزوّد AI كبير أعلن اعتماده في الإنتاج، وتبنّيه بين المواقع الكبرى نحو 8.8% فقط ([Limy](https://limy.ai/blog/llms-txt-in-2026-the-full-guide), [Agents Welcome](https://agentswelcome.dev/state-of-the-agentic-web)). إضافته غير ضارة لكنها ليست إشارة مرتبة.
- RSL (Really Simple Licensing، أُطلق 10 سبتمبر 2025): طبقة ترخيص للزحف والاستخدام؛ أنظمة وصول الوكلاء تتجه من المنع/السماح إلى الترخيص المشروط ([Zylos Research](https://zylos.ai/research/2026-07-09-agentic-web-access-standards-llms-txt-crawler-authentication/)).
- WebMCP وبطاقات MCP server: تجارب تجعل الصفحة تسجّل أدوات قابلة للاستدعاء للوكلاء؛ مصنّفة حالياً كتجارب خلف أعلام وليست معياراً مثبتاً ([Agent Experience](https://agentexperience.tech/insights/agent-web-standards/)).
- الأولوية العملية: robots.txt سليم + sitemap دقيق + semantic HTML + بطاقات صفحات واضحة قبل أي معيار تجريبي.

---

## المحور 3: الهندسة الصناعية: Programmatic SEO و Edge SEO و Sculpting

### 3.1 Programmatic SEO بعد سياسة 2024

- سياسة Google (مارس 2024) باسم scaled content abuse تستهدف "توليد عدد كبير من الصفحات بلا قيمة فريدة". خلال موجتها الأولى أزيلت 837 موقعاً بالكامل من الفهرسة ([GrowthEngineer](https://growthengineer.ai/blog/programmatic-seo-google-penalty)).
- دراسة حالة موثقة بأرقام: 512 صفحة برمجية على 18 شهراً مع بيانات أداء حقيقية بعد السياسة ([The Stacc](https://thestacc.com/blog/programmatic-seo-case-study/)).
- Google لا تحظر البرمجة نفسها؛ الحظر على "القيمة الغائبة". سياسة doorway تحظر صفحات نُسخ لتنويع بالكلمات ثم تحول الزائر لمقصد واحد ([SEO-Kreativ](https://www.seo-kreativ.de/en/blog/programmatic-seo/)).

قواعد النجاة:
1. لكل صفحة بيانات فريدة: أسعار، مواصفات، توقيتات، مراجعات، إحصاءات محلية. القالب مشترك، القيمة فردية.
2. فِهرس ما يفيد: استخدم تقرير Google Search Console للصفحات لوقف الفهرسة التلقائية للصفحات بلا طلب (noindex أو إزالة من sitemap).
3. اربط صفحات المجموعة داخلياً (interlinking) بنمط شبكي موضوعي، لا شكل هرمي مسطح لكل الصفحات على الجذر ([72Technologies](https://www.72technologies.com/blog/internal-linking-programmatic-seo-link-graph)).
4. ابدأ 50-100 صفحة تجريبية وقيّم الفهرسة قبل التوسع لآلاف.

### 3.2 Edge SEO (Cloudflare Workers)

- الإطار الرسمي من Cloudflare (بمشاركة SALT.agency، مصطلح Edge SEO يُنسب إليهم): مرحلة الطلب (تعديل URL، إضافة ترويسات) ومرحلة الاستجابة (حقن ترويسات أمان، hreflang، سجلات) دون تغيير الخادم الأصلي ([Cloudflare Blog](https://blog.cloudflare.com/diving-into-technical-seo-cloudflare-workers/)).
- حقن Schema (JSON-LD) على الحواف: حل مشكلة الهيدليس (headless) حيث CMS يبني المحتوى والواجهة تُولّد HTML، فتدخل السكيما عبر Worker بزمن أقل من 50ms ([Andres SEO Expert](https://andresseo.expert/seo/how-programmatic-schema-injection-solves-teachable-api-bottleneck/), [Shopifyseo.pro](https://shopifyseo.pro/blog/edge-rendered-webapplication-schema-injection-using-cloudflare-workers-for-headless-cms-architecture/)).
- تطبيقات أخرى: إدارة التحويلات 301 على الحواف، تنظيف الـ canonicals، إصلاح الأخطاء مؤقتاً قبل نشر تحديث الخادم، اختبارات A/B للعناوين ([The100DollarNetwork](https://the100dollarnetwork.com/blog/edge-seo-cloudflare-workers/)).
- تحذير: أي تعديل على الحواف يجب أن يراه الزحف (Googlebot) بالطريقة نفسها التي يراها الزوار؛ إخفاء المحتوى عن الزحف مع إظهاره للزوار يعد cloaking.

### 3.3 Internal PageRank Sculpting (Graph Theory)

الطريقة الفعلية:
1. صدّر كل الروابط الداخلية من زحف (Screaming Frog CSV) عبر: الصفحة المصدر، الصفحة الهدف، النص، الموضع.
2. حوّلها إلى DiGraph في Python عبر NetworkX ونفّذ nx.pagerank(). هذه قيمة الوثوق الداخلي لكل صفحة ([Briggsby](https://www.briggsby.com/internal-link-analysis-with-python)).
3. قارن Internal PageRank مع نقرات GSC: صفحات قوية داخلياً بلا نقرات = قوة مهدورة على صفحات منخفضة القيمة؛ وصفحات تجذب نقرات خارجية بلا روابط داخلية = صفحات تحتاج تعزيزاً داخلياً ([J2K0000/pagerank-graph](https://github.com/J2K0000/pagerank-graph)).
4. اربط المصفوفة بتيار أهمية (flow importance) لدعم صفحات الربح (صفحات الخدمة أو المنتج) من الصفحات المرجعية.
5. تذكّر براءة Reasonable Surfer: موضع الرابط في الصفحة يحدد القيمة العابرة؛ روابط المنطقة النشطة على الجوال تحمل أكثر من روابط ذيل الصفحة ([SEO by the Sea](https://www.seobythesea.com/2016/04/googles-reasonable-surfer-patent-updated/)).
6. مخطط رسم بياني موثق: إنشاء شبكات موثوقة (hub و spoke) من صفحة محورية بين الصفحات الفرعية: ([ImportSem](https://importsem.com/create-a-topical-internal-link-graph-with-networkx-and-python/)).

---

## المحور 4: سيو الصور، Google Lens، وGoogle Discover

### 4.1 كيف تقرأ Google الصور فعلياً

الآليات الموثقة في البراءات:
- US9098552B2 (Scoring images related to entities): ترتيب الصورة يستمد جودة المورد (resource) الذي يحتويها؛ الصورة على صفحة قوية أفضل ترتيباً ([Google Patents](https://patents.google.com/patent/US9098552)).
- US20110196859A1 (Visual Search Reranking): إعادة ترتيب نتائج الصور بمقارنة الأنماط المرئية بين نتائج مصادر مختلفة ([Google Patents](https://patents.google.com/patent/US20110196859)).
- US8543521B2 (Supervised re-ranking for visual search): إعادة ترتيب الصور استناداً إلى السياق المرئي للنتائج الأولى ([Google Patents](https://patents.google.com/patent/US8543521)).
- براءات Visual Queries: Google تقرأ النص داخل الصورة (OCR) ثم تستخرج الكيانات المسماة من نتائج OCR ([SEO by the Sea](https://www.seobythesea.com/2015/11/google-reading-text-in-images/)).

البيانات الوصفية:
- Google تستخرج IPTC photo metadata وC2PA Content Credentials من الصورة وتوظفها في ميزة "About this image" ([Google docs](https://developers.google.com/search/docs/appearance/structured-data/image-license-metadata)).
- EXIF كإشارة ترتيب: لا دليل أن Google تعتمده ترجيحياً؛ وظيفته حقوق مؤلف وتوثيق الأصل ([CiteMetrix](https://citemetrix.com/the-exif-myth-image-metadata-for-seo-ai-search/)).
- تحذير: مسارات تحسين الصور (مثل Cloudflare Polish) قد تمحو كل الـ metadata ذات الصلة؛ تأكد أن مسار الصور يحفظ IPTC وC2PA ([AWR](https://www.advancedwebranking.com/seo/technical-seo-for-images)).

### 4.2 تكتيكات الصور المثبتة

1. أضف `<meta name="robots" content="max-image-preview:large">` لكل صفحة مقالات: 79% CTR و332% نقرات في حالتي Google الرسميتين ([Google Case Study](https://developers.google.com/search/case-studies/large-images-case-study)).
2. صورة واحدة قوية لا 20 ضعيفة: 1200px عرض كحد أدنى، نسبة 16:9 أو 4:3، صيغة WebP/AVIF ([Happymedia](https://happymedia.rs/en/blog-google-discover-optimization)).
3. السياق النصي المحيط بالصورة في HTML (الفقرة السابقة، عنوان القسم، التسمية التوضيحية) هو أقوى إشارة ترتيب للصورة؛ ضع كل صورة في كتلة نصية تصفها بدقة.
4. اسم الملف وalt بمضمون دقيق، مثال: `bronze-arabic-calligraphy-wall-art-120x80cm.webp`.
5. الصور الأصلية تتفوق على الصور الجاهزة (originality over stock) في نتائج الصور والـ Lens ([MLforSEO](https://www.mlforseo.com/machine-learning-implementation-guides/onpage-seo/image-seo-multimodal-search-guide/)).
6. `fetchpriority="high"` على صورة البطل (LCP على الجوال)، وloading="lazy" على بقية الصور.
7. Image sitemap + schema ImageObject للصور الأساسية.
8. الـ OCR يقرأ النص داخل الصورة نفسها؛ اجعل أي نص مكتوب داخل الصورة مطابقاً لموضوع الصفحة، وتجنّب شعارات أو علامات مائية مشوشة.

### 4.3 Google Discover: المحفزات الموثقة

الإطار الرسمي ([Google docs](https://developers.google.com/search/docs/appearance/google-discover)):
- Discover يستخدم "many of the same signals and systems" مثل Search، مع طبقة اهتمامات شخصية فوقها.
- يستخدم سجل Web & App Activity لإبقاء الاهتمامات لكل مستخدم؛ أي أنه لا كلمة مفتاح تنافس عليها، بل كيان موضوعي (topic entity) يخص مستخدماً.
- صور كبيرة (1200px+) تحسن الظهور.
- clickbait يُعاقب بعقوبات Discover manual actions في Search Console.

الأرقام المثبّتة:
- 79% زيادة نسبة النقر و332% زيادة نقرات في حالتي Google الرسميتين بعد max-image-preview:large ([Google Case Study](https://developers.google.com/search/case-studies/large-images-case-study)).
- دراسة Search Engine Land التي تستشهد بخبرة Shehata: العناوين الناجحة فوق 25% CTR تلتزم الوضوح والصلة، لا الترهيب؛ غش العنوان يُرصد ويُعاقب ([Search Engine Land](https://searchengineland.com/6-tactics-to-rank-better-in-google-discover-376385)).
- الأنماط ذات العائد في أدلة 2025-2026: أرقام صريحة، تأطير "ما الذي تغيّر ولماذا يهمّك"، ونتائج محددة؛ بينما أنماط "You won't believe" و"this one trick" تراجعت ([Jubna](https://www.jubna.com/google-discover-2027-playbook), [FullStackOptimization](https://www.fullstackoptimization.com/a/google-discover-seo)).

خطوات التطبيق:
1. سطر meta واحد في head كل مقال: max-image-preview:large.
2. صورة بطلة 1200px+ بنسبة 16:9.
3. بناء صفحات كيان واضحة: قسم موضوعي مكتمل، ومؤلف له صفحة سيرة وsameAs يربط كيانه.
4. عنوان مباشر يذكر النتيجة الرقمية أو التحول دون إخفاء الجوهر.
5. النظرية الشائعة "48-hour graduation" في Discover تصنف فرضية ميدانية غير مؤكدة رسمياً؛ المصدر الرسمي يكتفي بعبارة "many of the same signals" ([TheSharpDigital](https://www.thesharpdigital.com/blog/discover-feed-signals-the-complete-2026-guide)). **فرضية ميدانية.**

---

## المحور 5: النيورو-UX وعلم الإغراء الرقمي على الجوال

### 5.1 قانون الثواني الأولى (NN/g)

- 74% من وقت النظر يمضي في أول شاشتين من الصفحة؛ وفي الدراسات الأحدث 57% فقط فوق الطية، أي أن المستخدمين صاروا يمررون أكثر لكن التركيز ذروته تبقى في الأعلى ([NN/g Scrolling](https://www.nngroup.com/articles/scrolling-and-attention/)).
- تحليل 57,453 تثبيت عيني (fixations) أظهر تراجعاً حاداً في الانتباه عند موضع الطية (fold) نفسه؛ الطية ليست خبراً مهجوراً بل عنق بارد في انتباه المستخدم ([NN/g Fold](https://www.nngroup.com/articles/page-fold-manifesto/)).
- نظرية Information Foraging: المستخدم يقرر التمرير من "رائحة المعلومات" في ما يراه الآن؛ ما فوق الطية يجب أن يَعِد بقيمة أدناه ثم يفي بالوعد في الأسفل.
- التطبيق: عنوان يصرّح بالقيمة في أول 5 كلمات + إجابة أو نقطة اعتراض فورية فوق الطية + إشارة مرئية أن قيمة إضافية في الأعماق (تلميح جدول، سطر يمين مبتور).

### 5.2 Baymard: أخطاء الجوال الصامتة القاتلة للتحويل

- معدل ترك السلة 70.19% كمتوسط عالمي (تجميعة Baymard لـ 49 دراسة) ([Baymard cart abandonment](https://baymard.com/blog/cart-abandonment-rate), [ZeroCartai](https://zerocartai.com/blog/cart-abandonment-statistics-2025)).
- 1 من كل 5 مستخدمين يتركون سلتهم لأن العملية طويلة أو معقدة، بينما من الممكن تقليص 20-60% من عناصر نموذج الخروج الافتراضي ([Baymard](https://baymard.com/blog/cart-abandonment-rate)).
- المدى الموصى به للحقل: 12-14 عنصراً و7-8 حقول ([Matsio citing Baymard](https://matsio.com/what-baymards-checkout-research-means-for-b2b-lead-forms/)).
- أوصاف الحقول (Field Descriptions) هي "كعب أخيل" نماذج الجوال، ومعظمها منجز بضعف ([Baymard mobile forms](https://baymard.com/research-articles/mobile-ecommerce-checkout-forms)).
- حفظ المدخلات عند الخطأ يمنع إرهاق إعادة الكتابة؛ ويُعد من أعلى عناصر البقاء في الحقل على الجوال ([Baymard checkout UX](https://baymard.com/blog/checkout-flow-ux-optimization)).

الإصلاحات الموثقة:
1. خفض حقول النموذج إلى 7-8 مع وصف إرشادي داخل الحقل نفسه.
2. حفظ المدخلات إذا فشل الإرسال، فلا يعيد المستخدم الكتابة.
3. لوحة مفاتيح مخصصة (input type) لكل حقل: رقم، هاتف، بريد.
4. دعم الملء التلقائي والدفع السريع (Google Pay / Apple Pay).
5. الخيار الأساسي داخل أول شاشة، ولا CTA تحت الطية على الجوال.

### 5.3 Fogg، Hooked، Micro-Commitments

- Fogg Behavior Model (B=MAP): السلوك يحدث عند تلاقي الدافع (Motivation) والقدرة (Ability) والمحفّز (Prompt) في اللحظة نفسها. اقرأ صفحتك بهذه القاعدة: كل بند ناقص يُفقد التحويل ([LeadersLoop citing behaviormodel.org](https://leadersloop.com/toolkit/behavioural-design-models/)).
- Hooked Model (Nir Eyal، 2014): Trigger ثم Action ثم Variable Reward ثم Investment؛ في الصفحة الترويجية يعني: محفّز بدخول، فعل بسيط، ثم مكافأة متغيرة صغيرة (حاسبة، سؤال سريع) تدفع الزائر للاستثمار القادم ([Rework](https://resources.rework.com/libraries/growth-frameworks/hook-model), [Yu-kai Chou](https://yukaichou.com/behavioral-analysis/bj-fogg-extended-part-1-of-2/)).
- Cognitive Fluency: كل ما يُفهم بسهولة يشعل رفع الثقة والتحويل؛ لغة قصيرة، أرقام واضحة، بنية ثابتة (مبدأ معرفي مؤسس؛ تطبيقه في صفحات الإقناع ممارسة ميدانية).
- Micro-Commitments: استبدل النموذج الممل بأداة تفاعلية (حاسبة، اختبار سريع، مقارنة بلمسة) تجعل الخطوة الأولى صغيرة جداً؛ هذه ممارسة ميدانية منتشرة في صفحات الهبوط، وتُظهر في تقارير CRO معدلات إتمام أعلى من النماذج الطويلة.

---

## المحور 6: التكتيكات غير المعلنة، دراسات الحالة، والدفاع

### 6.1 Site Reputation Abuse (الباراسايت سيو بعد 2024)

- سياسة site reputation abuse اتسعت في نوفمبر 2024 بحيث لم يعد وجود إشراف تحريري دفاعاً؛ استضافة محتوى طرف ثالث للاستفادة من سلطة النطاق تكفي لإطلاق العقوبة ([Bulkbase](https://bulkbase.ai/seo/parasite-seo-inside-googles-site-reputation-abuse-crackdown)).
- أثر واقعي موثق: أقسام Forbes Advisor وأجزاء تجارية في CNN خسرت 20-30% من زياراتها بعد الموجات الأولى؛ وForbes قلّصت برنامج Vetted بعد العقوبات ([XanderStrategies](https://xanderstrategies.com/blog/parasite-seo-googles-site-reputation-abuse-policy/), [Google-Penalty.com](https://www.google-penalty.com/reputation-abuse-parasite-seo.html)).
- بالمقابل: ظهور Reddit ارتفع 1,328% بين يوليو 2023 وأبريل 2024 (قياس Sistrix)، أي أن Google نفسها رفعت المحتوى المجتمعي أو المستقل كأفضل مصدر ([Gatilab](https://gatilab.com/parasite-seo/)).
- التصنيف: البارانايت التقليدي (استئجار subfolder) هو Black-Hat خطر اليوم؛ أما Barnacle SEO الصحيح (محتوى أصيل على منصات مجتمعية مرخصة، مثل Reddit وYouTube وQuora) يبقى White-Hat وخياراً ذكياً داخل الـ SERP نفسه.
- الدفاع لموقعك: إذا كان لديك صفحات شريك أو كوبونات على نطاقات فرعية، فثبّت عليها إشرافاً تحريرياً أصيلاً (first-party involvement وeditorial responsibility) أو انقلها إلى نطاق مستقل قبل تفعيل العقوبات ([SEO Pine](https://www.seopine.com/blog/site-reputation-abuse)).

### 6.2 CTR Manipulation و Brand Search Stimulation

- تجارب مجتمع Reddit (2025-2026) تشهد أن ارتفاعات CTR المصطنعة تستمر أسبوعاً إلى أسبوعين ثم ينزل الترتيب بعد توقف المعالجة، والبصمات الآلية قابلة للرصد. المصادر: ([r/localseo](https://www.reddit.com/r/localseo/comments/1jy0oat/lets_talk_about_ctr_manipulation_for_gmb_whats/), [r/WebsiteSEO](https://www.reddit.com/r/WebsiteSEO/comments/1qu0ein/ctr_manipulation_for_seo_myth_risky_or_real/)).
- التصنيف: النقر الآلي على نتائجك Grey/Black-Hat، فNavBoost يحسب مع النقرة إشباع الجلسة، والنقرات غير السلوكية لا تولّد إشباعاً ولا ترتقي بالصفحات.
- Brand Search Stimulation: رفع حجم البحث عن اسم العلامة عبر حملات PR ثم brand SERP optimization. دراسة Rise at Seven على علامة Missguided توثق العلاقة ([Kalicube](https://kalicube.com/learning-spaces/knowledge-nuggets/brand-seo/does-brand-name-search-volume-affect-seo/)). التصنيف: White-Hat عبر PR حقيقي وكيان متصل؛ أي محاكاة آلية لحجم بحث العلامة تصنف فرضية عالية الخطورة.

### 6.3 Negative SEO: الاكتشاف والدفاع

ما تثبته دراسات الحالة ([Zynap](https://www.zynap.com/blog/negative-seo-attack/), [KeyGroup](https://key-g.com/blog/negative-seo-case-study-cleaning-up-an-attack-with-ahrefs/), [SearchEngineZine](https://searchenginezine.com/off-page/toxic/negative-seo-forensics/)):
- أكثر الأنماط: تدفق آلاف الروابط السامة، وانضغاط anchor diversity إلى كلمات تجارية محددة (توقيع الهجوم الواضح)، ونسخ المحتوى (scraping).
- Google تنفي غالباً أن الروابط الخارجية الهجومية تضر موقعاً نظيفاً، لكن ممارسة الميدان توثق هجمات ناجحة جزئياً؛ الدفاع يعتمد على اكتشاف النمط قبل أن تتراكم العقوبات الخوارزمية.

بروتوكول الدفاع:
1. مراقبة أسبوعية للـ backlink profile (Ahrefs/SEMrush/GSC) مع تنبيه آلي عند قفزة روابط جديدة.
2. رصد انضغاط توزيع anchor text؛ أي انحراف مفاجئ نحو كلمة تجارية واحدة مؤشر هجوم.
3. disavow file محدّث على مستوى أنماط النطاقات لا الروابط الفردية.
4. تنقية الـ (re)monitoring وإعداد قواعد وقائية آلية ([Zynap preemptive defense](https://www.zynap.com/blog/negative-seo-preemptive-defense/)).

### 6.4 تحليل المنافس الخفي (Reverse-Engineering Playbook)

1. روابطه: تصدير Ahrefs/SEMrush ثم تجميع الـ anchors، ورصد أنماط الروابط التي أهلته للصفحة الأولى.
2. سكيما موقع المنافس: استخرج كل كتل JSON-LD من صفحاته الرابحة ولاحظ الهيكل والكيانات المستخدمة.
3. تقنيته: تحديد الحزمة (Cloudflare، Vercel، Shopify، Next.js) عبر فحص headers وDNS و JS packages.
4. مصادر زياراته الحقيقية: بيانات Sistrix/Semrush، وتحليل الاستعلامات التي يظهر فيها مقابل صفحاتك، ثم رسم خريطة الفجوة.
5. الاستنتاج التنفيذي: استهدف sub-intents غائبة عن صفحاته والاجابة عليها أعمق، بدلاً من مضاهاة نقاط قوته.

### 6.5 Entity Stacking

- ممارسة ترويجية تسويقية تُدفع في المجتمعات (JSON-LD متعدد الكيانات، wikidata links)؛ لا براءة ولا وثيقة رسمية تؤكدها كإشارة ترتيب. **مصنّف: فرضية ميدانية غير مؤكدة رسمياً.**
- البديل المثبت: بناء كيان حقيقي عبر schema.org Organization/Person وsameAs موثوقاً والإشارات الصحفية؛ هذا هو المسار الموثق في منهجية Jason Barnard عبر Kalicube ([Kalicube](https://kalicube.com/entity/se-ranking/)).

---

## المحور 7: كنز الأدوات ومستودعات GitHub (تم التحقق منها نوفمبر 2026)

### 7.1 مستودعات GitHub

| المستودع | الوظيفة الدقيقة | الرابط |
|---|---|---|
| AgriciDaniel/claude-seo | 26 مهارة فرعية + 19 وكيل: Technical SEO، E-E-A-T، Schema، GEO/AEO، جاهزية الوكلاء، التقارير | [GitHub](https://github.com/AgriciDaniel/claude-seo) |
| sethblack/python-seo-analyzer | زحف الموقع وتحليل الهيكل وتنبيه أخطاء التقنية (أقدم الأدوات) | [GitHub](https://github.com/sethblack/python-seo-analyzer) |
| JeffLi1993/seo-audit-skill | تدقيق صفحة بثلاث طبقات: robots، sitemap، canonicals، H1، schema، PSI | [GitHub](https://github.com/JeffLi1993/seo-audit-skill) |
| joeseesun/qiaomu-seo | تدقيق، تشخيص، تخطيط، تجريب عبر Google وBing وAI surfaces | [GitHub](https://github.com/joeseesun/qiaomu-seo) |
| practical-data-science/ecommercetools | حزمة Python لتحليل ecommerce وmarketing science وSEO | [GitHub](https://github.com/practical-data-science/ecommercetools) |
| zubair-trabzada/dataforseo-claude | 13 مهارة: بحث كلمات، تتبع ترتيب، تدقيق روابط، تحليل منافسين | [GitHub](https://github.com/zubair-trabzada/dataforseo-claude) |
| zhtyyx/codex-seo | نسخة من claude-seo لمحرك OpenAI Codex CLI (26 skill) | [GitHub](https://github.com/zhtyyx/codex-seo) |
| J2K0000/pagerank-graph | Internal PageRank الموزون وتقارير الرسم البياني وخطة نقل القوة | [GitHub](https://github.com/J2K0000/pagerank-graph) |
| ZensInk/awesome-open-source-seo | فهرس أدوات SEO open-source (crawlers، SERP، GEO/AI، CLI) | [GitHub](https://github.com/ZensInk/awesome-open-source-seo) |
| teles/awesome-seo | قائمة شاملة مرجعية لمصادر و أدوات السيو | [GitHub](https://github.com/teles/awesome-seo) |

### 7.2 مراجع التسريب والتحليل

| المرجع | الوظيفة | الرابط |
|---|---|---|
| iPullRank Google Algo Leak | التحليل الأعمق لخصائص التسريب | [iPullRank](https://ipullrank.com/google-algo-leak) |
| Mojo Dojo Leak analysis | قاموس السمات المتسربة أثناء التحليل الموسع | [Mojo Dojo](https://mojodojo.io/blog/googleapi-content-warehouse-leak-an-ongoing-analysis) |
| SEO by the Sea (أرشيف Bill Slawski) | تحليل براءات Google للترتيب والصور والكيانات | [SEO by the Sea](https://www.seobythesea.com/) |
| Screaming Frog SEO Spider | أداة الزحف المرجعية (نسخة مجانية حتى 500 URL) | موقع رسمي |
| Baymard Institute | قاعدة أبحاث UX للتجارة الإلكترونية والجوال | [Baymard](https://baymard.com/) |
| NN/g Articles | مكتبة دراسات سلوك المستخدم | [NN/g](https://www.nngroup.com/articles/) |

لمزيد من الاستكشاف: قائمة GitHub topic: technical-seo ([technical-seo topic](https://github.com/topics/technical-seo))، وقائمة الأدوات المفتوحة المصدر المحدّثة من CCBD ([CCBD blog](https://ccbd.dev/blog/best-open-source-seo-tools)).

---

## مصفوفة التأثير مقابل الجهد (Impact vs Effort Matrix)

| # | التكتيك | الأثر | الجهد | الأولوية | التصنيف |
|---|---|---|---|---|---|
| 1 | max-image-preview:large + صور 1200px/16:9 | عالٍ جداً (أرقام Google الرسمية) | منخفض جداً | فوري | White-Hat |
| 2 | GEO: إحصاءات + اقتباسات + مصادر في كل مقال | عالٍ (+40% في ورقة GEO) | منخفض-متوسط | فوري | White-Hat |
| 3 | محاذاة NavBoost: إشباع مُغلق ومنع pogo-sticking | عالٍ جداً | متوسط | فوري | White-Hat |
| 4 | إصلاحات Baymard على الجوال (7-8 حقول، حفظ المدخلات) | عالٍ جداً على المبيعات | متوسط | فوري | White-Hat |
| 5 | معالجة الخصائص المسرّبة: تخصص موضوعي (siteFocusScore) وتقليل clutterScore | عالٍ | متوسط | قريب | White-Hat |
| 6 | Information Gain على المتصدرين (جداول، بيانات حصرية) | عالٍ | متوسط | قريب | White-Hat |
| 7 | Internal PageRank بـ NetworkX + Reasonable Surfer | عالٍ | متوسط-عالٍ | قريب | White-Hat |
| 8 | Barnacle SEO مجتمعي (Reddit/YouTube/Quora بمحتوى أصيل) | متوسط-عالٍ | منخفض-متوسط | قريب | White-Hat |
| 9 | Brand Search عبر PR حقيقي وكيان متصل | متوسط | متوسط | قريب | White-Hat |
| 10 | Crawl budget + Server logs + IndexNow (لـ Bing) | متوسط | متوسط | لاحقاً | White-Hat |
| 11 | Edge SEO على Cloudflare Workers (schema، hreflang، تحويلات) | متوسط-عالٍ | متوسط-عالٍ | لاحقاً | White-Hat |
| 12 | Programmatic SEO ببيانات فريدة لكل صفحة | عالٍ مع شرط القيمة | عالٍ | لاحقاً | White-Hat عند الالتزام |
| 13 | CTR bots ونقرات مشتراة | متغير، ينهار بعد أيام-أسابيع | منخفض | لا يُنفّذ | Grey/Black |
| 14 | Site Reputation Abuse / استئجار subfolders | عالٍ ثم يُهدم بعقوبة | منخفض | لا يُنفّذ | Black |

---

## قائمة المصادر (جدول التحقق)

| المصدر | المصداقية | آخر تحديث |
|---|---|---|
| [براءة Information Gain US11354342B2](https://patents.google.com/patent/US11354342B2/en) | 5/5 | - |
| [براءة Visual Search Reranking US20110196859](https://patents.google.com/patent/US20110196859) | 5/5 | - |
| [براءة Scoring images related to entities US9098552](https://patents.google.com/patent/US9098552) | 5/5 | - |
| [براءة Supervised re-ranking US8543521](https://patents.google.com/patent/US8543521) | 5/5 | - |
| [SEO by the Sea - Reasonable Surfer 2010](https://www.seobythesea.com/2010/05/googles-reasonable-surfer-how-the-value-of-a-link-may-differ-based-upon-link-and-document-features-and-user-data/) | 4/5 | 2010 |
| [SEO by the Sea - Reasonable Surfer updated 2016](https://www.seobythesea.com/2016/04/googles-reasonable-surfer-patent-updated/) | 4/5 | 2016 |
| [SEO by the Sea - OCR in images](https://www.seobythesea.com/2015/11/google-reading-text-in-images/) | 4/5 | 2015 |
| [نص محاكمة US v. Google (Capitol Forum)](https://thecapitolforum.com/wp-content/uploads/2023/10/101823-USA-v-Google-PM.pdf) | 5/5 | 2023 |
| [Hobo-Web - DOJ خلاصات المحاكمة](https://www.hobo-web.co.uk/google-vs-doj/) | 4/5 | 2025 |
| [Hobo-Web - Content Warehouse Leak](https://www.hobo-web.co.uk/the-google-content-warehouse-leak-2024/) | 4/5 | 2024 |
| [Hobo-Web - Twiddlers وProduct Reviews](https://www.hobo-web.co.uk/googles-product-reviews-updates-signals-in-the-google-content-warehouse-api-leak/) | 4/5 | 2024 |
| [Hobo-Web - E-E-A-T والسمات](https://www.hobo-web.co.uk/eeat/) | 4/5 | 2025 |
| [iPullRank - تحليل التسريب](https://ipullrank.com/google-algo-leak) | 4/5 | 2024 |
| [Mojo Dojo - قاموس السمات المتسربة](https://mojodojo.io/blog/googleapi-content-warehouse-leak-an-ongoing-analysis) | 4/5 | 2024+ |
| [SERanking - سمات التسريب](https://seranking.com/blog/seo-news-google-api-data-leak/) | 4/5 | 2024 |
| [navboost.com - ملخص التسريب](https://navboost.com/google-api-leak/) | 3/5 | 2025 |
| [Mission Growth - NavBoost](https://missiongrowth.io/blog/navboost) | 3.5/5 | 2025 |
| [Szymon Slowik - NavBoost](https://www.szymonslowik.com/navboost/) | 4/5 | 2024 |
| [Ambeltek - NavBoost](https://ambeltek.com/blog/navboost/) | 3/5 | 2025 |
| [ورقة GEO (arXiv 2311.09735)](https://arxiv.org/abs/2311.09735) | 5/5 | KDD 2024 |
| [GEO Critical Survey (arXiv 2607.14035)](https://arxiv.org/html/2607.14035v1) | 4/5 | 2026 |
| [Adaptive Chunking (arXiv 2603.25333)](https://arxiv.org/pdf/2603.25333) | 4/5 | 2026 |
| [Semantic Chunking & Hybrid Retrieval (arXiv 2611.08498)](https://arxiv.org/html/2611.08498) | 4/5 | 2026 |
| [Reconstructing Context (arXiv 2504.19754)](https://arxiv.org/pdf/2504.19754) | 4/5 | 2025 |
| [Digiday - Query Fan-Out](https://digiday.com/media/wtf-is-query-fan-out-in-googles-ai-mode/) | 3.5/5 | 2025 |
| [Marie Haynes - AI Mode fan-out](https://www.mariehaynes.com/ai-mode-query-fan-out/) | 3.5/5 | 2025 |
| [Chad Wyatt - AI Mode patents](https://chad-wyatt.com/ai/how-google-ai-mode-selects-sources/) | 3/5 | 2026 |
| [Surfer - Query Fan-Out](https://surfer.ai/blog/query-fan-out/) | 3/5 | 2026 |
| [Limy - llms.txt guide](https://limy.ai/blog/llms-txt-in-2026-the-full-guide) | 3.5/5 | 2026 |
| [Agents Welcome - adoption data](https://agentswelcome.dev/state-of-the-agentic-web) | 3/5 | 2026 |
| [Zylos Research - RSL والوكلاء](https://zylos.ai/research/2026-07-09-agentic-web-access-standards-llms-txt-crawler-authentication/) | 3/5 | 2026 |
| [Agent Experience - معايير الوكلاء](https://agentexperience.tech/insights/agent-web-standards/) | 3/5 | 2026 |
| [Google Discover docs](https://developers.google.com/search/docs/appearance/google-discover) | 5/5 | حديث |
| [Google large images case study](https://developers.google.com/search/case-studies/large-images-case-study) | 5/5 | 2021+ |
| [Google image license metadata docs](https://developers.google.com/search/docs/appearance/structured-data/image-license-metadata) | 5/5 | حديث |
| [Search Engine Land - Discover tactics](https://searchengineland.com/6-tactics-to-rank-better-in-google-discover-376385) | 4/5 | 2024 |
| [SEJ - max-image-preview:large](https://www.searchenginejournal.com/increase-google-traffic-with-max-image-preview-tag/416123/) | 4/5 | 2021 |
| [Happymedia - Discover guide](https://happymedia.rs/en/blog-google-discover-optimization) | 3/5 | 2026 |
| [Jubna - Discover playbook](https://www.jubna.com/google-discover-2027-playbook) | 3/5 | 2026 |
| [FullStackOptimization - Discover](https://www.fullstackoptimization.com/a/google-discover-seo) | 3/5 | 2026 |
| [TheSharpDigital - Discover signals](https://www.thesharpdigital.com/blog/discover-feed-signals-the-complete-2026-guide) | 3/5 | 2026 |
| [CiteMetrix - EXIF myth](https://citemetrix.com/the-exif-myth-image-metadata-for-seo-ai-search/) | 3/5 | 2026 |
| [MLforSEO - image SEO multimodal](https://www.mlforseo.com/machine-learning-implementation-guides/onpage-seo/image-seo-multimodal-search-guide/) | 3/5 | 2026 |
| [AWR - technical SEO for images](https://www.advancedwebranking.com/seo/technical-seo-for-images) | 3/5 | 2026 |
| [Rank Realm - IndexNow](https://www.rankrealm.io/post/what-is-indexnow-and-how-does-it-help-with-seo-2025) | 3/5 | 2025 |
| [CrawlWP - مقارنة الفهرسة](https://crawlwp.com/indexnow-vs-google-indexing-api-vs-sitemaps/) | 3/5 | 2026 |
| [KeyGroup - فهرسة 2026](https://key-g.com/blog/website-indexing-using-google-indexing-api-and-yandex-indexnow) | 3/5 | 2026 |
| [Content Whale - crawl rates](https://content-whale.com/us/blog/seo-tactics-declining-crawl-rates/) | 3/5 | 2025 |
| [GrowthEngineer - pSEO penalty](https://growthengineer.ai/blog/programmatic-seo-google-penalty) | 3/5 | 2026 |
| [The Stacc - pSEO case study](https://thestacc.com/blog/programmatic-seo-case-study/) | 3/5 | 2026 |
| [SEO-Kreativ - حدود السياسات](https://www.seo-kreativ.de/en/blog/programmatic-seo/) | 3/5 | 2026 |
| [Cloudflare Blog - technical SEO Workers](https://blog.cloudflare.com/diving-into-technical-seo-cloudflare-workers/) | 4.5/5 | حديث |
| [The100DollarNetwork - Edge SEO](https://the100dollarnetwork.com/blog/edge-seo-cloudflare-workers/) | 3/5 | 2026 |
| [Shopifyseo.pro - schema injection](https://shopifyseo.pro/blog/edge-rendered-webapplication-schema-injection-using-cloudflare-workers-for-headless-cms-architecture/) | 3/5 | 2025 |
| [Andres SEO - schema injection](https://andresseo.expert/seo/how-programmatic-schema-injection-solves-teachable-api-bottleneck/) | 3/5 | 2026 |
| [Briggsby - internal link analysis](https://www.briggsby.com/internal-link-analysis-with-python) | 4/5 | حديث |
| [ImportSem - NetworkX graphs](https://importsem.com/create-a-topical-internal-link-graph-with-networkx-and-python/) | 3.5/5 | حديث |
| [72Technologies - pSEO linking](https://www.72technologies.com/blog/internal-linking-programmatic-seo-link-graph) | 3.5/5 | 2025 |
| [NN/g Scrolling and Attention](https://www.nngroup.com/articles/scrolling-and-attention/) | 5/5 | 2020 |
| [NN/g Fold Manifesto](https://www.nngroup.com/articles/page-fold-manifesto/) | 4.5/5 | 2018 |
| [Baymard - mobile checkout forms](https://baymard.com/research-articles/mobile-ecommerce-checkout-forms) | 5/5 | حديث |
| [Baymard - cart abandonment](https://baymard.com/blog/cart-abandonment-rate) | 5/5 | 2026 |
| [Baymard - checkout UX optimization](https://baymard.com/blog/checkout-flow-ux-optimization) | 5/5 | 2026 |
| [ZeroCartai - إحصاءات ترك السلة](https://zerocartai.com/blog/cart-abandonment-statistics-2025) | 3/5 | 2025 |
| [Matsio - Baymard lead forms](https://matsio.com/what-baymards-checkout-research-means-for-b2b-lead-forms/) | 3/5 | 2024 |
| [LeadersLoop - Fogg B=MAP](https://leadersloop.com/toolkit/behavioural-design-models/) | 3.5/5 | 2024 |
| [Rework - Hook Model](https://resources.rework.com/libraries/growth-frameworks/hook-model) | 3/5 | 2024 |
| [Yu-kai Chou - Fogg](https://yukaichou.com/behavioral-analysis/bj-fogg-extended-part-1-of-2/) | 3.5/5 | 2024 |
| [Bulkbase - reputation abuse](https://bulkbase.ai/seo/parasite-seo-inside-googles-site-reputation-abuse-crackdown) | 3/5 | 2026 |
| [Gatilab - parasite SEO وReddit](https://gatilab.com/parasite-seo/) | 3/5 | 2026 |
| [XanderStrategies - Forbes/CNN](https://xanderstrategies.com/blog/parasite-seo-googles-site-reputation-abuse-policy/) | 3/5 | 2025 |
| [Google-Penalty.com - enforcement](https://www.google-penalty.com/reputation-abuse-parasite-seo.html) | 3/5 | 2026 |
| [SEO Pine - reputation abuse](https://www.seopine.com/blog/site-reputation-abuse) | 3/5 | 2025 |
| [Reddit r/localseo - CTR GMB](https://www.reddit.com/r/localseo/comments/1jy0oat/lets_talk_about_ctr_manipulation_for_gmb_whats/) | 2.5/5 ميداني | 2025 |
| [Reddit r/WebsiteSEO - CTR](https://www.reddit.com/r/WebsiteSEO/comments/1qu0ein/ctr_manipulation_for_seo_myth_risky_or_real/) | 2.5/5 ميداني | 2026 |
| [Kalicube - brand search volume](https://kalicube.com/learning-spaces/knowledge-nuggets/brand-seo/does-brand-name-search-volume-affect-seo/) | 3.5/5 | 2024 |
| [Kalicube - entity methodology](https://kalicube.com/entity/se-ranking/) | 3.5/5 | 2025 |
| [Zynap - negative SEO investigation](https://www.zynap.com/blog/negative-seo-attack/) | 3/5 | 2025 |
| [Zynap - preemptive defense](https://www.zynap.com/blog/negative-seo-preemptive-defense/) | 3/5 | 2025 |
| [KeyGroup - negative SEO cleanup](https://key-g.com/blog/negative-seo-case-study-cleaning-up-an-attack-with-ahrefs/) | 3/5 | 2026 |
| [SearchEngineZine - forensics](https://searchenginezine.com/off-page/toxic/negative-seo-forensics/) | 3/5 | 2025 |
| [GitHub topic technical-seo](https://github.com/topics/technical-seo) | 3/5 | حديث |
| [CCBD - open source SEO tools](https://ccbd.dev/blog/best-open-source-seo-tools) | 3/5 | 2026 |

---

## تحذير الفجوات: حقائق مقابل فرضيات

مثبت ويمكن الاعتماد عليه تطبيقياً:
- NavBoost ودور النقرات: شهادة محكمة + وثائق متسربة.
- lastLongestClicks: وصف موثق في السكيما المتسربة.
- max-image-preview:large ورقمي 79% و332%: حالات رسمية من Google.
- ورقة GEO وأرقامها (+40% مع المصادر والإحصاءات والاقتباسات): بحث محكم KDD.
- Query Fan-Out: موثق من Google نفسها ويغطيه تحليل البراءات.
- Reasonable Surfer وInformation Gain وبراءات الصور: براءات منشورة.
- Baymard وNN/g: أبحاث قابلة للإعادة بالمنهج الموصوف.
- Site Reputation Abuse: عقوبات فعلية موثقة إعلامياً.

فرضية ميدانية غير مؤكدة رسمياً (لا تُخلط بالحقائق):
- "48-hour graduation" في Discover: تُروى في أدلة ثانوية ولا تظهر في وثائق Google.
- Entity Stacking كإشارة ترتيب: ممارسة مجتمعية بلا براءة أو تأكيد رسمي.
- استعمال Google Indexing API خارج JobPosting/Livestream: عمل غير مدعوم بمخاطر.
- التفصيل الدقيق لمعادلة siteAuthority (لكيفية الحساب): غير منشور؛ نعرف وجوده ووظيفته فقط.
- تأثير البحث عن العلامة على الترتيب العضوي مباشرة: دراسة حالة تسويقية (Rise at Seven) بلا تجربة مضبوطة تجريبية.
- مدى استخدام بيانات Chrome داخل NavBoost (الحقول مسمى لكن ليس دقتها الحسابية): ظهر في وثائق المحكمة بدون تفصيل حسابي متاح للتحقق المستقل.

---

## الخطوات التالية (خطة تنفيذ 90 يوماً)

الأسبوعان 1-2: أضف max-image-preview:large لكل المقالات، صور بطلة 1200px بنسبة 16:9 بصيغة WebP/AVIF، وfetchpriority="high" لصورة البطل.

الأسبوع 3: طبق ورقة GEO على أهم 10 صفحات: إحصاءات بأرقام، اقتباسات موثقة، مصادر صريحة، كتل sub-intent بصيغة سؤال-إجابة.

الأسبوع 4: تدقيق NavBoost: قيّم في GSC صفحات CTR منخفض مع impressions عالية، وأعد كتابة عناوينها لتقليل badClicks؛ وتأكد أن كل صفحة تنتهي بمهمة مكتملة (CTA يعطي الإشباع).

الأسبوعان 5-6: نفّذ Internal PageRank بـ NetworkX على تصدير Screaming Frog، وانقل الأعلى قوة داخلياً نحو صفحات الربح، وطبق قاعدة Reasonable Surfer (ضع روابط العناصر المهمة في المنطقة النشطة للجوال).

الأسبوعان 7-8: طبق إصلاحات Baymard على صفحة الدفع ونموذج التواصل: 7-8 حقول، وصف إرشادي داخلي، حفظ المدخلات، وأنواع input المخصصة.

الأسبوعان 9-10: تدقيق Crawl Budget عبر server logs وتفعيل IndexNow للمحركات الداعمة، وتنظيف sitemap.

الأسبوعان 11-12: إن كان الموقع كبيراً، أطلق Programmatic SEO بدفعة أولى من 50-100 صفحة ببيانات فريدة حقيقية مع رقابة فهرسة أسبوعية، وفعّل مراقبة Negative SEO آلية (تنبيهات Ahrefs/GSC).

معيار القياس: نسبة النقر في GSC لكل صفحة، وتواتر الزحف في logs، وظهور Discover، ومعدل إتمام النموذج. راجع شهرياً وانسحب من أي تكتيك انخفض أثره بعد تحديث Google.
