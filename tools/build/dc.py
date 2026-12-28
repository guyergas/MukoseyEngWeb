import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from paths import ROOT,OUT,SITE_URL
import sys
MARK="/_blob/6d832b2c93392bebd20a65438d3f043d"; WORD="/_blob/06551277aecb785f45ce5826d72d6b43"
MARKW="/_blob/9d3ae0b9f85472c33319100274e6cab0"; WORDW="/_blob/a173c2e899a7af6534814d5d7b0868aa"; DANNY="/_blob/bf1b0c4ffff66e72a5229559361f396d"
SV=[("דוחות ונספחי תנועה",'<path d="M12 4h18l8 8v32H12z"/><path d="M30 4v8h8M18 34v-6M24 34V22M30 34v-9"/>'),
("כבישים וצמתים",'<path d="M16 44 22 4M32 44 26 4"/><path d="M24 40v-4M24 30v-4M24 20v-4M24 10V8"/>'),
("מסילות ורכבת קלה",'<path d="M14 44 20 4M34 44 28 4"/><path d="M12 38h24M14 30h20M16 22h16M17 14h14"/>'),
("הסדרי תנועה זמניים",'<path d="M20 8h8l8 32H12z"/><path d="M17 22h14M14 32h20M8 40h32"/>'),
("ניהול תכנון",'<rect x="6" y="8" width="36" height="32"/><path d="M6 18h36M16 8v32M22 26h14M22 32h10"/>'),
("ניקוז",'<path d="M24 6c6 9 10 15 10 21a10 10 0 0 1-20 0c0-6 4-12 10-21z"/><path d="M4 42h40"/>')]
# אינסטגרם: להכניס קישור כשיתקבל מדני; ריק = האייקון לא מוצג
INSTAGRAM=""
INSTA=(f'<a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="אינסטגרם של מוקוסאי הנדסה" style="color: inherit; display: inline-flex"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4.5"/><circle cx="17.6" cy="6.4" r="1" fill="currentColor" stroke="none"/></svg></a>' if INSTAGRAM else '')
# שנת הפרויקט (שאלון התוכן, דני 16.12.2026)
YEARS={'שכונת האתרוג, בית דגן':'2025 – היום','19 עמדות טעינה חשמלית':'2025 – היום','כביש 60 מקטע ב, עופרה – שער בנימין':'2026 – היום','נת״צ ברחוב בן גוריון, אשקלון':'2024 – היום','מחלף 57/2, נתניה':'2023','מפגש דרכים 90 ו-1':'2025','דרך 505':'2026','חניונים והתחדשות עירונית, חיפה':'2026','מעגל תנועה בכביש 4311':'2023','תכנית אסטרטגית לדרכים 2050':'2022'}
def yr(n): return f'<span class="mk-yr"> | {YEARS[n]}</span>' if n in YEARS else ''
def page(T):
    t=T
    sv=t.get("services",SV)
    icons="".join(f'<div style="{t["tile"]}"><svg viewBox="0 0 48 48" width="44" height="44" fill="none" stroke="{t["icon"]}" stroke-width="{t["sw"]}" aria-hidden="true">{p}</svg><div style="{t["tilet"]}">{n}</div></div>' for n,p in sv)
    pj=t.get("projects",[(f"שם הפרויקט {i}","לקוח | שלב תכנון","") for i in (1,2,3)])
    def pimg(p):
        if len(p)>3 and p[3]:
            return f'<div style="{t["projimg"]}; padding: 0; aspect-ratio: 16 / 10; position: relative; overflow: hidden"><img src="{p[3]}" alt="" aria-hidden="true" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; filter: blur(18px) brightness(.9); transform: scale(1.2)"><img src="{p[3]}" alt="{p[0]}" style="position: relative; width: 100%; height: 100%; object-fit: contain; display: block"></div>'
        return f'<div style="{t["projimg"]}; aspect-ratio: 16 / 10; position: relative; justify-content: center; align-items: center"><img src="assets/img/mark-white.svg" alt="" aria-hidden="true" style="height: 34%; opacity: .22"></div>'
    projs="".join(f'<div style="display: flex; flex-direction: column; gap: 14px">{pimg(p)}<div style="font-size: 14px; color: {t["muted"]}">{p[1]}{yr(p[0])}</div><div style="{t["projt"]}">{p[0]}</div><div style="color: {t["muted"]}; font-size: 16px; margin-top: -8px">{p[2]}</div></div>' for p in pj)
    cl=t.get("clients")
    if cl:
        logos="".join(f'<div style="height: 84px; padding: 14px 22px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; {t["logo"]}">{(f'<img src="{src}" alt="{alt}" style="width: 100%; height: 100%; object-fit: contain">' if src else f'<span class="mk-cltext">{alt}</span>')}</div>' for src,alt in cl)
    else:
        logos="".join(f'<div style="height: 88px; display: flex; align-items: center; justify-content: center; {t["logo"]}">לוגו לקוח</div>' for _ in range(6))
    return f'''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta http-equiv="Cache-Control" content="no-cache">
<title>{t["title"]}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="{t["font"]}" rel="stylesheet">
<style>
body{{margin:0}}
a{{color:{t["link"]}}}a:hover{{color:{t["linkh"]}}}
</style>
</helmet>
<div dir="rtl" style="font-family: {t["body"]}; color: {t["ink"]}; background: {t["bg"]}; font-size: 17px; line-height: 1.65; font-weight: {t["bw"]}">
<header style="{t["header"]}">
<div style="max-width: 1280px; margin: 0 auto; padding: 22px 48px; display: flex; align-items: center; justify-content: space-between; gap: 24px; flex-wrap: wrap">
<a href="#" style="display: flex; align-items: center; gap: 14px; text-decoration: none"><img src="{t["mark"]}" alt="" style="height: 40px"><img src="{t["word"]}" alt="מוקוסאי הנדסה" style="height: 19px"></a>
<nav style="display: flex; gap: 32px; align-items: center; font-size: 16px; flex-wrap: wrap">
<a href="#" style="{t["nav"]}">תחומים</a><a href="#" style="{t["nav"]}">פרויקטים</a><a href="#" style="{t["nav"]}">מי אנחנו</a><a href="#" style="{t["nav"]}">לקוחות</a>
</nav>
</div>
</header>
{t["hero"]}
<section style="{t["svcsec"]}">
<div style="max-width: 1280px; margin: 0 auto; padding: 96px 48px">
<h2 style="{t["h2"]}">{t["svch"]}</h2>
<div class="mk-svc" style="display: grid; grid-template-columns: repeat({len(sv) if len(sv)<=6 else (4 if len(sv)%4==0 else 3)}, minmax(0, 1fr)); gap: {t["gap"]}; margin-top: 48px">{icons}</div>
</div>
</section>
<section style="max-width: 1280px; margin: 0 auto; padding: 32px 48px 96px">
<div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 24px; flex-wrap: wrap"><h2 style="{t["h2"]}">פרויקטים נבחרים</h2><a href="#" style="{t["more"]}">לכל הפרויקטים</a></div>
<div class="mk-projects" style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 32px; margin-top: 40px">{projs}</div>
</section>
{t["stats"]}
<section style="max-width: 1280px; margin: 0 auto; padding: 96px 48px; display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: 24px; align-items: center">
<img src="{DANNY}" alt="דני מוקוסאי" style="grid-column: span 4; width: 100%; aspect-ratio: 1 / 1; object-fit: cover; {t["portrait"]}">
<div style="grid-column: 6 / span 7">
<div style="{t["kicker"]}">מי אנחנו</div>
<h2 style="{t["h2"]}">דני מוקוסאי, מנהל כללי</h2>
<p style="margin: 20px 0 0; font-size: 19px; max-width: 32em">{t.get("danny","")}</p>
<a href="#" style="{t["more"]}; display: inline-block; margin-top: 20px">עוד עלינו</a>
</div>
</section>
<section style="{t["clientsec"]}">
<div style="max-width: 1280px; margin: 0 auto; padding: 72px 48px">
<h2 style="{t["h2"]}; font-size: 28px">לקוחות</h2>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; margin-top: 32px">{logos}</div>
</div>
</section>
{t["cta"]}
<footer style="{t["footer"]}">
<div style="max-width: 1280px; margin: 0 auto; padding: 56px 48px 28px; display: flex; justify-content: space-between; gap: 32px; flex-wrap: wrap">
<div><img src="{t.get("markf",MARKW)}" alt="" style="height: 44px"><img src="{WORDW}" alt="מוקוסאי הנדסה" style="height: 18px; margin-top: 12px; display: block"></div>
<div style="display: flex; gap: 48px; flex-wrap: wrap"><div><a href="tel:+972524777421" dir="ltr" style="color: inherit; text-decoration: none">052-4777421</a><br><a href="mailto:danny@muk-eng.co.il" style="color: inherit; text-decoration: none">danny@muk-eng.co.il</a><br>רמות מנשה<div class="mk-social" style="display: flex; gap: 12px; margin-top: 14px"><a href="https://www.linkedin.com/in/danny-mukosey-88a9105b" target="_blank" rel="noopener" aria-label="לינקדאין של דני מוקוסאי" style="color: inherit; display: inline-flex"><svg viewBox="0 0 24 24" width="26" height="26" fill="currentColor" aria-hidden="true"><path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.34V9h3.42v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/></svg></a>{INSTA}</div></div><div>הצהרת נגישות<br>מדיניות פרטיות</div></div>
</div>
<div style="max-width: 1280px; margin: 0 auto; padding: 16px 48px 28px; font-size: 13px; opacity: .75">© מוקוסאי הנדסה בע"מ</div>
</footer>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":2900}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
