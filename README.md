<!-- logo -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="about/logo-dark.svg">
    <img src="about/logo.svg" height="84" alt="Wa3i">
  </picture>
</p>
<!-- /logo -->

<div dir="rtl">

# وعي

«وعي» موقع توعية بالأمن السيبراني لمن لا يعمل في التقنية، كتبه [علي العنزي](https://github.com/SiteQ8) بالعربية، وعنوانه [siteq8.github.io/Wa3i](https://siteq8.github.io/Wa3i/).

<img src="about/shot-ar.webp" width="100%" alt="الصفحة الأولى من وعي، وفيها رسالة احتيال ظللت علاماتها الثلاث وتحتها سبب الشك في كل منها">

ما تجده فيه:

- أدلة قصيرة لك ولأهلك ولعملك، من كلمات المرور والأمان المالي إلى الأطر التنظيمية في دول الخليج العربي الست
- اختبار من 12 رسالة تحكم عليها ثم ترى علاماتها
- 26 مفهوما مع كل منها مثال، ومسرد من 70 مصطلحا بالعربية والإنجليزية
- مواد لشهر أكتوبر، وهي سبع خطوات وقائمة وثلاثة ملصقات للطباعة

لا يجمع الموقع شيئا عن زواره، وما أنجزته في قائمة أكتوبر يحفظه متصفحك وحده.

## التعديل والإضافة

النصوص كلها في مجلد `content` بصيغة Markdown، فإذا وجدت خطأ أو كانت عندك إضافة فعدل الملف وأرسل طلب دمج، ثم تبنى الصفحات بهذين الأمرين:

</div>

```bash
pip install markdown
python3 build.py
```

<div dir="rtl">

في ملف الاختبار `content/quiz.md` لكل رسالة سطر فيه نصها ثم `phishing` أو `safe` ثم السبب، وما بين <code dir="ltr">[[</code> و<code dir="ltr">]]</code> هو ما يظلل بعد الجواب.

في مجلد `posters` صفحة لكل ملصق تطبع من المتصفح أو تحفظ بصيغة PDF.

</div>

## In English

Wa3i is a cybersecurity awareness site in Arabic for people who do not work in technology, and its name is the Arabic word for awareness. It has short guides for individuals, families and small companies, a quiz of 12 messages that marks what gives each one away, 26 ideas explained with an example, a glossary of 70 terms in Arabic and English, a page on the rules in the six Gulf states, and a checklist and three posters for October.

It is a static site with no trackers. The texts are Markdown files in `content/`, and `python3 build.py` writes the pages from them. The posters are pages in `posters/` that print to A4.

<!-- about -->
## The author and the book

<a href="https://cyberingulf.3li.info/"><img src="about/books-en.webp" width="360" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

Wa3i is by [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait who leads security architecture at one of the largest financial institutions in the country and chairs cybersecurity risk committees in the financial sector in Kuwait and the Arabian Gulf.

Its information is used to update his textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/). The messages in the quiz are modelled on tricks that are going round in the Gulf. A new trick gets a message of its own, and the awareness chapter takes its examples from these. It adds:

- The rules of the six Gulf states told briefly, for a reader outside the profession (chapter 4, Laws, Regulations, and Standards)
- Seventy terms in Arabic and English, each explained in one line (chapter 5, Principles of Security Engineering and Risk)
- Twelve messages like the ones people receive, each with the lesson to give, to help those who write their own awareness test (chapter 21, People, Culture and Workforce)
- Advice for parents and teachers, written for people who do not know the terms of the field (chapter 21, People, Culture and Workforce)

The [About page](https://siteq8.github.io/Wa3i/about/en/) shows where each of these lands in the book.

<br clear="both">

<div dir="rtl">

## عن الأداة والكتاب

<a href="https://gulfcyber.3li.info/"><img src="about/books-ar.webp" width="360" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

موقع توعية لمن لا يعمل في التقنية، فيه أدلة قصيرة تحمي الحسابات والمال والأسرة، واختبار لرسائل الاحتيال، ومواد لشهر أكتوبر.

الأداة من إعداد [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات يقود هندسة الأمن في إحدى كبرى المؤسسات المالية في الكويت، ويرأس لجانا لمخاطر الأمن السيبراني في القطاع المالي في الكويت والخليج العربي.

تستخدم معلومات الأداة في تحديث كتابه [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/).

رسائل الاختبار مكتوبة على مثال الحيل المنتشرة في الخليج العربي، فكلما ظهرت حيلة كتبت لها رسالة، ومن هذه الرسائل تؤخذ أمثلة فصل التوعية.

- سبعون مصطلحا بالعربية والإنجليزية ومعنى كل منها في سطر (الفصل 1، مدخل إلى أمن المعلومات)
- خلاصة لأطر دول الخليج العربي الست يفهمها غير المختص (الفصل 4، الحوكمة والسياسات والأطر والامتثال)
- اثنتا عشرة رسالة كالتي تصل إلى الناس، ومع كل منها الدرس الذي يقال للمتدرب، وهي عون لمن يكتب رسائله في تمرين الفصل (الفصل 17، العنصر البشري والتوعية الأمنية)
- إرشادات للأهل والمعلمين مكتوبة لمن لا يعرف مصطلحات المجال (الفصل 17، العنصر البشري والتوعية الأمنية)

في [صفحة عن الأداة](https://siteq8.github.io/Wa3i/about/) موضع كل إضافة من فصول الكتاب.

<br clear="both">

</div>
<!-- /about -->

## Licence

MIT, see [LICENSE](LICENSE).
