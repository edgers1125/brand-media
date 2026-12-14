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

def foot(btn="Message us"):
    return f"""{WAVE}<div class="ft"><div class="r"><div><div class="lab">Call or text MedPlace</div><div class="ph">{PHONE}</div><div class="em">{EMAIL}</div></div><div class="btn">{btn}</div></div></div>"""

def head(chip, cls="", logo=LOGO):
    return f'<div class="hd"><img src="{logo}"><span class="chip {cls}">{chip}</span></div>'

def li(items): return "".join(f'<div class="li">{CHK}{t}</div>' for t in items)

# size dict: (W, H, pad-top, pad-bottom, headline size)
SIZES = {"sq": (1080, 1080, 40, 34), "story": (1080, 1920, 130, 124)}

def ad1(hs):  # Hospitals: warm white, orange blob, checklist card
    return f"""<div class="blob" style="width:620px;height:620px;right:-220px;top:-180px;background:var(--sun)"></div>
{head("For hospitals and clinics", "or")}
<div class="main"><div><div class="h" style="font-size:{hs}px">Hospital supplies,<br><em>priced right.</em></div>
<div class="sub">Medical supplies and equipment at budget-friendly wholesale prices.</div></div>
<div class="card" style="display:grid;gap:18px">{li(["Medical supplies and consumables","Hospital equipment","Bulk and repeat orders","Nationwide shipping"])}</div></div>
{foot()}"""

def ad2(hs):  # Bulk: sun ground, big orange sticker
    return f"""<div class="blob" style="width:520px;height:520px;left:-200px;bottom:120px;background:#ffd9a8"></div>
{head("Wholesale", "or")}
<div class="main"><div><div class="h" style="font-size:{hs}px">Buy in bulk,<br><em>save more.</em></div>
<div class="sub">The more you order, the better the price. Perfect for hospitals, clinics and pharmacies.</div></div>
<div style="display:flex;gap:18px;flex-wrap:wrap"><span class="chip sun" style="font-size:26px;padding:14px 26px">By the box</span><span class="chip sun" style="font-size:26px;padding:14px 26px">By the case</span><span class="chip sun" style="font-size:26px;padding:14px 26px">Repeat orders</span></div></div>
{foot("Get a quote")}"""

def ad3(hs, ph):  # Equipment: wheelchair photo
    return f"""<div class="blob" style="width:700px;height:700px;right:-260px;top:140px;background:var(--teal-s)"></div>
{head("Medical equipment")}
<div class="main"><div><div class="h" style="font-size:{hs}px">Equipment that<br><em>moves with you.</em></div>
<div class="sub">Wheelchairs, hospital beds and more, ready to ship.</div></div>
<div style="display:flex;gap:26px;align-items:center"><div class="frame" style="width:{ph}px;height:{int(ph*1.15)}px;flex:none"><img src="wheelchair-orange.jpg" style="object-position:50% 70%"></div>
<div style="display:grid;gap:14px">{li(["Wheelchairs","Hospital beds","Mobility aids","Monitors"])}</div></div></div>
{foot()}"""

def ad4(hs):  # Consumables: teal ground tiles
    tiles = "".join(f'<div class="tile">{CHK}{t}</div>' for t in ["Gloves","Syringes","Gauze","Face masks","IV sets","Cotton and alcohol"])
    return f"""<div class="blob" style="width:900px;height:900px;left:-300px;top:-420px;background:var(--teal-s)"></div>
{head("Everyday supplies", "sun")}
<div class="main"><div><div class="h" style="font-size:{hs}px">Stock up on<br><span class="tl">the basics.</span></div>
<div class="sub">Everyday consumables for wards, clinics and offices.</div></div>
<div class="grid">{tiles}</div></div>
{foot("Get a quote")}"""

def ad5(hs):  # Company clinics
    return f"""<div class="blob" style="width:560px;height:560px;right:-200px;bottom:160px;background:var(--sun)"></div>
{head("For companies and schools")}
<div class="main"><div><div class="h" style="font-size:{hs}px">Your company clinic,<br><em>fully stocked.</em></div>
<div class="sub">One supplier for offices, factories and schools.</div></div>
<div class="card" style="display:grid;gap:18px">{li(["First-aid kits and refills","BP monitors and thermometers","Clinic beds and wheelchairs","Wound care supplies"])}</div></div>
{foot()}"""

def ad6(hs):  # Quotation
    return f"""<div class="blob" style="width:760px;height:760px;left:50%;margin-left:-380px;top:260px;background:var(--or);opacity:.18"></div>
{head("Free quotation", "or")}
<div class="main"><div><div class="h" style="font-size:{hs}px">Send your list,<br><em>get a quote.</em></div>
<div class="sub">Tell us what you need. We'll reply with our best price.</div></div>
<div class="card form"><div class="fld">Hospital, clinic or company</div><div class="fld">Items and quantities</div><div class="fld">Contact number</div><div class="btn" style="text-align:center">Get my quote</div></div></div>
{foot("Get a quote")}"""

def ad7(hs, ph):  # Shipping
    return f"""<div class="blob" style="width:640px;height:640px;left:-220px;top:180px;background:var(--sun)"></div>
{head("Nationwide shipping")}
<div class="main"><div><div class="h" style="font-size:{hs}px">Order today,<br><span class="tl">we ship nationwide.</span></div>
<div class="sub">Message us and we'll ship it to your door.</div></div>
<div style="display:flex;gap:26px;align-items:center;justify-content:space-between"><div style="display:grid;gap:14px">{li(["Ships anywhere in PH","Message us to order","Bulk or single orders"])}</div>
<div class="frame" style="width:{ph}px;height:{int(ph*1.15)}px;flex:none;border-radius:50%"><img src="wheelchair-orange.jpg" style="object-position:50% 40%"></div></div></div>
{foot()}"""

ADS = {
 "1-hospital-supplies": (ad1, dict(sq=(92,), story=(118,))),
 "2-bulk-orders": (ad2, dict(sq=(104,), story=(132,))),
 "3-equipment": (ad3, dict(sq=(84, 300), story=(108, 500))),
 "4-everyday-supplies": (ad4, dict(sq=(96,), story=(124,))),
 "5-company-clinics": (ad5, dict(sq=(80,), story=(104,))),
 "6-request-quote": (ad6, dict(sq=(96,), story=(124,))),
 "7-nationwide-shipping": (ad7, dict(sq=(82, 270), story=(104, 390))),
}

# Horizontal 1200x628: left text panel, right visual
LAND_CSS = """
.L{display:grid;grid-template-columns:680px 520px;width:1200px;height:628px;background:var(--surface)}
.lt{padding:36px 40px 30px 48px;display:flex;flex-direction:column;justify-content:space-between}
.lt img.lg{height:84px;align-self:flex-start}
.lt .h{font-size:64px}
.lt .sub{font-size:21px;margin-top:10px}
.lt .ct{display:flex;align-items:flex-end;justify-content:space-between}
.lt .lab{font-weight:700;font-size:15px;letter-spacing:.12em;text-transform:uppercase;color:var(--teal-deep)}
.lt .ph{font-family:B;font-weight:800;font-size:42px;line-height:1.05}
.lt .btn{font-size:20px;padding:12px 20px}
.rt{position:relative;display:flex;flex-direction:column;justify-content:center;padding:36px 40px;gap:12px}
.rt .li{font-size:23px}.rt .dot{width:34px;height:34px}
.rt .tile{font-size:20px;padding:14px}
"""

def land(head_html, sub, right, btn="Message us"):
    return f"""<div class="L"><div class="lt"><img class="lg" src="{LOGO}"><div><div class="h">{head_html}</div><div class="sub">{sub}</div></div>
<div class="ct"><div><div class="lab">Call or text MedPlace</div><div class="ph">{PHONE}</div></div><div class="btn">{btn}</div></div></div>{right}</div>"""

PHOTO_R = lambda pos: f'<div class="rt" style="background:url(wheelchair-orange.jpg) {pos}/cover"><span class="chip or" style="position:absolute;top:24px;right:24px">Nationwide shipping</span></div>'
LAND = {
 "1-hospital-supplies": land("Hospital supplies,<br><em>priced right.</em>", "Medical supplies and equipment at wholesale prices.",
    '<div class="rt" style="background:var(--sun)">' + li(["Medical supplies","Hospital equipment","Bulk orders","Nationwide shipping"]) + '</div>'),
 "2-bulk-orders": land("Buy in bulk,<br><em>save more.</em>", "The more you order, the better the price.",
    '<div class="rt" style="background:var(--or);align-items:center;text-align:center"><div class="h" style="font-size:110px;color:var(--on-or)">BULK</div><div style="font-weight:700;font-size:26px;color:var(--on-or)">By the box or by the case</div></div>', "Get a quote"),
 "3-equipment": land("Equipment that<br><em>moves with you.</em>", "Wheelchairs, hospital beds and more, ready to ship.", PHOTO_R("50% 65%")),
 "4-everyday-supplies": land("Stock up on<br><span class=\"tl\">the basics.</span>", "Everyday consumables for wards, clinics and offices.",
    '<div class="rt" style="background:var(--teal-s)"><div class="grid" style="gap:10px">' + "".join(f'<div class="tile">{CHK}{t}</div>' for t in ["Gloves","Syringes","Gauze","Face masks","IV sets","Cotton, alcohol"]) + '</div></div>', "Get a quote"),
 "5-company-clinics": land("Your company clinic,<br><em>fully stocked.</em>", "One supplier for offices, factories and schools.",
    '<div class="rt" style="background:var(--teal-s)">' + li(["First-aid kits","BP monitors","Clinic beds","Wound care"]) + '</div>'),
 "6-request-quote": land("Send your list,<br><em>get a quote.</em>", "Tell us what you need. We'll reply with our best price.",
    '<div class="rt" style="background:var(--sun)"><div class="card form" style="padding:22px"><div class="fld" style="font-size:18px;padding:10px 14px">Hospital, clinic or company</div><div class="fld" style="font-size:18px;padding:10px 14px">Items and quantities</div><div class="btn" style="text-align:center;font-size:20px">Get my quote</div></div></div>', "Get a quote"),
 "7-nationwide-shipping": land("Order today,<br><span class=\"tl\">we ship nationwide.</span>", "Message us and we'll ship it to your door.",
    '<div class="rt" style="background:var(--teal-deep);color:#fff;align-items:flex-start"><div class="h" style="font-size:58px;color:#fff">Anywhere<br>in the PH</div><div style="display:flex;gap:10px;margin-top:10px"><span class="chip or">Message us</span><span class="chip" style="background:#fff">Bulk or single</span></div></div>'),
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
