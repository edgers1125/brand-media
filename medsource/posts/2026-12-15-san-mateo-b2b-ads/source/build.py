"""Build the San Mateo B2B ad set. Run: python3 build.py (needs playwright + chrome)."""
import pathlib
from playwright.sync_api import sync_playwright

SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
F = "../../../brand/fonts/poppins/Poppins-"
LOGO = "../../../brand/logos/medsource/medsource-landscape.svg"
LOGOW = "../../../brand/logos/medsource/medsource-landscape-white.svg"
CHK = '<svg viewBox="0 0 24 24" class="ck"><circle cx="12" cy="12" r="12" fill="#7AB537"/><path d="M6.5 12.5l3.5 3.5 7.5-8" stroke="#022A4F" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'

CSS = """
@font-face{font-family:P;font-weight:400;src:url(F400)}@font-face{font-family:P;font-weight:500;src:url(F500)}
@font-face{font-family:P;font-weight:600;src:url(F600)}@font-face{font-family:P;font-weight:700;src:url(F700)}
@font-face{font-family:P;font-weight:800;src:url(F800)}
:root{--forest:#445C44;--navy:#033F75;--deep:#022A4F;--green:#7AB537;--cream:#FFFDF8;--tint:#E9EFE6;--slate:#5A6470;--mx:64px}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:WWpx;height:HHpx;overflow:hidden;font-family:P,sans-serif}
.page{width:WWpx;height:HHpx;display:flex;flex-direction:column}
.grow{flex:1 1 auto}
.ev{display:flex;flex-direction:column;justify-content:space-evenly}
.grp{display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;align-items:center;padding:PTpx var(--mx) 34px;flex:none}
.logo{height:74px}
.kick{font-weight:700;font-size:20px;letter-spacing:.16em;text-transform:uppercase;text-align:right;line-height:1.4}
.kick b{display:block;font-size:28px;letter-spacing:.04em;font-weight:800}
.pill{display:inline-block;background:var(--green);color:var(--deep);font-weight:700;font-size:22px;letter-spacing:.1em;text-transform:uppercase;padding:11px 26px;border-radius:999px}
.h{font-weight:800;line-height:.98;text-transform:uppercase;letter-spacing:-.01em}
.g{color:var(--green)}
.stripe{height:14px;background:var(--green);flex:none}
.ck{width:40px;height:40px;flex:none}
.li{display:flex;align-items:center;gap:16px;font-weight:600;font-size:27px;line-height:1.2}
.foot{flex:none;color:#fff;padding:34px var(--mx) PBpx}
body.story .foot{padding-top:44px}
body.story .ph{font-size:62px}
body.story .tag{margin-top:22px;padding-top:18px}
.foot .r{display:flex;justify-content:space-between;align-items:flex-end;gap:20px}
.lab{color:var(--green);font-weight:700;font-size:19px;letter-spacing:.14em;text-transform:uppercase;margin-bottom:6px}
.ph{font-weight:700;font-size:54px;line-height:1;white-space:nowrap}
.btn{background:var(--green);color:var(--deep);font-weight:700;font-size:23px;letter-spacing:.06em;text-transform:uppercase;height:58px;padding:0 26px;border-radius:14px;display:flex;align-items:center;white-space:nowrap}
.ad{font-size:19px;opacity:.88;margin-top:12px;line-height:1.35}
.tag{display:flex;justify-content:space-between;align-items:center;margin-top:16px;padding-top:14px;border-top:1px solid rgba(255,255,255,.25)}
.tag .w{font-weight:600;font-size:18px;letter-spacing:.12em;text-transform:uppercase;opacity:.9}
.tag .t{font-weight:700;font-size:30px}.tag .t small{font-weight:500;font-size:17px;letter-spacing:.14em;text-transform:uppercase;margin-right:10px;vertical-align:5px}
body.story .ad{font-size:21px}
.badge{flex:none;background:#fff;border-radius:22px;padding:16px 20px;box-shadow:0 8px 24px rgba(0,0,0,.18)}.badge img{display:block}
body.sq .logo{height:62px}
body.sq .kick{font-size:17px}body.sq .kick b{font-size:24px}
body.sq .foot{padding:24px var(--mx) PBpx}
body.sq .ph{font-size:46px}
body.sq .ad{display:none}
body.sq .tag{margin-top:12px;padding-top:10px}
body.sq .tag .t{font-size:26px}
body.sq .btn{height:52px;font-size:21px}
body.sq .li{font-size:24px}
body.sq .ck{width:34px;height:34px}
body.sq .pill{font-size:19px;padding:9px 22px}

"""

def foot(bg, btn="Send message", lab="MedSource San Mateo, call or text", phone="0956 783 2775", addr="RNC Building, B125 L2-F Gen. Luna Ave., Ampid I, San Mateo, Rizal"):
    return f"""<div class="foot" style="background:{bg}">
  <div class="r"><div><div class="lab">{lab}</div><div class="ph">{phone}</div></div><div class="btn">{btn}</div></div>
  <div class="ad">{addr}</div>
  <div class="tag"><span class="w">Retail and Wholesale</span><span class="t"><small>Certified</small>#Med<span class="g">Mura</span></span></div>
</div>"""

def top(logo, color, kick="San Mateo branch", sub="For hospitals and businesses"):
    return f"""<div class="top"><img class="logo" src="{logo}"><div class="kick" style="color:{color}">{sub}<b>{kick}</b></div></div>"""

ADS = {}

# 1 Hospital supply partner: white, photo, forest band, navy footer
ADS["1-hospital-partner"] = ("#fff", """
<style>
.ph1{background:url(bed.webp) center 60%/cover;flex:1 1 auto;min-height:200px}
.band{background:var(--forest);padding:34px var(--mx);color:#fff;flex:none}
.band .h{font-size:HB1px}
.pts{padding:36px var(--mx);display:grid;grid-template-columns:1fr 1fr;gap:22px 24px;color:var(--navy);flex:none}
body.story .pts{padding:48px var(--mx);gap:30px 24px}
body.sq .pts{padding:24px var(--mx);gap:14px 24px}
body.sq .band{padding:26px var(--mx)!important}
body.sq .ph1{min-height:120px}
body.story .li{font-size:30px}
.band{padding:40px var(--mx)!important}
</style>
TOP_W
<div class="ph1"></div>
<div class="band"><div class="pill" style="margin-bottom:18px">Wholesaler, retailer, importer</div><div class="h">Your hospital's<br><span class="g">one-stop supplier</span></div></div>
<div class="stripe"></div>
<div class="pts"><div class="li">CHK Medical supplies</div><div class="li">CHK Hospital equipment</div><div class="li">CHK Wholesale prices</div><div class="li">CHK Bulk orders welcome</div></div>
FOOT_NAVY
""")

# 2 Direct importer: full navy
ADS["2-direct-importer"] = ("#033F75", """
<style>
.mid{padding:26px var(--mx) 0;display:flex;flex-direction:column;color:#fff}
body.story .mid{padding-top:50px}
body.story .mid p{font-size:32px}
.mid .h{font-size:HB2px;line-height:.92}
.mid p{font-size:29px;line-height:1.4;margin-top:22px;max-width:880px;opacity:.95}
body.sq .mid p{font-size:24px;margin-top:14px}body.sq .chips{margin-top:18px}body.sq .pic{margin:26px var(--mx) 30px;min-height:120px}
.pic{margin:40px var(--mx) 44px;border-radius:24px;background:url(showroom.webp) center 50%/cover;flex:1 1 auto;min-height:220px;border:4px solid var(--green)}
.chips{display:flex;gap:12px;margin-top:26px}.chips span{border:2px solid var(--green);color:#fff;font-weight:700;font-size:21px;letter-spacing:.08em;text-transform:uppercase;padding:9px 20px;border-radius:999px}
</style>
TOP_N
<div class="mid"><div class="h">Direct<br><span class="g">importer</span><br>prices</div>
<p>Skip the middleman. Lower bulk prices and steady stock for your facility.</p>
<div class="chips"><span>Wholesaler</span><span>Retailer</span><span>Importer</span></div></div>
<div class="pic"></div>
FOOT_FOREST
""")

# 4 Bulk consumables: full forest, tile grid
ADS["4-bulk-consumables"] = ("#445C44", """
<style>
.mid{padding:6px var(--mx) 40px;color:#fff}
.mid .h{font-size:HB4px}
.mid p{font-size:28px;margin-top:18px;opacity:.95}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:34px}
.tile{background:var(--cream);color:var(--navy);border-radius:18px;padding:24px 22px;font-weight:700;font-size:27px;display:flex;align-items:center;gap:14px}
.case{margin-top:28px;align-self:flex-start;background:var(--navy);color:#fff;font-weight:700;font-size:24px;letter-spacing:.08em;text-transform:uppercase;padding:14px 26px;border-radius:14px}
body.sq .tile{padding:14px 18px;font-size:23px}body.sq .grid{gap:12px}body.sq .case{margin-top:16px;font-size:20px;padding:10px 20px}body.sq .mid p{font-size:24px;margin-top:10px}
body.story .tile{padding:32px 24px}
</style>
TOP_F
<div class="mid grow ev"><div class="grp"><div class="h">Bulk<br>consumables,<br><span class="g">restocked fast</span></div>
<p>Never run out mid-shift.</p></div>
<div class="grp"><div class="grid" style="margin-top:0"><div class="tile">CHK Gloves</div><div class="tile">CHK Syringes</div><div class="tile">CHK Gauze and dressings</div><div class="tile">CHK Face masks</div><div class="tile">CHK IV sets</div><div class="tile">CHK Cotton and alcohol</div></div>
<div class="case">By the box or by the case</div></div></div>
<div class="stripe"></div>
FOOT_NAVY
""")

# 5 Company clinics: cream ground, navy text
ADS["5-company-clinics"] = ("#FFFDF8", """
<style>
.mid{padding:6px var(--mx) 40px;color:var(--navy)}
.mid .li{font-size:30px}
body.story .mid .li{font-size:32px}
.mid .h{font-size:HB5px}
.mid p{font-size:28px;margin-top:18px;color:var(--slate);line-height:1.4}
.who{display:flex;gap:12px;margin-top:26px;flex-wrap:wrap}.who span{background:var(--navy);color:#fff;font-weight:700;font-size:21px;letter-spacing:.08em;text-transform:uppercase;padding:10px 22px;border-radius:999px}
.list{background:#fff;border:2px solid var(--tint);border-radius:22px;padding:34px 32px;display:grid;gap:26px}
body.story .list{gap:28px;padding:40px 34px}
body.sq .list{gap:14px;padding:22px 26px}body.sq .mid .li{font-size:25px}body.sq .mid p{display:none}body.sq .who{margin-top:16px}body.sq .who span{font-size:18px;padding:8px 18px}
</style>
TOP_C
<div class="mid grow ev"><div class="grp"><div class="h">Stock your<br><span style="color:var(--forest)">company clinic</span></div>
<p>Keep your team safe and your clinic ready, all from one supplier.</p>
<div class="who"><span>Factories</span><span>Offices</span><span>Schools</span></div></div>
<div class="list"><div class="li">CHK First-aid kits and refills</div><div class="li">CHK BP monitors and thermometers</div><div class="li">CHK Clinic beds and wheelchairs</div><div class="li">CHK Emergency and wound care supplies</div></div></div>
<div class="stripe"></div>
FOOT_FOREST
""")

# 6 Quotation: brand-green ground, white form card
ADS["6-request-quotation"] = ("#7AB537", """
<style>
.mid{padding:6px var(--mx) 40px;color:var(--deep)}
.mid .h{font-size:HB6px}
.mid p{font-size:28px;margin-top:16px;font-weight:500}
.form{background:#fff;border-radius:24px;padding:30px;box-shadow:0 18px 40px rgba(2,42,79,.18)}
.form .ft{font-weight:700;color:var(--forest);font-size:20px;letter-spacing:.14em;text-transform:uppercase;margin-bottom:16px}
.fld{border:2px solid var(--tint);border-radius:12px;padding:16px 20px;font-size:24px;color:var(--slate);margin-bottom:12px}
.sub{margin-top:8px;background:var(--navy);color:#fff;text-align:center;font-weight:700;font-size:24px;letter-spacing:.08em;text-transform:uppercase;padding:18px;border-radius:12px}
body.story .fld{padding:22px 20px}
body.sq .form{padding:22px}body.sq .fld{padding:11px 18px;font-size:21px;margin-bottom:9px}body.sq .form .ft{margin-bottom:10px;font-size:17px}body.sq .sub{padding:13px;font-size:21px}body.sq .mid p{font-size:24px;margin-top:10px}
</style>
TOP_GR
<div class="mid grow ev"><div class="grp"><div class="h">Request a<br><span style="color:#fff">quotation</span></div>
<p>Send your list. We'll send our best wholesale price.</p></div>
<div class="form"><div class="ft">Quotation request</div><div class="fld">Hospital, clinic or company name</div><div class="fld">Items and quantities needed</div><div class="fld">Contact number</div><div class="sub">Get quote</div></div></div>
FOOT_NAVY_Q
""")

# 7 Nationwide shipping: navy top half with photo, white options
ADS["7-nationwide-shipping"] = ("#033F75", """
<style>
.hero{flex:1 1 auto;padding:40px var(--mx) 44px;color:#fff;display:flex;flex-direction:column;justify-content:flex-end;
background:linear-gradient(180deg,rgba(2,42,79,.55) 0%,rgba(2,42,79,.93) 75%),url(showroom.webp) center 40%/cover}
.hero .h{font-size:HB7px}
.hero p{font-size:28px;margin-top:16px}
.opt{display:grid;grid-template-columns:1fr 1fr;gap:18px;padding:36px var(--mx);background:#fff;flex:none}
.o{border:2px solid var(--tint);border-radius:20px;padding:24px}
.o small{display:block;color:var(--forest);font-weight:700;font-size:18px;letter-spacing:.14em;text-transform:uppercase}
.o b{display:block;color:var(--navy);font-weight:800;font-size:31px;line-height:1.15;margin-top:6px}
.o span{display:block;color:var(--slate);font-size:21px;margin-top:6px}
body.story .opt{grid-template-columns:1fr;padding:48px var(--mx)}
body.sq .opt{padding:22px var(--mx)}body.sq .o{padding:16px 20px}body.sq .o b{font-size:26px}body.sq .o span{font-size:18px}body.sq .hero p{font-size:24px}body.sq .hero{padding:26px var(--mx) 30px}
</style>
TOP_N
<div class="hero"><div class="h">Delivered to<br>your facility,<br><span class="g">nationwide</span></div><p>Order today, we ship anywhere in the Philippines.</p></div>
<div class="stripe"></div>
<div class="opt"><div class="o"><small>Option 1</small><b>In-store pickup</b><span>MedSource San Mateo</span></div><div class="o"><small>Option 2</small><b>Nationwide shipping</b><span>Anywhere in the Philippines</span></div></div>
FOOT_FOREST
""")

# 8 YAKAP Libreng Gamot (San Mateo): navy header, photo hero, cream cards, forest footer
ADS["8-yakap-libreng-gamot"] = ("#033F75", """
<style>
.yh{flex:1 1 auto;display:flex;flex-direction:column;justify-content:center;padding:36px var(--mx) 40px;
 background:linear-gradient(180deg,rgba(2,42,79,.86) 0%,rgba(2,42,79,.78) 55%,rgba(2,42,79,.92) 100%),url(pharmacy.webp) center 45%/cover}
.yh .q{color:#fff;font-weight:600;font-size:ZQSpx;line-height:1.1;margin-top:20px}
.yh .h{color:#fff;font-size:HB8px;margin-top:6px}
.claim{margin-top:24px;display:flex;align-items:center;gap:24px}
.claim .l{color:#fff;font-weight:700;font-size:28px;letter-spacing:.08em;line-height:1.1;text-transform:uppercase;border-left:8px solid var(--green);padding-left:18px}
.claim .amt{color:#fff;font-weight:800;font-size:ZAMpx;line-height:1;white-space:nowrap}.claim .amt small{font-size:42px;color:var(--green);margin-right:8px}
.where{background:var(--cream);padding:30px var(--mx);flex:none}
.where h3{color:var(--forest);font-weight:700;font-size:20px;letter-spacing:.16em;text-transform:uppercase;margin-bottom:16px}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.cd{background:#fff;border:2px solid var(--tint);border-radius:18px;padding:18px 20px;display:flex;align-items:center;gap:16px}
.ic{flex:none;width:72px;height:72px;border-radius:50%;background:var(--navy);display:flex;align-items:center;justify-content:center}.ic img{width:62%}
.ic.hh{background:#fff;border:2px solid var(--tint)}.ic.hh img{width:100%;border-radius:50%}
.cd b{display:block;color:var(--navy);font-weight:700;font-size:23px;line-height:1.2}.cd span{display:block;color:var(--slate);font-size:18px;line-height:1.35;margin-top:4px}
body.story .where{padding:44px var(--mx)}
body.sq .where{padding:20px var(--mx)}body.sq .where h3{display:none}body.sq .cd{padding:12px 16px}body.sq .ic{width:58px;height:58px}body.sq .cd b{font-size:20px}body.sq .cd span{font-size:16px}
body.sq .claim{margin-top:16px}body.sq .yh{padding:24px var(--mx) 28px}
</style>
TOP_Y
<div class="yh"><div><span class="pill">PhilHealth YAKAP accredited</span></div><div class="q">May PhilHealth ka?</div><div class="h">Libreng<br><span class="g">Gamot!</span></div>
<div class="claim"><div class="l">Claim<br>up to</div><div class="amt"><small>PHP</small>20,000</div></div></div>
<div class="stripe"></div>
<div class="where"><h3>Claim it here</h3><div class="cards">
<div class="cd"><div class="ic"><img src="../../../brand/logos/medsource/medsource-icon-white.svg"></div><div><b>MedSource San Mateo</b><span>RNC Building, Gen. Luna Ave.,<br>Ampid I</span></div></div>
<div class="cd"><div class="ic hh"><img src="st-mattheus-logo.png"></div><div><b>St. Mattheus Medical Hospital</b><span>Also serving YAKAP here</span></div></div></div></div>
FOOT_Y
""")

# 9 How to claim YAKAP GAMOT (Sta. Lucia): cream ground, numbered steps, forest footer
ADS["9-yakap-how-to-claim"] = ("#FFFDF8", """
<style>
.mid{padding:6px var(--mx) 40px;color:var(--navy)}
.mid .h{font-size:HBApx}
.mid p{font-size:28px;margin-top:14px;color:var(--slate)}
.steps{display:grid;gap:16px}
.st{background:#fff;border:2px solid var(--tint);border-radius:20px;padding:18px 24px;display:flex;align-items:center;gap:22px}
.n{flex:none;width:64px;height:64px;border-radius:50%;background:var(--navy);color:#fff;font-weight:800;font-size:32px;display:flex;align-items:center;justify-content:center}
.st.last{background:var(--forest);border-color:var(--forest)}.st.last .n{background:var(--green);color:var(--deep)}.st.last b{color:#fff}.st.last span{color:#E9EFE6}
.st b{display:block;font-weight:700;font-size:29px;line-height:1.15;color:var(--navy)}
.st span{display:block;font-size:21px;line-height:1.35;color:var(--slate);margin-top:4px}
body.story .st{padding:24px 26px}body.story .steps{gap:16px}body.story .st b{font-size:32px}body.story .st span{font-size:23px}
body.sq .st{padding:12px 20px;gap:16px}body.sq .n{width:50px;height:50px;font-size:26px}body.sq .st b{font-size:24px}body.sq .st span{font-size:17px}body.sq .steps{gap:10px}body.sq .mid p{font-size:22px;margin-top:8px}
</style>
TOP_SLC
<div class="mid grow ev"><div class="grp"><div class="h">How to claim your<br><span style="color:var(--forest)">libreng YAKAP gamot</span></div>
<p>5 easy steps. Up to PHP 20,000 a year.</p></div>
<div class="steps">
<div class="st"><div class="n">1</div><div><b>Register to YAKAP</b><span>Via the eGovPH app, a PhilHealth office or a YAKAP clinic</span></div></div>
<div class="st"><div class="n">2</div><div><b>Choose your YAKAP clinic</b><span>Your first visit there makes it your YAKAP clinic</span></div></div>
<div class="st"><div class="n">3</div><div><b>Get your free check-up</b><span>Consultation and lab tests at your YAKAP clinic</span></div></div>
<div class="st"><div class="n">4</div><div><b>Get your GAMOT prescription</b><span>Your YAKAP doctor gives you a prescription security code</span></div></div>
<div class="st last"><div class="n">5</div><div><b>Claim at MedSource Sta. Lucia</b><span>Bring the code and a valid ID, we'll assist you</span></div></div>
</div></div>
<div class="stripe"></div>
FOOT_SLF
""")

# 10 Ad-safe YAKAP flyer (Sta. Lucia): white top, forest hero, green claim, navy footer
ADS["10-yakap-flyer-sta-lucia"] = ("#fff", """
<style>
.fh{flex:1 1 auto;background:var(--forest);padding:34px var(--mx) 40px;color:#fff;display:flex;flex-direction:column;justify-content:center}
.fh .q{font-weight:600;font-size:ZQSpx;line-height:1.1;margin-top:20px}
.fh .h{font-size:HBBpx;margin-top:6px}
.cl{margin-top:26px;background:var(--green);color:var(--deep);border-radius:18px;display:flex;align-items:center;justify-content:space-between;padding:18px 32px}
.cl .l{font-weight:700;font-size:28px;letter-spacing:.08em;line-height:1.1;text-transform:uppercase}
.cl .amt{font-weight:800;font-size:ZAMpx;line-height:1;white-space:nowrap}.cl .amt small{font-size:40px;margin-right:8px}
.br{background:#fff;padding:30px var(--mx);flex:none}
.fb{position:absolute;top:34px;right:64px}.fb img{width:230px}body.story .fb{position:static;align-self:flex-start;margin-bottom:10px}body.story .fb img{width:300px}body.sq .fb{top:20px;padding:10px 14px;border-radius:16px}body.sq .fb img{width:140px}
.br h3{color:var(--forest);font-weight:700;font-size:20px;letter-spacing:.16em;text-transform:uppercase;margin-bottom:16px}
.chips{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.chip{background:var(--tint);border-radius:16px;padding:18px 18px;color:var(--navy);font-weight:700;font-size:23px;line-height:1.2;display:flex;align-items:center;gap:12px}
body.story .br{padding:44px var(--mx)}body.story .chips{grid-template-columns:1fr;gap:16px}body.story .chip{font-size:28px;padding:24px}
body.sq .br{padding:20px var(--mx)}body.sq .br h3{display:none}body.sq .chip{font-size:19px;padding:12px 14px}body.sq .cl{margin-top:16px;padding:12px 26px}body.sq .fh{padding:22px var(--mx) 26px}
</style>
TOP_SLW
<div class="fh" style="position:relative"><div class="badge fb"><img src="../../../brand/logos/accreditation/philhealth-yakap-gamot-accredited.svg"></div><div class="q">May PhilHealth ka?</div><div class="h">Libreng<br><span class="g">Gamot!</span></div>
<div class="cl"><div class="l">Claim<br>up to</div><div class="amt"><small>PHP</small>20,000</div></div></div>
<div class="stripe"></div>
<div class="br"><h3>Bring these to claim</h3><div class="chips"><div class="chip">CHK YAKAP prescription code</div><div class="chip">CHK Valid ID</div><div class="chip">CHK We'll assist you</div></div></div>
FOOT_SLN
""")

# 9 YAKAP how-to carousel cards (basis: Nov 17, 2025 post), forest ground + white card
YK_CSS = """<style>
.yk{width:1080px;height:1080px;background:var(--forest);display:flex;flex-direction:column;align-items:center;padding:44px 64px 40px}
.yk .lp{background:#fff;border-radius:999px;padding:12px 28px;flex:none}.yk .lp img{height:56px;display:block}
.yk .card{flex:1 1 auto;width:100%;background:#fff;border-radius:36px;margin:30px 0 28px;padding:50px 56px;display:flex;flex-direction:column;justify-content:center;color:var(--navy);position:relative}
.yk .card:after{content:"";position:absolute;top:34px;right:40px;width:34px;height:34px;background:linear-gradient(var(--green),var(--green)) center/34px 10px no-repeat,linear-gradient(var(--green),var(--green)) center/10px 34px no-repeat}
.yk .sl{color:var(--green);font-weight:800;font-size:30px;letter-spacing:.14em;text-transform:uppercase}
.yk .t{font-weight:800;font-size:70px;line-height:1.04;margin-top:10px}
.yk .d{font-size:32px;line-height:1.45;color:var(--slate);margin-top:24px}
.yk ol{margin-top:22px;padding-left:0;list-style:none;display:grid;gap:14px}
.yk ol li{display:flex;gap:18px;align-items:center;font-weight:600;font-size:33px}
.yk ol li i{flex:none;width:52px;height:52px;border-radius:50%;background:var(--navy);color:#fff;font-style:normal;font-weight:800;font-size:22px;display:flex;align-items:center;justify-content:center}
.yk .note{margin-top:30px;background:var(--tint);border-radius:18px;padding:20px 24px;font-weight:600;font-size:26px;color:var(--forest)}
.yk .bar{width:100%;display:flex;justify-content:space-between;align-items:center;flex:none}
.yk .mm{background:#fff;border-radius:999px;padding:10px 26px;font-weight:800;font-size:30px;color:var(--navy)}.yk .mm span{color:var(--green)}
.yk .hot{background:var(--navy);color:#fff;border-radius:16px;padding:10px 24px;text-align:right;border:3px solid var(--green)}
.yk .hot small{display:block;font-weight:700;font-size:17px;letter-spacing:.14em;text-transform:uppercase;color:var(--green)}.yk .hot b{font-weight:800;font-size:48px;line-height:1.05;color:#fff}
.yk .stats{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:24px}
.yk .stat{background:var(--tint);border-radius:20px;padding:22px 24px}.yk .stat b{display:block;font-weight:800;font-size:54px;line-height:1;color:var(--forest)}.yk .stat span{display:block;font-weight:600;font-size:21px;margin-top:8px;line-height:1.3}
.yk .src{font-size:16px;color:var(--slate);margin-top:16px}
.cv{flex:1 1 auto;width:100%;display:flex;flex-direction:column;justify-content:center;color:#fff;padding:10px 0}
.cv .k{font-weight:700;font-size:34px;letter-spacing:.12em;text-transform:uppercase}
.cv .h{font-size:104px;line-height:.95;margin-top:10px}
.cv .ic{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:40px}
.cv .ic div{background:rgba(255,255,255,.1);border:2px solid var(--green);border-radius:20px;padding:20px 12px;text-align:center;font-weight:600;font-size:21px;line-height:1.25}
.cv .ic div b{display:block;font-weight:800;font-size:56px;line-height:1;color:#fff;margin-bottom:10px;text-shadow:0 2px 10px rgba(0,0,0,.25)}
.yk .ph{margin-top:26px;border-radius:24px;background-size:cover;background-position:center;flex:none}
.cv .pp{margin-top:20px;height:147px;border-radius:24px;background:url(pharmacy.webp) center 45%/cover;border:4px solid #fff;flex:none}
.cv .ic div b small{display:block;font-size:22px;letter-spacing:.1em;margin-bottom:2px}
.yk .locs{display:grid;gap:14px;margin-top:20px}.yk .locs div{display:grid;grid-template-columns:72px 1fr;column-gap:18px;align-items:center;background:var(--tint);border-radius:18px;padding:12px 18px}
.yk .locs span{grid-row:span 2;width:72px;height:72px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;overflow:hidden}.yk .locs span img{width:100%;height:100%;object-fit:contain}
.yk .locs b{font-weight:800;font-size:27px;line-height:1.15}.yk .locs small{font-size:19px;color:var(--slate)}
.cv .ttl{display:flex;justify-content:space-between;align-items:center;gap:24px}
.cv .badge{padding:10px 14px;border-radius:16px}.cv .badge img{width:150px}
.cv .ttl .k{font-size:36px}
.cv .sw{margin-top:34px;align-self:flex-start;background:#fff;color:var(--forest);font-weight:800;font-size:24px;letter-spacing:.08em;text-transform:uppercase;padding:14px 28px;border-radius:999px}
</style>"""
YK_BAR = '<div class="bar"><div class="mm">#Med<span>Mura</span></div><div class="hot"><small>YAKAP hotline, Sta. Lucia</small><b>0927 663 4020</b></div></div>'
def yk(inner, cover=False):
    body = inner if cover else f'<div class="card">{inner}</div>'
    return f'{YK_CSS}<div class="yk"><div class="lp"><img src="{LOGO}"></div>{body}{YK_BAR}</div>'
def ol(items): return "<ol>" + "".join(f"<li><i>{i}</i>{t}</li>" for i, t in enumerate(items, 1)) + "</ol>"
YK_CARDS = [
 yk('<div class="cv"><div class="ttl"><div class="k">How to claim your</div><div class="badge"><img src="../../../brand/logos/accreditation/philhealth-yakap-gamot-accredited.svg"></div></div><div class="h" style="font-size:118px;line-height:.92;margin-top:4px">Libreng<br><span class="g">YAKAP gamot</span></div><div class="ic" style="margin-top:28px"><div><b><small>PHP</small>20K</b>Claim up to PHP 20,000 a year</div><div><b>All</b>For all PhilHealth members</div><div><b>Free</b>Check-up and lab tests</div><div><b>5</b>Easy steps to claim</div></div><div class="pp"></div><div class="sw" style="margin-top:20px">Swipe to see how</div></div>', True),
 yk('<div class="sl">Step 1</div><div class="t">Register to YAKAP</div><div class="d">Register through any of these:</div>' + ol(["eGovPH app", "Any PhilHealth office", "A YAKAP clinic near you"]) + '<div class="note">Message us and we will guide you.</div>'),
 yk('<div class="sl">Step 2</div><div class="t">Choose your YAKAP clinic</div><div class="d">Pick a PhilHealth accredited YAKAP clinic near you. Your first visit there makes it your YAKAP clinic, and you get a YAKAP Empanelment Slip.</div><div class="note">Your chosen YAKAP clinic is where your check-ups happen.</div>'),
 yk('<div class="sl">Step 3</div><div class="t">Get your free check-up or lab tests</div><div class="d" style="margin-top:16px">Done at your chosen YAKAP clinic.</div><div class="ph" style="height:255px;background-image:url(checkup.jpg)"></div><div class="note" style="margin-top:18px">Important: must be from your chosen YAKAP clinic.</div>'),
 yk('<div class="sl">Step 4</div><div class="t">Get your GAMOT prescription</div><div class="d">If you need medicines, your YAKAP doctor issues a GAMOT prescription with a security code.</div><div class="note">Tip: take a photo of your prescription security code.</div>'),
 yk('<div class="sl">Step 5</div><div class="t">Claim at MedSource Sta. Lucia</div><div class="d" style="margin-top:14px">Bring these to our Sta. Lucia Mall branch:</div>' + ol(["Your GAMOT prescription code", "A valid ID"]).replace("<ol>",'<ol style="margin-top:14px;gap:10px">') + '<div class="ph" style="height:140px;margin-top:16px;background-image:url(pharmacy.webp);background-position:center 60%"></div><div class="note" style="margin-top:14px">Sta Lucia Mall, Cainta. We will assist you!</div>'),
 yk('<div class="sl">YAKAP facts</div><div class="t">YAKAP is growing</div><div class="stats"><div class="stat"><b>4,842</b><span>YAKAP clinics accredited nationwide</span></div><div class="stat"><b>3,952</b><span>GAMOT providers, MedSource Sta. Lucia included</span></div><div class="stat"><b>26.4M</b><span>Filipinos registered to YAKAP</span></div><div class="stat"><b>PHP 20K</b><span>Medicines per member, every year</span></div></div><div class="src">Source: PhilHealth figures reported by GMA News, December 2026</div>'),
]

# 11 San Mateo claim carousel: same cards, San Mateo bar and Step 5
SM_STEP5 = yk('<div class="sl">Step 5</div><div class="t">Claim at MedSource</div><div class="d" style="margin-top:14px">Bring your GAMOT prescription code and a valid ID to either of these:</div><div class="locs"><div><span><img src="../../../brand/logos/medsource/medsource-icon.svg"></span><b>MedSource San Mateo</b><small>RNC Building, Gen. Luna Ave., Ampid I</small></div><div><span><img src="st-mattheus-logo.png"></span><b>St. Mattheus Medical Hospital</b><small>San Mateo, Rizal</small></div></div><div class="ph" style="height:150px;margin-top:16px;background-image:url(pharmacy.webp);background-position:center 60%"></div>')
SM_CARDS = [c.replace("YAKAP hotline, Sta. Lucia", "YAKAP hotline, San Mateo") for c in YK_CARDS]
SM_CARDS[5] = SM_STEP5.replace("YAKAP hotline, Sta. Lucia", "YAKAP hotline, San Mateo")
SM_CARDS[6] = SM_CARDS[6].replace("GAMOT providers, MedSource Sta. Lucia included", "GAMOT providers, MedSource included")
SM_CARDS[3] = SM_CARDS[3]
ADS["11-yakap-how-to-claim-san-mateo"] = ("#FFFDF8", ADS["9-yakap-how-to-claim"][1]
    .replace("TOP_SLC", "TOP_SMC").replace("FOOT_SLF", "FOOT_SMF")
    .replace("<b>Claim at MedSource Sta. Lucia</b><span>Bring the code and a valid ID, we'll assist you</span>", "<b>Claim at MedSource</b><span>MedSource San Mateo (RNC Building) or St. Mattheus Medical Hospital</span>"))

# 12 to 14 YAKAP location ads (San Mateo branch, St. Mattheus, Antipolo Centro de Medikal)
LOC_CSS = """<style>
.lh{flex:1 1 auto;padding:34px var(--mx) 40px;color:#fff;display:flex;flex-direction:column;justify-content:center;position:relative}
.lh .q{font-weight:600;font-size:ZQSpx;line-height:1.1}
.lh .h{font-size:HBBpx;margin-top:6px}
.cl{margin-top:24px;background:var(--green);color:var(--deep);border-radius:18px;display:flex;align-items:center;justify-content:space-between;padding:18px 32px}
.cl .l{font-weight:700;font-size:28px;letter-spacing:.08em;line-height:1.1;text-transform:uppercase}
.cl .amt{font-weight:800;font-size:ZAMpx;line-height:1;white-space:nowrap}.cl .amt small{font-size:40px;margin-right:8px}
.fb{position:absolute;top:30px;right:64px;padding:10px 14px;border-radius:16px}.fb img{width:160px}
body.story .fb{position:static;align-self:flex-start;margin-bottom:22px}body.story .fb img{width:240px}
.wh{background:var(--cream);padding:28px var(--mx);flex:none;display:flex;align-items:center;gap:24px}
.wh .lg{flex:none;width:120px;height:120px;border-radius:50%;background:#fff;border:3px solid var(--tint);display:flex;align-items:center;justify-content:center;overflow:hidden}
.wh .lg img{width:100%;height:100%;object-fit:contain}.wh .lg.ms img{width:66%;height:auto}
.wh small{display:block;color:var(--forest);font-weight:700;font-size:20px;letter-spacing:.14em;text-transform:uppercase}
.wh b{display:block;color:var(--navy);font-weight:800;font-size:38px;line-height:1.1;margin-top:4px}
.wh span{display:block;color:var(--slate);font-size:22px;margin-top:6px}
body.story .wh{padding:48px var(--mx)}body.story .wh .lg{width:150px;height:150px}body.story .wh b{font-size:42px}
body.sq .wh{padding:18px var(--mx)}body.sq .wh .lg{width:96px;height:96px}body.sq .wh b{font-size:30px}body.sq .wh span{font-size:18px}body.sq .wh small{font-size:16px}
body.sq .lh{padding:22px var(--mx) 26px}body.sq .cl{margin-top:16px;padding:12px 26px}
</style>"""
def loc_ad(hero_bg, logo_html, small, name, sub, top_kick):
    return f"""{LOC_CSS}
<div class="top"><img class="logo" src="{LOGO}"><div class="kick" style="color:#445C44">Now serving YAKAP at<b>{top_kick}</b></div></div>
<div class="lh" style="background:{hero_bg}"><div class="badge fb"><img src="../../../brand/logos/accreditation/philhealth-yakap-gamot-accredited.svg"></div><div class="q">May PhilHealth ka?</div><div class="h">Libreng<br><span class="g">Gamot!</span></div>
<div class="cl"><div class="l">Claim<br>up to</div><div class="amt"><small>PHP</small>20,000</div></div></div>
<div class="stripe"></div>
<div class="wh">{logo_html}<div><small>{small}</small><b>{name}</b><span>{sub}</span></div></div>
FOOT_SMN"""
ADS["12-yakap-san-mateo-branch"] = ("#fff", loc_ad("linear-gradient(180deg,rgba(2,42,79,.88),rgba(2,42,79,.94)),url(pharmacy.webp) center 45%/cover", '<div class="lg ms"><img src="../../../brand/logos/medsource/medsource-icon.svg"></div>', "Claim it here", "MedSource San Mateo", "RNC Building, B125 L2-F Gen. Luna Ave., Ampid I", "San Mateo branch"))
ADS["13-yakap-st-mattheus"] = ("#fff", loc_ad("var(--forest)", '<div class="lg"><img src="st-mattheus-logo.png"></div>', "Now also serving at", "St. Mattheus Medical Hospital", "San Mateo, Rizal", "St. Mattheus"))
ADS["14-yakap-antipolo-centro-de-medikal"] = ("#fff", loc_ad("linear-gradient(180deg,#2F4530,#445C44)", '<div class="lg"><img src="acmh-logo.png"></div>', "Now also serving at", "Antipolo Centro de Medikal Hospital", "Antipolo, Rizal", "Antipolo Centro de Medikal"))

# 3 Equipment carousel: 1080x1080 cards + one story
CARDS = [("c-beds.jpg", "Hospital beds", "For wards, clinics and home care"), ("c-wheelchairs.jpg", "Wheelchairs", "Standard and transport"),
         ("c-mobility.jpg", "Mobility aids", "Rollators and walkers"), ("c-devices.jpg", "Diagnostic devices", "BP monitors, nebulizers and more")]
CAR_CSS = """<style>
.pic{flex:1 1 auto;background-size:cover;background-position:center}
.cap{background:var(--forest);color:#fff;padding:32px var(--mx) 34px;flex:none;display:flex;justify-content:space-between;align-items:center}
.cap .h{font-size:64px}.cap p{font-size:25px;opacity:.95;margin-top:6px}
.num{font-weight:800;font-size:22px;letter-spacing:.12em;color:var(--green)}
.bar{background:var(--navy);color:#fff;flex:none;padding:26px var(--mx) PBpx;display:flex;justify-content:space-between;align-items:center}
.bar b{font-size:34px}.bar span{font-weight:700;font-size:19px;letter-spacing:.14em;text-transform:uppercase;color:var(--green)}
</style>"""

def car_card(i, img, name, sub):
    return f"""{CAR_CSS}TOP_W<div class="pic" style="background-image:url({img})"></div><div class="stripe"></div>
<div class="cap"><div><div class="h">{name}</div><p>{sub}</p></div><div class="num">0{i} / 05</div></div>
<div class="bar"><span>Call or text San Mateo</span><b>0956 783 2775</b></div>"""

CAR_END = """<style>
.mid{flex:1 1 auto;background:var(--navy);color:#fff;padding:6px var(--mx) 40px}
.mid .h{font-size:HB3px}.mid p{font-size:28px;margin-top:16px;opacity:.95}
.thumbs{display:grid;grid-template-columns:1fr 1fr;gap:14px}.thumbs div{height:300px;border-radius:18px;background-size:cover;background-position:center;border:3px solid var(--green)}
body.card .thumbs{display:none}
</style>
TOP_N<div class="mid ev"><div class="grp"><div class="h">Equip your<br>facility in<br><span class="g">one order</span></div><p>From the ER to the ward. Wholesale prices for hospitals and businesses.</p></div><div class="thumbs"><div style="background-image:url(c-beds.jpg)"></div><div style="background-image:url(c-wheelchairs.jpg)"></div><div style="background-image:url(c-mobility.jpg)"></div><div style="background-image:url(c-devices.jpg)"></div></div></div>
FOOT_FOREST"""

def subst(body, cls, PB):
    body = (body.replace("TOP_W", top(LOGO, "#445C44")).replace("TOP_N", top(LOGOW, "#fff")).replace("TOP_F", top(LOGOW, "#fff"))
            .replace("TOP_C", top(LOGO, "#033F75")).replace("TOP_GR", top(LOGOW, "#022A4F"))
            .replace("FOOT_NAVY_Q", foot("var(--navy)", "Get quote")).replace("FOOT_NAVY", foot("var(--navy)"))
            .replace("FOOT_FOREST", foot("var(--forest)")).replace("TOP_Y", top(LOGOW, "#fff", "San Mateo, Rizal", "Now in"))
            .replace("TOP_SLW", top(LOGO, "#445C44", "Sta. Lucia Mall branch", "Now at our")).replace("TOP_SLC", top(LOGO, "#033F75", "Sta. Lucia Mall branch", "PhilHealth YAKAP GAMOT"))
            .replace("FOOT_SLN", foot("var(--navy)", "Message us", "PhilHealth YAKAP hotline", "0927 663 4020", "Unit G1-21, Ground Level, Sta Lucia Mall Bldg 1, Felix Ave., Cainta, Rizal"))
            .replace("FOOT_SLF", foot("var(--forest)", "Message us", "PhilHealth YAKAP hotline", "0927 663 4020", "Unit G1-21, Ground Level, Sta Lucia Mall Bldg 1, Felix Ave., Cainta, Rizal"))
            .replace("TOP_SMC", top(LOGO, "#033F75", "San Mateo branch", "PhilHealth YAKAP GAMOT"))
            .replace("FOOT_SMF", foot("var(--forest)", "Message us", "PhilHealth YAKAP hotline", "0927 663 4020", "RNC Building, B125 L2-F Gen. Luna Ave., Ampid I, San Mateo, Rizal"))
            .replace("FOOT_SMN", foot("var(--navy)", "Message us", "PhilHealth YAKAP hotline", "0927 663 4020", "RNC Building, B125 L2-F Gen. Luna Ave., Ampid I, San Mateo, Rizal"))
            .replace("FOOT_Y", foot("var(--forest)", "Message us", "PhilHealth YAKAP hotline", "0927 663 4020")).replace("CHK", CHK))
    return body

LAND_CSS = """
.L{display:grid;grid-template-columns:660px 540px;width:1200px;height:628px}
.lt{padding:40px 44px 34px 48px;display:flex;flex-direction:column;justify-content:space-between}
.lt .logo{height:52px}
.lt .k{font-weight:700;font-size:16px;letter-spacing:.16em;text-transform:uppercase;margin-top:6px}
.lt .h{font-size:LHpx;line-height:.96}
.lt .sb{font-size:21px;line-height:1.35;margin-top:12px}
.lt .cta{display:flex;align-items:flex-end;justify-content:space-between;gap:16px}
.lt .lab{font-size:15px;margin-bottom:4px}.lt .ph{font-size:40px}
.lt .tg{font-weight:700;font-size:22px;white-space:nowrap}.lt .tg small{font-weight:500;font-size:13px;letter-spacing:.14em;text-transform:uppercase;margin-right:8px;vertical-align:3px}
.rt{position:relative;background-size:cover;background-position:center;border-left:10px solid var(--green)}
.rt.pad{padding:40px 44px;display:flex;flex-direction:column;justify-content:center;gap:14px}
.rt .li{font-size:23px}.rt .ck{width:32px;height:32px}
.rt .tile{background:var(--cream);color:var(--navy);border-radius:14px;padding:20px 16px;font-weight:700;font-size:21px;display:flex;align-items:center;gap:12px}
.rt .tiles{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.rt .thumbs{display:grid;grid-template-columns:1fr 1fr;gap:10px;height:100%}
.rt .thumbs div{border-radius:14px;background-size:cover;background-position:center}
.rt .fld{background:#fff;border-radius:10px;padding:12px 16px;font-size:19px;color:var(--slate)}
.rt .gq{background:var(--navy);color:#fff;text-align:center;font-weight:700;font-size:20px;letter-spacing:.08em;text-transform:uppercase;padding:14px;border-radius:10px}
.rt .cardw{background:#fff;border-radius:18px;padding:24px;display:flex;flex-direction:column;gap:10px;box-shadow:0 14px 30px rgba(2,42,79,.2)}
.rt .cardw .fld{border:2px solid var(--tint)}
.rt .ft{font-weight:700;color:var(--forest);font-size:15px;letter-spacing:.14em;text-transform:uppercase}
.lst{display:flex;align-items:center;gap:14px}.lst span{flex:none;width:40px;height:40px;border-radius:50%;background:var(--green);color:var(--deep);font-weight:800;font-size:22px;display:flex;align-items:center;justify-content:center}
.lst b{display:block;font-weight:700;font-size:20px;line-height:1.15}.lst small{display:block;font-size:16px;opacity:.85;margin-top:2px}
.claimL{display:flex;align-items:center;gap:16px;margin-top:14px}.claimL .l{font-weight:700;font-size:20px;letter-spacing:.08em;line-height:1.1;text-transform:uppercase;border-left:6px solid var(--green);padding-left:12px}
.claimL .amt{font-weight:800;font-size:60px;line-height:1}.claimL .amt small{font-size:28px;color:var(--green);margin-right:6px}
"""

def land(bg, fg, logo, kick, head, sub, right, lab="Call or text San Mateo", phone="0956 783 2775", tagc="#fff", acc="var(--green)"):
    return f"""<div class="L" style="background:{bg};color:{fg}"><div class="lt">
<div><img class="logo" src="{logo}"><div class="k" style="color:{acc}">{kick}</div></div>
<div><div class="h">{head}</div>{sub}</div>
<div class="cta"><div><div class="lab" style="color:{acc};white-space:nowrap">{lab}</div><div class="ph">{phone}</div></div><div class="tg" style="color:{tagc}"><small>Certified</small>#Med<span style="color:{acc}">Mura</span></div></div>
</div>{right}</div>"""

def chk(items, cls="li"):
    return "".join(f'<div class="{cls}">{CHK} {i}</div>' for i in items)

SB = lambda t: f'<div class="sb">{t}</div>'
KICK = "For hospitals and businesses, San Mateo"
LAND = {
 "1-hospital-partner": land("var(--forest)", "#fff", LOGOW, KICK, 'Your hospital\'s<br><span class="g">one-stop supplier</span>', SB("Medical supplies and equipment at wholesale prices. Bulk orders welcome."), '<div class="rt" style="background-image:url(bed.webp)"></div>'),
 "2-direct-importer": land("var(--navy)", "#fff", LOGOW, KICK, 'Direct<br><span class="g">importer</span><br>prices', SB("Skip the middleman. Lower bulk prices, steady stock."), '<div class="rt" style="background-image:url(showroom.webp)"></div>'),
 "3-equipment-carousel": land("var(--navy)", "#fff", LOGOW, KICK, 'Equip your<br>facility in<br><span class="g">one order</span>', SB("Beds, wheelchairs, mobility aids and devices."), '<div class="rt pad" style="background:var(--cream)"><div class="thumbs"><div style="background-image:url(c-beds.jpg)"></div><div style="background-image:url(c-wheelchairs.jpg)"></div><div style="background-image:url(c-mobility.jpg)"></div><div style="background-image:url(c-devices.jpg)"></div></div></div>'),
 "4-bulk-consumables": land("var(--forest)", "#fff", LOGOW, KICK, 'Bulk<br>consumables,<br><span class="g">restocked fast</span>', SB("By the box or by the case."), '<div class="rt pad" style="background:var(--navy)"><div class="tiles">' + chk(["Gloves","Syringes","Gauze","Face masks","IV sets","Cotton, alcohol"], "tile") + '</div></div>'),
 "5-company-clinics": land("var(--cream)", "var(--navy)", LOGO, KICK, 'Stock your<br><span style="color:var(--forest)">company clinic</span>', SB("For factories, offices and schools. All from one supplier."), '<div class="rt pad" style="background:#fff;color:var(--navy)">' + chk(["First-aid kits and refills","BP monitors and thermometers","Clinic beds and wheelchairs","Emergency and wound care"]) + '</div>', tagc="var(--navy)"),
 "6-request-quotation": land("var(--green)", "var(--deep)", LOGOW, KICK, 'Request a<br><span style="color:#fff">quotation</span>', SB("Send your list. We'll send our best wholesale price."), '<div class="rt pad" style="background:var(--forest);border-left-color:var(--navy)"><div class="cardw"><div class="ft">Quotation request</div><div class="fld">Hospital or company name</div><div class="fld">Items and quantities</div><div class="fld">Contact number</div><div class="gq">Get quote</div></div></div>', tagc="var(--deep)", acc="#fff"),
 "7-nationwide-shipping": land("var(--navy)", "#fff", LOGOW, KICK, 'Delivered to<br>your facility,<br><span class="g">nationwide</span>', SB("In-store pickup in San Mateo or shipping anywhere in the Philippines."), '<div class="rt" style="background-image:url(showroom.webp);background-position:20% 40%"></div>'),
 "9-yakap-how-to-claim": land("var(--cream)", "var(--navy)", LOGO, "PhilHealth YAKAP GAMOT, Sta. Lucia Mall", 'How to claim<br>your <span style="color:var(--forest)">libreng<br>YAKAP gamot</span>', SB("5 easy steps. Up to PHP 20,000 a year."),
   '<div class="rt pad" style="background:var(--navy);color:#fff;gap:16px">' + "".join(f'<div class="lst"><span>{i}</span><div><b>{a}</b><small>{b}</small></div></div>' for i,a,b in [(1,"Register to YAKAP","eGovPH app, PhilHealth office or clinic"),(2,"Choose your YAKAP clinic","Your first visit makes it yours"),(3,"Get your free check-up","Consultation and lab tests"),(4,"Get your GAMOT prescription","With its security code"),(5,"Claim at MedSource Sta. Lucia","Bring the code and a valid ID")]) + '</div>', "YAKAP hotline", "0927 663 4020", tagc="var(--navy)"),
 "10-yakap-flyer-sta-lucia": land("var(--forest)", "#fff", LOGOW, "Now at our Sta. Lucia Mall branch", '<div style="font-size:30px;font-weight:600;text-transform:none;margin-bottom:6px">May PhilHealth ka?</div>Libreng <span class="g">gamot!</span>', '<div class="claimL"><div class="l">Claim<br>up to</div><div class="amt"><small>PHP</small>20,000</div></div><div class="sb" style="font-size:18px">Bring your YAKAP prescription code and a valid ID.</div>', '<div class="rt" style="background-image:url(pharmacy.webp)"><div class="badge" style="position:absolute;top:24px;right:24px;padding:12px 16px;border-radius:18px"><img src="../../../brand/logos/accreditation/philhealth-yakap-gamot-accredited.svg" style="width:190px"></div></div>', "YAKAP hotline", "0927 663 4020"),
 "8-yakap-libreng-gamot": land("var(--navy)", "#fff", LOGOW, "Now in San Mateo, Rizal", '<div style="font-size:30px;font-weight:600;text-transform:none;margin-bottom:6px">May PhilHealth ka?</div>Libreng <span class="g">gamot!</span>', '<div class="claimL"><div class="l">Claim<br>up to</div><div class="amt"><small>PHP</small>20,000</div></div><div class="sb" style="font-size:18px">Also serving at St. Mattheus Medical Hospital</div>', '<div class="rt" style="background-image:url(pharmacy.webp)"></div>', "YAKAP hotline", "0927 663 4020"),
}

SIZES = {"sq": (1080, 1080, 44, 30), "story": (1080, 1920, 124, 120), "card": (1080, 1080, 50, 30), "land": (1200, 628, 0, 0)}
HB = {"sq": dict(HBA=72, HBB=132, HB1=64, HB2=92, HB3=92, HB4=70, HB5=80, HB6=88, HB7=76, HB8=112, ZQS=36, ZAM=78), "story": dict(HBA=112, HBB=168, HB1=104, HB2=160, HB3=140, HB4=116, HB5=120, HB6=140, HB7=124, HB8=168, ZQS=50, ZAM=100), "land": dict(LH=66),
      "card": dict(HB3=92)}

def page(body, bg, cls):
    W, H, PT, PB = SIZES[cls]
    css = CSS + LAND_CSS
    for w in (400, 500, 600, 700, 800):
        css = css.replace(f"F{w}", f"{F}{ {400:'Regular',500:'Medium',600:'SemiBold',700:'Bold',800:'ExtraBold'}[w]}.ttf")
    html = f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body class="{cls}" style="background:{bg}"><div class="page">{subst(body, cls, PB)}</div></body></html>'
    for k, v in {"WW": W, "HH": H, "PT": PT, "PB": PB, **HB.get(cls, {})}.items():
        html = html.replace(k, str(v))
    return html, W, H


B_ACC = '../../../brand/logos/accreditation/philhealth-yakap-gamot-accredited.svg'
LAND["11-yakap-how-to-claim-san-mateo"] = (LAND["9-yakap-how-to-claim"].replace("PhilHealth YAKAP GAMOT, Sta. Lucia Mall", "PhilHealth YAKAP GAMOT, San Mateo")
    .replace("<b>Claim at MedSource Sta. Lucia</b><small>Bring the code and a valid ID</small>", "<b>Claim at MedSource</b><small>San Mateo RNC Building or St. Mattheus</small>"))
def loc_land(kick, logo_panel):
    return land("var(--navy)", "#fff", LOGOW, kick, '<div style="font-size:30px;font-weight:600;text-transform:none;margin-bottom:6px">May PhilHealth ka?</div>Libreng <span class="g">gamot!</span>',
        '<div class="claimL"><div class="l">Claim<br>up to</div><div class="amt"><small>PHP</small>20,000</div></div>', logo_panel, "YAKAP hotline", "0927 663 4020")
def logo_panel(img, name, sub):
    return (f'<div class="rt pad" style="background:var(--cream);color:var(--navy);align-items:center;text-align:center;gap:10px">'
            f'<div class="badge" style="position:absolute;top:20px;right:20px;padding:8px 12px;border-radius:14px"><img src="{B_ACC}" style="width:120px"></div>'
            f'<div style="width:190px;height:190px;border-radius:50%;background:#fff;border:3px solid var(--tint);overflow:hidden;display:flex;align-items:center;justify-content:center;margin-top:30px"><img src="{img}" style="width:100%;height:100%;object-fit:contain"></div>'
            f'<div style="font-weight:700;font-size:15px;letter-spacing:.14em;text-transform:uppercase;color:var(--forest)">Now also serving at</div><div style="font-weight:800;font-size:28px;line-height:1.15">{name}</div><div style="font-size:17px;color:var(--slate)">{sub}</div></div>')
LAND["12-yakap-san-mateo-branch"] = loc_land("Now in San Mateo, Rizal", f'<div class="rt" style="background-image:url(pharmacy.webp)"><div class="badge" style="position:absolute;top:24px;right:24px;padding:12px 16px;border-radius:18px"><img src="{B_ACC}" style="width:170px"></div><div style="position:absolute;left:24px;right:24px;bottom:24px;background:#fff;border-radius:16px;padding:14px 18px;color:var(--navy)"><div style="font-weight:800;font-size:22px">MedSource San Mateo</div><div style="font-size:15px;color:var(--slate)">RNC Building, Gen. Luna Ave., Ampid I</div></div></div>')
LAND["13-yakap-st-mattheus"] = loc_land("Now serving YAKAP at St. Mattheus", logo_panel("st-mattheus-logo.png", "St. Mattheus Medical Hospital", "San Mateo, Rizal"))
LAND["14-yakap-antipolo-centro-de-medikal"] = loc_land("Now serving YAKAP in Antipolo", logo_panel("acmh-logo.png", "Antipolo Centro de Medikal Hospital", "Antipolo, Rizal"))

def main():
    Y = OUT.parent / "2026-12-15-yakap-san-mateo-ad"
    Z = OUT.parent / "2026-12-15-yakap-sta-lucia-ads"; Z.mkdir(exist_ok=True)
    W2 = OUT.parent / "2026-12-15-yakap-san-mateo-set"; W2.mkdir(exist_ok=True)
    route = lambda slug: Y if slug.startswith("8-") else Z if slug.startswith(("9-", "10-")) else W2 if slug.startswith(("11-", "12-", "13-", "14-")) else OUT
    jobs = []
    for slug, (bg, body) in ADS.items():
        d = route(slug)
        if not slug.startswith(("9-", "11-")):
            jobs.append((d, f"{slug}-square", body, bg, "sq"))
        jobs.append((d, f"{slug}-vertical", body, bg, "story"))
    for i, html in enumerate(YK_CARDS, 1):
        jobs.append((route("9-"), f"9-yakap-how-to-claim-card{i}-square", html, "#445C44", "card"))
    for i, html in enumerate(SM_CARDS, 1):
        jobs.append((route("11-"), f"11-yakap-how-to-claim-san-mateo-card{i}-square", html, "#445C44", "card"))
    for i, c in enumerate(CARDS, 1):
        jobs.append((OUT, f"3-equipment-carousel-card{i}-square", car_card(i, *c), "#fff", "card"))
    jobs.append((OUT, "3-equipment-carousel-card5-square", CAR_END, "#033F75", "card"))
    jobs.append((OUT, "3-equipment-carousel-vertical", CAR_END, "#033F75", "story"))
    for slug, body in LAND.items():
        d = route(slug)
        jobs.append((d, f"{slug}-horizontal", body, "#fff", "land"))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for d, name, body, bg, cls in jobs:
            html, W, H = page(body, bg, cls)
            f = SRC / "_tmp.html"; f.write_text(html)
            pg = b.new_page(viewport={"width": W, "height": H}); pg.goto(f.as_uri()); pg.wait_for_timeout(400)
            pg.screenshot(path=str(d / f"{name}-{W}x{H}.png")); pg.close()
        f.unlink(); b.close()

if __name__ == "__main__":
    main()
