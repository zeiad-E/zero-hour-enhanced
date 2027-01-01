# دراسة الفيديوهات الثمانية وتطبيقها على اللعبة

الفيديوهات في `references/videos/` (v1 إلى v8، بنفس ترتيب الروابط).

## ملخص كل فيديو

| # | الفكرة | المصطلحات اللي بيشرحها |
|---|---|---|
| v1 | عربية سباق | lofted geometry، decal mapping، bump mapping، environment mapping، raycasting، parametric modeling، potential flow، vertex attributes |
| v2 | سوبر كار | subdivision surfaces، panel gaps، clear coat، refraction، cabin detail، wheel detail، emissive lights، contact shadows، suspension travel، motion blur |
| v3 | بطل بيطير في مدينة | web physics، procedural geometry، skeletal rig، PBR materials، emissive maps، volumetric fog، rain particles، screen space reflections |
| v4 | طيارة فوق جبال (**الأقرب لينا**) | fractal noise، normal mapping، slope blending، GPU instancing، soft shadows، planar reflection، metallic roughness، atmospheric scattering، aerial perspective، volumetric clouds، motion blur، filmic tone mapping |
| v5 | محرك 3D صغير للـAI بدل Blender | نمذجة بأوامر قصيرة |
| v6 | شارع مدينة بالليل | procedural instancing، PBR textures، planar reflections، emissive bloom، volumetric light، color grading |
| v7 | كانيون وقت الغروب | domain warping، triplanar mapping، LOD 0، GPU instancing، flow maps، volumetric fog، filmic tone mapping |
| v8 | ملف فيه 100 prompt | "make it realistic" |

## اللي ينفع في محرك اللعبة (DirectX 8)

| الفكرة | في لعبتنا | الشغل | الحالة |
|---|---|---|---|
| إضاءة الغروب (v4، v7) | الشمس وضل السما متخزنين في الخريطة (`GlobalLighting`) | خريطة بس | متجربة، صورة 3 |
| Slope blending (v4) | `dress.py` بيحط حصى تحت المنحدرات وعلى الأرض المايلة | خريطة بس | متجربة، صورة 3 |
| Instancing (v4، v6) | 2,700 شجرة و700 شجيرة، وحد المحرك 4,000 | خريطة بس | متجربة |
| Color grading وbloom وtone mapping (v4، v6) | المحرك بيرسم المشهد على Texture لفلتر الأبيض والأسود وmotion blur، فممكن نضيف فلتر جديد بنفس الطريقة | كود C++ وpixel shader قديم | محاكاة على الصورة بس |
| PBR textures (v3، v6) | مش PBR كامل؛ البديل Textures أدق. صور العربيات 256×256 (213 من 239)، والشجر 64×64 (110 من 129) | صور جديدة بنفس الأسماء | ما اتجربتش |
| Environment mapping وclear coat (v1، v2) | المحرك بيدعم لمعة الانعكاس على الموديلات، بس محتاجة تتظبط في خامة كل موديل | تعديل ملفات W3D أو كود | ما اتجربتش |
| Normal mapping (v4) | الكارت بيقدر، بس مفيش normal maps ولا كود للموديلات | كبير | مش دلوقتي |

## اللي ما ينفعش أو مالوش لازمة

- **Motion blur وsuspension وcabin detail:** الكاميرا بعيدة، فمش هيبانوا.
- **Aerial perspective وvolumetric clouds وvolumetric fog:** الكاميرا باصة لتحت ومفيش أفق.
- **Screen space reflections:** محتاجة محرك رسم أحدث من DirectX 8.
- **v5 وHiggsfield:** أدوات لعمل موديلات، مش تحسين للرسم. Higgsfield كمان محتاج حساب.

## ملاحظات

- الفيديوهات عن ألعاب متصفح Three.js الكاميرا فيها قريبة. المصطلحات مفيدة، لكن الأوامر نفسها مش هتشتغل على محرك اللعبة.
- صاحب v8 كاتب إن لقطات الألعاب مترسومة فريم بفريم أبطأ من الوقت الحقيقي.
- فلتر الشاشة ممكن يتعارض مع `AntiAliasing`: في الكود تعليق إن الرسم على Texture ممكن يفشل مع MSAA. لازم يتجرب الأول.

## المية (اتنفذت بعد كده)

- **الانعكاس (v4):** المية بتعكس سما وشمس مرسومين بلون إضاءة الخريطة، ومعاهم لمعة الشمس. مش بتعكس الجبال والمباني.
- **الجريان (v7):** طبقتين موج بيتحركوا في اتجاهين، ورغوة بتتحرك على الشط.
- **العمق:** المية شفافة على الشط وبتغمق لجوه.
- الخيار اسمه `UseWaterReflections` في `Options.ini`.
