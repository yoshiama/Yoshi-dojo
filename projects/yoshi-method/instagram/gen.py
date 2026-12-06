import json
slides=[
 dict(n=0,k="",es="Tu cuerpo es una casa",ja="体は家",sub_es="El método de Yoshi en 4 capas",sub_ja="YOSHI METHOD の4つの層",body_es="",body_ja=""),
 dict(n=1,k="1 · El terreno",name="ZEN",role_es="la mente",ja="土地　禅（心）",body_es="No esforzarse.<br>Date cuenta, y el cuerpo<br>se suelta solo.",body_ja="頑張らない。気づけば、体はゆるむ"),
 dict(n=2,k="2 · Los planos",name="HIDEN",role_es="el mapa del cuerpo",ja="設計図　秘伝（体の地図）",body_es="El brazo nace del centro del pecho.<br>La pierna, de la base de la espalda.<br>No estás rígido: tu mapa es viejo.",body_ja="腕は胸の真ん中から、脚は腰の一番下から。<br>体が硬いのではなく、地図が古いだけ"),
 dict(n=3,k="3 · Las columnas",name="SAMURAI RESET",role_es="el tronco",ja="柱　サムライリセット（体幹）",body_es="Costillas y pelvis.<br>Moverse desde los huesos,<br>como un bebé que gatea.",body_ja="肋骨と骨盤。ハイハイする赤ちゃんのように、骨で動く"),
 dict(n=4,k="4 · Puertas y ventanas",name="TREATMENT",role_es="brazos y piernas",ja="窓とドア　トリートメント（手足）",body_es="Dos huesos en el antebrazo,<br>dos en la pierna.<br>Cuando se mueven juntos, todo se abre.",body_ja="前腕に2本、すねに2本の骨。一緒に動けば、体はひらく"),
 dict(n=5),
]
INK="#1f1d1a"; ACC="#b4432e"; GRAY="#cfc8bc"
def house(active, scale=1.0, labels=False):
    c=lambda i: (ACC if active in (i,0) and active!=0 else (INK if active==0 else GRAY))
    w=lambda i: (7 if active==i else 4)
    s=f'''<svg viewBox="0 0 600 520" width="{int(600*scale)}" height="{int(520*scale)}" xmlns="http://www.w3.org/2000/svg" fill="none" stroke-linecap="round" stroke-linejoin="round">
    <!-- 1 ground -->
    <path d="M20 450 H580" stroke="{c(1)}" stroke-width="{w(1)+2}"/>
    <path d="M50 478 H140 M190 478 H300 M350 478 H450 M490 478 H560 M90 500 H200 M260 500 H400" stroke="{c(1)}" stroke-width="{w(1)-1}"/>
    <!-- 2 blueprint: dashed outline + grid -->
    <path d="M110 450 V230 L300 90 L490 230 V450" stroke="{c(2)}" stroke-width="{w(2)-1}" stroke-dasharray="14 12"/>
    <path d="M110 340 H490 M300 230 V450" stroke="{c(2)}" stroke-width="2" stroke-dasharray="6 10"/>
    <!-- 3 pillars and beams -->
    <path d="M140 450 V235 M460 450 V235 M300 450 V115" stroke="{c(3)}" stroke-width="{w(3)+3}"/>
    <path d="M125 235 H475 M80 252 L300 80 L520 252" stroke="{c(3)}" stroke-width="{w(3)+1}"/>
    <!-- 4 door and windows -->
    <rect x="335" y="330" width="80" height="120" rx="4" stroke="{c(4)}" stroke-width="{w(4)}"/>
    <circle cx="400" cy="392" r="5" fill="{c(4)}" stroke="none"/>
    <rect x="175" y="285" width="85" height="70" rx="4" stroke="{c(4)}" stroke-width="{w(4)}"/>
    <path d="M217 285 V355 M175 320 H260" stroke="{c(4)}" stroke-width="{max(2,w(4)-3)}"/>
    </svg>'''
    return s
css=f'''
@import url('https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@400;600&family=Noto+Sans+JP:wght@400;500&family=Cormorant+Garamond:wght@500;600&family=Inter:wght@400;500;600&display=swap');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#f5f0e6;color:{INK};font-family:'Inter','IPAPGothic',sans-serif;position:relative;overflow:hidden}}
.paper{{position:absolute;inset:0;background:radial-gradient(ellipse at 30% 20%,#faf6ee 0%,#f2ece0 70%,#ebe3d4 100%)}}
.frame{{position:absolute;inset:48px;border:1.5px solid #d9d0c0}}
.wrap{{position:absolute;inset:0;padding:110px 90px 170px;display:flex;flex-direction:column;align-items:center;text-align:center}}
.jp{{font-family:'Noto Serif JP','IPAPGothic',serif}}
.serif{{font-family:'Cormorant Garamond',serif}}
.kicker{{font-size:30px;letter-spacing:.18em;text-transform:uppercase;color:{ACC};font-weight:600}}
.name{{font-family:'Cormorant Garamond',serif;font-size:96px;font-weight:600;letter-spacing:.04em;margin-top:18px;line-height:1}}
.role{{font-size:34px;color:#6b645a;margin-top:14px;font-style:italic;font-family:'Cormorant Garamond',serif}}
.ja{{font-family:'Noto Serif JP','IPAPGothic',serif;font-size:32px;margin-top:16px;color:#4a453e}}
.body{{font-size:38px;line-height:1.45;margin-top:auto;font-weight:500}}
.bodyja{{font-family:'Noto Sans JP','IPAPGothic',sans-serif;font-size:26px;line-height:1.6;color:#6b645a;margin-top:22px}}
.foot{{position:absolute;bottom:78px;left:0;right:0;text-align:center;font-size:24px;letter-spacing:.2em;color:#8a8275}}
.dots{{position:absolute;bottom:95px;left:0;right:0;display:flex;justify-content:center;gap:14px}}
.dots i{{width:12px;height:12px;border-radius:50%;background:#d3cabb;display:block}}
.dots i.on{{background:{ACC}}}
'''
def dots(n):
    return '<div class="dots">'+''.join(f'<i class="{"on" if i==n else ""}"></i>' for i in range(6))+'</div>'
for s in slides:
    n=s['n']
    if n==0:
        inner=f'''<div class="kicker">Clínica de Yoshi · Madrid</div>
        <div class="name" style="font-size:112px;margin-top:40px">{s["es"]}</div>
        <div class="jp" style="font-size:52px;margin-top:22px;font-weight:600">{s["ja"]}</div>
        <div style="margin-top:50px">{house(0,1.0)}</div>
        <div style="font-size:36px;margin-top:30px;font-weight:500">{s["sub_es"]}</div>
        <div class="ja" style="font-size:28px">{s["sub_ja"]}　→</div>'''
        # legend
    elif n==5:
        inner=f'''<img src="zen.png" style="width:300px;margin-top:40px;opacity:.95">
        <div class="name" style="font-size:62px;margin-top:70px;line-height:1.2">El hospital apaga el fuego.<br><span style="color:{ACC}">Nosotros construimos la casa.</span></div>
        <div class="ja" style="font-size:34px;margin-top:40px">病院は消防隊、YOSHIクリニックは家づくり</div>
        <div style="margin-top:auto;font-size:30px;line-height:1.7;letter-spacing:.06em">Tierra · Planos · Columnas · Puertas<br><span class="jp" style="font-size:26px;color:#6b645a">禅 · 秘伝 · サムライリセット · トリートメント</span></div>
        <div style="margin-top:40px;font-size:34px;font-weight:600;letter-spacing:.08em">@yoshishiatsu</div>'''
    else:
        extra = f'<img src="zen.png" style="position:absolute;right:90px;top:300px;width:200px;opacity:.9">' if n==1 else ''
        inner=f'''<div class="kicker">{s["k"]}</div>
        <div class="name">{s["name"]}</div>
        <div class="role">{s["role_es"]}</div>
        <div class="ja">{s["ja"]}</div>
        <div style="margin-top:40px">{house(n,1.0)}</div>
        <div class="body">{s["body_es"]}</div>
        <div class="bodyja">{s["body_ja"]}</div>'''
        inner=extra+inner
    html=f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="paper"></div><div class="frame"></div><div class="wrap">{inner}</div>{dots(n)}</body></html>'
    open(f's{n+1}.html','w',encoding='utf-8').write(html)
