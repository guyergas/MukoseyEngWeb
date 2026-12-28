import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from paths import ROOT,OUT,SITE_URL
# בונה דף אחד (index.html) מכיוון א, עם צבעים במשתנים ומצב כהה
import re
R=ROOT
s=open(OUT+'design-a.html',encoding='utf-8').read()
s=re.sub(r'<body style="margin:0"><div style="background:#EEF1F6.*?</div>','<body style="margin:0">',s,count=1,flags=re.S)
BG={'#FFFFFF':'--bg','#DDE3EC':'--ph','#C9D3E1':'--ph2','#EEF1F6':'--band','#1C2B47':'--foot','#2D4470':'--cta'}
FG={'#1C2B47':'--ink','#1F2329':'--text','#2D4470':'--link','#5B6472':'--muted'}
BD={'#E1E6EE':'--line','#DCE2EB':'--line','#C9D3E1':'--line2'}
def fix(style):
    amber='background: #F2B33D' in style
    def rep(m):
        prop,val=m.group(1),m.group(2)
        def sub(mp): return re.sub(r'#[0-9A-Fa-f]{6}',lambda c: f'var({mp[c.group(0).upper()]})' if c.group(0).upper() in mp else c.group(0),val)
        if prop.startswith('background'): val=sub(BG)
        elif prop=='color' and not amber: val=sub(FG)
        elif prop.startswith('border') or prop.startswith('outline'): val=sub(BD)
        return f'{prop}: {val}'
    return re.sub(r'([a-z-]+)\s*:\s*([^;]+)',rep,style)
s=re.sub(r'style="([^"]*)"',lambda m:'style="'+fix(m.group(1))+'"',s)
s=s.replace('stroke="#2D4470"','stroke="currentColor" style="color:var(--link)"')
# לוגו: גרסה לבנה במצב כהה
s=s.replace('<img src="assets/img/mark.svg" alt="" style="height: 40px">','<img class="mk-l" src="assets/img/mark.svg" alt="" style="height: 40px"><img class="mk-d" src="assets/img/mark-white.svg" alt="" style="height: 40px">')
s=s.replace('<img src="assets/img/wordmark.png" alt="מוקוסאי הנדסה" style="height: 19px">','<img class="mk-l" src="assets/img/wordmark.png" alt="מוקוסאי הנדסה" style="height: 19px"><img class="mk-d" src="assets/img/wordmark-white.png" alt="מוקוסאי הנדסה" style="height: 19px">')
# פתיחה: צילום רחפן בבהיר, צילום לילה בכהה
night='https://images.unsplash.com/photo-1647962924881-88c4029bbb9d?fm=jpg&amp;q=70&amp;w=2000&amp;auto=format&amp;fit=crop'
s=s.replace('<img class="mk-hero-img" src=','<img class="mk-hero-img mk-l" src=',1)
i=s.index('mk-hero-img mk-l'); j=s.index('>',i)+1
s=s[:j]+f'<img class="mk-hero-img mk-d" src="{night}" alt="" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; z-index: 0">'+s[j:]
s=s.replace('background: rgba(28,43,71,.25)','background:var(--tint)')
s=re.sub(r'<div style="position: absolute; top: 24px; left: 48px; font-size: 12px; color: #FFFFFF; z-index: 2">תמונת דוגמה \(Unsplash\)</div>','',s,count=1)
# כפתור מצב כהה
btn='<button class="mk-theme" type="button" aria-label="מצב כהה" title="מצב כהה / בהיר"><svg class="mk-moon" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z"/></svg><svg class="mk-sun" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.4 1.4M17.6 17.6 19 19M5 19l1.4-1.4M17.6 6.4 19 5"/></svg></button>'
k=s.index('לקוחות</a>')+len('לקוחות</a>'); s=s[:k]+btn+s[k:]
css='''<script>try{if(localStorage.getItem('mk-theme')==='dark')document.documentElement.dataset.theme='dark'}catch(e){}</script>
<style>
:root{--bg:#FFFFFF;--ph:#DDE3EC;--ph2:#C9D3E1;--band:#EEF1F6;--foot:#1C2B47;--cta:#2D4470;--ink:#1C2B47;--text:#1F2329;--link:#2D4470;--muted:#5B6472;--line:#E1E6EE;--line2:#C9D3E1;--tint:rgba(28,43,71,.06);--btn:#FFFFFF;--shadow:rgba(28,43,71,.12)}
[data-theme=dark]{--bg:#16233B;--ph:#22345A;--ph2:#22345A;--band:#1C2B47;--foot:#0F1A2E;--cta:#22345A;--ink:#FFFFFF;--text:#E6EBF2;--link:#9FB6E0;--muted:#A9B6CB;--line:rgba(255,255,255,.12);--line2:rgba(255,255,255,.22);--tint:rgba(15,26,46,.55);--btn:#22345A;--shadow:rgba(0,0,0,.4)}
html{overscroll-behavior-y:none;background:linear-gradient(var(--bg) 50%,var(--foot) 50%)}body{background:var(--bg);color:var(--text);transition:background .3s,color .3s;overscroll-behavior-y:none}
.mk-d{display:none}[data-theme=dark] .mk-d{display:inline}[data-theme=dark] .mk-l{display:none}
[data-theme=dark] img.mk-hero-img.mk-d{display:block}div.mk-l{display:block}[data-theme=dark] div.mk-l{display:none}
.mk-theme{background:none;border:1px solid var(--line2);color:var(--ink);width:40px;height:40px;border-radius:50%;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;transition:border-color .2s,color .2s}
.mk-theme:hover{border-color:#F2B33D;color:#F2B33D}
.mk-sun{display:none}[data-theme=dark] .mk-sun{display:block}[data-theme=dark] .mk-moon{display:none}
.mk-arrow{background:var(--btn)!important;border-color:var(--line2)!important;color:var(--ink)!important}
.mk-arrow:hover{background:#F2B33D!important;border-color:#F2B33D!important;color:#1C2B47!important}
.mk-dots i{background:var(--line2)!important}.mk-dots i.on{background:#F2B33D!important}
.mk-scrolled{box-shadow:0 6px 24px var(--shadow)!important}
.mk-slide>div{background:#FFFFFF!important}
[data-theme=dark] section{transition:background .3s}
@media (max-width:900px){section[style*="height: 640px"]{background:linear-gradient(var(--ph2) 0 280px,var(--bg) 280px)!important}}
</style>'''
s=s.replace('</head>',css+'\n</head>',1)
s=s.replace('<script src="assets/js/motion.js','<script>document.addEventListener("DOMContentLoaded",function(){var b=document.querySelector(".mk-theme");if(b)b.onclick=function(){var d=document.documentElement,on=d.dataset.theme!=="dark";if(on)d.dataset.theme="dark";else delete d.dataset.theme;try{localStorage.setItem("mk-theme",on?"dark":"light")}catch(e){}}})</script>\n<script src="assets/js/motion.js',1)
s=re.sub(r'<title>.*?</title>','<title>מוקוסאי הנדסה | תכנון תחבורה, דרכים ומסילות</title>',s,count=1)
open(R+'index.html','w',encoding='utf-8').write(s)
red=lambda u:f'<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url={u}"><script>{"try{localStorage.setItem(\'mk-theme\',\'dark\')}catch(e){}" if "dark" in u else ""}location.replace("{u.split("#")[0]}")</script><a href="{u}">מוקוסאי הנדסה</a>'
print('unified')
# קישורי ניווט: עוגנים לקטעים בדף
s=open(R+'index.html',encoding='utf-8').read()
def anchor(text,id_):
    global s
    i=s.index(text); a=s.rindex('<section',0,i)
    s=s[:a]+f'<section id="{id_}"'+s[a+len('<section'):]
anchor('תחומי <span','services'); anchor('פרויקטים נבחרים','projects'); anchor('danny.jpg','about'); anchor('src="assets/img/clients/','clients'); anchor('יש לכם פרויקט','contact')
for t,h in (('מי אנחנו','about'),('תחומים','services'),('פרויקטים','projects'),('לקוחות','clients'),('לכל הפרויקטים','projects'),('עוד עלינו','about'),('צרו קשר','contact')):
    s=re.sub(r'<a href="#"( [^>]*)?>'+t+'</a>',lambda m:f'<a href="#{h}"{m.group(1) or ""}>{t}</a>',s)
s=s.replace('<a href="#"','<a href="./"',1)
s=s.replace('<br>מחוז חיפה','',1)
s=s.replace('הצהרת נגישות<br>מדיניות פרטיות','<a href="accessibility.html">הצהרת נגישות</a><br><a href="privacy.html">מדיניות פרטיות</a>',1)
s=s.replace('</style>','footer a[href$=".html"]{color:inherit;text-decoration:none}footer a[href$=".html"]:hover{color:#F2B33D}@media (max-width:700px){.mk-slider{gap:0}.mk-arrow{display:none!important}.mk-page{padding:0 2px}.mk-slide{padding:0 4px}.mk-slide>div{height:64px!important;padding:8px 10px!important}}:focus-visible{outline:2px solid #F2B33D;outline-offset:3px}\n</style>',1)
s=s.replace('</style>','html{scroll-behavior:smooth}section[id]{scroll-margin-top:80px}@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}\n</style>',1)
open(R+'index.html','w',encoding='utf-8').write(s)
print('anchors')
# חזון בדף הבית, לפני "מי אנחנו"
s=open(R+'index.html',encoding='utf-8').read()
V='<section class="mk-vision" style="background: var(--band)"><div style="max-width: 1280px; margin: 0 auto; padding: 64px 48px"><div style="border-inline-start: 4px solid #F2B33D; padding-inline-start: 28px; max-width: 900px"><h2 style="margin: 0 0 16px; font-size: 32px; color: var(--ink); font-weight: 800">החזון שלנו</h2><p style="margin: 0; font-size: 26px; line-height: 1.6; color: var(--text); font-weight: 300">לתת מענה הנדסי רב-תחומי, איכותי, יצירתי, מדויק וכלכלי, ולטפח דור צעיר של מהנדסים.</p></div></div></section>'
s=s.replace('<section id="about"',V+'<section id="about"',1)
open(R+'index.html','w',encoding='utf-8').write(s)
# טופס צור קשר (שולח דרך Google Apps Script בחשבון של דני; ראו tools/CONTACT-FORM.md)
FORM_ENDPOINT=''   # כתובת /exec של אפליקציית האינטרנט
s=open(R+'index.html',encoding='utf-8').read()
F=lambda n,l,t='text',req=False,ac='':f'<label class="mk-f"><span>{l}{" *" if req else ""}</span><input name="{n}" type="{t}"{" required" if req else ""}{f" autocomplete={chr(34)}{ac}{chr(34)}" if ac else ""}></label>'
form=(f'<form class="mk-form" data-endpoint="{FORM_ENDPOINT}" novalidate>'
 +'<div class="mk-row">'+F('name','שם',req=True,ac='name')+F('org','ארגון',ac='organization')+'</div>'
 +'<div class="mk-row">'+F('email','מייל','email',True,'email')+F('phone','טלפון','tel',ac='tel')+'</div>'
 +'<label class="mk-f"><span>במה נוכל לעזור? *</span><textarea name="message" rows="4" required></textarea></label>'
 +'<input class="mk-hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'
 +'<div class="mk-send"><button type="submit">שליחה</button><p class="mk-status" role="status" aria-live="polite"></p></div></form>')
s=re.sub(r'<a href="#contact"[^>]*>צרו קשר</a>',form,s,count=1)
s=s.replace('</style>','''.mk-form{flex:1 1 480px;max-width:620px;display:grid;gap:14px}.mk-row{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.mk-f{display:grid;gap:6px;color:#FFFFFF;font-size:14px}.mk-f input,.mk-f textarea{font:inherit;font-size:16px;padding:12px 14px;border:1px solid rgba(255,255,255,.35);background:rgba(255,255,255,.08);color:#FFFFFF;border-radius:6px;resize:vertical}
.mk-f input:focus,.mk-f textarea:focus{outline:2px solid #F2B33D;outline-offset:1px;border-color:#F2B33D}.mk-f [aria-invalid=true]{border-color:#FFB4A8}
.mk-hp{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);clip-path:inset(50%);opacity:0;pointer-events:none}
.mk-send{display:flex;align-items:center;gap:16px;flex-wrap:wrap}.mk-send button{background:#F2B33D;color:#1C2B47;border:0;padding:14px 38px;font:inherit;font-weight:700;font-size:16px;cursor:pointer;border-radius:4px}.mk-send button:disabled{opacity:.6;cursor:wait}
.mk-status{margin:0;color:#FFFFFF;font-size:15px}
@media (max-width:700px){.mk-row{grid-template-columns:1fr}#contact h2{font-size:32px!important}}
</style>''',1)
s=s.replace('<script src="assets/js/motion.js','<script src="assets/js/form.js" defer></script>\n<script src="assets/js/motion.js',1)
open(R+'index.html','w',encoding='utf-8').write(s)
# עדכונים משאלון דני (08.12.2026): נתון 22 פרויקטים, "למה מוקוסאי"
s=open(R+'index.html',encoding='utf-8').read()
STAT='<div><div style="font-size: 56px; font-weight: 800; color: var(--ink); line-height: 1">{n}</div><div style="color: var(--muted); margin-top: 8px">{t}</div></div>'
i=s.index('<span dir="ltr">150+</span>'); a=s.rindex('<section',0,i)
g=s.index('grid-template-columns: repeat(3, minmax(0, 1fr))',a)
s=s[:g]+'grid-template-columns: repeat(4, minmax(0, 1fr))'+s[g+len('grid-template-columns: repeat(3, minmax(0, 1fr))'):]
s=s.replace('פרויקטים בניהול תכנון מקביל בנתיבי ישראל','ניסיון בתכנון, ייעוץ וליווי פרויקטלי',1)
k=s.index('</div></div></div></section>',s.index('הקמת מוקוסאי הנדסה'))+len('</div></div>')
s=s[:k]+'\n'+STAT.format(n='22',t='פרויקטים')+s[k:]
WHY=[('ניסיון בצד הלקוח','כחמש שנים בניהול תכנון בנתיבי ישראל. מכירים את דרישות הלקוח מבפנים.'),
('מענה רב-תחומי במקום אחד','תנועה, גיאומטריה, תאום תשתיות וניקוז, בצוות אחד.'),
('כבישים ומסילות','ניסיון בתכנון דרכים ומסילות, במיוחד בתוכניות תשתית לאומית.'),
('מהנדס מומחה מוסמך','תעודת מומחה ממשרד התחבורה. המומחה עובד בעצמו על כל פרויקט.'),
('חוזק בתחום העירוני','תכנון בשכונות חדשות, בהתחדשות עירונית ובתחבורה ציבורית בעיר.')]
cards=''.join(f'<div class="mk-why" style="border-top: 3px solid #F2B33D; padding-top: 18px"><h3 style="margin: 0 0 8px; font-size: 20px; color: var(--ink); font-weight: 700">{h}</h3><p style="margin: 0; color: var(--text); font-size: 16px; line-height: 1.7">{p}</p></div>' for h,p in WHY)
W=f'<section class="mk-whysec"><div style="max-width: 1280px; margin: 0 auto; padding: 80px 48px"><h2 style="margin: 0 0 40px; font-size: 40px; color: var(--ink); font-weight: 800">למה מוקוסאי</h2><div class="mk-whygrid" style="display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 32px">{cards}</div></div></section>'
s=s.replace('<section id="about"',W+'<section id="about"',1)
s=s.replace('</style>','@media (max-width:1000px){.mk-whygrid{grid-template-columns:repeat(2,minmax(0,1fr))!important}}@media (max-width:700px){.mk-whygrid{grid-template-columns:1fr!important}section [style*="repeat(4, minmax(0, 1fr))"]{grid-template-columns:repeat(2,minmax(0,1fr))!important}}\n</style>',1)
open(R+'index.html','w',encoding='utf-8').write(s)

# שירותים נוספים (שאלון דני) + עיצוב לקוחות בלי לוגו
s=open(R+'index.html',encoding='utf-8').read()
i=s.index('<section id="services"'); j=s.index('</section>',i)
k=s.rindex('</div>',i,j)
s=s[:k]+'<p class="mk-more" style="margin: 32px 0 0; color: var(--muted); font-size: 16px; line-height: 1.7">שירותים נוספים: ניתוח תשומות ותעריפים; ניהול וליווי מסמכי מדיניות; בדיקות היתכנות הנדסיות; הסדרי תנועה סופיים וזמניים; גיאומטריה של דרכים ומסילות; ניתוח רמות שירות ודוחות תנועה; ליווי ועדות תמרור ורשויות; וניתוח סטטוטורי תחבורתי.</p>'+s[k:]
s=s.replace('</style>','@media (max-width:900px){section div.mk-svc.mk-svc{grid-template-columns:repeat(2,minmax(0,1fr))!important}}.mk-cltext{font-size:15px;font-weight:700;color:#1C2B47;text-align:center;line-height:1.3}\n</style>',1)
open(R+'index.html','w',encoding='utf-8').write(s)
