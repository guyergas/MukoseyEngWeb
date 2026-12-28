import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from paths import ROOT,OUT,SITE_URL
# גרסה אנגלית: index-en.html, about-en.html, projects-en.html + כפתור שפה
import re
R=ROOT
PAGES={'index.html':'index-en.html','about.html':'about-en.html','projects.html':'projects-en.html','accessibility.html':'accessibility-en.html','privacy.html':'privacy-en.html'}
import sys
from paras import EN as _PEN
T={**_PEN,
'שירותים נוספים: ניתוח תשומות ותעריפים; ניהול וליווי מסמכי מדיניות; בדיקות היתכנות הנדסיות; הסדרי תנועה סופיים וזמניים; גיאומטריה של דרכים ומסילות; ניתוח רמות שירות ודוחות תנועה; ליווי ועדות תמרור ורשויות; וניתוח סטטוטורי תחבורתי.':'More services: cost inputs and rate analysis; managing and supporting policy documents; engineering feasibility studies; permanent and temporary traffic arrangements; road and rail geometry; level-of-service analysis and traffic reports; support before traffic committees and authorities; and statutory transportation analysis.','דרכים ומסילות':'Roads and railways','ייעוץ, ליווי ובקרה':'Consulting, support and review','תכנון עירוני ובינעירוני':'Urban and interurban planning','חוות דעת מומחה':'Expert opinions',
'2025 – היום':'2025 – present','2026 – היום':'2026 – present','2024 – היום':'2024 – present',
'תאום תשתיות ואינטגרציה':'Utility coordination and integration','בקרת תכנון':'Design review','חוות דעת הנדסית':'Engineering opinions','ניהול וליווי מסמכי מדיניות והנחיות תכן':'Policy documents and design guidelines','ניתוח תשומות ותעריפים':'Cost inputs and rate analysis',
'תכנון עירוני':'Urban planning','תמונה להמחשה':'Illustrative image',
'רשות מקרקעי ישראל':'Israel Land Authority',
'לינקדאין של דני מוקוסאי':'Danny Mukosey on LinkedIn',
'דוחות תנועה ובדיקות היתכנות':'Traffic reports and feasibility studies',
'הסדרי תנועה, כולל זמניים ורמזורים':'Traffic arrangements, incl. temporary and signals',
'גיאומטריה של צמתים, כבישים ומסילות':'Geometry of junctions, roads and railways',
'תכנון אסטרטגי':'Strategic planning',
'תוכניות תשתית לאומית (תת״ל)':'National Infrastructure Plans (NIP)',
'ייעוץ וליווי':'Consulting and support',
'שירותים נוספים: תכנון עירוני, רמות שירות, מודלים וסימולציה, תכנון חניה, תחבורה ציבורית, הולכי רגל ואופניים, וליווי מול ועדות תמרור ורשויות.':'More services: urban planning, level-of-service analysis, modeling and simulation, parking, public transport, pedestrians and cycling, and support before traffic committees and authorities.',
'משרד הבינוי והשיכון, מועצה מקומית בית דגן | תכנון מוקדם ומפורט לביצוע':'Ministry of Construction and Housing, Beit Dagan Local Council | Preliminary and detailed design for construction',
'תנועה, דרכים, תאום תשתיות וניקוז. תשתיות תומכות ל-2,200 יח״ד.':'Traffic, roads, utility coordination and drainage. Supporting infrastructure for 2,200 housing units.',
'משרד הבינוי והשיכון, מועצה מקומית בית דגן':'Ministry of Construction and Housing, Beit Dagan Local Council',
'19 עמדות טעינה חשמלית':'19 EV charging sites',
'זן אנרג׳י | תכנון מוקדם ומפורט לביצוע':'ZEN ENERGY | Preliminary and detailed design for construction',
'תכנית אסטרטגית לדרכים 2050':'Strategic Roads Plan 2050',
'משרד התחבורה | תכנון אסטרטגי':'Ministry of Transport | Strategic planning',
'שלב ג׳, דרכים אזוריות. בהובלת נתיבי איילון.':'Stage C, regional roads. Led by Ayalon Highways.',
'משרד התחבורה':'Ministry of Transport',
'רמ״י':'Israel Land Authority',
'מועצה מקומית בית דגן':'Beit Dagan Local Council',
'ועדת תכנון מיוחדת רמת הגולן':'Golan Heights Special Planning Committee',
'רם הנדסה':'Ram Engineering',
'דני מוקוסאי וגיא ארגס, ושותפים לדרך לפי צורך הפרויקט.':'Danny Mukosey and Guy Ergas, with partners as each project requires.',
'רמות מנשה':'Ramot Menashe',
'רכז הנגישות: דני מוקוסאי. טלפון ':'Accessibility coordinator: Danny Mukosey. Phone ',
', מייל ':', email ',
'לשאלות על פרטיות: ':'Privacy questions: ',
'עודכן: דצמבר 2026.':'Updated: December 2026.',
'ניסיון בתכנון, ייעוץ וליווי פרויקטלי':'Experience in planning, consulting and project support',
'למה מוקוסאי':'Why Mukosey',
'ניסיון בצד הלקוח':'Client-side experience',
'כחמש שנים בניהול תכנון בנתיבי ישראל. מכירים את דרישות הלקוח מבפנים.':'About five years managing planning at Netivei Israel. We know client requirements from the inside.',
'מענה רב-תחומי במקום אחד':'Multidisciplinary, in one place',
'תנועה, גיאומטריה, תאום תשתיות וניקוז, בצוות אחד.':'Traffic, geometry, utility coordination and drainage, in one team.',
'כבישים ומסילות':'Roads and railways',
'ניסיון בתכנון דרכים ומסילות, במיוחד בתוכניות תשתית לאומית.':'Experience planning roads and railways, especially National Infrastructure Plans.',
'מהנדס מומחה מוסמך':'Certified expert engineer',
'תעודת מומחה ממשרד התחבורה. המומחה עובד בעצמו על כל פרויקט.':'Certified as an expert by the Ministry of Transport. The expert works on every project personally.',
'חוזק בתחום העירוני':'Strong in urban planning',
'תכנון בשכונות חדשות, בהתחדשות עירונית ובתחבורה ציבורית בעיר.':'Planning for new neighborhoods, urban renewal and city public transport.',
'הסיפור שלנו':'Our story',
'דני מוקוסאי הקים את החברה אחרי שנים של ניסיון בצד הלקוח, כדי לתת מענה הנדסי רב-תחומי באיכות גבוהה: יצירתי ומדויק, לצד טיפוח דור צעיר של מהנדסים.':'Danny Mukosey founded the firm after years on the client side, to deliver high-quality multidisciplinary engineering that is creative and precise, while nurturing a new generation of engineers.',
'צוות':'Team',
'דני ועוד שני מהנדסים, ושותפים מקצועיים לפי צורך הפרויקט.':'Danny and two more engineers, with professional partners as each project requires.',
'אזורי עבודה':'Where we work',
'כל הארץ.':'All of Israel.',
'גופי תשתית ומשרדי ממשלה, רשויות מקומיות, יזמים, קבלנים ואדריכלים.':'Infrastructure bodies and government ministries, local authorities, developers, contractors and architects.',
'הסמכות':'Credentials',
'מהנדס רשום בתחום התחבורה ובעל תעודת מומחה ממשרד התחבורה.':'Registered transportation engineer, certified as an expert by the Ministry of Transport.',
'איגודים':'Memberships',
'חבר באיגוד המהנדסים והאדריכלים העצמאים בישראל.':'Member of the Association of Independent Engineers and Architects in Israel.',
'הצהרת נגישות | מוקוסאי הנדסה':'Accessibility statement | Mukosey Engineering',
'מדיניות פרטיות | מוקוסאי הנדסה':'Privacy policy | Mukosey Engineering',
'טיוטה. פרטי רכז הנגישות יעודכנו לפני העלייה לאוויר.':'Draft. Accessibility coordinator details will be added before launch.',
'מוקוסאי הנדסה פועלת להנגיש את האתר לכלל המשתמשים, לפי תקנות שוויון זכויות לאנשים עם מוגבלות (התאמות נגישות לשירות), התשע״ג-2013, ותקן ישראלי 5568 ברמה AA.':'Mukosey Engineering works to make this site accessible to all users, in line with the Israeli Equal Rights for Persons with Disabilities (Service Accessibility Adjustments) Regulations, 2013, and Israeli Standard 5568 at level AA.',
'מה נעשה באתר':'What we have done',
'האתר זמין בעברית ובאנגלית, עם מבנה כותרות תקין.':'The site is available in Hebrew and English, with a proper heading structure.',
'אפשר לנווט בכל האתר במקלדת, ורכיב שנבחר מסומן במסגרת.':'The whole site can be used with a keyboard, and the focused element is outlined.',
'לכל התמונות יש טקסט חלופי.':'All images have alternative text.',
'האתר מותאם לטלפון ולמסכים קטנים.':'The site works on phones and small screens.',
'יש מצב כהה, לנוחות הקריאה.':'A dark mode is available for easier reading.',
'התנועה באתר מושבתת למי שביקש להפחית תנועה בהגדרות המכשיר.':'Motion is turned off for anyone who set their device to reduce motion.',
'נתקלתם בבעיה?':'Found a problem?',
'אפשר לפנות לרכז הנגישות. שם, טלפון ומייל יעודכנו.':'Contact our accessibility coordinator. Name, phone and email will be added.',
'טיוטה. פרטי הפנייה יעודכנו לפני העלייה לאוויר.':'Draft. Contact details will be added before launch.',
'איזה מידע נאסף':'What we collect',
'האתר אינו אוסף פרטים אישיים. אין בו טפסים ואין בו הרשמה.':'This site does not collect personal details. It has no forms and no sign-up.',
'מה נשמר במכשיר שלכם':'What is stored on your device',
'האתר זוכר אם בחרתם מצב כהה. הבחירה נשמרת רק בדפדפן שלכם ולא נשלחת אלינו.':'The site remembers whether you chose dark mode. This is stored only in your browser and is not sent to us.',
'עוגיות':'Cookies',
'האתר אינו משתמש בעוגיות מעקב או בכלי סטטיסטיקה.':'The site uses no tracking cookies or analytics tools.',
'שירותים חיצוניים':'Third-party services',
'הגופנים נטענים מ-Google Fonts, וחלק מהתמונות מ-Unsplash. השירותים האלה מקבלים את כתובת ה-IP של הדפדפן כדי לשלוח את הקבצים.':"Fonts load from Google Fonts and some images from Unsplash. These services receive your browser's IP address in order to send the files.",
'פנייה':'Contact',
'לשאלות על פרטיות: מייל יעודכן.':'Privacy questions: email to be added.',
'מוקוסאי הנדסה | תכנון תחבורה, דרכים ומסילות':'Mukosey Engineering | Transportation, Road and Rail Planning',
'אודות | מוקוסאי הנדסה':'About | Mukosey Engineering','פרויקטים | מוקוסאי הנדסה':'Projects | Mukosey Engineering',
'אודות':'About','תחומים':'Services','פרויקטים':'Projects','לקוחות':'Clients',
'תמונת דוגמה (Unsplash)':'Sample image (Unsplash)',
'תכנון תחבורה':'Transportation planning','שמבין את הלקוח':'that understands the client',
'דרכים, צמתים ומסילות, ודוחות תנועה לכל שלבי התכנון.':'Roads, junctions and railways, and traffic reports for every planning stage.',
'תחומי':'Our','פעילות':'services',
'תנועה ותחבורה':'Traffic and transportation','גיאומטריה של דרכים':'Road geometry','גיאומטריה של מסילות':'Railway geometry',
'מתכנן מוביל ותאום תשתיות':'Lead designer and utility coordination','בקרת תכנון וחוות דעת':'Design review and expert opinions','תכנון אסטרטגי ומדיניות':'Strategic planning and policy',
'פרויקטים נבחרים':'Selected projects','לכל הפרויקטים':'All projects','הפרויקטים שלנו':'Our projects',
'הדמיה להמחשה':'Illustrative rendering','הדמיה: ZEN ENERGY':'Rendering: ZEN ENERGY','תרשים התכנון':'Design plan','צילום פרויקט':'Project photo','צילום להמחשה':'Illustrative photo',
'משרד הבינוי והשיכון | תכנון מוקדם ומפורט':'Ministry of Construction and Housing | Preliminary and detailed design',
'שכונת האתרוג, בית דגן':'HaEtrog neighborhood, Beit Dagan',
'תנועה, דרכים, תאום תשתיות וניקוז ל-2,200 יח״ד':'Traffic, roads, utility coordination and drainage for 2,200 housing units',
'זן אנרג׳י | תכנון מוקדם ומפורט':'ZEN ENERGY | Preliminary and detailed design',
'19 מתחמי טעינה חשמלית':'19 EV charging hubs',
'פריסה ארצית בזכויות הדרך של נתיבי ישראל':'Nationwide, within Netivei Israel road rights-of-way',
'נתיבי ישראל | תכנון תנועה ראשוני':'Netivei Israel | Preliminary traffic design',
'מחלף 57/2, נתניה':'Interchange 57/2, Netanya',
'דרך 57 ודרך 2: מחלפי נתניה, איינשטיין ובית יצחק':'Roads 57 and 2: Netanya, Einstein and Beit Yitzhak interchanges',
'מפגש דרכים 90 ו-1':'Junction of Roads 90 and 1','תכנון תנועה למפגש כביש 90 וכביש 1':'Traffic design for the junction of Road 90 and Road 1',
'דרך 505':'Road 505','כבישי הגישה לאלקנה ואורנית, כ-7 ק״מ':'Access roads to Elkana and Oranit, about 7 km',
'י.ד בראזני | תכנון מפורט לביצוע':'Y.D. Barazani | Detailed design for construction',
'כביש 60 מקטע ב, עופרה – שער בנימין':'Road 60, Section B: Ofra – Sha\'ar Binyamin',
'גיאומטריה, תאום תשתיות והסדרי תנועה זמניים':'Geometry, utility coordination and temporary traffic arrangements',
'נתיבי ישראל | תכנון מוקדם ומפורט':'Netivei Israel | Preliminary and detailed design',
'נת״צ ברחוב בן גוריון, אשקלון':'Bus lane on Ben Gurion St., Ashkelon','תכנון תנועה לנתיב תחבורה ציבורית':'Traffic design for a public transport lane',
'מעגל תנועה בכביש 4311':'Roundabout on Road 4311','מעגל תנועה ודרך הגישה למתקן השפד״ן':'Roundabout and access road to the Shafdan wastewater plant',
'יפה נוף | תכנון מוקדם ומפורט':'Yefe Nof | Preliminary and detailed design','חניונים והתחדשות עירונית, חיפה':'Parking facilities and urban renewal, Haifa',
'מתכנן מוביל, תנועה, גיאומטריה, תאום תשתיות וניקוז':'Lead designer, traffic, geometry, utility coordination and drainage',
'שנות ניסיון בתכנון דרכים ומסילות':'Years of experience in road and rail planning',
'פרויקטים בניהול תכנון מקביל בנתיבי ישראל':'Projects managed in parallel at Netivei Israel',
'הקמת מוקוסאי הנדסה':'Mukosey Engineering founded',
'מי אנחנו':'About us','דני מוקוסאי, מנהל כללי':'Danny Mukosey, CEO',
'מהנדס אזרחי רשום בתחום התחבורה, בעל תעודת מומחה ממשרד התחבורה ותואר שני בהצטיינות מהאוניברסיטה הטכנית בקושיצה. בנתיבי ישראל שימש סגן מנהל אגף הנדסה ומנהל אגף תכנון הנדסי בחטיבת תשתיות רכבת, וניהל במקביל תכנון של יותר מ-150 פרויקטים. לפני כן הוביל צוות תכנון בגרונר ד.א.ל מהנדסים. ב-2021 הקים את מוקוסאי הנדסה.':
'A registered civil engineer in transportation, certified as an expert by the Ministry of Transport, with an MSc with honors from the Technical University of Košice. At Netivei Israel he served as deputy head of the Engineering Division and then head of the Engineering Planning Division for rail infrastructure, managing the planning of more than 150 projects in parallel. Before that he led a design team at Gruner D.A.L Engineers. In 2021 he founded Mukosey Engineering.',
'עוד עלינו':'More about us','יש לכם פרויקט?':'Have a project?','בואו נדבר.':'Let\'s talk.','צרו קשר':'Contact us',
'טלפון [יעודכן]':'Phone [TBD]','מייל [יעודכן]':'Email [TBD]','מחוז חיפה':'Haifa District',
'הצהרת נגישות':'Accessibility statement','מדיניות פרטיות':'Privacy policy','© מוקוסאי הנדסה בע"מ':'© Mukosey Engineering Ltd.',
'מצב כהה / בהיר':'Dark / light mode','מצב כהה':'Dark mode',
'דני מוקוסאי':'Danny Mukosey','מינהל תכנון ופיתוח תשתיות':'Infrastructure Planning and Development Administration','מינהל התכנון':'Israel Planning Administration',
'נתיבי איילון':'Ayalon Highways','חוצה ישראל':'Cross Israel Highway','נתיבי ישראל':'Netivei Israel','מוקוסאי הנדסה':'Mukosey Engineering',
'דרך מקצועית':'Career','הצוות':'Team','האתר אוסף רק את מה שממלאים בטופס צור קשר: שם, ארגון, מייל, טלפון ותוכן הפנייה. אין באתר הרשמה.':'The site collects only what you enter in the contact form: name, organization, email, phone and your message. There is no sign-up.','למה ולאן':'Why and where','הפרטים משמשים רק למענה לפנייה. הם נשלחים במייל למוקוסאי הנדסה דרך שירות של Google, ולא מועברים לאף גורם אחר.':'Your details are used only to answer your enquiry. They are emailed to Mukosey Engineering through a Google service and are not passed to anyone else.','במה נוכל לעזור? *':'How can we help? *','שם *':'Name *','ארגון':'Organization','מייל *':'Email *','טלפון':'Phone','שליחה':'Send','תיאור מורחב של הפרויקט יתווסף בקרוב.':'A full project description is coming soon.','החזון שלנו':'Our vision','לתת מענה הנדסי רב-תחומי, איכותי, יצירתי, מדויק וכלכלי, ולטפח דור צעיר של מהנדסים.':'To deliver multidisciplinary engineering that is high-quality, creative, precise and cost-effective, while nurturing a new generation of engineers.','מי אנחנו | מוקוסאי הנדסה':'About us | Mukosey Engineering','משרד הבינוי והשיכון':'Ministry of Construction and Housing','זן אנרג׳י':'ZEN ENERGY','י.ד בראזני':'Y.D. Barazani','יפה נוף':'Yefe Nof','גיא ארגס':'Guy Ergas','יועץ טכנולוגיה':'Technology Advisor','מוביל את הכלים הטכנולוגיים של המשרד. מגיע מעולם התוכנה, עם יותר מ-15 שנות ניסיון בפיתוח וניהול באנבידיה, מלאנוקס ונקסט סיליקון. בוגר הנדסת חשמל בטכניון.':'Leads the firm\'s technology tools. Comes from the software world, with more than 15 years of development and leadership at NVIDIA, Mellanox and NextSilicon. BSc in Electrical Engineering from the Technion.','חזרה לדף הבית':'Back to home','2021 – היום':'2021 – present','מנהל כללי, מוקוסאי הנדסה':'CEO, Mukosey Engineering',
'נתיבי ישראל: סגן מנהל אגף הנדסה, ואחר כך מנהל אגף תכנון הנדסי בחטיבת תשתיות רכבת. ניהל במקביל תכנון של יותר מ-150 פרויקטים.':'Netivei Israel: deputy head of the Engineering Division, then head of the Engineering Planning Division for rail infrastructure. Managed the planning of more than 150 projects in parallel.',
'גרונר ד.א.ל מהנדסים: מתכנן מוביל בכביש 6 קטע 3, כביש 41, תת"ל 39 (כביש 2), המסילה לנמל הדרום, כביש 71 ומסילת עכו – כרמיאל.':'Gruner D.A.L Engineers: lead designer on Road 6 Section 3, Road 41, NIP 39 (Road 2), the Southern Port railway, Road 71 and the Acre – Karmiel railway.',
'תואר שני בהנדסה אזרחית, האוניברסיטה הטכנית בקושיצה, סלובקיה.':'MSc in Civil Engineering, Technical University of Košice, Slovakia.',
}
def btn(href,label,lang):
    return f'<a class="mk-lang" href="{href}" hreflang="{lang}" lang="{lang}">{label}</a>'
CSS='.mk-lang{display:inline-flex;align-items:center;justify-content:center;min-width:40px;height:40px;padding:0 10px;box-sizing:border-box;border-radius:999px;border:1px solid var(--line2);color:var(--ink);text-decoration:none;font-size:14px;font-weight:600;transition:border-color .2s,color .2s}.mk-lang:hover{border-color:#F2B33D;color:#F2B33D}@media (max-width:700px){.mk-member{flex-direction:column;align-items:flex-start!important}}.mk-badge{transition:transform .3s}div:hover>.mk-badge{transform:translateY(-3px) scale(1.04)}.mk-para-empty{color:var(--muted)!important;font-style:italic}@media (max-width:700px){.mk-facts{grid-template-columns:1fr!important}}.mk-social a{opacity:.85;transition:opacity .2s,color .2s}.mk-social a:hover{opacity:1;color:#F2B33D!important}.mk-back{color:var(--ink);text-decoration:none;font-size:16px;font-weight:500}.mk-back:hover{color:#F2B33D}html[dir=rtl] .mk-back::before{content:"→ "}html[dir=ltr] .mk-back::before{content:"← "}header nav,header [style*="gap"]{align-items:center}@media (max-width:700px){header [style*="gap"]{gap:9px!important;font-size:13px}.mk-theme,.mk-lang{width:34px!important;min-width:34px!important;height:34px!important;padding:0!important}}'
for he,en in PAGES.items():
    s=open(R+he,encoding='utf-8').read()
    s=re.sub(r'<a class="mk-lang".*?</a>','',s)
    s=s.replace('</style>',CSS+'\n</style>',1) if '.mk-lang{' not in s else s
    s=re.sub(r'(<button[^>]*mk-theme[^>]*>.*?</button>)',lambda m:m.group(1)+btn(en,'EN','en'),s,count=1,flags=re.S)
    s=re.sub(r'<link rel="alternate"[^>]*>','',s)
    s=s.replace('</head>',f'<link rel="alternate" hreflang="en" href="{en}"><link rel="alternate" hreflang="he" href="{he}">\n</head>',1)
    open(R+he,'w',encoding='utf-8').write(s)
    e=s.replace('<html lang="he" dir="rtl">','<html lang="en" dir="ltr">').replace('<div dir="rtl"','<div dir="ltr"',1)
    for k in sorted(T,key=len,reverse=True): e=e.replace(k,T[k])
    # קישורים לדפים באנגלית
    for a,b in PAGES.items():
        e=e.replace(f'href="{a}"',f'href="{b}"').replace(f'href="{a}#',f'href="{b}#')
    e=e.replace(btn(en,'EN','en'),btn(he,'עב','he'))
    e=e.replace('<link rel="alternate" hreflang="en" href="'+PAGES.get(he)+'"><link rel="alternate" hreflang="he" href="'+PAGES.get(he)+'">','<link rel="alternate" hreflang="en" href="'+en+'"><link rel="alternate" hreflang="he" href="'+he+'">')
    e=e.replace('<a href="./"','<a href="index-en.html"',1)
    # לוגו באנגלית
    e=e.replace('src="assets/img/wordmark.png" alt="Mukosey Engineering" style="height: 19px"','src="assets/img/wordmark-en.png" alt="Mukosey Engineering" style="height: 15px"')
    e=e.replace('src="assets/img/wordmark-white.png" alt="Mukosey Engineering" style="height: 19px"','src="assets/img/wordmark-en-white.png" alt="Mukosey Engineering" style="height: 15px"')
    e=re.sub(r'src="assets/img/wordmark-white.png" alt="Mukosey Engineering" style="height: 18px',r'src="assets/img/wordmark-en-white.png" alt="Mukosey Engineering" style="height: 14px',e)
    # מיקומים שמאל/ימין בסגנונות
    def flip(m):
        st=m.group(1)
        st=re.sub(r'(?<![-\w])(left|right)\s*:',lambda x:('right' if x.group(1)=='left' else 'left')+':',st)
        st=re.sub(r'text-align:\s*(left|right)',lambda x:'text-align: '+('right' if x.group(1)=='left' else 'left'),st)
        return 'style="'+st+'"'
    e=re.sub(r'style="([^"]*)"',flip,e)
    left=sorted(set(re.findall(r'[֐-׿][֐-׿\s"״׳\'.,\-–:|()0-9/]*',re.sub(r'<script.*?</script>|<style.*?</style>','',e,flags=re.S))))
    open(R+en,'w',encoding='utf-8').write(e)
    print(en,'hebrew left:',[x for x in left if x.strip() not in ('עב',)][:20])
# שמירה על סנכרון: הבנייה נכשלת אם נשאר טקסט עברי בגרסה האנגלית
import sys
for en in PAGES.values():
    e=open(R+en,encoding='utf-8').read()
    body=re.sub(r'<script.*?</script>|<style.*?</style>|<a class="mk-lang"[^>]*>[^<]*</a>','',e,flags=re.S)
    heb=[x for x in re.findall(r'[֐-׿][^<>"]*',body)]
    if heb: sys.exit(f'{en}: missing translation: {heb[:5]}')
