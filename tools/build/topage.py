import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from paths import ROOT,OUT,SITE_URL
import re,sys

import importlib
src={'Main':'design-a.html','B':'design-b.html'}
MAP={"/_blob/6d832b2c93392bebd20a65438d3f043d":"assets/img/mark.png","/_blob/06551277aecb785f45ce5826d72d6b43":"assets/img/wordmark.png",
"/_blob/9d3ae0b9f85472c33319100274e6cab0":"assets/img/mark-white.png","/_blob/a173c2e899a7af6534814d5d7b0868aa":"assets/img/wordmark-white.png","/_blob/bf1b0c4ffff66e72a5229559361f396d":"assets/img/danny.jpg"}
CSSX='''<style>
.mk-header{position:sticky;top:0;z-index:50;transition:box-shadow .3s}
.mk-header>div{transition:padding .3s}
.mk-scrolled{box-shadow:0 6px 24px rgba(28,43,71,.12)}
.mk-scrolled>div{padding-top:12px!important;padding-bottom:12px!important}
.mk-flow{position:absolute;inset:0;width:100%;height:100%;z-index:1;pointer-events:none}
.mk-flow+*,.mk-flow~div{z-index:2}
section[style*="height: 640px"]>div,section[style*="height: 700px"]>div{z-index:2}
@keyframes mkdash{to{stroke-dashoffset:-420}}
.mk-dash{animation:mkdash 6s linear infinite}
[style*="border-radius: 22px; padding: 28px"]{transition:transform .25s,box-shadow .25s,border-color .25s}
[style*="border-radius: 22px; padding: 28px"]:hover{transform:translateY(-6px);box-shadow:0 14px 30px rgba(28,43,71,.12);border-color:#F2B33D!important}
[style*="border-radius: 22px; padding: 28px"] svg{transition:transform .35s}
[style*="border-radius: 22px; padding: 28px"]:hover svg{transform:scale(1.12) rotate(-4deg)}
[style*="aspect-ratio: 4 / "] img{transition:transform .6s}
div:hover>[style*="aspect-ratio: 4 / "] img{transform:scale(1.06)}
img[src*="clients/"]{transition:transform .3s}
img[src*="clients/"]:hover{transform:scale(1.05)}
.mk-slider{display:flex;align-items:center;gap:12px;margin-top:32px}.mk-view{overflow:hidden;flex:1}.mk-track{display:flex}.mk-slide{flex:0 0 25%;padding:0 8px;box-sizing:border-box}.mk-arrow{direction:ltr;unicode-bidi:isolate;flex:none;width:40px;height:40px;border-radius:50%;border:1px solid #C9D3E1;background:#fff;color:#1C2B47;font-size:24px;line-height:1;cursor:pointer;transition:background .2s,border-color .2s}.mk-arrow:hover{background:#F2B33D;border-color:#F2B33D}@media (max-width:700px){.mk-slide{flex-basis:50%}}
.mk-pouter{margin-top:40px}.mk-pslider{margin-top:0}.mk-page{flex:0 0 100%;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:32px;align-items:start;padding:0 4px;box-sizing:border-box}.mk-dots{display:flex;justify-content:center;gap:8px;margin-top:24px}.mk-dots i{width:8px;height:8px;border-radius:50%;background:#C9D3E1;cursor:pointer;transition:background .3s,transform .3s}.mk-dots i.on{background:#F2B33D;transform:scale(1.4)}@media (max-width:700px){.mk-page{grid-template-columns:1fr}}
.mk-reveal{opacity:0;transform:translateY(28px);transition:opacity .8s,transform .8s}
.mk-reveal.mk-in{opacity:1;transform:none}
a[style*="padding: 16px"],a[style*="padding: 15px"],a[style*="padding: 18px"]{transition:transform .2s,box-shadow .2s}
a[style*="padding: 16px"]:hover,a[style*="padding: 15px"]:hover,a[style*="padding: 18px"]:hover{transform:translateY(-2px);box-shadow:0 8px 18px rgba(28,43,71,.2)}
@media (prefers-reduced-motion:reduce){.mk-dash{animation:none}.mk-reveal{opacity:1;transform:none}*{transition:none!important}}
</style>
<script src="assets/js/motion.js?v=VER" defer></script>'''
RESP=CSSX+'''<style>
@media (max-width:900px){
 [style*="repeat(6"]{grid-template-columns:repeat(3,minmax(0,1fr))!important}
 [style*="repeat(3"]{grid-template-columns:1fr!important}
 [style*="repeat(12"]{grid-template-columns:1fr!important}
 [style*="repeat(12"]>*{grid-column:auto!important}
 h1{font-size:46px!important}
 section[style*="height: 640px"],section[style*="height: 700px"]{height:auto!important;min-height:520px}
 section[style*="height: 640px"] .mk-flow,section[style*="height: 640px"] .mk-hero-img{height:280px!important;bottom:auto}
 section[style*="height: 640px"]{min-height:0!important;background:linear-gradient(#C9D3E1 0 280px,#fff 280px)!important;padding-top:280px}
 section[style*="height: 640px"]>div[style*="absolute; bottom"]{position:static!important;width:100%!important;padding:32px 24px!important}
 header nav{gap:18px!important;font-size:15px!important}
 section[style*="height: 700px"]>div[style*="relative"]{padding:140px 24px 60px!important}
 [style*="padding: 96px 48px"],[style*="padding: 72px 48px"],[style*="padding: 80px 48px"],[style*="padding: 22px 48px"]{padding-left:24px!important;padding-right:24px!important}
}
@media (max-width:560px){[style*="repeat(6"]{grid-template-columns:repeat(2,minmax(0,1fr))!important}}
</style>'''
for k,out in src.items():
    s=open(f'{OUT}{k}.dc.html',encoding='utf-8').read()
    for a,b in MAP.items(): s=s.replace(a,b)
    s=s.replace('<script src="./support.js"></script>','<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><link rel="icon" href="assets/img/favicon.png">')
    s=re.sub(r'<script type="text/x-dc".*?</script>\n','',s,flags=re.S)
    s=s.replace('<x-dc>\n','').replace('</x-dc>\n','').replace('<helmet>\n','').replace('</helmet>\n',RESP+'\n')
    s=s.replace('<body>','<body style="margin:0"><div style="background:#EEF1F6;color:#2D4470;font:13px Arial;text-align:center;padding:5px">טיוטת עיצוב לבחירה. <a href="design-a.html">כיוון א</a> | <a href="design-b.html">כיוון ב</a> | <a href="index.html">האתר הנוכחי</a></div>')
    open(OUT+out,'w',encoding='utf-8').write(s.replace('?v=VER','?v='+str(int(__import__('time').time()))))
print('ok')
