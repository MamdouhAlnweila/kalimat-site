"""Builds support.html, privacy.html, terms.html and copyright.html with one shared layout.
(admin.html is NOT generated here; it is maintained separately.)
Run: python3 build_site.py   (writes next to this file)"""
import math, pathlib, re

OUT = pathlib.Path(__file__).parent.parent
EMAIL = "support@alnweila.com"   # public contact address used on every page
SUPPORT_API = "https://admin.alnweila.com/api/support"   # the support form sends messages here (Mamdouh's admin panel)

# ---------- Logo (same geometry as KalimatLogo in Theme.swift) ----------
LOGO_URI = 'logo.png'

def logo_img(size=56):
    return f'<img class="logo" src="{LOGO_URI}" width="{size}" height="{size}" alt="شعار كلمات">'

def logo_svg(size=56):
    s = size
    r = s * 0.233
    pts = []
    for k in range(5):
        a = math.radians(-90 + 72 * k)
        pts.append((s / 2 + r * math.cos(a), s / 2 + r * math.sin(a)))
    letters = ["ك", "ل", "م", "ا", "ت"]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts[:3])
    txt = "".join(
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{s*0.17:.1f}" font-weight="800" fill="#16213E" '
        f'text-anchor="middle" dominant-baseline="central">{l}</text>'
        for (x, y), l in zip(pts, letters))
    return (f'<svg class="logo" width="{s}" height="{s}" viewBox="0 0 {s} {s}" role="img" aria-label="شعار كلمات">'
            f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22305C"/>'
            f'<stop offset="1" stop-color="#16213E"/></linearGradient></defs>'
            f'<rect width="{s}" height="{s}" rx="{s*0.228:.1f}" fill="url(#g)"/>'
            f'<circle cx="{s/2}" cy="{s/2}" r="{s*0.372:.1f}" fill="#FFF6E5"/>'
            f'<polyline points="{line}" fill="none" stroke="#FFB82E" stroke-width="{s*0.083:.1f}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>{txt}</svg>')

CSS = """
:root{--bg:#FBF6EC;--card:#FFFFFF;--ink:#16213E;--soft:#535C7A;--line:#E6DECD;--link:#16213E;--gold:#FFB82E;--chip:#FFE2A6}
@media (prefers-color-scheme:dark){:root{--bg:#0B1128;--card:#18224A;--ink:#F3EEE3;--soft:#A9B1CC;--line:#2C3868;--link:#FFB82E;--chip:#4A3A12}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.75 -apple-system,"SF Arabic","Segoe UI",Tahoma,sans-serif;min-height:100vh;display:flex;flex-direction:column}
.wrap{width:100%;max-width:720px;margin:0 auto;padding:0 20px}
header{padding:28px 0 8px}
header .wrap{display:flex;align-items:center;gap:14px}
.brand{display:flex;align-items:center;gap:12px;color:var(--ink);text-decoration:none}
.logo{flex:none;border-radius:13px;box-shadow:0 4px 14px rgba(22,33,62,.18)}
.word{font-family:"Marhey",-apple-system,sans-serif;font-weight:700;font-size:34px;line-height:1}
.lang{margin-inline-start:auto;border:1px solid var(--line);background:var(--card);color:var(--ink);font:600 15px -apple-system,sans-serif;border-radius:999px;padding:8px 16px;min-height:40px;cursor:pointer}
main{flex:1;padding:16px 0 40px}
h1{font-size:30px;line-height:1.3;margin:16px 0 4px}
.muted{color:var(--soft);font-size:15px;margin:0 0 20px}
.card{background:var(--card);border-radius:20px;padding:18px 20px;margin:14px 0;box-shadow:0 2px 10px rgba(22,33,62,.06)}
.card h2{font-size:19px;margin:0 0 6px}
.card p{margin:0}
.card :is(p,ul)+:is(p,ul){margin-top:8px}
.card ul{margin:0;padding-inline-start:22px}
.card li+li{margin-top:6px}
.card[id]{scroll-margin-top:16px}
a{color:var(--link);text-underline-offset:3px}
.cta{display:inline-block;background:var(--gold);color:#16213E;font-weight:700;text-decoration:none;border-radius:999px;padding:10px 20px;margin-top:6px}
.links{list-style:none;padding:0;margin:0;display:grid;gap:12px}
.links a{display:flex;justify-content:space-between;align-items:center;background:var(--card);border-radius:18px;padding:16px 20px;text-decoration:none;color:var(--ink);font-weight:600;box-shadow:0 2px 10px rgba(22,33,62,.06)}
.links a::after{content:"‹";color:var(--soft);font-size:22px}
[dir=ltr] .links a::after{content:"›"}
.sf label{display:block;font-weight:600;font-size:15px;margin:12px 0 4px}
.sf input,.sf textarea{width:100%;font:16px/1.5 inherit;font-family:inherit;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:11px 14px;min-height:46px}
.sf textarea{min-height:130px;resize:vertical}
.sf input:focus,.sf textarea:focus{outline:2px solid var(--gold);outline-offset:1px;border-color:transparent}
.sf button{border:0;cursor:pointer;font:700 16px -apple-system,sans-serif;margin-top:14px;min-height:46px}
.sf button:disabled{opacity:.6;cursor:default}
.sf .hp{position:absolute;width:1px;height:1px;padding:0;border:0;overflow:hidden;clip-path:inset(50%);opacity:0}
.sf{position:relative}
.sf .st{margin-top:10px;font-size:15px}.sf .st.bad{color:#C0392B}
.sf .note{color:var(--soft);font-size:14px;margin-top:8px}
.sent h2{margin-bottom:4px}
footer{border-top:1px solid var(--line);padding:22px 0 34px;color:var(--soft);font-size:15px}
footer nav{display:flex;flex-wrap:wrap;gap:8px 20px;margin-bottom:8px}
footer nav a{color:var(--ink);text-decoration:none;font-weight:600}
footer nav a[aria-current]{color:var(--soft)}
footer p{margin:0}
footer a.copy{color:var(--soft);text-decoration:none}
/* Language: Arabic by default; one language at a time once the script runs */
.js [lang=en].tx{display:none}
.js.en [lang=ar].tx{display:none}
.js.en [lang=en].tx{display:block}
"""

SCRIPT = """<script>
(function(){var d=document.documentElement;d.classList.add('js');
var en=/[?&]lang=en|#en/.test(location.href);
function set(e){d.classList.toggle('en',e);d.setAttribute('dir',e?'ltr':'rtl');d.setAttribute('lang',e?'en':'ar');
document.getElementById('lang').textContent=e?'العربية':'English';
document.querySelectorAll('footer nav a, footer a.copy, main a').forEach(function(a){var h=a.getAttribute('href');if(!h||/^(mailto:|https?:|#)/.test(h))return;var p=h.split('#'),b=p[0].split('?')[0],x=p.length>1?'#'+p[1]:'';a.setAttribute('href',(e?b+'?lang=en':b)+x)});}
document.getElementById('lang').onclick=function(){en=!en;set(en);history.replaceState(null,'',location.pathname+(en?'?lang=en':''));};
set(en);})();
</script>"""

def page(slug, title_ar, title_en, body_ar, body_en):
    def nav(lang):
        items = [("index.html", "الرئيسية", "Home"), ("support.html", "الدعم", "Support"),
                 ("privacy.html", "سياسة الخصوصية", "Privacy Policy"),
                 ("terms.html", "شروط الاستخدام", "Terms of Use")]
        out = []
        for href, ar, en in items:
            cur = ' aria-current="page"' if href == slug else ""
            out.append(f'<a href="{href}"{cur}>{ar if lang=="ar" else en}</a>')
        out.append(f'<a href="mailto:{EMAIL}">{EMAIL}</a>')
        return "".join(out)
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{title_ar} · كلمات</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Marhey:wght@700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<header><div class="wrap">
<a class="brand" href="index.html">{logo_img()}<span class="word">كلماتٌ</span></a>
<button class="lang" id="lang" type="button">English</button>
</div></header>
<main><div class="wrap">
<div class="tx" lang="ar" dir="rtl">
{body_ar}
</div>
<div class="tx" lang="en" dir="ltr">
{body_en}
</div>
</div></main>
<footer><div class="wrap">
<div class="tx" lang="ar" dir="rtl"><nav>{nav("ar")}</nav><p><a class="copy" href="copyright.html">© ٢٠٢٦ كلمات · جميع الحقوق محفوظة</a></p></div>
<div class="tx" lang="en" dir="ltr"><nav>{nav("en")}</nav><p><a class="copy" href="copyright.html">© 2026 Kalimat · All rights reserved</a></p></div>
</div></footer>
{SCRIPT}{FORM_SCRIPT if slug == 'support.html' else ''}
</body>
</html>
"""

def card(h, *ps, id=None):
    """A titled card. Each item becomes a <p>, except items that already start with <ul / <ol."""
    body = "".join(p if p.startswith(("<ul", "<ol")) else f"<p>{p}</p>" for p in ps)
    ida = f' id="{id}"' if id else ""
    return f'<section class="card"{ida}><h2>{h}</h2>{body}</section>'

def support_form(lang):
    """The contact form on the support page. Messages go to the admin panel's Kalimat inbox; replies go by email."""
    ar = lang == "ar"
    t = (lambda a, e: a if ar else e)
    return (f'<section class="card"><h2>{t("أرسل لنا رسالة", "Send us a message")}</h2>'
            f'<p>{t("اكتب مشكلتك أو سؤالك وسنرد عليك بالبريد الإلكتروني خلال يومين عمل.", "Tell us what went wrong or what you need. We reply by email within two working days.")}</p>'
            f'<form class="sf" novalidate data-lang="{lang}">'
            f'<label for="sn-{lang}">{t("الاسم", "Your name")}</label><input id="sn-{lang}" name="name" required maxlength="80" autocomplete="name">'
            f'<label for="se-{lang}">{t("البريد الإلكتروني", "Email")}</label><input id="se-{lang}" name="email" type="email" required maxlength="120" autocomplete="email" dir="ltr">'
            f'<label for="sm-{lang}">{t("المشكلة أو السؤال", "Your message")}</label><textarea id="sm-{lang}" name="message" required maxlength="3000"></textarea>'
            f'<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'
            f'<button class="cta" type="submit">{t("إرسال", "Send")}</button>'
            f'<p class="st" role="status" hidden></p>'
            f'<p class="note">{t("نستخدم اسمك وبريدك فقط للرد عليك. تفضّل البريد؟ راسلنا على " + MAIL + ".", "We only use your name and email to reply to you. Prefer email? Write to " + MAIL + ".")}</p>'
            f'</form></section>')

FORM_SCRIPT = """<script>
document.querySelectorAll('form.sf').forEach(function(f){var ar=f.dataset.lang==='ar',st=f.querySelector('.st'),b=f.querySelector('button');
function say(m,bad){st.hidden=false;st.textContent=m;st.className='st'+(bad?' bad':'')}
f.addEventListener('submit',function(e){e.preventDefault();
var n=f.name.value.trim(),em=f.email.value.trim(),m=f.message.value.trim();
if(!n||!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(em)||!m){say(ar?'اكتب اسمك وبريدك الإلكتروني ورسالتك.':'Please add your name, your email and your message.',true);return}
b.disabled=true;say(ar?'جارٍ الإرسال…':'Sending…');
fetch('__API__',{method:'POST',headers:{'Content-Type':'text/plain'},body:JSON.stringify({app:'kalimat',name:n,email:em,message:m,website:f.website.value,lang:f.dataset.lang})})
.then(function(r){return r.json().catch(function(){return{}}).then(function(j){if(!r.ok||!j.ok)throw j})})
.then(function(){f.closest('.card').innerHTML='<div class="sent"><h2>'+(ar?'وصلتنا رسالتك':'Message sent')+'</h2><p>'+(ar?'شكرًا لك. سنرد على ':'Thank you. We will reply to ')+em.replace(/[<>&"]/g,'')+(ar?' قريبًا.':' soon.')+'</p></div>'})
.catch(function(j){b.disabled=false;say((j&&j.error)||(ar?'تعذّر الإرسال. حاول مرة أخرى أو راسلنا بالبريد.':'Could not send. Try again, or email us.'),true)})})});
</script>""".replace("__API__", SUPPORT_API)

def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"

# Dates for the legal pages (Arabic-Indic digits for the Arabic text)
DATES_AR = "تاريخ السريان: ٢٦ نوفمبر ٢٠٢٦ · آخر تحديث: ٢١ ديسمبر ٢٠٢٦"
DATES_EN = "Effective: 26 November 2026 · Last updated: 21 December 2026"

# ---------- Home ----------
index_ar = """<h1>العب وتعلّم العربية</h1>
<p class="muted">كلمات متقاطعة وعجلة حروف، بآلاف المراحل وتحدٍّ جديد كل يوم.</p>
<ul class="links"><li><a href="support.html">الدعم والمساعدة</a></li><li><a href="privacy.html">سياسة الخصوصية</a></li><li><a href="terms.html">شروط الاستخدام</a></li></ul>"""
index_en = """<h1>Play and learn Arabic</h1>
<p class="muted">Arabic crosswords and a letter wheel, with thousands of levels and a new puzzle every day.</p>
<ul class="links"><li><a href="support.html">Support</a></li><li><a href="privacy.html">Privacy Policy</a></li><li><a href="terms.html">Terms of Use</a></li></ul>"""

# ---------- Support ----------
support_ar = "<h1>الدعم</h1><p class=\"muted\">نسعد بمساعدتك.</p>" + "".join([
    support_form("ar"),
    card("كيف ألعب؟",
         "<b>كلمات:</b> اسحب إصبعك على الحروف لتكوين كلمة، أو المس الحروف واحدًا تلو الآخر ثم المس ✓ في المنتصف.",
         "<b>الكلمات المتقاطعة:</b> المس أي مربع لتختاره، والمسه مرة ثانية للتبديل بين أفقي وعمودي، ثم اكتب الحروف."),
    card("كيف أفتح المستويات الأصعب؟",
         "أنهِ ٥ مراحل من سهل لفتح متوسط، و١٠ من متوسط لفتح صعب، و٢٠ من صعب لفتح متقدم، و٣٠ من متقدم لفتح خبير."),
    card("هل أحتاج إلى حساب؟",
         "لا، ولا يوجد تسجيل دخول أصلًا. عند فتح اللعبة أول مرة تختار اسمًا فقط (أو «لاحقًا»)، ويُنشأ لك حساب مخفي مرتبط بجهازك تلقائيًا لحفظ تقدّمك ومكانك في لوحة المتصدرين."),
    card("كيف أظهر في لوحة المتصدرين؟",
         "اختر اسمًا من ٣ إلى ١٦ حرفًا عند فتح اللعبة أول مرة، أو لاحقًا من <b>الإعدادات ← الحساب</b>. لا يظهر للاعبين الآخرين إلا هذا الاسم وعدد المراحل التي أنهيتها، والصورة والعلم إن اخترتهما من <b>الإعدادات ← الملف الشخصي</b>.",
         "يمكن أن يختار لاعبان الاسم نفسه: نضيف إلى كل اسم رقمًا خاصًا من ٤ خانات (مثل #١٢٣٤) لا يراه غيرك، وتجده بجانب اسمك في الإعدادات. اذكره إذا راسلتنا."),
    card("كيف أغيّر اسمي المستعار؟",
         "من <b>الإعدادات ← الحساب</b> المس اسمك المستعار واكتب اسمًا جديدًا. تُرفض الأسماء المسيئة، وكذلك ما يشبه بريدًا إلكترونيًا أو رقم هاتف أو رابطًا. ننصحك بألا تستخدم اسمك الحقيقي."),
    card("رأيت اسمًا مستعارًا مسيئًا",
         f"أرسل لنا الاسم كما يظهر في لوحة المتصدرين على {MAIL} وسنراجعه ونغيّره أو نحذفه إذا خالف <a href=\"terms.html\">شروط الاستخدام</a>."),
    card("هل يضيع تقدّمي إذا غيّرت جوالي؟",
         "لا. على iPhone وiPad يُحفظ تقدّمك تلقائيًا في iCloud، فافتح اللعبة على الجهاز الجديد بنفس حساب Apple وستجد مراحلك وعملاتك كما هي.",
         "ويبقى معك اسمك ومكانك في لوحة المتصدرين أيضًا: على iPhone وiPad يُحفظ حسابك المخفي في سلسلة مفاتيح iCloud، وعلى Android في النسخة الاحتياطية من Google، فيعود تلقائيًا على الجهاز الجديد دون تسجيل دخول."),
    card("كيف أحذف حسابي؟",
         "من داخل اللعبة: <b>الإعدادات ← الحساب ← حذف الحساب</b>. يحذف ذلك فورًا اسمك المستعار ومكانك في لوحة المتصدرين وتقدّمك وإحصاءات مراحلك المحفوظة على الإنترنت، ثم يحذف الحساب نفسه.",
         "يبقى تقدّمك على جهازك ما لم تختر أيضًا «مسح كل التقدم». حذف اللعبة من الجهاز وحده لا يحذف حسابك على الإنترنت.",
         f"إذا لم تتمكن من استخدام اللعبة، راسلنا على {MAIL} واذكر اسمك المستعار والرقم الذي بجانبه (مثل سارة #١٢٣٤)، وسنحذف بياناتك خلال ٣٠ يومًا. انظر أيضًا <a href=\"privacy.html\">سياسة الخصوصية</a>.",
         id="delete-account"),
    card("هل اللعبة مجانية؟",
         "نعم. كل المراحل الأساسية مجانية. تظهر إعلانات بين المراحل وشريط إعلاني في بعض الشاشات، ولا تظهر إعلانات أثناء حل الألغاز. ومن يريد مراحل لا نهائية يمكنه الاشتراك في «كلمات بلس» الشهري، ومن يريد معها اللعب بلا إعلانات يمكنه الاشتراك في عضوية VIP الشهرية، وكلاهما من الإعدادات.",
         "إذا نفدت عملاتك عند طلب تلميح، يمكنك اختياريًا مشاهدة إعلان قصير مقابل ٣٠ عملة (حتى ١٠ مرات في اليوم)، أو شراء حزمة عملات. لا يظهر إعلان العملات إلا إذا ضغطت أنت لمشاهدته."),
    card("شراء العملات",
         "حزم العملات اختيارية، وتتم عملية الدفع بالكامل عبر Apple أو Google Play. تُضاف العملات إلى رصيدك فورًا وتُحفظ مع تقدّمك. العملات المشتراة تُستهلك عند استخدامها، لذلك لا تُستعاد عبر «استعادة المشتريات». إذا لم تصلك عملات دفعت ثمنها، راسلنا على "
         f"{MAIL}. ولطلب استرداد المبلغ استخدم صفحة الاسترداد لدى Apple أو Google Play."),
    card("خيارات الخصوصية للإعلانات",
         "في أوروبا والمملكة المتحدة وسويسرا تسألك اللعبة أول مرة عن موافقتك على الإعلانات. يمكنك تغيير اختيارك في أي وقت من <b>الإعدادات ← خيارات الخصوصية للإعلانات</b>."),
])
support_en = "<h1>Support</h1><p class=\"muted\">We're happy to help.</p>" + "".join([
    support_form("en"),
    card("How do I play?",
         "<b>Letter wheel:</b> swipe across the letters to make a word, or tap them one by one and then tap ✓ in the middle.",
         "<b>Crossword:</b> tap a square to select it, tap it again to switch between across and down, then type the letters."),
    card("How do I unlock harder levels?",
         "Finish 5 Easy levels to unlock Medium, 10 Medium for Hard, 20 Hard for Advanced, and 30 Advanced for Expert."),
    card("Do I need an account?",
         "No, and there is no sign-in at all. The first time you open the game you just pick a name (or tap “Later”), and a hidden account tied to your device is created automatically to save your progress and your place on the leaderboard."),
    card("How do I join the leaderboard?",
         "Pick a name of 3 to 16 characters when you first open the game, or later in <b>Settings → Account</b>. Other players only see that name, how many levels you have finished, and the picture and flag if you pick them in <b>Settings → Profile</b>.",
         "Two players can use the same name: we add a private 4-digit number to each name (like #1234) that only you can see, next to your name in Settings. Mention it if you email us."),
    card("How do I change my nickname?",
         "In <b>Settings → Account</b>, tap your nickname and type a new one. Offensive names are rejected, and so is anything that looks like an email address, phone number or link. We recommend not using your real name."),
    card("I saw an offensive nickname",
         f"Send us the name as it appears on the leaderboard at {MAIL}. We will review it and change or remove it if it breaks the <a href=\"terms.html\">Terms of Use</a>."),
    card("Will I lose my progress on a new phone?",
         "No. On iPhone and iPad your progress is saved to iCloud automatically: open the game on your new device with the same Apple Account and everything is there.",
         "Your name and leaderboard place come with you too: the hidden account is kept in iCloud Keychain on iPhone and iPad, and in your Google backup on Android, so it comes back on the new device with no sign-in."),
    card("How do I delete my account?",
         "In the game: <b>Settings → Account → Delete account</b>. This immediately deletes your nickname and leaderboard entry, your online progress and level stats, and then the account itself.",
         "Progress on your device stays unless you also choose “Erase all progress”. Deleting the app alone does not delete your online account.",
         f"If you can't use the game, email {MAIL} with your nickname and the number next to it (like Sara #1234), and we will delete your data within 30 days. See also the <a href=\"privacy.html\">Privacy Policy</a>.",
         id="delete-account-en"),
    card("Is it free?",
         "Yes. All the main levels are free. There are ads between levels and a banner on some screens, never while you solve a puzzle. If you'd like endless levels, you can subscribe to the monthly Kalimat Plus; for endless levels with no ads, join the monthly Kalimat VIP membership. Both are in Settings.",
         "If you run out of coins when you ask for a hint, you can choose to watch a short ad for 30 coins (up to 10 times a day) or buy a coin pack. That ad only plays when you tap to watch it."),
    card("Buying coins",
         f"Coin packs are optional, and payment is handled entirely by Apple or Google Play. Coins are added to your balance straight away and saved with your progress. Bought coins are used up when you spend them, so they can't be brought back with “Restore purchases”. If coins you paid for didn't arrive, email {MAIL}. For a refund, use Apple's or Google Play's refund page."),
    card("Privacy choices for ads",
         "In Europe, the UK and Switzerland the game asks for your consent to ads the first time. You can change your choice at any time in <b>Settings → Privacy choices for ads</b>."),
])

# ---------- Privacy ----------
privacy_ar = f"<h1>سياسة الخصوصية</h1><p class=\"muted\">{DATES_AR}</p>" + "".join([
    card("باختصار",
         "كلمات لعبة كلمات عربية يطوّرها ممدوح النويلة («نحن»). لا يوجد في اللعبة تسجيل دخول، ولا نطلب بريدك الإلكتروني. ولتشغيل الميزات عبر الإنترنت نحفظ قدرًا محدودًا من البيانات في خدمة Firebase من Google: معرّف حساب عشوائي مرتبط بجهازك، وتقدّمك في اللعبة وإحصاءات المراحل، والاسم المستعار الذي تختاره للوحة المتصدرين إن اخترت واحدًا، والصورة والعلم إن اخترتهما.",
         "لا نبيع بياناتك، ولا نتتبعك عبر تطبيقات الشركات الأخرى أو مواقعها. الإعلانات في اللعبة يقدّمها Google AdMob (انظر «الإعلانات» أدناه)."),
    card("من المسؤول عن بياناتك؟",
         f"المطوّر ممدوح النويلة هو الذي يقرّر كيف تُستخدم هذه البيانات (المسؤول عن البيانات)، ويمكنك التواصل معه على {MAIL}. وتحفظ Google (عبر Firebase) البيانات وتعالجها نيابةً عنا بصفتها مزوّد خدمة (معالج بيانات) وفق شروط Firebase الخاصة بحماية البيانات.",
         "تعمل الميزات عبر الإنترنت (لوحة المتصدرين والمزامنة بين الأجهزة) في إصدارات اللعبة التي تتضمنها فقط. الإصدارات الأقدم لا تجمع أيًّا من البيانات المذكورة أدناه."),
    card("ما الذي نجمعه ولماذا؟",
         ul("<b>معرّف الحساب:</b> عند فتح اللعبة أول مرة يُنشئ Firebase تلقائيًا حسابًا مجهول الهوية برقم عشوائي، لا يرتبط باسمك. نستخدمه لحفظ تقدّمك على الإنترنت ولاحتساب لعبك ضمن إحصاءات اللعبة.",
            "<b>التقدّم في اللعبة:</b> عدد المراحل المكتملة في كل نمط، وأعلى مرحلة وصلت إليها، والمرحلة الحالية، والألغاز اليومية التي أنهيتها، والعملات، ومجموع نقاطك.",
            "<b>إحصاءات المراحل:</b> لكل مرحلة تنهيها: الوقت الذي استغرقته، وعدد التلميحات، والمحاولات الخاطئة، والكلمات الإضافية، ووقت الإنهاء. نستخدمها لتشغيل اللعبة، ولمعرفة المراحل الصعبة جدًا أو السهلة جدًا، وأين يتوقف اللاعبون، ولتحسين المراحل وتخطيط مراحل جديدة.",
            "<b>معلومات تقنية:</b> نوع النظام (iOS أو Android)، وإصدار اللعبة، ولغتها، وتاريخ إنشاء الحساب وآخر نشاط. ويعالج Firebase أيضًا عنوان IP ومعلومات الجهاز التقنية لتأمين الحساب ومنع إساءة الاستخدام.",
            "<b>الرقم الخاص:</b> عند اختيار اسم مستعار نضيف إليه رقمًا عشوائيًا من ٤ خانات حتى يستطيع لاعبان استخدام الاسم نفسه. لا يظهر للاعبين الآخرين، ونستخدمه لمعرفة حسابك إذا راسلتنا.",
            "<b>الاسم المستعار:</b> تختاره عند فتح اللعبة أول مرة أو لاحقًا (اختياري)، ويظهر علنًا في لوحة المتصدرين مع عدد المراحل التي أنهيتها ونوع جهازك (iOS أو Android). يجب أن يكون من ٣ إلى ١٦ حرفًا، ويمرّ بفلتر تلقائي. لا يظهر في لوحة المتصدرين من لم يختر اسمًا.",
            "<b>الصورة والعلم (اختياريان):</b> يمكنك اختيار صورة من مجموعة صور جاهزة داخل اللعبة وعلم دولة. لا نرفع أي صورة من جهازك، ونحفظ فقط رمز الصورة المختارة ورمز الدولة (مثل QA)، ويظهران علنًا بجانب اسمك في لوحة المتصدرين. الدولة تختارها أنت ولا نحدد موقعك.",
            "<b>عضوية VIP:</b> هل حسابك عضو VIP (اشتراك أو هدية منا)، ويظهر تاج بجانب اسمك في لوحة المتصدرين للأعضاء. وإذا منحناك العضوية هدية نحفظ مدتها وملاحظة داخلية.")),
    card("ما الذي لا نجمعه",
         "لا نطلب اسمك الحقيقي، ولا نصل إلى جهات اتصالك أو موقعك الدقيق أو صورك أو الميكروفون، ولا نستخدم معرّف الإعلانات (لا تطلب اللعبة إذن التتبع على iPhone، وأزلنا إذن معرّف الإعلانات على Android)، ولا نتتبعك عبر تطبيقات الشركات الأخرى أو مواقعها، ولا توجد في اللعبة محادثة أو رسائل بين اللاعبين."),
    card("من يرى بياناتك؟",
         ul("<b>اللاعبون الآخرون:</b> يرون فقط اسمك المستعار (دون الرقم الخاص) وعدد مراحلك ونوع جهازك، والصورة والعلم إن اخترتهما، وتاج VIP للأعضاء، في لوحة المتصدرين، إذا اخترت اسمًا.",
            "<b>المطوّر:</b> يرى تقدّمك وإحصاءات مراحلك والمعلومات التقنية واسمك المستعار عبر لوحة إدارة خاصة، لتشغيل اللعبة وتحسينها والحفاظ على عدالة لوحة المتصدرين.",
            "<b>Google:</b> بصفتها مزوّد الخدمة الذي يحفظ البيانات لنا، وعبر AdMob عندما تختار مشاهدة إعلان (انظر «الإعلانات» أدناه).",
            "لا نبيع بياناتك ولا نشاركها مع معلنين أو وسطاء بيانات. وقد نفصح عنها إذا ألزمنا القانون بذلك.")),
    card("التخزين على جهازك وفي iCloud",
         "يُحفظ تقدّمك أولًا على جهازك، والنسخة على الإنترنت مجرد نسخة مطابقة. على iPhone وiPad تُحفظ نسخة من تقدّمك في مساحة iCloud الخاصة بحساب Apple الخاص بك، ويُحفظ مفتاح حسابك المخفي في سلسلة مفاتيح iCloud، حتى تستعيد تقدّمك واسمك على جهاز جديد دون تسجيل دخول؛ هذه النسخ تخصّك وحدك ولا نستطيع الوصول إليها. وعلى Android يضمّ النسخ الاحتياطي من Google في جهازك (إذا كان مفعّلًا) تقدّمك ومفتاح حسابك المخفي واسمك للغرض نفسه."),
    card("لا يوجد تسجيل دخول",
         "لا تطلب اللعبة حساب Apple أو Google أو بريدًا إلكترونيًا أو كلمة مرور. حسابك هو حساب مخفي مجهول الهوية مرتبط بجهازك، وكل ما تختاره هو الاسم المستعار."),
    card("حذف حسابك",
         "من داخل اللعبة: <b>الإعدادات ← الحساب ← حذف الحساب</b>. يحذف ذلك اسمك المستعار ومكانك في لوحة المتصدرين، وإحصاءات مراحلك، وسجلّ تقدّمك على الإنترنت، ثم حسابك في Firebase. يبقى التقدّم المحفوظ على جهازك ما لم تختر أيضًا «مسح كل التقدم».",
         f"عبر البريد: راسلنا على {MAIL} واذكر اسمك المستعار والرقم الخاص الذي بجانبه في الإعدادات، وسنحذف بياناتك خلال ٣٠ يومًا. قد نطلب معلومات إضافية للتأكد من أن الحساب لك. حذف اللعبة من جهازك وحده لا يحذف بياناتك على الإنترنت."),
    card("مدة الاحتفاظ بالبيانات",
         "نحتفظ ببياناتك ما دام حسابك موجودًا. الحسابات التي لا يُسجَّل فيها أي نشاط لمدة ٢٤ شهرًا قد تُحذف مع بياناتها. وعند حذف الحساب تُزال بياناته من قاعدة بياناتنا فورًا، وتُزال أي نسخ متبقية لدى Google وفق المدد التي تحددها Google.",
         "قد نحتفظ بإحصاءات عامة لا تحدد هويتك، مثل متوسط الوقت اللازم لحل مرحلة معينة."),
    card("الأطفال",
         "كلمات لعبة لجمهور عام ومناسبة لجميع الأعمار، وقد صمّمناها بحيث لا تظهر معلومات الأطفال للآخرين: لا يوجد تسجيل دخول ولا نطلب بريدًا، والاسم المستعار اختياري ويمرّ بفلتر، ولا تُعرض أسماء حقيقية، ولا توجد محادثة أو نصوص حرّة يراها الآخرون.",
         f"لا نطلب من الأطفال معلومات أكثر مما تحتاجه اللعبة لتعمل. ننصح الأطفال بألا يكتبوا أسماءهم الحقيقية. ويمكن للوالدين مراسلتنا على {MAIL} لحذف بيانات حساب طفلهم."),
    card("نقل البيانات خارج بلدك",
         "تُحفظ البيانات على خوادم Google، وقد تكون في بلد غير بلدك. تلتزم Google بضمانات لحماية البيانات عند نقلها وفق شروط معالجة البيانات الخاصة بخدماتها."),
    card("أمان البيانات",
         "تُنقل البيانات مشفّرة (HTTPS)، وتمنع قواعد الأمان في قاعدة البيانات أي شخص غيرك وغير المطوّر من قراءة بياناتك الخاصة، ويُحفظ مفتاح حسابك على iPhone في سلسلة المفاتيح (Keychain). لا يوجد نظام آمن تمامًا، لكننا نتخذ إجراءات معقولة لحماية بياناتك."),
    card("حقوقك",
         "بحسب مكان إقامتك (مثل اللائحة العامة لحماية البيانات GDPR في أوروبا، أو قانون حماية البيانات الشخصية KVKK في تركيا)، قد يحق لك: الحصول على نسخة من بياناتك، وتصحيحها (ويمكنك تغيير اسمك المستعار من اللعبة مباشرة)، وحذفها، والاعتراض على استخدامها في تحسين المراحل أو طلب تقييده، وتقديم شكوى إلى سلطة حماية البيانات في بلدك.",
         "نستخدم البيانات لتقديم اللعبة التي طلبتها (التقدّم والمزامنة ولوحة المتصدرين)، ولمصلحتنا المشروعة في تحسين المراحل والحفاظ على عدالة لوحة المتصدرين.",
         f"لممارسة أي من هذه الحقوق راسلنا على {MAIL} وسنرد خلال المدة التي يحددها القانون."),
    card("الإعلانات (Google AdMob)",
         "تعرض اللعبة إعلانًا بين المراحل (كل مرحلتين على الأكثر) وشريطًا إعلانيًا في الشاشة الرئيسية وخريطة المراحل ولوحة المتصدرين، ولا تعرض إعلانات أثناء حل الألغاز. وعندما تنفد عملاتك يمكنك اختياريًا مشاهدة إعلان مقابل عملات. أعضاء VIP لا يرون الإعلانات بين المراحل ولا الشريط الإعلاني (اشتراك «كلمات بلس» لا يزيل الإعلانات). يقدّم هذه الإعلانات Google AdMob، وهي خدمة من Google.",
         "عند طلب إعلان وعرضه يجمع Google معلومات مثل عنوان IP، ونوع الجهاز ونظامه، ولغة الجهاز، ومعلومات التطبيق، وتفاعلك مع الإعلان، ومعرّفًا خاصًا بالتطبيق، وذلك لعرض الإعلان وقياسه ومنع الاحتيال. لا نعطي Google معرّف الإعلانات في جهازك، ولا اسمك المستعار أو تقدّمك. ونطلب من Google إعلانات مناسبة لجميع الأعمار فقط.",
         "في المنطقة الاقتصادية الأوروبية والمملكة المتحدة وسويسرا تعرض اللعبة رسالة موافقة من Google قبل أي إعلان، ويمكنك تغيير اختيارك في أي وقت من <b>الإعدادات ← خيارات الخصوصية للإعلانات</b>. لمعرفة كيف يستخدم Google البيانات: <a href=\"https://policies.google.com/technologies/partner-sites\">policies.google.com/technologies/partner-sites</a>."),
    card("المشتريات",
         "يمكنك اختياريًا شراء حزم عملات أو الاشتراك في «كلمات بلس» أو عضوية VIP داخل اللعبة. تتم أي عملية دفع بالكامل عبر Apple أو Google Play، ولا نرى أبدًا بيانات بطاقتك أو اسمك. لا نتلقى إلا تأكيدًا بأن الشراء تم ورمز المنتج وحالة الاشتراك، لنضيف العملات أو نفعّل الاشتراك."),
    card("التغييرات على هذه السياسة",
         "إذا غيّرنا هذه السياسة سنحدّث هذه الصفحة وتاريخ «آخر تحديث». وإذا كان التغيير جوهريًا سنخبرك داخل اللعبة أو قبل أن يسري."),
    card("تواصل معنا", f"لأي سؤال عن الخصوصية: {MAIL}"),
])
privacy_en = f"<h1>Privacy Policy</h1><p class=\"muted\">{DATES_EN}</p>" + "".join([
    card("In short",
         "Kalimat is an Arabic word game made by Mamdouh Alnweila (“we”). There is no sign-in and we never ask for your email. To run the online features we keep a small amount of data in Google Firebase: a random account ID tied to your device, your game progress and level stats, the nickname you pick for the leaderboard, if you pick one, and the picture and flag, if you pick them.",
         "We don't sell your data and we don't track you across other companies' apps or websites. Ads in the game are served by Google AdMob (see “Ads” below)."),
    card("Who is responsible for your data",
         f"The developer, Mamdouh Alnweila, decides how this data is used (the data controller) and can be reached at {MAIL}. Google, through Firebase, stores and processes the data for us as a service provider (data processor) under Firebase's data protection terms.",
         "Online features (the leaderboard and syncing between devices) work only in versions of the game that include them. Earlier versions collect none of the data below."),
    card("What we collect and why",
         ul("<b>Account ID:</b> the first time you open the game, Firebase automatically creates an anonymous account with a random ID that is not linked to your name. We use it to save your progress online and to count your play in the game's statistics.",
            "<b>Game progress:</b> levels finished in each mode, the highest level reached, the level you are on, daily puzzles finished, coins and your total score.",
            "<b>Level stats:</b> for each level you finish: time taken, hints used, wrong tries, bonus words found and when you finished. We use these to run the game, to see which levels are too hard or too easy and where players stop, and to improve levels and plan new ones.",
            "<b>Technical details:</b> platform (iOS or Android), app version, app language, and when your account was created and last active. Firebase also processes your IP address and technical device information to keep the account secure and prevent abuse.",
            "<b>Private number:</b> when you choose a nickname we add a random 4-digit number to it, so two players can use the same name. Other players never see it; we use it to find your account if you contact us.",
            "<b>Nickname:</b> chosen when you first open the game or later (optional). It is shown publicly on the leaderboard together with the number of levels you have finished and your platform (iOS or Android). Nicknames are 3–16 characters and pass an automatic filter. Players without a nickname never appear on the leaderboard.",
            "<b>Picture and flag (optional):</b> you can pick a picture from a built-in set in the game and a country flag. Nothing is uploaded from your device: we store only the id of the picture you picked and the country code (such as QA), and both are shown publicly next to your name on the leaderboard. You choose the country; we don't determine your location.",
            "<b>VIP membership:</b> whether your account is a VIP member (subscription or a gift from us); members get a crown next to their name on the leaderboard. If we give you VIP as a gift, we store how long it lasts and an internal note.")),
    card("What we don't collect",
         "We don't ask for your real name, and we don't access your contacts, precise location, photos or microphone. We don't use the advertising identifier (the game never asks for tracking permission on iPhone, and the advertising ID permission is removed on Android), we don't track you across other companies' apps or websites, and there is no chat or messaging between players."),
    card("Who can see your data",
         ul("<b>Other players:</b> only your nickname (without the private number), number of levels finished, platform, the picture and flag if you picked them, and the VIP crown for members, on the leaderboard, and only if you chose a nickname.",
            "<b>The developer:</b> your progress, level stats, technical details and nickname, through a private admin dashboard, to run and improve the game and keep the leaderboard fair.",
            "<b>Google:</b> as the service provider that stores the data for us, and through AdMob when you choose to watch an ad (see “Ads” below).",
            "We don't sell your data or share it with advertisers or data brokers. We may disclose it if the law requires us to.")),
    card("Storage on your device and in iCloud",
         "Your progress is saved on your device first; the online copy is a mirror. On iPhone and iPad, a copy of your progress is kept in your own iCloud key-value storage and the key to your hidden account in your iCloud Keychain, so a new device gets your progress and name back with no sign-in. Only you can access those copies; we cannot see them. On Android, your Google device backup (if turned on) includes your progress, the hidden account key and your nickname for the same purpose."),
    card("No sign-in",
         "The game never asks for an Apple or Google account, an email address or a password. Your account is a hidden anonymous account tied to your device; the only thing you choose is a nickname."),
    card("Deleting your account",
         "In the game: <b>Settings → Account → Delete account</b>. This deletes your nickname and leaderboard entry, your level stats, your online progress record and then your Firebase account. Progress saved on your device stays unless you also choose “Erase all progress”.",
         f"By email: write to {MAIL} with your nickname and the private number shown next to it in Settings, and we will delete your data within 30 days. We may ask for details to confirm the account is yours. Deleting the app from your device does not by itself delete your online data."),
    card("How long we keep data",
         "We keep your data for as long as your account exists. Accounts with no activity for 24 months may be deleted together with their data. When an account is deleted, its data is removed from our database straight away, and any remaining copies in Google's systems are removed on Google's own deletion schedule.",
         "We may keep general statistics that do not identify you, such as the average time taken to solve a level."),
    card("Children",
         "Kalimat is a general-audience game suitable for all ages. We designed it so that children's information is not shown to others: there is no sign-in and no email, nicknames are optional and filtered, real names are never shown, and there is no chat or free text visible to other players.",
         f"We don't ask children for more information than the game needs to work. We encourage children not to use their real name. Parents can email {MAIL} to have their child's account data deleted."),
    card("International transfers",
         "Data is stored on Google's servers, which may be in a country other than yours. Google provides safeguards for such transfers under its data processing terms for its services."),
    card("Security",
         "Data is encrypted in transit (HTTPS). Database security rules stop anyone other than you and the developer from reading your private data, and on iPhone the key to your account is kept in the Keychain. No system is perfectly secure, but we take reasonable steps to protect your data."),
    card("Your rights",
         "Depending on where you live (for example under the GDPR in Europe or the KVKK in Türkiye), you may have the right to get a copy of your data, correct it (you can change your nickname in the game at any time), delete it, object to or restrict its use for improving levels, and complain to your data protection authority.",
         "We use data to provide the game you asked for (progress, syncing and the leaderboard) and for our legitimate interest in improving levels and keeping the leaderboard fair.",
         f"To use any of these rights, email {MAIL}. We will reply within the time the law requires."),
    card("Ads (Google AdMob)",
         "The game shows an ad between levels (at most every two levels) and a banner on the home screen, the level map and the leaderboard, never while you solve a puzzle. When you run out of coins you can also choose to watch an ad for coins. VIP members see no ads between levels and no banners (Kalimat Plus does not remove ads). These ads are served by Google AdMob, a Google service.",
         "When an ad is requested and shown, Google collects information such as your IP address, device type and operating system, device language, app information, how you interact with the ad and an app-specific identifier, to show and measure the ad and to prevent fraud. We don't give Google your device's advertising identifier, your nickname or your progress, and we ask Google for ads suitable for all ages only.",
         "In the European Economic Area, the UK and Switzerland the game shows Google's consent message before any ad, and you can change your choice at any time in <b>Settings → Privacy choices for ads</b>. To learn how Google uses data: <a href=\"https://policies.google.com/technologies/partner-sites\">policies.google.com/technologies/partner-sites</a>."),
    card("Purchases",
         "You can choose to buy coin packs or subscribe to Kalimat Plus or Kalimat VIP in the game. Any payment is handled entirely by Apple or Google Play. We never see your card details or your name; we only receive confirmation that the purchase was made, which product it was and whether the subscription is active, so we can add the coins or turn your subscription on."),
    card("Changes to this policy",
         "If we change this policy we will update this page and the “last updated” date. If a change is significant, we will tell you in the game or before it takes effect."),
    card("Contact", f"Privacy questions: {MAIL}"),
])

# ---------- Terms of Use ----------
terms_ar = f"<h1>شروط الاستخدام</h1><p class=\"muted\">{DATES_AR}</p>" + "".join([
    card("مرحبًا بك",
         "هذه الشروط تنظّم استخدامك للعبة كلمات التي يطوّرها ممدوح النويلة («نحن»). باستخدامك اللعبة فإنك توافق عليها، فإن لم توافق فيُرجى عدم استخدام اللعبة. "
         "وتوضّح <a href=\"privacy.html\">سياسة الخصوصية</a> كيف نتعامل مع بياناتك."),
    card("ترخيص الاستخدام",
         "نمنحك ترخيصًا شخصيًا غير حصري وغير قابل للنقل لاستخدام اللعبة على أجهزتك لأغراض غير تجارية. لا يجوز لك نسخ المراحل أو استخراجها أو إعادة نشرها، أو تفكيك اللعبة أو التعديل عليها، أو استخدام برامج آلية أو أي وسيلة غش للتأثير في التقدّم أو لوحة المتصدرين."),
    card("الحساب",
         "لا يوجد تسجيل دخول. عند فتح اللعبة يُنشأ لك حساب مخفي مجهول الهوية مرتبط بجهازك تلقائيًا لحفظ تقدّمك، وتختار اسمًا مستعارًا إن أردت. يمكنك حذف حسابك في أي وقت من <b>الإعدادات ← الحساب ← حذف الحساب</b>."),
    card("الأسماء المستعارة ولوحة المتصدرين",
         "عند اختيار اسم مستعار يجب ألا يكون:",
         ul("مسيئًا أو بذيئًا أو يحضّ على الكراهية؛",
            "منتحلًا لشخص آخر أو جهة أخرى، أو موحيًا بأنك تمثّلنا؛",
            "متضمنًا معلومات شخصية مثل اسمك الكامل أو رقم هاتف أو بريد إلكتروني أو رابط أو حساب على وسائل التواصل."),
         "يحق لنا تغيير أي اسم مستعار أو حذفه، وحذف أي مدخل من لوحة المتصدرين، وإعادة ضبط النتائج التي تبدو غير طبيعية، دون إشعار مسبق، حفاظًا على لعبة آمنة وعادلة للجميع. ويمكنك الإبلاغ عن أي اسم على "
         f"{MAIL}."),
    card("العملات داخل اللعبة",
         "العملات التي تكسبها في اللعبة لا قيمة نقدية لها، ولا يمكن استبدالها بمال، ولا نقلها إلى شخص آخر أو بيعها. قد تضيع إذا مسحت تقدّمك أو حذفت حسابك، وقد نعدّل طريقة كسبها أو استخدامها."),
    card("المشتريات والإعلانات",
         "يمكنك شراء حزم عملات اختيارية. العملات المشتراة ترخيص محدود للاستخدام داخل اللعبة فقط، وتُستهلك عند استخدامها، ولا تُستعاد عبر «استعادة المشتريات»، ولا قيمة نقدية لها خارج اللعبة. وتخضع أي عملية شراء واسترداد لشروط Apple أو Google، ولا نرى أبدًا بيانات الدفع.",
         "تعرض اللعبة إعلانات بين المراحل وشريطًا إعلانيًا في بعض الشاشات (ليس أثناء حل الألغاز). ويمكنك أيضًا اختياريًا مشاهدة إعلانات بمكافأة مقابل عملات، بحد أقصى يومي. قد نغيّر عدد العملات أو الحد اليومي أو عدد الإعلانات ومواضعها. انظر <a href=\"privacy.html\">سياسة الخصوصية</a>."),
    card("الاشتراكات: كلمات بلس وعضوية VIP",
         "نقدّم اشتراكين شهريين اختياريين يُجدَّدان تلقائيًا، ويمكنك أن تملك واحدًا منهما في كل مرة. «كلمات بلس» يفتح المراحل اللانهائية بعد المراحل الأساسية، وتبقى الإعلانات معه. أما عضوية VIP فتشمل: إزالة الإعلانات بين المراحل والشريط الإعلاني، والمراحل اللانهائية بعد المراحل الأساسية، وتاجًا ذهبيًا بجانب اسمك في الترتيب العالمي. تبقى إعلانات «شاهد واربح عملات» متاحة لمن يختار مشاهدتها.",
         ul("يُعرض السعر في المتجر قبل الشراء، ويُخصم من حساب Apple أو Google Play عند تأكيد الشراء.",
            "يتجدد الاشتراك تلقائيًا كل شهر بالسعر نفسه ما لم تُلغه قبل نهاية الفترة الحالية بـ٢٤ ساعة على الأقل.",
            "يمكنك إدارة الاشتراك أو إلغاؤه في أي وقت من إعدادات حساب Apple (الاشتراكات) أو من Google Play ← الدفعات والاشتراكات. حذف اللعبة لا يلغي الاشتراك.",
            "يمكنك استعادة اشتراكك على جهاز آخر بالحساب نفسه من «استعادة المشتريات». ويمكنك الترقية من بلس إلى VIP في أي وقت، فيحل VIP محل بلس.",
            "تخضع المبالغ المستردة لشروط Apple أو Google."),
         "قد نمنح عضوية VIP مجانًا لبعض اللاعبين، ويحق لنا إنهاء العضوية المجانية في أي وقت."),
    card("نسخة App Store",
         f"إذا نزّلت اللعبة من App Store فإن <a href=\"{EULA}\">اتفاقية ترخيص المستخدم النهائي القياسية من Apple</a> تسري عليك أيضًا. وإذا نزّلتها من Google Play فتسري شروط خدمة Google Play على التنزيل والمشتريات."),
    card("المحتوى والحقوق",
         "تصميم اللعبة ومراحلها وتعريفاتها وشعارها من إعداد كلمات، وجميع الحقوق محفوظة. قائمة الكلمات مبنية جزئيًا على FrequencyWords بترخيص CC BY-SA 4.0. التفاصيل في صفحة <a href=\"copyright.html\">الحقوق</a>."),
    card("توفّر اللعبة وإخلاء المسؤولية",
         "نبذل جهدنا لتكون اللعبة دقيقة وتعمل جيدًا، لكننا نقدّمها «كما هي». قد تحتوي التعريفات أو المراحل على أخطاء، ونرحّب بإبلاغنا عنها. وقد نغيّر اللعبة أو المراحل أو الميزات عبر الإنترنت أو نوقفها مؤقتًا أو نهائيًا، ولا نضمن أن تعمل دون انقطاع."),
    card("حدود المسؤولية",
         "في الحدود التي يسمح بها القانون، لا نتحمّل المسؤولية عن أي أضرار غير مباشرة أو فقدان للبيانات أو التقدّم ينتج عن استخدام اللعبة. ولا يحدّ أي شيء في هذه الشروط من حقوقك التي لا يجوز تقييدها بموجب القانون المعمول به في بلدك."),
    card("الإيقاف",
         "يمكنك التوقف عن استخدام اللعبة وحذف حسابك في أي وقت. ويحق لنا تعليق وصولك إلى الميزات عبر الإنترنت أو إنهاؤه إذا خالفت هذه الشروط."),
    card("التغييرات",
         "قد نحدّث هذه الشروط من وقت لآخر، وسننشر النسخة الجديدة في هذه الصفحة مع تاريخ التحديث. استمرارك في استخدام اللعبة بعد سريان التغييرات يعني موافقتك عليها."),
    card("تواصل معنا",
         f"لأي سؤال أو مشكلة راسلنا على {MAIL}، وسنحاول حلّها وديًا قبل أي إجراء آخر."),
])
terms_en = f"<h1>Terms of Use</h1><p class=\"muted\">{DATES_EN}</p>" + "".join([
    card("Welcome",
         "These terms cover your use of Kalimat, a game made by Mamdouh Alnweila (“we”). By using the game you agree to them; if you don't agree, please don't use the game. "
         "Our <a href=\"privacy.html\">Privacy Policy</a> explains how we handle your data."),
    card("Your licence to play",
         "We give you a personal, non-exclusive, non-transferable licence to use the game on your devices for non-commercial purposes. Please don't copy, extract or republish the levels, reverse-engineer or modify the game, or use bots or any other cheat to affect progress or the leaderboard."),
    card("Your account",
         "There is no sign-in. When you open the game, a hidden anonymous account tied to your device is created automatically to save your progress, and you may pick a nickname. You can delete your account at any time from <b>Settings → Account → Delete account</b>."),
    card("Nicknames and the leaderboard",
         "When you choose a nickname, it must not:",
         ul("be offensive, obscene or hateful;",
            "impersonate another person or organisation, or suggest that you represent us;",
            "contain personal information such as your full name, a phone number, an email address, a link or a social media handle."),
         "To keep the game safe and fair for everyone, we may change or remove any nickname, remove any leaderboard entry and reset scores that look suspicious, without notice. You can report a nickname to "
         f"{MAIL}."),
    card("In-game coins",
         "Coins you earn in the game have no cash value. They cannot be exchanged for money, transferred to anyone else or sold. They may be lost if you erase your progress or delete your account, and we may change how they are earned or used."),
    card("Purchases and ads",
         "You can buy optional coin packs. Bought coins are a limited licence to use in the game only; they are used up when spent, can't be restored with “Restore purchases” and have no cash value outside the game. All purchases and refunds are governed by Apple's or Google's terms, and we never see your payment details.",
         "The game shows ads between levels and a banner on some screens (never while you solve a puzzle). You can also choose to watch rewarded ads for coins, up to a daily limit. We may change the number of coins, the daily limit, or how many ads there are and where. See the <a href=\"privacy.html\">Privacy Policy</a>."),
    card("Subscriptions: Kalimat Plus and Kalimat VIP",
         "We offer two optional monthly subscriptions that renew automatically; you can hold one at a time. Kalimat Plus unlocks the endless levels after the main levels; ads stay. Kalimat VIP removes the ads between levels and the banners, unlocks the endless levels after the main levels, and adds a gold crown next to your name on the leaderboard. The optional “watch an ad for coins” ads stay available if you choose to watch them.",
         ul("The price is shown in the store before you buy and is charged to your Apple or Google Play account when you confirm.",
            "It renews every month at the same price unless you cancel at least 24 hours before the current period ends.",
            "You can manage or cancel it at any time in your Apple Account settings (Subscriptions) or in Google Play → Payments &amp; subscriptions. Deleting the game does not cancel it.",
            "You can get it back on another device with the same account using “Restore purchases”. You can move up from Plus to VIP at any time; VIP then replaces Plus.",
            "Refunds are governed by Apple's or Google's terms."),
         "We may give VIP free to some players, and we may end a free membership at any time."),
    card("App Store copies",
         f"If you downloaded the game from the App Store, <a href=\"{EULA}\">Apple's Standard Licensed Application End User License Agreement</a> also applies to you. If you downloaded it from Google Play, the Google Play Terms of Service apply to the download and any purchases."),
    card("Content and rights",
         "The game design, levels, clues and logo are by Kalimat. All rights reserved. The word list is partly based on FrequencyWords, licensed under CC BY-SA 4.0. Details are on the <a href=\"copyright.html\">copyright page</a>."),
    card("Availability and no warranty",
         "We work hard to make the game accurate and reliable, but it is provided “as is”. Clues or levels may contain mistakes, and we welcome reports. We may change, pause or discontinue the game, its levels or its online features, and we can't promise it will always be available without interruption."),
    card("Limitation of liability",
         "To the extent the law allows, we are not liable for indirect damages or for loss of data or progress arising from use of the game. Nothing in these terms limits any rights you have that cannot be limited under the law of your country."),
    card("Ending your use",
         "You can stop using the game and delete your account at any time. We may suspend or end your access to the online features if you break these terms."),
    card("Changes",
         "We may update these terms from time to time and will post the new version on this page with its date. If you keep using the game after the changes take effect, you accept them."),
    card("Contact",
         f"For any question or problem, email {MAIL}. We will try to sort it out with you informally first."),
])

# ---------- Copyright ----------
copyright_ar = "<h1>جميع الحقوق محفوظة</h1><p class=\"muted\">© ٢٠٢٦ كلمات</p>" + "".join([
    card("الحقوق", "تصميم لعبة كلمات ومراحلها وتعريفاتها من إعداد كلمات، وجميع الحقوق محفوظة. انظر أيضًا <a href=\"terms.html\">شروط الاستخدام</a>."),
    card("قائمة الكلمات", 'مبنية جزئيًا على FrequencyWords من Hermit Dave، بترخيص <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>، مع تعريفات أصلية.'),
    card("خط العنوان", 'Marhey، حقوق النشر 2022 The Marhey Project Authors، بترخيص <a href="https://openfontlicense.org">SIL Open Font License 1.1</a>.'),
    card("خط الموقع", 'Readex Pro، حقوق النشر 2019 The Readex Pro Project Authors، بترخيص <a href="https://openfontlicense.org">SIL Open Font License 1.1</a>.'),
])
copyright_en = "<h1>All rights reserved</h1><p class=\"muted\">© 2026 Kalimat</p>" + "".join([
    card("Rights", "The Kalimat game design, levels and clues are by Kalimat. All rights reserved. See also the <a href=\"terms.html\">Terms of Use</a>."),
    card("Word list", 'Partly based on FrequencyWords by Hermit Dave, licensed under <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>, with original definitions.'),
    card("Title font", 'Marhey, Copyright 2022 The Marhey Project Authors, licensed under the <a href="https://openfontlicense.org">SIL Open Font License 1.1</a>.'),
    card("Website font", 'Readex Pro, Copyright 2019 The Readex Pro Project Authors, licensed under the <a href="https://openfontlicense.org">SIL Open Font License 1.1</a>.'),
])

def clean_links(html):
    """Links use clean addresses (/ , /privacy, /support ...). GitHub Pages serves
    /privacy from privacy.html, and the old .html addresses keep working."""
    html = re.sub(r'href="index\.html', 'href="/', html)
    return re.sub(r'href="(support|privacy|terms|copyright)\.html', r'href="/\1', html)


for slug, ta, te, a, e in [
    # index.html is the hand-made landing page now; it is not generated here.
    ("support.html", "الدعم", "Support", support_ar, support_en),
    ("privacy.html", "سياسة الخصوصية", "Privacy Policy", privacy_ar, privacy_en),
    ("terms.html", "شروط الاستخدام", "Terms of Use", terms_ar, terms_en),
    ("copyright.html", "جميع الحقوق محفوظة", "All rights reserved", copyright_ar, copyright_en),
]:
    (OUT / slug).write_text(clean_links(page(slug, ta, te, a, e)), encoding="utf-8")
print("ok")
