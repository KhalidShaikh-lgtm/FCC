# Shared site header + footer. One source of truth, used by ui.shell (new pages) and by the Worker (legacy pages).
PHONE_TEL = "+18884915666"
PHONE_TXT = "(888) 491-5666"

STATES = [("al","Alabama"),("ak","Alaska"),("az","Arizona"),("ar","Arkansas"),("ca","California"),("co","Colorado"),("ct","Connecticut"),("de","Delaware"),("dc","District of Columbia"),("fl","Florida"),("ga","Georgia"),("hi","Hawaii"),("id","Idaho"),("il","Illinois"),("in","Indiana"),("ia","Iowa"),("ks","Kansas"),("ky","Kentucky"),("la","Louisiana"),("me","Maine"),("md","Maryland"),("ma","Massachusetts"),("mi","Michigan"),("mn","Minnesota"),("ms","Mississippi"),("mo","Missouri"),("mt","Montana"),("ne","Nebraska"),("nv","Nevada"),("nh","New Hampshire"),("nj","New Jersey"),("nm","New Mexico"),("ny","New York"),("nc","North Carolina"),("nd","North Dakota"),("oh","Ohio"),("ok","Oklahoma"),("or","Oregon"),("pa","Pennsylvania"),("ri","Rhode Island"),("sc","South Carolina"),("sd","South Dakota"),("tn","Tennessee"),("tx","Texas"),("ut","Utah"),("vt","Vermont"),("va","Virginia"),("wa","Washington"),("wv","West Virginia"),("wi","Wisconsin"),("wy","Wyoming")]

CHEV = '<svg class="yh-chev" width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
GLASS = '<svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.8" fill="none" stroke="currentColor" stroke-width="2"/><path d="M13 13l5 5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
PHONE = '<svg width="16" height="16" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 2h3l1.5 4-2 1.3a10 10 0 005.2 5.2L14 10.5l4 1.5v3a2 2 0 01-2 2A14 14 0 013 4a2 2 0 012-2z" fill="currentColor"/></svg>'

MENUS = [
 ("Get Internet", [("/", "Check my ZIP code", "See who serves your address"), ("/compare", "Compare providers", "Xfinity vs Spectrum and more"), ("/internet", "Internet by state", "Providers in every state"), ("/moving", "Moving? Get set up", "Transfer or switch internet")]),
 ("Resources", [("/help", "Fix a problem", "Router lights, resets, outages"), ("/providers", "Support phone numbers", "Official numbers for each provider"), ("/guides", "Guides", "Plain-language internet guides"), ("/methodology", "How we get our data", "Sources and limits")]),
 ("Tools", [("/speed-test", "Internet speed test", "Free, takes about 30 seconds"), ("/tools/internet-speed-calculator", "How much speed do you need?", "Speed calculator"), ("/tools/promo-price-calculator", "Promo price calculator", "Your bill after the promo"), ("/outages", "Is my internet down?", "Live outage reports"), ("/tools/wifi-or-internet-problem", "Wi-Fi or internet problem?", "Find the cause fast"), ("/tools", "All free tools", "Calculators and checkers")]),
]

def header(active=""):
    dd = ""
    for i, (label, items) in enumerate(MENUS):
        links = "".join(f'<a href="{u}"><b>{t}</b><span>{d}</span></a>' for u, t, d in items)
        dd += f'<div class="yh-dd"><button type="button" class="yh-b" aria-haspopup="true" aria-expanded="false">{label}{CHEV}</button><div class="yh-menu">{links}</div></div>'
    return ('<div class="yh" data-ybc-chrome>'
            '<div class="yh-disc"><div class="yw">We may earn money when you click our links. <a href="/about">How we make money</a>'
            '<button type="button" class="yh-x" aria-label="Dismiss notice">&times;</button></div></div>'
            '<header class="yh-main"><div class="yw yh-row">'
            '<a class="yh-logo" href="/"><svg width="34" height="34" viewBox="0 0 34 34" aria-hidden="true"><rect x="5" y="3" width="24" height="28" rx="4" fill="none" stroke="#0f2233" stroke-width="2.4"/><rect x="10" y="11" width="14" height="5" fill="#ffd84d"/><path d="M10 22h9" stroke="#0f2233" stroke-width="2.4" stroke-linecap="round"/><path d="M19 24l3 3 6-7" stroke="#0a8f6a" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>YourBillCheck</a>'
            '<button type="button" class="yh-burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>'
            f'<nav class="yh-nav" aria-label="Main">{dd}<a class="yh-l" href="/bills">Lower Your Bill</a><a class="yh-l" href="/moving">Moving</a></nav>'
            f'<div class="yh-right"><a class="yh-call" href="tel:{PHONE_TEL}">{PHONE}<span>{PHONE_TXT}</span></a>'
            f'<button type="button" class="yh-search" aria-label="Search by ZIP code" aria-expanded="false">{GLASS}<span>Search</span></button></div>'
            '</div>'
            '<div class="yh-sp"><div class="yw"><form class="yh-zf" onsubmit="var z=this.z.value.trim();if(/^\\d{5}$/.test(z)){location.href=\'/internet/\'+z}else{this.z.focus()}return false">'
            '<label for="yhz">Find internet providers by ZIP code</label><div><input id="yhz" name="z" inputmode="numeric" maxlength="5" placeholder="Enter ZIP code" autocomplete="postal-code"><button type="submit">Search providers</button></div></form></div></div>'
            '</header></div>')

def footer(disclaimers=None):
    states = "".join(f'<a href="/internet/{c}">{n}</a>' for c, n in STATES)
    opts = '<option value="">Browse by State</option>' + "".join(f'<option value="{c}">{n}</option>' for c, n in STATES)
    pop = [("tx", "Texas"), ("ca", "California"), ("fl", "Florida"), ("ny", "New York"), ("il", "Illinois"), ("ga", "Georgia")]
    popl = "".join(f'<a href="/internet/{c}">{n} Internet Providers</a>' for c, n in pop)
    disc = disclaimers or ('<p>YourBillCheck is an independent comparison and sales service. We are not affiliated with, endorsed by, or sponsored by any provider, and (888) 491-5666 is our own line, not a provider\'s customer service number. Provider names are trademarks of their owners and are used only to identify the service.</p>'
                           '<p>We may earn a commission from providers when you sign up through us. Plans, prices and availability vary by address and change without notice.</p>')
    return ('<footer class="yf" data-ybc-chrome><div class="yw"><div class="yf-cols">'
            '<div><h4>Providers</h4><a href="/compare">Compare Providers</a><a href="/providers">Provider Support Numbers</a><a href="/bills">Why Is My Bill So High?</a><a href="/moving">Moving Guides</a>'
            '<form class="yf-zip" onsubmit="var z=this.z.value.trim();if(/^\\d{5}$/.test(z)){location.href=\'/internet/\'+z}return false"><input name="z" inputmode="numeric" maxlength="5" placeholder="Search by ZIP" aria-label="ZIP code"><button type="submit" aria-label="Search">' + GLASS + '</button></form>'
            f'<select class="yf-sel" aria-label="Browse by state" onchange="if(this.value)location.href=\'/internet/\'+this.value">{opts}</select></div>'
            f'<div><h4>Resources</h4>{popl}</div>'
            '<div><h4>Internet Tools</h4><a href="/speed-test">Internet Speed Test</a><a href="/guides/how-much-internet-speed-do-you-need">How Much Speed Do You Need?</a><a href="/help">Fix a Problem</a><a href="/help/router-red-light">Router Red Light Fixer</a>'
            '<h5>Provider speed tests</h5><span class="yf-chips"><a href="/speed-test/xfinity">Xfinity</a><a href="/speed-test/spectrum">Spectrum</a><a href="/speed-test/att">AT&amp;T</a><a href="/speed-test/verizon">Verizon</a></span></div>'
            f'<div><h4>Connect with Us</h4><p class="yf-call"><b>Need help finding internet? Call <a href="tel:{PHONE_TEL}">{PHONE_TXT}</a></b></p><a href="/about">About</a><a href="/editorial-policy">Editorial Policy</a><a href="/methodology">How We Get Our Data</a><a href="/privacy">Privacy Policy</a><a href="/terms">Terms</a></div>'
            '</div>'
            f'<details class="yf-states"><summary>All states</summary><div>{states}</div></details>'
            f'<div class="yf-legal">{disc}<p class="yf-addr">&copy; 2026 YourBillCheck, 4550 W Buckingham Rd, Garland, TX 75042</p></div>'
            '</div></footer>')

CSS = """
.yh,.yh *,.yf,.yf *{box-sizing:border-box}
.yh,.yf{font-family:Figtree,"Segoe UI",system-ui,-apple-system,sans-serif;color:#0f2233;line-height:1.4;font-size:16px;text-align:left}
.yh a,.yf a{text-decoration:none}
.yw{max-width:1180px;margin:0 auto;padding:0 24px}
.yh-disc{background:#f4f5f7;color:#4a5b6b;font-size:14px}
.yh-disc .yw{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:34px}
.yh-disc a{color:#4a5b6b;text-decoration:underline;margin-left:4px}
.yh-x{border:0;background:none;font-size:22px;line-height:1;color:#4a5b6b;cursor:pointer;padding:0 2px;margin-left:auto}
.yh header.yh-main,header.yh-main{position:sticky;top:0;z-index:50;background:#fff;border-bottom:1px solid #e3e8ee;box-shadow:0 1px 0 rgba(15,34,51,.03);margin:0;padding:0;display:block}
.yh-row{display:flex;align-items:center;gap:28px;min-height:76px}
.yh-logo{display:flex;align-items:center;gap:10px;font:800 24px/1 "Bricolage Grotesque",Figtree,system-ui,sans-serif;letter-spacing:-.02em;color:#0f2233!important;white-space:nowrap}
.yh-logo img{width:36px;height:36px;display:block}
.yh-logo i{font-style:normal;display:grid;place-items:center;width:34px;height:34px;border-radius:10px;background:#0a8f6a;color:#fff;font-size:19px}
.yh-nav{display:flex;align-items:center;gap:6px;flex:1;margin:0;padding:0}
.yh-dd{position:relative}
.yh-b,.yh-l{font:700 17px/1 Figtree,system-ui,sans-serif;color:#13294b!important;background:none;border:0;padding:12px 14px;border-radius:10px;cursor:pointer;display:flex;align-items:center;gap:7px;white-space:nowrap}
.yh-b:hover,.yh-l:hover,.yh-dd:focus-within>.yh-b{color:#0a8f6a!important;background:#eef7f3}
.yh-chev{transition:transform .15s}
.yh-menu{display:none;position:absolute;left:0;top:100%;min-width:290px;background:#fff;border:1px solid #e3e8ee;border-radius:14px;box-shadow:0 22px 44px -18px rgba(15,34,51,.28);padding:8px;margin-top:4px}
.yh-menu a{display:block;padding:11px 14px;border-radius:10px;color:#0f2233}
.yh-menu a b{display:block;font-weight:700;font-size:16px}
.yh-menu a span{display:block;font-size:13.5px;color:#58697a;margin-top:2px}
.yh-menu a:hover{background:#eef7f3}.yh-menu a:hover b{color:#0a8f6a}
.yh-dd:hover>.yh-menu,.yh-dd.open>.yh-menu,.yh-dd:focus-within>.yh-menu{display:block}
.yh-dd:hover .yh-chev,.yh-dd.open .yh-chev{transform:rotate(180deg)}
.yh-right{display:flex;align-items:center;gap:8px;margin-left:auto}
.yh-call{display:flex;align-items:center;gap:8px;font:800 16px/1 Figtree,system-ui,sans-serif;color:#0a8f6a!important;padding:10px 14px;border-radius:10px;white-space:nowrap}
.yh-call:hover{background:#eef7f3}
.yh-search{display:flex;align-items:center;gap:8px;font:800 17px/1 Figtree,system-ui,sans-serif;color:#fff;background:#0a8f6a;border:0;border-radius:10px;padding:12px 18px;cursor:pointer}
.yh-search:hover{background:#087a5a}
.yh-burger{display:none;margin-left:auto;background:none;border:1.5px solid #e3e8ee;border-radius:10px;width:44px;height:44px;cursor:pointer;padding:0;flex-direction:column;align-items:center;justify-content:center;gap:5px}
.yh-burger span{display:block;width:20px;height:2px;background:#0f2233;border-radius:2px}
.yh-sp{display:none;border-top:1px solid #e3e8ee;background:#f7faf9;padding:18px 0}
.yh-sp.open{display:block}
.yh-zf label{display:block;font-weight:700;margin-bottom:8px}
.yh-zf div{display:flex;gap:10px;flex-wrap:wrap}
.yh-zf input{flex:1;min-width:200px;max-width:340px;padding:13px 14px;border:1.5px solid #cfd8e1;border-radius:10px;font:600 17px Figtree,system-ui,sans-serif}
.yh-zf button{background:#0a8f6a;color:#fff;border:0;border-radius:10px;padding:13px 20px;font:800 16px Figtree,system-ui,sans-serif;cursor:pointer}
@media(min-width:961px) and (max-width:1240px){
 .yh-row{gap:12px}.yh-nav{gap:0}.yh-right{gap:4px}
 .yh-logo{font-size:21px;gap:8px}
 .yh-b,.yh-l{font-size:15.5px;padding:12px 8px;gap:5px}
 .yh-call{padding:10px 8px}
 .yh-search{padding:12px 13px}.yh-search span{display:none}
}
@media(max-width:960px){
 .yh-row{min-height:64px;flex-wrap:wrap;gap:0;padding-top:8px;padding-bottom:8px}
 .yh-burger{display:flex}
 .yh-right{display:none}
 .yh-nav{display:none;order:3;width:100%;flex-direction:column;align-items:stretch;gap:0;padding:8px 0 12px;border-top:1px solid #e3e8ee;margin-top:8px}
 .yh.m-open .yh-nav{display:flex}
 .yh.m-open .yh-right{display:flex;order:4;width:100%;padding-bottom:10px}
 .yh-b,.yh-l{width:100%;justify-content:space-between;padding:14px 8px}
 .yh-menu{position:static;box-shadow:none;border:0;border-left:3px solid #cfe8dd;border-radius:0;margin:0 0 6px 8px;padding:2px 0 2px 6px;min-width:0}
 .yh-dd:hover>.yh-menu{display:none}.yh-dd.open>.yh-menu{display:block}
 .yh-call span{display:inline}
 .yw{padding:0 16px}
}
.yf{background:#f4f5f7;border-top:1px solid #e3e8ee;margin:48px 0 0;padding:44px 0 34px;display:block;color:#13294b}
.yf-cols{display:grid;grid-template-columns:repeat(4,1fr);gap:34px}
.yf h4{font:800 17px/1.2 Figtree,system-ui,sans-serif;color:#13294b;margin:0 0 16px}
.yf h5{font:800 14px/1.2 Figtree,system-ui,sans-serif;color:#13294b;margin:20px 0 10px}
.yf-cols a{display:block;color:#0f2233;padding:7px 0;font-size:16px}
.yf-cols a:hover{color:#0a8f6a;text-decoration:underline}
.yf-chips{display:flex;flex-wrap:wrap;gap:8px}
.yf-chips a{display:inline-block;padding:6px 12px;border:1px solid #d5dde5;border-radius:99px;background:#fff;font-size:14px;font-weight:600}
.yf-zip{display:flex;margin:14px 0 12px;background:#fff;border:1.5px solid #d5dde5;border-radius:10px;overflow:hidden}
.yf-zip input{flex:1;min-width:0;border:0;padding:13px 14px;font:500 16px Figtree,system-ui,sans-serif;background:transparent}
.yf-zip input:focus{outline:none}
.yf-zip button{border:0;background:#fff;color:#58697a;padding:0 14px;cursor:pointer}
.yf-sel{width:100%;padding:13px 12px;border:1.5px solid #d5dde5;border-radius:10px;background:#fff;font:500 16px Figtree,system-ui,sans-serif;color:#58697a}
.yf-call{margin:0 0 12px;font-size:16px;line-height:1.45}
.yf-call a{display:inline!important;color:#0a8f6a!important;padding:0!important;white-space:nowrap}
.yf-states{margin-top:28px;border-top:1px solid #dde3ea;padding-top:16px;font-size:14.5px}
.yf-states summary{cursor:pointer;font-weight:700;color:#13294b}
.yf-states div{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:12px}
.yf-states a{color:#4a5b6b}
.yf-legal{margin-top:22px;border-top:1px solid #dde3ea;padding-top:18px;font-size:13.5px;color:#58697a;max-width:920px}
.yf-legal p{margin:0 0 10px}
.yf-addr{font-weight:600}
.yf b{display:inline;margin:0;font-family:inherit;color:inherit}
@media(max-width:900px){.yf-cols{grid-template-columns:1fr 1fr;gap:28px}}
@media(max-width:560px){.yf-cols{grid-template-columns:1fr}.yf{padding:32px 0 28px}}
"""

JS = """<script data-ybc-chrome>(function(){var h=document.querySelector('.yh');if(!h)return;
function closeAll(e){h.querySelectorAll('.yh-dd.open').forEach(function(d){if(!e||!d.contains(e.target)){d.classList.remove('open');d.querySelector('.yh-b').setAttribute('aria-expanded','false')}})}
h.querySelectorAll('.yh-b').forEach(function(b){b.addEventListener('click',function(ev){var d=b.parentNode,o=d.classList.contains('open');closeAll();if(!o){d.classList.add('open');b.setAttribute('aria-expanded','true')}ev.stopPropagation()})});
document.addEventListener('click',closeAll);
document.addEventListener('keydown',function(e){if(e.key==='Escape'){closeAll();var s=h.querySelector('.yh-sp');s.classList.remove('open')}});
var bg=h.querySelector('.yh-burger');bg.addEventListener('click',function(){var o=h.classList.toggle('m-open');bg.setAttribute('aria-expanded',o?'true':'false')});
var sb=h.querySelector('.yh-search'),sp=h.querySelector('.yh-sp');sb.addEventListener('click',function(){var o=sp.classList.toggle('open');sb.setAttribute('aria-expanded',o?'true':'false');if(o)setTimeout(function(){var i=document.getElementById('yhz');if(i)i.focus()},30)});
var x=h.querySelector('.yh-x');if(x)x.addEventListener('click',function(){h.querySelector('.yh-disc').style.display='none'});})();</script>"""

def bundle():
    return ("<!--YBC-CSS-->" + CSS + "<!--YBC-JS-->" + JS + "<!--YBC-HEADER-->" + header() + "<!--YBC-FOOTER-->" + footer() + "<!--YBC-END-->")
