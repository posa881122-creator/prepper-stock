import asyncio;from playwright.async_api import async_playwright
T=dict(sv=('Ha koll på ditt förråd','Gratis app för mat, vatten och utrustning hemma. Fungerar utan internet.'),en=('Keep track of your supplies','Free app for food, water and gear at home. Works without internet.'))
async def m():
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page(viewport=dict(width=1200,height=480))
        for l,(h,t) in T.items():
            open('/home/claude/film/gal/r.html','w').write(f'''<meta charset=utf-8><style>@font-face{{font-family:C;src:url(fonts/BarlowCondensed-Bold.woff)}}@font-face{{font-family:B;src:url(fonts/Barlow-Medium.woff)}}*{{box-sizing:border-box}}body{{margin:0;height:480px;overflow:hidden;position:relative;background:radial-gradient(800px 520px at 88% 30%,#6a4a10,transparent 72%),#0A0907;color:#F4ECDD;font:33px/1.3 B;box-shadow:inset 0 0 0 3px #8A6A2A}}
.t{{position:absolute;left:56px;top:48px;width:700px}}.b{{display:flex;gap:16px;align-items:center;font:700 34px C;letter-spacing:1.500px}}.b img{{width:58px;border-radius:13px}}h1{{font:700 78px/.98 C;color:#E5B24A;margin:26px 0 14px;text-wrap:balance}}p{{margin:0;color:#DCD0B6;text-wrap:balance}}.f{{position:absolute;left:56px;bottom:38px;font-size:26px;color:#E5B24A}}
.p{{position:absolute;right:70px;top:46px;width:310px;padding:4px;border-radius:46px;background:linear-gradient(150deg,#F1D08A,#6d5320 35%,#B98F3C 70%,#3f3013)}}.p div{{border:10px solid #000;border-radius:43px;overflow:hidden}}.p img{{display:block;width:100%}}</style><div class=t><div class=b><img src="../partners/prov/img/ikon.png">PREPPER STOCK</div><h1>{h}</h1><p>{t}</p></div><div class=f>Google Play {"och" if l=="sv" else "and"} App Store</div><div class=p><div><img src="../partners/prov/img/{l}-start.webp"></div></div>''')
            await p.goto('http://127.0.0.1:8130/gal/r.html');await p.evaluate('document.fonts.ready');await p.wait_for_timeout(200);await p.screenshot(path=f'/home/claude/prepper-stock/partners/ruta/prepper-stock-{l}.png')
        await b.close()
asyncio.run(m())
