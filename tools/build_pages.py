#!/usr/bin/env python3
"""Builds the TechBuild.ai add-on pages. Each output page is self-contained
(inline CSS + small inline script) so it can be pasted into a site builder.
Run: python3 tools/build_pages.py  (from the repo root)"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAL = "https://calendly.com/support-techbuild/30min"
HOME = "https://www.techbuild.ai/"
GUIDE = "https://www.techbuild.ai/ai-field-guide.html"

PAGES = [
    ("ready-made-systems.html", "Ready-made systems", "Ready-made Systems"),
    ("ai-assistant.html", "AI assistant 24/7", "AI Assistant 24/7"),
    ("custom-systems.html", "Custom systems", "Custom Systems"),
    ("industries.html", "Industries", "Industries"),
    ("demos.html", "Demos & work", "Demos & Work"),
]

CSS = r"""
:root{--bg:#f5f7fb;--ink:#13213f;--muted:#66748f;--accent:#3158a5;--mint:#d7e2f6;--line:#d7dfec;--cream:#eef2f8;--night:#0f1b36}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:'DM Sans',sans-serif;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit;text-decoration:none}
img,svg{display:block;max-width:100%}
.wrap{max-width:1200px;margin:auto;width:calc(100% - 64px)}
nav{height:90px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid var(--line)}
.logo{font:800 26px Manrope,sans-serif;letter-spacing:-1.7px}
.logo b{color:var(--accent)}
.navlinks{display:flex;align-items:center;gap:34px;font-size:14px;font-weight:700}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:14px;border-radius:100px;background:var(--ink);color:#fff;padding:16px 24px;font-size:14px;font-weight:700;transition:background .25s ease,transform .3s ease,box-shadow .3s ease;white-space:nowrap;border:0;cursor:pointer}
.btn:hover{background:var(--accent);transform:translateY(-2px);box-shadow:0 12px 30px #24467d24}
.btn.out{border:1px solid #bec9da;background:transparent;color:var(--ink)}
.btn.out:hover{background:#fff}
.btn.lime{background:#b8c7df;color:#14213b}
.btn.lime:hover{background:#d7e1f0}
.btn:focus-visible,a:focus-visible{outline:3px solid #7a95bf;outline-offset:4px}
.pagesbar{border-bottom:1px solid var(--line)}
.pagesbar .wrap{display:flex;gap:6px;overflow-x:auto;padding:12px 0;scrollbar-width:none}
.pagesbar .wrap::-webkit-scrollbar{display:none}
.pagesbar a{font-size:13px;font-weight:700;color:var(--muted);padding:8px 14px;border-radius:100px;white-space:nowrap;border:1px solid transparent}
.pagesbar a:hover{color:var(--ink)}
.pagesbar a.on{background:#fff;border-color:var(--line);color:var(--ink)}
.eyebrow{display:flex;align-items:center;gap:10px;text-transform:uppercase;letter-spacing:2px;font-size:12px;font-weight:800;color:var(--accent)}
.eyebrow:before{content:'';height:8px;width:8px;background:#5d7fbe;border-radius:50%;flex-shrink:0}
.hero{padding:104px 0 112px;background:radial-gradient(ellipse 38% 55% at 87% 45%,#e7ebf4 0%,transparent 100%)}
.herogrid{display:grid;grid-template-columns:minmax(0,1.12fr) minmax(360px,.88fr);gap:42px;align-items:center}
.herogrid.solo{grid-template-columns:minmax(0,1fr)}
.hero h1{font:800 clamp(44px,5vw,72px)/1.06 Manrope,sans-serif;letter-spacing:-.065em;margin:26px 0 25px;max-width:940px}
.hero h1 em{font-style:normal;color:var(--accent)}
.lead{color:#566681;line-height:1.7;font-size:19px;max-width:690px;margin:0}
.actions{display:flex;gap:13px;flex-wrap:wrap;margin-top:37px}
.section{padding:105px 0}
.section.tint{background:var(--cream)}
.kicker{font-size:12px;font-weight:800;color:var(--accent);text-transform:uppercase;letter-spacing:2px;margin:0}
.section h2{font:800 clamp(34px,4.5vw,56px)/1.12 Manrope,sans-serif;letter-spacing:-.06em;margin:18px 0 24px;max-width:850px}
.section h2 em{font-style:normal;color:#56719f}
.sectionhead{display:flex;align-items:end;justify-content:space-between;gap:48px;margin-bottom:48px}
.sectionhead h2{margin-bottom:0}
.sectionhead p{max-width:380px;color:var(--muted);font-size:16px;line-height:1.7;margin:0}
.sectionhead p.kicker,.showcase p.kicker{max-width:none;font-size:12px;line-height:normal;color:var(--accent)}
.showcase p.kicker{color:#b8c6df}
.showcasegrid .checks{margin-top:20px}
.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.cards.two{grid-template-columns:repeat(2,minmax(0,1fr))}
.card{background:#fff;border:1px solid #e0e8f6;border-radius:20px;padding:30px;display:flex;flex-direction:column;gap:14px;transition:transform .38s ease,box-shadow .38s ease,border-color .38s ease;min-width:0}
.card:hover{transform:translateY(-4px);box-shadow:0 20px 55px #132e5a14;border-color:#abc4f4}
.num{font:800 13px Manrope,sans-serif;color:var(--accent);text-transform:uppercase;letter-spacing:.4px}
.card h3{font:800 25px Manrope,sans-serif;letter-spacing:-1px;margin:0}
.card p{color:var(--muted);line-height:1.7;margin:0}
.card .for{font-size:14px;color:#7a879e}
.card .strap{color:var(--accent);font-weight:700;font-size:14px;line-height:1.5}
.card .foot{margin-top:auto;padding-top:8px}
.checks{list-style:none;margin:0;padding:0;display:grid;gap:9px}
.checks li{position:relative;padding-left:24px;color:#4c5b76;line-height:1.55;font-size:15px}
.checks li:before{content:'';position:absolute;left:2px;top:6px;width:11px;height:6px;border-left:2px solid var(--accent);border-bottom:2px solid var(--accent);transform:rotate(-45deg)}
.note{margin-top:22px;font-size:14px;color:var(--muted)}
.problemsgrid{display:grid;grid-template-columns:1fr 1fr;gap:80px}
.intro{font-size:18px;line-height:1.8;color:var(--muted);max-width:440px;margin:0}
.problem-list{border-top:1px solid #d3dae6;list-style:none;margin:0;padding:0}
.problem{display:flex;align-items:baseline;gap:18px;padding:22px 0;border-bottom:1px solid #d3dae6;font-weight:700;font-size:17px;line-height:1.45}
.problem small{color:var(--accent);font:800 13px Manrope,sans-serif;flex-shrink:0}
.problem span em{display:block;font-style:normal;font-weight:400;font-size:15px;color:var(--muted);margin-top:4px}
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px;margin-top:55px;list-style:none;padding:0}
.steps.four{grid-template-columns:repeat(4,minmax(0,1fr))}
.step{border-top:2px solid #cad3e0;padding-top:26px}
.step b{font-size:13px;color:var(--accent)}
.step h3{font:800 23px Manrope,sans-serif;letter-spacing:-1px;margin:19px 0 10px}
.step p{color:var(--muted);line-height:1.75;margin:0}
.step.key{border-top-color:var(--accent)}
.showcase{background:var(--night);color:#fff;overflow:hidden}
.showcase .kicker{color:#b8c6df}
.showcase h2{color:#fff}
.showcase h2 em{color:#a8bcda}
.showcasegrid{display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:70px}
.showcase p{font-size:17px;color:#c2cdec;line-height:1.8}
.showcase .checks li{color:#c2cdec}
.showcase .checks li:before{border-color:#b8c7df}
.small{font-size:13px!important;color:#8e9bb6!important;margin-top:14px}
.doorwhiz-demo{min-height:375px;background:radial-gradient(ellipse at 80% 15%,#425778 0%,transparent 48%),linear-gradient(140deg,#1e3153,#111d35);border:1px solid #556784;border-radius:22px;display:flex;flex-direction:column;justify-content:space-between;padding:28px 30px 24px;position:relative;overflow:hidden;box-shadow:0 20px 50px #07112833;transition:transform .3s ease,border-color .3s ease}
.doorwhiz-demo:hover{transform:translateY(-6px);border-color:#91a4c2}
.doorwhiz-demo:before{content:'';position:absolute;width:230px;height:230px;border:1px solid #8199bb38;border-radius:50%;right:-80px;top:-80px;box-shadow:0 0 0 40px #7b94b010,0 0 0 80px #7b94b008}
.dw-top,.dw-bottom{display:flex;justify-content:space-between;align-items:center;gap:14px;position:relative;z-index:1}
.dw-icon{width:45px;height:45px;border:1px solid #7691b3;border-radius:12px;display:flex;align-items:center;justify-content:center;font:800 17px Manrope,sans-serif;color:#e4ebf7}
.dw-icon span{color:#9fb2d0}
.dw-live{font-size:10px;font-weight:800;letter-spacing:1.1px;color:#b5c5db}
.dw-light{display:inline-block;width:7px;height:7px;background:#a9c4e4;border-radius:50%;margin-right:6px;box-shadow:0 0 0 4px #a9c4e41c}
.dw-title{position:relative;z-index:1;color:#fff;font:800 clamp(42px,5vw,65px) Manrope,sans-serif;letter-spacing:-.07em;margin:24px 0 0}
.dw-title span{color:#a8bcda}
.dw-subtitle{position:relative;z-index:1;color:#d4dfed;font-size:17px;font-weight:600;margin-top:-2px}
.dw-path{position:relative;z-index:1;display:flex;flex-wrap:wrap;gap:7px;align-items:center;margin:23px 0 28px}
.dw-path span:not(.dw-arr){font-size:11px;font-weight:700;background:#e6edf50e;border:1px solid #7185a455;border-radius:9px;padding:10px 11px;color:#e0e8f3}
.dw-path .dw-arr{color:#a5b7cd;font-size:15px}
.dw-bottom{border-top:1px solid #7990af43;padding-top:17px;font-size:11px;color:#b7c6da}
.dw-bottom strong{font-weight:800;color:#fff}
.lt-card{background:linear-gradient(140deg,#1e3153,#283d64);border-radius:22px;padding:30px 28px;color:#fff;box-shadow:0 28px 70px #132e5a26}
.lt-top{display:flex;justify-content:space-between;align-items:center;font-size:11px;font-weight:800;letter-spacing:1.6px;color:#b8c6df}
.lt-rows{display:grid;gap:10px;margin:26px 0 22px}
.lt-row{display:flex;align-items:center;gap:16px;border:1px solid #5a6f9255;background:#ffffff0a;border-radius:10px;padding:12px 14px;font-size:13px;font-weight:700}
.lt-row i{flex:1;height:3px;border-radius:3px;background:#9fb2d0;max-width:200px;margin-left:auto}
.lt-row span{font-size:12px;font-weight:500;color:#b7c4da}
.lt-foot{border-top:1px solid #7990af43;padding-top:16px;font-size:13px;font-weight:700;color:#d4dfed}
.workflow-visual{background:#fff;border:1px solid #d7deea;border-radius:24px;padding:22px 22px 18px;box-shadow:0 28px 80px #132e5a16;max-width:530px;width:100%;font-size:14px;justify-self:end}
.workflow-top,.wf-bottom{display:flex;align-items:center;justify-content:space-between;gap:12px}
.workflow-top{margin-bottom:22px}
.wf-live{font-size:10px;color:#395b95;font-weight:800;letter-spacing:1.2px;display:flex;align-items:center;gap:8px;text-transform:uppercase}
.wf-dot{width:7px;height:7px;background:#3c61a1;border-radius:50%;box-shadow:0 0 0 4px #e6ecf7}
.wf-sample{font-size:9px;letter-spacing:.7px;color:#8190a8;font-weight:800;text-transform:uppercase}
.wf-step{display:flex;gap:13px}
.wf-rail{display:flex;flex-direction:column;align-items:center;flex:0 0 32px}
.wf-symbol{width:32px;height:32px;display:grid;place-items:center;border-radius:11px;background:#edf1f7;color:#3158a5;font-size:14px;font-weight:800;border:1px solid #d9e0eb}
.wf-step.is-active .wf-symbol{background:#3158a5;color:#fff;box-shadow:0 0 0 5px #e5eeff}
.wf-connector{width:2px;flex:1;background:linear-gradient(#8da4c8,#e4e9f1);margin:8px 0}
.wf-content{padding:0 0 18px;min-width:0;flex:1}
.wf-kicker{font-size:10px;letter-spacing:1px;font-weight:800;color:#4e6692;margin:2px 0 8px;text-transform:uppercase}
.wf-heading{font:800 16px Manrope,sans-serif;letter-spacing:-.5px;color:#1a2842}
.wf-box{display:flex;align-items:center;gap:10px;background:#f7f9fc;border:1px solid #e5e9f0;border-radius:11px;padding:10px 12px;margin-top:11px;justify-content:space-between;flex-wrap:wrap}
.wf-box strong{display:block;font-size:12px;color:#1f2d48}
.wf-box small{display:block;font-size:11px;color:#768499;margin-top:4px;line-height:1.45}
.wf-tags{display:flex;flex-wrap:wrap;gap:5px;margin-top:11px}
.wf-tags span{font-size:10px;border:1px solid #d9e0eb;border-radius:100px;background:#f5f7fb;color:#54657f;padding:5px 8px;font-weight:700}
.wf-complete{font-size:10px;background:#e7edf6;color:#30518f;padding:7px 8px;border-radius:7px;font-weight:800}
.wf-bottom{border-top:1px solid #e7edf8;padding-top:14px;margin-top:2px;font-size:11px;font-weight:800;color:#667894}
.bubble{border-radius:14px;padding:10px 12px;font-size:12.5px;line-height:1.5;margin-top:10px;max-width:92%}
.bubble.in{background:#f3f6fb;border:1px solid #e5e9f0;color:#33425d}
.bubble.out{background:#13213f;color:#e8eef8;margin-left:auto}
.bubble small{display:block;font-size:10px;opacity:.6;margin-top:4px}
.audiencegrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.audiencecard{background:#fff;border:1px solid #dbe6f7;border-radius:20px;padding:26px;box-shadow:0 10px 35px #132e5a0d;transition:transform .25s,box-shadow .25s,border-color .25s;display:flex;flex-direction:column;gap:12px;min-width:0}
.audiencecard:hover{transform:translateY(-4px);box-shadow:0 16px 45px #132e5a14;border-color:#b8c5d9}
.audiencetag{display:inline-flex;align-items:center;justify-content:center;align-self:flex-start;height:28px;min-width:28px;padding:0 10px;border-radius:999px;background:#e7f0ff;color:#3158a5;font-size:11px;font-weight:800;letter-spacing:.04em;text-transform:uppercase}
.audiencecard h3{font:800 24px Manrope,sans-serif;letter-spacing:-.04em;margin:4px 0 0;color:#1a2842}
.audiencecard > p{margin:0;color:#68778f;line-height:1.65;font-size:15px}
.links{display:flex;flex-wrap:wrap;gap:8px;margin-top:auto;padding-top:6px}
.links a{font-size:12px;font-weight:700;color:var(--accent);border:1px solid #d3ddef;border-radius:100px;padding:7px 12px;background:#f7f9fd}
.links a:hover{border-color:var(--accent)}
.chips{display:grid;gap:10px}
.chip{display:flex;align-items:center;gap:10px;padding:15px 16px;border-radius:12px;background:#fff;border:1px solid #dee4ee;color:#263755;font:700 15px Manrope,sans-serif}
.chip small{font-size:10px;color:#6a7d99;font-weight:800}
.chip span{margin-left:auto;color:#6d83a5}
.callout{margin-top:28px;display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap;padding:30px;border-radius:20px;background:#fff;border:1px solid #e0e8f6}
.callout h3{font:800 22px Manrope,sans-serif;letter-spacing:-.6px;margin:0 0 6px}
.callout p{margin:0;color:var(--muted);line-height:1.6}
.stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;border-top:1px solid #e7edf8;padding-top:16px;margin-top:auto}
.stat b{display:block;font:800 22px Manrope,sans-serif;letter-spacing:-.6px;color:var(--ink)}
.stat span{display:block;font-size:12px;color:var(--muted);line-height:1.35;margin-top:2px}
.index-list{display:grid;gap:14px}
.index-item{display:flex;align-items:center;justify-content:space-between;gap:20px;background:#fff;border:1px solid #e0e8f6;border-radius:20px;padding:26px 30px;transition:transform .3s ease,border-color .3s ease}
.index-item:hover{transform:translateY(-3px);border-color:#abc4f4}
.index-item h3{font:800 24px Manrope,sans-serif;letter-spacing:-.8px;margin:6px 0 6px}
.index-item p{margin:0;color:var(--muted);line-height:1.6}
.index-item .arr{font-size:22px;color:var(--accent)}
.cta{background:linear-gradient(125deg,#dfe5f0 0%,#f2f5fa 58%,#d2dbe9 100%);padding:105px 0}
.cta h2{font:800 clamp(40px,6vw,80px)/1.08 Manrope,sans-serif;letter-spacing:-.07em;margin:18px 0 27px;max-width:980px}
.cta p{font-size:18px;line-height:1.6;max-width:650px;color:#52637f;margin:0}
.alt{margin-top:22px;font-size:14px;color:#52637f}
.alt a{font-weight:700;color:var(--ink);border-bottom:1px solid #bec9da}
footer{padding:34px 0;background:var(--night);color:#cdd7e8}
footer .wrap{display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap}
footer span{opacity:.7;font-size:13px}
footer .logo b{color:#7f9bd0}
.flinks{display:flex;flex-wrap:wrap;gap:8px 20px;font-size:13px}
.flinks a{opacity:.75}
.flinks a:hover{opacity:1}
.preview{position:fixed;bottom:19px;right:19px;z-index:10;background:#f9fbff;border:1px solid #c9d3e1;box-shadow:0 7px 26px #16294d18;border-radius:12px;color:#5a6a84;padding:12px 16px;font-size:12px;font-weight:700}
.preview b{display:block;color:#3158a5}
@media(max-width:900px){
.herogrid{grid-template-columns:1fr;gap:36px}
.workflow-visual{justify-self:start;max-width:590px}
.steps.four{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media(max-width:850px){
.wrap{width:calc(100% - 36px)}
.navlinks{gap:15px}
.navlinks .btn{padding:13px 15px}
.hero{padding:64px 0 70px}
.hero h1{font-size:clamp(40px,10vw,64px)}
.lead{font-size:17px}
.section,.cta{padding:75px 0}
.sectionhead{display:block}
.sectionhead p{margin-top:16px}
.cards,.cards.two,.steps,.steps.four,.showcasegrid,.problemsgrid,.audiencegrid{grid-template-columns:1fr}
.problemsgrid{gap:36px}
.showcasegrid{gap:36px}
.steps{margin-top:36px}
}
@media(max-width:600px){
.navlinks>a:not(.btn){display:none}
.card,.audiencecard{padding:24px}
.doorwhiz-demo{padding:22px;min-height:335px}
.workflow-visual{padding:17px 14px}
.stats{grid-template-columns:repeat(3,minmax(0,1fr))}
.callout{padding:24px}
.index-item{padding:22px}
.preview{bottom:10px;right:10px;font-size:10px;padding:9px 12px}
.btn{white-space:normal;text-align:center}
}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{transition:none!important;scroll-behavior:auto!important}}
"""

SCRIPT = r"""
<script>
/* Contact settings: change them here. Calendly is the main call to action. */
(function () {
  var TECHBUILD = {
    CALENDLY_URL: '%CAL%',
    EMAIL: 'hello@techbuild.ai',      /* placeholder until the final inbox is confirmed */
    WHATSAPP_NUMBER: '1XXXXXXXXXX',   /* placeholder: digits only with country code */
    SOURCE_LABEL: 'TechBuild.ai website'
  };
  /* Referral link: ?ref=<code> is kept and added to every contact link. */
  var KEY = 'techbuild_ref';
  function clean(v) { return String(v || '').trim().replace(/[^A-Za-z0-9_.-]/g, '').slice(0, 40); }
  var ref = '';
  try { ref = clean(new URLSearchParams(location.search).get('ref')); } catch (e) {}
  if (ref) { try { localStorage.setItem(KEY, ref); } catch (e) {} }
  else { try { ref = clean(localStorage.getItem(KEY)); } catch (e) {} }
  var lines = '\n\n---\nSource: ' + TECHBUILD.SOURCE_LABEL + (ref ? '\nReferral code: ' + ref : '');
  var cal = ref ? TECHBUILD.CALENDLY_URL + '?utm_source=website&utm_medium=referral&utm_content=' + encodeURIComponent(ref) : TECHBUILD.CALENDLY_URL;
  var wa = (/^\d{8,15}$/.test(TECHBUILD.WHATSAPP_NUMBER) ? 'https://wa.me/' + TECHBUILD.WHATSAPP_NUMBER : 'https://wa.me/') +
    '?text=' + encodeURIComponent("Hi TechBuild.ai, I saw your website and I'd like to know more." + lines);
  var mail = 'mailto:' + TECHBUILD.EMAIL + '?subject=' + encodeURIComponent('Website inquiry' + (ref ? ' · ref ' + ref : '')) +
    '&body=' + encodeURIComponent("Hi TechBuild.ai,\n\nI'd like to know more about..." + lines);
  document.querySelectorAll('[data-cal]').forEach(function (a) { a.href = cal; });
  document.querySelectorAll('[data-wa]').forEach(function (a) { a.href = wa; });
  document.querySelectorAll('[data-mail]').forEach(function (a) { a.href = mail; });
  document.querySelectorAll('[data-email-text]').forEach(function (el) { el.textContent = TECHBUILD.EMAIL; });
  if (ref) document.querySelectorAll('a[data-page]').forEach(function (a) {
    a.href = a.getAttribute('href').split('?')[0] + '?ref=' + encodeURIComponent(ref);
  });
  window.TechBuildPages = { ref: ref, calendly: cal };
})();
</script>
""".replace("%CAL%", CAL)


def head(title, desc):
    return f"""<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#f5f7fb">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
"""


def header(current):
    on = ' class="on" aria-current="page"'
    tabs = "\n".join(
        f'    <a href="{f}" data-page{on if f == current else ""}>{label}</a>'
        for f, label, _ in PAGES)
    return f"""<!-- HEADER (matches techbuild.ai) -->
<header class="wrap">
  <nav>
    <a href="{HOME}" class="logo" aria-label="TechBuild.ai home">techbuild<b>.</b></a>
    <div class="navlinks">
      <a href="{HOME}#agents">Our Agents</a>
      <a href="{GUIDE}">AI Field Guide</a>
      <a href="{CAL}" class="btn" data-cal target="_blank" rel="noopener">Book a Discovery Call &#8599;</a>
    </div>
  </nav>
</header>
<!-- PAGES BAR: links between the new pages -->
<div class="pagesbar" aria-label="More from TechBuild.ai">
  <div class="wrap">
{tabs}
  </div>
</div>
"""


def cta(title="There&rsquo;s probably a better way to do that.",
        text="Tell us what&rsquo;s slowing your team down. We&rsquo;ll explore whether a focused solution can help."):
    return f"""<!-- CALL TO ACTION -->
<section class="cta" id="contact">
  <div class="wrap">
    <p class="eyebrow">Let&rsquo;s build something useful</p>
    <h2>{title}</h2>
    <p>{text}</p>
    <div class="actions">
      <a href="{CAL}" class="btn" data-cal target="_blank" rel="noopener">Book a 30-minute workflow call</a>
    </div>
    <p class="alt">Prefer to write? <a href="#" data-wa target="_blank" rel="noopener">WhatsApp</a> &middot; <a href="#" data-mail data-email-text>hello@techbuild.ai</a></p>
  </div>
</section>
"""


def footer():
    links = " ".join(f'<a href="{f}" data-page>{label}</a>' for f, label, _ in PAGES)
    return f"""<!-- FOOTER (matches techbuild.ai) -->
<footer>
  <div class="wrap">
    <a href="{HOME}" class="logo">techbuild<b>.</b></a>
    <div class="flinks">{links}</div>
    <span>Custom AI agents &amp; automations for distributors, manufacturers &amp; the trades.</span>
  </div>
</footer>
<a href="index.html" class="preview">Preview<b>New pages for techbuild.ai</b></a>
"""


def page(fname, title, desc, body):
    html = head(title, desc) + header(fname) + "<main>\n" + body + "</main>\n" + footer() + SCRIPT + "</body>\n</html>\n"
    (ROOT / fname).write_text(html)


def hero(eyebrow, h1, lead, visual="", second=None):
    second = second or ("#more", "See how it works")
    grid = "herogrid" if visual else "herogrid solo"
    return f"""<!-- HERO -->
<section class="hero">
  <div class="wrap {grid}">
    <div>
      <p class="eyebrow">{eyebrow}</p>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
      <div class="actions">
        <a href="{CAL}" class="btn" data-cal target="_blank" rel="noopener">Book a 30-minute workflow call</a>
        <a href="{second[0]}" class="btn out"{' data-page' if second[0].endswith('.html') else ''}>{second[1]} &#8599;</a>
      </div>
    </div>
{visual}
  </div>
</section>
"""


def wf(label, steps, bottom):
    parts = []
    for i, (kicker, heading, inner, active) in enumerate(steps):
        last = i == len(steps) - 1
        parts.append(f"""      <div class="wf-step{' is-active' if active else ''}">
        <div class="wf-rail"><span class="wf-symbol">{'&#10003;' if active else i + 1}</span>{'' if last else '<span class="wf-connector"></span>'}</div>
        <div class="wf-content"><p class="wf-kicker">{kicker}</p><div class="wf-heading">{heading}</div>{inner}</div>
      </div>""")
    return f"""    <div class="workflow-visual" aria-hidden="true">
      <div class="workflow-top"><span class="wf-live"><span class="wf-dot"></span>{label}</span><span class="wf-sample">Illustrative example</span></div>
{chr(10).join(parts)}
      <div class="wf-bottom"><span>{bottom}</span></div>
    </div>"""


def checks(items):
    return '<ul class="checks">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


# ---------------------------------------------------------------- 1. Ready-made
ready_visual = wf("AI Receptionist in action", [
    ("01 · Incoming call", "Call at 7:42 PM, after hours",
     '<div class="wf-box"><div><strong>New caller</strong><small>Asks about availability and wants an appointment</small></div></div>', False),
    ("02 · Answered", "Answers, books, takes a message",
     '<div class="wf-tags"><span>Answers questions</span><span>Books into your calendar</span><span>Transfers when needed</span></div>', False),
    ("03 · Summary ready", "Call summary sent to your team",
     '<div class="wf-box"><div><strong>Who called · what they needed · what was agreed</strong><small>Recording and notes attached</small></div><span class="wf-complete">&#10003; Booked</span></div>', True),
], "No missed calls. No busy signal.")

ready = hero(
    "Ready-made systems",
    "Proven systems. <em>Set up for your business.</em>",
    "No need to start from zero. These systems already run in production for real businesses, so small businesses and nonprofits get proven tools without a custom build. We set them up with your name, your data and your rules, connect them to your phone line or WhatsApp, and support them with the same team.",
    ready_visual, ("#systems", "See the systems")) + f"""
<!-- SYSTEMS -->
<section class="section" id="systems">
  <div class="wrap">
    <div class="sectionhead">
      <div><p class="kicker">Ready-made systems</p><h2>Systems already in production, <em>ready to set up for you.</em></h2></div>
      <p>Each one is adapted to your business and supported by the same team. See it working before you decide.</p>
    </div>
    <div class="cards two">
      <article class="card">
        <span class="num">01 / Live demo available</span>
        <h3>AI Receptionist</h3>
        <p class="for">For small businesses and nonprofits that miss calls: offices, services, real estate, clinics, community organizations.</p>
        <p>A phone line and WhatsApp number that answers with a natural voice, in English and Spanish. It answers questions, books appointments, takes messages and transfers the call to your team when needed.</p>
        {checks(["Answers 24/7, several calls at once, never a busy signal", "Books into your calendar", "A summary of every call: who called, what they needed, what was agreed", "Doesn&rsquo;t make things up: if it doesn&rsquo;t know, it takes a message"])}
      </article>
      <article class="card">
        <span class="num">02 / For WhatsApp-first businesses</span>
        <h3>WhatsApp Orders and Bookings</h3>
        <p class="for">For bakeries, food, florists and any service that works by appointment.</p>
        <p>Your customers order or book on WhatsApp, the way they already talk to you. Every order and appointment lands organized in one place instead of getting lost in chats.</p>
        {checks(["Orders and appointments over WhatsApp", "Everything organized in one place", "Works on the WhatsApp your customers already use"])}
      </article>
    </div>
    <p class="note">Plans depend on your volume and setup. We send a short written proposal after the demo.</p>
  </div>
</section>

<!-- HOW SETUP WORKS -->
<section class="section tint" id="more">
  <div class="wrap">
    <p class="kicker">How it works</p>
    <h2>From demo to live, <em>without starting from scratch.</em></h2>
    <ol class="steps">
      <li class="step"><b>01 &mdash; SEE IT</b><h3>Try it live</h3><p>We show you the system working on a case close to yours, so you can judge it before deciding anything.</p></li>
      <li class="step"><b>02 &mdash; SET UP</b><h3>Your name, data and rules</h3><p>We adapt it to your business: your phone number or WhatsApp, your hours, your answers and what needs your approval.</p></li>
      <li class="step"><b>03 &mdash; RUN</b><h3>Live and supported</h3><p>We go live, train your team and keep supporting it with monthly maintenance from the same team.</p></li>
    </ol>
  </div>
</section>
""" + cta("Want to hear it answer your calls?", "Book a 30-minute workflow call and we&rsquo;ll show you the system that fits your business, working live.")

page("ready-made-systems.html", "Ready-made Systems | TechBuild.ai",
     "Ready-made systems already in production: AI Receptionist and WhatsApp orders and bookings, set up for your business by TechBuild.ai.", ready)

# ---------------------------------------------------------------- 2. AI assistant
ai_visual = f"""    <div class="workflow-visual" aria-hidden="true">
      <div class="workflow-top"><span class="wf-live"><span class="wf-dot"></span>WhatsApp &middot; 11:48 PM</span><span class="wf-sample">Illustrative example</span></div>
      <div class="bubble in">Hi, can you tell me where order 3381 is, and send a quote for 12 more door closers?<small>Customer &middot; project manager</small></div>
      <div class="bubble out">Order 3381 left the warehouse today and arrives tomorrow. I sent your quote request to the team for approval, so you&rsquo;ll have it first thing in the morning.<small>Assistant &middot; 11:48 PM</small></div>
      <div class="wf-box" style="margin-top:16px"><div><strong>Approval needed &middot; Quote: 12 door closers</strong><small>Drafted from the price list. Approve, edit or decline.</small></div><span class="wf-complete">Waiting for you</span></div>
      <div class="wf-bottom" style="margin-top:16px"><span>Answered at night. Nothing promised without you.</span></div>
    </div>"""

ai = hero(
    "AI assistant 24/7",
    "An assistant that answers 24/7. <em>And knows when to ask you.</em>",
    "Customers send changes and questions at 1 AM. The assistant answers the simple things right away and sends anything that commits your business to your phone for approval. For a contractor, a small business or a nonprofit with a small team.",
    ai_visual) + f"""
<!-- HOW IT WORKS -->
<section class="section" id="more">
  <div class="wrap">
    <div class="sectionhead">
      <div><p class="kicker">How it works</p><h2>Fast answers for customers. <em>Control for you.</em></h2></div>
      <p>By WhatsApp, phone or email, day or night, weekends included. A person always stays in control of what matters.</p>
    </div>
    <ol class="steps four">
      <li class="step"><b>01</b><h3>A customer writes or calls</h3><p>Any time, on the channels they already use.</p></li>
      <li class="step"><b>02</b><h3>It handles the simple things</h3><p>Status updates, hours, documents, common questions and messages, answered and logged.</p></li>
      <li class="step key"><b>03</b><h3>Commitments go to you</h3><p>Prices, quotes, meetings and payments are never promised on their own. They go to your phone first.</p></li>
      <li class="step"><b>04</b><h3>You approve, edit or decline</h3><p>The assistant follows through with the customer and keeps the full history.</p></li>
    </ol>
  </div>
</section>

<!-- WHAT IT HANDLES -->
<section class="section tint">
  <div class="wrap problemsgrid">
    <div>
      <p class="kicker">Where it helps</p>
      <h2>The questions that <em>eat your day.</em></h2>
      <p class="intro">Most messages are the same few questions. The assistant answers those, and leaves you the decisions.</p>
    </div>
    <ul class="problem-list">
      <li class="problem"><small>01</small><span>Order and delivery status<em>Answered from your system, not from memory.</em></span></li>
      <li class="problem"><small>02</small><span>Hours, documents and common questions<em>Consistent answers, any time of day.</em></span></li>
      <li class="problem"><small>03</small><span>Quote and change requests<em>Captured, drafted and sent to you for approval.</em></span></li>
      <li class="problem"><small>04</small><span>Messages and follow-ups<em>Logged per customer with the full conversation history.</em></span></li>
    </ul>
  </div>
</section>

<!-- PRINCIPLES -->
<section class="section">
  <div class="wrap">
    <p class="kicker">Built to be trusted</p>
    <h2>It helps your customers. <em>It never speaks for you.</em></h2>
    <div class="cards">
      <article class="card"><span class="num">01</span><h3>A person in control</h3><p>Anything that commits your business waits for your OK. You approve, edit or decline from your phone.</p></article>
      <article class="card"><span class="num">02</span><h3>Full history</h3><p>Every conversation is saved per customer, so your team picks up exactly where the assistant left off.</p></article>
      <article class="card"><span class="num">03</span><h3>Your number, your tools</h3><p>Works with the phone number and tools you already use, or new ones we set up for you.</p></article>
    </div>
  </div>
</section>
""" + cta("Stop losing the messages that come in after hours.", "Book a 30-minute workflow call and we&rsquo;ll show you the assistant answering a case like yours.")

page("ai-assistant.html", "AI Assistant 24/7 | TechBuild.ai",
     "An AI assistant that answers your customers 24/7 on WhatsApp, phone or email, and sends anything that commits your business to you for approval.", ai)

# ---------------------------------------------------------------- 3. Custom systems
custom_visual = wf("Custom system in action", [
    ("01 · Before", "Spreadsheets and an old system",
     '<div class="wf-box"><div><strong>Quotes, orders and inventory in different places</strong><small>The same data typed two or three times</small></div></div>', False),
    ("02 · Connected", "One platform, built around your process",
     '<div class="wf-tags"><span>Quotes</span><span>Orders</span><span>Inventory</span><span>Customers</span><span>Reports</span></div>', False),
    ("03 · Running", "Your operation in one place",
     '<div class="wf-box"><div><strong>Role-based access &middot; daily backups</strong><small>Grows one module at a time</small></div><span class="wf-complete">&#10003; Live</span></div>', True),
], "Less re-typing. Fewer errors.")

custom = hero(
    "Custom systems &amp; automations",
    "When the spreadsheet, or the old system, <em>can&rsquo;t keep up.</em>",
    "We start with the process that costs you the most today and build around how your team really works: platforms, portals, apps and the automations that connect them. Then we grow it one module at a time, whether you&rsquo;re a manufacturer, a small business or a nonprofit.",
    custom_visual, ("#build", "What we build")) + f"""
<!-- WHAT WE BUILD -->
<section class="section" id="build">
  <div class="wrap">
    <div class="sectionhead">
      <div><p class="kicker">What we build</p><h2>Software that fits <em>how you already work.</em></h2></div>
      <p>Design, development, integrations and support from one team that answers you directly.</p>
    </div>
    <div class="cards">
      <article class="card"><span class="num">01</span><h3>Web platforms and dashboards</h3><p>Your whole operation in one place: quotes, orders, customers, inventory, reports and role-based access.</p></article>
      <article class="card"><span class="num">02</span><h3>Integrations and modernization</h3><p>We connect your accounting, inventory and shipping, or move you off the system nobody wants to touch, data included.</p></article>
      <article class="card"><span class="num">03</span><h3>Customer and partner portals</h3><p>A place where customers, dealers or members check status, documents and history without calling you.</p></article>
      <article class="card"><span class="num">04</span><h3>iOS and Android apps</h3><p>Apps for your customers or your field team, published in the stores and connected to your system.</p></article>
      <article class="card"><span class="num">05</span><h3>Payments and recurring billing</h3><p>Card payments, subscriptions, renewal links and receipts, with reconciliation that doesn&rsquo;t depend on a spreadsheet.</p></article>
      <article class="card"><span class="num">06</span><h3>Support and maintenance</h3><p>Monitoring, backups, security updates and improvements, month after month, from the team that built it.</p></article>
    </div>
  </div>
</section>

<!-- AUTOMATIONS -->
<section class="section tint" id="automations">
  <div class="wrap problemsgrid">
    <div>
      <p class="kicker">Automations</p>
      <h2>The repetitive work, <em>handled.</em></h2>
      <p class="intro">Automations connect the tools you already have and take the copy-paste out of your day. A person stays in control of anything that matters.</p>
    </div>
    <ul class="problem-list">
      <li class="problem"><small>01</small><span>Incoming documents and requests<em>Read, organized and turned into a draft ready to review.</em></span></li>
      <li class="problem"><small>02</small><span>Data that lives in two places<em>Synced between systems so nobody types it twice.</em></span></li>
      <li class="problem"><small>03</small><span>Follow-ups and reminders<em>Sent on time, with the history saved.</em></span></li>
      <li class="problem"><small>04</small><span>Reports nobody has time to build<em>Generated from your data, when you need them.</em></span></li>
    </ul>
  </div>
</section>

<!-- WHY MODERNIZE -->
<section class="section" id="more">
  <div class="wrap">
    <div class="sectionhead">
      <div><p class="kicker">Why modernize</p><h2>Old systems don&rsquo;t fail all at once. <em>They just get harder every year.</em></h2></div>
      <p>The longer a business grows on top of an old system, the more data, workarounds and people depend on it, and the bigger the job of replacing it later.</p>
    </div>
    <div class="cards two">
      <article class="card"><span class="num">Security</span><h3>Updates stop, risks stay</h3><p>Software that no longer gets updates stays exposed. We build with role-based access, short sessions, access logs and daily backups from day one.</p></article>
      <article class="card"><span class="num">Maintenance</span><h3>Fewer people can fix it</h3><p>Every change takes longer and depends on someone who may not be around tomorrow.</p></article>
      <article class="card"><span class="num">Cost of waiting</span><h3>Later costs more</h3><p>Changing a system later costs far more than doing it now. Moving early is cheaper, calmer and done on your schedule.</p></article>
      <article class="card"><span class="num">Nothing connects</span><h3>The same data, typed twice</h3><p>Old systems don&rsquo;t talk to new tools, so people re-type the same data, and errors and delays come with it.</p></article>
    </div>
    <div class="callout">
      <div><h3>Already have a system? We start by reviewing it.</h3><p>We look at the code, the data and the setup, then tell you in writing what to keep, connect, modernize or replace.</p></div>
      <a href="{CAL}" class="btn" data-cal target="_blank" rel="noopener">Book a 30-minute workflow call</a>
    </div>
  </div>
</section>

<!-- PROCESS -->
<section class="section tint">
  <div class="wrap">
    <p class="kicker">How we work</p>
    <h2>See it working <em>before you decide.</em></h2>
    <ol class="steps">
      <li class="step"><b>01 &mdash; DISCOVER</b><h3>Find the bottleneck</h3><p>We learn your processes, show you a working demo and send a clear written proposal: scope, milestones and timeline.</p></li>
      <li class="step"><b>02 &mdash; BUILD</b><h3>Make it fit</h3><p>We build around your real workflow and existing tools, in short milestones you can try from the start.</p></li>
      <li class="step"><b>03 &mdash; DEPLOY</b><h3>Put it to work</h3><p>We launch, train your team and keep supporting it. You own the code and the data.</p></li>
    </ol>
  </div>
</section>
""" + cta()

page("custom-systems.html", "Custom Systems & Automations | TechBuild.ai",
     "Custom web platforms, portals, apps, payments and automations built around how your team works, from TechBuild.ai.", custom)

# ---------------------------------------------------------------- 4. Industries
ind_visual = """    <div class="chips" aria-label="Industries">
      <a class="chip" href="#contractors"><small>01</small>Specialty contractors &amp; trades<span>&#8594;</span></a>
      <a class="chip" href="#distributors"><small>02</small>Distributors<span>&#8594;</span></a>
      <a class="chip" href="#manufacturers"><small>03</small>Manufacturers<span>&#8594;</span></a>
      <a class="chip" href="#organizations"><small>04</small>Nonprofits &amp; community organizations<span>&#8594;</span></a>
      <a class="chip" href="#small-business"><small>05</small>Small businesses<span>&#8594;</span></a>
    </div>"""


def links(items):
    return '<div class="links">' + "".join(f'<a href="{h}" data-page>{t}</a>' for h, t in items) + "</div>"


ind = hero(
    "Industries",
    "Built for the people who build. <em>And for small businesses and nonprofits too.</em>",
    "Purpose-built AI and software for the teams moving products, projects and operations forward: specialty contractors, distributors and manufacturers, plus the small businesses and nonprofit organizations that need the same tools without a big IT team.",
    ind_visual, ("#more", "Find your industry")) + f"""
<!-- INDUSTRIES -->
<section class="section" id="more">
  <div class="wrap">
    <div class="sectionhead">
      <div><p class="kicker">Who we work with</p><h2>Deep industry focus. <em>Real-world impact.</em></h2></div>
      <p>We start with the workflow that slows your team down and build the right solution around it.</p>
    </div>
    <div class="audiencegrid">
      <article class="audiencecard" id="contractors">
        <span class="audiencetag">01 / Specialty trades</span>
        <h3>Specialty contractors &amp; trades</h3>
        <p>Takeoffs, quotes, submittals and field updates spread across PDFs, emails and spreadsheets.</p>
        {checks(["Door and hardware schedules turned into structured takeoffs", "Repetitive quoting and paperwork handled faster", "Job status and updates in one place"])}
        {links([("demos.html", "See DoorWhiz"), ("custom-systems.html", "Custom systems")])}
      </article>
      <article class="audiencecard" id="distributors">
        <span class="audiencetag">02 / Distribution</span>
        <h3>Distributors</h3>
        <p>Purchase orders, lead times, inventory and customer questions that keep the team on the phone.</p>
        {checks(["Incoming purchase orders turned into order drafts to review", "Lead times and product data in one place to check", "Order status answered 24/7, quotes sent to you for approval"])}
        {links([("demos.html", "Lead-time dashboard"), ("ai-assistant.html", "AI assistant 24/7")])}
      </article>
      <article class="audiencecard" id="manufacturers">
        <span class="audiencetag">03 / Manufacturing</span>
        <h3>Manufacturers</h3>
        <p>Product data, orders and reports scattered across systems that don&rsquo;t talk to each other.</p>
        {checks(["Documents and requests read and organized automatically", "Systems connected so nobody re-types the same data", "Messy data turned into reports your team can act on"])}
        {links([("custom-systems.html", "Custom systems &amp; automations")])}
      </article>
      <article class="audiencecard" id="organizations">
        <span class="audiencetag">04 / Nonprofits</span>
        <h3>Nonprofits &amp; community organizations</h3>
        <p>Volunteers, requests, donors and members managed by hand between lists, chats and calls, by a small team doing a lot.</p>
        {checks(["Volunteer coordination with an app, WhatsApp and an AI phone line", "Requests answered 24/7 and routed to the right person", "Donors, members and recurring giving in one place, without spreadsheets"])}
        {links([("demos.html#work", "See the volunteer network"), ("custom-systems.html", "Custom systems")])}
      </article>
      <article class="audiencecard" id="small-business">
        <span class="audiencetag">05 / Small business</span>
        <h3>Small businesses</h3>
        <p>Missed calls, orders lost in chats and bookings handled one message at a time. You don&rsquo;t need an IT department to fix it.</p>
        {checks(["Calls answered 24/7 with a summary of every call", "Orders and bookings over WhatsApp, organized in one place", "Ready-made systems adapted to your business"])}
        {links([("ready-made-systems.html", "Ready-made systems"), ("ai-assistant.html", "AI assistant 24/7")])}
      </article>
      <article class="audiencecard" style="justify-content:center">
        <span class="audiencetag">Not listed?</span>
        <h3>Your industry, your workflow</h3>
        <p>If your team spends hours on repetitive work, there&rsquo;s probably a better way to do it. Tell us what&rsquo;s slowing you down.</p>
        <div class="links"><a href="{CAL}" data-cal target="_blank" rel="noopener">Book a 30-minute workflow call</a></div>
      </article>
    </div>
  </div>
</section>

<!-- WHERE AI HELPS -->
<section class="section tint">
  <div class="wrap problemsgrid">
    <div>
      <p class="kicker">Where AI helps</p>
      <h2>Real problems. <em>Useful solutions.</em></h2>
      <p class="intro">You don&rsquo;t need a massive AI transformation. You need the right solution to a workflow that&rsquo;s slowing your business down.</p>
    </div>
    <ul class="problem-list">
      <li class="problem"><small>01</small><span>Processing incoming documents and requests</span></li>
      <li class="problem"><small>02</small><span>Finding answers in scattered information</span></li>
      <li class="problem"><small>03</small><span>Repetitive quoting and administrative tasks</span></li>
      <li class="problem"><small>04</small><span>Connecting teams, tools and workflows</span></li>
      <li class="problem"><small>05</small><span>Turning messy data into useful decisions</span></li>
    </ul>
  </div>
</section>
""" + cta()

page("industries.html", "Industries | TechBuild.ai",
     "AI and software for specialty contractors, distributors, manufacturers, small businesses and nonprofit organizations.", ind)

# ---------------------------------------------------------------- 5. Demos & work
cases = [
    ("AI phone line · App · WhatsApp", "Volunteer roadside assistance network",
     "Before: volunteers for flat tires, batteries, lockouts and fuel were coordinated by hand over chats and calls.",
     "Built: an app for requesters and volunteers with a live map, a WhatsApp assistant and an AI phone line that create requests on their own, and a control panel with alerts.",
     [("600+", "people registered"), ("135", "assists completed in two months"), ("43", "calls handled start to finish")]),
]
case_html = "\n".join(f"""      <article class="card">
        <span class="num">{lab}</span>
        <h3>{t}</h3>
        <p>{b}</p>
        <p>{bu}</p>
        <div class="stats">{''.join(f'<div class="stat"><b>{n}</b><span>{s}</span></div>' for n, s in st)}</div>
      </article>""" for lab, t, b, bu, st in cases)

demos = hero(
    "Demos &amp; work",
    "See it working. <em>Before you decide.</em>",
    "In many industries people don&rsquo;t believe what AI can do until they see it. So we show you first: tools we built that are live today, and a system our team runs every day for real users.",
    "", ("#doorwhiz", "Explore our agents")) + f"""
<!-- DOORWHIZ -->
<section class="section showcase" id="doorwhiz">
  <div class="wrap showcasegrid">
    <div>
      <p class="kicker">Live agent &middot; Division 08</p>
      <h2>Meet DoorWhiz.</h2>
      <p>Built for the door, frame and hardware industry. DoorWhiz turns door and hardware schedules into a structured Excel takeoff, reading text-based PDFs, asking for clarification where needed, and flagging open items for review.</p>
      {checks(["Works on door schedules and hardware schedules, combined or separate files", "Asks the questions it can&rsquo;t answer on its own", "Returns a formatted Excel workbook with Open Items first", "Built by a working DFH estimator, for commercial door, frame and hardware estimators"])}
      <div class="actions"><a href="https://dfh-takeoff-production.up.railway.app/" class="btn lime" target="_blank" rel="noopener">Explore DoorWhiz &#8599;</a></div>
      <p class="small">Opens the hosted DoorWhiz application in a new tab.</p>
    </div>
    <a class="doorwhiz-demo" href="https://dfh-takeoff-production.up.railway.app/" target="_blank" rel="noopener" aria-label="Explore DoorWhiz">
      <div class="dw-top"><span class="dw-icon">D<span>W</span></span><span class="dw-live"><span class="dw-light"></span>LIVE AGENT &middot; DIVISION 08</span></div>
      <div>
        <div class="dw-title">Door<span>Whiz</span></div>
        <div class="dw-subtitle">From schedules to takeoff.</div>
        <div class="dw-path"><span>Upload PDFs</span><span class="dw-arr">&#8594;</span><span>Resolve questions</span><span class="dw-arr">&#8594;</span><span>Export Excel</span></div>
      </div>
      <div class="dw-bottom"><span>Purpose-built for DFH estimating</span><strong>Explore agent &#8599;</strong></div>
    </a>
  </div>
</section>

<!-- LEAD-TIME DASHBOARD -->
<section class="section tint" id="lead-times">
  <div class="wrap showcasegrid" style="color:var(--ink)">
    <a class="lt-card" href="https://dfh-dashboard.vercel.app/" target="_blank" rel="noopener" aria-label="Explore the lead-time dashboard">
      <div class="lt-top"><span>DFH &middot; MANUFACTURER LEAD TIMES</span><span>&#8599;</span></div>
      <div class="lt-rows" aria-hidden="true">
        <div class="lt-row">Manufacturer A<i style="max-width:200px"></i><span>Lead time</span></div>
        <div class="lt-row">Manufacturer B<i style="max-width:175px"></i><span>Lead time</span></div>
        <div class="lt-row">Manufacturer C<i style="max-width:160px"></i><span>Lead time</span></div>
      </div>
      <div class="lt-foot">Multiple manufacturers. One place to check.</div>
    </a>
    <div>
      <p class="kicker">Lead-time dashboard</p>
      <h2>Manufacturer lead times. <em>All in one place.</em></h2>
      <p class="intro" style="max-width:none">Instead of searching through different DFH manufacturer sources for product-line lead times, this dashboard brings the information together in one place, helping project managers, purchasing, and ordering teams reduce repetitive lookups.</p>
      {checks(["Read automatically from manufacturers&rsquo; published lead-time sheets", "Wood doors, hollow metal doors and frames, hardware and specialty", "Quick-ship programs highlighted, searchable by manufacturer, brand or product line"])}
      <div class="actions"><a href="https://dfh-dashboard.vercel.app/" class="btn" target="_blank" rel="noopener">Explore Lead-Time Dashboard &#8599;</a></div>
    </div>
  </div>
</section>

<!-- MORE WORK -->
<section class="section" id="work">
  <div class="wrap">
    <div class="sectionhead">
      <div><p class="kicker">More work from the team</p><h2>Systems already working <em>today.</em></h2></div>
      <p>Not mockups: a real system in production, with real users, that our team built and supports every day. Client names are kept private.</p>
    </div>
    <div class="cards two">
{case_html}
      <article class="card" style="justify-content:center">
        <span class="num">Your case</span>
        <h3>Want to see one working?</h3>
        <p>We show you a live system close to your case, so you can judge it with your own eyes before deciding anything.</p>
        <div class="foot"><a href="{CAL}" class="btn" data-cal target="_blank" rel="noopener">Book a 30-minute workflow call</a></div>
      </article>
    </div>
  </div>
</section>
""" + cta()

page("demos.html", "Demos & Work | TechBuild.ai",
     "DoorWhiz, the DFH lead-time dashboard and a volunteer assistance network built and supported by the TechBuild.ai team.", demos)

# ---------------------------------------------------------------- Option: simple home
simple = f"""<!-- HERO -->
<section class="hero">
  <div class="wrap herogrid solo">
    <div>
      <p class="eyebrow">Practical AI. Real business impact.</p>
      <h1>AI built around your business. <em>Not the other way around.</em></h1>
      <p class="lead">We build AI agents, automations and custom software for the work that slows your team down, then stay on to support it. Anything that commits your business waits for your OK.</p>
      <div class="actions">
        <a href="{CAL}" class="btn" data-cal target="_blank" rel="noopener">Book a 30-minute workflow call</a>
        <a href="#work" class="btn out">See it working &#8599;</a>
      </div>
    </div>
  </div>
</section>

<!-- WHO WE WORK WITH -->
<section class="section" id="who">
  <div class="wrap">
    <div class="sectionhead">
      <div><p class="kicker">Who we work with</p><h2>Pick the one <em>that sounds like you.</em></h2></div>
      <p>Same team, same approach: start with one workflow and make it work.</p>
    </div>
    <div class="cards">
      <article class="card">
        <span class="num">01</span>
        <h3>Construction &amp; industry</h3>
        <p>Specialty contractors, distributors and manufacturers: takeoffs, quotes, orders, lead times and data spread across PDFs and spreadsheets.</p>
        {links([("industries.html#contractors", "Construction &amp; industry &#8594;")])}
      </article>
      <article class="card">
        <span class="num">02</span>
        <h3>Small businesses</h3>
        <p>Calls and WhatsApp answered 24/7, orders and bookings organized in one place, without an IT department.</p>
        {links([("industries.html#small-business", "Small businesses &#8594;")])}
      </article>
      <article class="card">
        <span class="num">03</span>
        <h3>Nonprofits</h3>
        <p>Volunteers, requests and donors in one place, for a small team doing a lot.</p>
        {links([("industries.html#organizations", "Nonprofits &#8594;")])}
      </article>
    </div>
  </div>
</section>

<!-- SEE IT WORKING -->
<section class="section tint" id="work">
  <div class="wrap">
    <div class="sectionhead">
      <div><p class="kicker">See it working</p><h2>Live today. <em>Not mockups.</em></h2></div>
      <p>In many industries people don&rsquo;t believe what AI can do until they see it. So we show you first.</p>
    </div>
    <div class="cards">
      <article class="card">
        <span class="num">Live agent &middot; Division 08</span>
        <h3>DoorWhiz</h3>
        <p>Turns door and hardware schedules into a structured Excel takeoff, asks for clarification where needed and flags open items for review.</p>
        <div class="links"><a href="https://dfh-takeoff-production.up.railway.app/" target="_blank" rel="noopener">Explore DoorWhiz &#8599;</a></div>
      </article>
      <article class="card">
        <span class="num">Dashboard &middot; DFH</span>
        <h3>Lead-time dashboard</h3>
        <p>Manufacturer lead times for doors, frames and hardware in one place, so purchasing and project teams stop searching source by source.</p>
        <div class="links"><a href="https://dfh-dashboard.vercel.app/" target="_blank" rel="noopener">Explore the dashboard &#8599;</a></div>
      </article>
      <article class="card">
        <span class="num">App &middot; WhatsApp &middot; AI phone line</span>
        <h3>Volunteer assistance network</h3>
        <p>Requests come in by app, WhatsApp or phone and reach the right volunteer, with a live map and one dashboard for the team.</p>
        <div class="stats"><div class="stat"><b>600+</b><span>people registered</span></div><div class="stat"><b>135</b><span>assists in two months</span></div><div class="stat"><b>43</b><span>calls handled start to finish</span></div></div>
        {links([("demos.html#work", "See the case &#8594;")])}
      </article>
    </div>
  </div>
</section>

<!-- HOW WE WORK -->
<section class="section" id="how">
  <div class="wrap">
    <p class="kicker">How we work</p>
    <h2>One workflow at a time.</h2>
    <ol class="steps">
      <li class="step"><b>01</b><h3>Start with one task</h3><p>You tell us what slows your team down. We learn how it&rsquo;s done today.</p></li>
      <li class="step"><b>02</b><h3>See it working early</h3><p>We show you a working version before anything else, so you judge it on real cases.</p></li>
      <li class="step"><b>03</b><h3>Supported from day one</h3><p>We launch it, train your team and keep improving it. Add the next workflow when you&rsquo;re ready.</p></li>
    </ol>
  </div>
</section>
""" + cta()

page("home-simple.html", "TechBuild.ai | Practical AI. Real business impact.",
     "AI agents, automations and custom software for construction and industry, small businesses and nonprofits.", simple)

# ---------------------------------------------------------------- index (preview only)
items = {
    "ready-made-systems.html": "AI Receptionist and WhatsApp orders and bookings, set up for each business.",
    "ai-assistant.html": "The 24/7 assistant that answers customers and sends anything that commits the business for approval.",
    "custom-systems.html": "Custom platforms, portals, apps, payments and automations, plus why and how to modernize.",
    "industries.html": "Specialty contractors, distributors, manufacturers, small businesses and nonprofits.",
    "demos.html": "DoorWhiz and the DFH lead-time dashboard, plus a volunteer assistance network the team runs today (no client names).",
}
idx_items = "\n".join(f"""      <a class="index-item" href="{f}" data-page>
        <div><span class="num">{i + 1:02d} / {label}</span><h3>{title}</h3><p>{items[f]}</p></div>
        <span class="arr">&#8594;</span>
      </a>""" for i, (f, label, title) in enumerate(PAGES))

index_body = f"""<section class="hero" style="padding-bottom:40px">
  <div class="wrap herogrid solo">
    <div>
      <p class="eyebrow">Preview &middot; new pages for techbuild.ai</p>
      <h1>Five new pages. <em>Same TechBuild.ai.</em></h1>
      <p class="lead">These pages extend techbuild.ai with more offers and industries. Each one is self-contained and follows the site&rsquo;s style, so it can be added to the site builder as its own page.</p>
    </div>
  </div>
</section>
<section class="section" style="padding-top:20px">
  <div class="wrap">
    <div class="index-list">
{idx_items}
      <a class="index-item" href="home-simple.html" data-page>
        <div><span class="num">Option / Home</span><h3>Simple home page (option)</h3><p>A short, simple home: what we do, three doors (construction &amp; industry, small businesses, nonprofits), live work and the 30-minute call.</p></div>
        <span class="arr">&#8594;</span>
      </a>
    </div>
  </div>
</section>
"""
html = head("New pages preview | TechBuild.ai", "Preview of the new TechBuild.ai pages.") + header("index.html") + "<main>\n" + index_body + "</main>\n" + footer() + SCRIPT + "</body>\n</html>\n"
(ROOT / "index.html").write_text(html)
print("built", [p[0] for p in PAGES] + ["home-simple.html", "index.html"])
