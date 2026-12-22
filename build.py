#!/usr/bin/env python3
"""Builds the site of وعي from the texts in content/ and the drawings of the posters.

    pip install markdown
    python3 build.py

Everything a visitor reads is in content/*.md and in the lists below. The posters are
written as web pages in posters/, and each one is printed to PDF from a browser.
"""
import html
import json
import os
import re

import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "https://github.com/SiteQ8/Wa3i"
SITE = "https://siteq8.github.io/Wa3i/"

# slug, title, what it holds, and the noun its parts are counted with (3 to 10, 11 and more)
GUIDES = {
    "personal-security": ("الأمن الشخصي على الإنترنت", "كلمات المرور والهاتف والشبكات العامة، وما تفعله إذا سرق حسابك.", ("نصائح", "نصيحة")),
    "financial-security": ("الأمان المالي", "كيف تعرف المكالمة والرسالة المزيفة باسم البنك، ومتى تتصل به.", ("قواعد", "قاعدة")),
    "privacy": ("الخصوصية وبياناتك", "ما تعرفه التطبيقات عنك، وكيف تقلله وتطلب حذفه.", ("عادات", "عادة")),
    "ai-security": ("الذكاء الاصطناعي والاحتيال", "الأصوات المقلدة والمقاطع المصنوعة، وما لا تكتبه في أدوات المحادثة.", ("نصائح", "نصيحة")),
    "for-parents-teachers": ("للأهل والمعلمين", "كيف تتحدث مع طفلك عن الإنترنت، وماذا تفعل في التنمر والابتزاز.", ("إرشادات", "إرشادا")),
    "small-business": ("الأمن للمؤسسات الصغيرة", "ما تبدأ به شركة صغيرة ليس فيها فريق أمن ولا ميزانية كبيرة.", ("خطوات", "خطوة")),
    "gulf-frameworks": ("الأطر التنظيمية في الخليج العربي", "من يصدر كل إطار في الدول الست، ومن يلتزم به.", ("أقسام", "قسما")),
    "concepts": ("مفاهيم الأمن السيبراني", "من جدار الحماية إلى مفتاح المرور، كل مفهوم في سطور ومعه مثال.", ("مفاهيم", "مفهوما")),
    "glossary": ("مسرد المصطلحات", "المصطلح بالعربية والإنجليزية ومعناه في سطر، ومعه بحث.", ("مصطلحات", "مصطلحا")),
    "october-awareness": ("أكتوبر شهر التوعية", "سبع خطوات لأسبوع واحد، وقائمة تطبعها، وملصقات لمكان العمل أو المدرسة.", ("خطوات", "خطوة")),
}
QUIZ = ("هل هذه رسالة احتيال؟", "رسائل كتبت على مثال ما يصل إلى الناس، تحكم عليها ثم ترى علاماتها.", ("رسائل", "رسالة"))
CHECKLIST = ("قائمة أكتوبر", "ثماني خطوات تضع علامة على ما أنجزته منها، أو تطبعها وتعلقها في مكان العمل أو المدرسة أو البيت.")

GROUPS = [
    ("for-you", "لك", ["personal-security", "financial-security", "privacy", "ai-security"]),
    ("for-family", "لأهلك وطلابك", ["for-parents-teachers"]),
    ("for-work", "لعملك", ["small-business", "gulf-frameworks"]),
    ("to-learn", "لتفهم أكثر", ["concepts", "glossary"]),
]
ORDER = [slug for _, _, slugs in GROUPS for slug in slugs]

# The message of the home page, and why each marked part of it is suspicious.
SAMPLE = ("عميلنا العزيز، [[سيوقف حسابك خلال 24 ساعة]] إذا لم تدخل الرابط [[bank-update.example]] "
          "وتكتب [[رقم البطاقة والرمز السري.]]")
SAMPLE_WHY = ["يهددك ويستعجلك حتى لا تفكر", "الرابط لا يعود إلى موقع البنك", "البنك لا يطلب رمزك السري في رسالة"]

POSTERS = [
    {"slug": "phishing", "name": "رسائل الاحتيال", "title": "توقف قبل أن تضغط", "sub": "أربع علامات تكشف رسالة الاحتيال",
     "points": [("تستعجلك أو تهددك", "الجهة الرسمية لا توقف حسابك خلال ساعات برسالة"),
                ("رابط لا يشبه الموقع", "حرف واحد مختلف يأخذك إلى موقع آخر"),
                ("تطلب رمزا أو كلمة مرور", "البنك لا يطلبهما برسالة ولا بمكالمة"),
                ("جائزة لم تشترك فيها", "من يطلب رسما لتستلمها يريد بطاقتك")],
     "end": "اترك الرابط، وافتح الموقع أو التطبيق كما تفعل كل يوم."},
    {"slug": "passwords", "name": "كلمات المرور", "title": "لكل حساب كلمة مرور", "sub": "إذا تسرب موقع واحد جرب السارق كلمتك في البقية",
     "points": [("اجعلها طويلة", "أربع كلمات لا رابط بينها أقوى من رموز تنساها"),
                ("لا تكررها", "لكل حساب كلمة تخصه"),
                ("استخدم مدير كلمات المرور", "يحفظها كلها، وتحفظ أنت واحدة"),
                ("شغل المصادقة الثنائية", "من سرق الكلمة وحدها لا يدخل")],
     "end": "ابدأ الليلة ببريدك وحسابك البنكي."},
    {"slug": "updates", "name": "التحديث والنسخ الاحتياطي", "title": "لا تؤجل التحديث", "sub": "التحديث يسد ثغرة يعرفها المهاجمون",
     "points": [("شغل التحديث التلقائي", "في الهاتف والحاسوب والمتصفح"),
                ("انسخ ملفاتك", "نسخة على قرص خارجي ونسخة في السحابة"),
                ("جرب الاستعادة", "افتح ملفا من النسخة لتعرف أنها تعمل"),
                ("اقفل جهازك", "كلما قمت عنه ولو دقيقة واحدة")],
     "end": "اترك جهازك على الشاحن الليلة ليأخذ تحديثه."},
]

# The code on the posters: the address of the site, 29 by 29, a string for each row.
QR = json.load(open(os.path.join(HERE, "posters", "qr.json"), encoding="utf-8"))


def esc(text):
    return html.escape(str(text))


def read(name):
    with open(os.path.join(HERE, "content", name), encoding="utf-8") as fh:
        return fh.read()


def write(path, text):
    with open(os.path.join(HERE, path), "w", encoding="utf-8") as fh:
        fh.write(text)


def rows(name):
    return [[cell.strip() for cell in line.split("|")] for line in read(name).splitlines() if "|" in line]


def counted(number, nouns):
    """3 نصائح and 12 نصيحة"""
    few, many = nouns
    return f"{number} {few if 3 <= number % 100 <= 10 else many}"


def size(slug):
    if slug in ("glossary", "quiz"):
        return len(rows(slug + ".md"))
    return len(re.findall(r"^## \d+\.", read(slug + ".md"), re.M))


def minutes(text):
    number = max(1, round(len(re.findall(r"\w+", text)) / 170))
    if number < 3:
        return ("دقيقة واحدة", "دقيقتين")[number - 1]
    return counted(number, ("دقائق", "دقيقة"))


def marked(text):
    """[[ ]] is a part of a message that gives it away, and a number stays on the line of the word before it"""
    text = re.sub(r" (?=\d)", "\u00a0", esc(text))
    return re.sub(r"\[\[(.+?)\]\]", r"<mark>\1</mark>", text)


def in_order(text):
    """3-2-1 is read from the left inside an Arabic line too"""
    return re.sub(r"\d+(?:-\d+)+", r'<bdi dir="ltr">\g<0></bdi>', text)


# ------------------------------------------------------------------ the frame

def guide_parts(path):
    """The notice and the tour of the home page are written by another script. They stay when the page is built again."""
    full = os.path.join(HERE, path)
    old = open(full, encoding="utf-8").read() if os.path.exists(full) else ""
    style = re.search(r'<link rel="stylesheet" href="about/guide\.css">\n', old)
    block = re.search(r"<!-- guide -->.*?<!-- /guide -->\n", old, re.S)
    return (style.group(0) if style else ""), (block.group(0) if block else "")


def page(path, title, desc, main, here="", cls=""):
    up = "../" if "/" in path else ""
    style, guide = guide_parts(path)
    links = [("content/quiz.html", "الاختبار", "quiz"), ("content/glossary.html", "المصطلحات", "glossary"), ("about/", "عن الموقع", "about")]
    if here != "home":
        links.insert(0, ("#guides", "الأدلة", "guides"))
    nav = "".join(f'<a class="nav" href="{up}{href}"{" aria-current=page" if key == here else ""}>{text}</a>\n      ' for href, text, key in links)
    if here == "home":
        nav += '<button type="button" class="nav" data-tour>جولة</button>\n      '
    name = title if here == "home" else f"{title} | وعي"
    write(path, f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(name)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(name)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ar_KW">
<meta property="og:image" content="{SITE}about/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="{up}about/mark.svg">
<link rel="stylesheet" href="{up}style.css">
{style}</head>
<body{f' class="{cls}"' if cls else ''}>
<header class="top">
  <div class="wrap">
    <a class="brand" href="{up or './'}"><img src="{up}about/mark.svg" width="44" height="44" alt="">وعي</a>
    <nav aria-label="أقسام الموقع">
      {nav.rstrip()}
    </nav>
  </div>
</header>
{main}
<footer class="foot">
  <div class="wrap">
    <p>كتبه <a href="{up}about/">علي العنزي</a>، وهو إرشاد عام للتوعية لا يغني عن مختص إذا وقع لك حادث.</p>
    <p><a href="{REPO}">النصوص والشيفرة على GitHub</a> برخصة MIT</p>
  </div>
</footer>
<script src="{up}wa3i.js" defer></script>
{guide}</body>
</html>
""")


# ------------------------------------------------------------------ the pages

def build_guide(slug):
    title, desc, nouns = GUIDES[slug]
    text = read(slug + ".md")
    body = markdown.markdown(text, extensions=["sane_lists"])
    toc = []

    def heading(found):
        number, words = found.group(1), found.group(2)
        latin = re.match(r"(.+?) \(([A-Za-z0-9][^()]*)\)$", words)
        name, second = (latin.group(1), latin.group(2)) if latin else (words, "")
        name = in_order(name)
        toc.append(f'<li><a href="#n{number}">{name}</a></li>')
        small = f' <small lang="en" dir="ltr">{second}</small>' if second else ""
        return f'<h2 id="n{number}"><b>{number}</b><span>{name}{small}</span></h2>'

    body = re.sub(r"<h2>(\d+)\.\s*(.+?)</h2>", heading, body)
    intro, rest = body.split("<h2", 1)
    extra = october_extra("../") if slug == "october-awareness" else ""
    others = ORDER if slug in ORDER else ["personal-security"]
    following = others[(others.index(slug) + 1) % len(others)] if slug in ORDER else "personal-security"
    page(f"content/{slug}.html", title, desc, f"""<main class="wrap read">
  <details class="toc" open>
    <summary>في هذه الصفحة</summary>
    <ol>
      {chr(10).join('      ' + item for item in toc).strip()}
    </ol>
  </details>
  <article>
    <h1>{esc(title)}</h1>
    <p class="meta">{counted(size(slug), nouns)}، تقرؤها في {minutes(text)}</p>
    <div class="intro">{intro.strip()}</div>
{extra}<h2{rest}
    <div class="after">
      <a class="next" href="{following}.html"><span>الدليل التالي</span>{esc(GUIDES[following][0])}</a>
      <p>إذا وجدت خطأ أو كانت عندك إضافة <a href="{REPO}/edit/main/content/{slug}.md">فعدل النص على GitHub.</a></p>
    </div>
  </article>
</main>""", here=slug)


def october_extra(up):
    posters = "".join(
        f'<li><a href="{up}posters/wa3i-poster-{p["slug"]}.pdf"><img src="{up}posters/wa3i-poster-{p["slug"]}.webp" width="420" height="594" loading="lazy" alt="ملصق {p["name"]}">'
        f'{p["name"]}</a></li>' for p in POSTERS)
    return f"""    <div class="handout">
      <p><a href="{up}content/october-checklist.html">قائمة أكتوبر</a> فيها الخطوات كلها في صفحة واحدة تطبعها، وهذه ملصقات بصيغة PDF لمكان العمل أو المدرسة.</p>
      <ul class="posters">{posters}</ul>
    </div>
"""


def build_glossary():
    title, desc, nouns = GUIDES["glossary"]
    terms = rows("glossary.md")
    items = "\n".join(
        f'    <div class="term"><dt>{esc(ar)} <small lang="en" dir="ltr">{esc(en)}</small></dt><dd>{esc(meaning)}</dd></div>'
        for ar, en, meaning in terms)
    page("content/glossary.html", title, desc, f"""<main class="wrap plain">
  <h1>{title}</h1>
  <p class="meta">{counted(len(terms), nouns)} بالعربية والإنجليزية</p>
  <div class="find">
    <label for="q">ابحث بالعربية أو بالإنجليزية</label>
    <input id="q" type="search" autocomplete="off">
    <p id="found" role="status" data-all="{len(terms)}"></p>
  </div>
  <dl class="terms">
{items}
  </dl>
  <p class="none" id="none" hidden>لا يوجد مصطلح بهذه الكلمة، جرب جزءا منها أو اكتبها بالإنجليزية.</p>
</main>""", here="glossary")


def build_quiz():
    title, desc, nouns = QUIZ
    data = [{"m": marked(message), "p": verdict == "phishing", "e": reason} for message, verdict, reason in rows("quiz.md")]
    first = data[0]["m"].replace("<mark>", "").replace("</mark>", "")
    page("content/quiz.html", title, desc, f"""<main class="wrap plain quiz" id="quiz">
  <h1>{title}</h1>
  <p class="lead">اقرأ كل رسالة ثم احكم عليها، ويظهر لك السبب بعد كل جواب.</p>
  <div class="bar" aria-hidden="true"><i id="q-bar"></i></div>
  <p class="count" id="q-count">الرسالة 1 من {len(data)}</p>
  <section id="q-card" aria-live="polite">
    <blockquote id="q-msg">{first}</blockquote>
    <div class="answers" id="q-ask">
      <button type="button" class="btn" data-answer="phishing">احتيال</button>
      <button type="button" class="btn" data-answer="safe">سليمة</button>
    </div>
    <div class="verdict" id="q-why" hidden>
      <h2 id="q-verdict"></h2>
      <p id="q-reason"></p>
      <button type="button" class="btn first" id="q-next"></button>
    </div>
  </section>
  <section id="q-end" hidden>
    <h2 id="q-score"></h2>
    <p id="q-word"></p>
    <div class="answers">
      <button type="button" class="btn first" id="q-again">أعد الاختبار</button>
      <button type="button" class="btn" id="q-send">أرسل نتيجتك</button>
    </div>
    <p>راجع <a href="financial-security.html">الأمان المالي</a> إذا كثرت عليك رسائل البنوك، و<a href="ai-security.html">الذكاء الاصطناعي والاحتيال</a> للأصوات والمقاطع المصنوعة.</p>
  </section>
  <script id="quiz-data" type="application/json">{json.dumps(data, ensure_ascii=False)}</script>
</main>""", here="quiz")


def build_checklist():
    title, desc = CHECKLIST
    items = [line.strip() for line in read("october-checklist.md").splitlines() if line.strip()]
    boxes = "\n".join(f'    <li><label><input type="checkbox"><span>{esc(item)}</span></label></li>' for item in items)
    page("content/october-checklist.html", title, desc, f"""<main class="wrap plain checklist">
  <h1>{title}</h1>
  <p class="lead">{desc}</p>
  <p class="count" id="done" role="status">أنجزت 0 من {len(items)}</p>
  <ul id="list">
{boxes}
  </ul>
  <p class="answers"><button type="button" class="btn first" id="print">اطبع القائمة</button> <a class="btn" href="october-awareness.html">شرح الخطوات</a></p>
</main>""", here="october", cls="sheet")


def build_home():
    parts = iter(range(1, 9))
    message = re.sub(r"</mark>", lambda _: f"<sup>{next(parts)}</sup></mark>", marked(SAMPLE))
    message = message.replace("bank-update.example", '<bdi dir="ltr">bank-update.example</bdi>')
    why = "".join(f"<li>{esc(reason)}</li>" for reason in SAMPLE_WHY)
    groups = ""
    for key, name, slugs in GROUPS:
        items = "".join(
            f'\n      <li><a href="content/{slug}.html">{esc(GUIDES[slug][0])}</a><p>{esc(GUIDES[slug][1])}</p><span>{counted(size(slug), GUIDES[slug][2])}</span></li>'
            for slug in slugs)
        groups += f"""
  <section class="group" id="{key}">
    <h3>{name}</h3>
    <ul>{items}
    </ul>
  </section>"""
    posters = "".join(
        f'<li><a href="posters/wa3i-poster-{p["slug"]}.pdf"><img src="posters/wa3i-poster-{p["slug"]}.webp" width="420" height="594" loading="lazy" alt="ملصق {p["name"]}">{p["name"]}</a></li>'
        for p in POSTERS)
    quiz = size("quiz")
    page("index.html", "وعي، الأمن السيبراني بالعربية",
         "أدلة قصيرة بالعربية تحمي حساباتك ومالك وأهلك من الاحتيال، مع اختبار ومسرد مصطلحات وملصقات للطباعة، كتبها علي العنزي.",
         f"""<main>
<div class="hero">
  <div class="wrap">
    <div>
      <h1>توقف قبل أن تضغط</h1>
      <p>أغلب الاحتيال يبدأ برسالة تستعجلك، وفي «وعي» أدلة قصيرة تحمي حساباتك ومالك وأهلك، كتبها علي العنزي لمن لا يعمل في التقنية.</p>
      <p class="go"><a class="btn first" href="content/quiz.html">اختبر نفسك في {counted(quiz, QUIZ[2])}</a> <a class="btn" href="#guides">اقرأ الأدلة</a></p>
    </div>
    <figure class="sample">
      <figcaption>رسالة نصية من رقم غير معروف</figcaption>
      <blockquote>{message}</blockquote>
      <ol>{why}</ol>
    </figure>
  </div>
</div>
<div class="wrap guides" id="guides">
  <h2>الأدلة</h2>{groups}
</div>
<section class="october" id="october">
  <div class="wrap">
    <div>
      <h2>مواد شهر أكتوبر</h2>
      <p>أكتوبر شهر التوعية بالأمن السيبراني، وهذه مواد جاهزة لمن يريد أن يعد له في عمله أو مدرسته.</p>
      <ul class="plainlist">
        <li><a href="content/october-awareness.html">سبع خطوات لأسبوع واحد</a></li>
        <li><a href="content/october-checklist.html">قائمة تنجزها هنا أو تطبعها</a></li>
      </ul>
    </div>
    <ul class="posters">{posters}</ul>
  </div>
</section>
</main>""", here="home")


# ---------------------------------------------------------------- the posters

def qr_path():
    return "".join(f"M{x} {y}h1v1h-1z" for y, line in enumerate(QR) for x, dot in enumerate(line) if dot == "1")


def build_posters():
    for poster in POSTERS:
        points = "".join(f"<li><b>{number}</b><div><h2>{esc(name)}</h2><p>{esc(why)}</p></div></li>" for number, (name, why) in enumerate(poster["points"], 1))
        write(f"posters/wa3i-poster-{poster['slug']}.html", f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ملصق وعي: {esc(poster['name'])}</title>
<meta name="robots" content="noindex">
<link rel="icon" type="image/svg+xml" href="../about/mark.svg">
<link rel="stylesheet" href="poster.css">
</head>
<body class="{poster['slug']}">
<header>
  <h1>{esc(poster['title'])}</h1>
  <p>{esc(poster['sub'])}</p>
</header>
<ol>{points}</ol>
<p class="end">{esc(poster['end'])}</p>
<footer>
  <img src="../about/mark.svg" width="64" height="64" alt="">
  <div><strong>وعي</strong><span dir="ltr">siteq8.github.io/Wa3i</span></div>
  <p>ضع كاميرا هاتفك على الرمز لتقرأ الأدلة وتجرب الاختبار</p>
  <svg viewBox="-2 -2 33 33" width="112" height="112" role="img" aria-label="رمز يفتح موقع وعي"><path d="M-2 -2h33v33h-33z" fill="#fff"/><path d="{qr_path()}" fill="#0b2229" shape-rendering="crispEdges"/></svg>
</footer>
</body>
</html>
""")


def build():
    for slug in GUIDES:
        if slug != "glossary":
            build_guide(slug)
    build_glossary()
    build_quiz()
    build_checklist()
    build_posters()
    build_home()
    print(f"index.html, {len(GUIDES) + 2} pages in content/ and {len(POSTERS)} posters")


if __name__ == "__main__":
    build()
