"""Gör guidens stil svart och guld på skärmen. Utskriften behåller ljusa färger. Orden rörs inte. Kördes 29 dec 2026."""
import re,sys
SKARM='''
/* svart och guld på skärmen. Utskrift behåller de ljusa färgerna i :root ovan */
@media screen {
  :root { color-scheme: dark; --forest: #1E170A; --deep: #0F0C06; --moss: #5B4820; --brass: #E5B24A; --straw: #F4E9D0; --lichen: #2B2417; --paper: #1D180F; --coal: #F4ECDD; --mute: #C6B794; --line: #3B3120;
    --ftx: #EBC069; --rtx: #F0925F; --surf: #15120B; --varn: #3E2012; --blatx: #86BEDD; --jump: rgba(10, 9, 7, .94);
    --tk: #4A3710; --tkx: #F3D48C; --tp: #2C3A1C; --tpx: #C9DBA4; --tf: #49281A; --tfx: #F2C1A2; --tv: #1D3546; --tvx: #B4D6EC; }
  body { background: #0A0907; }
  .top { background: radial-gradient(1000px 640px at 88% 10%, #4A350D, transparent 70%), #0A0907; }
  .route { border-color: #8A6A2A; background: rgba(15, 12, 6, .82); }
  .card, .list, .akut, .mc, .bfacts div, .bgroup, .bthink, .ev, .qq, .wk, .kplan fieldset, .dx-pick, .gh, .dr, .cal, .tl .what, .cs:not(.open) .shead { box-shadow: 0 0 0 1px #2E2617; }
  .cs:not(.open) .shead:hover { box-shadow: 0 0 0 2px var(--brass) inset; }
  .quote, .do, .calc, .ak-first, .bpurp, .dr-side, .dx-card { background: linear-gradient(150deg, #33260C, #17110700 75%), #171108; box-shadow: 0 0 0 1px #5B4820; }
  .chap { background: radial-gradient(900px 420px at 85% 0, #4A350D, transparent 72%), #120E07; border-block: 1px solid #5B4820; }
  .chap h2, h2.t { color: #F6F0E1; }
  .tl .what::before { box-shadow: 0 0 0 4px #0A0907; }
  input[type="checkbox"], input[type="radio"] { accent-color: #E5B24A !important; }
  .stog, .snext .btn, .addf .btn { background: var(--brass); color: var(--onb); }
  .cs.open .stog { background: transparent; color: var(--ftx); border-color: #5B4820; }
  .qb button[aria-pressed="true"], .tabs button[aria-selected="true"], .btabs button[aria-selected="true"], .dx-sc button[aria-pressed="true"], .dx-len button[aria-pressed="true"], .bo button[aria-pressed="true"], .jump a:hover, .jump a.on { background: var(--brass); color: var(--onb); border-color: var(--brass); }
  .dx-sc button[aria-pressed="true"] small { color: var(--onb); }
  .jump a.on b, .jump a:hover b { background: var(--onb); color: var(--brass); }
  .btn.ghost, .back, .facts span, .chap-steps a { border-color: #6B5526; }
  footer { border-top: 1px solid #2E2617; }
}
'''
def gor(f,nav):
    s=open(f,encoding='utf-8').read(); a=s.index('<style'); a=s.index('>',a)+1; b=s.index('</style>'); css=s[a:b]; assert 'svart och guld' not in css
    j=css.index('}',css.index(':root {')); rot=css[:j]+'''  /* text på guld, text i skogsgrönt, text i rost, vita ytor och märken */
  --onb: #171004; --ftx: #1E3326; --rtx: #B5562F; --surf: #fff; --varn: #FBE6DC; --blatx: #2C6B8F; --jump: rgba(229,234,223,.94);
  --tk: #F3E6C4; --tkx: #6B4E1A; --tp: #DCE8DC; --tpx: #24442C; --tf: #EBDDD2; --tfx: #6B3A20; --tv: #E2E9F3; --tvx: #2C4A6B;
'''; rest=css[j:]
    def regel(m):
        r=m.group(0)
        if re.search(r'background(-color)?:\s*var\(--brass\)',r): r=re.sub(r'(?<![-\w])color:\s*var\(--coal\)','color: var(--onb)',r)
        r=re.sub(r'(?<![-\w])color:\s*var\(--forest\)','color: var(--ftx)',r); r=re.sub(r'border-color:\s*var\(--forest\)','border-color: var(--ftx)',r); r=re.sub(r'(?<![-\w])color:\s*var\(--rust\)','color: var(--rtx)',r)
        r=re.sub(r'(background(?:-color)?):\s*#fff\b',r'\1: var(--surf)',r)
        return r
    rest=re.sub(r'\{[^{}]*\}',regel,rest)
    for x,y in(('#FBE6DC','var(--varn)'),('rgba(229,234,223,.94)','var(--jump)'),('#F3E6C4','var(--tk)'),('#6B4E1A','var(--tkx)'),('#DCE8DC','var(--tp)'),('#24442C','var(--tpx)'),('#EBDDD2','var(--tf)'),('#6B3A20','var(--tfx)'),('#E2E9F3','var(--tv)'),('#2C4A6B','var(--tvx)'),('#2C6B8F','var(--blatx)')): assert x in rest,x; rest=rest.replace(x,y)
    rest=rest.replace('.hero-list .arw { color: var(--coal); }','.hero-list .arw { color: var(--onb); }').replace('box-shadow: 0 0 0 4px var(--lichen)','box-shadow: 0 0 0 4px var(--lichen)')
    rest=re.sub(r'(\.dr > b \{)',r'\1 color: var(--onb);',rest)
    # den lilla vita pricken i akutknappen
    rest=re.sub(r'(\.akutbtn \.dot \{[^}]*)var\(--surf\)',r'\1#fff',rest)
    mcss,mhtml=nav
    s=s[:a]+rot+rest+SKARM+mcss+'@media print { .sidmeny { display: none !important; } }\n'+s[b:]
    h=s.index('</style>'); t=s[h:]
    t=t.replace('var(--rust)">','var(--rtx)">').replace('"#1E3326"','"#0A0907"').replace('"#D4A537"','"#E5B24A"').replace('"#F1E3A4"','"#F4ECDD"').replace('background:#34513B','background:#5F7040')
    t=t.replace('<body>','<body>'+mhtml,1); s=s[:h]+t
    s=s.replace('name="theme-color" content="#1E3326"','name="theme-color" content="#0A0907"'); open(f,'w',encoding='utf-8').write(s)
g=open('galleri/index.html',encoding='utf-8').read()
i=g.index('/* menyn överst, samma på alla sidor */'); mc=g[i:g.index('</style>')]; i=g.index('\n<nav class="sidmeny"'); mh=g[i:g.index('</script>',i)+10]
for f in('guide/index.html','guide/en/index.html'): gor(f,(mc,mh))

# Efter granskning 29 dec (redan inlagt i sidorna): svaga texter och en utskrift som gick att läsa.
# Se blocket "Efter granskning" sist i sidornas <style>.
