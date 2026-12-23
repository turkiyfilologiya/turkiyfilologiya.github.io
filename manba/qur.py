"""jurnal.json dan saytni quradi: python3 qur.py  ->  sayt/"""
import json,shutil,sys,unicodedata
from html import escape as e
from pathlib import Path
R=Path(__file__).parent; A=sys.argv[1:]; J=json.loads((R/(A[0] if A else 'jurnal.json')).read_text('utf8')); O=R/(A[1] if len(A)>1 else 'sayt')
shutil.rmtree(O,ignore_errors=True); (O/'maqola').mkdir(parents=True); (O/'son').mkdir(); (O/'malumot').mkdir()
shutil.copytree(R/'rasm',O/'rasm')
_pdf=[m['pdf'] for s in J['sonlar'] for m in s['maqolalar'] if m.get('pdf')]
if _pdf:
    (O/'pdf').mkdir()
    for x in _pdf: shutil.copy(R/'pdf'/x,O/'pdf'/x)
N=e(J['nom']); S=J['sonlar']; cur=S[-1]
allm=[(s,m) for s in S for m in s['maqolalar']]
namuna=lambda ms: any(m.get('namuna') for m in ms)
qor=lambda ms: any(m.get('qoralama') for m in ms)
bet=lambda m: '' if not m['bet'][0] else f"{m['bet'][0]}–{m['bet'][1]}-b."
tg=J['telegram'].lstrip('@')

# Qo'chqor shoxi naqshi
def naqsh(c): return "url(\"data:image/svg+xml,"+f"<svg xmlns='http://www.w3.org/2000/svg' width='72' height='36'><g fill='none' stroke='{c}' stroke-width='3' stroke-linecap='round'><path d='M36 32V17C36 3 17 3 17 15c0 8 11 8 11 1M36 17C36 3 55 3 55 15c0 8-11 8-11 1'/></g><path d='M0 11l7 7-7 7zM72 11l-7 7 7 7z' fill='{c}'/></svg>".replace('#','%23').replace('<','%3C').replace('>','%3E')+"\")"
GIRIH="url(\"data:image/svg+xml,"+"<svg xmlns='http://www.w3.org/2000/svg' width='120' height='120'><g fill='none' stroke='#e8c987' stroke-opacity='.085' stroke-width='1.3'><path d='M36 36H84V84H36Z'/><path d='M60 26L94 60L60 94L26 60Z'/><path d='M60 26V0M60 94V120M26 60H0M94 60H120M36 36L0 0M84 36L120 0M36 84L0 120M84 84L120 120'/></g></svg>".replace('#','%23').replace('<','%3C').replace('>','%3E')+"\")"
CSS=''':root{color-scheme:dark;--bg:#0c3b41;--ink:#eef6f5;--soft:#b9d2d1;--line:#2f6468;--teal:#07545c;--link:#8fe0df;--sand:#082c32;--sun:#f3b84c;--red:#b3202c}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:16px;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 "Source Sans 3",system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{font-family:"Source Serif 4",Georgia,serif;line-height:1.1;margin:0;text-wrap:balance}
h1{font-size:clamp(36px,5vw,52px)}h2{font-size:clamp(28px,3.6vw,40px)}h3{font-size:21px;line-height:1.28}
p{margin:0;max-width:66ch}a{color:var(--link)}:focus-visible{outline:3px solid var(--sun);outline-offset:3px}
.bosh{background-image:GIRIH1}.band{padding:clamp(44px,6vw,84px) max(5vw,16px)}.in{max-width:1180px;margin:auto}.sand{background:var(--sand)}
.teal{background:var(--teal);color:#fff}.teal a{color:#fff}
.naqsh{height:72px;background:#08393c url(rasm/naqsh.webp) center/183.33px 72px repeat-x}
.btn{display:inline-flex;align-items:center;min-height:50px;padding:0 26px;background:var(--red);color:#fff!important;text-decoration:none;font-weight:600;border-radius:3px;transition:background .2s}.btn:hover{background:#8f1722}
.tl{display:inline-flex;align-self:center;border:1px solid #ffffff80;border-radius:3px;overflow:hidden}.tl a,.tl b{display:inline-flex;align-items:center;min-height:34px;padding:0 10px;font-size:14px;font-weight:600}.tl b{background:#fff;color:#07545c}
.note{color:var(--soft);font-size:15px}
.top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:0 28px;padding:14px 0}
.logo{display:flex;align-items:center;gap:12px;min-height:44px;text-decoration:none;font:700 19px/1.1 "Source Serif 4",Georgia,serif}.logo img{width:52px;height:52px;flex:none}
nav{display:flex;flex-wrap:wrap;gap:0 18px}nav a{display:inline-flex;align-items:center;min-height:44px;text-decoration:none;font-weight:600;font-size:16px;box-shadow:inset 0 0 0 transparent}nav a:hover{text-decoration:underline;text-decoration-color:var(--sun);text-decoration-thickness:3px;text-underline-offset:7px}
.hero{position:relative;overflow:clip;padding:0 max(5vw,16px);background:#08292e}
.hero .in{position:relative;z-index:1;min-height:clamp(600px,50vw,760px);display:flex;flex-direction:column}
.hero::after{content:"";position:absolute;inset:0;background:radial-gradient(ellipse 46% 62% at 50% 52%,#08292e 35%,#08292e00 100%),linear-gradient(#08292ef2,#08292eb3 11%,#08292e00 30%)}
.dar{position:absolute;top:0;height:100%;width:36%;object-fit:cover;object-position:left center;-webkit-mask:linear-gradient(90deg,#000 45%,#0000);mask:linear-gradient(90deg,#000 45%,#0000)}.chap{left:0}.ong{right:0;transform:scaleX(-1)}
.lead{margin:auto;padding:28px 0 60px;display:grid;justify-items:center;text-align:center;gap:20px}.lead p{font-size:20px;line-height:1.5;max-width:46ch}.lead .belgi{width:104px;height:104px}
.hikmat{margin:6px 0;display:grid;gap:8px;justify-items:center}.lead .hikmat p{font-family:"Playfair Display",Georgia,serif;font-style:italic;font-weight:500;font-size:clamp(23px,2.7vw,35px);line-height:1.3;max-width:none}.hikmat cite{font-style:normal;font-size:17px;color:#cfe0de}
.nom{font-family:"Playfair Display","Source Serif 4",Georgia,serif;font-weight:700;text-transform:uppercase;line-height:1.08;margin:0;display:grid;gap:.16em;justify-items:center;max-width:none}.nom b,.nom i{font-style:normal;font-weight:700;background:linear-gradient(#fffaf0 20%,#f0d08a);-webkit-background-clip:text;background-clip:text;color:transparent}.nom b{font-size:clamp(36px,6.2vw,88px);letter-spacing:.01em}:lang(ru) .nom b{font-size:clamp(36px,4.7vw,68px)}.nom i{font-size:clamp(24px,3.5vw,48px);letter-spacing:.16em;margin-right:-.16em}
.lead .tur{display:flex;align-items:center;gap:18px;color:#f0d08a;font-weight:600;font-size:clamp(15px,1.5vw,19px);letter-spacing:.14em;text-transform:uppercase;max-width:none}.tur::before,.tur::after{content:"";width:clamp(24px,7vw,96px);height:1px;background:#d9b878}
.sun{color:var(--sun);font-weight:600}
.issue{display:grid;grid-template-columns:260px minmax(0,1fr);gap:32px 56px;align-items:start}
.cover{display:block;width:100%;max-width:260px;height:auto;border-radius:2px 5px 5px 2px;box-shadow:0 0 0 1px #e8c98759,0 18px 40px #03181c99}
.art{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 24px;padding:24px 0;border-top:1px solid var(--line)}.art:last-child{border-bottom:1px solid var(--line)}
.art .m{display:grid;gap:7px}.art p.note{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:3;overflow:hidden}.art h3 a{color:inherit;text-decoration:none}.art h3 a:hover{text-decoration:underline;text-decoration-color:var(--sun);text-underline-offset:4px}.art .b{text-align:right}.tag{color:var(--sun);font-weight:600;font-size:15px}
.qabul{padding-top:26px;display:grid;gap:22px;justify-items:start}.qabul .spec{width:100%}.qabul .kat{font-size:clamp(20px,2.2vw,26px);line-height:1.35}
.pdfb{justify-self:start;display:inline-flex;align-items:center;gap:9px;min-height:44px;padding:0 20px;margin-top:6px;background:var(--red);color:#fff;text-decoration:none;font-weight:600;border-radius:3px;transition:background .2s}.pdfb:hover{background:#8f1722}
.tillar{background:var(--sand);padding:16px max(5vw,16px)}.tillar .in{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px 28px}.tillar ul{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:10px 26px}.tillar li{display:flex;align-items:center;gap:9px;margin:0;font-weight:600;font-size:16px}.tillar img{width:32px;height:24px;border-radius:3px;box-shadow:0 0 0 1px #0002;display:block}
.head{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:8px 24px;margin-bottom:26px}
.years{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:40px 36px}.years a{display:grid;gap:12px;text-decoration:none;font-weight:600}
.three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:44px 40px;margin-top:34px}.three svg{width:64px;height:64px;display:block;margin-bottom:16px}.three h3{font-size:25px;margin-bottom:10px}
.two{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:44px 64px}.two>div{display:grid;gap:18px;align-content:start}
ul,ol{margin:0;padding-left:20px}li{overflow-wrap:anywhere;margin:9px 0;max-width:64ch}li::marker{color:var(--sun)}
.spec{margin:0;display:grid}.spec div{display:grid;grid-template-columns:140px minmax(0,1fr);gap:4px 20px;padding:13px 0;border-top:1px solid var(--line)}.spec dt{font-weight:600}.spec dd{margin:0}
.steps{list-style:none;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));margin-top:40px;position:relative}.steps li{margin:0;padding:34px 24px 0 0;position:relative}
.steps li::before{content:"";position:absolute;left:0;right:0;top:8px;height:3px;background:#ffffff59}.steps li:last-child::before{display:none}.steps li::after{content:"";position:absolute;left:0;top:0;width:19px;height:19px;background:var(--sun);transform:rotate(45deg) scale(.8)}
.steps b{display:block;font:700 25px/1.2 "Source Serif 4",Georgia,serif;margin-bottom:8px}
.board{margin:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 36px}.board div{padding:18px 0;border-top:1px solid var(--line)}.board dt{font-weight:600}.board dd{overflow-wrap:anywhere;margin:0;color:var(--soft)}
.teal .board div{border-color:#ffffff4d}.teal .board dd{color:#cfe5e5}
.info{display:grid;gap:18px;max-width:760px}.info h2{font-size:27px;margin-top:16px}
.paper{display:grid;grid-template-columns:minmax(0,1fr) 270px;gap:44px 72px;align-items:start}.paper>div{display:grid;gap:22px}.paper h1{font-size:clamp(30px,4vw,46px)}.paper h2{font-size:27px;margin-top:10px}.paper aside{display:grid;gap:20px}.box{background:var(--sand);padding:22px 24px;border-radius:3px}
@media(max-width:860px){.issue{grid-template-columns:190px minmax(0,1fr);gap:28px 32px}.three{grid-template-columns:repeat(2,minmax(0,1fr));gap:34px 28px}.three h3{font-size:22px}.steps{grid-template-columns:repeat(2,minmax(0,1fr));gap:34px 0}.steps li:nth-child(2)::before{display:none}.board{grid-template-columns:repeat(2,minmax(0,1fr))}.paper,.two{grid-template-columns:minmax(0,1fr)}.paper aside{grid-template-columns:190px minmax(0,1fr);align-items:start}}
@media(min-width:901px) and (max-width:1240px){.logo{font-size:16px;gap:10px}nav{gap:0 12px}nav a{font-size:14.5px}.tl a,.tl b{padding:0 8px;font-size:13px}.top{gap:0 12px;flex-wrap:nowrap}nav{flex-wrap:nowrap}nav a,.logo{white-space:nowrap}}
@media(max-width:900px){.hero .in{min-height:0}.lead{padding:34px 0 48px}.dar{width:50%;opacity:.5}.lead p{font-size:18px}.hero::after{background:radial-gradient(ellipse 80% 50% at 50% 56%,#08292ee6 30%,#08292e80 100%)}}
@media(max-width:640px){.issue,.three{grid-template-columns:minmax(0,1fr)}.issue .cover{max-width:200px}nav{gap:0 18px}.spec div{grid-template-columns:minmax(0,1fr)}}
@media(max-width:460px){.steps,.board,.paper aside{grid-template-columns:minmax(0,1fr)}.steps li::before{display:none}.art{grid-template-columns:minmax(0,1fr)}.art .b{text-align:left}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
'''.replace('NAQSH1',naqsh('#f3e2c7')).replace('GIRIH1',GIRIH)
(O/'sayt.css').write_text(CSS,'utf8')

import hashlib
VER=hashlib.md5(CSS.encode()).hexdigest()[:8]
F='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;1,500&family=Source+Serif+4:wght@600;700&family=Source+Sans+3:wght@400;600&family=Noto+Sans+Old+Turkic&display=swap">'
def page(title,body,up='',extra='',cls='',lang='uz'):
    return f'<!DOCTYPE html>\n<html lang="{lang}">\n<head>\n<meta charset="utf-8">\n<title>{title}</title>\n{extra}<meta name="viewport" content="width=device-width,initial-scale=1">\n<link rel="icon" type="image/png" href="{up}rasm/belgi-64.png">\n{F}\n<link rel="stylesheet" href="{up}sayt.css?v={VER}">\n</head>\n<body{cls}>\n{body}\n</body>\n</html>\n'
LOGO=lambda up: f'<img src="{up}rasm/belgi.webp" width="52" height="52" alt="">'
def tillar(cur,up): return '<span class="tl">'+''.join(f'<b aria-current="true">{k.upper()}</b>' if k==cur else f'<a lang="{k}" title="{t}" href="{up}{h}">{k.upper()}</a>' for k,t,h in [('uz','O‘zbekcha','index.html'),('ru','Русский','ru/index.html'),('en','English','en/index.html')])+'</span>'
def top(up='',home=False):
    h='' if home else up+'index.html'
    links=''.join(f'<a href="{u}">{t}</a>' for u,t in [(h+'#son','Yangi son'),(up+'arxiv.html','Arxiv'),(h+'#talablar','Mualliflarga'),(h+'#taqriz','Taqriz'),(h+'#tahririyat','Tahririyat'),(h+'#aloqa','Aloqa')])+tillar('uz',up)
    return f'<div class="top"><a class="logo" href="{up}index.html">{LOGO(up)}{N}</a><nav aria-label="Bo‘limlar">{links}</nav></div>'
con=''.join(f'<div><dt>{a}</dt><dd>{b or c}</dd></div>' for a,b,c in [('Elektron pochta',J['email'] and f'<a href="mailto:{e(J["email"])}">{e(J["email"])}</a>','Tez orada'),('Telegram',tg and f'<a href="https://t.me/{e(tg)}">@{e(tg)}</a>','Tez orada'),('ISSN',e(J['issn']),'Hali olinmagan')])
INFO=[('oquvchilarga','O‘quvchilarga'),('mualliflarga','Mualliflarga'),('kutubxonachilarga','Kutubxonachilarga')]
def foot(up=''): return f'<div class="naqsh"></div><footer class="band teal" id="aloqa"><div class="in"><div class="head"><h2>Aloqa</h2></div><dl class="board">{con}</dl><h3 style="margin:36px 0 6px;font-size:25px">Ma’lumot</h3><nav aria-label="Ma’lumot">{"".join(f'<a href="{up}malumot/{k}.html">{t}</a>' for k,t in INFO)}</nav></div></footer>'
def sub(up,body): return f'<header class="teal" style="padding:0 max(5vw,16px)"><div class="in">{top(up)}</div></header><main class="band"><div class="in">{body}</div></main>{foot(up)}'

# "türk bitig": ustunlar o'ngdan chapga o'qiladi
def runes(xt,xb,y,step,size,fill):
    t=''.join(f'<text x="{x}" y="{y+i*step}">{unicodedata.lookup("OLD TURKIC LETTER ORKHON "+n)}</text>' for x,ns in [(xt,['AET','OE','AER','AEK']),(xb,['AEB','I','AET','AEG'])] for i,n in enumerate(ns))
    return f'<g font-family="Noto Sans Old Turkic" font-size="{size}" text-anchor="middle" fill="{fill}">{t}</g>'
SCENE='<img class="dar chap" src="rasm/darvoza.webp" width="766" height="1000" alt=""><img class="dar ong" src="rasm/darvoza.webp" width="766" height="1000" alt="">'
def cover(s,up=''):
    if s.get('muqova'): return f'<img class="cover" src="{up}rasm/{e(s["muqova"])}" width="780" height="1040" alt="{s["yil"]}-yil {s["son"]}-son muqovasi">'
    w=J['nom'].split(); k=(len(w)+1)//2; l=[' '.join(w[:k]),' '.join(w[k:])]
    horns=''.join(f'<path transform="translate({x} 4)" d="M14 14V8C14 1 6 1 6 7c0 3 4 3 4 0M14 8C14 1 22 1 22 7c0 3-4 3-4 0"/>' for x in range(3,220,28))
    return f'''<svg class="cover" viewBox="0 0 230 325" role="img" aria-label="{s['yil']}-yil {s['son']}-son muqovasi"><rect width="230" height="325" fill="#00545d"/><rect width="230" height="22" fill="#b3202c"/><g fill="none" stroke="#f3e2c7" stroke-width="1.8" stroke-linecap="round">{horns}</g><circle cx="166" cy="182" r="40" fill="#f3b84c"/><path d="M0 262L38 236L74 254L120 226L168 256L230 222V325H0Z" fill="#2f8f91"/><path d="M0 284Q80 262 150 276T230 268V325H0Z" fill="#003a41"/><path d="M158 170Q170 174 171 188L176 292H164Z" fill="#a17747"/><path d="M78 292L84 170Q86 144 122 143Q156 144 158 170L164 292Z" fill="#f0d8ae"/><path d="M64 290H188L194 306H58Z" fill="#b98f58"/>{runes(138,104,186,28,25,'#6d3b22')}<g fill="#fff" font-family="Source Serif 4,Georgia,serif" font-weight="700" font-size="23"><text x="18" y="56">{e(l[0])}</text><text x="18" y="82">{e(l[1])}</text></g><text x="18" y="109" fill="#f3b84c" font-family="Source Sans 3,sans-serif" font-weight="600" font-size="15">{s['yil']}-yil, {s['son']}-son</text><path d="M7 0V325" stroke="#0003" stroke-width="2"/></svg>'''
def spec3(z): return '<dl class="spec">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in z)+'</dl>'
def pdft(m,up): return f'<a class="pdfb" href="{up}pdf/{e(m["pdf"])}" target="_blank" rel="noopener" aria-label="PDF: {e(m["sarlavha"])}"><svg width="18" height="20" viewBox="0 0 18 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true"><path d="M2 1h9l5 5v13H2zM11 1v5h5M9 9v6M6 12.500l3 3 3-3"/></svg>PDF</a>' if m.get('pdf') else ''
def row(m,up=''): return f'''<article class="art"><div class="m"><span class="tag">{e(m['bolim'])}</span><h3><a href="{up}maqola/{m['id']}.html">{e(m['sarlavha'])}</a></h3><span>{e(', '.join(m['mualliflar']))}</span><p class="note">{e(m['annotatsiya'])}</p>{pdft(m,up)}</div><span class="note b">{bet(m)}</span></article>'''
QABUL='<div class="qabul"><p class="kat">Birinchi son uchun maqolalar qabul qilinmoqda.</p>'+spec3([('Qabul muddati','2027-yil 15-yanvargacha'),('Nashr','2027-yil yanvar oyi oxirida, keyin oyiga bir marta'),('To‘lov','80 000 so‘m, bitta maqola uchun. Faqat maqola taqrizdan o‘tib, qabul qilingandan keyin to‘lanadi')])+(f'<a class="btn" href="https://t.me/{e(tg)}">Maqola yuborish</a>')+'</div>'
def issue(s,up='',h='h2'): return f'''<div class="issue">{cover(s,up)}<div><div class="head"><{h}>{s['yil']}-yil, {s['son']}-son</{h}><span class="note">{e(s.get('holat',''))}</span></div>{''.join(row(m,up) for m in s['maqolalar']) or QABUL}</div></div>'''
NOTE='<p class="note" style="margin-bottom:22px">Quyidagi maqolalar ko‘rinish uchun namuna, haqiqiy nashr emas.</p>'
QNOTE=NOTE.replace('Quyidagi maqolalar ko‘rinish uchun namuna, haqiqiy nashr emas.','Quyidagi maqolalar nashrga tayyorlanmoqda.')
assert QNOTE!=NOTE
izoh=lambda ms: '' if not ms else NOTE if namuna(ms) else QNOTE if qor(ms) else ''
SEND=f'https://t.me/{e(tg)}' if tg else '#aloqa'
ic=lambda d:f'<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M32 1L63 32L32 63L1 32Z" fill="#0f747e"/><g fill="none" stroke="#f3e2c7" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{d}</g></svg>'
yon=''.join(f'<div>{ic(d)}<h3>{a}</h3><p>{b}</p></div>' for a,b,d in [
 ('Tilshunoslik', 'Fonetika, leksikologiya, grammatika, uslubiyat va hozirgi turkiy tillar masalalari.', '<path d="M18 23H46V39H33L25 46V39H18ZM25 31H39"/>'),
 ('Qiyosiy tilshunoslik va tarjima', 'Turkiy tillarni o‘zaro va boshqa tillar bilan qiyoslash, tipologiya, badiiy va ilmiy tarjima.', '<path d="M17 27H45L39 21M47 38H19L25 44"/>'),
 ('Frazeologiya va paremiologiya', 'Turg‘un birikmalar, maqol va matallar, ularning ma’nosi, tuzilishi va qiyosiy tahlili.', '<path d="M27 25H18V34H27V25ZM27 34Q27 40 20 42M45 25H36V34H45V25ZM45 34Q45 40 38 42"/>'),
 ('Lingvokulturologiya', 'Til va madaniyat, milliy qadriyatlar, urf-odatlar va dunyoqarashning tildagi ifodasi.', '<path d="M32 17V47M17 32H47M32 17Q21 32 32 47M32 17Q43 32 32 47"/><circle cx="32" cy="32" r="15"/>'),
 ('Til tarixi va dialektologiya', 'Yozma yodgorliklar, tarixiy grammatika, etimologiya, sheva va lahjalar.', '<path d="M22 47V24Q22 17 32 17Q42 17 42 24V47ZM28 26H36M28 33H36M28 40H36"/>'),
 ('Onomastika va leksikografiya', 'Kishi va joy nomlari, terminlar, lug‘at tuzish, elektron lug‘at va til korpuslari.', '<path d="M18 19H41V45H18ZM41 23H46V29H41M41 33H46V39H41M25 38L29.500 26L34 38M27 34H32"/>'),
 ('Adabiyotshunoslik', 'Mumtoz va zamonaviy adabiyot, adabiyot nazariyasi, poetika va badiiy matn tahlili.', '<path d="M32 25V45M32 25Q25 20 17 22V42Q25 40 32 45Q39 40 47 42V22Q39 20 32 25"/>'),
 ('Folklorshunoslik', 'Doston, ertak, qo‘shiq va marosim folklori, turkiy xalqlar og‘zaki ijodi.', '<path d="M44 17L31 32M28 30Q19 30 19 38Q19 46 27 46Q35 46 35 37ZM41 16L46 21"/>'),
 ('Til o‘qitish metodikasi', 'Ona tili va adabiyot darslari, oliy ta’limda til o‘qitish, o‘quv lug‘atlari va darsliklar.', '<path d="M15 28L32 20L49 28L32 36ZM22 32V41Q32 48 42 41V32M49 28V39"/>')])
spec=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in [('Fayl','Word, Times New Roman, 14 pt, oraliq 1,5'),('Hajmi','5–12 bet'),('Tuzilishi','Kirish, metodlar, natijalar, muhokama, xulosa (IMRAD)'),('Annotatsiya','150–200 so‘z, 5–8 ta kalit so‘z, o‘zbek va ingliz tillarida'),('Muallif','To‘liq ismi, ish yoki o‘qish joyi, elektron pochtasi, bo‘lsa ORCID raqami'),('Adabiyotlar','Matndagi har bir iqtibosning manbasi ro‘yxatda bo‘lishi shart')])
TIL=''.join(f'<li><img src="rasm/til/{k}.svg" width="32" height="24" alt="">{n}</li>' for k,n in [('uz','O‘zbek'),('qq','Qoraqalpoq'),('kz','Qozoq'),('kg','Qirg‘iz'),('tm','Turkman'),('tr','Turk'),('az','Ozarbayjon')])
board=''.join(f'<div><dt>{e(a)}</dt><dd>{e(b) or "Tasdiqlanmoqda"}</dd></div>' for a,b in J['tahririyat'])
ALT=''.join(f'<link rel="alternate" hreflang="{k}" href="{J["manzil"]}{h}">\n' for k,h in [('uz',''),('ru','ru/'),('en','en/')])
desc=f'{N} jurnalining sayti: yangi son maqolalari, yo‘nalishlar, mualliflar uchun talablar, taqriz tartibi, tahririyat va aloqa. To‘q feruza rangli, gumbaz, qo‘lyozma va bitiktosh rasmi tushirilgan ilmiy jurnal sahifasi.'
index=f'''<header class="hero teal"><div class="in">{top(home=True)}<div class="lead"><img class="belgi" src="rasm/belgi.webp" width="104" height="104" alt=""><h1 class="nom"><b>Turkiy filologiya</b> <i>masalalari</i></h1><p class="tur">Xalqaro ilmiy-elektron jurnal</p><blockquote class="hikmat"><p>“Tilda, fikrda, ishda birlik”</p><cite>Ismoil Gaspirali</cite></blockquote><a class="btn" href="{SEND}">Maqola yuborish</a></div></div>{SCENE}</header><div class="naqsh"></div>
<section class="tillar" aria-label="Jurnal o‘rganadigan tillar"><div class="in"><span>Turkiy tillar</span><ul>{TIL}</ul></div></section>
<main><section class="band" id="son"><div class="in">{izoh(cur['maqolalar'])}{issue(cur)}</div></section>
<section class="band sand"><div class="in"><h2>Qaysi mavzularni qabul qilamiz</h2><div class="three">{yon}</div></div></section>
<section class="band" id="talablar"><div class="in two"><div><h2>Maqolaga talablar</h2><dl class="spec">{spec}</dl></div><div><h2>Muallif nimani tasdiqlaydi</h2><ul><li>Maqola uning o‘z ishi va boshqa jurnalga yuborilmagan.</li><li>Hammualliflarning barchasi nashrga rozi.</li><li>Sun’iy intellektdan foydalangan bo‘lsa, qayerda ishlatganini yozadi.</li><li>Maqola ochiq kirishda chiqadi, mualliflik huquqi muallifda qoladi.</li></ul></div></div></section>
<section class="band teal" id="taqriz"><div class="in"><h2>Maqola qanday yo‘ldan o‘tadi</h2><ol class="steps"><li><b>Qabul</b>Tahririyat maqolaning mavzusi va talablarga mosligini ko‘radi.</li><li><b>Tekshiruv</b>Matn antiplagiat dasturidan o‘tkaziladi.</li><li><b>Taqriz</b>Bosh muharrir yoki soha mutaxassisi 7–10 kunda yozma xulosa beradi. Muallif o‘z maqolasiga taqriz yozmaydi.</li><li><b>Nashr</b>Qabul qilingan maqola saytga va Zenodo bazasiga joylanadi, DOI oladi.</li></ol></div></section>
<section class="band" id="tahririyat"><div class="in"><div class="head"><h2>Tahririyat</h2></div><dl class="board">{board}</dl></div></section></main>{foot()}'''
(O/'index.html').write_text(page(N,index,extra=f'<meta name="claude:search" content="{desc}">\n<meta name="description" content="{desc}">\n{ALT}',cls=' class="bosh"'),'utf8')
for s in S:
    (O/'son'/f"{s['yil']}-{s['son']}.html").write_text(page(f"{N}, {s['yil']}-yil {s['son']}-son",sub('../',izoh(s['maqolalar'])+issue(s,'../','h1')),'../'),'utf8')
g=''.join(f'<a href="son/{s["yil"]}-{s["son"]}.html">{cover(s)}<span>{s["yil"]}-yil, {s["son"]}-son<br><span class="note">{str(len(s["maqolalar"]))+" ta maqola" if s["maqolalar"] else "Maqolalar qabul qilinmoqda"}</span></span></a>' for s in reversed(S))
(O/'arxiv.html').write_text(page(f'{N}, arxiv',sub('',f'<div class="head"><h1>Sonlar arxivi</h1></div><div class="years">{g}</div>')),'utf8')
for s,m in allm:
    t=e(m['sarlavha']); g=[('title',m['sarlavha'])]+[('author',a) for a in m['mualliflar']]+[('publication_date',m['sana']),('journal_title',J['nom']),('volume',s['yil']),('issue',s['son']),('firstpage',m['bet'][0]),('lastpage',m['bet'][1]),('language',m['til'])]
    if J['issn']: g.append(('issn',J['issn']))
    if m['doi']: g.append(('doi',m['doi']))
    if m['pdf']: g.append(('pdf_url',J['manzil']+'pdf/'+m['pdf']))
    meta='<meta name="robots" content="noindex">\n' if m.get('namuna') or m.get('qoralama') else ''.join(f'<meta name="citation_{k}" content="{e(str(v))}">\n' for k,v in g)
    doi=f'<a href="https://doi.org/{e(m["doi"])}">{e(m["doi"])}</a>' if m['doi'] else 'Nashrdan keyin beriladi'
    pdf=f'<a class="btn" style="justify-self:start" href="../pdf/{e(m["pdf"])}">PDF faylni ochish</a>' if m['pdf'] else ''
    refs='<h2>Adabiyotlar</h2><ol>'+''.join(f'<li>{e(r)}</li>' for r in m['adabiyotlar'])+'</ol>' if m['adabiyotlar'] else ''
    cite=f"{', '.join(m['mualliflar'])}. {m['sarlavha']} // {J['nom']}. – {s['yil']}. – № {s['son']}. – B. {m['bet'][0]}–{m['bet'][1]}."
    b=f'''<div class="paper"><div>{'<p class="note">Namuna maqola, haqiqiy nashr emas.</p>' if m.get('namuna') else '<p class="note">Nashrga tayyorlanmoqda.</p>' if m.get('qoralama') else ''}<span class="tag">{e(m['bolim'])}</span><h1>{t}</h1><p><b>{e(', '.join(m['mualliflar']))}</b><br><span class="note">{'<br>'.join(map(e,m['ish_joyi'].split(chr(10))))}</span></p>{pdf}<h2>Annotatsiya</h2><p>{e(m['annotatsiya'])}</p><p><b>Kalit so‘zlar:</b> {e(', '.join(m['kalit']))}</p>{f'<h2>Abstract</h2><p>{e(m["abstract"])}</p><p><b>Keywords:</b> {e(", ".join(m["keywords"]))}</p>' if m.get('abstract') else ''}{'' if m.get('qoralama') else f'<div class="box"><b>Iqtibos uchun</b><p>{e(cite)}</p></div>'}{refs}</div><aside><a href="../son/{s['yil']}-{s['son']}.html">{cover(s,'../')}</a><p><b>{s['yil']}-yil, {s['son']}-son</b><br>{'' if m.get('qoralama') else f"{m['bet'][0]}–{m['bet'][1]}-betlar<br>"}<b>DOI:</b> {doi}</p></aside></div>'''
    (O/'maqola'/f"{m['id']}.html").write_text(page(t,sub('../',b),'../',meta),'utf8')

T={'oquvchilarga':"""<p>Jurnaldagi barcha maqolalar ochiq. O‘qish va PDF faylni yuklab olish uchun ro‘yxatdan o‘tish ham, to‘lov ham kerak emas.</p>
<h2>Maqolani qanday topasiz</h2><ul><li>Eng so‘nggi maqolalar bosh sahifadagi <a href="../index.html#son">yangi son</a> bo‘limida.</li><li>Oldingi sonlar <a href="../arxiv.html">arxivda</a>, muqovasi bilan turadi.</li><li>Har bir maqola sahifasida annotatsiya, kalit so‘zlar va PDF bor.</li></ul>
<h2>Maqoladan foydalanish</h2><p>Iqtibos olsangiz, manbani ko‘rsating. Tayyor havola har bir maqola sahifasidagi “Iqtibos uchun” qismida yozilgan.</p>
<h2>Xato topsangiz</h2><p>Maqolada xato yoki manbasi ko‘rsatilmagan matn uchrasa, <a href="../index.html#aloqa">tahririyatga yozing</a>. Tahririyat tekshirib, kerak bo‘lsa tuzatish e’lon qiladi.</p>""",
'mualliflarga':"""<p>Jurnal tilshunoslik, adabiyotshunoslik, folklorshunoslik va til o‘qitish metodikasi bo‘yicha (jami to‘qqiz yo‘nalish) ilgari chop etilmagan maqolalarni qabul qiladi. Jurnal barcha mamlakatlardan mualliflar uchun ochiq.</p>
<h2>Yuborishdan oldin tekshiring</h2><ul><li>Maqola <a href="../index.html#talablar">talablarga</a> mos: hajmi, tuzilishi, annotatsiyasi.</li><li>Barcha hammualliflarning ismi va ish joyi to‘liq yozilgan.</li><li>Matndagi har bir iqtibosning manbasi ro‘yxatda bor.</li><li>Maqola boshqa jurnalda ko‘rib chiqilayotgani yo‘q.</li></ul>
<h2>Yuborgandan keyin</h2><p>Maqola antiplagiat tekshiruvi va taqrizdan o‘tadi. Taqriz xulosasi 7–10 kunda beriladi: qabul qilinadi, tuzatishga qaytariladi yoki rad etiladi. Batafsil: <a href="../index.html#taqriz">taqriz tartibi</a>.</p>
<h2>Huquq va to‘lov</h2><p>Mualliflik huquqi muallifda qoladi. Chiqqan maqolangizni o‘z sahifangizga yoki ResearchGate’ga joylashingiz mumkin. Birinchi son uchun to‘lov 80 000 so‘m, bitta maqola uchun, mualliflar soni nechta bo‘lishidan qat’i nazar. To‘lov faqat maqola taqrizdan o‘tib, qabul qilingandan keyin olinadi va taqriz natijasiga ta’sir qilmaydi.</p>""",
'kutubxonachilarga':"""<p>Kutubxonalar jurnalni o‘z elektron katalogiga va foydali manbalar ro‘yxatiga bepul qo‘shishi mumkin. Obuna yoki shartnoma talab qilinmaydi.</p>
<h2>Katalog uchun ma’lumot</h2><dl class="spec"><div><dt>Nomi</dt><dd>@N</dd></div><div><dt>Turi</dt><dd>Xalqaro ilmiy-elektron jurnal, ochiq kirish</dd></div><div><dt>Yo‘nalishi</dt><dd>Tilshunoslik; qiyosiy tilshunoslik va tarjima; frazeologiya va paremiologiya; lingvokulturologiya; til tarixi va dialektologiya; onomastika va leksikografiya; adabiyotshunoslik; folklorshunoslik; til o‘qitish metodikasi</dd></div><div><dt>Davriyligi</dt><dd>Oyiga bir marta</dd></div><div><dt>ISSN</dt><dd>@I</dd></div><div><dt>Sonlari</dt><dd><a href="../arxiv.html">Arxiv sahifasi</a></dd></div></dl>
<h2>Saqlanishi</h2><p>Nashr etilgan maqolalar saytdan tashqari Zenodo bazasiga ham joylanadi va DOI oladi. Shu tufayli sayt manzili o‘zgarsa ham, maqolani DOI orqali topish mumkin.</p>"""}
for k,t in INFO:
    x=T[k].replace('@N',N).replace('@I',e(J['issn']) or 'Hali olinmagan')
    (O/'malumot'/f'{k}.html').write_text(page(f'{t}, {N}',sub('../',f'<div class="info"><h1>{t}</h1>{x}</div>'),'../'),'utf8')

# Inglizcha va ruscha bosh sahifalar
import re as _re
icons=_re.findall(r'<svg viewBox="0 0 64 64".*?</svg>',yon)
X={'en':dict(t='Problems of Turkic Philology',nav=['Current issue','For authors','Peer review','Editorial board','Contact'],
 h='<i>Problems of</i> <b>Turkic Philology</b>',tur='International scholarly online journal',q=('“Unity in language, thought and action”','Ismail Gasprinsky (Gaspıralı)'),btn='Submit an article',
 alt='A blue-domed monument, an old manuscript, an inscribed stone and an online journal page',tl='Turkic languages',til=['Uzbek','Karakalpak','Kazakh','Kyrgyz','Turkmen','Turkish','Azerbaijani'],
 iss=f"Issue {cur['son']}, {cur['yil']}",cov=f"Cover of issue {cur['son']}, {cur['yil']}",prep='The journal is open to authors from all countries. Articles for the first issue are accepted until 15 January 2027, and the issue comes out at the end of January. The fee is 80,000 UZS per article, payable only after the article is reviewed and accepted. Each published article will have its own page with an English abstract, keywords, a DOI and a free PDF.',uz='The journal’s Uzbek title is',
 pub='What we publish',yon=[('Linguistics', 'Phonetics, lexicology, grammar, stylistics and current issues of the modern Turkic languages.'),('Comparative linguistics and translation', 'Turkic languages compared with one another and with other languages, typology, literary and academic translation.'),('Phraseology and paremiology', 'Idioms, proverbs and sayings: their meaning, structure and comparative analysis.'),('Linguoculturology', 'Language and culture: how national values, customs and world view are expressed in language.'),('Language history and dialectology', 'Written monuments, historical grammar, etymology and dialects.'),('Onomastics and lexicography', 'Personal and place names, terminology, dictionary making, electronic dictionaries and corpora.'),('Literary studies', 'Classical and modern literature, literary theory, poetics and textual analysis.'),('Folklore studies', 'Epics, tales, songs and ritual folklore, the oral tradition of the Turkic peoples.'),('Language teaching', 'Teaching the mother tongue and literature, university language teaching, learner’s dictionaries and textbooks.')],
 gl='Author guidelines',spec=[('File','Word, Times New Roman, 14 pt, 1.5 line spacing'),('Length','5–12 pages'),('Structure','Introduction, methods, results, discussion, conclusion (IMRaD)'),('Abstract','150–200 words with 5–8 keywords, in Uzbek and English'),('Author','Full name, affiliation, email and, if available, ORCID iD'),('References','Every source cited in the text must appear in the reference list')],
 conf='What authors confirm',cl=['The article is their own work and is not under review elsewhere.','All co-authors agree to its publication.','Any use of artificial intelligence is stated in the article.','The article will be open access, and copyright stays with the author.'],
 rev='How an article is reviewed',st=[('Submission','The editors check the topic and the guidelines.'),('Similarity check','The text is run through plagiarism detection software.'),('Peer review','The editor-in-chief or a specialist in the field gives a written report within 7–10 days. Authors never review their own articles.'),('Publication','The accepted article goes online here and on Zenodo, and receives a DOI.')],
 bd='Editorial board',roles=['Editor-in-chief','Executive secretary','Uzbek linguistics','Karakalpak linguistics','Literary studies','Language teaching'],tbc='To be confirmed',tarkib={4:'Alisher Bobojanov, PhD in Philology, lecturer at the Department of Uzbek Language and Literature, Berdakh Karakalpak State University (reviewer)'},bm='Olimjon Urazboyev, independent researcher, assistant lecturer at the Department of Uzbek Linguistics, Berdakh Karakalpak State University',
 ct='Contact',cd=['Email','Telegram','ISSN','Not yet assigned'],adr='Nukus, Republic of Karakalpakstan, Uzbekistan',
 desc='Problems of Turkic Philology (Turkiy filologiya masalalari), an open access online journal from Nukus, Uzbekistan: scope, author guidelines, peer review, editorial board and contact details.'),
'ru':dict(t='Вопросы тюркской филологии',nav=['Выпуск','Авторам','Рецензия','Редколлегия','Контакты'],
 h='<i>Вопросы</i> <b>тюркской филологии</b>',tur='Международный научный электронный журнал',q=('«Единство в языке, мыслях и делах»','Исмаил Гаспринский (Гаспралы)'),btn='Отправить статью',
 alt='Памятник с голубым куполом, старинная рукопись, камень с надписью и страница электронного журнала',tl='Тюркские языки',til=['Узбекский','Каракалпакский','Казахский','Киргизский','Туркменский','Турецкий','Азербайджанский'],
 iss=f"{cur['yil']} год, выпуск {cur['son']}",cov=f"Обложка выпуска {cur['son']} за {cur['yil']} год",prep='Журнал открыт для авторов из всех стран. Статьи в первый выпуск принимаются до 15 января 2027 года, выпуск выйдет в конце января. Стоимость публикации 80 000 сумов за статью, оплата только после рецензирования и принятия статьи. У каждой опубликованной статьи будет своя страница с аннотацией, ключевыми словами, DOI и бесплатным PDF.',uz='Название журнала на узбекском языке:',
 pub='Какие статьи мы принимаем',yon=[('Языкознание', 'Фонетика, лексикология, грамматика, стилистика и вопросы современных тюркских языков.'),('Сопоставительное языкознание и перевод', 'Сопоставление тюркских языков между собой и с другими языками, типология, художественный и научный перевод.'),('Фразеология и паремиология', 'Устойчивые сочетания, пословицы и поговорки: значение, структура, сопоставительный анализ.'),('Лингвокультурология', 'Язык и культура: национальные ценности, обычаи и мировоззрение в языке.'),('История языка и диалектология', 'Письменные памятники, историческая грамматика, этимология, говоры и диалекты.'),('Ономастика и лексикография', 'Личные имена и топонимы, терминология, составление словарей, электронные словари и корпусы.'),('Литературоведение', 'Классическая и современная литература, теория литературы, поэтика, анализ художественного текста.'),('Фольклористика', 'Эпос, сказки, песни и обрядовый фольклор, устное творчество тюркских народов.'),('Методика преподавания языков', 'Уроки родного языка и литературы, преподавание языков в вузе, учебные словари и учебники.')],
 gl='Требования к статье',spec=[('Файл','Word, Times New Roman, 14 pt, интервал 1,5'),('Объём','5–12 страниц'),('Структура','Введение, методы, результаты, обсуждение, заключение (IMRAD)'),('Аннотация','150–200 слов и 5–8 ключевых слов на узбекском и английском языках'),('Автор','Полное имя, место работы или учёбы, электронная почта, при наличии ORCID'),('Литература','Каждый источник, цитируемый в тексте, должен быть в списке литературы')],
 conf='Что подтверждает автор',cl=['Статья является его собственной работой и не подана в другой журнал.','Все соавторы согласны на публикацию.','Если использовался искусственный интеллект, в статье указано, где именно.','Статья выходит в открытом доступе, авторские права остаются у автора.'],
 rev='Какой путь проходит статья',st=[('Приём','Редакция проверяет тему и соответствие требованиям.'),('Проверка','Текст проверяется в системе антиплагиата.'),('Рецензия','Главный редактор или специалист в данной области даёт письменное заключение за 7–10 дней. Авторы не рецензируют собственные статьи.'),('Публикация','Принятая статья размещается на сайте и в Zenodo и получает DOI.')],
 bd='Редколлегия',roles=['Главный редактор','Ответственный секретарь','Узбекское языкознание','Каракалпакское языкознание','Литературоведение','Методика преподавания языков'],tbc='Утверждается',tarkib={4:'Бобожанов Алишер Абдулла угли, доктор философии (PhD) по филологическим наукам, преподаватель кафедры узбекского языка и литературы Каракалпакского государственного университета имени Бердаха (рецензент)'},bm='Уразбоев Олимжон Рустам угли, самостоятельный соискатель, ассистент кафедры узбекского языкознания Каракалпакского государственного университета имени Бердаха',
 ct='Контакты',cd=['Электронная почта','Telegram','ISSN','Ещё не присвоен'],adr='Нукус, Республика Каракалпакстан, Узбекистан',
 desc='«Вопросы тюркской филологии» (Turkiy filologiya masalalari), научный электронный журнал открытого доступа, Нукус, Узбекистан: тематика, требования к статьям, рецензирование, редколлегия и контакты.')}
ID=['issue','authors','review','board','contact']
def chet(k,d):
    (O/k).mkdir()
    dl=lambda z:''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in z)
    tp=f'<div class="top"><a class="logo" href="index.html">{LOGO("../")}{d["t"]}</a><nav aria-label="{d["t"]}">'+''.join(f'<a href="#{i}">{t}</a>' for i,t in zip(ID,d['nav']))+tillar(k,'../')+'</nav></div>'
    assert len(d['roles'])==len(J['tahririyat'])
    sc=SCENE.replace('rasm/','../rasm/');
    cv=_re.sub(r'alt="[^"]*"',f'alt="{d["cov"]}"',cover(cur,'../'))
    b=f'''<header class="hero teal"><div class="in">{tp}<div class="lead"><img class="belgi" src="../rasm/belgi.webp" width="104" height="104" alt=""><h1 class="nom">{d['h']}</h1><p class="tur">{d['tur']}</p><blockquote class="hikmat"><p>{d['q'][0]}</p><cite>{d['q'][1]}</cite></blockquote><a class="btn" href="{SEND if tg else '#contact'}">{d['btn']}</a></div></div>{sc}</header><div class="naqsh"></div>
<section class="tillar" aria-label="{d['tl']}"><div class="in"><span>{d['tl']}</span><ul>{''.join(f'<li><img src="../rasm/til/{f}.svg" width="32" height="24" alt="">{n}</li>' for f,n in zip(['uz','qq','kz','kg','tm','tr','az'],d['til']))}</ul></div></section>
<main><section class="band" id="issue"><div class="in"><div class="issue">{cv}<div class="info"><h2 style="margin:0;font-size:clamp(28px,3.6vw,40px)">{d['iss']}</h2><p>{d['prep']}</p><p>{d['uz']} <i lang="uz">{N}</i>.</p></div></div></div></section>
<section class="band sand"><div class="in"><h2>{d['pub']}</h2><div class="three">{''.join(f'<div>{i}<h3>{a}</h3><p>{c}</p></div>' for i,(a,c) in zip(icons,d['yon']))}</div></div></section>
<section class="band" id="authors"><div class="in two"><div><h2>{d['gl']}</h2><dl class="spec">{dl(d['spec'])}</dl></div><div><h2>{d['conf']}</h2><ul>{''.join(f'<li>{x}</li>' for x in d['cl'])}</ul></div></div></section>
<section class="band teal" id="review"><div class="in"><h2>{d['rev']}</h2><ol class="steps">{''.join(f'<li><b>{a}</b>{c}</li>' for a,c in d['st'])}</ol></div></section>
<section class="band" id="board"><div class="in"><div class="head"><h2>{d['bd']}</h2></div><dl class="board">{dl([(a,(e(d['bm'] if i==0 else d['tarkib'].get(i,x[1])) if x[1] else d['tbc'])) for i,(a,x) in enumerate(zip(d['roles'],J['tahririyat']))])}</dl></div></section></main>
<div class="naqsh"></div><footer class="band teal" id="contact"><div class="in"><div class="head"><h2>{d['ct']}</h2></div><dl class="board">{dl([(d['cd'][0],f'<a href="mailto:{e(J["email"])}">{e(J["email"])}</a>'),(d['cd'][1],f'<a href="https://t.me/{e(tg)}">@{e(tg)}</a>'),(d['cd'][2],e(J['issn']) or d['cd'][3])])}</dl><p style="margin-top:28px">{d['adr']}</p></div></footer>'''
    (O/k/'index.html').write_text(page(d['t'],b,'../',extra=f'<meta name="description" content="{d["desc"]}">\n{ALT}',cls=' class="bosh"',lang=k),'utf8')
for k,d in X.items(): chet(k,d)
