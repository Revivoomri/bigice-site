# בונה את אתר BIG ICE לתיקייה dist/ – עמודים סטטיים, בלי תלויות.
import json, os, shutil, urllib.parse, datetime, html

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, 'dist')
DOMAIN = 'https://www.bigice.co.il'
# Google Ads: תג בכל העמודים, והמרה על כל קליק על קישור wa.me
AW_ID = 'AW-18649021030'
AW_WA_CLICK = 'AW-18649021030/wB0HCJXZ0dEdEOb0xbxF'
WA = '972552833957'
WA_SHOW = '055-283-3957'
TEL = '+972526248387'
TEL_SHOW = '052-624-8387'
TODAY = datetime.date.today().isoformat()

def wa(page):
    t = f'היי, הגעתי מהאתר (עמוד: {page}) ואני רוצה להזמין קרח'
    return f'https://wa.me/{WA}?text=' + urllib.parse.quote(t)

NAV = [('/ice-for-events/', 'לאירועים'), ('/ice-for-bars-restaurants/', 'לברים ומסעדות'),
       ('/ice-wholesale/', 'לחנויות וסיטונאים'), ('/ice-home-delivery/', 'משלוח הביתה'),
       ('/clear-ice-cocktails/', 'קרח צלול'), ('/how-much-ice/', 'מחשבון קרח'), ('/smart-freezer/', 'מקפיא חכם')]

CITIES = [
  # slug, name, nearest point, one-of-a-kind intro, extra para, nearby
  ('tel-aviv', 'תל אביב-יפו', 'נקודת הקירור שלנו בשרונה מרקט',
   'תל אביב היא העיר עם הכי הרבה ברים שאנחנו מספקים להם קרח. נקודת הקירור שלנו נמצאת בחניון שרונה מרקט, כך שהקרח לא נוסע מהשרון באמצע הערב – הוא כבר בעיר.',
   'אפשר גם לאסוף בעצמכם משרונה מרקט בתיאום מראש. זה הפתרון של הרבה עגלות קפה, צלמי אוכל ומארחי מסיבות בדירה: שולחים הודעה, מגיעים, לוקחים.',
   ['ramat-gan', 'herzliya']),
  ('ramat-gan', 'רמת גן וגבעתיים', 'נקודת הקירור בשרונה מרקט, תל אביב',
   'רמת גן וגבעתיים נמצאות במרחק נסיעה קצר מנקודת הקירור שלנו בשרונה, ולכן משלוח קרח לבורסה, למתחמי האירועים ולברים בעיר מגיע מהר.',
   'במשרדים ובמתחמי ההייטק ברמת גן מזמינים אצלנו קרח לאירועי חברה ולמסיבות צוות. אם יש לכם אירוע חוזר, אפשר לקבוע יום אספקה קבוע.',
   ['tel-aviv', 'herzliya']),
  ('herzliya', 'הרצליה', 'נקודת הקירור בשרונה מרקט והמפעל בשרון',
   'בהרצליה אנחנו מספקים קרח למסעדות ובתי הקפה במרינה ובהרצליה פיתוח, לאירועים פרטיים ולמשרדים. העיר נמצאת בין נקודת הקירור בתל אביב לבין המפעל בשרון.',
   'בקיץ ההזמנות להרצליה מתמלאות מהר, במיוחד לסופי שבוע ולאירועי חוף. כדאי להזמין כמה ימים מראש.',
   ['raanana', 'tel-aviv']),
  ('raanana', 'רעננה', 'המפעל שלנו בשרון, כמה דקות מהעיר',
   'רעננה קרובה מאוד למפעל הייצור שלנו בשרון, ולכן הקרח מגיע לעיר כמעט ישר מההקפאה.',
   'ברעננה רוב ההזמנות הן לאירועים בבית ובגינה, לבתי קפה ולמסעדות ברחוב אחוזה. גם הזמנה קטנה ללקוח פרטי אפשרית: משלוח מ-4 שקיות של 5 ק"ג.',
   ['kfar-saba', 'hod-hasharon']),
  ('kfar-saba', 'כפר סבא', 'המפעל שלנו בשרון, כמה דקות מהעיר',
   'כפר סבא נמצאת כמה דקות מהמפעל שלנו בשרון. זה אומר משלוח קצר וקרח שמגיע קשה ויבש.',
   'אנחנו מספקים בכפר סבא קרח לברים, למסעדות, לחנויות ולאירועים בגנים. לחנויות יש מחירון נפרד ומינימום של 20 שקיות.',
   ['raanana', 'hod-hasharon']),
  ('hod-hasharon', 'הוד השרון', 'המפעל שלנו, ממש בשכנות',
   'הוד השרון היא השכנה הכי קרובה של המפעל שלנו. משלוח קרח בעיר הוא הקצר ביותר שיש לנו.',
   'זה הופך את הוד השרון למקום טוב במיוחד להזמנות של הרגע האחרון: אירוע שגדל, מסיבה שנמשכת או קרח שנגמר.',
   ['kfar-saba', 'raanana']),
  ('netanya', 'נתניה', 'המפעל בשרון ונקודת הקירור בחדרה',
   'בנתניה אנחנו מספקים קרח לברים ולמסעדות בטיילת ובמרכז העיר, לאולמות ולאירועים פרטיים. העיר נמצאת בין המפעל בשרון לבין נקודת הקירור שלנו בחדרה.',
   'בקיץ נתניה היא אחת הערים העמוסות שלנו, בגלל החוף והאירועים. עסקים עם הזמנה קבועה מקבלים יום אספקה קבוע ומקפיא בהשאלה.',
   ['hadera', 'herzliya']),
  ('hadera', 'חדרה', 'נקודת הקירור שלנו בחדרה',
   'יש לנו נקודת קירור בחדרה, כך שהקרח כבר בעיר ולא צריך להגיע מהשרון. זה מקצר את זמן המשלוח ומאפשר הזמנה גם באותו יום.',
   'בחדרה ובסביבה אנחנו מספקים קרח לאולמות אירועים, לברים, לחנויות ולאירועים פרטיים, כולל מגבעת אולגה ועד הפארק התעשייתי.',
   ['pardes-hana-karkur', 'or-akiva-caesarea']),
  ('pardes-hana-karkur', 'פרדס חנה-כרכור', 'נקודת הקירור שלנו בכרכור',
   'נקודת הקירור שלנו בכרכור נמצאת בתוך המושבה, ולכן קרח לפרדס חנה-כרכור הוא כמעט משלוח שכונתי.',
   'במושבה יש הרבה אירועים בחצר ובבתים, בתי קפה ומסעדות שף. משלוח מ-4 שקיות של 5 ק"ג ועד אירוע גדול.',
   ['zichron-yaakov', 'hadera']),
  ('or-akiva-caesarea', 'אור עקיבא וקיסריה', 'נקודת הקירור שלנו באור עקיבא',
   'יש לנו נקודת קירור באור עקיבא, דקות מקיסריה. כך אנחנו מגיעים מהר לאירועים בווילות בקיסריה, לאולמות ולמסעדות באזור.',
   'אירועים בקיסריה הם בדרך כלל גדולים וארוכים. מומלץ לחשב את הכמות במחשבון הקרח שלנו ולהזמין עם מרווח, ואנחנו נתאם הגעה לפני תחילת האירוע.',
   ['hadera', 'zichron-yaakov']),
  ('zichron-yaakov', 'זכרון יעקב ובנימינה', 'נקודת הקירור שלנו בכרכור',
   'זכרון יעקב ובנימינה נמצאות כמה דקות מנקודת הקירור שלנו בכרכור. אנחנו מספקים קרח ליקבים, למסעדות במדרחוב, לחתונות ולאירועים בחצרות.',
   'ליקבים ולמקומות אירוח עם עונה עמוסה אפשר לקבוע אספקה קבועה ומקפיא בהשאלה.',
   ['pardes-hana-karkur', 'or-akiva-caesarea']),
]
CITY_NAME = {c[0]: c[1] for c in CITIES}

CSS_EXTRA = """
.crumbs{font-size:14px;color:var(--soft);padding:14px max(5vw,16px) 0;max-width:1240px;margin:0 auto}
.crumbs a{color:var(--soft)}
.prose{max-width:780px}
.prose h2{margin-top:1.2em}
table.t{border-collapse:collapse;width:100%;max-width:640px;margin:18px 0;background:var(--card);border-radius:14px;overflow:hidden}
table.t th,table.t td{border-bottom:1px solid var(--line);padding:12px 14px;text-align:right}
table.t th{background:var(--ice);font-family:Heebo,sans-serif}
.links{display:flex;flex-wrap:wrap;gap:10px;margin:16px 0 0;padding:0;list-style:none}
.links a{display:inline-block;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:8px 16px;font-weight:600;text-decoration:none}
.links a:hover{border-color:var(--teal)}
.areas a{text-decoration:none}
.calc{display:grid;gap:14px;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:24px;max-width:640px}
.calc .row{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:12px}
.calc label.chk{display:flex;align-items:center;gap:10px;font-weight:600}
.calc input[type=checkbox]{width:22px;height:22px;min-height:0}
.result{background:var(--ice);border-radius:14px;padding:18px}
.result b{font:800 30px Heebo,sans-serif;color:var(--teal)}
footer .cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:20px;margin-bottom:16px}
footer h4{font:600 15px Heebo,sans-serif;margin:0 0 8px;color:var(--ink)}
footer ul{list-style:none;margin:0;padding:0}
footer li{margin:4px 0}
footer a{color:var(--soft)}
.gallery{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(6px,1.5vw,14px);margin:20px 0}
.gallery img{width:100%;height:auto;aspect-ratio:3/4;object-fit:cover;border-radius:clamp(8px,1.5vw,16px);display:block}
.badge{display:inline-block;background:var(--teal);color:#fff;font:600 14px Heebo,sans-serif;border-radius:999px;padding:4px 12px;margin-bottom:8px}
"""

FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0e2a4f"/><path d="M32 10 52 21v22L32 54 12 43V21z" fill="#1aa9b0" stroke="#d9f2fa" stroke-width="3"/><path d="M12 21l20 11 20-11M32 32v22" stroke="#d9f2fa" stroke-width="3" fill="none"/></svg>'

def jsonld(o):
    return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + '</script>'

BUSINESS_ID = DOMAIN + '/#business'

def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + p} for i, (p, n) in enumerate(items)]}

def faq_html(faq, open_first=True):
    out = []
    for i, (q, a) in enumerate(faq):
        out.append(f'<details{" open" if (i == 0 and open_first) else ""}><summary>{q}</summary><p>{a}</p></details>')
    return '\n'.join(out)

def page(path, title, desc, body, page_name, ld=(), crumbs=None):
    canon = DOMAIN + path
    head_ld = ''.join(jsonld(x) for x in ld)
    if crumbs:
        head_ld += jsonld(crumbs_ld(crumbs))
    nav = ''.join(f'<a href="{p}">{n}</a>' for p, n in NAV)
    crumb_html = ''
    if crumbs and len(crumbs) > 1:
        parts = [f'<a href="{p}">{n}</a>' for p, n in crumbs[:-1]] + [f'<span aria-current="page">{crumbs[-1][1]}</span>']
        crumb_html = '<nav class="crumbs" aria-label="פירורי לחם">' + ' › '.join(parts) + '</nav>'
    city_links = ''.join(f'<li><a href="/delivery/{c[0]}/">משלוח קרח ב{c[1]}</a></li>' for c in CITIES)
    svc_links = ''.join(f'<li><a href="{p}">{n}</a></li>' for p, n in NAV) + '<li><a href="/blog/">מדריכים וטיפים</a></li>'
    w = wa(page_name)
    return f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<!-- Google tag (gtag.js) - Google Ads -->
<script async src="https://www.googletagmanager.com/gtag/js?id={AW_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{AW_ID}');
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index,follow">
<meta property="og:type" content="website">
<meta property="og:locale" content="he_IL">
<meta property="og:site_name" content="BIG ICE ביג אייס">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{DOMAIN}/og.jpg">
<meta name="theme-color" content="#0e2a4f">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;600;800&family=Assistant:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
{head_ld}
</head>
<body>
<header>
  <div class="nav">
    <a class="logo" href="/" aria-label="BIG ICE ביג אייס, לדף הבית"><img src="/logo.png" alt="BIG ICE ביג אייס" width="130" height="54"></a>
    <nav aria-label="ניווט ראשי">{nav}</nav>
    <a class="btn" href="{w}">הזמנה בוואטסאפ</a>
  </div>
</header>
{crumb_html}
<main id="top">
{body}
</main>
<footer>
  <div class="wrap">
    <div class="cols">
      <div><h4>BIG ICE ביג אייס</h4><p>מפעל קרח בוטיק בשרון. קרח שקוף ממים מסוננים, בשקיות של 2 ו-5 ק"ג.</p>
        <p>וואטסאפ להזמנות: <a href="{w}">{WA_SHOW}</a><br>טלפון: <a href="tel:{TEL}">{TEL_SHOW}</a><br>א'-ה' 8:00-22:00, ו' 8:00-15:00</p></div>
      <div><h4>שירותים</h4><ul>{svc_links}</ul></div>
      <div><h4>אזורי משלוח</h4><ul>{city_links}</ul></div>
    </div>
    © <span id="yr">2026</span> BIG ICE ביג אייס<br><small>האתר משתמש בעוגיות של Google Ads כדי למדוד פניות שמגיעות מהמודעות.</small>
  </div>
</footer>
<a class="wa" href="{w}" aria-label="הזמנה בוואטסאפ"><svg width="32" height="32" viewBox="0 0 32 32" aria-hidden="true"><path fill="#fff" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.7 3.7 0 0 0-1.1 2.7 6.5 6.5 0 0 0 1.4 3.4 14.8 14.8 0 0 0 5.7 5c2.1.9 2.9 1 4 .8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c-.1-.1-.3-.2-.6-.3z"/></svg></a>
<script>document.getElementById('yr').textContent=new Date().getFullYear();</script>
<script>
  document.addEventListener('click', function (e) {{
    var a = e.target.closest('a[href*="wa.me"], a[href*="api.whatsapp.com"], a[href*="whatsapp://"]');
    if (!a) return;
    gtag('event', 'conversion', {{
      'send_to': '{AW_WA_CLICK}',
      'value': 1.0,
      'currency': 'ILS',
      'transport_type': 'beacon'
    }});
  }}, true);
</script>
</body>
</html>
'''

def cta(page_name, text='הצעת מחיר בוואטסאפ תוך דקה', ghost=None):
    g = f'<a class="btn ghost" href="{ghost[0]}">{ghost[1]}</a>' if ghost else ''
    return f'<div class="cta"><a class="btn" href="{wa(page_name)}">{text}</a>{g}</div>'

def service_ld(name, desc, path):
    return {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc,
            "provider": {"@id": BUSINESS_ID}, "url": DOMAIN + path, "areaServed": [c[1] for c in CITIES]}

pages = {}

# ---------- דף הבית ----------
hero_svg = open(os.path.join(ROOT, 'hero.svg'), encoding='utf-8').read()
home_faq = [
  ('כמה קרח צריך לאירוע?', 'כלל אצבע: 1 ק"ג קרח לכל אורח באירוע ערב עם בר, ו-1.5 ק"ג בקיץ או כשיש קוקטיילים. לאירוע של 100 איש מומלץ להזמין 20-30 שקיות של 5 ק"ג. אפשר לחשב בדיוק במחשבון הקרח שלנו.'),
  ('לאילו אזורים אתם שולחים קרח?', 'מתל אביב ועד זכרון יעקב: תל אביב, רמת גן, הרצליה, רעננה, כפר סבא, הוד השרון, נתניה, עמק חפר, חדרה, פרדס חנה-כרכור, אור עקיבא, קיסריה, בנימינה וזכרון יעקב. לאזורים אחרים בתיאום.'),
  ('מה מינימום ההזמנה לעסקים?', '10 שקיות לברים ולמסעדות, 20 שקיות לחנויות. בכל הזמנה במשלוח המינימום הוא 10 שקיות של 2 ק"ג או 4 שקיות של 5 ק"ג. באיסוף עצמי אין מינימום.'),
  ('במה הקרח שלכם שונה?', 'המים עוברים סינון ב-4 שלבים וריכוך לפני ההקפאה, ולכן הקרח שקוף, קשה, בלי טעם וריח של כלור, ונמס לאט יותר.'),
  ('אפשר לקבל מקפיא לעסק?', 'כן. ללקוחות עם הזמנה קבועה אנחנו מציבים מקפיא בהשאלה. פרטים בוואטסאפ.'),
  ('כמה זמן הקרח מחזיק בצידנית?', 'בצידנית סגורה ומלאה, שקית של 5 ק"ג מחזיקה בדרך כלל 8-12 שעות. כדאי למלא את הצידנית עד הסוף ולפתוח אותה כמה שפחות.'),
]
business_ld = {"@context": "https://schema.org", "@type": "LocalBusiness", "@id": BUSINESS_ID,
  "name": "BIG ICE ביג אייס", "alternateName": ["ביג אייס", "BIG ICE"],
  "description": "מפעל קרח בוטיק: קרח שקוף ממים מסוננים, שקיות 2 ו-5 ק\"ג, משלוחים לעסקים, לאירועים ולבתים.",
  "url": DOMAIN + "/", "telephone": TEL, "priceRange": "₪", "image": DOMAIN + "/og.jpg", "logo": DOMAIN + "/logo.png",
  "sameAs": ["https://www.facebook.com/bigice.il"],
  "address": {"@type": "PostalAddress", "streetAddress": "הארבעה 19", "addressLocality": "תל אביב-יפו", "addressCountry": "IL"},
  "areaServed": [c[1] for c in CITIES] + ["עמק חפר"],
  "openingHoursSpecification": [
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday"], "opens": "08:00", "closes": "22:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": "Friday", "opens": "08:00", "closes": "15:00"}],
  "hasOfferCatalog": {"@type": "OfferCatalog", "name": "שקיות קרח", "itemListElement": [
    {"@type": "Product", "name": "שקית קרח 2 ק\"ג", "description": "שקית קוביות קרח של 2 ק\"ג ממים שעוברים סינון ב-4 שלבים וריכוך לפני ההקפאה.", "image": DOMAIN + "/bag-2kg.jpg", "brand": {"@type": "Brand", "name": "BIG ICE"}, "offers": {"@type": "Offer", "price": "7", "priceCurrency": "ILS", "availability": "https://schema.org/InStock"}},
    {"@type": "Product", "name": "שקית קרח 5 ק\"ג", "description": "שקית קוביות קרח של 5 ק\"ג ממים שעוברים סינון ב-4 שלבים וריכוך לפני ההקפאה.", "image": DOMAIN + "/bags-freezer.jpg", "brand": {"@type": "Brand", "name": "BIG ICE"}, "offers": {"@type": "Offer", "price": "15", "priceCurrency": "ILS", "availability": "https://schema.org/InStock"}},
    {"@type": "Product", "name": "קוביית קרח צלול 5×5 ס\"מ", "description": "קוביית קרח צלולה לקוקטיילים ולוויסקי, 5×5 ס\"מ, נמכרת בשקית של 10 קוביות.", "image": DOMAIN + "/clear-ice-cubes.jpg", "brand": {"@type": "Brand", "name": "BIG ICE"}, "offers": {"@type": "Offer", "price": "3.5", "priceCurrency": "ILS", "availability": "https://schema.org/LimitedAvailability"}}]}}
area_list = ''.join(f'<li><a href="/delivery/{c[0]}/">{c[1]}</a></li>' for c in CITIES)
home_body = f'''
<section class="band ice">
  <div class="wrap hero">
    <div>
      <h1>משלוח קרח שקוף ממים מסוננים, עד הבר שלך</h1>
      <p class="lead">BIG ICE (ביג אייס) הוא מפעל קרח בוטיק בשרון. אנחנו מייצרים קרח בשקיות של 2 ו-5 ק"ג, ומספקים אותו לברים, למסעדות, לאירועים ולבתים, מתל אביב ועד זכרון יעקב.</p>
      {cta('דף הבית', ghost=('/how-much-ice/', 'כמה קרח צריך?'))}
      <div class="facts">
        <div><b>850 ק"ג</b>ייצור ביום</div>
        <div><b>5 נקודות</b>קירור ואיסוף</div>
        <div><b>באותו יום</b>משלוח חירום</div>
      </div>
    </div>
    <div class="scene" role="img" aria-label="כוס עם קוביות קרח שקופות ושקית קרח של BIG ICE">
{hero_svg}
    </div>
  </div>
</section>
<section class="band" id="why">
  <div class="wrap">
    <h2>למה ברים ומסעדות עוברים ל-BIG ICE</h2>
    <p>קרח הוא חומר גלם. קרח עכור עם טעם של כלור מקלקל משקה טוב, וקרח שנגמר ביום שישי בערב עולה כסף.</p>
    <div class="grid">
      <div class="card"><h3>מים מסוננים</h3><p>סינון ב-4 שלבים וריכוך לפני ההקפאה. בלי טעם ובלי ריח, כך שהמשקה נשאר כמו שהבר התכוון.</p></div>
      <div class="card"><h3>קרח שקוף וקשה</h3><p>קוביות צפופות שנמסות לאט יותר. פחות דילול, ופחות קרח שהבר צריך להחזיק.</p></div>
      <div class="card"><h3>תמיד בזמן</h3><p>ימי אספקה קבועים לפי אזור, ומשלוח חירום באותו יום כשהקרח נגמר באמצע משמרת.</p></div>
      <div class="card"><h3>מקפיא בהשאלה</h3><p>ללקוחות עם הזמנה קבועה אנחנו מציבים מקפיא בעסק, כך שהקרח מחכה לכם.</p></div>
    </div>
  </div>
</section>
<section class="band ice" id="products">
  <div class="wrap">
    <h2>מוצרים ומחירים</h2>
    <p>מחירים לצרכן פרטי באיסוף עצמי משרונה מרקט. מחירון לעסקים, הנחות כמות ודמי משלוח – בוואטסאפ, תוך דקה.</p>
    <div class="grid">
      <div class="card"><h3>שקית קרח 2 ק"ג</h3><div class="price">7 ₪</div><p>לבית, לפיקניק, לצידנית ולמסיבה קטנה.</p></div>
      <div class="card"><h3>שקית קרח 5 ק"ג</h3><div class="price">15 ₪</div><p>השקית של הברים, המסעדות והאירועים.</p></div>
      <div class="card"><span class="badge">חדש</span><h3><a href="/clear-ice-cocktails/">קרח צלול לקוקטיילים</a></h3><div class="price">3.5 ₪</div><p>לקובייה 5×5 ס"מ, שקופה לגמרי. שקית של 10 קוביות. בתיאום זמינות מראש.</p></div>
      <div class="card"><h3><a href="/smart-freezer/">מקפיא חכם 24/7</a></h3><div class="price">5 ₪ לק"ג</div><p>מקפיאי BIG ICE בשירות עצמי: פותחים בכרטיס אשראי, לוקחים כמה שצריך ומשלמים לפי משקל.</p></div>
      <div class="card"><h3><a href="/ice-for-events/">קרח לאירועים</a></h3><div class="price" style="font-size:22px">הצעת מחיר</div><p>חתונות, בר מצווה, אירועי חברה וכנסים, כולל מקפיאים זמניים לפי הצורך.</p></div>
      <div class="card"><h3><a href="/ice-for-bars-restaurants/">הזמנה קבועה לעסק</a></h3><div class="price" style="font-size:22px">מחירון עסקים</div><p>יום אספקה קבוע, מקפיא בהשאלה ומחיר לפי היקף. מינימום 10 שקיות לבר או מסעדה.</p></div>
    </div>
  </div>
</section>
<section class="band" id="who">
  <div class="wrap">
    <h2>למי אנחנו מספקים קרח</h2>
    <div class="grid">
      <div class="card"><h3><a href="/ice-for-bars-restaurants/">ברים, מסעדות ובתי קפה</a></h3><p>קרח שקוף שלא מדלל, ואספקה לפני פתיחת המשמרת.</p></div>
      <div class="card"><h3><a href="/ice-for-events/">אירועים וקייטרינג</a></h3><p>חתונות, הפקות, ברים ניידים ואירועי חברה.</p></div>
      <div class="card"><h3><a href="/ice-wholesale/">חנויות, מכולות וסיטונאים</a></h3><p>שקיות ממותגות למכירה, מחירון לפי היקף והנחות כמות.</p></div>
      <div class="card"><h3><a href="/ice-home-delivery/">לקוחות פרטיים</a></h3><p>מסיבות, ימי הולדת וברביקיו. איסוף עצמי או משלוח עד הבית.</p></div>
    </div>
  </div>
</section>
<section class="band deep">
  <div class="wrap">
    <h2>איך מזמינים קרח</h2>
    <ol class="steps">
      <li><h3>שולחים הודעה בוואטסאפ</h3><p>אומרים מי אתם (בר, מסעדה, אירוע או פרטי), כמה שקיות ולאן.</p></li>
      <li><h3>מקבלים מחיר מיידי</h3><p>כולל משלוח לפי העיר. בהזמנה גדולה או באירוע נחזור אליכם אישית.</p></li>
      <li><h3>הקרח מגיע</h3><p>משלוח מהמפעל או מאחת מנקודות הקירור שלנו, בשעה שנקבעה.</p></li>
    </ol>
  </div>
</section>
<section class="band" id="areas">
  <div class="wrap">
    <h2>אזורי משלוח קרח</h2>
    <p>נקודות קירור בתל אביב (שרונה מרקט), בחדרה, בכרכור ובאור עקיבא, ומפעל ייצור בשרון. בחרו את העיר שלכם:</p>
    <ul class="areas">{area_list}</ul>
  </div>
</section>
<section class="band ice" id="faq">
  <div class="wrap">
    <h2>שאלות נפוצות</h2>
    {faq_html(home_faq)}
  </div>
</section>
<section class="band">
  <div class="wrap">
    <h2>דברו איתנו</h2>
    <p>הדרך המהירה ביותר היא וואטסאפ: הבוט שלנו נותן מחיר מיידי, ואם צריך – עמרי חוזר אליכם אישית.</p>
    <p><b>וואטסאפ להזמנות:</b> {WA_SHOW}<br><b>טלפון:</b> <a href="tel:{TEL}">{TEL_SHOW}</a><br><b>איסוף עצמי:</b> שרונה מרקט, תל אביב (בתיאום מראש)</p>
    {cta('דף הבית', 'פתיחת שיחה בוואטסאפ')}
  </div>
</section>'''
pages['/'] = page('/', 'משלוח קרח לעסקים ואירועים | BIG ICE ביג אייס',
  'BIG ICE (ביג אייס) – מפעל קרח בוטיק בשרון. קרח שקוף ממים מסוננים בשקיות 2 ו-5 ק"ג. משלוחי קרח לברים, מסעדות, אירועים ובתים מתל אביב ועד זכרון יעקב. הזמנה בוואטסאפ.',
  home_body, 'דף הבית', ld=[business_ld, faq_ld(home_faq),
  {"@context": "https://schema.org", "@type": "WebSite", "name": "BIG ICE ביג אייס", "url": DOMAIN + "/"}])

# ---------- אירועים ----------
ev_faq = [
  ('כמה זמן מראש צריך להזמין קרח לאירוע?', 'מומלץ להזמין כמה ימים מראש, ובקיץ ובחגים כשבוע מראש. אם האירוע כבר מחר – כתבו לנו, ובמקרים רבים אפשר לספק גם באותו יום.'),
  ('איך שומרים את הקרח באירוע?', 'בצידניות גדולות ומלאות או במקפיא. שקית סגורה של 5 ק"ג בצידנית מלאה מחזיקה בדרך כלל 8-12 שעות. באירועים גדולים אפשר לתאם מקפיא זמני.'),
  ('מה עושים אם הקרח נגמר באמצע האירוע?', 'עדיף להזמין מראש 10-20% יותר ממה שהמחשבון מראה. אם בכל זאת חסר, כתבו לנו בוואטסאפ: כשיש רכב פנוי באזור אפשר לשלוח תוספת באותו ערב.'),
  ('אפשר לאסוף את הקרח בעצמנו?', 'כן. אפשר לאסוף משרונה מרקט בתל אביב או מהמפעל בגני עם, ובאיסוף עצמי אין מינימום הזמנה. מתאמים את שעת האיסוף בוואטסאפ.'),
  ('אתם מספקים גם לברים ניידים ולהפקות?', 'כן. מפיקים וברים ניידים שעובדים איתנו באופן קבוע מקבלים מחירון עסקים ותיאום אספקה לכל אירוע.'),
  ('מה ההבדל בין קרח לשתייה לקרח לקירור בקבוקים?', 'קרח לשתייה נכנס לכוס, ולכן חשוב שיהיה ממים מסוננים ושקוף. לקירור בקבוקים בגיגיות צריך כמות גדולה יותר – בערך עוד חצי ק"ג לכל אורח.'),
  ('אתם מוכרים קרח יבש?', 'לא. אנחנו מייצרים קרח לשתייה ולקירור – קוביות בשקיות של 2 ו-5 ק"ג וקרח צלול לקוקטיילים. קרח יבש (CO2 קפוא) הוא מוצר אחר שנמכר אצל ספקי גזים.'),
]
ev_body = f'''
<section class="band ice"><div class="wrap prose">
  <h1>קרח לאירועים: משלוח שקיות קרח לחתונות, בר מצווה ואירועי חברה</h1>
  <p class="lead" style="font-size:20px;color:var(--soft)">קרח שקוף ממים מסוננים, בשקיות של 5 ק"ג, שמגיע לאולם, לגן או לחצר בשעה שתיאמנו. מתל אביב ועד זכרון יעקב.</p>
  {cta('קרח לאירועים', 'הצעת מחיר לאירוע בוואטסאפ', ('/how-much-ice/', 'מחשבון: כמה קרח צריך?'))}
</div></section>
<section class="band"><div class="wrap prose">
  <h2>כמה קרח צריך לאירוע?</h2>
  <p>כלל האצבע שלנו: 1 ק"ג קרח לכל אורח באירוע ערב עם בר, ו-1.5 ק"ג בקיץ או כשיש בר קוקטיילים. אם מקררים גם בקבוקים בגיגיות, מוסיפים בערך חצי ק"ג לאורח.</p>
  <table class="t"><thead><tr><th>מספר אורחים</th><th>בר רגיל</th><th>קיץ / קוקטיילים</th></tr></thead><tbody>
  <tr><td>50</td><td>10 שקיות (50 ק"ג)</td><td>15 שקיות (75 ק"ג)</td></tr>
  <tr><td>100</td><td>20 שקיות (100 ק"ג)</td><td>30 שקיות (150 ק"ג)</td></tr>
  <tr><td>200</td><td>40 שקיות (200 ק"ג)</td><td>60 שקיות (300 ק"ג)</td></tr>
  <tr><td>300</td><td>60 שקיות (300 ק"ג)</td><td>90 שקיות (450 ק"ג)</td></tr>
  <tr><td>400</td><td>80 שקיות (400 ק"ג)</td><td>120 שקיות (600 ק"ג)</td></tr>
  </tbody></table>
  <p class="small">שקיות של 5 ק"ג. לחישוב מדויק לפי משך האירוע, העונה וסוג הבר – <a href="/how-much-ice/">מחשבון הקרח</a>.</p>

  <h2>קרח לפי סוג האירוע</h2>
  <div class="grid">
    <div class="card"><h3><a href="/ice-for-events/wedding/">קרח לחתונה</a></h3><p>200-500 אורחים, בר פתוח לאורך כל הערב. כמויות, תזמון ומה לתאם עם האולם.</p></div>
    <div class="card"><h3><a href="/ice-for-events/bar-mitzvah/">קרח לבר מצווה ובת מצווה</a></h3><p>מאירוע ערב באולם ועד קידוש או מסיבה בחצר – כמה קרח צריך לכל אחד.</p></div>
    <div class="card"><h3>קרח לאירוע חברה</h3><p>כנסים, ערבי צוות והרמות כוסית. מחירון עסקים לחברות ולמפיקים שחוזרים אלינו.</p></div>
    <div class="card"><h3><a href="/clear-ice-cocktails/">קרח צלול לבר קוקטיילים</a></h3><p>קוביות שקופות 5×5 ס"מ לוויסקי ולקוקטיילים – תוספת שמשדרגת את הבר באירוע.</p></div>
  </div>

  <h2>איך מזמינים קרח לאירוע</h2>
  <ol>
    <li><strong>שולחים בוואטסאפ תאריך, מספר אורחים ומקום.</strong> עמרי חוזר אליכם עם הצעת מחיר לאירוע, בדרך כלל תוך שעה בשעות הפעילות.</li>
    <li><strong>מתאמים שעת הגעה.</strong> בדרך כלל שעה-שעתיים לפני פתיחת הבר, כדי שהקרח יגיע קשה ולא יחכה יותר מדי.</li>
    <li><strong>מחליטים איפה הקרח יחכה.</strong> מקפיא באולם, צידניות גדולות, או מקפיא זמני שנתאם איתכם מראש.</li>
    <li><strong>מקבלים את הקרח ונהנים מהאירוע.</strong> חסר קרח באמצע? כתבו לנו ונבדוק משלוח תוספת.</li>
  </ol>

  <h2>מה מקבלים כשמזמינים קרח לאירוע מ-BIG ICE</h2>
  <div class="grid">
    <div class="card"><h3>קרח שקוף לשתייה</h3><p>מים שעוברים סינון ב-4 שלבים וריכוך. בלי טעם של כלור, וקוביות שנמסות לאט.</p></div>
    <div class="card"><h3>הגעה בשעה שתואמה</h3><p>משלוח מהמפעל או מנקודת הקירור הקרובה – שרונה, חדרה, כרכור או אור עקיבא.</p></div>
    <div class="card"><h3>מקפיא זמני לפי הצורך</h3><p>באירועים גדולים אפשר לתאם מקפיא לאירוע, כך שהקרח לא נמס לפני הבר.</p></div>
    <div class="card"><h3>תוספת ברגע האחרון</h3><p>האירוע גדל? כתבו לנו – משלוח חירום באותו יום כשאפשר.</p></div>
  </div>

  <h2>טיפים לשמירה על הקרח לאורך האירוע</h2>
  <ul>
    <li>צידנית מלאה שומרת קור הרבה יותר טוב מצידנית חצי ריקה. מלאו אותה עד הסוף ופתחו כמה שפחות.</li>
    <li>שמרו את הקרח בצל, רחוק מהבר החם ומהמטבח, ועל משטח ולא ישירות על אספלט או דשא בשמש.</li>
    <li>הפרידו בין קרח לשתייה לבין קרח לקירור בקבוקים. את הקרח לכוסות לא פותחים עד שצריך אותו.</li>
    <li>אל תשפכו את המים שנמסים בגיגית הבקבוקים – מים קרים עם קרח מקררים בקבוק מהר יותר מקרח לבד.</li>
  </ul>
  <p>עוד טיפים במדריך <a href="/blog/keep-ice-without-freezer/">איך שומרים קרח בלי מקפיא</a>.</p>

  <h2>כמה עולה קרח לאירוע?</h2>
  <p>המחיר נקבע לפי הכמות והמרחק מנקודת האחסון הקרובה. לדוגמה, שקית של 5 ק"ג עולה ללקוח פרטי 15 ₪, ובכמויות גדולות יש הנחת כמות. דמי המשלוח מחושבים לפי המרחק, ובאיסוף עצמי אין דמי משלוח. הדרך הכי מהירה לדעת את המחיר המדויק: לשלוח בוואטסאפ את מספר האורחים והמקום.</p>

  <h2>למי זה מתאים</h2>
  <p>חתונות וחינות, בר ובת מצווה, ימי הולדת, אירועי חברה וכנסים, הפקות, ברים ניידים, סדנאות קוקטייל ואירועים בחצר. מפיקים וברמנים שעובדים איתנו באופן קבוע מקבלים <a href="/ice-for-bars-restaurants/">מחירון עסקים</a>.</p>
</div></section>
<section class="band ice"><div class="wrap prose"><h2>שאלות על קרח לאירועים</h2>{faq_html(ev_faq)}
{cta('קרח לאירועים', 'שלחו תאריך ומספר אורחים')}</div></section>'''
pages['/ice-for-events/'] = page('/ice-for-events/', 'קרח לאירועים – משלוח שקיות קרח לחתונות ואירועים | BIG ICE',
  'קרח לאירועים ממים מסוננים: שקיות 5 ק"ג לחתונות, בר מצווה ואירועי חברה, עם משלוח בשעה שתואמה מתל אביב ועד זכרון יעקב. כמה קרח צריך? טבלה ומחשבון.',
  ev_body, 'קרח לאירועים', ld=[service_ld('משלוח קרח לאירועים', 'שקיות קרח לחתונות, בר מצווה, אירועי חברה והפקות', '/ice-for-events/'), faq_ld(ev_faq)],
  crumbs=[('/', 'דף הבית'), ('/ice-for-events/', 'קרח לאירועים')])

# ---------- קרח לחתונה ----------
wed_faq = [
  ('כמה קרח צריך לחתונה של 300 איש?', 'בערך 300 ק"ג – 60 שקיות של 5 ק"ג – לחתונת ערב עם בר. בקיץ, עם בר קוקטיילים או עם קירור בקבוקים בגיגיות, כדאי להגיע ל-450 ק"ג (90 שקיות).'),
  ('האולם מספק קרח. צריך להזמין בכל זאת?', 'תלוי בבר. הרבה אולמות מספקים קרח לשתייה קלה, אבל בר אלכוהול חיצוני או בר קוקטיילים צריכים כמות נוספת. כדאי לשאול את האולם כמה קרח הם מספקים ואיפה אפשר לאחסן קרח נוסף.'),
  ('מתי הקרח צריך להגיע לחתונה?', 'בדרך כלל שעה-שעתיים לפני קבלת הפנים, ולתאם מראש מי מקבל את המשלוח – הברמן, מנהל האולם או המפיק.'),
  ('אפשר להזמין קרח לחתונה בחצר או בגן?', 'כן. באירוע בחוץ אין מקפיא של אולם, ולכן כדאי לתאם צידניות גדולות או מקפיא זמני, ולהזמין 20% יותר בגלל החום.'),
]
wed_body = f'''
<section class="band ice"><div class="wrap prose">
  <h1>קרח לחתונה: כמה צריך, מתי להזמין ואיך שומרים</h1>
  <p class="lead" style="font-size:20px;color:var(--soft)">שקיות קרח של 5 ק"ג ממים מסוננים לחתונות באולם, בגן או בחצר – עם הגעה בשעה שתיאמנו, מתל אביב ועד זכרון יעקב.</p>
  {cta('קרח לחתונה', 'הצעת מחיר לחתונה בוואטסאפ', ('/how-much-ice/', 'מחשבון קרח'))}
</div></section>
<section class="band"><div class="wrap prose">
  <h2>כמה קרח צריך לחתונה?</h2>
  <p>חתונה היא אירוע ארוך, עם קבלת פנים, בר פתוח ורחבה – ולכן הקרח נגמר מהר יותר מבאירועים אחרים. כלל האצבע: 1 ק"ג לאורח בחתונת ערב רגילה, ו-1.5 ק"ג בקיץ, באירוע בחוץ או כשיש בר קוקטיילים.</p>
  <table class="t"><thead><tr><th>מספר מוזמנים</th><th>חתונה באולם</th><th>קיץ / בחוץ / קוקטיילים</th></tr></thead><tbody>
  <tr><td>150</td><td>30 שקיות (150 ק"ג)</td><td>45 שקיות (225 ק"ג)</td></tr>
  <tr><td>250</td><td>50 שקיות (250 ק"ג)</td><td>75 שקיות (375 ק"ג)</td></tr>
  <tr><td>350</td><td>70 שקיות (350 ק"ג)</td><td>105 שקיות (525 ק"ג)</td></tr>
  <tr><td>500</td><td>100 שקיות (500 ק"ג)</td><td>150 שקיות (750 ק"ג)</td></tr>
  </tbody></table>
  <p class="small">שקיות של 5 ק"ג. לחישוב לפי משך החתונה וסוג הבר – <a href="/how-much-ice/">מחשבון הקרח</a>.</p>

  <h2>מה לבדוק עם האולם והברמן לפני שמזמינים</h2>
  <ul>
    <li><strong>כמה קרח האולם מספק,</strong> ואם הוא מיועד רק לשתייה קלה או גם לבר.</li>
    <li><strong>איפה הקרח יחכה:</strong> יש מקפיא פנוי? צריך צידניות? או לתאם מקפיא זמני לערב.</li>
    <li><strong>מי מקבל את המשלוח</strong> ובאיזו כניסה – כדי שהשקיות לא יחכו בחוץ.</li>
    <li><strong>האם יש בר קוקטיילים או בר וויסקי.</strong> שם שווה לשקול <a href="/clear-ice-cocktails/">קרח צלול</a> – קובייה שקופה שנמסה לאט ונראית מצוין בצילומים.</li>
  </ul>

  <h2>לוח זמנים מומלץ</h2>
  <ol>
    <li><strong>שבועיים לפני:</strong> סוגרים מספר מוזמנים משוער ושולחים לנו בוואטסאפ לקבלת הצעת מחיר.</li>
    <li><strong>שבוע לפני:</strong> מעדכנים מספר סופי ושעת הגעה. בעונת החתונות כדאי לא לחכות לרגע האחרון.</li>
    <li><strong>ביום החתונה:</strong> הקרח מגיע שעה-שעתיים לפני קבלת הפנים, ומישהו מטעמכם מקבל אותו.</li>
  </ol>

  <h2>למה קרח ממים מסוננים חשוב בחתונה</h2>
  <p>הקרח נכנס לכל כוס בבר. אצלנו המים עוברים סינון ב-4 שלבים וריכוך לפני ההקפאה, ולכן הקרח שקוף, בלי טעם של כלור, ונמס לאט – המשקאות נשארים קרים ולא מימיים עד סוף הרחבה.</p>
  <p>עוד על <a href="/ice-for-events/">קרח לאירועים</a> ועל <a href="/ice-for-events/bar-mitzvah/">קרח לבר מצווה</a>.</p>
</div></section>
<section class="band ice"><div class="wrap prose"><h2>שאלות על קרח לחתונה</h2>{faq_html(wed_faq)}
{cta('קרח לחתונה', 'שלחו תאריך ומספר מוזמנים')}</div></section>'''
pages['/ice-for-events/wedding/'] = page('/ice-for-events/wedding/', 'קרח לחתונה – כמה קרח צריך ומשלוח לאולם | BIG ICE',
  'קרח לחתונה ממים מסוננים: כמה קרח צריך לפי מספר המוזמנים, מתי להזמין ומה לתאם עם האולם. שקיות 5 ק"ג עם משלוח בשעה שתואמה, מתל אביב ועד זכרון יעקב.',
  wed_body, 'קרח לחתונה', ld=[service_ld('קרח לחתונה', 'שקיות קרח לחתונות באולם, בגן ובחצר', '/ice-for-events/wedding/'), faq_ld(wed_faq)],
  crumbs=[('/', 'דף הבית'), ('/ice-for-events/', 'קרח לאירועים'), ('/ice-for-events/wedding/', 'קרח לחתונה')])

# ---------- קרח לבר מצווה ----------
bm_faq = [
  ('כמה קרח צריך לבר מצווה של 150 איש?', 'לאירוע ערב עם בר: בערך 150 ק"ג, כלומר 30 שקיות של 5 ק"ג. בקיץ או עם קירור בקבוקים – עד 225 ק"ג (45 שקיות).'),
  ('וכמה קרח צריך לקידוש או לאירוע צהריים?', 'בקידוש או באירוע צהריים בלי בר אלכוהול מספיק בערך 0.6 ק"ג לאורח – לשתייה קלה ולקירור מים ומיצים.'),
  ('אפשר להביא את הקרח הביתה או לחצר?', 'כן. אנחנו שולחים לבית, לחצר, לגן אירועים או לאולם. באירוע בבית כדאי להכין צידניות גדולות מראש, או לאסוף בעצמכם משרונה מרקט או מהמפעל בגני עם.'),
  ('יש מינימום הזמנה?', 'במשלוח המינימום הוא 10 שקיות של 2 ק"ג או 4 שקיות של 5 ק"ג. באיסוף עצמי אין מינימום.'),
]
bm_body = f'''
<section class="band ice"><div class="wrap prose">
  <h1>קרח לבר מצווה ובת מצווה: משלוח שקיות קרח לאולם, לגן או הביתה</h1>
  <p class="lead" style="font-size:20px;color:var(--soft)">קרח שקוף ממים מסוננים לאירוע ערב, לקידוש או למסיבה בחצר – בכמות שמתאימה לאירוע ובשעה שתיאמנו.</p>
  {cta('קרח לבר מצווה', 'הצעת מחיר בוואטסאפ', ('/how-much-ice/', 'מחשבון קרח'))}
</div></section>
<section class="band"><div class="wrap prose">
  <h2>כמה קרח צריך לבר מצווה?</h2>
  <p>הכמות תלויה בעיקר בסוג האירוע. אירוע ערב עם בר צריך בערך 1 ק"ג לאורח, ובקיץ או עם בר קוקטיילים 1.5 ק"ג. קידוש או אירוע צהריים בלי בר אלכוהול צריכים הרבה פחות – בערך 0.6 ק"ג לאורח.</p>
  <table class="t"><thead><tr><th>מספר אורחים</th><th>קידוש / צהריים</th><th>אירוע ערב עם בר</th><th>קיץ / קוקטיילים</th></tr></thead><tbody>
  <tr><td>80</td><td>10 שקיות (50 ק"ג)</td><td>16 שקיות (80 ק"ג)</td><td>24 שקיות (120 ק"ג)</td></tr>
  <tr><td>150</td><td>18 שקיות (90 ק"ג)</td><td>30 שקיות (150 ק"ג)</td><td>45 שקיות (225 ק"ג)</td></tr>
  <tr><td>250</td><td>30 שקיות (150 ק"ג)</td><td>50 שקיות (250 ק"ג)</td><td>75 שקיות (375 ק"ג)</td></tr>
  </tbody></table>
  <p class="small">שקיות של 5 ק"ג. לחישוב מדויק – <a href="/how-much-ice/">מחשבון הקרח</a>.</p>

  <h2>אירוע באולם או אירוע בבית?</h2>
  <div class="grid">
    <div class="card"><h3>באולם או בגן אירועים</h3><p>מתאמים עם האולם מה הם מספקים ואיפה הקרח יחכה, ואנחנו מגיעים שעה-שעתיים לפני הבר.</p></div>
    <div class="card"><h3>בבית או בחצר</h3><p>אין מקפיא גדול? מכינים צידניות מלאות, או מתאמים איסוף עצמי ממש לפני האירוע.</p></div>
    <div class="card"><h3>קידוש בבית הכנסת</h3><p>כמות קטנה יותר, בעיקר לשתייה קלה. אפשר גם שקיות 2 ק"ג שקל לסחוב.</p></div>
    <div class="card"><h3>מסיבה לחברים של החתן או הכלה</h3><p>שתייה קרה, ברד וקוקטיילים בלי אלכוהול – הקרח ממים מסוננים, בלי טעם של כלור.</p></div>
  </div>

  <h2>איך מזמינים</h2>
  <ol>
    <li>שולחים בוואטסאפ תאריך, מספר אורחים, מקום וסוג האירוע.</li>
    <li>עמרי חוזר אליכם עם הצעת מחיר, בדרך כלל תוך שעה בשעות הפעילות, ומתאמים שעת הגעה או איסוף.</li>
    <li>הקרח מגיע בשקיות סגורות, מוכן לצידנית או למקפיא.</li>
  </ol>
  <p>עוד על <a href="/ice-for-events/">קרח לאירועים</a> ועל <a href="/ice-for-events/wedding/">קרח לחתונה</a>.</p>
</div></section>
<section class="band ice"><div class="wrap prose"><h2>שאלות על קרח לבר מצווה</h2>{faq_html(bm_faq)}
{cta('קרח לבר מצווה', 'שלחו תאריך ומספר אורחים')}</div></section>'''
pages['/ice-for-events/bar-mitzvah/'] = page('/ice-for-events/bar-mitzvah/', 'קרח לבר מצווה ובת מצווה – משלוח שקיות קרח | BIG ICE',
  'קרח לבר מצווה ובת מצווה: כמה קרח צריך לאירוע ערב, לקידוש או למסיבה בחצר. שקיות קרח ממים מסוננים עם משלוח לאולם, לגן או הביתה, מתל אביב ועד זכרון יעקב.',
  bm_body, 'קרח לבר מצווה', ld=[service_ld('קרח לבר מצווה ובת מצווה', 'שקיות קרח לבר ובת מצווה, קידוש ומסיבות', '/ice-for-events/bar-mitzvah/'), faq_ld(bm_faq)],
  crumbs=[('/', 'דף הבית'), ('/ice-for-events/', 'קרח לאירועים'), ('/ice-for-events/bar-mitzvah/', 'קרח לבר מצווה')])

# ---------- ברים ומסעדות ----------
bar_faq = [
  ('מה מינימום ההזמנה לבר או למסעדה?', '10 שקיות בהזמנה. לקוחות עם הזמנה קבועה מקבלים יום אספקה קבוע ומקפיא בהשאלה.'),
  ('מה קורה אם הקרח נגמר באמצע משמרת?', 'שולחים הודעה בוואטסאפ. כשאפשר, אנחנו מגיעים במשלוח חירום באותו יום מנקודת הקירור הקרובה.'),
  ('למה הקרח שלכם עדיף לקוקטיילים?', 'המים עוברים סינון ב-4 שלבים וריכוך, ולכן הקרח שקוף, קשה ונמס לאט. פחות דילול ופחות טעמי לוואי בכוס.'),
  ('מקבלים מסמך להנהלת החשבונות?', 'כן, כל הזמנה מתועדת ומקבלת מסמך חשבונאי מסודר.'),
]
bar_body = f'''
<section class="band ice"><div class="wrap prose">
  <h1>ספק קרח לברים, מסעדות ובתי קפה</h1>
  <p class="lead" style="font-size:20px;color:var(--soft)">קרח שקוף ממים מסוננים, אספקה קבועה לפני המשמרת ומקפיא בהשאלה. כדי שהבר לא יחשוב על קרח.</p>
  {cta('ברים ומסעדות', 'מחירון עסקים בוואטסאפ')}
</div></section>
<section class="band"><div class="wrap prose">
  <h2>למה ברים עוברים אלינו</h2>
  <div class="grid">
    <div class="card"><h3>טעם נקי בכוס</h3><p>סינון ב-4 שלבים וריכוך לפני ההקפאה. בלי כלור ובלי ריח של מקפיא.</p></div>
    <div class="card"><h3>נמס לאט</h3><p>קוביות קשות וצפופות: פחות דילול של הקוקטייל ופחות קרח שנזרק.</p></div>
    <div class="card"><h3>אספקה קבועה</h3><p>יום וחלון שעות קבועים לפי האזור, לפני פתיחת המשמרת.</p></div>
    <div class="card"><h3>מקפיא בהשאלה</h3><p>להזמנה קבועה אנחנו מציבים מקפיא בעסק, בלי עלות קנייה.</p></div>
  </div>
  <h2>חדש: קרח צלול לקוקטיילים</h2>
  <p>קוביות קרח צלולות לגמרי בגודל 5×5 ס"מ, לוויסקי, לנגרוני ולקוקטיילים שמוגשים על קובייה אחת. כך הכוס נראית כמו בבר קוקטיילים מוביל. <a href="/clear-ice-cocktails/">לפרטים ומחירים</a>.</p>
  <h2>איך עובדת הזמנה קבועה</h2>
  <ol>
    <li>שולחים בוואטסאפ את שם העסק, הכתובת וכמה שקיות בערך יוצאות בשבוע.</li>
    <li>מקבלים מחירון עסקים ויום אספקה קבוע. בהיקפים גדולים יש הנחת כמות.</li>
    <li>הקרח מגיע כל שבוע. רוצים לשנות כמות? הודעה אחת בוואטסאפ.</li>
  </ol>
  <h2>גם לבתי קפה, עגלות קפה וקיוסקים</h2>
  <p>אייס קפה, שייקים ומשקאות קרים צריכים קרח בלי טעם לוואי. לעגלות קפה וקיוסקים יש גם שקיות של 2 ק"ג, ואיסוף עצמי מ<a href="/delivery/tel-aviv/">שרונה מרקט בתל אביב</a>.</p>
  <h2>אזורים</h2>
  <ul class="links">{''.join(f'<li><a href="/delivery/{c[0]}/">{c[1]}</a></li>' for c in CITIES)}</ul>
</div></section>
<section class="band ice"><div class="wrap prose"><h2>שאלות של בעלי ברים ומסעדות</h2>{faq_html(bar_faq)}
{cta('ברים ומסעדות', 'לתיאום הזמנה קבועה')}</div></section>'''
pages['/ice-for-bars-restaurants/'] = page('/ice-for-bars-restaurants/', 'ספק קרח לברים ומסעדות – אספקה קבועה | BIG ICE',
  'ספק קרח לברים, מסעדות ובתי קפה: קרח שקוף ממים מסוננים, אספקה קבועה לפני המשמרת, מקפיא בהשאלה ומשלוח חירום. תל אביב, השרון, חדרה וזכרון יעקב.',
  bar_body, 'ברים ומסעדות', ld=[service_ld('אספקת קרח לברים ומסעדות', 'אספקה קבועה של קרח ממים מסוננים לברים, מסעדות ובתי קפה', '/ice-for-bars-restaurants/'), faq_ld(bar_faq)],
  crumbs=[('/', 'דף הבית'), ('/ice-for-bars-restaurants/', 'קרח לברים ומסעדות')])

# ---------- סיטונאות וחנויות ----------
ws_faq = [
  ('מה המינימום לחנות?', '20 שקיות בהזמנה. אפשר לשלב שקיות של 2 ושל 5 ק"ג.'),
  ('יש הנחות כמות?', 'כן. מעל 200 ק"ג בהזמנה יש הנחה, והיא גדלה ב-500 ק"ג וב-1,000 ק"ג. המחיר המדויק בוואטסאפ.'),
  ('אתם עובדים עם מפיצים?', 'כן. למפיצים וסיטונאים יש מחירון נפרד, ואפשר לאסוף מהמפעל או מנקודות הקירור.'),
]
ws_body = f'''
<section class="band ice"><div class="wrap prose">
  <h1>קרח בסיטונאות לחנויות, מכולות ומפיצים</h1>
  <p class="lead" style="font-size:20px;color:var(--soft)">שקיות קרח של 2 ו-5 ק"ג ממים מסוננים, במחירון לפי היקף ועם הנחות כמות. ייצור של עד 850 ק"ג ביום.</p>
  {cta('סיטונאות', 'מחירון סיטונאי בוואטסאפ')}
</div></section>
<section class="band"><div class="wrap prose">
  <h2>למי זה מתאים</h2>
  <p>מכולות, מינימרקטים, תחנות דלק, חנויות אלכוהול, קיוסקים בחוף, מפיצי משקאות ומפיצי קרח שצריכים ספק נוסף לעונה.</p>
  <h2>מה מקבלים</h2>
  <div class="grid">
    <div class="card"><h3>מחירון לפי היקף</h3><p>מחיר לחנות ומחיר לסיטונאי, והנחות כמות מ-200 ק"ג בהזמנה.</p></div>
    <div class="card"><h3>מקפיא לחנות</h3><p>לחנויות עם הזמנה קבועה אפשר לתאם מקפיא בהשאלה.</p></div>
    <div class="card"><h3>איסוף או משלוח</h3><p>איסוף מהמפעל בשרון או מנקודות הקירור, או משלוח במסלול קבוע.</p></div>
    <div class="card"><h3>ייצור יציב</h3><p>עד 850 ק"ג ביום ומעל 5 טון קיבולת קירור, גם בשיא הקיץ.</p></div>
  </div>
  <h2>רוצים מקפיא שמוכר לבד?</h2>
  <p>ה<a href="/smart-freezer/">מקפיא החכם</a> של BIG ICE פועל 24/7: הלקוח משלם בכרטיס אשראי, לוקח קרח ומשלם לפי משקל. מתאים לחנויות ולמתחמים שרוצים למכור קרח בלי עובד ליד המקפיא.</p>
</div></section>
<section class="band ice"><div class="wrap prose"><h2>שאלות נפוצות</h2>{faq_html(ws_faq)}
{cta('סיטונאות', 'לקבלת מחירון')}</div></section>'''
pages['/ice-wholesale/'] = page('/ice-wholesale/', 'קרח בסיטונאות לחנויות ומפיצים | BIG ICE ביג אייס',
  'שקיות קרח בסיטונאות לחנויות, מכולות ומפיצים: קרח ממים מסוננים, מחירון לפי היקף, הנחות כמות ומקפיא בהשאלה. ייצור של עד 850 ק"ג ביום.',
  ws_body, 'סיטונאות', ld=[service_ld('קרח בסיטונאות', 'שקיות קרח לחנויות, מכולות ומפיצים', '/ice-wholesale/'), faq_ld(ws_faq)],
  crumbs=[('/', 'דף הבית'), ('/ice-wholesale/', 'קרח בסיטונאות')])

# ---------- משלוח הביתה ----------
home_d_faq = [
  ('מה המינימום להזמנה?', 'למשלוח: 10 שקיות של 2 ק"ג או 4 שקיות של 5 ק"ג. באיסוף עצמי משרונה מרקט בתל אביב או מהמפעל אין מינימום. דמי המשלוח לפי המרחק מנקודת הקירור הקרובה.'),
  ('כמה קרח צריך למסיבה בבית?', 'למסיבה של 20 איש מספיקות בדרך כלל 4-5 שקיות של 5 ק"ג. אם מקררים גם בקבוקים בגיגית – הוסיפו 2 שקיות.'),
  ('איך שומרים קרח בבית?', 'במקפיא, או בצידנית מלאה וסגורה. שקית 5 ק"ג בצידנית מחזיקה בדרך כלל 8-12 שעות.'),
]
hd_body = f'''
<section class="band ice"><div class="wrap prose">
  <h1>משלוח קרח עד הבית: שקיות קרח למסיבות, ימי הולדת ומנגל</h1>
  <p class="lead" style="font-size:20px;color:var(--soft)">שקית 2 ק"ג ב-7 ₪, שקית 5 ק"ג ב-15 ₪. איסוף עצמי מתל אביב בכל כמות, או משלוח עד הבית מ-4 שקיות של 5 ק"ג.</p>
  {cta('משלוח הביתה', 'הזמנה בוואטסאפ')}
</div></section>
<section class="band"><div class="wrap prose">
  <h2>מחירים ללקוחות פרטיים</h2>
  <table class="t"><thead><tr><th>מוצר</th><th>מחיר</th><th>מתאים ל</th></tr></thead><tbody>
  <tr><td>שקית קרח 2 ק"ג</td><td>7 ₪</td><td>צידנית, פיקניק, ערב קטן</td></tr>
  <tr><td>שקית קרח 5 ק"ג</td><td>15 ₪</td><td>מסיבה, מנגל, גיגית בקבוקים</td></tr>
  </tbody></table>
  <p class="small">דמי משלוח לפי העיר ולפי הכמות. הבוט בוואטסאפ נותן מחיר מדויק תוך דקה. עוד על <a href="/blog/ice-bag-price/">כמה עולה שקית קרח ומה משפיע על המחיר</a>.</p>
  <h2>למה לא לקנות קרח בתחנת דלק?</h2>
  <p>הקרח שלנו מיוצר ממים שעוברים סינון ב-4 שלבים וריכוך, ולכן הוא שקוף, בלי טעם של כלור ונמס לאט. וגם: לא צריך לסחוב שקיות מהתחנה – אנחנו מביאים.</p>
  <h2>כמה קרח להזמין</h2>
  <p>לשתייה: בערך חצי ק"ג עד ק"ג לאורח. לקירור בקבוקים בגיגית: עוד חצי ק"ג לאורח. לחישוב מהיר – <a href="/how-much-ice/">מחשבון הקרח</a>.</p>
</div></section>
<section class="band ice"><div class="wrap prose"><h2>שאלות נפוצות</h2>{faq_html(home_d_faq)}
{cta('משלוח הביתה', 'להזמנת קרח הביתה')}</div></section>'''
pages['/ice-home-delivery/'] = page('/ice-home-delivery/', 'משלוח קרח עד הבית – שקיות קרח למסיבות | BIG ICE',
  'משלוח שקיות קרח עד הבית למסיבות, ימי הולדת ומנגל: 2 ק"ג ב-7 ₪, 5 ק"ג ב-15 ₪. קרח ממים מסוננים, איסוף עצמי בתל אביב או משלוח לפי מרחק.',
  hd_body, 'משלוח הביתה', ld=[service_ld('משלוח קרח עד הבית', 'שקיות קרח ללקוחות פרטיים', '/ice-home-delivery/'), faq_ld(home_d_faq)],
  crumbs=[('/', 'דף הבית'), ('/ice-home-delivery/', 'משלוח קרח עד הבית')])

# ---------- מקפיא חכם ----------
sf_body = f'''
<section class="band ice"><div class="wrap prose">
  <h1>המקפיא החכם של BIG ICE: קרח 24/7 בשירות עצמי</h1>
  <p class="lead" style="font-size:20px;color:var(--soft)">פותחים בכרטיס אשראי, לוקחים כמה שצריך ומשלמים לפי משקל – 5 ₪ לק"ג. בלי תור ובלי שעות פתיחה.</p>
  {cta('מקפיא חכם', 'רוצים מקפיא חכם אצלכם? דברו איתנו')}
</div></section>
<section class="band"><div class="wrap prose">
  <h2>איך זה עובד</h2>
  <ol class="steps" style="color:inherit">
    <li><h3>מצמידים כרטיס</h3><p>אשראי או טלפון במסוף שעל המקפיא, והדלת נפתחת.</p></li>
    <li><h3>לוקחים קרח</h3><p>כמה שקיות שצריך. המקפיא שוקל את מה שיצא.</p></li>
    <li><h3>משלמים לפי משקל</h3><p>סוגרים את הדלת, והחיוב לפי הק"ג שנלקחו.</p></li>
  </ol>
  <h2>לבעלי מקומות: מקפיא חכם במתחם שלכם</h2>
  <p>חנות, תחנת דלק, חוף, קמפינג, מתחם אירועים או בניין משרדים – אם אנשים אצלכם צריכים קרח גם כשאין עובד, המקפיא החכם מוכר לבד. אנחנו מציבים, ממלאים ומתחזקים. אנחנו מציבים 7-10 מקפיאים ראשונים עד מרץ, ועדיין יש מקום למתחמים נוספים.</p>
  {cta('מקפיא חכם', 'להצבת מקפיא חכם אצלכם')}
</div></section>'''
pages['/smart-freezer/'] = page('/smart-freezer/', 'מקפיא קרח חכם 24/7 בשירות עצמי | BIG ICE',
  'מקפיא הקרח החכם של BIG ICE: שירות עצמי 24/7, תשלום בכרטיס אשראי לפי משקל – 5 ₪ לק"ג. בעלי מתחמים? אנחנו מציבים, ממלאים ומתחזקים.',
  sf_body, 'מקפיא חכם', ld=[service_ld('מקפיא קרח חכם בשירות עצמי', 'מכירת קרח 24/7 לפי משקל בתשלום בכרטיס', '/smart-freezer/')],
  crumbs=[('/', 'דף הבית'), ('/smart-freezer/', 'מקפיא חכם')])

# ---------- קרח צלול לקוקטיילים ----------
cl_faq = [
  ('מה ההבדל בין קרח צלול לקרח רגיל?', 'בקרח רגיל נלכדים בועות אוויר ומינרלים, ולכן הוא עכור. בקרח צלול המים קופאים כך שהבועות לא נשארות בתוך הקובייה, והתוצאה שקופה לגמרי. הקובייה גם צפופה וגדולה, ולכן נמסה לאט ומדללת את המשקה פחות.'),
  ('כמה עולה קוביית קרח צלול?', '3.5 ₪ לקובייה של 5×5 ס"מ. הקוביות נמכרות בשקית של 10 קוביות (35 ₪). לברים ולאירועים עם כמויות גדולות – מחיר בוואטסאפ.'),
  ('צריך להזמין מראש?', 'כן. הייצור של קרח צלול איטי יותר, ולכן צריך לוודא זמינות מראש בוואטסאפ לפני ההזמנה.'),
  ('למה מתאימה קובייה של 5×5 ס"מ?', 'לכוס רוקס (כוס נמוכה): וויסקי, נגרוני, אולד פאשנד, ומשקאות שמוגשים על קובייה אחת גדולה. קובייה אחת מספיקה לכוס.'),
  ('יהיו גם צורות אחרות?', 'כן. בקרוב יהיו גם כדורי קרח ומקלות של 10×3 ס"מ לכוסות גבוהות. רוצים לשמוע ראשונים? כתבו לנו בוואטסאפ.'),
]
cl_body = f'''
<section class="band ice"><div class="wrap prose">
  <span class="badge">מוצר חדש</span>
  <h1>קרח צלול לקוקטיילים: קוביות 5×5 ס"מ שקופות לגמרי</h1>
  <p class="lead" style="font-size:20px;color:var(--soft)">קובייה אחת גדולה ושקופה הופכת כל כוס להצגה. רואים דרכה את המשקה, היא נמסה לאט ושומרת על הטעם עד הלגימה האחרונה.</p>
  {cta('קרח צלול לקוקטיילים', 'בדיקת זמינות והזמנה בוואטסאפ')}
</div></section>
<section class="band"><div class="wrap prose">
  <div class="gallery">
    <img src="/clear-ice-cubes.jpg" alt="קוביות קרח צלול 5 על 5 סנטימטר של BIG ICE על קרש עץ" width="900" height="1200" loading="lazy">
    <img src="/clear-ice-hand.jpg" alt="קוביית קרח צלולה ביד, מול שקית BIG ICE קרח פרימיום" width="900" height="1200" loading="lazy">
    <img src="/clear-ice-closeup.jpg" alt="תקריב של קוביית קרח שקופה – רואים דרכה את סיבי העץ" width="900" height="1200" loading="lazy">
  </div>
  <h2>מחיר</h2>
  <table class="t"><thead><tr><th>מוצר</th><th>מחיר</th></tr></thead><tbody>
  <tr><td>קוביית קרח צלול 5×5 ס"מ</td><td>3.5 ₪ לקובייה</td></tr>
  <tr><td>שקית של 10 קוביות</td><td>35 ₪</td></tr>
  </tbody></table>
  <p class="small">הייצור מוגבל, ולכן יש לוודא זמינות מראש בוואטסאפ. לברים ולאירועים עם כמויות גדולות – מחיר לפי היקף.</p>
  <h2>למה קרח צלול</h2>
  <div class="grid">
    <div class="card"><h3>נראה יוקרתי</h3><p>קובייה שקופה לגמרי, בלי ליבה לבנה ובלי בועות. המשקה נראה כמו בבר קוקטיילים מוביל.</p></div>
    <div class="card"><h3>נמס לאט</h3><p>קובייה גדולה וצפופה עם פחות שטח מגע עם המשקה. הוויסקי או הנגרוני לא מתדללים תוך כמה דקות.</p></div>
    <div class="card"><h3>טעם נקי</h3><p>מים שעוברים סינון ב-4 שלבים וריכוך לפני ההקפאה. בלי טעם ובלי ריח בכוס.</p></div>
    <div class="card"><h3>קובייה אחת לכוס</h3><p>לכוס רוקס מספיקה קובייה אחת, כך שקל לחשב: כמה כוסות, כמה קוביות.</p></div>
  </div>
  <h2>למי זה מתאים</h2>
  <p>ברי קוקטיילים וברי וויסקי, מסעדות שף, ברים ניידים ובר קוקטיילים באירוע, סדנאות קוקטיילים, וגם ערב טעימות וויסקי בבית. ברים שעובדים איתנו באופן קבוע יכולים לצרף קרח צלול לאספקה הקבועה – <a href="/ice-for-bars-restaurants/">ספק קרח לברים ומסעדות</a>.</p>
  <h2>בקרוב</h2>
  <p>כדורי קרח, ומקלות קרח של 10×3 ס"מ לכוסות גבוהות (היי-בול).</p>
  <p>לא בטוחים אם צריך קרח צלול או שמספיקות קוביות רגילות? <a href="/blog/clear-vs-regular-ice/">קרח צלול או קרח רגיל – ההבדלים</a>.</p>
</div></section>
<section class="band ice"><div class="wrap prose"><h2>שאלות על קרח צלול</h2>{faq_html(cl_faq)}
{cta('קרח צלול לקוקטיילים', 'לבדיקת זמינות')}</div></section>'''
pages['/clear-ice-cocktails/'] = page('/clear-ice-cocktails/', 'קרח צלול לקוקטיילים – קוביות 5×5 שקופות | BIG ICE',
  'קרח צלול לקוקטיילים ולוויסקי: קוביות 5×5 ס"מ שקופות לגמרי שנמסות לאט, 3.5 ₪ לקובייה, שקית של 10 קוביות. לברים, לאירועים ולבית. בתיאום זמינות בוואטסאפ.',
  cl_body, 'קרח צלול לקוקטיילים', ld=[{"@context": "https://schema.org", "@type": "Product", "name": "קוביית קרח צלול 5×5 ס\"מ",
    "description": "קוביית קרח צלולה לקוקטיילים ולוויסקי, 5×5 ס\"מ, בשקית של 10 קוביות.", "image": [DOMAIN + "/clear-ice-cubes.jpg", DOMAIN + "/clear-ice-hand.jpg"],
    "brand": {"@type": "Brand", "name": "BIG ICE"}, "offers": {"@type": "Offer", "price": "3.5", "priceCurrency": "ILS", "availability": "https://schema.org/LimitedAvailability", "seller": {"@id": BUSINESS_ID}}}, faq_ld(cl_faq)],
  crumbs=[('/', 'דף הבית'), ('/clear-ice-cocktails/', 'קרח צלול לקוקטיילים')])

# ---------- מחשבון ----------
calc_faq = [
  ('כמה קרח צריך לאירוע של 100 איש?', 'בערך 100 ק"ג – 20 שקיות של 5 ק"ג – לאירוע ערב עם בר רגיל. בקיץ או עם בר קוקטיילים: בערך 150 ק"ג.'),
  ('כמה קרח צריך לחתונה?', 'בחתונה עם בר פתוח ממוצע של 1.2-1.5 ק"ג לאורח. לחתונה של 300 איש: 70-90 שקיות של 5 ק"ג.'),
  ('כמה קרח צריך למסיבה בבית?', 'למסיבה של 20 איש: 4-5 שקיות של 5 ק"ג לשתייה, ועוד 2 אם מקררים בקבוקים בגיגית.'),
]
calc_body = f'''
<section class="band ice"><div class="wrap prose">
  <h1>כמה קרח צריך לאירוע? מחשבון קרח</h1>
  <p class="lead" style="font-size:20px;color:var(--soft)">ממלאים מספר אורחים ופרטים על האירוע, ומקבלים כמה ק"ג וכמה שקיות להזמין.</p>
</div></section>
<section class="band"><div class="wrap">
  <form class="calc" id="calc" novalidate>
    <div class="row">
      <label>מספר אורחים<input id="c-guests" type="number" inputmode="numeric" min="1" value="100"></label>
      <label>משך האירוע (שעות)<input id="c-hours" type="number" inputmode="numeric" min="1" value="5"></label>
    </div>
    <label class="chk"><input id="c-bar" type="checkbox" checked> יש בר משקאות (לא רק שתייה קלה)</label>
    <label class="chk"><input id="c-cocktail" type="checkbox"> בר קוקטיילים</label>
    <label class="chk"><input id="c-bottles" type="checkbox"> מקררים בקבוקים בגיגיות קרח</label>
    <label class="chk"><input id="c-summer" type="checkbox"> אירוע בקיץ / בחוץ בחום</label>
    <div class="result" role="status" aria-live="polite" id="c-out"></div>
    <a class="btn" id="c-wa" href="{wa('מחשבון קרח')}">שלחו לי הצעת מחיר על הכמות הזו</a>
  </form>
  <p class="small" style="margin-top:12px">החישוב הוא הערכה. נשמח לדייק אותו איתכם בוואטסאפ.</p>
</div></section>
<section class="band ice"><div class="wrap prose">
  <h2>איך אנחנו מחשבים</h2>
  <p>הבסיס: 1 ק"ג לאורח באירוע עם בר, ו-0.6 ק"ג כשיש רק שתייה קלה. בר קוקטיילים מוסיף 0.3 ק"ג לאורח, וקירור בקבוקים בגיגיות מוסיף חצי ק"ג. בקיץ מכפילים ב-1.25, ובאירוע ארוך מ-5 שעות מוסיפים 15%. מעגלים למעלה לשקיות של 5 ק"ג.</p>
  <p>טבלאות מוכנות לפי סוג אירוע: <a href="/ice-for-events/wedding/">כמה קרח צריך לחתונה</a> ו<a href="/ice-for-events/bar-mitzvah/">כמה קרח צריך לבר מצווה</a>.</p>
  <h2>שאלות נפוצות</h2>
  {faq_html(calc_faq)}
  <p>עוד על <a href="/ice-for-events/">קרח לאירועים</a> ועל <a href="/ice-home-delivery/">משלוח קרח הביתה</a>.</p>
</div></section>
<script>
(() => {{
  const $ = id => document.getElementById(id);
  const WA = '{WA}';
  function run() {{
    const g = Math.max(0, +$('c-guests').value || 0), h = Math.max(1, +$('c-hours').value || 1);
    let per = $('c-bar').checked ? 1 : 0.6;
    if ($('c-cocktail').checked) per += 0.3;
    if ($('c-bottles').checked) per += 0.5;
    if ($('c-summer').checked) per *= 1.25;
    if (h > 5) per *= 1.15;
    const kg = Math.ceil(g * per), bags = Math.ceil(kg / 5);
    $('c-out').innerHTML = g ? `<b>${{bags}} שקיות</b> של 5 ק"ג<br>בערך ${{kg}} ק"ג קרח ל-${{g}} אורחים` : 'הזינו מספר אורחים';
    const t = `היי, הגעתי מהאתר (עמוד: מחשבון קרח). יש לי אירוע של ${{g}} אורחים, ${{h}} שעות. המחשבון המליץ על ${{bags}} שקיות של 5 ק"ג (${{kg}} ק"ג). אשמח להצעת מחיר.`;
    $('c-wa').href = `https://wa.me/${{WA}}?text=${{encodeURIComponent(t)}}`;
  }}
  $('calc').addEventListener('input', run); $('calc').addEventListener('submit', e => e.preventDefault()); run();
}})();
</script>'''
pages['/how-much-ice/'] = page('/how-much-ice/', 'כמה קרח צריך לאירוע? מחשבון קרח לפי מספר אורחים | BIG ICE',
  'מחשבון קרח: כמה ק"ג וכמה שקיות קרח צריך לאירוע, לחתונה או למסיבה, לפי מספר אורחים, משך האירוע, עונה וסוג הבר. כולל טבלה וכללי אצבע.',
  calc_body, 'מחשבון קרח', ld=[faq_ld(calc_faq)],
  crumbs=[('/', 'דף הבית'), ('/how-much-ice/', 'מחשבון קרח')])

# ---------- ערים ----------
for slug, name, point, intro, extra, near in CITIES:
    pname = f'משלוח קרח {name}'
    cfaq = [
      (f'כמה עולה משלוח קרח ל{name}?', f'דמי המשלוח ל{name} תלויים בכמות ובסוג הלקוח. שלחו בוואטסאפ את מספר השקיות, והבוט יחזיר מחיר מדויק כולל משלוח תוך דקה.'),
      (f'אפשר לקבל קרח ב{name} באותו יום?', f'במקרים רבים כן, כי אנחנו קרובים – {point}. כתבו לנו מה צריך ועד מתי.'),
      (f'מה המינימום להזמנה ב{name}?', 'במשלוח: 10 שקיות של 2 ק"ג או 4 שקיות של 5 ק"ג. לברים ולמסעדות המינימום הוא 10 שקיות, ולחנויות 20 שקיות.'),
    ]
    near_links = ''.join(f'<li><a href="/delivery/{n}/">משלוח קרח ב{CITY_NAME[n]}</a></li>' for n in near)
    body = f'''
<section class="band ice"><div class="wrap prose">
  <h1>משלוח קרח ב{name}</h1>
  <p class="lead" style="font-size:20px;color:var(--soft)">שקיות קרח של 2 ו-5 ק"ג ממים מסוננים, לברים, למסעדות, לאירועים ולבתים ב{name}. הזמנה בוואטסאפ ומחיר תוך דקה.</p>
  {cta(pname, f'הזמנת קרח ב{name}')}
</div></section>
<section class="band"><div class="wrap prose">
  <h2>קרח ב{name}, מ{point}</h2>
  <p>{intro}</p>
  <p>{extra}</p>
  <h2>מה אפשר להזמין</h2>
  <div class="grid">
    <div class="card"><h3>שקית 2 ק"ג – 7 ₪</h3><p>לבית, לצידנית ולמסיבה קטנה.</p></div>
    <div class="card"><h3>שקית 5 ק"ג – 15 ₪</h3><p>לברים, למסעדות ולאירועים.</p></div>
    <div class="card"><h3><a href="/ice-for-bars-restaurants/">הזמנה קבועה לעסק</a></h3><p>יום אספקה קבוע ומקפיא בהשאלה. מינימום 10 שקיות.</p></div>
    <div class="card"><h3><a href="/ice-for-events/">קרח לאירוע</a></h3><p>הגעה בשעה שתואמה. <a href="/how-much-ice/">כמה קרח צריך?</a></p></div>
  </div>
  <p class="small" style="margin-top:12px">מחירים לצרכן פרטי לפני משלוח. דמי משלוח ומחירון עסקים – בוואטסאפ.</p>
  <h2>שאלות על משלוח קרח ב{name}</h2>
  {faq_html(cfaq)}
  <h2>גם באזורים הסמוכים</h2>
  <ul class="links">{near_links}<li><a href="/#areas">כל אזורי המשלוח</a></li></ul>
  {cta(pname, 'לשליחת הזמנה')}
</div></section>'''
    path = f'/delivery/{slug}/'
    pages[path] = page(path, f'משלוח קרח ב{name} – שקיות קרח לעסקים ואירועים | BIG ICE',
      f'משלוח קרח ב{name}: שקיות 2 ו-5 ק"ג ממים מסוננים לברים, מסעדות, אירועים ובתים, מ{point}. מחיר מיידי בוואטסאפ.',
      body, pname, ld=[{"@context": "https://schema.org", "@type": "Service", "name": f'משלוח קרח ב{name}',
        "provider": {"@id": BUSINESS_ID}, "areaServed": name, "url": DOMAIN + path}, faq_ld(cfaq)],
      crumbs=[('/', 'דף הבית'), ('/#areas', 'אזורי משלוח'), (path, f'משלוח קרח ב{name}')])

# ---------- מדריכים (בלוג) ----------
def article_ld(path, headline, desc):
    return {"@context": "https://schema.org", "@type": "Article", "headline": headline, "description": desc,
            "inLanguage": "he", "datePublished": "2026-12-23", "dateModified": TODAY,
            "author": {"@type": "Organization", "name": "BIG ICE ביג אייס", "url": DOMAIN + "/"},
            "publisher": {"@id": BUSINESS_ID}, "mainEntityOfPage": DOMAIN + path, "image": DOMAIN + "/og.jpg"}

BLOG = []  # (path, title, teaser)

# --- 1. כמה עולה שקית קרח ---
p1 = '/blog/ice-bag-price/'
p1_t = 'כמה עולה שקית קרח? מחירי קרח, משלוח ומה משפיע על המחיר'
p1_d = 'כמה עולה שקית קרח של 2 ק"ג ו-5 ק"ג, כמה עולה משלוח קרח, ומתי משתלם יותר לקנות שקית גדולה. מדריך מחירים מ-BIG ICE.'
p1_faq = [
  ('כמה עולה שקית קרח של 2 ק"ג?', 'אצלנו שקית 2 ק"ג עולה 7 ₪ ללקוח פרטי. בתחנות דלק ובמכולות המחיר לשקית קטנה בדרך כלל גבוה יותר, והקרח לרוב לא עשוי ממים מסוננים.'),
  ('כמה עולה שקית קרח של 5 ק"ג?', '15 ₪ ללקוח פרטי. לפי ק"ג זה המחיר המשתלם יותר – 3 ₪ לק"ג לעומת 3.5 ₪ לק"ג בשקית הקטנה.'),
  ('כמה עולה משלוח קרח?', 'דמי המשלוח מחושבים לפי המרחק מנקודת האחסון הקרובה ולפי המשקל. באיסוף עצמי משרונה מרקט או מהמפעל בגני עם אין דמי משלוח ואין מינימום הזמנה.'),
]
p1_body = f'''
<section class="band ice"><div class="wrap prose">
  <h1>כמה עולה שקית קרח? מחירי קרח, משלוח ומה משפיע על המחיר</h1>
  <p class="lead" style="font-size:20px;color:var(--soft)">התשובה הקצרה: אצלנו שקית 2 ק"ג עולה 7 ₪ ושקית 5 ק"ג עולה 15 ₪. התשובה המלאה – מה קובע את המחיר, מתי משתלם לקנות שקית גדולה ומה עולה המשלוח – בהמשך.</p>
  {cta('מדריך מחיר שקית קרח', 'מחיר מדויק בוואטסאפ')}
</div></section>
<section class="band"><div class="wrap prose">
  <h2>מחירי שקיות קרח ב-BIG ICE</h2>
  <table class="t"><thead><tr><th>מוצר</th><th>מחיר</th><th>מחיר לק"ג</th></tr></thead><tbody>
  <tr><td>שקית קרח 2 ק"ג</td><td>7 ₪</td><td>3.5 ₪</td></tr>
  <tr><td>שקית קרח 5 ק"ג</td><td>15 ₪</td><td>3 ₪</td></tr>
  <tr><td><a href="/clear-ice-cocktails/">קוביית קרח צלול 5×5 ס"מ</a></td><td>3.5 ₪ לקובייה</td><td>שקית של 10 קוביות</td></tr>
  </tbody></table>
  <p class="small">מחירים ללקוח פרטי. לברים, למסעדות ולחנויות יש <a href="/ice-for-bars-restaurants/">מחירון עסקים</a>, ובכמויות גדולות יש הנחת כמות.</p>

  <h2>מה משפיע על המחיר של קרח?</h2>
  <ul>
    <li><strong>גודל השקית.</strong> שקית גדולה זולה יותר לכל ק"ג. אם צריך יותר מ-10 ק"ג, כמעט תמיד משתלם לקחת שקיות של 5 ק"ג.</li>
    <li><strong>איכות המים.</strong> קרח ממים מסוננים ומרוככים עולה יותר לייצר, אבל הוא בלי טעם של כלור, שקוף יותר ונמס לאט. בקרח לשתייה זה מורגש בכוס.</li>
    <li><strong>משלוח או איסוף.</strong> קרח הוא מוצר כבד שצריך להגיע קפוא. משלוח עולה לפי מרחק ומשקל, ובאיסוף עצמי אין דמי משלוח.</li>
    <li><strong>כמות.</strong> באירועים ובהזמנות קבועות לעסקים המחיר לק"ג יורד.</li>
  </ul>

  <h2>כמה קרח לקנות כדי לא לשלם על מה שנמס?</h2>
  <p>כלל אצבע: לצידנית של ערב בבית מספיקות 1-2 שקיות של 2 ק"ג. למסיבה או למנגל עם גיגית בקבוקים – 2-4 שקיות של 5 ק"ג. לאירוע עם בר – בערך 1 ק"ג לכל אורח. לחישוב מדויק לפי מספר אורחים יש <a href="/how-much-ice/">מחשבון קרח</a>.</p>

  <h2>איך מזמינים</h2>
  <p>שולחים בוואטסאפ כמה שקיות צריך ולאן, ומקבלים מחיר כולל משלוח. רוצים לחסוך את המשלוח? אפשר לאסוף בעצמכם משרונה מרקט בתל אביב או מהמפעל בגני עם. עוד על <a href="/ice-home-delivery/">משלוח קרח הביתה</a>.</p>
</div></section>
<section class="band ice"><div class="wrap prose"><h2>שאלות נפוצות על מחיר קרח</h2>{faq_html(p1_faq)}
{cta('מדריך מחיר שקית קרח', 'הזמנת קרח בוואטסאפ')}</div></section>'''
pages[p1] = page(p1, p1_t + ' | BIG ICE', p1_d, p1_body, 'מדריך מחיר שקית קרח',
  ld=[article_ld(p1, p1_t, p1_d), faq_ld(p1_faq)],
  crumbs=[('/', 'דף הבית'), ('/blog/', 'מדריכים'), (p1, 'כמה עולה שקית קרח')])
BLOG.append((p1, p1_t, 'מחירי שקיות 2 ו-5 ק"ג, כמה עולה משלוח, ומתי משתלם לקנות שקית גדולה.'))

# --- 2. קרח צלול או קרח רגיל ---
p2 = '/blog/clear-vs-regular-ice/'
p2_t = 'קרח צלול או קרח רגיל לבר? ההבדלים, ומתי כל אחד מתאים'
p2_d = 'מה ההבדל בין קרח צלול לקוביות קרח רגילות, למה קרח יוצא עכור, ואיזה קרח מתאים לוויסקי, לקוקטיילים ולבר באירוע.'
p2_faq = [
  ('למה קוביות קרח יוצאות עכורות?', 'כשמים קופאים מהר ומכל הכיוונים, האוויר והמינרלים שבמים נלכדים במרכז הקובייה ויוצרים את האזור הלבן. קרח צלול נוצר כשהמים קופאים לאט ובכיוון אחד, כך שהבועות נדחקות החוצה.'),
  ('קרח צלול נמס לאט יותר?', 'קובייה גדולה וצפופה נמסה לאט יותר מקוביות קטנות, כי יש לה פחות שטח פנים ביחס לנפח. לכן קובייה אחת של 5×5 ס"מ מדללת את המשקה פחות מכמה קוביות קטנות.'),
  ('צריך קרח צלול לכל הבר באירוע?', 'בדרך כלל לא. לשתייה קלה, לבירה ולקירור בקבוקים מספיק קרח רגיל ממים מסוננים. קרח צלול שווה למשקאות שמגישים על קובייה אחת – וויסקי, נגרוני ואולד פאשן.'),
]
p2_body = f'''
<section class="band ice"><div class="wrap prose">
  <h1>קרח צלול או קרח רגיל לבר? ההבדלים, ומתי כל אחד מתאים</h1>
  <p class="lead" style="font-size:20px;color:var(--soft)">קרח הוא חצי מהמשקה, ובבר טוב הוא לא אותו קרח לכל כוס. ככה תדעו מתי מספיקות קוביות רגילות ומתי שווה לשדרג לקרח צלול.</p>
</div></section>
<section class="band"><div class="wrap prose">
  <h2>מה ההבדל?</h2>
  <table class="t"><thead><tr><th></th><th>קוביות קרח רגילות</th><th>קרח צלול</th></tr></thead><tbody>
  <tr><td>מראה</td><td>שקוף ברובו, לפעמים עם מרכז לבן</td><td>שקוף לגמרי, רואים דרכו את המשקה</td></tr>
  <tr><td>גודל</td><td>קוביות קטנות</td><td>קובייה גדולה, אצלנו 5×5 ס"מ</td></tr>
  <tr><td>קצב המסה</td><td>מהיר יותר</td><td>איטי, מדלל פחות</td></tr>
  <tr><td>מתאים ל</td><td>שתייה קלה, בירה, קירור בקבוקים, כמויות גדולות</td><td>וויסקי, נגרוני, אולד פאשן, קוקטיילים על קובייה אחת</td></tr>
  <tr><td>מחיר אצלנו</td><td>15 ₪ לשקית 5 ק"ג</td><td>3.5 ₪ לקובייה</td></tr>
  </tbody></table>

  <h2>למה קרח יוצא עכור?</h2>
  <p>במים יש אוויר מומס ומינרלים. כשהמים קופאים מהר ומכל הכיוונים, הם נלכדים במרכז הקובייה ויוצרים את הענן הלבן. סינון וריכוך המים – כמו שאנחנו עושים בכל הקרח שלנו – מוריד חלק גדול מהמינרלים ומהטעמים, ולכן הקוביות שלנו שקופות ברובן. קרח צלול לגמרי נוצר רק כשהמים קופאים לאט ובכיוון אחד, כך שהבועות נדחקות החוצה לפני שהן נלכדות.</p>

  <h2>מתי שווה לשדרג לקרח צלול</h2>
  <ul>
    <li><strong>בר וויסקי או בר קוקטיילים באירוע.</strong> קובייה אחת בכוס נמוכה נראית מקצועית ומדללת פחות.</li>
    <li><strong>צילומים.</strong> בחתונות ובאירועים מצולמים, קרח צלול בכוס נראה הרבה יותר טוב.</li>
    <li><strong>ערב טעימות בבית.</strong> כמה קוביות מספיקות, ושקית של 10 קוביות היא כמות טובה לערב.</li>
  </ul>
  <p>לכל השאר – שתייה קלה, בירה וגיגיות בקבוקים – קוביות רגילות ממים מסוננים הן הבחירה הנכונה והמשתלמת. ברוב האירועים הפתרון הטוב הוא שילוב: <a href="/ice-for-events/">קרח רגיל לכל הבר</a> ושקית או שתיים של <a href="/clear-ice-cocktails/">קרח צלול</a> לעמדת הקוקטיילים.</p>
</div></section>
<section class="band ice"><div class="wrap prose"><h2>שאלות נפוצות</h2>{faq_html(p2_faq)}
{cta('מדריך קרח צלול', 'בדיקת זמינות קרח צלול בוואטסאפ')}</div></section>'''
pages[p2] = page(p2, p2_t + ' | BIG ICE', p2_d, p2_body, 'מדריך קרח צלול',
  ld=[article_ld(p2, p2_t, p2_d), faq_ld(p2_faq)],
  crumbs=[('/', 'דף הבית'), ('/blog/', 'מדריכים'), (p2, 'קרח צלול או קרח רגיל')])
BLOG.append((p2, p2_t, 'למה קרח יוצא עכור, מה ההבדל בטעם ובקצב ההמסה, ומתי שווה לשדרג.'))

# --- 3. איך שומרים קרח בלי מקפיא ---
p3 = '/blog/keep-ice-without-freezer/'
p3_t = 'איך שומרים קרח בלי מקפיא? 9 טיפים שיחזיקו אותו שעות'
p3_d = 'איך לשמור קרח שעות בצידנית בלי מקפיא – באירוע, במסיבה בחצר או בטיול. טיפים מעשיים ממפעל קרח: מילוי הצידנית, צל, סדר פתיחה ועוד.'
p3_faq = [
  ('כמה זמן קרח מחזיק בצידנית?', 'בצידנית סגורה ומלאה, שקית סגורה של 5 ק"ג מחזיקה בדרך כלל 8-12 שעות. בצידנית חצי ריקה, בשמש או כשפותחים אותה כל הזמן – הרבה פחות.'),
  ('עדיף שקית אחת גדולה או כמה קטנות?', 'לשמירה לאורך זמן עדיפות שקיות גדולות: גוש קרח גדול נמס לאט יותר. שקיות קטנות נוחות לפתוח בהדרגה, כך שהשאר נשאר סגור.'),
  ('לשפוך את המים שנמסו בצידנית?', 'בצידנית של בקבוקים – לא. מים קרים עם קרח מקררים בקבוקים מהר יותר מקרח לבד. בצידנית של קרח לשתייה עדיף לנקז, כדי שהקוביות לא יידבקו.'),
]
p3_body = f'''
<section class="band ice"><div class="wrap prose">
  <h1>איך שומרים קרח בלי מקפיא? 9 טיפים שיחזיקו אותו שעות</h1>
  <p class="lead" style="font-size:20px;color:var(--soft)">אירוע בחצר, מסיבה בגן או טיול – ואין מקפיא בסביבה. אלה הטיפים שאנחנו נותנים ללקוחות, כדי שהקרח יחזיק עד הכוס האחרונה.</p>
</div></section>
<section class="band"><div class="wrap prose">
  <h2>הכנה מראש</h2>
  <ol>
    <li><strong>קררו את הצידנית לפני.</strong> צידנית שעמדה בשמש מחממת את הקרח בשעה הראשונה. השאירו אותה בצל, או שימו בה שקית קרח אחת חצי שעה מראש.</li>
    <li><strong>בחרו צידנית גדולה ומבודדת.</strong> צידנית קשיחה עם דפנות עבות מחזיקה הרבה יותר מצידנית בד.</li>
    <li><strong>מלאו אותה עד הסוף.</strong> אוויר הוא האויב של הקרח. צידנית מלאה שומרת קור הרבה יותר טוב מצידנית חצי ריקה. אם נשאר מקום, מלאו אותו בבקבוקים קרים או במגבות.</li>
  </ol>
  <h2>בזמן האירוע</h2>
  <ol start="4">
    <li><strong>צל, צל, צל.</strong> הרחיקו את הצידנית מהשמש, מהגריל ומהמטבח, ושימו אותה על משטח ולא ישירות על אספלט או דשא חם.</li>
    <li><strong>פתחו כמה שפחות.</strong> כל פתיחה מכניסה אוויר חם. עדיף צידנית אחת "פתוחה" לשימוש ושאר הקרח בצידנית סגורה.</li>
    <li><strong>אל תפתחו את כל השקיות.</strong> קרח בשקית סגורה נמס לאט יותר. פותחים שקית חדשה רק כשהקודמת נגמרת.</li>
    <li><strong>הפרידו בין קרח לכוס לקרח לבקבוקים.</strong> את הקרח לשתייה שומרים נקי וסגור, ואת הקרח לגיגית הבקבוקים בנפרד.</li>
    <li><strong>אל תשפכו את המים בגיגית הבקבוקים.</strong> מים קרים עם קרח מקררים בקבוקים מהר יותר מקרח לבד.</li>
    <li><strong>כסו במגבת או בשמיכה.</strong> שכבת בידוד נוספת מעל הצידנית מוסיפה שעות, במיוחד בקיץ.</li>
  </ol>
  <h2>ואם האירוע גדול?</h2>
  <p>באירוע עם עשרות שקיות, צידניות כבר לא מספיקות. אפשר לתאם איתנו הגעה קרוב לשעת פתיחת הבר, או מקפיא זמני לאירוע. כמה קרח בכלל צריך? יש <a href="/how-much-ice/">מחשבון קרח</a>, ועוד על <a href="/ice-for-events/">קרח לאירועים</a> ועל <a href="/ice-for-events/wedding/">קרח לחתונה</a>.</p>
</div></section>
<section class="band ice"><div class="wrap prose"><h2>שאלות נפוצות</h2>{faq_html(p3_faq)}
{cta('מדריך שמירת קרח', 'הזמנת קרח בוואטסאפ')}</div></section>'''
pages[p3] = page(p3, p3_t + ' | BIG ICE', p3_d, p3_body, 'מדריך שמירת קרח',
  ld=[article_ld(p3, p3_t, p3_d), faq_ld(p3_faq)],
  crumbs=[('/', 'דף הבית'), ('/blog/', 'מדריכים'), (p3, 'איך שומרים קרח בלי מקפיא')])
BLOG.append((p3, p3_t, 'איך למלא צידנית, איפה להעמיד אותה ומה לא לעשות – כדי שהקרח יחזיק שעות.'))

# --- עמוד המדריכים ---
blog_cards = ''.join(f'<div class="card"><h3><a href="{bp}">{bt}</a></h3><p>{bx}</p></div>' for bp, bt, bx in BLOG)
blog_body = f'''
<section class="band ice"><div class="wrap prose">
  <h1>מדריכים וטיפים על קרח</h1>
  <p class="lead" style="font-size:20px;color:var(--soft)">כמה קרח צריך, כמה הוא עולה ואיך שומרים אותו – תשובות ממפעל קרח שמספק לאירועים, לברים ולבתים.</p>
</div></section>
<section class="band"><div class="wrap prose">
  <div class="grid">{blog_cards}
    <div class="card"><h3><a href="/how-much-ice/">מחשבון קרח לאירוע</a></h3><p>כמה ק"ג וכמה שקיות צריך לפי מספר אורחים, עונה וסוג הבר.</p></div>
  </div>
</div></section>'''
pages['/blog/'] = page('/blog/', 'מדריכים וטיפים על קרח – מחירים, שמירה וכמויות | BIG ICE',
  'מדריכים של BIG ICE: כמה עולה שקית קרח, קרח צלול או קרח רגיל לבר, איך שומרים קרח בלי מקפיא, וכמה קרח צריך לאירוע.',
  blog_body, 'מדריכים', crumbs=[('/', 'דף הבית'), ('/blog/', 'מדריכים')])

# ---------- כתיבה ----------
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
for path, content in pages.items():
    d = os.path.join(OUT, path.strip('/'))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(content)
css = open(os.path.join(ROOT, 'base.css'), encoding='utf-8').read() + CSS_EXTRA
open(os.path.join(OUT, 'styles.css'), 'w', encoding='utf-8').write(css)
open(os.path.join(OUT, 'favicon.svg'), 'w', encoding='utf-8').write(FAVICON)
shutil.copy(os.path.join(ROOT,'logo.png'), os.path.join(OUT, 'logo.png')); shutil.copy(os.path.join(ROOT,'og.jpg'), os.path.join(OUT,'og.jpg'))
for _img in ('bag-2kg.jpg', 'bags-freezer.jpg', 'clear-ice-cubes.jpg', 'clear-ice-hand.jpg', 'clear-ice-closeup.jpg'): shutil.copy(os.path.join(ROOT, _img), os.path.join(OUT, _img))
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for path in pages:
    pr = '1.0' if path == '/' else ('0.8' if not path.startswith('/delivery/') else '0.7')
    sm.append(f'  <url><loc>{DOMAIN}{path}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>')
sm.append('</urlset>')
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('\n'.join(sm) + '\n')
open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8').write(page('/404', 'העמוד לא נמצא | BIG ICE', 'העמוד לא נמצא.',
  f'<section class="band"><div class="wrap prose"><h1>העמוד לא נמצא</h1><p>אולי חיפשתם <a href="/">את דף הבית</a> או <a href="/how-much-ice/">את מחשבון הקרח</a>?</p>{cta("404")}</div></section>', '404').replace('<meta name="robots" content="index,follow">', '<meta name="robots" content="noindex">'))
print(len(pages), 'pages')
