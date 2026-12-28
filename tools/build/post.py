import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from paths import ROOT,SITE_URL,INDEXING
# שלב אחרון: תגיות שיתוף (Open Graph), תיאור לכל דף, canonical, נתונים מובנים,
# noindex לפי INDEXING, טעינה עצלה לתמונות, sitemap.xml ו-robots.txt
import re,glob,html,json,datetime
BASE=SITE_URL
D=ROOT.rstrip("/")
DESC={
 'index.html':"מוקוסאי הנדסה: תכנון תחבורה, דרכים ומסילות. תכנון עירוני ואסטרטגי, תאום תשתיות, ייעוץ וליווי פרויקטים מהשלב הראשון ועד הביצוע.",
 'about.html':"מי אנחנו: דני מוקוסאי, מהנדס תחבורה רשום ומומחה מטעם משרד התחבורה, עם ניסיון בצד הלקוח בנתיבי ישראל, וצוות מוקוסאי הנדסה.",
 'projects.html':"פרויקטים של מוקוסאי הנדסה: דרכים, צמתים, מחלפים, תחבורה ציבורית ותכנון אסטרטגי, עבור נתיבי ישראל, משרד הבינוי והשיכון ולקוחות נוספים.",
 'accessibility.html':"הצהרת הנגישות של אתר מוקוסאי הנדסה.",
 'privacy.html':"מדיניות הפרטיות של אתר מוקוסאי הנדסה.",
 'index-en.html':"Mukosey Engineering: transportation, road and rail planning. Urban and strategic planning, utility coordination, consulting and project support from first concept to construction.",
 'about-en.html':"About us: Danny Mukosey, a registered transportation engineer and Ministry of Transport certified expert with client-side experience at Netivei Israel, and the Mukosey Engineering team.",
 'projects-en.html':"Mukosey Engineering projects: roads, junctions, interchanges, public transport and strategic planning for Netivei Israel, the Ministry of Construction and Housing and other clients.",
 'accessibility-en.html':"Accessibility statement of the Mukosey Engineering website.",
 'privacy-en.html':"Privacy policy of the Mukosey Engineering website.",
}
ORG={"@context":"https://schema.org","@type":"ProfessionalService","name":"מוקוסאי הנדסה","alternateName":"Mukosey Engineering",
 "url":BASE,"logo":BASE+"assets/img/mark.svg","image":BASE+"assets/img/og.jpg","telephone":"+972-52-4777421","email":"danny@muk-eng.co.il",
 "foundingDate":"2021","address":{"@type":"PostalAddress","addressLocality":"רמות מנשה","addressCountry":"IL"},"areaServed":"IL",
 "sameAs":["https://www.linkedin.com/in/danny-mukosey-88a9105b"]}
e=lambda x:html.escape(x,quote=True)
pages=[]
for f in sorted(glob.glob(D+"/*.html")):
    n=os.path.basename(f); s=open(f,encoding='utf-8').read()
    s=re.sub(r'\n?<!--og-->.*?<!--/og-->','',s,flags=re.S)
    s=re.sub(r'<meta name="description"[^>]*>','',s)
    s=re.sub(r'<meta name="robots"[^>]*>','',s)
    en=n.endswith('-en.html'); desc=DESC.get(n,DESC['index-en.html' if en else 'index.html'])
    t=re.search(r'<title>([^<]*)</title>',s); t=html.unescape(t.group(1)) if t else ''
    url=BASE+('' if n=='index.html' else n)
    tags=[f'<meta name="description" content="{e(desc)}">',f'<link rel="canonical" href="{url}">',
      '<meta property="og:type" content="website">',
      f'<meta property="og:site_name" content="{"Mukosey Engineering" if en else "מוקוסאי הנדסה"}">',
      f'<meta property="og:title" content="{e(t)}">',f'<meta property="og:description" content="{e(desc)}">',
      f'<meta property="og:url" content="{url}">',
      f'<meta property="og:image" content="{BASE}assets/img/{"og-en.jpg" if en else "og.jpg"}">',
      '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
      f'<meta property="og:locale" content="{"en_US" if en else "he_IL"}">','<meta name="twitter:card" content="summary_large_image">']
    if not INDEXING: tags.insert(0,'<meta name="robots" content="noindex">')
    if n in ('index.html','index-en.html'):
        tags.append('<script type="application/ld+json">'+json.dumps(ORG,ensure_ascii=False)+'</script>')
    s=s.replace('</head>','<!--og-->'+''.join(tags)+'<!--/og-->\n</head>',1)
    # טעינה עצלה לכל תמונה שמתחת לתמונת הכותרת
    hero=max(s.find('hero-interchange.webp'),s.find('</header>'))
    def lazy(m):
        tag=m.group(0)
        if m.start()<=hero or 'loading=' in tag: return tag
        return tag.replace('<img ','<img loading="lazy" decoding="async" ',1)
    s=re.sub(r'<img [^>]*>',lazy,s)
    open(f,'w',encoding='utf-8').write(s); pages.append(url)
today=datetime.date.today().isoformat()
open(D+'/sitemap.xml','w',encoding='utf-8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in pages)+'</urlset>\n')
open(D+'/robots.txt','w',encoding='utf-8').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
print('post')
