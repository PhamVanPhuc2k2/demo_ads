"""Run last: rewrites the Desktop/Mobile tabs and generates mobile/<page>.html for every page."""
import re,os,glob,sys
sys.path.insert(0,'/home/phamvanphuc/tnp/demo_ads')
from build_clean import clean_menu
R='/home/phamvanphuc/tnp/demo_ads/'
os.makedirs(R+'mobile',exist_ok=True)
VIEWER='''<div id="viewer"><div class="v-bar"><b>Demo ads · Dân Việt</b><div class="tabs"><a id="v-desk" href="../@@.html">Desktop</a><a class="on" href="@@.html">Mobile</a></div></div>
<div class="phone"><iframe id="vf" title="Mobile preview"></iframe></div></div>
<script>if(document.documentElement.classList.contains('viewer')){var f=document.getElementById('vf');f.src=location.href;
addEventListener('message',function(e){if(e.data&&e.data.mp){var d=document.getElementById('v-desk');d.href='../'+e.data.mp+'.html';history.replaceState(null,'',e.data.mp+'.html'+location.search+location.hash);}});}</script>'''
HEAD='<script>(function(){if(window.top===window.self){if(innerWidth>768)document.documentElement.classList.add("viewer")}else parent.postMessage({mp:"@@"},"*")})()</script>'
pages=[p for p in ['index','chuyen-muc','tieu-muc','chi-tiet']]
for slug in sorted(pages):
    h=open(R+slug+'.html',encoding='utf8').read()
    # desktop file: tabs point to its mobile twin
    d=re.sub(r'<div class="tabs">.*?</div>',f'<div class="tabs"><a class="on" href="{slug}.html">Desktop</a><a href="mobile/{slug}.html">Mobile</a></div>',h,count=1,flags=re.S)
    open(R+slug+'.html','w',encoding='utf8').write(clean_menu(d,'desktop'))
    m=re.sub(r'<div class="tabs">.*?</div>',f'<div class="tabs"><a href="../{slug}.html">Desktop</a><a class="on" href="{slug}.html">Mobile</a></div>',h,count=1,flags=re.S)
    m=clean_menu(m,'mobile')
    m=m.replace('"assets/','"../assets/')
    m=m.replace('<head>','<head>'+HEAD.replace('@@',slug),1)
    m=re.sub(r'<body([^>]*)>',lambda x:'<body'+x.group(1)+'>'+VIEWER.replace('@@',slug),m,count=1)
    m=m.replace('<title>','<title>[Mobile] ',1)
    open(R+'mobile/'+slug+'.html','w',encoding='utf8').write(m)
if os.path.exists(R+'mobile.html'):
    open(R+'mobile.html','w').write('<!doctype html><meta charset="utf-8"><script>var p=new URLSearchParams(location.search).get("p")||"index";location.replace("mobile/"+(/^[a-z0-9-]+$/.test(p)?p:"index")+".html"+location.hash)</script>')
print(len(pages),'pages ->',len(os.listdir(R+'mobile')),'mobile pages')
