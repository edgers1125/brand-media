"""MedPlace B2B Meta ads: square 1080x1080, vertical 1080x1920, horizontal 1200x628.
MedPlace design system only (warm white, orange, teal, Bricolage Grotesque + DM Sans).
Run: python3 build.py (needs playwright + chrome)."""
import pathlib
from playwright.sync_api import sync_playwright

SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
FONTS = "../../../brand/fonts/"
LOGO = "../../../brand/logos/medplace.svg"
PHONE, EMAIL = "0995 156 0801", "davemedplace@gmail.com"

CSS = f"""
@font-face{{font-family:B;font-weight:700;src:url({FONTS}bricolage-grotesque-latin-700-normal.woff2)}}
@font-face{{font-family:B;font-weight:800;src:url({FONTS}bricolage-grotesque-latin-800-normal.woff2)}}
@font-face{{font-family:D;font-weight:400;src:url({FONTS}dm-sans-latin-400-normal.woff2)}}
@font-face{{font-family:D;font-weight:500;src:url({FONTS}dm-sans-latin-500-normal.woff2)}}
@font-face{{font-family:D;font-weight:700;src:url({FONTS}dm-sans-latin-700-normal.woff2)}}
:root{{--surface:#fff9f0;--raised:#fff;--teal-s:#e0f4ef;--sun:#ffe8cc;--ink:#1f2a2e;--muted:#55646a;--or:#f58220;--on-or:#2b1a0a;--or-deep:#a84a00;--teal:#17a589;--teal-deep:#0e6f5c;--line:#eadfcf;--mx:64px}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{overflow:hidden;font-family:D,sans-serif;color:var(--ink);background:var(--surface)}}
.page{{display:flex;flex-direction:column;position:relative;overflow:hidden}}
.hd{{display:flex;justify-content:space-between;align-items:center;padding:var(--pt) var(--mx) 20px;flex:none;position:relative;z-index:2}}
.hd img{{height:124px}}
.chip{{display:inline-flex;align-items:center;gap:10px;border-radius:999px;font-weight:700;font-size:22px;padding:10px 22px;background:var(--teal-s);color:var(--teal-deep)}}
.chip.or{{background:var(--or);color:var(--on-or)}}
.chip.sun{{background:var(--sun);color:var(--or-deep)}}
.h{{font-family:B;font-weight:800;line-height:.98;letter-spacing:-.01em}}
.h em{{font-style:normal;color:var(--or-deep)}}
.h .tl{{color:var(--teal-deep)}}
.sub{{font-size:30px;line-height:1.35;color:var(--muted);margin-top:18px}}
.main{{flex:1 1 auto;padding:10px var(--mx) 30px;display:flex;flex-direction:column;justify-content:space-evenly;position:relative;z-index:2}}
.card{{background:var(--raised);border-radius:28px;box-shadow:0 6px 0 var(--line);padding:28px}}
.li{{display:flex;align-items:center;gap:16px;font-weight:700;font-size:29px}}
.dot{{flex:none;width:40px;height:40px;border-radius:50%;background:var(--teal);display:flex;align-items:center;justify-content:center}}
.dot svg{{width:22px;height:22px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
.tile{{background:var(--raised);border-radius:20px;padding:22px 20px;font-weight:700;font-size:27px;display:flex;align-items:center;gap:14px;box-shadow:0 5px 0 var(--line)}}
.blob{{position:absolute;border-radius:50%;z-index:1}}
.wave{{flex:none;height:70px;display:block;width:100%;position:relative;z-index:2}}
.ft{{background:var(--teal-s);padding:26px var(--mx) var(--pb);flex:none;position:relative;z-index:2}}
.ft .r{{display:flex;justify-content:space-between;align-items:center;gap:20px}}
.ft .lab{{font-weight:700;font-size:19px;letter-spacing:.12em;text-transform:uppercase;color:var(--teal-deep)}}
.ft .ph{{font-family:B;font-weight:800;font-size:56px;line-height:1.05;color:var(--ink)}}
.ft .em{{font-size:22px;color:var(--muted);margin-top:4px}}
.btn{{background:var(--or);color:var(--on-or);font-weight:700;font-size:26px;border-radius:16px;padding:16px 28px;box-shadow:0 5px 0 var(--or-deep);white-space:nowrap}}
.ft .ch{{display:flex;gap:10px;margin-top:16px}}
.ft .ch span{{background:var(--raised);border:2px solid var(--line);border-radius:999px;font-weight:700;font-size:19px;padding:6px 16px;color:var(--ink)}}
.frame{{border-radius:44px;overflow:hidden;background:var(--raised);box-shadow:0 8px 0 var(--line)}}
.frame img{{width:100%;height:100%;object-fit:cover;display:block}}
.form .fld{{border:2px solid var(--line);border-radius:14px;padding:16px 20px;font-size:25px;color:var(--muted);margin-bottom:12px;background:#fff}}
body.sq .hd img{{height:110px}} body.sq .ft{{padding-top:20px}} body.sq .ft .ph{{font-size:48px}} body.sq .ft .ch{{display:none}}
body.sq .sub{{font-size:26px;margin-top:12px}} body.sq .li{{font-size:26px}} body.sq .tile{{padding:16px 18px;font-size:24px}}
body.sq .card{{padding:22px}} body.sq .wave{{height:50px}} body.sq .form .fld{{padding:11px 18px;font-size:22px;margin-bottom:9px}}
body.story .hd img{{height:170px}} body.story .sub{{font-size:34px}} body.story .chip{{font-size:26px;padding:12px 26px}} body.story .chip.sun{{font-size:32px!important;padding:18px 32px!important}} body.story .li{{font-size:32px}} body.story .tile{{padding:30px 22px;font-size:30px}} body.story .card{{padding:36px}}
"""

CHK = '<span class="dot"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" stroke="#fff" stroke-width="3.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'
WAVE = '<svg class="wave" viewBox="0 0 1080 70" preserveAspectRatio="none"><path d="M0 40 C180 0 360 0 540 30 C720 60 900 70 1080 25 L1080 70 L0 70Z" fill="#e0f4ef"/><path d="M0 52 C200 20 380 22 560 44 C740 66 920 64 1080 40" stroke="#17a589" stroke-width="6" fill="none"/></svg>'

def foot(btn="Chat with us", style="wave"):
    if style == "wave":
        return f"""{WAVE}<div class="ft"><div class="r"><div><div class="lab">Call or text MedPlace</div><div class="ph">{PHONE}</div><div class="em">{EMAIL}</div></div><div class="btn">{btn}</div></div></div>"""
    bg, fg, lab, bt = {"orange": ("var(--or)", "var(--on-or)", "var(--on-or)", "background:#fff;color:var(--ink);box-shadow:0 5px 0 var(--or-deep)"),
                       "deep": ("var(--teal-deep)", "#fff", "#e0f4ef", ""),
                       "sun": ("var(--sun)", "var(--ink)", "var(--or-deep)", ""),
                       "card": ("transparent", "var(--ink)", "var(--teal-deep)", "")}[style]
    inner = f"""<div class="r"><div><div class="lab" style="color:{lab}">Call or text MedPlace</div><div class="ph" style="color:{fg}">{PHONE}</div><div class="em" style="color:{fg};opacity:.85">{EMAIL}</div></div><div class="btn" style="{bt}">{btn}</div></div>"""
    if style == "card":
        return f'<div style="padding:0 var(--mx) var(--pb);flex:none;position:relative;z-index:2"><div class="card ft" style="padding:24px 28px;background:#fff">{inner}</div></div>'
    return f'<div class="ft" style="background:{bg};padding-top:30px">{inner}</div>'

def head(chip, cls="", pill=False):
    logo = f'<img src="{LOGO}">' if not pill else f'<span style="background:#fff;border-radius:24px;padding:10px 16px;display:inline-block"><img src="{LOGO}" style="display:block"></span>'
    return f'<div class="hd">{logo}<span class="chip {cls}">{chip}</span></div>'

def li(items): return "".join(f'<div class="li">{CHK}{t}</div>' for t in items)

SIZES = {"sq": (1080, 1080, 40, 34), "story": (1080, 1920, 130, 124)}

# 1 Restock: teal ground, shelf grid, orange footer
def ad4(hs):
    tiles = "".join(f'<div class="tile" style="border-left:10px solid var(--or)">{t}<span class="chip sun" style="margin-left:auto;font-size:17px;padding:6px 14px">In stock</span></div>' for t in ["Face masks","Gloves","Cotton and alcohol","Syringes","IV sets","Gauze"])
    return f"""<style>.page{{background:var(--teal-s)}} .grid.one{{grid-template-columns:1fr}} body.story .grid.one{{gap:20px}}</style>
{head("Restock", "or", True)}
<div class="main"><div><div class="h" style="font-size:{hs}px">Running low?<br><span class="tl">Restock today.</span></div>
<div class="sub">Daily-use supplies for wards, clinics and offices.</div></div>
<div class="grid one">{tiles}</div></div>
{foot("Order now", "orange")}"""

# 2 Wheelchairs and beds: two rounded-diamond photo frames, card footer
def dia(img, d, pos="50% 60%", z=1, extra=""):
    return (f'<div style="width:{d}px;height:{d}px;border-radius:{int(d*0.16)}px;overflow:hidden;transform:rotate(45deg);box-shadow:0 10px 0 var(--line);border:10px solid #fff;position:relative;flex:none;z-index:{z};{extra}">'
            f'<img src="{img}" style="position:absolute;width:142%;height:142%;left:-21%;top:-21%;object-fit:cover;object-position:{pos};transform:rotate(-45deg)"></div>')

def pic(img, w, h, pos, rot=0, extra=""):
    return (f'<div style="width:{w}px;height:{h}px;border-radius:32px;overflow:hidden;border:10px solid #fff;box-shadow:0 10px 0 var(--line);flex:none;transform:rotate({rot}deg);{extra}">'
            f'<img src="{img}" style="width:100%;height:100%;object-fit:cover;object-position:{pos};display:block"></div>')

def ad3(hs, ph):
    bw, bh, ww, wh = ph
    return f"""<div class="blob" style="width:460px;height:460px;left:-160px;bottom:220px;background:var(--sun)"></div>
{head("Equipment")}
<div class="main" style="justify-content:space-between"><div style="display:flex;justify-content:center;align-items:flex-end;padding-top:10px">
{pic("bed-electric.jpg", bw, bh, "50% 75%", -2)}{pic("wheelchair-orange.jpg", ww, wh, "50% 55%", 3, f"margin-left:-{int(ww*0.12)}px;position:relative;z-index:2")}</div>
<div><div class="h" style="font-size:{hs}px">Wheelchairs and beds,<br><em>ready when you are.</em></div>
<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:22px"><span class="chip">Wheelchairs</span><span class="chip">Hospital beds</span><span class="chip">Walkers</span><span class="chip">Patient monitors</span></div></div></div>
{foot("Chat with us", "card")}"""

# 3 Sulit hospital: orange ground, white card, deep footer
def ad1(hs):
    return f"""<style>.page{{background:var(--or)}} .page .sub{{color:var(--on-or)}}</style>
<div class="blob" style="width:700px;height:700px;right:-260px;top:-260px;background:#ff9a3d"></div>
{head("Sulit for hospitals", "", True)}
<div class="main"><div><div class="h" style="font-size:{hs}px;color:var(--on-or)">Sulit supplies,<br>hospital-grade.</div>
<div class="sub">Everything your wards need, at prices that fit the budget.</div></div>
<div class="card" style="display:grid;gap:18px;box-shadow:0 8px 0 var(--or-deep)">{li(["Ward and OR consumables","Beds, wheelchairs and monitors","Repeat orders, same good price","Shipped anywhere in the PH"])}</div></div>
{foot("Chat with us", "deep")}"""

# 4 How much: chat bubbles
def ad6(hs):
    return f"""<style>.bub{{max-width:78%;border-radius:30px;padding:22px 28px;font-size:30px;font-weight:500;line-height:1.3}} .bub.in{{background:#fff;box-shadow:0 5px 0 var(--line);border-bottom-left-radius:8px}} .bub.out{{background:var(--or);color:var(--on-or);margin-left:auto;border-bottom-right-radius:8px;font-weight:700}} .bub small{{display:block;font-size:17px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;opacity:.7;margin-bottom:4px}} body.sq .bub{{font-size:25px;padding:16px 22px}} body.story .bub{{font-size:34px}}</style>
{head("Price check", "sun")}
<div class="main"><div class="h" style="font-size:{hs}px">How much?<br><em>Just ask.</em></div>
<div style="display:grid;gap:18px"><div class="bub in"><small>You</small>Hi! How much for 10 boxes of gloves and a wheelchair?</div>
<div class="bub out"><small>MedPlace</small>Here's our best price for your list. Want it shipped?</div>
<div class="bub in"><small>You</small>Yes please!</div></div></div>
{foot("Ask for price", "wave")}"""

# 5 Bulk tiers: sun ground, step bars, deep footer
def ad2(hs):
    bars = "".join(f'<div style="flex:1;height:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:stretch"><div style="font-weight:700;font-size:var(--tf);text-align:center;margin-bottom:10px;color:var(--or-deep)">{t}</div><div style="height:{h}%;background:{c};border-radius:22px 22px 8px 8px;box-shadow:0 6px 0 var(--or-deep)"></div></div>' for t,h,c in [("Per pack",38,"#ffc58a"),("Per box",66,"#ffa14a"),("Per carton",100,"var(--or)")])
    return f"""<style>.page{{background:var(--sun)}} .tiers{{--tf:26px;display:flex;gap:22px;align-items:flex-end;height:var(--th)}} body.sq .tiers{{--th:300px;--tf:22px}} body.story .tiers{{--th:640px;--tf:32px}}</style>
{head("Bulk deals", "or", True)}
<div class="main"><div><div class="h" style="font-size:{hs}px">More orders,<br><em>lower prices.</em></div>
<div class="sub">Bigger order, smaller price per piece.</div></div>
<div class="tiers">{bars}</div></div>
{foot("Ask for bulk price", "deep")}"""

# 6 Office clinic: clipboard checklist, orange footer
def ad5(hs):
    rows = "".join(f'<div style="display:flex;align-items:center;gap:18px;padding:14px 0;border-bottom:2px dashed var(--line);font-weight:700;font-size:var(--cf)"><span style="flex:none;width:40px;height:40px;border-radius:10px;border:4px solid var(--teal);display:flex;align-items:center;justify-content:center">{CHK.replace("dot","dot") if False else ""}<svg viewBox="0 0 24 24" style="width:26px"><path d="M5 12.5l4.5 4.5L19 7.5" stroke="#17a589" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></span>{t}</div>' for t in ["BP monitors and thermometers","First-aid kits","Wound care","Clinic beds and wheelchairs"])
    return f"""<style>.clip{{--cf:28px;position:relative;background:#fff;border-radius:28px;padding:46px 34px 20px;box-shadow:0 8px 0 var(--line);border:3px solid var(--teal-s)}} .clip:before{{content:"";position:absolute;top:-22px;left:50%;margin-left:-110px;width:220px;height:46px;border-radius:14px;background:var(--teal-deep)}} body.sq .clip{{--cf:24px;padding:36px 28px 12px}} body.story .clip{{--cf:32px}}</style>
<div class="blob" style="width:600px;height:600px;left:-240px;top:-200px;background:var(--teal-s)"></div>
{head("For HR and admin")}
<div class="main"><div><div class="h" style="font-size:{hs}px">Office clinic?<br><em>We've got the kit.</em></div>
<div class="sub">Clinic supplies for workplaces and campuses, in one order.</div></div>
<div class="clip">{rows}</div></div>
{foot("Chat with us", "orange")}"""

# 7 Ship: teal-deep ground, island route, sun footer
def ad7(hs, ph):
    stops = "".join(f'<div style="display:flex;align-items:center;gap:20px;position:relative;z-index:1"><span style="flex:none;width:44px;height:44px;border-radius:50%;background:{c};border:6px solid #fff"></span><span style="font-family:B;font-weight:800;font-size:var(--sf);color:#fff">{t}</span></div>' for t,c in [("Luzon","var(--or)"),("Visayas","#ffc58a"),("Mindanao","var(--teal)")])
    return f"""<style>.page{{background:var(--teal-deep)}} .route{{--sf:44px;position:relative;display:grid;gap:var(--rg)}} .route:before{{content:"";position:absolute;left:19px;top:22px;bottom:22px;border-left:6px dashed rgba(255,255,255,.55)}} body.sq .route{{--rg:34px;--sf:40px}} body.story .route{{--rg:70px;--sf:56px}} .page .sub{{color:#e0f4ef}}</style>
<div class="blob" style="width:520px;height:520px;right:-200px;top:-160px;background:#14806b"></div>
{head("Ships nationwide", "or", True)}
<div class="main"><div><div class="h" style="font-size:{hs}px;color:#fff">Wherever you are,<br><span style="color:#ffc58a">we ship.</span></div>
<div class="sub">Order through chat, bulk or single.</div></div>
<div style="display:flex;justify-content:space-between;align-items:center"><div class="route">{stops}</div>
<div style="width:{ph}px;height:{ph}px;border-radius:50%;overflow:hidden;border:10px solid #fff;flex:none"><img src="wheelchair-orange.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 45%"></div></div></div>
{foot("Chat with us", "sun")}"""

ADS = {
 "1-hospital-supplies": (ad1, dict(sq=(100,), story=(124,))),
 "2-bulk-orders": (ad2, dict(sq=(96,), story=(128,))),
 "3-equipment": (ad3, dict(sq=(62, (480, 440, 330, 380)), story=(84, (560, 700, 420, 560)))),
 "4-everyday-supplies": (ad4, dict(sq=(84,), story=(120,))),
 "5-company-clinics": (ad5, dict(sq=(84,), story=(94,))),
 "6-request-quote": (ad6, dict(sq=(92,), story=(140,))),
 "7-nationwide-shipping": (ad7, dict(sq=(90, 330), story=(100, 420))),
}

LAND_CSS = """
.L{display:grid;grid-template-columns:660px 540px;width:1200px;height:628px;background:var(--surface)}
.lt{padding:34px 40px 28px 48px;display:flex;flex-direction:column;justify-content:space-between}
.lt img.lg{height:80px;align-self:flex-start}
.lt .h{font-size:58px}
.lt .sub{font-size:21px;margin-top:10px}
.lt .ct{display:flex;align-items:flex-end;justify-content:space-between}
.lt .lab{font-weight:700;font-size:15px;letter-spacing:.12em;text-transform:uppercase;color:var(--teal-deep)}
.lt .ph{font-family:B;font-weight:800;font-size:40px;line-height:1.05}
.lt .btn{font-size:20px;padding:12px 20px}
.rt{position:relative;display:flex;flex-direction:column;justify-content:center;padding:34px 40px;gap:12px}
.rt .li{font-size:23px}.rt .dot{width:34px;height:34px}
.rt .tile{font-size:20px;padding:14px}
"""

def land(head_html, sub, right, btn="Chat with us", bg="var(--surface)", fg="var(--ink)", lab="var(--teal-deep)", pill=False, bstyle=""):
    logo = f'<img class="lg" src="{LOGO}">' if not pill else f'<span style="background:#fff;border-radius:18px;padding:8px 12px;align-self:flex-start"><img src="{LOGO}" style="height:66px;display:block"></span>'
    return f"""<div class="L" style="background:{bg};color:{fg}"><div class="lt">{logo}<div><div class="h" style="color:{fg}">{head_html}</div><div class="sub" style="color:{fg};opacity:.85">{sub}</div></div>
<div class="ct"><div><div class="lab" style="color:{lab}">Call or text MedPlace</div><div class="ph" style="color:{fg}">{PHONE}</div></div><div class="btn" style="{bstyle}">{btn}</div></div></div>{right}</div>"""

BUB = '<div style="border-radius:22px;padding:14px 18px;font-size:19px;line-height:1.3;{s}">{t}</div>'
LAND = {
 "4-everyday-supplies": land("Running low?<br><span class=\"tl\">Restock today.</span>", "Daily-use supplies for wards, clinics and offices.",
    '<div class="rt" style="background:#fff;gap:10px">' + "".join(f'<div class="tile" style="border-left:8px solid var(--or);background:var(--surface)">{t}</div>' for t in ["Face masks","Gloves","Cotton and alcohol","Syringes","IV sets"]) + '</div>', "Order now", bg="var(--teal-s)", pill=True),
 "3-equipment": land("Wheelchairs and beds,<br><em>ready when you are.</em>", "For hospital rooms, clinics and home care.",
    '<div class="rt" style="flex-direction:row;align-items:center;justify-content:center;padding:30px 24px">' + pic("bed-electric.jpg", 270, 360, "50% 75%", -2) + pic("wheelchair-orange.jpg", 200, 280, "50% 55%", 3, "margin-left:-28px;margin-top:60px;position:relative;z-index:2") + '</div>'),
 "1-hospital-supplies": land("Sulit supplies,<br>hospital-grade.", "Everything your wards need, at prices that fit the budget.",
    '<div class="rt"><div class="card" style="display:grid;gap:14px">' + li(["Ward and OR consumables","Beds, wheelchairs, monitors","Repeat orders","Shipped anywhere in the PH"]) + '</div></div>', bg="var(--or)", fg="var(--on-or)", lab="var(--on-or)", pill=True, bstyle="background:#fff;box-shadow:0 5px 0 var(--or-deep)"),
 "6-request-quote": land("How much?<br><em>Just ask.</em>", "Send us your list and we'll reply with a price.",
    '<div class="rt" style="background:var(--sun);gap:14px">' + BUB.format(s="background:#fff;margin-right:60px", t="Hi! How much for 10 boxes of gloves and a wheelchair?") + BUB.format(s="background:var(--or);color:var(--on-or);font-weight:700;margin-left:60px", t="Here's our best price. Want it shipped?") + BUB.format(s="background:#fff;margin-right:160px", t="Yes please!") + '</div>', "Ask for price"),
 "2-bulk-orders": land("More orders,<br><em>lower prices.</em>", "Bigger order, smaller price per piece.",
    '<div class="rt" style="flex-direction:row;align-items:flex-end;gap:16px;padding-bottom:44px">' + "".join(f'<div style="flex:1;text-align:center"><div style="font-weight:700;font-size:18px;color:var(--or-deep);margin-bottom:8px">{t}</div><div style="height:{h}px;background:{c};border-radius:18px 18px 6px 6px;box-shadow:0 5px 0 var(--or-deep)"></div></div>' for t,h,c in [("Per pack",150,"#ffc58a"),("Per box",260,"#ffa14a"),("Per carton",390,"var(--or)")]) + '</div>', "Ask for bulk price", bg="var(--sun)", lab="var(--or-deep)", pill=True),
 "5-company-clinics": land("Office clinic?<br><em>We've got the kit.</em>", "Clinic supplies for workplaces and campuses, in one order.",
    '<div class="rt" style="background:var(--teal-s)"><div class="card" style="padding:30px 26px 14px;position:relative"><div style="position:absolute;top:-16px;left:50%;margin-left:-80px;width:160px;height:34px;border-radius:10px;background:var(--teal-deep)"></div>' + "".join(f'<div style="padding:10px 0;border-bottom:2px dashed var(--line);font-weight:700;font-size:21px">&#9745; {t}</div>' for t in ["BP monitors","First-aid kits","Wound care","Clinic beds"]) + '</div></div>'),
 "7-nationwide-shipping": land("Wherever you are,<br><span style=\"color:#ffc58a\">we ship.</span>", "Order through chat, bulk or single.",
    '<div class="rt" style="gap:30px">' + "".join(f'<div style="display:flex;align-items:center;gap:16px"><span style="width:34px;height:34px;border-radius:50%;background:{c};border:5px solid #fff"></span><span style="font-family:B;font-weight:800;font-size:40px;color:#fff">{t}</span></div>' for t,c in [("Luzon","var(--or)"),("Visayas","#ffc58a"),("Mindanao","var(--teal)")]) + '</div>', bg="var(--teal-deep)", fg="#fff", lab="#e0f4ef", pill=True),
}

def page(inner, cls, W, H, pt=0, pb=0, extra=""):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{extra}html,body{{width:{W}px;height:{H}px}}.page{{width:{W}px;height:{H}px;--pt:{pt}px;--pb:{pb}px}}</style></head><body class="{cls}"><div class="page">{inner}</div></body></html>'

def main():
    jobs = []
    for slug, (fn, args) in ADS.items():
        for cls in ("sq", "story"):
            W, H, pt, pb = SIZES[cls]
            name = "square" if cls == "sq" else "vertical"
            jobs.append((f"{slug}-{name}-{W}x{H}.png", page(fn(*args[cls]), cls, W, H, pt, pb), W, H))
    for slug, inner in LAND.items():
        jobs.append((f"{slug}-horizontal-1200x628.png", page(inner, "land", 1200, 628, extra=LAND_CSS), 1200, 628))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        f = SRC / "_tmp.html"
        for name, html, W, H in jobs:
            f.write_text(html)
            pg = b.new_page(viewport={"width": W, "height": H}); pg.goto(f.as_uri()); pg.wait_for_timeout(400)
            pg.screenshot(path=str(OUT / name)); pg.close()
        f.unlink(); b.close()

if __name__ == "__main__":
    main()
