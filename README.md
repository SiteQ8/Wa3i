# <img src="about/mark.svg" width="36" height="36" alt="" align="center"> وعي

<!-- film -->
![Ten seconds of the message quiz in Wa3i, in Arabic: a message that threatens to close an account is judged a scam and its signs light up, then a real verification code is taken for a scam](about/flow.gif)

How to protect your accounts, your money and your family, in plain Arabic.

**[Open it](https://siteq8.github.io/Wa3i/)** | [How it works](https://siteq8.github.io/Wa3i/about/en/) | [بالعربية](#ما-في-الموقع)
<!-- /film -->

<div dir="rtl">

## ما في الموقع

<!-- film-ar -->
كيف تحمي حساباتك ومالك وأهلك، بكلام بسيط.

**[افتحها](https://siteq8.github.io/Wa3i/)** | [شرحها](https://siteq8.github.io/Wa3i/about/)
<!-- /film-ar -->

«وعي» موقع توعية لمن لا يعمل في التقنية، كتبته بالعربية، وفيه:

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
## In my textbook

<a href="https://cyberingulf.3li.info/"><img src="about/books-en.webp" width="280" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

The messages of the quiz and the advice for parents give the chapter on people, culture and workforce its examples in my textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/). When a new trick goes round I write a message for it here first, and the chapter takes it from here.

Wa3i is the work of [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait. [My other tools](https://github.3li.info/)

<br clear="both">

<div dir="rtl">

## في كتابي

<a href="https://gulfcyber.3li.info/"><img src="about/books-ar.webp" width="280" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

من رسائل الاختبار وإرشادات الأهل يأخذ فصل العنصر البشري والتوعية الأمنية أمثلته في كتابي [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/)، فكلما ظهرت حيلة جديدة كتبت لها رسالة هنا ثم دخلت الفصل.

وعي من عمل [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات في الكويت، و[هذه بقية أدواتي](https://github.3li.info/ar/).

<br clear="both">

</div>
<!-- /about -->

## Licence

MIT, see [LICENSE](LICENSE).
