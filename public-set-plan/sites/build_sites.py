"""Builds the three DR Experiences landing pages (v2: three distinct themes and layouts).
Run: python3 build_sites.py  -> writes crew.html, getaway.html, celebrate.html next to this file.
Design tokens and rationale: DESIGN.md. Content rules: ../DR_EXPERIENCES_LANDING_PAGES_PLAN.md."""
import html, os, json
OUT = os.path.dirname(os.path.abspath(__file__))
E = html.escape
TYPE_LABEL = {"REAL": "Real photo needed", "CREATED": "Created image", "PREF": "Created now, swap for real"}


STOCK_DIR = os.path.join(OUT, "img", "stock")
try:
    STOCK = json.load(open(os.path.join(STOCK_DIR, "credits.json")))
except (OSError, ValueError):
    STOCK = {}


def ph(pid, kind, desc, ratio="4/3", cls=""):
    if pid in STOCK and STOCK[pid].get("images"):
        imgs = STOCK[pid]["images"]
        slides = "".join(f'<img src="img/stock/{f}" alt="{E(alt)}" loading="lazy">' for f, alt in imgs)
        dots = "".join(f'<button type="button" aria-label="Show photo {n + 1} of {len(imgs)}" aria-current="{"true" if n == 0 else "false"}"></button>' for n in range(len(imgs)))
        return (f'<figure class="ph ph-photo ph-carousel {cls}" style="aspect-ratio:{ratio}" aria-roledescription="carousel" aria-label="{E(desc)}">'
                f'<div class="car-track" tabindex="0">{slides}</div><div class="car-dots">{dots}</div></figure>')
    if pid in STOCK and os.path.exists(os.path.join(STOCK_DIR, pid + ".jpg")):
        c = STOCK[pid]
        # no caption on photos (owner request); CC BY attribution lives in the page's "Example photo credits" list
        return f'<figure class="ph ph-photo {cls}" style="aspect-ratio:{ratio}"><img src="img/stock/{pid}.jpg" alt="{E(desc)}" loading="lazy"></figure>'
    return (f'<figure class="ph ph-{kind.lower()} {cls}" style="aspect-ratio:{ratio}">'
            f'<figcaption><span class="ph-id">{pid}</span><span class="ph-type">{TYPE_LABEL[kind]}</span>'
            f'<span class="ph-desc">{E(desc)}</span></figcaption></figure>')


# ---------------------------------------------------------------- shared pieces
FINE = "Flights, excursions, drinks and meals out, and gratuities not included. Your exact price depends on dates, group size and villa."

INCLUDED = [
    ("Private villa", "Private villa, private pool", "The whole villa is yours, minutes from the beach."),
    ("Meals", "Most meals made in your villa", "Breakfast and lunch fresh every full day. Your private chef cooks dinner every night but one, which we leave open for a night out."),
    ("Driver", "Private car service", "Airport pickup and drop-off, plus a driver for scheduled outings, with security along for those outings."),
    ("Concierge", "A concierge team, day or night", "Your personal concierge, plus a 24/7 AI concierge assistant for instant answers."),
    ("Excursions", "Excursions for less", "Booked by your concierge at least 15% below resort prices. Paid separately."),
    ("Early check-in", "Early check-in from 12pm", "Check in as early as 12pm, so your first afternoon starts at the pool."),
    ("Welcome kit", "Welcome kit", "Waiting for you when you arrive."),
]
NOT_INCLUDED = "Flights, excursions, drinks and meals out, gratuities, travel insurance."

BASE_FAQ = [
    ("Is this legit? How do I pay?", "You talk with a real person on our team, and get your exact quote in writing, before you pay anything. To reserve, you pay a 50% deposit by card through our secure checkout and sign our terms. The balance is due 30 days before you arrive."),
    ("What's not included?", "Flights, excursions, drinks and meals out (including your free night), gratuities and travel insurance. We recommend every guest buys their own travel insurance."),
    ("Who is my concierge?", "Your personal concierge handles your trip from booking to departure. Our AI concierge assistant is available 24/7 for quick answers, and anything it can't handle goes straight to your personal concierge and our team in the DR."),
    ("What if we have to cancel?", "Cancel 30 or more days before arrival and you get a full refund, minus a 5% booking fee. Closer to your trip, partial refunds apply under our published tiers, and we walk you through them before you pay anything. Date changes are possible for a rebooking fee, subject to availability."),
    ("How far is the beach?", "Our villas are minutes from the beach. On beach days your driver can bring all of your beach supplies, coolers included, and help you set up."),
    ("What about getting around safely?", "Your driver takes you to and from scheduled outings, security comes along, and your concierge always knows your plans."),
]


def faq_html(extra):
    return "".join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in extra + BASE_FAQ)


def form_html(p):
    occ = "".join(f"<option>{E(o)}</option>" for o in p["occasions"])
    return f"""<form id="lead" novalidate>
  <input type="hidden" id="f-page" name="page" value="{p['slug']}">
  <div class="hp" aria-hidden="true"><label for="f-web">Website</label><input id="f-web" name="website" tabindex="-1" autocomplete="off"></div>
  <div class="f"><label for="f-first">First name <span class="req">*</span></label><input id="f-first" name="first" autocomplete="given-name" required></div>
  <div class="f"><label for="f-last">Last name <span class="req">*</span></label><input id="f-last" name="last" autocomplete="family-name" required></div>
  <div class="f"><label for="f-email">Email <span class="req">*</span></label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
  <div class="f"><label for="f-phone">Mobile phone <span class="req">*</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
  <fieldset class="f full"><legend>Best way to reach you <span class="req">*</span></legend>
    <div class="chips">
      <label><input type="radio" name="method" value="Call" required><span>Call</span></label>
      <label><input type="radio" name="method" value="Text"><span>Text</span></label>
      <label><input type="radio" name="method" value="Email"><span>Email</span></label>
      <label><input type="radio" name="method" value="WhatsApp"><span>WhatsApp</span></label>
    </div></fieldset>
  <div class="f"><label for="f-size">Group size <span class="req">*</span></label><select id="f-size" name="size" required><option value="">Choose…</option><option>2</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option><option>8</option><option>9+</option></select></div>
  <div class="f"><label for="f-occ">What's the occasion? <span class="req">*</span></label><select id="f-occ" name="occasion" required><option value="">Choose…</option>{occ}</select></div>
  <div class="f"><label for="f-date">Date of arrival <span class="req">*</span></label><input id="f-date" name="arrival" type="date" required></div>
  <div class="f"><label for="f-nights">How many nights?</label><select id="f-nights" name="nights"><option value="">Not sure</option><option>3</option><option>4</option><option>5</option><option>6</option><option>7</option><option>8</option><option>9+</option></select></div>
  <div class="f"><label class="check" style="align-self:end;padding-bottom:12px"><input type="checkbox" id="f-flex" name="flexible"><span>Our dates are flexible</span></label></div>
  <div class="f full"><label for="f-notes">Anything we should know?</label><textarea id="f-notes" name="notes" placeholder="Birthdays, dietary needs, excursions you're curious about…"></textarea></div>
  <div class="f full"><label for="f-heard">How did you hear about us?</label><select id="f-heard" name="heard"><option value="">Choose…</option><option>Instagram</option><option>Facebook</option><option>A friend</option><option>Google</option><option>Other</option></select></div>
  <div class="f full"><label class="check"><input type="checkbox" id="f-sms" name="sms"><span>I agree to receive text messages from DR Experiences about my trip inquiry. Message and data rates may apply. Reply STOP to opt out. Consent isn't required to get a quote.</span></label></div>
  <div class="f full"><label class="check"><input type="checkbox" id="f-news" name="news"><span>Send me occasional emails with open dates and offers. Unsubscribe any time.</span></label></div>
  <p class="err f full" id="f-err" hidden>Please fill in the fields marked with *.</p>
  <button class="btn" type="submit">{E(p['cta'])}</button>
</form>
<div class="thanks" id="thanks" hidden tabindex="-1">
  <h3>Got it, <span id="t-name"></span>.</h3>
  <p class="t-quote" id="t-quote" hidden></p>
  <p>A member of our team will reach out by <b id="t-method"></b> during business hours (10am to 4pm ET) to start planning your trip.</p>
  <p class="pv" id="t-pv">Preview: this form isn't connected to the sales team yet, so nothing was sent. On the live site it will create a lead in the CRM and alert the team.</p>
</div>"""


JS = """<script>
var QUOTE_URL=__QUOTE_URL__;
(function(){
  var form=document.getElementById('lead'),err=document.getElementById('f-err'),thanks=document.getElementById('thanks');
  form.addEventListener('submit',function(e){
    e.preventDefault();
    if(document.getElementById('f-web').value){return;}
    if(!form.checkValidity()){err.hidden=false;form.reportValidity();return;}
    err.hidden=true;
    document.getElementById('t-name').textContent=document.getElementById('f-first').value.trim();
    var m=form.querySelector('input[name=method]:checked');
    document.getElementById('t-method').textContent=m?m.value.toLowerCase():'your preferred method';
    function done(){form.hidden=true;thanks.hidden=false;thanks.focus();}
    if(!QUOTE_URL){done();return;}
    var btn=form.querySelector('button[type=submit]');btn.disabled=true;btn.textContent='Pricing your trip…';
    var data={};new FormData(form).forEach(function(v,k){data[k]=v;});
    ['flexible','sms','news'].forEach(function(k){data[k]=!!form.elements[k].checked;});
    fetch(QUOTE_URL,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)})
      .then(function(r){return r.json();}).then(function(q){
        var t=document.getElementById('t-quote');document.getElementById('t-pv').hidden=true;
        function usd(n){n=Number(n);return '$'+n.toLocaleString('en-US',{minimumFractionDigits:n%1?2:0,maximumFractionDigits:2});}
        var tail=q.email_status==='sent'?' We just emailed you the details.':' Our team will follow up with the details.';
        if(q.status==='quoted'){t.innerHTML='Your estimate for '+q.guests+' guests, '+q.nights+' nights: <b>'+usd(q.perPerson)+' per person</b> ('+usd(q.total)+' total).'+tail;t.hidden=false;}
        else if(q.status==='custom'){t.textContent='For longer stays and bigger groups, our team builds a custom quote.';t.hidden=false;}
        done();
      }).catch(function(){document.getElementById('t-pv').hidden=true;done();});
  });
  document.querySelectorAll('.ph-carousel').forEach(function(c){
    var t=c.querySelector('.car-track'),dots=[].slice.call(c.querySelectorAll('.car-dots button')),n=dots.length,i=0,paused=false,timer;
    function go(k){i=(k+n)%n;t.scrollTo({left:i*t.clientWidth});}
    function sync(){i=Math.round(t.scrollLeft/t.clientWidth);dots.forEach(function(d,j){d.setAttribute('aria-current',j===i?'true':'false');});}
    t.addEventListener('scroll',function(){clearTimeout(timer);timer=setTimeout(sync,80);});
    dots.forEach(function(d,j){d.addEventListener('click',function(){paused=true;go(j);});});
    ['mouseenter','focusin','touchstart'].forEach(function(e){c.addEventListener(e,function(){paused=true;},{passive:true});});
    c.addEventListener('mouseleave',function(){paused=false;});
    if(!window.matchMedia('(prefers-reduced-motion: reduce)').matches){setInterval(function(){if(!paused&&!document.hidden)go(i+1);},4000);}
  });
  var bar=document.querySelector('.mbar'),contact=document.getElementById('contact');
  if(bar&&contact&&'IntersectionObserver' in window){new IntersectionObserver(function(es){bar.hidden=es[0].isIntersecting;}).observe(contact);}
  document.querySelectorAll('[data-occ]').forEach(function(t){
    t.addEventListener('click',function(){
      document.getElementById('f-occ').value=t.getAttribute('data-occ');
      document.getElementById('contact').scrollIntoView();
      document.getElementById('f-first').focus({preventScroll:true});
    });
  });
})();
</script>"""

# Structural CSS every theme shares. Colours come only from each theme's tokens.
BASE_CSS = r"""
*{box-sizing:border-box}
body{background:var(--bg);color:var(--fg);font-family:var(--body);font-size:17px;line-height:1.6}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--bar-bg)}
.wrap{max-width:1180px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
h1,h2,h3{margin:0;text-wrap:balance;font-family:var(--display);font-weight:400}
p{margin:0}
section{padding-block:72px}
section.tight{padding-top:0}
a{color:inherit}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;background:var(--primary);color:var(--primary-ink);font-family:var(--body);font-weight:700;font-size:1rem;
  border:0;border-radius:var(--btn-radius);padding:15px 28px;text-decoration:none;cursor:pointer;transition:transform .15s ease,filter .15s ease}
.btn:hover{filter:brightness(1.08);transform:translateY(-1px)}
:focus-visible{outline:3px solid var(--focus);outline-offset:3px}
.preview{background:var(--focus);color:#14100A;font-size:.82rem;text-align:center;font-family:var(--body)}
.preview .wrap{padding-block:6px}
.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:6;background:var(--bar-bg);border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;padding-block:12px}
.top .btn{padding:10px 18px;font-size:.92rem}
.ph{position:relative;margin:0;overflow:hidden;max-width:100%;background:var(--ph-bg)}
.ph::before{content:"";position:absolute;inset:0;background:var(--ph-pattern)}
.ph figcaption{position:absolute;left:10px;right:10px;bottom:10px;z-index:1;display:flex;flex-wrap:wrap;gap:4px 8px;align-items:center;
  background:var(--cap-bg);color:var(--cap-fg);border-radius:8px;padding:7px 10px;font-family:var(--body);font-size:.72rem;line-height:1.35}
.ph-id{font-weight:800;font-family:ui-monospace,Menlo,monospace}
.ph-type{font-weight:700;color:var(--cap-accent)}
.ph-desc{flex-basis:100%;opacity:.85}
.ph-real{outline:2px dashed var(--cap-fg);outline-offset:-7px}
.ph-photo::before{display:none}
.ph-carousel .car-track{position:absolute;inset:0;display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;scroll-behavior:smooth}
.ph-carousel .car-track::-webkit-scrollbar{display:none}
.ph-carousel .car-track img{position:relative;inset:auto;flex:0 0 100%;width:100%;height:100%;object-fit:cover;scroll-snap-align:start}
.car-dots{position:absolute;left:0;right:0;bottom:8px;display:flex;justify-content:center;gap:2px;z-index:2}
.car-dots button{width:26px;height:26px;border:0;padding:0;background:none;cursor:pointer;display:grid;place-items:center}
.car-dots button::before{content:"";width:8px;height:8px;border-radius:5px;background:rgba(255,255,255,.6);box-shadow:0 1px 3px rgba(0,0,0,.45);transition:width .25s ease}
.car-dots button[aria-current="true"]::before{width:20px;background:#fff}
.ph-photo img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.ph-photo figcaption.credit{left:auto;right:8px;bottom:8px;background:rgba(0,0,0,.55);color:#fff;font-size:.62rem;padding:3px 7px;border-radius:4px}
.faq{display:grid;gap:10px;max-width:860px}
.faq details{border:1px solid var(--line);border-radius:var(--card-radius);padding:2px 20px;background:var(--card)}
.faq summary{cursor:pointer;font-weight:700;padding:16px 0;list-style:none;display:flex;justify-content:space-between;gap:16px}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";font-size:1.4rem;line-height:1;color:var(--primary-text)}
.faq details[open] summary::after{content:"−"}
.faq details p{padding-bottom:18px;color:var(--muted)}
form{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.f{display:grid;gap:6px;min-width:0;margin:0}
fieldset.f{border:0;padding:0}
.f.full{grid-column:1/-1}
.f label,.f legend{font-weight:600;font-size:.92rem;padding:0}
.req{color:var(--primary-text)}
input,select,textarea{font:inherit;font-size:1rem;color:var(--field-fg);background:var(--field-bg);border:1px solid var(--field-line);border-radius:var(--field-radius);padding:12px;width:100%}
textarea{min-height:96px;resize:vertical}
.check{display:grid !important;grid-template-columns:22px 1fr;gap:10px;align-items:start;font-weight:400 !important;font-size:.88rem !important;color:var(--muted)}
.check input{width:20px;height:20px;margin-top:2px;padding:0}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:6px}
.chips label{font-weight:500;border:1px solid var(--field-line);border-radius:999px;padding:8px 16px;cursor:pointer;background:var(--field-bg);color:var(--field-fg)}
.chips input{position:absolute;opacity:0;width:1px;height:1px}
.chips label:has(input:checked){background:var(--primary);border-color:var(--primary);color:var(--primary-ink)}
.chips label:has(input:focus-visible){outline:3px solid var(--focus);outline-offset:2px}
form .btn{justify-self:start}
.hp{position:absolute;left:-9999px}
.err{color:var(--error);font-size:.92rem;font-weight:600}
.thanks{border-radius:var(--card-radius);padding:28px;display:grid;gap:12px;background:var(--card);border:1px solid var(--line)}
.thanks h3{font-size:1.7rem}
.t-quote{font-size:1.1rem}
.thanks .pv{font-size:.88rem;color:var(--muted);border-top:1px solid var(--line);padding-top:12px}
.mbar{display:none}
@media (max-width:720px){
  .mbar{display:block;position:fixed;left:0;right:0;bottom:0;z-index:8;background:var(--bar-bg);border-top:1px solid var(--line);
    padding:10px max(16px,env(safe-area-inset-right,0px)) calc(10px + env(safe-area-inset-bottom,0px)) max(16px,env(safe-area-inset-left,0px))}
  .mbar .btn{width:100%}
  footer{padding-bottom:110px !important}
  .top .btn{display:none}
}
@media (max-width:560px){form{grid-template-columns:1fr}section{padding-block:52px}body{font-size:16.5px}}
.promise-sec{padding-block:56px}
.promise-head{font-size:clamp(1.9rem,4.4vw,3rem);line-height:1.02;margin-bottom:28px;max-width:22ch}
.promise{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px 28px}
.promise div{border-top:3px solid var(--primary);padding-top:14px;display:grid;gap:6px;align-content:start}
.promise h3{font-family:var(--body);font-weight:800;font-size:1.05rem}
.promise p{color:var(--muted);font-size:.97rem}
@media (max-width:900px){.promise{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:520px){.promise{grid-template-columns:1fr}.promise-sec{padding-block:44px}}
.micro{font-size:.88rem;color:var(--muted)}
.credits{padding-block:0 24px;font-size:.78rem;color:var(--muted)}
.credits summary{cursor:pointer}
.credits ul{margin:8px 0 0;padding-left:18px;display:grid;gap:2px}
.credits a{color:inherit}
.reviews{border:2px dashed var(--line);border-radius:var(--card-radius);padding:28px;display:grid;gap:14px;justify-items:center;text-align:center}
.reviews .ph{width:100%}
.reviews p{color:var(--muted);max-width:56ch}
.reviews-bg{border:0;min-height:340px;align-content:center;padding:56px 24px;
  background:linear-gradient(rgba(8,8,8,.42),rgba(8,8,8,.72)),url(img/stock/SH-17.jpg) center 26%/cover no-repeat}
@media (min-width:900px){.reviews-bg{min-height:440px}}
.reviews-bg p{color:#F5F0E8;text-shadow:0 1px 8px rgba(0,0,0,.55)}
.reviews-bg .rv-big{font-family:var(--display);font-size:clamp(1.7rem,4vw,2.6rem);line-height:1.1;color:#FFFFFF;max-width:20ch}
footer{padding-block:48px;font-size:.9rem;color:var(--muted)}
footer .wrap{display:grid;gap:14px}
footer .links{display:flex;flex-wrap:wrap;gap:8px 20px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none !important;transition:none !important}html{scroll-behavior:auto}}
html{scroll-behavior:smooth}
"""


def credits_html(body):
    used = [k for k in sorted(STOCK) if not k.startswith("_") and (STOCK[k].get("license") or STOCK[k].get("credit"))
            and (f"img/stock/{k}.jpg" in body or any(f"img/stock/{f}" in body for f, _ in STOCK[k].get("images", [])))]
    if not used:
        return ""
    items = "".join(
        (f'<li><a href="{E(STOCK[k]["source_url"] or "")}">{E(STOCK[k]["title"])}</a> by {E(STOCK[k]["creator"])}, '
         f'<a href="{E(STOCK[k].get("license_url") or "")}">CC {E(STOCK[k]["license"])} {E(STOCK[k].get("license_version") or "")}</a></li>')
        if STOCK[k].get("license") else f'<li>{E(STOCK[k]["credit"])}</li>' for k in used)
    return f'<section class="credits"><div class="wrap"><details><summary>Example photo credits</summary><ul>{items}</ul></details></div></section>'


def doc(title, meta, fonts, css, body):
    body = body + credits_html(body)
    return f"""<title>{E(title)}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{E(meta)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<style>{css}{BASE_CSS}</style>
{"" if os.environ.get("QUOTE_URL") else '<div class="preview"><div class="wrap">Preview draft. Boxes with an ID are image placeholders. Prices come from the current pricing model.</div></div>'}
{body}
<div class="mbar"><a class="btn" href="#contact">{E(PAGE_CTA[title])}</a></div>
{JS.replace("__QUOTE_URL__", json.dumps(os.environ.get("QUOTE_URL", "")))}"""


PAGE_CTA = {}

# ================================================================ 1. THE CREW
LINEUP_JS = """<script>
(function(){
  var root=document.querySelector('.lineup'); if(!root) return;
  var items=[].slice.call(root.querySelectorAll('.lu-item')), shots=[].slice.call(root.querySelectorAll('.lu-stage .ph'));
  function show(n){
    items.forEach(function(it,i){var on=i===n; it.classList.toggle('on',on); it.querySelector('.lu-btn').setAttribute('aria-expanded',on?'true':'false');
      var bar=it.querySelector('.lu-bar i'); bar.style.animation='none'; void bar.offsetWidth; bar.style.animation='';});
    shots.forEach(function(s,i){s.classList.toggle('on',i===n);});
  }
  items.forEach(function(it,i){
    it.querySelector('.lu-btn').addEventListener('click',function(){root.classList.add('manual');show(i);});
    it.querySelector('.lu-bar i').addEventListener('animationend',function(){ if(!root.classList.contains('manual')) show((i+1)%items.length); });
  });
  root.addEventListener('mouseenter',function(){root.classList.add('paused');});
  root.addEventListener('mouseleave',function(){root.classList.remove('paused');});
  root.addEventListener('focusin',function(){root.classList.add('paused');});
  root.addEventListener('focusout',function(){root.classList.remove('paused');});
  if('IntersectionObserver' in window){ new IntersectionObserver(function(es){es.forEach(function(e){root.classList.toggle('run',e.isIntersecting);});},{threshold:.35}).observe(root); }
  else root.classList.add('run');
})();
</script>"""
CREW_CSS = r"""
/* Layout: matchday poster. Flag-cross hero (blue|red / red|blue split by white gutters), red ticker, lineup rows, roster cards, ticket prices. Single dark look. */
:root{
  --navy:#002D62; --navy-deep:#001631; --red:#CE1126; --white:#FFFFFF; --paper:#F3F6FB; --ink:#0A1B33; --soft:#B9C8E0;
  --bg:var(--navy-deep); --fg:var(--white); --muted:var(--soft); --line:rgba(255,255,255,.16); --card:rgba(255,255,255,.04);
  --bar-bg:var(--navy-deep); --primary:var(--red); --primary-ink:var(--white); --primary-text:#FF6B7D; --focus:#FFD447; --error:#FF8A95;
  --field-bg:#FFFFFF; --field-fg:var(--ink); --field-line:#C4D0E2; --field-radius:4px; --btn-radius:4px; --card-radius:6px;
  --ph-bg:linear-gradient(160deg,#1C4C8C,#0B2C5C 60%,#3A0A16); --ph-pattern:repeating-linear-gradient(45deg,rgba(255,255,255,.06) 0 2px,transparent 2px 16px);
  --cap-bg:rgba(0,22,49,.88); --cap-fg:#FFFFFF; --cap-accent:#FF8A95;
  --display:"Anton","Impact","Arial Narrow",sans-serif; --body:"Barlow",system-ui,sans-serif;
  color-scheme:dark;
}
.logo{display:flex;align-items:center;gap:10px;font-family:var(--display);font-size:1.35rem;letter-spacing:.04em;text-transform:uppercase;text-decoration:none}
.flagmark{display:grid;grid-template-columns:1fr 1fr;gap:2px;width:26px;height:18px;background:var(--white);padding:0}
.flagmark i{display:block}.flagmark i:nth-child(1),.flagmark i:nth-child(4){background:var(--navy)}.flagmark i:nth-child(2),.flagmark i:nth-child(3){background:var(--red)}
.up{text-transform:uppercase;letter-spacing:.02em}
.kicker{font-family:var(--body);font-weight:700;font-size:.8rem;letter-spacing:.2em;text-transform:uppercase;color:var(--soft)}
h2{font-size:clamp(2.4rem,6vw,4.4rem);line-height:.95;text-transform:uppercase}
.head{display:grid;gap:14px;margin-bottom:40px;max-width:760px}
.head p{color:var(--muted);font-size:1.08rem}
/* hero */
.hero{padding-block:44px 0}
.hero-grid{display:grid;grid-template-columns:1.08fr .92fr;gap:56px;align-items:center}
.hero-copy{display:grid;gap:22px;justify-items:start}
.hero h1{font-size:clamp(2.7rem,6.2vw,5.4rem);line-height:.92;text-transform:uppercase}
.hero .sub{font-size:1.15rem;color:var(--soft);max-width:42ch}
.price-chip{display:flex;align-items:baseline;flex-wrap:wrap;gap:4px 12px;border-left:6px solid var(--red);padding:4px 0 4px 14px}
.price-chip b{font-family:var(--display);font-weight:400;font-size:2.3rem;line-height:1}
.price-chip span{color:var(--soft);font-size:.95rem}
.cta-row{display:flex;flex-wrap:wrap;gap:14px 24px;align-items:center}
.textlink{color:var(--white);font-weight:600;text-underline-offset:5px}
.micro{font-size:.88rem;color:var(--soft)}
.hero-photo{position:relative;margin:0 18px 18px 0}
.hero-photo::before{content:"";position:absolute;inset:18px -18px -18px 18px;background:var(--red);border-radius:4px}
.hero-photo .ph{border-radius:4px;aspect-ratio:4/5 !important;z-index:1}
@media (max-width:860px){.hero{padding-top:28px}.hero-grid{grid-template-columns:1fr;gap:40px}.hero-photo .ph{aspect-ratio:4/3 !important}}
/* ticker */
.ticker{background:var(--red);overflow:hidden;border-block:4px solid var(--white);margin-top:52px}
.ticker-track{display:flex;width:max-content;animation:tick 38s linear infinite}
.ticker span{font-family:var(--display);font-size:1.6rem;text-transform:uppercase;padding:12px 22px;white-space:nowrap;display:flex;align-items:center;gap:22px}
.ticker span::after{content:"";width:12px;height:12px;background:var(--white);transform:rotate(45deg)}
@keyframes tick{to{transform:translateX(-50%)}}
/* story */
.story{display:grid;grid-template-columns:1.3fr .7fr;gap:56px;align-items:center}
.story .copy{display:grid;gap:18px;font-size:1.14rem;max-width:62ch}
.story .copy .lead{font-family:var(--display);font-size:clamp(1.8rem,3.6vw,2.6rem);line-height:1.05;text-transform:uppercase}
.story .close{font-family:var(--display);font-size:1.6rem;text-transform:uppercase;color:var(--white)}
.story .close b{color:var(--primary-text);font-weight:400}
.phone{justify-self:center;width:100%;max-width:330px;background:#0B1F3D;border:8px solid #22406B;border-radius:38px;padding:22px 14px;display:grid;gap:10px}
.phone .meta{font-size:.72rem;color:var(--soft);text-align:center}
.bub{padding:10px 14px;border-radius:18px;font-size:.95rem;line-height:1.4;max-width:86%}
.bub.me{background:var(--red);justify-self:end;border-bottom-right-radius:4px}
.bub.them{background:#E8EEF7;color:var(--ink);border-bottom-left-radius:4px}
@media (max-width:820px){.story{grid-template-columns:1fr}}
/* lineup: auto-advancing feature list with image stage */
.lineup{display:grid;grid-template-columns:.95fr 1.05fr;gap:56px;align-items:start}
.lu-stage{position:sticky;top:calc(env(safe-area-inset-top,0px) + 84px);display:grid;overflow:hidden;border-radius:4px}
.lu-stage .ph{grid-area:1/1;aspect-ratio:4/3 !important;border-radius:4px;opacity:0;transform:scale(1.05);transition:opacity .55s ease,transform .9s cubic-bezier(.2,.8,.2,1)}
.lu-stage .ph.on{opacity:1;transform:none}
.lu-list{border-top:2px solid var(--white)}
.lu-item{border-bottom:1px solid var(--line)}
.lu-btn{all:unset;box-sizing:border-box;width:100%;cursor:pointer;display:flex;align-items:center;gap:16px;padding:16px 0}
.lu-btn:focus-visible{outline:3px solid var(--focus);outline-offset:2px}
.lu-tag{font-family:var(--display);font-size:clamp(1.7rem,3.6vw,2.6rem);text-transform:uppercase;line-height:1;color:#6F86AD;transition:color .3s,transform .45s cubic-bezier(.2,.8,.2,1)}
.lu-btn:hover .lu-tag{color:var(--soft)}
.lu-item.on .lu-tag{color:var(--white);transform:translateX(14px)}
.lu-btn::after{content:"+";margin-left:auto;font-family:var(--display);font-size:1.7rem;line-height:1;color:var(--primary-text);transition:transform .35s ease}
.lu-item.on .lu-btn::after{transform:rotate(45deg)}
.lu-body{display:grid;grid-template-rows:0fr;transition:grid-template-rows .45s ease}
.lu-item.on .lu-body{grid-template-rows:1fr}
.lu-body > div{overflow:hidden;padding-left:14px}
.lu-body h3{font-family:var(--body);font-weight:700;font-size:1.1rem;margin-bottom:4px}
.lu-body p{color:var(--muted);padding-bottom:18px;max-width:52ch}
.lu-bar{height:3px;background:rgba(255,255,255,.1);position:relative;overflow:hidden}
.lu-bar i{position:absolute;inset:0;background:var(--red);transform-origin:left;transform:scaleX(0)}
.lineup.run .lu-item.on .lu-bar i{animation:lufill 5s linear forwards}
.lineup.paused .lu-item.on .lu-bar i{animation-play-state:paused}
.lineup.manual .lu-item.on .lu-bar i{animation:none;transform:scaleX(1)}
@keyframes lufill{to{transform:scaleX(1)}}
.lineup-note{margin-top:22px;color:var(--muted)}
.lineup-note b{color:var(--fg)}
@media (max-width:860px){.lineup{grid-template-columns:1fr;gap:24px}.lu-stage{position:static}}
/* steps */
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin:0;padding:0;list-style:none;counter-reset:s}
.steps li{background:var(--navy);padding:28px;display:grid;gap:10px;counter-increment:s;border-top:6px solid var(--red)}
.steps li::before{content:"Step " counter(s);font-family:var(--display);font-size:1rem;letter-spacing:.08em;text-transform:uppercase;color:var(--primary-text)}
.steps h3{font-family:var(--display);font-size:1.7rem;text-transform:uppercase;line-height:1}
.steps p{color:var(--muted)}
@media (max-width:760px){.steps{grid-template-columns:1fr}}
/* roster */
.roster{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px}
.card{background:var(--white);color:var(--ink);border-radius:6px;overflow:hidden;display:grid;align-content:start;position:relative}
.card .ph{border-radius:0}
.card .pos{position:absolute;top:12px;left:0;background:var(--red);color:var(--white);font-family:var(--display);text-transform:uppercase;font-size:1.05rem;padding:4px 12px 4px 10px;z-index:2}
.card .body{padding:16px;display:grid;gap:6px}
.card .body b{font-family:var(--display);font-weight:400;font-size:1.25rem;text-transform:uppercase;line-height:1}
.card .body p{font-size:.92rem;color:#3D5170}
@media (max-width:1000px){.roster{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:620px){.roster{grid-template-columns:repeat(2,minmax(0,1fr))}}
/* game plan */
.plan{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;position:relative}
.plan article{display:grid;gap:12px;align-content:start}
.plan .time{font-family:var(--display);font-size:clamp(2.2rem,4vw,3rem);line-height:1;color:var(--white);border-bottom:4px solid var(--red);padding-bottom:10px}
.plan .time small{font-size:.45em;margin-left:4px;color:var(--soft)}
.plan h3{font-family:var(--body);font-weight:700;font-size:1.12rem}
.plan p{color:var(--muted);font-size:.95rem}
.plan .ph{border-radius:4px}
@media (max-width:900px){.plan{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:480px){.plan{grid-template-columns:1fr}}
/* nights */
.nights{display:grid;grid-template-columns:1fr 1fr;gap:0;background:var(--red)}
.nights .copy{padding:clamp(28px,5vw,64px);display:grid;gap:16px;align-content:center}
.nights .copy p{font-size:1.12rem;color:#FFE3E6}
.nights .ph{border-radius:0;min-height:360px}
.nights h2{color:var(--white)}
@media (max-width:760px){.nights{grid-template-columns:1fr}}
/* excursions */
.exc{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.exc article{position:relative}
.exc .ph{border-radius:4px}
.exc h3{position:absolute;top:12px;left:12px;right:12px;font-size:1.5rem;text-transform:uppercase;line-height:1;z-index:2;text-shadow:0 2px 12px rgba(0,0,0,.5)}
.exc-note{margin-top:20px;color:var(--muted)}
@media (max-width:820px){.exc{grid-template-columns:repeat(2,minmax(0,1fr))}}
/* light band */
.light{background:var(--paper);color:var(--ink);--muted:#3D5170;--line:#D3DCEA;--card:#FFFFFF;--primary-text:#B20F22;--error:#B3261E;--cap-bg:rgba(0,22,49,.88)}
.light .kicker{color:#3D5170}
/* them vs us */
.vs{display:grid;grid-template-columns:1fr 1fr;gap:28px;position:relative;align-items:stretch}
.vs-card{border-radius:8px;overflow:hidden;display:grid;grid-template-rows:auto 1fr;background:#FFFFFF;border:1px solid #D3DCEA}
.vs-photo{position:relative}
.vs-photo img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover}
.vs-label{position:absolute;left:16px;top:16px;font-family:var(--display);text-transform:uppercase;font-size:1.15rem;padding:6px 14px;border-radius:3px;letter-spacing:.03em}
.vs-them .vs-label{background:#FFFFFF;color:var(--ink)}
.vs-us{background:var(--navy);color:var(--white);border:0;box-shadow:0 0 0 4px var(--red),0 24px 60px rgba(0,22,49,.35)}
.vs-us .vs-label{background:var(--red);color:var(--white)}
.vs-body{padding:24px clamp(18px,3vw,30px) 28px;display:grid;gap:16px;align-content:start}
.vs-body h3{font-size:clamp(1.7rem,3vw,2.2rem);text-transform:uppercase;line-height:1}
.vs-body ul{list-style:none;margin:0;padding:0;display:grid;gap:14px}
.vs-body li{display:grid;grid-template-columns:30px 1fr;gap:12px;align-items:start}
.vs-body li::before{content:"✕";width:30px;height:30px;border-radius:50%;display:grid;place-items:center;font-weight:800;font-size:.85rem;background:#E3E9F2;color:#5B6B85}
.vs-us li::before{content:"✓";background:var(--red);color:var(--white);font-size:1rem}
.vs-body li span{display:block;font-size:.72rem;font-weight:700;letter-spacing:.16em;text-transform:uppercase;opacity:.65}
.vs-them .vs-body{color:#3D5170}
.vs-badge{position:absolute;left:50%;top:0;margin-top:calc(37.5% - 10.5px);transform:translate(-50%,-50%);z-index:3;width:84px;height:84px;border-radius:50%;background:var(--red);color:var(--white);
  border:6px solid var(--paper);display:grid;place-items:center;font-family:var(--display);font-size:1.8rem;line-height:1}
.vs-note{margin-top:16px;font-size:.82rem;color:#3D5170}
@media (max-width:720px){.vs{grid-template-columns:1fr;gap:0}.vs-badge{position:relative;left:auto;top:auto;transform:none;justify-self:center;margin:-26px 0 -26px;width:70px;height:70px;font-size:1.5rem}}
/* tickets */
.tickets{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.ticket{--stub:140px;--cut:calc(100% - var(--stub));display:grid;grid-template-columns:minmax(0,1fr) var(--stub);background:var(--white);color:var(--ink);
  -webkit-mask:radial-gradient(circle 14px at var(--cut) 0,#0000 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 14px at var(--cut) 100%,#0000 98%,#000) bottom/100% 51% no-repeat;
  mask:radial-gradient(circle 14px at var(--cut) 0,#0000 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 14px at var(--cut) 100%,#0000 98%,#000) bottom/100% 51% no-repeat}
.ticket .main{padding:24px;display:grid;gap:8px}
.ticket .lbl{font-weight:700;font-size:.8rem;letter-spacing:.16em;text-transform:uppercase;color:#3D5170}
.ticket .amt{font-family:var(--display);font-size:clamp(3rem,7vw,4.4rem);line-height:.9;font-variant-numeric:tabular-nums}
.ticket .amt small{font-family:var(--body);font-size:1rem;font-weight:600;color:#3D5170;margin-left:4px}
.ticket .fine{font-size:.82rem;color:#3D5170}
.ticket .stub{border-left:2px dashed #C4D0E2;background:var(--red);color:var(--white);display:grid;place-items:center;text-align:center;padding:16px;font-family:var(--display);text-transform:uppercase;font-size:1.25rem;line-height:1.05}
.ticket.alt .stub{background:var(--navy)}
.price-foot{margin-top:24px;display:flex;flex-wrap:wrap;gap:16px;align-items:center;color:#3D5170;font-size:.95rem}
@media (max-width:760px){.tickets{grid-template-columns:1fr}}
@media (max-width:480px){.ticket{--stub:92px}.ticket .main{padding:20px 16px}.ticket .amt{font-size:2.7rem}.ticket .stub{font-size:1.05rem}}
/* form */
.form-grid{display:grid;grid-template-columns:.75fr 1.25fr;gap:56px}
.form-side{display:grid;gap:16px;align-content:start}
.form-side ul{margin:0;padding:0;list-style:none;display:grid;gap:10px}
.form-side li{display:flex;gap:10px;align-items:center;font-weight:600}
.form-side li::before{content:"";width:10px;height:10px;background:var(--red);transform:rotate(45deg);flex:none}
.light h2{color:var(--ink)}
@media (max-width:860px){.form-grid{grid-template-columns:1fr}}
footer{background:var(--navy-deep)}
.promise-head{text-transform:uppercase;line-height:.95}
.promise div{border-top-color:var(--red)}
footer .big{font-family:var(--display);font-size:clamp(2rem,5vw,3.2rem);text-transform:uppercase;color:var(--white);line-height:1}
/* ---- unslop polish pass (unslop by @heydamir, CC BY 4.0) ---- */
:root{--flag:linear-gradient(var(--white),var(--white)) center/100% 2px no-repeat,linear-gradient(var(--white),var(--white)) center/2px 100% no-repeat,conic-gradient(var(--red) 0 25%,var(--navy) 0 50%,var(--red) 0 75%,var(--navy) 0)}
/* signature: the flag-cross mark is the only bullet on the page */
.flagdot,.ticker span::after,.form-side li::before,.steps li::before,.promise h3::before{content:"";flex:none;display:inline-block;width:14px;height:10px;background:var(--flag);transform:none;border-radius:1px}
/* type: sentence-case labels, no wide tracking */
.kicker{font-weight:600;font-size:.95rem;letter-spacing:.01em;text-transform:none;color:var(--soft)}
.vs-body li span,.ticket .lbl{letter-spacing:.01em;text-transform:none;font-size:.85rem;font-weight:600}
.story i{font-style:normal;color:var(--white)}
/* color: red only for the primary action and the two moments (hero, nights panel) */
.ticker{background:var(--navy);border-block:1px solid var(--line)}
.ticker-track{animation:none;width:auto;flex-wrap:wrap;justify-content:center;row-gap:0}
.ticker span{font-size:clamp(1rem,1.5vw,1.2rem);padding:12px 14px;gap:14px}
.ticker span:last-child::after{display:none}
.steps li{border-top:0;background:rgba(255,255,255,.05);border:1px solid var(--line);gap:12px}
.steps li::before{width:auto;height:auto;background:none;content:"Step " counter(s);font-family:var(--body);font-weight:600;font-size:.95rem;letter-spacing:.01em;text-transform:none;color:var(--soft);padding-left:22px;position:relative}
.steps li{position:relative}
.steps li::after{content:"";position:absolute;left:28px;top:33px;width:14px;height:10px;background:var(--flag);border-radius:1px}
.card .pos{background:var(--navy-deep)}
.plan .time{border-bottom:1px solid var(--line)}
.lu-btn::after{color:var(--soft)}
main .faq summary::after{color:var(--soft)}
main .promise div{border-top:1px solid var(--line)}
main .promise h3{display:flex;align-items:center;gap:10px}
.vs-us li::before{background:rgba(255,255,255,.14)}
.ticket .stub{background:var(--navy-deep)}
.ticket.alt .stub{background:var(--navy)}
.form-side li{gap:12px}
/* spacing on the 4px scale */
.head{margin-bottom:40px;gap:12px}
.ticker{margin-top:48px}
"""

CREW = dict(slug="crew", occasions=["Guys trip", "Birthday", "Bachelor party", "Reunion", "Golf or fishing trip", "Just because"], cta="Check our dates & price")


def crew():
    p = CREW
    roster = [("Chef", "CR-10", "PREF", "Private chef serving dinner to the crew on the villa terrace", "Private chef", "Dinner in the villa every night but one. Grilled fish, steak, whatever the crew wants."),
              ("Concierge", "SH-14", "REAL", "Headshot of your personal concierge (the VA)", "Personal concierge", "Your point of contact from booking to wheels-up."),
              ("Driver", "SH-11", "PREF", "Driver holding the SUV door for guests at night", "Driver", "Airport pickup, nights out, the random roadside stop."),
              ("Security", "SH-13", "PREF", "Security walking a group from a venue to the SUV", "Security", "Along for scheduled outings, so you can focus on the night."),
              ("Kitchen", "SH-15", "PREF", "Housekeeper setting out breakfast by the pool", "Housekeeper & cook", "Breakfast by the pool, lunch ready when you're back.")]
    roster_h = "".join(f'<article class="card"><span class="pos">{E(pos)}</span>{ph(i, k, d, "4/5")}<div class="body"><b>{E(r)}</b><p>{E(l)}</p></div></article>' for pos, i, k, d, r, l in roster)
    plan = [("9:30", "AM", "Breakfast by the pool", "Coffee, eggs, fresh fruit. Nobody cooks.", "CR-03", "PREF", "Breakfast by the pool, guys trip"),
            ("1:00", "PM", "Fishing or golf", "Deep-sea charter or a tee time, booked by your concierge.", "CR-04", "PREF", "Deep-sea fishing catch or golf course"),
            ("8:00", "PM", "Chef's dinner", "On the terrace, cooked in your villa.", "CR-12", "REAL", "Chef serving grilled shrimp and tostones to the crew by the pool"),
            ("11:00", "PM", "VIP table", "Your driver gets you there and back.", "CR-05", "CREATED", "Friends at a VIP lounge table (illustrative)")]
    plan_h = "".join(f'<article><span class="time">{t}<small>{ap}</small></span>{ph(i, k, d, "4/3")}<h3>{E(h)}</h3><p>{E(x)}</p></article>' for t, ap, h, x, i, k, d in plan)
    stage = {"Private villa": ("SH-01", "REAL", "Villa exterior and pool at golden hour"), "Meals": ("CR-11", "PREF", "Private chef serving dinner to the crew by the pool"),
             "Driver": ("SH-11", "PREF", "Your driver with the SUV"), "Concierge": ("SH-14", "CREATED", "Phone mockup of a concierge text chat"),
             "Excursions": ("CR-06", "PREF", "Deep-sea fishing charter"), "Early check-in": ("GW-01", "REAL", "Villa infinity pool on arrival"), "Welcome kit": ("GW-03", "REAL", "Breakfast spread waiting on arrival")}
    stage_h = "".join(ph(*stage[tag], "4/3", "on" if n == 0 else "").replace('<figure ', f'<figure data-i="{n}" ', 1) for n, (tag, _, _) in enumerate(INCLUDED))
    lineup_h = "".join(f'<div class="lu-item{" on" if n == 0 else ""}" data-i="{n}"><button class="lu-btn" type="button" aria-expanded="{"true" if n == 0 else "false"}" aria-controls="lu-{n}"><span class="lu-tag">{E(tag)}</span></button>'
                       f'<div class="lu-body" id="lu-{n}"><div><h3>{E(t)}</h3><p>{E(d)}</p></div></div><div class="lu-bar"><i></i></div></div>' for n, (tag, t, d) in enumerate(INCLUDED))
    exc = [("Deep-sea fishing", "CR-06", "Fishing charter"), ("Golf", "CR-07", "Golf course"), ("ATVs", "CR-08", "ATV ride"), ("Cigar tour", "CR-09", "Cigar factory tour")]
    exc_h = "".join(f'<article>{ph(i, "PREF", d, "1/1")}<h3>{E(t)}</h3></article>' for t, i, d in exc)
    ticker = "".join(f"<span>{w}</span>" for w in ["Private pool", "Chef dinners", "Driver on call", "VIP tables", "Deep-sea fishing", "Golf", "One price, split by the crew"])
    them = [("Space", "Shared pool, lobby and beach"), ("Getting around", "Shuttle buses and taxi lines"), ("Food", "Buffet lines and reservations"), ("Price", "Room rate plus resort fees and add-ons")]
    us = [("Space", "The whole villa is yours"), ("Getting around", "Your own driver, on your schedule"), ("Food", "A private chef in your kitchen"), ("Price", "One all-in price, split by the crew")]
    li = lambda rows: "".join(f"<li><div><span>{E(a)}</span>{E(b)}</div></li>" for a, b in rows)
    extra_faq = [("Can we add people later?", "Usually, yes. Bigger groups move into a bigger villa and the per-person price drops. Tell our team and we'll requote."),
                 ("What about nightlife?", "Your concierge can book lounges, rooftops and VIP tables, and your driver takes you there and brings you back. Drinks and table minimums are paid separately.")]
    _unused_seal = """<div class="seal" aria-hidden="true"><svg viewBox="0 0 120 120"><defs><path id="c" d="M60,60 m-44,0 a44,44 0 1,1 88,0 a44,44 0 1,1 -88,0"/></defs>
<text font-family="Anton,Impact,sans-serif" font-size="13" letter-spacing="3" fill="#002D62"><textPath href="#c">PRIVATE VILLA ✦ CHEF ✦ DRIVER ✦ CONCIERGE ✦</textPath></text>
<rect x="44" y="49" width="14" height="10" fill="#002D62"/><rect x="62" y="49" width="14" height="10" fill="#CE1126"/><rect x="44" y="62" width="14" height="10" fill="#CE1126"/><rect x="62" y="62" width="14" height="10" fill="#002D62"/></svg></div>"""
    body = f"""<header class="top"><div class="wrap"><a class="logo" href="#top"><span class="flagmark" aria-hidden="true"><i></i><i></i><i></i><i></i></span>DR Experiences</a><a class="btn" href="#contact">{p['cta']}</a></div></header>
<main id="top">
<section class="hero"><div class="wrap hero-grid">
  <div class="hero-copy">
    <span class="kicker">Private villa guys trips · Dominican Republic</span>
    <h1>The trip your group chat keeps talking about. Done.</h1>
    <p class="sub">Private villa. Private chef. A driver and a concierge on call. You just show up.</p>
    <div class="price-chip"><b>$1,510</b><span>per person · crew of 4, 3 nights</span></div>
    <div class="cta-row"><a class="btn" href="#contact">{p['cta']}</a><a class="textlink" href="#lineup">See what's included</a></div>
    <p class="micro">Takes about a minute · No payment needed to check</p>
  </div>
  <div class="hero-photo">{ph("CR-00", "REAL", "Caribbean beach and villa pool", "4/5")}</div>
</div>
<div class="ticker" aria-hidden="true"><div class="ticker-track">{ticker}</div></div>
</section>
<section class="promise-sec"><div class="wrap"><h2 class="promise-head">Your only job is picking the dates.</h2><div class="promise"><div><h3>Nobody plays travel agent</h3><p>Your concierge books the tee times, fishing charters and VIP tables. Nobody in the group chat has to.</p></div><div><h3>Nights out, door to door</h3><p>Your driver takes the crew out and brings everyone back, with security along on scheduled outings.</p></div><div><h3>A villa, not a hotel room</h3><p>Your own pool, and a chef cooking dinner while you're still in it.</p></div><div><h3>Everyone knows their number</h3><p>One all-in price, split per person, before anyone commits a dollar.</p></div></div></div></section>

<section><div class="wrap story">
  <div class="copy">
    <p class="lead">Feet in the pool. 86 degrees. Dominican music playing.</p>
    <p>You and your boys are laughing about the ride back from today's excursion, when you told your driver to pull over at a random roadside chimi stand.</p>
    <p>Someone says it's time to go out. You text your concierge for a lounge where you can relax and have a good night. Thirty seconds later: <i>"Done. Your driver has the details and will be outside when you're ready."</i></p>
    <p>You finish your drink, get dressed, and your driver takes you straight to your VIP table. Security comes along, and the driver is waiting when the night is over.</p>
    <p class="close">That's DR Experiences. <b>Travel like the top 0.1%.</b></p>
  </div>
  <div class="phone" role="img" aria-label="Example text conversation with the concierge"><span class="meta">Your concierge · today 9:41 PM</span>
    <div class="bub me">Lounge tonight for the 4 of us? Somewhere chill, good music.</div>
    <div class="bub them">Done. Your driver has the details and will be outside at 10:30. Table's reserved under your name.</div>
    <span class="meta">Replies 10am–4pm ET, AI assistant after hours</span></div>
</div></section>

<section class="tight" id="lineup"><div class="wrap">
  <div class="head"><span class="kicker">What's included</span><h2>The lineup</h2></div>
  <div class="lineup"><div class="lu-stage">{stage_h}</div><div class="lu-list">{lineup_h}</div></div>
  <p class="lineup-note"><b>Not included:</b> {NOT_INCLUDED}</p>
</div></section>

<section class="tight"><div class="wrap">
  <div class="head"><span class="kicker">How it works</span><h2>You pick the dates. We do the rest.</h2></div>
  <ol class="steps">
    <li><h3>Tell us about your crew</h3><p>Group size, rough dates, and what you're celebrating, if anything.</p></li>
    <li><h3>Get your all-in price</h3><p>One price for the trip, split per person, so everyone knows their share.</p></li>
    <li><h3>Pack a bag</h3><p>Your driver meets you at the airport. We handle everything else.</p></li>
  </ol>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="head"><span class="kicker">Your team</span><h2>The roster</h2><p>Every trip comes with the same team, matched to your dates.</p></div>
  <div class="roster">{roster_h}</div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="head"><span class="kicker">A day in the life</span><h2>The game plan</h2></div>
  <div class="plan">{plan_h}</div>
</div></section>

<section style="padding-top:0"><div class="wrap"><div class="nights">
  <div class="copy"><span class="kicker" style="color:#FFE3E6">Nights out</span><h2>Lounges. Rooftops. VIP tables.</h2><p>Your concierge books it, your driver gets you there and back, and security comes along on scheduled outings. You decide what time you're leaving.</p></div>
  {ph("CR-05", "CREATED", "Friends at a VIP lounge table, night (illustrative)", "4/3")}
</div></div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="head"><span class="kicker">Excursions</span><h2>Book the day. Skip the tour bus.</h2><p>Your concierge books them at least 15% below resort prices, at times that suit your crew.</p></div>
  <div class="exc">{exc_h}</div>
  <p class="exc-note">Excursions are optional and priced separately, so you only pay for what the crew wants to do.</p>
</div></section>

<section class="light"><div class="wrap">
  <div class="head"><span class="kicker">Villa vs. resort</span><h2>Them vs. us</h2></div>
  <div class="vs">
    <article class="vs-card vs-them"><div class="vs-photo"><img src="img/resort.jpg" alt="Crowded resort pool lined with rows of loungers and straw umbrellas" loading="lazy"><span class="vs-label">Them</span></div>
      <div class="vs-body"><h3>Typical resort</h3><ul>{li(them)}</ul></div></article>
    <div class="vs-badge" aria-hidden="true">VS</div>
    <article class="vs-card vs-us"><div class="vs-photo"><img src="img/villa.jpg" alt="Private villa with its own pool, wooden deck and shaded lounge" loading="lazy"><span class="vs-label">Us</span></div>
      <div class="vs-body"><h3>DR Experiences</h3><ul>{li(us)}</ul></div></article>
  </div>
  <p class="vs-note">Example photos for illustration.</p>
</div></section>

<section class="light" id="pricing" style="padding-top:0"><div class="wrap">
  <div class="head"><span class="kicker">Pricing</span><h2>One price, split by the crew</h2><p>Here's where groups start. Our team sends an exact quote for your dates.</p></div>
  <div class="tickets">
    <div class="ticket"><div class="main"><span class="lbl">Crew of 4 · 3 nights</span><span class="amt">$1,510<small>/person</small></span><span class="fine">Based on 4 guests sharing a 2-bedroom villa. {FINE}</span></div><div class="stub">Admit<br>4</div></div>
    <div class="ticket alt"><div class="main"><span class="lbl">Crew of 3 · 4 nights</span><span class="amt">$2,390<small>/person</small></span><span class="fine">Based on 3 guests sharing a 2-bedroom villa. {FINE}</span></div><div class="stub">Admit<br>3</div></div>
  </div>
  <div class="price-foot"><a class="btn" href="#contact">{p['cta']}</a><span>No payment needed to check. When you're ready, a 50% deposit holds your dates and the balance is due 30 days before arrival.</span></div>
</div></section>

<section><div class="wrap">
  <div class="head"><span class="kicker">Reviews</span><h2>From the first crews</h2></div>
  <div class="reviews reviews-bg" role="img" aria-label="Guests laughing and toasting at a DR Experiences event in the Dominican Republic"><p class="rv-big">Real guests. Real nights in the DR.</p><p>From our DR Experiences event. Full trip reviews from our first groups arrive after they travel in early 2027.</p></div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="head"><span class="kicker">FAQ</span><h2>Questions from the group chat</h2></div>
  <div class="faq">{faq_html(extra_faq)}</div>
</div></section>

<section class="light" id="contact"><div class="wrap form-grid">
  <div class="form-side"><span class="kicker">Check your dates</span><h2>See if your dates are open</h2>
    <p style="color:#3D5170">Tell us when you want to land and who's coming. A real person on our team checks villa availability and replies the way you prefer between 10am and 4pm ET, with your exact price per person.</p>
    <ul><li>Your exact price, split per person</li><li>Early check-in from 12pm</li><li>No payment needed to check</li></ul></div>
  <div>{form_html(p)}</div>
</div></section>
</main>
<footer><div class="wrap"><span class="big">Travel like the top 0.1%.</span>
<div class="links"><span>Terms</span><span>Privacy</span><span>Guest conduct policy</span></div>
<span>DR Experiences · Private villa group trips to the Dominican Republic. Prices are per person and depend on group size, dates and villa.</span></div></footer>"""
    body += LINEUP_JS
    PAGE_CTA["DR Experiences Crew Trips"] = p["cta"]
    return doc("DR Experiences Crew Trips", "Your crew, a private villa with a pool, a chef, a driver and a concierge on call. One price, split by the group. From $1,510/person.",
               "family=Anton&family=Barlow:wght@400;500;600;700", CREW_CSS, body)


# ================================================================ 2. THE GETAWAY
GW_CSS = r"""
/* Layout: magazine getaway spread. Arch-framed photos, overlapping circle + note card in hero, curved step path, swipeable team rail, polaroid collage. Light + dark. */
:root{
  --bg:#F4F8F7; --surface:#FFFFFF; --sand:#F6EDE0; --fg:#0F1F1D; --muted:#4A5F5B; --line:#D3DFDB; --sea:#0E5C57; --sea-soft:#DCEDEA;
  --accent:#C4503F; --accent-ink:#FFFFFF; --accent-soft:#FBE3DE;
  --card:var(--surface); --bar-bg:var(--surface); --primary:var(--accent); --primary-ink:var(--accent-ink); --primary-text:#B0402F; --focus:#E9A13B; --error:#B3261E;
  --field-bg:var(--bg); --field-fg:var(--fg); --field-line:var(--line); --field-radius:12px; --btn-radius:999px; --card-radius:18px;
  --ph-bg:linear-gradient(170deg,#F3C98B 0%,#9FD3CB 58%,#5FA9A0 100%); --ph-pattern:radial-gradient(circle at 75% 26%,rgba(255,255,255,.55) 0 8%,transparent 8.5%);
  --cap-bg:var(--surface); --cap-fg:var(--fg); --cap-accent:var(--sea);
  --display:"DM Serif Display",Georgia,serif; --body:"Instrument Sans","Helvetica Neue",Arial,sans-serif; --hand:"Caveat","Bradley Hand",cursive;
}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){
  --bg:#0B1514; --surface:#12201E; --sand:#1A1712; --fg:#E6F0EE; --muted:#9BB1AC; --line:#22403B; --sea:#56C2B6; --sea-soft:#163330;
  --accent:#F2958A; --accent-ink:#2A0D08; --accent-soft:#2E1A16; --primary-text:#F2958A; --error:#FF8A80;
  --ph-bg:linear-gradient(170deg,#7A5B2E 0%,#1F5B54 58%,#2D7A70 100%); color-scheme:dark;}}
:root[data-theme="dark"]{
  --bg:#0B1514; --surface:#12201E; --sand:#1A1712; --fg:#E6F0EE; --muted:#9BB1AC; --line:#22403B; --sea:#56C2B6; --sea-soft:#163330;
  --accent:#F2958A; --accent-ink:#2A0D08; --accent-soft:#2E1A16; --primary-text:#F2958A; --error:#FF8A80;
  --ph-bg:linear-gradient(170deg,#7A5B2E 0%,#1F5B54 58%,#2D7A70 100%); color-scheme:dark;}
.logo{font-family:var(--display);font-size:1.45rem;text-decoration:none}
.logo i{color:var(--sea)}
h2{font-size:clamp(2.2rem,5vw,3.6rem);line-height:1.02}
h2 em,h1 em{font-style:italic;color:var(--primary-text)}
.kicker{font-size:.78rem;letter-spacing:.16em;text-transform:uppercase;font-weight:700;color:var(--sea)}
.head{display:grid;gap:12px;margin-bottom:40px;max-width:640px}
.head p{color:var(--muted);font-size:1.08rem}
.arch{border-radius:999px 999px 22px 22px}
.round{border-radius:50%}
/* hero */
.hero{padding-block:56px 72px}
.hero .wrap{display:grid;grid-template-columns:1.05fr .95fr;gap:48px;align-items:center}
.hero-copy{display:grid;gap:22px}
.hero h1{font-size:clamp(2.9rem,6.6vw,5.4rem);line-height:.98;letter-spacing:-.01em}
.hero p.sub{font-size:1.18rem;color:var(--muted);max-width:44ch}
.hero .row{display:flex;flex-wrap:wrap;gap:18px;align-items:center}
.from{font-weight:600}.from b{font-family:var(--display);font-weight:400;font-size:1.7rem}
.stack{position:relative;padding:0 0 40px 40px}
.stack .arch{aspect-ratio:4/5 !important}
.stack .round{position:absolute;left:0;bottom:0;width:42%;aspect-ratio:1/1 !important;border:8px solid var(--bg)}
.stack .arch figcaption{left:12%;right:12%;top:34%;bottom:auto}
.stack .round figcaption{font-size:.62rem;left:14%;right:14%;bottom:18%}
.note{position:absolute;right:-8px;top:12%;background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:14px 16px;transform:rotate(4deg);max-width:200px;box-shadow:0 12px 30px rgba(15,31,29,.14);display:grid;gap:4px;z-index:2}
.note b{font-family:var(--hand);font-size:1.5rem;font-weight:600;line-height:1.05;color:var(--primary-text)}
.note span{font-size:.85rem;color:var(--muted)}
@media (max-width:860px){.hero .wrap{grid-template-columns:1fr}.stack{max-width:440px;margin-inline:auto;width:100%}.note{right:0}}
/* story */
.sandband{background:var(--sand)}
.story{display:grid;grid-template-columns:1.3fr .7fr;gap:56px;align-items:center}
.story .copy{display:grid;gap:18px;font-size:1.13rem;max-width:62ch}
.story .copy p:first-child::first-letter{font-family:var(--display);font-size:3.6em;float:left;line-height:.85;padding:4px 10px 0 0;color:var(--primary-text)}
.story .close{font-family:var(--display);font-size:1.7rem;line-height:1.2}
.phone{justify-self:center;width:100%;max-width:320px;background:var(--surface);border:1px solid var(--line);border-radius:36px;padding:20px 14px;display:grid;gap:10px;box-shadow:0 20px 50px rgba(15,31,29,.12)}
.phone .meta{font-size:.72rem;color:var(--muted);text-align:center}
.bub{padding:10px 14px;border-radius:18px;font-size:.95rem;line-height:1.4;max-width:86%}
.bub.me{background:var(--sea);color:var(--bg);justify-self:end;border-bottom-right-radius:4px}
.bub.them{background:var(--sea-soft);border-bottom-left-radius:4px}
@media (max-width:820px){.story{grid-template-columns:1fr}}
/* included */
.incl{display:grid;grid-template-columns:.8fr 1.2fr;gap:56px;align-items:start}
.incl .sticky{position:sticky;top:calc(env(safe-area-inset-top,0px) + 90px)}
.incl .sticky .ph{aspect-ratio:3/4 !important}
.incl ul{list-style:none;margin:0;padding:0;display:grid;gap:4px}
.incl li{display:grid;grid-template-columns:44px 1fr;gap:16px;padding-block:18px;border-bottom:1px solid var(--line)}
.incl li::before{content:"";width:44px;height:44px;border-radius:50%;background:var(--accent-soft);box-shadow:inset 0 0 0 10px var(--accent-soft),inset 0 0 0 30px var(--accent)}
.incl h3{font-size:1.5rem;line-height:1.1;margin-bottom:4px}
.incl p{color:var(--muted)}
.incl .excl{margin-top:20px;color:var(--muted);font-size:.95rem}
.incl .excl b{color:var(--fg)}
@media (max-width:820px){.incl{grid-template-columns:1fr}.incl .sticky{position:static;max-width:380px}}
/* steps */
.steps-wrap{position:relative}
.steps-wrap svg{position:absolute;left:0;right:0;top:26px;width:100%;height:60px;z-index:0}
.steps{position:relative;z-index:1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px;margin:0;padding:0;list-style:none;counter-reset:s}
.steps li{display:grid;gap:10px;counter-increment:s}
.steps li::before{content:counter(s);width:56px;height:56px;border-radius:50%;background:var(--accent);color:var(--accent-ink);display:grid;place-items:center;font-family:var(--display);font-size:1.6rem}
.steps h3{font-size:1.45rem}
.steps p{color:var(--muted)}
@media (max-width:760px){.steps{grid-template-columns:1fr}.steps-wrap svg{display:none}}
/* team rail */
.rail{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(210px,1fr);gap:20px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:12px}
.rail article{scroll-snap-align:start;display:grid;gap:10px;align-content:start}
.rail .ph{aspect-ratio:3/4 !important}
.rail b{font-family:var(--display);font-weight:400;font-size:1.35rem}
.rail p{color:var(--muted);font-size:.93rem}
.hint{font-size:.85rem;color:var(--muted);margin-top:8px}
/* polaroids */
.pola{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px;padding-top:10px}
.pola article{background:var(--surface);padding:12px 12px 18px;box-shadow:0 14px 34px rgba(15,31,29,.13);transform:rotate(var(--r));display:grid;gap:10px;border:1px solid var(--line)}
.pola .ph{aspect-ratio:1/1 !important}
.pola .cap{font-family:var(--hand);font-size:1.55rem;line-height:1;color:var(--primary-text)}
.pola h3{font-family:var(--body);font-weight:700;font-size:1.02rem}
.pola p{color:var(--muted);font-size:.92rem}
@media (max-width:900px){.pola{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:480px){.pola{grid-template-columns:1fr}.pola article{transform:none}}
/* moms */
.moms{background:var(--accent-soft)}
.moms .wrap{display:grid;grid-template-columns:.8fr 1.2fr;gap:56px;align-items:center}
.moms .ph{aspect-ratio:1/1 !important}
.moms .copy{display:grid;gap:16px}
.moms .copy p{font-size:1.12rem;color:var(--muted)}
.moms .btn{justify-self:start}
@media (max-width:760px){.moms .wrap{grid-template-columns:1fr}.moms .ph{max-width:320px}}
/* excursions */
.exc{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.exc article{display:grid;gap:10px}
.exc .ph{aspect-ratio:3/4 !important}
.exc h3{font-size:1.25rem}
@media (max-width:820px){.exc{grid-template-columns:repeat(2,minmax(0,1fr))}}
/* compare */
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.cmp > div{border-radius:var(--card-radius);padding:28px;display:grid;gap:12px;align-content:start}
.cmp .them{background:var(--surface);border:1px solid var(--line)}
.cmp .us{background:var(--sea);color:var(--bg)}
.cmp h3{font-size:1.7rem}
.cmp ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.cmp li{padding-bottom:10px;border-bottom:1px solid var(--line)}
.cmp .us li{border-color:rgba(255,255,255,.25)}
@media (max-width:620px){.cmp{grid-template-columns:1fr}}
/* price */
.price{display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:end}
.pcard{background:var(--surface);border:1px solid var(--line);border-radius:var(--card-radius);padding:28px;display:grid;gap:10px}
.pcard.main{border-radius:200px 200px var(--card-radius) var(--card-radius);padding-top:64px;border:2px solid var(--accent);text-align:center;justify-items:center}
.pcard .lbl{font-weight:700;color:var(--muted)}
.pcard .amt{font-family:var(--display);font-size:clamp(2.8rem,6vw,4rem);line-height:1;font-variant-numeric:tabular-nums}
.pcard .amt small{font-family:var(--body);font-size:.9rem;color:var(--muted);margin-left:4px}
.pcard .fine{font-size:.84rem;color:var(--muted)}
.price-foot{margin-top:26px;display:flex;flex-wrap:wrap;gap:16px;align-items:center;color:var(--muted);font-size:.95rem}
@media (max-width:720px){.price{grid-template-columns:1fr}}
/* form */
.formband{background:var(--sea-soft)}
.form-grid{display:grid;grid-template-columns:.8fr 1.2fr;gap:56px}
.form-side{display:grid;gap:16px;align-content:start}
.form-side p{color:var(--muted)}
.form-card{background:var(--surface);border-radius:200px 200px 22px 22px;padding:84px clamp(18px,4vw,40px) 36px;border:1px solid var(--line)}
@media (max-width:860px){.form-grid{grid-template-columns:1fr}.form-card{border-radius:22px;padding-top:32px}}
footer .big{font-family:var(--display);font-size:clamp(1.8rem,4vw,2.6rem);color:var(--fg)}

/* ---- unslop polish pass (unslop by @heydamir, CC BY 4.0) ---- */
.kicker{font-size:.95rem;letter-spacing:.01em;text-transform:none;font-weight:600}
h2 em{font-style:normal;color:inherit}
/* signature: the villa-window arch, as the one bullet */
.incl li{grid-template-columns:20px 1fr}
.incl li::before{width:14px;height:18px;border-radius:7px 7px 2px 2px;background:var(--sea);box-shadow:none;margin-top:6px}
.steps li::before{background:transparent;border:1.5px solid var(--sea);color:var(--sea)}
.steps-wrap svg path{stroke:var(--line)}
main .promise div{border-top:1px solid var(--line)}
main .faq summary::after{color:var(--sea)}
"""

GETAWAY = dict(slug="getaway", occasions=["Girls' trip", "Moms' getaway", "Birthday", "Bachelorette", "Reunion", "Just because"], cta="Check our dates & price")


def getaway():
    p = GETAWAY
    team = [("GW-13", "PREF", "Private chef serving dinner to friends on the villa terrace", "Private chef", "Dinner in the villa every night but one, planned around your dietary needs."),
            ("SH-14", "REAL", "Headshot of your personal concierge (the VA)", "Personal concierge", "Your point of contact from booking to departure."),
            ("SH-11", "PREF", "Driver holding the SUV door for guests", "Driver", "Airport pickup, beach days, nights out. Always on time."),
            ("SH-13", "PREF", "Security walking guests to the SUV at night", "Security", "Along for scheduled outings, so you can enjoy the night."),
            ("SH-15", "PREF", "Housekeeper setting out breakfast by the pool", "Housekeeper & cook", "Breakfast you didn't make, every single morning.")]
    team_h = "".join(f'<article>{ph(i, k, d, "3/4", "arch")}<b>{E(r)}</b><p>{E(l)}</p></article>' for i, k, d, r, l in team)
    day = [("-3deg", "slow morning", "A long breakfast", "Fresh fruit, coffee, and nowhere to be.", "GW-03", "PREF", "Breakfast table with fruit and coffee"),
           ("2deg", "out on the water", "Catamaran or spa", "Out on the water, or a massage. Or both.", "GW-04", "PREF", "Catamaran excursion"),
           ("-2deg", "dinner at 8", "Chef's dinner", "On the terrace, cooked in your villa.", "SH-05", "REAL", "Villa table set for dinner"),
           ("3deg", "rooftop night", "Rooftop lounge", "Dressed up, driven there, driven home.", "GW-06", "CREATED", "Friends at a rooftop lounge (illustrative)")]
    day_h = "".join(f'<article style="--r:{r}">{ph(i, k, d, "1/1")}<span class="cap">{E(c)}</span><h3>{E(h)}</h3><p>{E(x)}</p></article>' for r, c, h, x, i, k, d in day)
    incl_h = "".join(f'<li><div><h3>{E(t)}</h3><p>{E(d)}</p></div></li>' for _, t, d in INCLUDED)
    exc = [("Saona Island", "GW-07", "Saona Island"), ("Horseback on the beach", "GW-08", "Horseback riding"), ("Cooking class", "GW-09", "Dominican cooking class"), ("Spa day", "GW-10", "Spa day")]
    exc_h = "".join(f'<article>{ph(i, "PREF", d, "3/4", "arch")}<h3>{E(t)}</h3></article>' for t, i, d in exc)
    extra_faq = [("Can the chef handle dietary needs?", "Yes. Tell us about allergies and preferences when you book, and your chef will plan around them."),
                 ("Do we have to go out, or can we stay in?", "Completely up to you. Some groups never leave the pool. Excursions and nights out are optional."),
                 ("Can we bring kids?", "These trips are designed for adults. Ask our team about your group and we'll let you know what works.")]
    body = f"""<header class="top"><div class="wrap"><a class="logo" href="#top">DR <i>Experiences</i></a><a class="btn" href="#contact">{p['cta']}</a></div></header>
<main id="top">
<section class="hero"><div class="wrap">
  <div class="hero-copy">
    <span class="kicker">Girls' trips & moms' getaways · Dominican Republic</span>
    <h1>Four days where nobody <em>needs</em> anything from you.</h1>
    <p class="sub">You plan everything for everyone. This trip, we plan for you: your own villa and pool, a chef for most of your meals, and a concierge a text away.</p>
    <div class="row"><a class="btn" href="#contact">{p['cta']}</a><span class="from">From <b>$1,510</b> per person</span></div>
    <p class="micro">Takes about a minute · No payment needed to check</p>
  </div>
  <div class="stack">
    {ph("GW-00", "REAL", "Caribbean beach and villa pool", "4/5", "arch")}
    {ph("GW-02", "PREF", "Feet in the pool, laughing", "1/1", "round")}
    <div class="note"><b>Chef dinner at 8.</b><span>Pool until then.</span></div>
  </div>
</div></section>

<section class="promise-sec"><div class="wrap"><h2 class="promise-head">You've planned enough.</h2><div class="promise"><div><h3>Meals made for you</h3><p>Breakfast and lunch every full day, and chef dinners every night but one.</p></div><div><h3>A driver for every outing</h3><p>Dropped off and picked up for beach days, spa mornings and nights out.</p></div><div><h3>A pool that's only yours</h3><p>Your group, your loungers, your playlist, all day.</p></div><div><h3>One text does it</h3><p>Want a spa morning or a rooftop table? Text your concierge and it's booked.</p></div></div></div></section>
<section class="sandband"><div class="wrap story">
  <div class="copy">
    <p>Imagine your feet in the pool. It's 86 degrees, there's a breeze, Dominican music is playing, and you're laughing with your girls about this afternoon, when you asked the driver to stop at a roadside fruit stand and he knew the best one.</p>
    <p>Breakfast this morning? Someone else made it. Lunch was ready when you got back from the catamaran. Tonight you text your concierge for a rooftop lounge. A minute later: <i>"Done. Your driver will be outside when you're ready."</i></p>
    <p>You finish your drink, get dressed, and your driver takes you straight to your table. Security comes along, and the driver is waiting when you're ready to head back.</p>
    <p class="close">That's DR Experiences. Travel like the top 0.1%.</p>
  </div>
  <div class="phone" role="img" aria-label="Example text conversation with the concierge"><span class="meta">Your concierge · today 9:41 PM</span>
    <div class="bub me">Can we do a spa morning tomorrow for 4? Then a rooftop at night 🙏</div>
    <div class="bub them">Done. Spa at 10am, driver picks you up at 9:30. Rooftop table is booked for 9pm.</div>
    <span class="meta">Replies 10am–4pm ET, AI assistant after hours</span></div>
</div></section>

<section><div class="wrap incl">
  <div class="sticky">{ph("GW-12", "REAL", "Sandy path through palms leading to a turquoise beach", "3/4", "arch")}</div>
  <div><div class="head"><span class="kicker">What's included</span><h2>Taken care of, <em>start</em> to finish.</h2></div>
    <ul>{incl_h}</ul><p class="excl"><b>Not included:</b> {NOT_INCLUDED}</p></div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="head"><span class="kicker">How it works</span><h2>From group chat to <em>pool chair</em>.</h2></div>
  <div class="steps-wrap"><svg viewBox="0 0 1000 60" preserveAspectRatio="none" aria-hidden="true"><path d="M20 30 C 200 -10, 300 70, 500 30 S 800 -10, 980 30" fill="none" stroke="var(--accent)" stroke-width="2" stroke-dasharray="6 8"/></svg>
  <ol class="steps">
    <li><h3>Tell us about your group</h3><p>Who's coming, rough dates, and what you're celebrating or escaping.</p></li>
    <li><h3>Get your all-in price</h3><p>One price for the trip, split per person. Easy to send to the group chat.</p></li>
    <li><h3>Pack a bag</h3><p>Your driver meets you at the airport. We handle everything else.</p></li>
  </ol></div>
</div></section>

<section class="sandband"><div class="wrap">
  <div class="head"><span class="kicker">Your team</span><h2>The people <em>taking care</em> of you.</h2><p>Every trip comes with the same team, matched to your dates.</p></div>
  <div class="rail" tabindex="0" aria-label="Team members, scroll sideways">{team_h}</div>
  <p class="hint">Swipe to meet everyone.</p>
</div></section>

<section><div class="wrap">
  <div class="head"><span class="kicker">A day in the life</span><h2>Slow morning, beautiful afternoon, <em>good</em> night.</h2></div>
  <div class="pola">{day_h}</div>
</div></section>

<section class="moms"><div class="wrap">
  {ph("GW-11", "CREATED", "A woman alone on a pool lounger with a book (illustrative)", "1/1", "round")}
  <div class="copy"><span class="kicker">For moms</span><h2>The moms' reset.</h2><p>Thursday to Sunday in your own villa. Meals made for you, a pool to yourself, and back home before anyone notices you were gone.</p><a class="btn" href="#contact" data-occ="Moms' getaway">Plan a moms' getaway</a></div>
</div></section>

<section><div class="wrap">
  <div class="head"><span class="kicker">Excursions</span><h2>Catamarans, spa days, <em>Saona</em>.</h2><p>Your concierge books them at least 15% below resort prices, at times that suit your group.</p></div>
  <div class="exc">{exc_h}</div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="head"><span class="kicker">Villa vs. resort</span><h2>Same island. Very different trip.</h2></div>
  <div class="cmp"><div class="them"><h3>Typical resort</h3><ul><li>Fighting for pool chairs</li><li>Buffet lines and reservations</li><li>You figure it all out</li><li>Room rate plus resort fees and add-ons</li></ul></div>
  <div class="us"><h3>DR Experiences</h3><ul><li>Your own private pool</li><li>A private chef in your kitchen</li><li>Your concierge handles it</li><li>One all-in price, split by the group</li></ul></div></div>
</div></section>

<section class="sandband" id="pricing"><div class="wrap">
  <div class="head"><span class="kicker">Pricing</span><h2>One price, split <em>your</em> way.</h2><p>Here's where groups start. Our team sends an exact quote for your dates.</p></div>
  <div class="price">
    <div class="pcard main"><span class="lbl">4 friends · 3 nights</span><span class="amt">$1,510<small>/person</small></span><span class="fine">Based on 4 guests sharing a 2-bedroom villa. {FINE}</span></div>
    <div class="pcard"><span class="lbl">3 friends · 4 nights</span><span class="amt">$2,390<small>/person</small></span><span class="fine">Based on 3 guests sharing a 2-bedroom villa. {FINE}</span></div>
  </div>
  <div class="price-foot"><a class="btn" href="#contact">{p['cta']}</a><span>No payment needed to check. When you're ready, a 50% deposit holds your dates and the balance is due 30 days before arrival.</span></div>
</div></section>

<section><div class="wrap">
  <div class="head"><span class="kicker">Reviews</span><h2>From our guests</h2></div>
  <div class="reviews reviews-bg" role="img" aria-label="Guests laughing and toasting at a DR Experiences event in the Dominican Republic"><p class="rv-big">Real guests. Real nights in the DR.</p><p>From our DR Experiences event. Full trip reviews from our first groups arrive after they travel in early 2027.</p></div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="head"><span class="kicker">FAQ</span><h2>Good questions</h2></div>
  <div class="faq">{faq_html(extra_faq)}</div>
</div></section>

<section class="formband" id="contact"><div class="wrap form-grid">
  <div class="form-side"><span class="kicker">Check your dates</span><h2>See if your dates are <em>open</em>.</h2>
    <p>Tell us when you want to land and who's coming. A real person on our team checks villa availability and replies the way you prefer between 10am and 4pm ET, with your exact price per person.</p>
    <p>No payment needed to check. Early check-in from 12pm.</p></div>
  <div class="form-card">{form_html(p)}</div>
</div></section>
</main>
<footer><div class="wrap"><span class="big">Travel like the top 0.1%.</span>
<div class="links"><span>Terms</span><span>Privacy</span><span>Guest conduct policy</span></div>
<span>DR Experiences · Private villa group trips to the Dominican Republic. Prices are per person and depend on group size, dates and villa.</span></div></footer>"""
    PAGE_CTA["DR Experiences Getaways"] = p["cta"]
    return doc("DR Experiences Getaways", "A private villa, a private pool, most meals made in your villa and a concierge a text away. From $1,510/person.",
               "family=DM+Serif+Display:ital@0;1&family=Instrument+Sans:wght@400;500;600;700&family=Caveat:wght@600", GW_CSS, body)


# ================================================================ 3. THE CELEBRATION
CE_CSS = r"""
/* Layout: black-tie invitation. Outlined gold numerals behind the hero, restrained confetti, place-card occasions, a menu of inclusions, an order-of-the-evening programme, RSVP form card. Single dark look. */
:root{
  --bg:#0E0C09; --panel:#17140E; --gold:#D9B76E; --gold-soft:rgba(217,183,110,.12); --ivory:#F4ECDC; --muted:#BFB29A; --rose:#E9A7B0; --sky:#8FB0FF;
  --fg:var(--ivory); --line:rgba(217,183,110,.32); --card:var(--panel); --bar-bg:#0E0C09;
  --primary:var(--gold); --primary-ink:#1A1408; --primary-text:var(--gold); --focus:#F7DFA4; --error:#FF9C8F;
  --field-bg:#0E0C09; --field-fg:var(--ivory); --field-line:rgba(217,183,110,.4); --field-radius:2px; --btn-radius:2px; --card-radius:4px;
  --ph-bg:linear-gradient(160deg,#3A2F1B,#1B1710 55%,#2A1F25); --ph-pattern:radial-gradient(circle at 20% 20%,rgba(217,183,110,.25) 0 2px,transparent 3px) 0 0/26px 26px;
  --cap-bg:rgba(14,12,9,.9); --cap-fg:var(--ivory); --cap-accent:var(--gold);
  --display:"Bodoni Moda","Didot","Bodoni 72",Georgia,serif; --body:"Manrope",system-ui,sans-serif;
  color-scheme:dark;
}
.logo{font-family:var(--display);font-size:1.4rem;text-decoration:none;letter-spacing:.04em}
.logo i{color:var(--gold)}
h2{font-size:clamp(2.3rem,5vw,3.8rem);line-height:1.02;font-weight:500}
h2 em,h1 em{color:var(--gold)}
.kicker{font-size:.76rem;letter-spacing:.3em;text-transform:uppercase;font-weight:700;color:var(--gold)}
.head{display:grid;gap:14px;margin-bottom:44px;max-width:680px}
.head p{color:var(--muted);font-size:1.08rem}
.rule{display:flex;align-items:center;gap:14px;color:var(--gold)}
.rule::before,.rule::after{content:"";height:1px;background:var(--line);flex:1}
/* hero */
.hero{position:relative;overflow:hidden;padding-block:72px 40px;text-align:center}
.nums{position:absolute;inset:0;display:flex;justify-content:center;align-items:flex-start;gap:4vw;padding-top:24px;pointer-events:none;
  font-family:var(--display);font-weight:700;font-size:clamp(8rem,24vw,21rem);line-height:.9;color:transparent;-webkit-text-stroke:1.5px rgba(217,183,110,.2)}
.confetti i{position:absolute;width:10px;height:18px;border-radius:2px;opacity:.85;animation:float 7s ease-in-out infinite}
@keyframes float{50%{transform:translateY(-10px) rotate(var(--rot2))}}
.hero .wrap{position:relative;z-index:1;display:grid;gap:22px;justify-items:center}
.hero h1{font-size:clamp(3rem,8vw,6.4rem);line-height:.95;font-weight:500;max-width:14ch}
.hero h1 em{font-style:italic}
.hero p.sub{font-size:1.18rem;color:var(--muted);max-width:46ch}
.hero .row{display:flex;flex-wrap:wrap;gap:18px;align-items:center;justify-content:center}
.from{color:var(--muted)}.from b{font-family:var(--display);color:var(--ivory);font-size:1.6rem;font-weight:500}
.hero .wrap.frame{display:block;margin-top:46px;position:relative;z-index:1}
.frame .ph{width:100%}
.frame .ph{outline:1px solid var(--gold);outline-offset:10px;border-radius:2px}
/* occasions */
.mile{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:56px;align-items:center}
.mile-photo .ph{outline:1px solid var(--gold);outline-offset:10px;border-radius:2px}
.mile-copy{display:grid;gap:18px;justify-items:start}
.mile-copy p{color:var(--muted);font-size:1.08rem;max-width:52ch}
.mile-copy ul{margin:0;padding:0;list-style:none;display:grid;gap:10px}
.mile-copy li{display:flex;gap:12px;align-items:center}
.mile-copy li::before{content:"";width:8px;height:8px;transform:rotate(45deg);background:var(--gold);flex:none}
@media (max-width:820px){.mile{grid-template-columns:1fr;gap:36px}.mile-photo{max-width:440px;width:100%;margin-inline:auto}}
.cards{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px}
.place{all:unset;cursor:pointer;display:grid;gap:12px;background:var(--panel);border:1px solid var(--line);padding:12px 12px 18px;text-align:center;transition:transform .2s ease,border-color .2s}
.place:hover{transform:translateY(-4px);border-color:var(--gold)}
.place:focus-visible{outline:3px solid var(--focus);outline-offset:3px}
.place b{font-family:var(--display);font-weight:500;font-style:italic;font-size:1.3rem}
.place small{color:var(--gold);font-size:.7rem;letter-spacing:.2em;text-transform:uppercase}
@media (max-width:900px){.cards{grid-template-columns:repeat(2,minmax(0,1fr))}}
/* letter */
.letter{display:grid;grid-template-columns:1.3fr .7fr;gap:56px;align-items:center}
.letter .copy{display:grid;gap:18px;font-size:1.14rem;max-width:62ch;border-left:1px solid var(--gold);padding-left:28px}
.letter .close{font-family:var(--display);font-style:italic;font-size:1.8rem;color:var(--gold);line-height:1.2}
.phone{justify-self:center;width:100%;max-width:320px;background:var(--panel);border:1px solid var(--line);border-radius:36px;padding:20px 14px;display:grid;gap:10px}
.phone .meta{font-size:.72rem;color:var(--muted);text-align:center}
.bub{padding:10px 14px;border-radius:18px;font-size:.95rem;line-height:1.4;max-width:86%}
.bub.me{background:var(--gold);color:#1A1408;justify-self:end;border-bottom-right-radius:4px}
.bub.them{background:#2A251B;border-bottom-left-radius:4px}
@media (max-width:820px){.letter{grid-template-columns:1fr}}
/* menu */
.menu{max-width:820px;margin-inline:auto;border:1px solid var(--line);outline:1px solid var(--line);outline-offset:8px;padding:clamp(24px,5vw,56px);background:var(--panel);display:grid;gap:22px}
.menu .title{text-align:center;display:grid;gap:10px}
.menu .item{display:grid;gap:4px}
.menu .line{display:flex;align-items:baseline;gap:10px}
.menu .line h3{font-size:1.45rem;font-weight:500}
.menu .line .dots{flex:1;border-bottom:1px dotted var(--gold);transform:translateY(-6px)}
.menu .line span{color:var(--gold);font-size:.78rem;letter-spacing:.18em;text-transform:uppercase;font-weight:700;white-space:nowrap}
.menu .item p{color:var(--muted);font-size:.95rem;max-width:56ch}
.menu .excl{text-align:center;color:var(--muted);font-size:.92rem;border-top:1px solid var(--line);padding-top:18px}
@media (max-width:520px){.menu .line{flex-wrap:wrap}.menu .line .dots{display:none}}
/* steps */
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;margin:0;padding:0;list-style:none;counter-reset:s;border-block:1px solid var(--line)}
.steps li{padding:28px;display:grid;gap:10px;counter-increment:s;border-left:1px solid var(--line)}
.steps li:first-child{border-left:0}
.steps li::before{content:counter(s,upper-roman);font-family:var(--display);font-style:italic;font-size:2rem;color:var(--gold)}
.steps h3{font-size:1.45rem;font-weight:500}
.steps p{color:var(--muted)}
@media (max-width:760px){.steps{grid-template-columns:1fr}.steps li{border-left:0;border-top:1px solid var(--line)}.steps li:first-child{border-top:0}}
/* team */
.team{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:20px;text-align:center}
.team article{display:grid;gap:10px;justify-items:center;align-content:start}
.team .ph{border-radius:50% / 42%;outline:1px solid var(--gold);outline-offset:6px;width:100%}
.team .ph figcaption{left:12%;right:12%;bottom:12%;font-size:.62rem}
.team b{font-family:var(--display);font-weight:500;font-size:1.25rem;margin-top:8px}
.team p{color:var(--muted);font-size:.92rem}
@media (max-width:1000px){.team{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:620px){.team{grid-template-columns:repeat(2,minmax(0,1fr))}}
/* programme */
.prog{display:grid;gap:0;border-top:1px solid var(--line)}
.prog article{display:grid;grid-template-columns:140px 1fr 260px;gap:28px;align-items:center;padding-block:24px;border-bottom:1px solid var(--line)}
.prog .when{font-family:var(--display);font-style:italic;font-size:2rem;color:var(--gold);line-height:1}
.prog h3{font-size:1.6rem;font-weight:500;margin-bottom:6px}
.prog p{color:var(--muted)}
@media (max-width:820px){.prog article{grid-template-columns:1fr;gap:12px}}
/* excursions */
.exc{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.exc article{display:grid;gap:10px}
.exc h3{font-size:1.25rem;font-weight:500;font-style:italic}
@media (max-width:820px){.exc{grid-template-columns:repeat(2,minmax(0,1fr))}}
/* compare */
.cmp-wrap{overflow-x:auto}
.cmp{width:100%;border-collapse:collapse;min-width:520px}
.cmp th,.cmp td{padding:16px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}
.cmp thead th{font-family:var(--display);font-weight:500;font-size:1.25rem}
.cmp thead th:last-child{color:var(--gold)}
.cmp td:first-child{color:var(--gold);font-size:.78rem;letter-spacing:.18em;text-transform:uppercase;font-weight:700;width:22%}
.cmp td:nth-child(2){color:var(--muted)}
.cmp td:last-child{background:var(--gold-soft)}
/* bars */
.bars{display:grid;gap:16px;max-width:760px}
.bar{display:grid;grid-template-columns:100px 1fr;gap:16px;align-items:center}
.bar b{font-family:var(--display);font-weight:500;font-size:1.15rem}
.bar .track{border:1px solid var(--line);padding:3px}
.bar .fill{background:linear-gradient(90deg,#B8924A,var(--gold));color:#1A1408;font-weight:800;padding:8px 14px;font-variant-numeric:tabular-nums;white-space:nowrap}
/* price */
.price{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.pcard{border:1px solid var(--gold);outline:1px solid var(--line);outline-offset:6px;padding:30px;display:grid;gap:10px;background:var(--panel);text-align:center;justify-items:center}
.pcard .lbl{color:var(--gold);font-size:.76rem;letter-spacing:.24em;text-transform:uppercase;font-weight:700}
.pcard .amt{font-family:var(--display);font-size:clamp(3rem,7vw,4.6rem);line-height:1;font-weight:500;font-variant-numeric:tabular-nums}
.pcard .amt small{font-family:var(--body);font-size:.9rem;color:var(--muted);margin-left:4px}
.pcard .fine{font-size:.84rem;color:var(--muted);max-width:40ch}
.price-foot{margin-top:28px;display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:center;color:var(--muted);font-size:.95rem}
@media (max-width:720px){.price{grid-template-columns:1fr}}
/* rsvp */
.rsvp{max-width:900px;margin-inline:auto;border:1px solid var(--gold);outline:1px solid var(--line);outline-offset:10px;background:var(--panel);padding:clamp(22px,5vw,56px);display:grid;gap:28px}
.rsvp .title{text-align:center;display:grid;gap:12px;justify-items:center}
.rsvp .title p{color:var(--muted);max-width:52ch}
footer .big{font-family:var(--display);font-style:italic;font-size:clamp(1.8rem,4vw,2.6rem);color:var(--gold)}

/* ---- unslop polish pass (unslop by @heydamir, CC BY 4.0) ---- */
.kicker{font-size:.95rem;letter-spacing:.02em;text-transform:none;font-weight:600;color:var(--muted)}
h2 em{font-style:normal;color:inherit}
.confetti i{animation:none}
.menu .line span,.cmp td:first-child{letter-spacing:.01em;text-transform:none;font-size:.9rem;font-weight:600}
.cmp td:first-child{color:var(--muted)}
.steps li::before,.prog .when{font-style:normal}
/* chart: neutral bars, the accent only on the best value */
.bar .fill{background:rgba(244,236,220,.14);color:var(--ivory);font-weight:700}
.bar:last-child .fill{background:var(--gold);color:#1A1408}
main .promise div{border-top:1px solid var(--line)}
main .faq summary::after{color:var(--muted)}
.pcard .lbl{letter-spacing:.01em;text-transform:none;font-size:.95rem;font-weight:600}
"""

CELEB = dict(slug="celebrate", occasions=["Milestone birthday", "New chapter / divorce party", "Reunion", "Anniversary", "Retirement / promotion", "Other"], cta="Plan my celebration")


def celebrate():
    p = CELEB
    confetti_spots = [(6, 18, "var(--gold)", "18deg"), (14, 62, "var(--rose)", "-24deg"), (22, 30, "var(--sky)", "40deg"), (88, 22, "var(--gold)", "-12deg"),
                      (80, 58, "var(--rose)", "30deg"), (93, 40, "var(--sky)", "-36deg"), (70, 12, "var(--gold)", "60deg"), (30, 80, "var(--gold)", "-50deg"),
                      (60, 76, "var(--sky)", "20deg"), (42, 8, "var(--rose)", "-8deg")]
    conf = "".join(f'<i style="left:{x}%;top:{y}%;background:{c};transform:rotate({r});--rot2:{r};animation-delay:{n*0.6:.1f}s"></i>' for n, (x, y, c, r) in enumerate(confetti_spots))
    mile_ph = ph("CE-02", "CREATED", "40th and 50th birthday celebrations", "4/5")
    menu_h = "".join(f'<div class="item"><div class="line"><h3>{E(t)}</h3><span class="dots"></span><span>{"Separate" if tag == "Excursions" else "Included"}</span></div><p>{E(d)}</p></div>' for tag, t, d in INCLUDED)
    team = [("CE-10", "PREF", "Private chef serving a celebration dinner on the villa terrace", "Private chef", "Your birthday dinner, cooked in your villa."),
            ("SH-14", "REAL", "Your personal concierge (the VA)", "Personal concierge", "Your point of contact from booking to departure."),
            ("SH-11", "PREF", "Driver holding the SUV door", "Driver", "Airport pickup, nights out, every stop in between."),
            ("SH-13", "PREF", "Security walking guests to the SUV", "Security", "Along for scheduled outings, so everyone can celebrate."),
            ("SH-15", "PREF", "Breakfast spread by the pool", "Housekeeper & cook", "Breakfast by the pool every morning after.")]
    team_h = "".join(f'<article>{ph(i, k, d, "4/5")}<b>{E(r)}</b><p>{E(l)}</p></article>' for i, k, d, r, l in team)
    prog = [("Sunset", "The pool toast", "Everyone together at golden hour for the first toast of the night.", "CE-01", "REAL", "Group toasting at the pool"),
            ("Eight", "Celebration dinner", "A decorated table on the terrace, cooked in your villa.", "CE-08", "PREF", "Decorated dinner table"),
            ("Nine", "The cake", "Your chef brings it out. Phones come out.", "CE-07", "PREF", "Chef bringing out a birthday cake"),
            ("Late", "VIP table", "Your driver takes the whole group out and brings everyone home.", "CR-05", "CREATED", "Group at a VIP lounge table (illustrative)")]
    prog_h = "".join(f'<article><span class="when">{E(w)}</span><div><h3>{E(h)}</h3><p>{E(x)}</p></div>{ph(i, k, d, "16/10")}</article>' for w, h, x, i, k, d in prog)
    exc = [("Catamaran", "GW-04", "Catamaran"), ("Deep-sea fishing", "CR-06", "Fishing charter"), ("Saona Island", "GW-07", "Saona Island"), ("Spa day", "GW-10", "Spa day")]
    exc_h = "".join(f'<article>{ph(i, "PREF", d, "1/1")}<h3>{E(t)}</h3></article>' for t, i, d in exc)
    rows = [("Space", "Shared pool, lobby and beach", "The whole villa is yours"), ("The big night", "A table at the resort restaurant", "Your chef, your terrace, your cake"),
            ("Getting around", "Shuttle buses and taxi lines", "Your own driver for the whole group"), ("Price", "Room rate plus resort fees and add-ons", "One all-in price, split by the group")]
    cmp_h = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in rows)
    extra_faq = [("Can you help with a cake or decorations?", "Yes. Tell us what you have in mind and our team will arrange it. Extras like decor or a photographer are priced separately."),
                 ("Can people arrive on different days?", "Usually, yes. Your driver handles each airport pickup. Let our team know when you ask for your quote."),
                 ("Can we keep it a surprise?", "Yes. Tell us when you reach out, and our team will plan everything with you only."),
                 ("Can everyone pay their own share?", "Ask our team. We'll walk you through how to handle payment across your group when we send your quote.")]
    body = f"""<header class="top"><div class="wrap"><a class="logo" href="#top">DR <i>Experiences</i></a><a class="btn" href="#contact">{p['cta']}</a></div></header>
<main id="top">
<section class="hero">
  <div class="nums" aria-hidden="true"><span>40</span><span>50</span></div>
  <div class="confetti" aria-hidden="true">{conf}</div>
  <div class="wrap">
    <span class="kicker">You're invited · Birthday & celebration trips · Dominican Republic</span>
    <h1>Some birthdays deserve <em>a villa</em>.</h1>
    <p class="sub">Bring your people. We'll bring the chef, the driver, the concierge and the plan.</p>
    <div class="row"><a class="btn" href="#contact">{p['cta']}</a><span class="from">Groups of 4 from <b>$1,510</b> per person</span></div>
    <p class="micro">Takes about a minute · No payment needed to check</p>
  </div>
  <div class="wrap frame">{ph("CE-00", "REAL", "White-sand beach with palm trees and clear turquoise water", "21/9")}</div>
</section>

<section class="promise-sec"><div class="wrap"><h2 class="promise-head">You bring the people. We bring the <em>night</em>.</h2><div class="promise"><div><h3>The big dinner, at home</h3><p>Your chef cooks the celebration dinner on your terrace. We can arrange the cake.</p></div><div><h3>Everyone under one roof</h3><p>From the first toast to the last breakfast, the whole group stays together.</p></div><div><h3>Out and back, together</h3><p>Your driver takes the group to the VIP table and brings everyone home.</p></div><div><h3>Planning it for someone?</h3><p>We can keep it a surprise and coordinate only with you.</p></div></div></div></section>
<section class="tight"><div class="wrap mile">
  <div class="mile-photo">{mile_ph}</div>
  <div class="mile-copy">
    <span class="kicker">The big ones</span>
    <h2>Your 40th. Your 50th. <em>In a villa.</em></h2>
    <p>Gather your people for the birthday that deserves more than a dinner reservation: a private villa, a chef-cooked celebration dinner on the terrace, the cake, the toast, and a VIP night out with your driver waiting.</p>
    <ul><li>Celebration dinner cooked in your villa</li><li>Cake and decor arranged on request</li><li>We can keep it a surprise</li></ul>
    <button class="btn" type="button" data-occ="Milestone birthday">Plan my milestone birthday</button>
  </div>
</div></section>

<section style="padding-top:0"><div class="wrap letter">
  <div class="copy">
    <p>Imagine your feet in the pool. It's 86 degrees, there's a breeze, Dominican music is playing, and everyone you love is laughing about the ride back from today's catamaran, when you made the driver stop for empanadas.</p>
    <p>Tonight is the night. Your chef brings out dinner on the terrace, then the cake. Someone gives a toast that makes everyone cry a little. Then you text your concierge: <i>"We're ready to go out."</i> Thirty seconds later: <i>"Done. Your driver is outside."</i></p>
    <p>Your driver takes the whole group to your VIP table. Security comes along, and the driver is waiting when the night is over.</p>
    <p class="close">That's DR Experiences. Celebrate like the top 0.1%.</p>
  </div>
  <div class="phone" role="img" aria-label="Example text conversation with the concierge"><span class="meta">Your concierge · today 9:41 PM</span>
    <div class="bub me">Birthday dinner tonight, then a VIP table for the 4 of us? 🎉</div>
    <div class="bub them">Done. Cake is with the chef for 8pm. Table's booked for 10:30 and your driver will be outside.</div>
    <span class="meta">Replies 10am–4pm ET, AI assistant after hours</span></div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="menu">
    <div class="title"><span class="kicker">What's included</span><h2>The <em>menu</em></h2></div>
    {menu_h}
    <p class="excl">Not included: {NOT_INCLUDED} Cake, decor and a photographer can be arranged and are priced separately.</p>
  </div>
</div></section>

<section><div class="wrap">
  <div class="head"><span class="kicker">How it works</span><h2>Three steps to the <em>toast</em>.</h2></div>
  <ol class="steps">
    <li><h3>Tell us the occasion</h3><p>What you're celebrating, who's coming and roughly when.</p></li>
    <li><h3>Get your all-in price</h3><p>One price for the trip, split per person. Easy to share with everyone.</p></li>
    <li><h3>Pack a bag</h3><p>Your driver meets you at the airport. We handle the rest.</p></li>
  </ol>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="head"><span class="kicker">The celebration night</span><h2>Order of the <em>evening</em>.</h2></div>
  <div class="prog">{prog_h}</div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="head"><span class="kicker">Your team</span><h2>The team behind the <em>celebration</em>.</h2></div>
  <div class="team">{team_h}</div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="head"><span class="kicker">Excursions</span><h2>The day before the <em>big night</em>.</h2><p>Your concierge books them at least 15% below resort prices. Optional and priced separately.</p></div>
  <div class="exc">{exc_h}</div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="head"><span class="kicker">Villa vs. resort</span><h2>Same island. A <em>very</em> different party.</h2></div>
  <div class="cmp-wrap"><table class="cmp"><thead><tr><th></th><th>Typical resort</th><th>DR Experiences</th></tr></thead><tbody>{cmp_h}</tbody></table></div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="head"><span class="kicker">Stay longer, pay less per night</span><h2>More nights, <em>less each</em>.</h2><p>Price per person, per night, for a group of 4.</p></div>
  <div class="bars">
    <div class="bar"><b>3 nights</b><div class="track"><div class="fill" style="width:100%">$503</div></div></div>
    <div class="bar"><b>4 nights</b><div class="track"><div class="fill" style="width:93.4%">$470</div></div></div>
    <div class="bar"><b>5 nights</b><div class="track"><div class="fill" style="width:89.5%">$450</div></div></div>
    <div class="bar"><b>6 nights</b><div class="track"><div class="fill" style="width:86.7%">$436</div></div></div>
  </div>
</div></section>

<section id="pricing" style="padding-top:0"><div class="wrap">
  <div class="head" style="margin-inline:auto;text-align:center;justify-items:center"><span class="kicker">Pricing</span><h2>One price for the whole <em>party</em>.</h2><p>Here's where groups start. Our team sends an exact quote for your dates.</p></div>
  <div class="price">
    <div class="pcard"><span class="lbl">4 guests · 3 nights</span><span class="amt">$1,510<small>/person</small></span><span class="fine">Based on 4 guests sharing a 2-bedroom villa. {FINE}</span></div>
    <div class="pcard"><span class="lbl">3 guests · 4 nights</span><span class="amt">$2,390<small>/person</small></span><span class="fine">Based on 3 guests sharing a 2-bedroom villa. {FINE}</span></div>
  </div>
  <div class="price-foot"><a class="btn" href="#contact">{p['cta']}</a><span>No payment needed to check. When you're ready, a 50% deposit holds your dates and the balance is due 30 days before arrival.</span></div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="head"><span class="kicker">Reviews</span><h2>From our <em>guests</em></h2></div>
  <div class="reviews reviews-bg" role="img" aria-label="Guests laughing and toasting at a DR Experiences event in the Dominican Republic"><p class="rv-big">Real guests. Real nights in the DR.</p><p>From our DR Experiences event. Full trip reviews from our first groups arrive after they travel in early 2027.</p></div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="head"><span class="kicker">FAQ</span><h2>Good <em>questions</em></h2></div>
  <div class="faq">{faq_html(extra_faq)}</div>
</div></section>

<section id="contact" style="padding-top:0"><div class="wrap">
  <div class="rsvp">
    <div class="title"><span class="kicker">Check your dates</span><h2>RSVP for your <em>quote</em>.</h2><p>Tell us the occasion and when you want to land. A real person on our team checks villa availability and replies the way you prefer between 10am and 4pm ET, with your exact price per person. No payment needed to check.</p></div>
    <div>{form_html(p)}</div>
  </div>
</div></section>
</main>
<footer><div class="wrap"><span class="big">Celebrate like the top 0.1%.</span>
<div class="links"><span>Terms</span><span>Privacy</span><span>Guest conduct policy</span></div>
<span>DR Experiences · Private villa group trips to the Dominican Republic. Prices are per person and depend on group size, dates and villa.</span></div></footer>"""
    PAGE_CTA["DR Experiences Celebrations"] = p["cta"]
    return doc("DR Experiences Celebrations", "Turn 40, 50 or a new chapter into a private villa trip with your people. Chef, driver, concierge, VIP nights. From $1,510/person.",
               "family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..700;1,6..96,400..700&family=Manrope:wght@400;500;600;700;800", CE_CSS, body)


if __name__ == "__main__":
    for name, fn in (("crew", crew), ("getaway", getaway), ("celebrate", celebrate)):
        with open(os.path.join(OUT, name + ".html"), "w") as f:
            f.write(fn())
    print("built")
