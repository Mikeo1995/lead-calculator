"""Builds dist/ from src/index.html. Run: python3 build.py"""
import re
import json,os,pathlib
os.chdir(pathlib.Path(__file__).parent)
os.makedirs('dist',exist_ok=True)
s=open('src/index.html',encoding='utf-8').read()
css='\n'.join(re.findall(r'<style>(.*?)</style>',s,re.S))
js=re.search(r'<script>\n(.*?)</script>',s,re.S).group(1)
main=re.search(r'(<main>.*?</main>\s*<button class="bar".*?</button>)',s,re.S).group(1)
main=re.sub(r'<style>.*?</style>\n?','',main,flags=re.S)
src=re.search(r'<footer><div class="wrap">\s*(<details>.*?</details>)',s,re.S).group(1)
def r(t,a,b,n=1):
    assert t.count(a)>=1,a[:60]
    return t.replace(a,b)
css=r(css,':root{color-scheme:light dark;',':host{color-scheme:light;')
css=re.sub(r':root\[data-theme=light\].*?\n','',css)
css=r(css,'body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Archivo,Arial,sans-serif;overflow-x:clip}',':host{display:block;color:var(--ink);font:16px/1.5 Archivo,Arial,sans-serif;text-align:left;letter-spacing:normal}')
css=re.sub(r'\n(header|\.cta|\.act)[^\n]*','',css)
css=css.replace('max(16px,4vw)','0px')
css+='\n.wrap{padding:0;max-width:none}main{padding-bottom:12px}.out{margin-inline:0}.lead{font-size:clamp(28px,4vw,40px);line-height:1.1;letter-spacing:-.015em;margin-bottom:8px}.ft{padding-top:8px;font-size:15px;color:var(--soft)}#copy{min-height:48px;padding:0 20px;border:1.5px solid var(--line);border-radius:24px;background:var(--card);color:var(--ink);font-weight:600;margin-bottom:8px}.ft details{border:0}.ft li{margin:6px 0}.ft ul{margin:0;padding-left:20px;max-width:75ch}.sub{color:var(--soft);margin-bottom:28px;font-size:17px}@media(max-width:860px){.bar{border-radius:12px 12px 0 0;padding-inline:16px;width:100%}}'
js=js.replace("$=i=>document.getElementById(i)","$=i=>root.getElementById(i)").replace("document.activeElement","root.activeElement").replace("document.querySelector(","root.querySelector(")
js=re.sub(r"window\.claude\?\.hot\?\.snapshot.*?\n.*?\n","start();\n",js,flags=re.S)
js=js.replace("scrollTo({top:0})","$('top').scrollIntoView()")
html='<style>'+css+'</style><div class="wrap" id="top"><h2 class="lead">Will Google Ads make you money?</h2><p class="sub">Pick your state and a job. We fill in the averages, you change what\'s different.</p>'+main+'<div class="ft"><button id="copy">Copy my results</button>'+src+'</div></div>'
fit='''
const host=root.host,box=host.closest('.shwt-canvas'),el=host.closest('.shwt-element');
if(box&&el){const fit=()=>{const top=el.getBoundingClientRect().top-box.getBoundingClientRect().top,h=host.offsetHeight;el.style.height=h+'px';box.style.setProperty('height',Math.ceil(top+h+60)+'px','important')};new ResizeObserver(fit).observe(host);addEventListener('resize',fit);fit()}
'''
setup='const root=document.getElementById("leadcalc").attachShadow({mode:"open"});'
body=js+fit+'})();\n'
paste='<!-- Lead calculator: paste everything into one Showit Embed Code box -->\n<div id="leadcalc"></div>\n<template id="leadcalc-t">'+html+'</template>\n<script>\n(()=>{'+setup+'root.append(document.getElementById("leadcalc-t").content.cloneNode(true));\n'+body+'</script>\n'
hosted='(()=>{'+setup+'root.innerHTML='+json.dumps(html,ensure_ascii=False)+';\n'+body
for t in(paste,hosted):assert 'document.getElementById(i)' not in t and 'window.claude' not in t
open('dist/showit-paste.txt','w',encoding='utf-8').write(paste)
open('dist/calculator.js','w',encoding='utf-8').write(hosted)
open('dist/index.html','w',encoding='utf-8').write(s)
print('built dist/: calculator.js',len(hosted),'showit-paste.txt',len(paste))
