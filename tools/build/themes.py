import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from paths import ROOT,OUT,SITE_URL
import sys
from dc import *
P=OUT
# ---------- A
A=dict(title="כיוון א – הנדסי נקי",font="https://fonts.googleapis.com/css2?family=Heebo:wght@300;400;700;800&display=swap",
body="Heebo, Arial, sans-serif",ink="#1F2329",bg="#FFFFFF",bw="300",link="#2D4470",linkh="#1C2B47",muted="#5B6472",
header="background: #FFFFFF; border-bottom: 1px solid #E1E6EE",mark=MARK,word=WORD,
nav="color: #1F2329; text-decoration: none; font-weight: 400",navcta="background: #2D4470; color: #FFFFFF; text-decoration: none; padding: 10px 24px; font-weight: 400",
hero='''<section style="position: relative; height: 640px; background: #C9D3E1">
<img class="mk-hero-img" src="assets/img/hero-interchange.webp" alt="" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 80%; z-index: 0"><div class="mk-hero-img" style="position: absolute; inset: 0; background: rgba(28,43,71,.25); z-index: 0"></div><div style="position: absolute; top: 24px; left: 48px; font-size: 12px; color: #FFFFFF; z-index: 2">תמונת דוגמה (Unsplash)</div>
<div style="position: absolute; bottom: -1px; right: 0; width: 58%; background: #FFFFFF; padding: 56px 48px 48px 64px; box-sizing: border-box">
<h1 style="margin: 0; font-size: 72px; line-height: 1; letter-spacing: -0.02em; color: #1C2B47; font-weight: 800">תכנון תחבורה <span style="font-weight: 300">שמבין את הלקוח</span></h1>

</div></section>''',
svcsec="background: #FFFFFF",svch='תחומי <span style="font-weight: 300">פעילות</span>',
h2="margin: 0; font-size: 44px; line-height: 1.1; color: #1C2B47; font-weight: 800",gap="20px",
tile="border: 1px solid #DCE2EB; border-radius: 22px; padding: 28px 18px; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 16px",icon="#2D4470",sw="1.2",
tilet="font-size: 17px; font-weight: 700; color: #1C2B47; line-height: 1.3",
projimg="aspect-ratio: 4 / 3; background: #DDE3EC; display: flex; align-items: flex-end; padding: 14px; box-sizing: border-box; font-size: 13px; color: #5B6472",
projt="font-size: 22px; font-weight: 700; color: #1C2B47; margin-top: -8px",
more="color: #1C2B47; font-weight: 400; text-decoration: underline; text-decoration-color: #F2B33D; text-underline-offset: 6px; text-decoration-thickness: 2px",
stats='''<section style="background: #EEF1F6"><div style="max-width: 1280px; margin: 0 auto; padding: 64px 48px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px">
<div><div style="font-size: 56px; font-weight: 800; color: #1C2B47; line-height: 1">15</div><div style="color: #5B6472; margin-top: 8px">שנות ניסיון בתכנון דרכים ומסילות</div></div>
<div><div style="font-size: 56px; font-weight: 800; color: #1C2B47; line-height: 1">~5</div><div style="color: #5B6472; margin-top: 8px">שנים בניהול תכנון הנדסי בנתיבי ישראל</div></div>
<div><div style="font-size: 56px; font-weight: 800; color: #1C2B47; line-height: 1">2021</div><div style="color: #5B6472; margin-top: 8px">הקמת מוקוסאי הנדסה</div></div></div></section>''',
portrait="border-radius: 50%",kicker="font-size: 15px; color: #2D4470; font-weight: 700; margin-bottom: 8px",
clientsec="border-top: 1px solid #E1E6EE",logo="background: #FFFFFF; border: 1px solid #E1E6EE; border-radius: 22px; color: #5B6472; font-size: 13px",
cta='''<section style="background: #2D4470"><div style="max-width: 1280px; margin: 0 auto; padding: 72px 48px; display: flex; justify-content: space-between; align-items: center; gap: 24px; flex-wrap: wrap">
<h2 style="margin: 0; font-size: 44px; color: #FFFFFF; font-weight: 800">יש לכם פרויקט? <span style="font-weight: 300">בואו נדבר.</span></h2>
<a href="#" style="background: #F2B33D; color: #1C2B47; text-decoration: none; padding: 16px 38px; font-weight: 700">צרו קשר</a></div></section>''',
footer="background: #1C2B47; color: #C9D1DE; font-size: 15px")
A.update(mark="assets/img/mark.svg",markf="assets/img/mark-white.svg",danny="מהנדס אזרחי רשום בתחום התחבורה, בעל תעודת מומחה ממשרד התחבורה ותואר שני בהצטיינות מהאוניברסיטה הטכנית בקושיצה. בנתיבי ישראל שימש סגן מנהל אגף הנדסה ומנהל אגף תכנון הנדסי בחטיבת תשתיות רכבת, וניהל במקביל תכנון של יותר מ-150 פרויקטים. לפני כן הוביל צוות תכנון בגרונר ד.א.ל מהנדסים. ב-2021 הקים את מוקוסאי הנדסה.",ncl=5,
services=[("דרכים ומסילות",SV[2][1]),("ייעוץ, ליווי ובקרה",'<path d="M8 6h22l10 10v26H8z"/><path d="m16 28 6 6 12-14"/>'),("תאום תשתיות ואינטגרציה",'<path d="M4 16h40M4 32h40"/><path d="M16 6v36M32 6v36"/>'),("תכנון עירוני ובינעירוני",'<path d="M6 42V20l10-6v28M16 42V10l14-6v38M30 42V18l12 6v18M4 42h40"/>'),("תכנון אסטרטגי",'<circle cx="24" cy="24" r="18"/><circle cx="24" cy="24" r="10"/><circle cx="24" cy="24" r="2"/>'),("חוות דעת מומחה",'<path d="M10 6h28v36H10z"/><path d="M16 16h16M16 24h16M16 32h10"/>')],
projects=[("שכונת האתרוג, בית דגן","משרד הבינוי והשיכון, מועצה מקומית בית דגן | תכנון מוקדם ומפורט לביצוע","תנועה, דרכים, תאום תשתיות וניקוז. תשתיות תומכות ל-2,200 יח״ד.","assets/img/projects/beit-dagan.jpg",""),
("19 עמדות טעינה חשמלית","זן אנרג׳י | תכנון מוקדם ומפורט לביצוע","פריסה ארצית בזכויות הדרך של נתיבי ישראל"),
("מחלף 57/2, נתניה","נתיבי ישראל | תכנון תנועה ראשוני","דרך 57 ודרך 2: מחלפי נתניה, איינשטיין ובית יצחק"),
("מפגש דרכים 90 ו-1","נתיבי ישראל | תכנון תנועה ראשוני","תכנון תנועה למפגש כביש 90 וכביש 1"),
("דרך 505","נתיבי ישראל | תכנון תנועה ראשוני","כבישי הגישה לאלקנה ואורנית, כ-7 ק״מ"),
("כביש 60 מקטע ב, עופרה – שער בנימין","י.ד בראזני | תכנון מפורט לביצוע","גיאומטריה, תאום תשתיות והסדרי תנועה זמניים"),
("נת״צ ברחוב בן גוריון, אשקלון","נתיבי ישראל | תכנון מוקדם ומפורט","תכנון תנועה לנתיב תחבורה ציבורית"),
("מעגל תנועה בכביש 4311","נתיבי ישראל | תכנון מוקדם ומפורט","מעגל תנועה ודרך הגישה למתקן השפד״ן"),
("חניונים והתחדשות עירונית, חיפה","יפה נוף | תכנון מוקדם ומפורט","מתכנן מוביל, תנועה, גיאומטריה, תאום תשתיות וניקוז"),
("תכנית אסטרטגית לדרכים 2050","משרד התחבורה | תכנון אסטרטגי","שלב ג׳, דרכים אזוריות. בהובלת נתיבי איילון.")],
clients=[("assets/img/clients/netivei-israel.png","נתיבי ישראל"),("assets/img/clients/netivei-ayalon.png","נתיבי איילון"),("assets/img/clients/hotze-israel.png","חוצה ישראל"),("assets/img/clients/minhal-hatichnun.png","מינהל התכנון"),("assets/img/clients/tashtiyot.png","מינהל תכנון ופיתוח תשתיות")]+[("assets/img/clients/housing.png","משרד הבינוי והשיכון"),("assets/img/clients/rmi.png","רשות מקרקעי ישראל"),("assets/img/clients/beit-dagan.png","מועצה מקומית בית דגן"),("assets/img/clients/yefe-nof.png","יפה נוף"),("assets/img/clients/zen.png","זן אנרג׳י"),("assets/img/clients/barazani.png","י.ד בראזני"),("assets/img/clients/ram.png","רם הנדסה"),("","ועדת תכנון מיוחדת רמת הגולן")])
A["stats"]=A["stats"].replace('>~5<','><span dir="ltr">150+</span><').replace('שנים בניהול תכנון הנדסי בנתיבי ישראל','פרויקטים בניהול תכנון מקביל בנתיבי ישראל').replace('>2021<','>2021<').replace('הקמת מוקוסאי הנדסה','הקמת מוקוסאי הנדסה')
open(P+'Main.dc.html','w',encoding='utf-8').write(page(A))
# ---------- B
B_DAN=1
B=dict(title="כיוון ב – כחול לילה",font="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@300;400&family=Heebo:wght@300;400;500&display=swap",
body="Heebo, Arial, sans-serif",ink="#1F2329",bg="#FFFFFF",bw="300",link="#2D4470",linkh="#1C2B47",muted="#5B6472",
header="background: #1C2B47",mark=MARKW,word=WORDW,
nav="color: #E3E8F0; text-decoration: none",navcta="border: 1px solid #F2B33D; color: #F2B33D; text-decoration: none; padding: 9px 24px; border-radius: 999px",
hero='''<section style="position: relative; height: 700px; background: #1C2B47; overflow: hidden">
<div style="position: absolute; inset: 0 0 0 0; background: #2A3B5E; opacity: .55"></div>
<img class="mk-hero-img" src="https://images.unsplash.com/photo-1647962924881-88c4029bbb9d?fm=jpg&amp;q=70&amp;w=2000&amp;auto=format&amp;fit=crop" alt="" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; z-index: 0"><div class="mk-hero-img" style="position: absolute; inset: 0; background: rgba(28,43,71,.55); z-index: 0"></div><div style="position: absolute; top: 24px; left: 48px; font-size: 12px; color: #FFFFFF; z-index: 2">תמונת דוגמה (Unsplash)</div>
<div style="position: relative; max-width: 1280px; margin: 0 auto; padding: 200px 48px 0">
<div style="width: 64px; height: 1px; background: #F2B33D; margin-bottom: 28px"></div>
<h1 style="margin: 0; font-family: 'Frank Ruhl Libre', serif; font-weight: 300; font-size: 88px; line-height: 1.02; color: #FFFFFF; max-width: 9em">תכנון תחבורה שמבין את הלקוח</h1>

<a href="#" style="display: inline-block; margin-top: 40px; background: #F2B33D; color: #1C2B47; text-decoration: none; padding: 15px 36px; border-radius: 999px; font-weight: 500">דברו איתנו</a>
</div></section>''',
svcsec="background: #FFFFFF",svch="תחומי פעילות",
h2="margin: 0; font-family: 'Frank Ruhl Libre', serif; font-weight: 300; font-size: 48px; line-height: 1.1; color: #1C2B47",gap="20px",
tile="border: 1px solid #DCE2EB; border-radius: 22px; padding: 28px 18px; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 16px",icon="#2D4470",sw="1.2",
tilet="font-size: 17px; font-weight: 500; color: #1C2B47; line-height: 1.3",
projimg="aspect-ratio: 4 / 5; background: #2A3B5E; border-radius: 0 0 0 120px; display: flex; align-items: flex-end; padding: 18px; box-sizing: border-box; font-size: 13px; color: #9FB0CA",
projt="font-family: 'Frank Ruhl Libre', serif; font-size: 28px; color: #1C2B47; margin-top: -8px",
more="color: #2D4470; font-weight: 400; text-decoration: underline; text-decoration-color: #F2B33D; text-underline-offset: 6px",
stats='''<section style="background: #1C2B47; color: #C9D3E3"><div style="max-width: 1280px; margin: 0 auto; padding: 80px 48px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px">
<div style="border-right: 1px solid #F2B33D; padding-right: 24px"><div style="font-family: 'Frank Ruhl Libre', serif; font-size: 64px; color: #FFFFFF; line-height: 1">15</div><div style="margin-top: 10px">שנות ניסיון בתכנון דרכים ומסילות</div></div>
<div style="border-right: 1px solid #F2B33D; padding-right: 24px"><div style="font-family: 'Frank Ruhl Libre', serif; font-size: 64px; color: #FFFFFF; line-height: 1">~5</div><div style="margin-top: 10px">שנים בניהול תכנון הנדסי בנתיבי ישראל</div></div>
<div style="border-right: 1px solid #F2B33D; padding-right: 24px"><div style="font-family: 'Frank Ruhl Libre', serif; font-size: 64px; color: #FFFFFF; line-height: 1">2021</div><div style="margin-top: 10px">הקמת מוקוסאי הנדסה</div></div></div></section>''',
portrait="border-radius: 50%",kicker="font-size: 15px; color: #B07A0E; font-weight: 500; margin-bottom: 8px",
clientsec="background: #F5F6F8",logo="background: #FFFFFF; border-radius: 16px; color: #5B6472; font-size: 13px",
cta='''<section style="max-width: 1280px; margin: 0 auto; padding: 110px 48px; text-align: center">
<h2 style="margin: 0; font-family: 'Frank Ruhl Libre', serif; font-weight: 300; font-size: 56px; color: #1C2B47">יש לכם פרויקט בתכנון?</h2>
<a href="#" style="display: inline-block; margin-top: 32px; background: #2D4470; color: #FFFFFF; text-decoration: none; padding: 16px 40px; border-radius: 999px">צרו קשר</a></section>''',
footer="background: #1C2B47; color: #C9D1DE; font-size: 15px")
B.update({k:A[k] for k in ('services','projects','clients','ncl')}); B.update(mark='assets/img/mark-white.svg',markf='assets/img/mark-white.svg')
B['stats']=B['stats'].replace('>~5<','><span dir="ltr">150+</span><').replace('שנים בניהול תכנון הנדסי בנתיבי ישראל','פרויקטים בניהול תכנון מקביל בנתיבי ישראל').replace('>2021<','>2021<').replace('הקמת מוקוסאי הנדסה','הקמת מוקוסאי הנדסה')
B['danny']='מהנדס אזרחי רשום בתחום התחבורה, בעל תעודת מומחה ממשרד התחבורה ותואר שני בהצטיינות מהאוניברסיטה הטכנית בקושיצה. בנתיבי ישראל שימש סגן מנהל אגף הנדסה ומנהל אגף תכנון הנדסי בחטיבת תשתיות רכבת, וניהל במקביל תכנון של יותר מ-150 פרויקטים. לפני כן הוביל צוות תכנון בגרונר ד.א.ל מהנדסים. ב-2021 הקים את מוקוסאי הנדסה.'
open(P+'B.dc.html','w',encoding='utf-8').write(page(B))
# ---------- C
grid="background-color: #F4F6F9; background-image: linear-gradient(#E3E8EF 1px, transparent 1px), linear-gradient(90deg, #E3E8EF 1px, transparent 1px); background-size: 40px 40px"
C=dict(title="כיוון ג – שרטוט טכני",font="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Hebrew:wght@300;400;600;700&display=swap",
body="'IBM Plex Sans Hebrew', Arial, sans-serif",ink="#1F2329",bg="#FFFFFF",bw="400",link="#2D4470",linkh="#1C2B47",muted="#5B6472",
header="background: #FFFFFF; border-bottom: 1px solid #1C2B47",mark=MARK,word=WORD,
nav="color: #1F2329; text-decoration: none",navcta="color: #1C2B47; text-decoration: none; border-bottom: 3px solid #F2B33D; font-weight: 600",
hero=f'''<section style="{grid}"><div style="max-width: 1280px; margin: 0 auto; padding: 80px 48px; display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: 24px; align-items: center">
<div style="grid-column: span 6">
<div style="font-size: 14px; color: #2D4470; font-weight: 600; letter-spacing: .02em">תכנון תנועה | דרכים | מסילות</div>
<h1 style="margin: 16px 0 0; font-size: 68px; line-height: 1.05; color: #1C2B47; font-weight: 700">תכנון תחבורה שמבין את הלקוח</h1>

<a href="#" style="display: inline-block; margin-top: 36px; background: #1C2B47; color: #FFFFFF; text-decoration: none; padding: 15px 34px; font-weight: 600">צרו קשר</a>
</div>
<div style="grid-column: 8 / span 5; position: relative; height: 500px; background: #FFFFFF; border: 1px solid #1C2B47">
<div style="position: absolute; inset: 16px; background: #DDE3EC; display: flex; align-items: flex-end; padding: 14px; font-size: 13px; color: #5B6472">צילום אוויר של צומת, עם שכבת תוכנית</div>
<div style="position: absolute; top: -28px; right: 0; left: 0; border-top: 1px solid #F2B33D; text-align: center; font-size: 12px; color: #B07A0E; padding-top: 4px">15 שנות ניסיון</div>
</div></div></section>''',
svcsec="background: #FFFFFF",svch="תחומי פעילות",
h2="margin: 0; font-size: 40px; line-height: 1.1; color: #1C2B47; font-weight: 700",gap="0",
tile="border: 1px solid #C9D2E0; margin: 0 -1px -1px 0; padding: 28px 18px; display: flex; flex-direction: column; gap: 16px; background: #FFFFFF",icon="#1C2B47",sw="1.6",
tilet="font-size: 17px; font-weight: 600; color: #1C2B47; line-height: 1.3",
projimg="aspect-ratio: 4 / 3; background: #DDE3EC; outline: 1px solid #1C2B47; outline-offset: 6px; display: flex; align-items: flex-end; padding: 14px; box-sizing: border-box; font-size: 13px; color: #5B6472",
projt="font-size: 21px; font-weight: 600; color: #1C2B47; margin-top: -4px",
more="color: #1C2B47; font-weight: 600; text-decoration: none; border-bottom: 3px solid #F2B33D",
stats=f'''<section style="{grid}; border-top: 1px solid #1C2B47; border-bottom: 1px solid #1C2B47"><div style="max-width: 1280px; margin: 0 auto; padding: 56px 48px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px">
<div><div style="font-size: 52px; font-weight: 700; color: #1C2B47; line-height: 1">15</div><div style="color: #3E4A5E; margin-top: 8px; border-top: 1px solid #F2B33D; padding-top: 8px">שנות ניסיון בתכנון דרכים ומסילות</div></div>
<div><div style="font-size: 52px; font-weight: 700; color: #1C2B47; line-height: 1">~5</div><div style="color: #3E4A5E; margin-top: 8px; border-top: 1px solid #F2B33D; padding-top: 8px">שנים בניהול תכנון הנדסי בנתיבי ישראל</div></div>
<div><div style="font-size: 52px; font-weight: 700; color: #1C2B47; line-height: 1">2021</div><div style="color: #3E4A5E; margin-top: 8px; border-top: 1px solid #F2B33D; padding-top: 8px">הקמת מוקוסאי הנדסה</div></div></div></section>''',
portrait="outline: 1px solid #1C2B47; outline-offset: 8px",kicker="font-size: 14px; color: #2D4470; font-weight: 600; margin-bottom: 8px",
clientsec="border-top: 1px solid #C9D2E0",logo="border: 1px solid #C9D2E0; color: #5B6472; font-size: 13px",
cta=f'''<section style="background: #1C2B47"><div style="max-width: 1280px; margin: 0 auto; padding: 72px 48px; display: flex; justify-content: space-between; align-items: center; gap: 24px; flex-wrap: wrap">
<h2 style="margin: 0; font-size: 40px; color: #FFFFFF; font-weight: 700">יש לכם פרויקט בתכנון?</h2>
<a href="#" style="background: #F2B33D; color: #1C2B47; text-decoration: none; padding: 15px 36px; font-weight: 600">צרו קשר</a></div></section>''',
footer="background: #16233D; color: #C9D1DE; font-size: 15px")
C['danny']='מהנדס אזרחי רשום בתחום התחבורה, בעל תעודת מומחה ממשרד התחבורה ותואר שני בהצטיינות מהאוניברסיטה הטכנית בקושיצה. בנתיבי ישראל שימש סגן מנהל אגף הנדסה ומנהל אגף תכנון הנדסי בחטיבת תשתיות רכבת, וניהל במקביל תכנון של יותר מ-150 פרויקטים. לפני כן הוביל צוות תכנון בגרונר ד.א.ל מהנדסים. ב-2021 הקים את מוקוסאי הנדסה.'
open(P+'C.dc.html','w',encoding='utf-8').write(page(C))
print('ok')
