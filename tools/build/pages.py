import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from paths import ROOT,OUT,SITE_URL
# דפי משנה בעיצוב החדש: projects.html, about.html (נבנים מ-index.html)
import re
R=ROOT
s=open(R+'index.html',encoding='utf-8').read()
s=s.replace('<a href="#projects"','<a href="projects.html"',1) if False else s
# בדף הבית: "לכל הפרויקטים" ו"עוד עלינו" מובילים לדפים
s=re.sub(r'<a href="#projects"([^>]*)>לכל הפרויקטים</a>',r'<a href="projects.html"\1>לכל הפרויקטים</a>',s)
s=re.sub(r'<a href="#about"([^>]*)>עוד עלינו</a>',r'<a href="about.html"\1>עוד עלינו</a>',s)
s=s.replace('</style>','@media (max-width:700px){.mk-career li{grid-template-columns:1fr!important;gap:4px!important}}\n</style>',1)
open(R+'index.html','w',encoding='utf-8').write(s)
def sec(id_):
    a=s.index(f'<section id="{id_}"'); depth=0; i=a
    for m in re.finditer(r'<(/?)section\b',s[a:]):
        depth+= -1 if m.group(1) else 1
        if depth==0: return s[a:a+m.end()+s[a+m.end():].index('>')+1]
h_end=s.index('</header>')+len('</header>')
head=s[:h_end]; tail=s[s.index('<section id="contact"'):]
head=re.sub(r'<button class="mk-theme".*?</button>','',head,count=1,flags=re.S)
head=re.sub(r'<a href="#services".*?#clients"[^>]*>[^<]*</a>','<a class="mk-back" href="index.html">חזרה לדף הבית</a>',head,count=1,flags=re.S)
def page(fn,title,body):
    h=re.sub(r'<title>.*?</title>',f'<title>{title} | מוקוסאי הנדסה</title>',head,count=1)
    back='<div style="max-width: 1280px; margin: 0 auto; padding: 28px 48px 0" class="mk-backbar"><a class="mk-back" href="index.html">חזרה לדף הבית</a></div>'
    open(R+fn,'w',encoding='utf-8').write(h+body+tail)
H1='margin: 0; font-size: 52px; line-height: 1.1; color: var(--ink); font-weight: 800'
WRAP='max-width: 1280px; margin: 0 auto; padding: 72px 48px'
# פרויקטים: כל הכרטיסים ברשת
p=sec('projects')
p=re.sub(r'<a href="projects.html"[^>]*>לכל הפרויקטים</a>','',p)
p=p.replace('class="mk-projects"','class="mk-all"').replace('פרויקטים נבחרים','הפרויקטים שלנו').replace('<h2','<h1',1).replace('</h2>','</h1>',1).replace(' id="projects"','')
# פסקה לכל פרויקט: טקסט מדני ייכנס כאן לפי שם הפרויקט
import sys
from paras import PARA
def para(m):
    name=m.group(2)
    txt=PARA.get(name,'תיאור מורחב של הפרויקט יתווסף בקרוב.')
    cls='mk-para' if name in PARA else 'mk-para mk-para-empty'
    return m.group(1)+m.group(2)+'</div>'+m.group(3)+f'<p class="{cls}" style="margin: 12px 0 0; font-size: 15px; line-height: 1.7; color: var(--text)">{txt}</p>'
LOGO={'נתיבי ישראל':'assets/img/clients/netivei-israel.png','משרד התחבורה':'assets/img/clients/tashtiyot.png','משרד הבינוי והשיכון, מועצה מקומית בית דגן':'assets/img/clients/housing.png','זן אנרג׳י':'assets/img/clients/zen.png','י.ד בראזני':'assets/img/clients/barazani.png','יפה נוף':'assets/img/clients/yefe-nof.png'}
def badge(m):
    client=m.group(6).strip()
    inner=f'<img src="{LOGO[client]}" alt="{client}" style="height: 30px; width: auto; display: block">' if client in LOGO else f'<span style="font-size: 13px; font-weight: 700; color: #1C2B47; line-height: 1.3">{client}</span>'
    b=f'<div class="mk-badge" style="position: absolute; top: 12px; right: 12px; z-index: 3; background: #FFFFFF; border-radius: 12px; padding: 8px 12px; min-height: 46px; max-width: 75%; box-sizing: border-box; display: flex; align-items: center; box-shadow: 0 6px 18px rgba(28,43,71,.18)">{inner}</div>'
    st=m.group(2) if 'position: relative' in m.group(2) else m.group(2)+'; position: relative'
    return m.group(1)+st+m.group(3)+b+m.group(4)+m.group(5)+m.group(6)+' | '
i=p.index('class="mk-all"')
p=p[:i]+re.sub(r'(<div style="[^"]*"><div style=")([^"]*)(">)(.*?)(</div><div style="[^"]*">)([^<|]+?) \| ',badge,p[i:],flags=re.S)
p=p[:i]+re.sub(r'(<div style="[^"]*">)([^<|]+)</div>(<div style="[^"]*">[^<]*</div>)(?=</div>)',para,p[i:])
page('projects.html','פרויקטים',p)
# אודות: דני, קריירה, תחומים, לקוחות
a=sec('about').replace(' id="about"','')
a=re.sub(r'<a href="about.html"[^>]*>עוד עלינו</a>','',a).replace('<h2','<h1',1).replace('</h2>','</h1>',1)
rows=[('2021 – היום','מנהל כללי, מוקוסאי הנדסה'),
('2017 – 2021','נתיבי ישראל: סגן מנהל אגף הנדסה, ואחר כך מנהל אגף תכנון הנדסי בחטיבת תשתיות רכבת. ניהל במקביל תכנון של יותר מ-150 פרויקטים.'),
('2011 – 2017','גרונר ד.א.ל מהנדסים: מתכנן מוביל בכביש 6 קטע 3, כביש 41, תת"ל 39 (כביש 2), המסילה לנמל הדרום, כביש 71 ומסילת עכו – כרמיאל.'),
('2007 – 2012','תואר שני בהנדסה אזרחית, האוניברסיטה הטכנית בקושיצה, סלובקיה.')]
li=''.join(f'<li style="display: grid; grid-template-columns: 160px 1fr; gap: 24px; padding: 20px 0; border-top: 1px solid var(--line)"><span style="color: var(--muted)">{w}</span><span style="color: var(--text); font-size: 18px; line-height: 1.6">{t}</span></li>' for w,t in rows)
career=f'<section style="background: var(--band)"><div style="{WRAP}"><h2 style="margin: 0 0 24px; font-size: 32px; color: var(--ink); font-weight: 800">דרך מקצועית</h2><ul class="mk-career" style="list-style: none; margin: 0; padding: 0">{li}</ul></div></section>'
team=f'<section><div style="{WRAP}"><h2 style="margin: 0 0 32px; font-size: 32px; color: var(--ink); font-weight: 800">הצוות</h2><div class="mk-member" style="display: flex; gap: 32px; align-items: center; max-width: 820px"><img src="assets/img/guy.jpg" alt="גיא ארגס" style="width: 160px; height: 160px; border-radius: 50%; object-fit: cover; flex: none"><div><div style="font-size: 22px; font-weight: 700; color: var(--ink)">גיא ארגס</div><div style="color: var(--link); margin: 4px 0 12px">יועץ טכנולוגיה</div><p style="margin: 0; color: var(--text); font-size: 17px; line-height: 1.7">מוביל את הכלים הטכנולוגיים של המשרד. מגיע מעולם התוכנה, עם יותר מ-15 שנות ניסיון בפיתוח וניהול באנבידיה, מלאנוקס ונקסט סיליקון. בוגר הנדסת חשמל בטכניון.</p></div></div></div></section>'
svc=sec('services').replace(' id="services"','')
cl=sec('clients').replace(' id="clients"','')
vision=f'<section><div style="{WRAP}"><div style="border-inline-start: 4px solid #F2B33D; padding-inline-start: 28px; max-width: 900px"><h2 style="margin: 0 0 16px; font-size: 32px; color: var(--ink); font-weight: 800">החזון שלנו</h2><p style="margin: 0; font-size: 26px; line-height: 1.6; color: var(--text); font-weight: 300">לתת מענה הנדסי רב-תחומי, איכותי, יצירתי, מדויק וכלכלי, ולטפח דור צעיר של מהנדסים.</p></div></div></section>'
story=f'<section><div style="{WRAP}"><h2 style="margin: 0 0 16px; font-size: 32px; color: var(--ink); font-weight: 800">הסיפור שלנו</h2><p style="margin: 0 0 32px; max-width: 820px; color: var(--text); font-size: 18px; line-height: 1.8">דני מוקוסאי הקים את החברה אחרי שנים של ניסיון בצד הלקוח, כדי לתת מענה הנדסי רב-תחומי באיכות גבוהה: יצירתי ומדויק, לצד טיפוח דור צעיר של מהנדסים.</p><dl class="mk-facts" style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px 48px; margin: 0; max-width: 1000px">'+''.join(f'<div><dt style="color: var(--muted); font-size: 14px; margin-bottom: 4px">{k}</dt><dd style="margin: 0; color: var(--text); font-size: 17px; line-height: 1.6">{v}</dd></div>' for k,v in (('צוות','דני מוקוסאי וגיא ארגס, ושותפים לדרך לפי צורך הפרויקט.'),('אזורי עבודה','כל הארץ.'),('לקוחות','גופי תשתית ומשרדי ממשלה, רשויות מקומיות, יזמים, קבלנים ואדריכלים.'),('הסמכות','מהנדס רשום בתחום התחבורה ובעל תעודת מומחה ממשרד התחבורה.'),('איגודים','חבר באיגוד המהנדסים והאדריכלים העצמאים בישראל.')))+'</dl></div></section>'
page('about.html','מי אנחנו',a+vision+story+career+team)

# נגישות ופרטיות
def prose(h1,note,parts):
    out=f'<section><div class="mk-prose" style="max-width: 820px; margin: 0 auto; padding: 72px 48px"><h1 style="{H1}">{h1}</h1><p style="color: var(--muted); font-size: 15px; margin: 12px 0 32px">{note}</p>'
    for kind,txt in parts:
        if kind=='h': out+=f'<h2 style="margin: 36px 0 12px; font-size: 24px; color: var(--ink); font-weight: 700">{txt}</h2>'
        elif kind=='p': out+=f'<p style="margin: 0 0 12px; color: var(--text); font-size: 17px; line-height: 1.8">{txt}</p>'
        else: out+='<ul style="margin: 0; padding-inline-start: 22px; color: var(--text); font-size: 17px; line-height: 1.9">'+''.join(f'<li>{x}</li>' for x in txt)+'</ul>'
    return out+'</div></section>'
page('accessibility.html','הצהרת נגישות',prose('הצהרת נגישות','עודכן: דצמבר 2026.',[
('p','מוקוסאי הנדסה פועלת להנגיש את האתר לכלל המשתמשים, לפי תקנות שוויון זכויות לאנשים עם מוגבלות (התאמות נגישות לשירות), התשע״ג-2013, ותקן ישראלי 5568 ברמה AA.'),
('h','מה נעשה באתר'),
('l',['האתר זמין בעברית ובאנגלית, עם מבנה כותרות תקין.','אפשר לנווט בכל האתר במקלדת, ורכיב שנבחר מסומן במסגרת.','לכל התמונות יש טקסט חלופי.','האתר מותאם לטלפון ולמסכים קטנים.','יש מצב כהה, לנוחות הקריאה.','התנועה באתר מושבתת למי שביקש להפחית תנועה בהגדרות המכשיר.']),
('h','נתקלתם בבעיה?'),
('p','רכז הנגישות: דני מוקוסאי. טלפון <a href="tel:+972524777421" dir="ltr">052-4777421</a>, מייל <a href="mailto:danny@muk-eng.co.il">danny@muk-eng.co.il</a>.')]))
page('privacy.html','מדיניות פרטיות',prose('מדיניות פרטיות','עודכן: דצמבר 2026.',[
('h','איזה מידע נאסף'),('p','האתר אוסף רק את מה שממלאים בטופס צור קשר: שם, ארגון, מייל, טלפון ותוכן הפנייה. אין באתר הרשמה.'),('h','למה ולאן'),('p','הפרטים משמשים רק למענה לפנייה. הם נשלחים במייל למוקוסאי הנדסה דרך שירות של Google, ולא מועברים לאף גורם אחר.'),
('h','מה נשמר במכשיר שלכם'),('p','האתר זוכר אם בחרתם מצב כהה. הבחירה נשמרת רק בדפדפן שלכם ולא נשלחת אלינו.'),
('h','עוגיות'),('p','האתר אינו משתמש בעוגיות מעקב או בכלי סטטיסטיקה.'),
('h','שירותים חיצוניים'),('p','הגופנים נטענים מ-Google Fonts, וחלק מהתמונות מ-Unsplash. השירותים האלה מקבלים את כתובת ה-IP של הדפדפן כדי לשלוח את הקבצים.'),
('h','פנייה'),('p','לשאלות על פרטיות: <a href="mailto:danny@muk-eng.co.il">danny@muk-eng.co.il</a>.')]))
print('pages')
