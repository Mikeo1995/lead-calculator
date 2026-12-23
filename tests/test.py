"""Run: python3 build.py && python3 tests/test.py   (needs: pip install playwright && playwright install chromium)"""
import pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path(__file__).parent.parent/'dist'
SHELL='''<!DOCTYPE html><meta name=viewport content="width=device-width"><style>body{margin:0}button{background:red!important;height:9px}h2,p{color:lime;font-size:9px}.shwt-page{position:relative;overflow:clip}.shwt-canvas{position:relative;height:717px}.shwt-element{position:absolute;top:90px;left:Lpx;right:Lpx;height:530px}.next{height:300px}</style><div class=shwt-page><main><div class=shwt-canvas><div class=shwt-element><div style="position:absolute;width:100%">CODE</div></div></div><div class=next>next</div></main></div>'''
CODE={'paste':(D/'showit-paste.txt').read_text('utf-8'),'hosted':'<div id="leadcalc"></div><script>'+(D/'calculator.js').read_text('utf-8')+'</script>'}
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,code in CODE.items():
        for w,l in((1440,170),(1024,68),(375,16)):
            g=b.new_page(viewport={'width':w,'height':900});errs=[];g.on('pageerror',lambda e:errs.append(str(e)))
            g.set_content(SHELL.replace('Lpx',f'{l}px').replace('CODE',code));g.wait_for_timeout(300)
            big=lambda:g.inner_text('#big')
            def layout():
                g.wait_for_timeout(200)
                gap,sw=g.evaluate("[document.querySelector('.next').getBoundingClientRect().top-document.getElementById('leadcalc').getBoundingClientRect().bottom,document.documentElement.scrollWidth]")
                assert gap>=0,('overlaps next section',gap);assert sw<=w,('sideways scroll',sw)
            assert '$95' in big(),('default should use the job mix',big());layout()
            g.click('[data-k=drain]');assert 'lose' in big() and g.get_attribute('#big','class').endswith('down')
            g.click('[data-k=heater]');g.click('#plans [data-k=engine]');assert g.is_visible('#r-sp')
            g.click('#plans [data-k=calls]');assert not g.is_visible('#r-sp') and g.locator('#chs button:visible').count()==1
            g.select_option('#st','AZ');assert g.input_value('#n-cpl')=='85'
            assert g.get_attribute('#sms','href').startswith('sms:+12672344130?&body=Hey%20Mike')
            g.click('#more summary');layout()
            g.click('#again')
            assert '$95' in big(),('mix default',big())
            assert g.is_visible('#f-mx') and not g.is_visible('#f-mx2'),'Local Services only: one share'
            assert 'plumbing repair' in g.inner_text('#mix').lower(),g.inner_text('#mix')
            g.fill('#n-mx','100');assert '$780' in big(),('every caller wants the big job = the old math',big())
            g.fill('#n-mx','0');assert 'lose' in big() and '$590' in big(),('no caller wants the big job',big())
            g.fill('#n-mx','50');assert '$95' in big(),big()
            g.click('[data-k=drain]');assert not g.is_visible('#f-mx'),'small jobs have no mix'
            assert g.inner_text('#mix')=='',g.inner_text('#mix')
            g.click('[data-k=ac]');g.click('#plans [data-k=big]')
            assert g.is_visible('#f-mx') and g.is_visible('#f-mx2'),'both ad types: both shares'
            assert 'ac repair' in g.inner_text('#mix').lower(),g.inner_text('#mix')
            layout();assert not errs,errs
            print('ok',name,w);g.close()
print('all passed')
