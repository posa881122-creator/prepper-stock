import asyncio,os,sys,base64
from playwright.async_api import async_playwright
from PIL import Image
S='http://127.0.0.1:8130/'
T=dict(koppar='#0C0806,#70340F,#4A220A',mossa='#0A0C07,#26300F,#3c4a16',grafit='#111315,#7A3A08,#2C3A46',eld='#0B0B12,#6E1F0C,#0C4672',coyote='#0D0B08,#563F20,#3A2B16',signal='#10130B,#72260F,#37451B',guld='#0B0906,#5a3f0c,#3A2A08')
def scr(l,n):
    if n.startswith('p:'): return f'{S}partners/prov/img/{l}-{n[2:]}.webp'
    if n.startswith('t:'):
        n=n[2:]; sv,en=(n.split('/')+[n])[:2]; return f'{S}{"trsv" if l=="sv" else "tr"}/f{sv if l=="sv" else en}.jpg'
    return f'{S}{"frsv" if l=="sv" else "fr"}/{n}.jpg'
def ph(l,n,w,x,y,r=0,z=1,h=0):
    b=round(w*.034); H=f'height:{h}px;' if h else ''
    return f'<div class=ph style="width:{w}px;left:{x}px;top:{y}px;transform:rotate({r}deg);z-index:{z};padding:{b*.35}px;border-radius:{w*.145}px"><div style="border:{b}px solid #000;border-radius:{w*.135}px;overflow:hidden;{H}"><img src="{scr(l,n)}"></div></div>'
# filnamn sv/en, tema, rubrik (vit|guld), rad, layout, skärmar
P=[
(('01 Ha koll när det gäller','01 Be ready when it matters'),'koppar',('Ha koll.<br>När det <i>gäller.</i>','Be ready.<br>When it <i>matters.</i>'),('Mat, vatten och utrustning, samlat i telefonen.','Food, water and gear, all in your phone.'),'hel',['p:start']),
(('02 Från kaos till kontroll','02 From chaos to control'),'mossa',('Från kaos<br><i>till kontroll</i>','From chaos<br><i>to control</i>'),('Varje sak med bild, antal och bäst före.','Every item with a photo, amount and best before date.'),'tva',['lager','vara']),
(('03 Allt på sin plats','03 Everything in its place'),'eld',('Allt på <i>sin plats</i>','Everything in <i>its place</i>'),('Hemma, i väskan eller i bilen.','At home, in the bag or in the car.'),'tre',['lager','bobin','t:028']),
(('04 Allt på ett ställe','04 All in one place'),'coyote',('Allt på <i>ett ställe</i>','All in <i>one place</i>'),('Lager, väskor, personer, dokument, platser och egna planer.','Stock, bags, people, documents, places and your own plans.'),'sex',['lager','bobin','t:034','t:037','plats','t:053/052']),
(('05 Hela din beredskap, en app','05 All your prep, one app'),'guld',('Hela din beredskap.<br><i>En app.</i>','All your prep.<br><i>One app.</i>'),('Fungerar utan internet. Inget konto, ingen reklam.','Works without internet. No account, no ads.'),'tre',['lager','start','shop']),
(('06 Inget går ut i smyg','06 Nothing expires unnoticed'),'signal',('Inget går ut <i>i smyg</i>','Nothing expires <i>unnoticed</i>'),('Du väljer hur långt innan appen ska påminna.','You choose how early the app reminds you.'),'tva',['vara','t:075/074']),
(('07 Sök, hitta, klart','07 Search, find, done'),'guld',('Sök. Hitta. <i>Klart.</i>','Search. Find. <i>Done.</i>'),('Ett ord räcker för att söka i hela appen.','One word searches the whole app.'),'en',['t:005']),
(('08 Vet var det finns','08 Always know where it is'),'grafit',('Vet var <i>det finns</i>','Always know <i>where it is</i>'),('Öppna väskan eller bilen och se vad som ligger där.','Open the bag or the car and see what is inside.'),'tva',['bobin','t:028']),
(('09 Hur länge klarar du dig','09 Your supplies in days'),'koppar',('Hur länge<br><i>klarar du dig?</i>','Your supplies<br><i>in days</i>'),('Appen räknar ut hur många dagar maten och vattnet räcker.','The app works out how many days your food and water last.'),'dagar',['p:start']),
(('10 När strömmen går','10 When the power goes out'),'guld',('När <i>strömmen går</i>','When the <i>power goes out</i>'),('Din egen plan, steg för steg. Även utan internet.','Your own plan, step by step. Even without internet.'),'stad',['t:053/052']),
(('11 Bug out bag','11 Whats in your bag'),'eld',('Vad ligger<br><i>i väskan?</i>','What is<br><i>in your bag?</i>'),('Se varje sak med bild och antal, och när väskan kontrollerades.','See every item with photo and amount, and when you last checked the bag.'),'en',['bobin']),
(('12 Gratis och Pro','12 Pro, no limits'),'guld',('Börja gratis.<br><i>Lås upp allt.</i>','Start free.<br><i>Unlock it all.</i>'),('',''),'pro',[]),
(('13 Familjesynk','13 Family Sync'),'signal',('Samma lager i<br><i>hela familjen</i>','The same stock for<br><i>the whole family</i>'),('Mellan Android och iPhone. Gratis för alla.','Between Android and iPhone. Free for everyone.'),'tva',['syA0','syB1']),
]
PRO=dict(sv=(('Gratis','0 kr',['Upp till 20 varor','1 väska, 1 bil och 1 vapenskåp','1 bild per sak','Påminnelser','Säkerhetskopia','Familjesynk','11 språk']),('Pro','99 kr, ett engångsköp',['Obegränsat med varor','Obegränsat med väskor och bilar','Automatisk inköpslista','Lägg en hel väska i bilen','Egna fält och egna flikar','Alla 80 teman','Listor som PDF och Excel'])),
 en=(('Free','No cost',['Up to 20 items','1 bag, 1 car and 1 gun safe','1 photo per item','Reminders','Backup','Family Sync','11 languages']),('Pro','One-time purchase',['Unlimited items','Unlimited bags and cars','Automatic shopping list','Put a whole bag in the car','Custom fields and tabs','All 80 themes','Lists as PDF and Excel'])))
CSS='''@font-face{font-family:C;src:url(http://127.0.0.1:8130/gal/fonts/BarlowCondensed-Bold.woff)}@font-face{font-family:B;src:url(http://127.0.0.1:8130/gal/fonts/Barlow-Medium.woff)}
*{box-sizing:border-box}body{margin:0;width:1600px;height:2000px;overflow:hidden;position:relative;color:#F4ECDD;font:40px/1.35 B}
h1{font:700 190px/.95 C;letter-spacing:-1px;margin:0;text-wrap:balance}h1 i{font-style:normal;color:#E5B24A}p{margin:28px 0 0;color:#DCD0B6;font-size:50px;text-wrap:balance}
.br{position:absolute;left:90px;top:80px;display:flex;gap:20px;align-items:center;font:700 44px C;letter-spacing:2px}.br img{width:66px;border-radius:15px}
.tx{position:absolute;left:90px;right:90px;top:200px;z-index:5}.ph{position:absolute;background:linear-gradient(150deg,#F1D08A,#6d5320 35%,#B98F3C 70%,#3f3013);box-shadow:0 50px 110px #000c}.ph img{display:block;width:100%}
.ft{position:absolute;inset:auto 0 0;height:230px;z-index:20;background:linear-gradient(transparent,#070604 62%);display:flex;align-items:flex-end;justify-content:space-between;padding:0 90px 54px;font-size:36px;color:#E5B24A}.ft span:last-child{color:#F4ECDD}
.k{border:2px solid #51421F;border-radius:44px;padding:56px 50px;background:#14110B}.k.p{border-color:#E5B24A;background:linear-gradient(160deg,#4A350D,#17110a 60%)}.k h2{font:700 100px/1 C;margin:0;color:#E5B24A}.k b{display:block;font:500 38px B;margin:12px 0 36px}.k li{list-style:none;padding:17px 0;border-top:1px solid #51421F;font-size:37px;line-height:1.25}.k ul{margin:0;padding:0}
'''
def sida(l,p):
    fn,t,h,r,lay,s=p;j=0 if l=='sv' else 1;a,b,c=T[t].split(',');x='';pos=''
    if lay=='hel': pos='right:auto;width:720px;top:520px'; x=ph(l,s[0],640,850,110,0,3)
    elif lay=='en': x=ph(l,s[0],820,390,650,0,3)
    elif lay=='tva': x=ph(l,s[0],690,120,680,-4,3)+ph(l,s[1],690,790,790,4,4)
    elif lay=='tre': x=ph(l,s[0],560,40,840,-6,2)+ph(l,s[2],560,1000,840,6,2)+ph(l,s[1],640,480,690,0,4)
    elif lay=='sex': x=''.join(ph(l,n,430,95+i%3*490,640+i//3*650,0,3,600) for i,n in enumerate(s))
    elif lay=='dagar': x='<div id=cut></div>'
    elif lay=='stad':
        import random;random.seed(4);q=0;hus=''
        while q<1600:
            w=random.randint(110,210);hh=random.randint(420,860);hus+=f'<div style="position:absolute;left:{q}px;bottom:0;width:{w}px;height:{hh}px;background:linear-gradient(#17130c,#0b0906);border-top:2px solid #2c2416">'+''.join(f'<i style="position:absolute;left:{18+m%3*(w-36)/3:.0f}px;top:{34+m//3*62}px;width:22px;height:32px;background:{"#1f1a11"}"></i>' for m in range((hh//62-1)*3))+'</div>';q+=w+6
        x=hus+'<i style="position:absolute;left:110px;top:1430px;width:54px;height:74px;background:#FFC65C;box-shadow:0 0 90px 30px #ffb03c88"></i>'+ph(l,s[0],760,420,640,0,3)
    elif lay=='pro':
        x='<div style="position:absolute;left:90px;right:90px;top:640px;display:grid;grid-template-columns:1fr 1.1fr;gap:36px;align-items:start">'+''.join(f'<div class="k {"p" if i else ""}"><h2>{k[0]}</h2><b>{k[1]}</b><ul>'+''.join(f'<li>{e}</li>' for e in k[2])+'</ul></div>' for i,k in enumerate(PRO[l]))+'</div>'
    if lay=='dagar': x=f'<img src="{S}gal/{l}-dagar.png" style="position:absolute;left:270px;top:740px;width:1060px;height:auto;border-radius:52px;box-shadow:0 0 0 5px #B98F3C,0 50px 120px #000">'
    return f'<!doctype html><meta charset=utf-8><style>{CSS}body{{background:radial-gradient(1300px 1100px at 100% 8%,{b},transparent 70%),radial-gradient(1200px 1000px at 0 92%,{c},transparent 70%),{a}}}</style><div class=br><img src="http://127.0.0.1:8141/img/ikon-192.png">PREPPER STOCK</div><div class=tx style="{pos}"><h1>{h[j]}</h1><p>{r[j]}</p></div>{x}<div class=ft><span>Google Play {"och" if l=="sv" else "and"} App Store</span><span>prepperstock.se</span></div>'
async def m():
    vill=sys.argv[1:]
    async with async_playwright() as pw:
        b=await pw.chromium.launch()
        for l in('sv','en'):
            os.makedirs(f'ut/{l}',exist_ok=True)
            for p in P:
                if vill and p[0][0][:2] not in vill: continue
                g=await b.new_page(viewport=dict(width=1600,height=2000));g.on('response',lambda r:print('404',r.url) if r.status>=400 else 0)
                open('s.html','w').write(sida(l,p));await g.goto(S+'gal/s.html');await g.evaluate('document.fonts.ready');await g.wait_for_timeout(200);await g.evaluate('''hel=>{if(hel)return;const b=document.querySelector('.tx').getBoundingClientRect().bottom+50,e=[...document.querySelectorAll('.ph,body>img,body>div[style*=grid]')].filter(x=>!x.closest('.tx'));const m=Math.min(...e.map(x=>x.getBoundingClientRect().top)),d=Math.max(0,b-m);e.forEach(x=>x.style.top=(parseFloat(x.style.top)+d)+'px')}''',p[4]=='hel')
                f=f'ut/{l}/{p[0][l=="en"]}.png';await g.screenshot(path=f);await g.close()
        await b.close()
    for l in('sv','en'):
        fs=[f'ut/{l}/{p[0][l=="en"]}.png' for p in P];I=Image.new('RGB',(1960,1050*1))
        for i,f in enumerate(fs):
            if os.path.exists(f): I.paste(Image.open(f).convert('RGB').resize((276,345)),(i%7*280,i//7*350))
        I.crop((0,0,1960,700)).save(f'/tmp/g{l}.jpg',quality=90)
if __name__=='__main__':asyncio.run(m())
