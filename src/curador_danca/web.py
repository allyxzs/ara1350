"""web.py — trilingual ballet-barre UI (EN default, PT, ES).

Pointe-pink barre: a horizontal rail with ribbon-tied programme cards hanging
from it in chronological order; archive stats sit below like a studio mirror.
"""
import json

DICTIONARIES = {
    "en": {
        "title": "Dance Curator", "kicker": "ARA 1350 · at the barre",
        "subtitle": "Select and contextualise a dance archive: scored pieces hang from the barre as a chronological programme, with rights and preservation gaps in plain sight.",
        "demoBtn": "Load demo archive", "curateBtn": "Curate this archive",
        "target": "Target minutes", "maxItems": "Max pieces", "onlyCleared": "Only cleared rights",
        "itemsJson": "Archive items (JSON list)",
        "hint": "Each item: id, title, choreographer, year, style, region, durationMin, format, condition, rights, rarity, themes.",
        "programme": "Programme on the barre", "minutes": "Programme minutes",
        "archive": "Archive items", "score": "score", "min": "min",
        "rights": "rights", "preservation": "preservation", "context": "context",
        "byStyle": "By style", "byDecade": "By decade", "gaps": "Gaps & honest notes",
        "noGaps": "No gaps flagged.", "error": "Could not curate: ",
        "local": "Local & private · 127.0.0.1:13500 · nothing leaves this machine",
        "limits": "Scores are a heuristic over your metadata. It watches no video, clears no rights and replaces no archivist or rights holder.",
    },
    "pt": {
        "title": "Curador de Dança", "kicker": "ARA 1350 · na barra",
        "subtitle": "Selecione e contextualize um acervo de dança: as peças pontuadas pendem da barra como um programa cronológico, com lacunas de direitos e preservação à vista.",
        "demoBtn": "Carregar acervo de exemplo", "curateBtn": "Fazer a curadoria",
        "target": "Minutos alvo", "maxItems": "Máx. de peças", "onlyCleared": "Só direitos liberados",
        "itemsJson": "Itens do acervo (lista JSON)",
        "hint": "Cada item: id, title, choreographer, year, style, region, durationMin, format, condition, rights, rarity, themes.",
        "programme": "Programa na barra", "minutes": "Minutos do programa",
        "archive": "Itens do acervo", "score": "nota", "min": "min",
        "rights": "direitos", "preservation": "preservação", "context": "contexto",
        "byStyle": "Por estilo", "byDecade": "Por década", "gaps": "Lacunas e notas honestas",
        "noGaps": "Nenhuma lacuna apontada.", "error": "Não foi possível curar: ",
        "local": "Local e privado · 127.0.0.1:13500 · nada sai desta máquina",
        "limits": "As notas são uma heurística sobre os seus metadados. Não assiste a vídeos, não libera direitos e não substitui arquivista nem detentor de direitos.",
    },
    "es": {
        "title": "Curador de Danza", "kicker": "ARA 1350 · en la barra",
        "subtitle": "Selecciona y contextualiza un archivo de danza: las piezas puntuadas cuelgan de la barra como un programa cronológico, con vacíos de derechos y preservación a la vista.",
        "demoBtn": "Cargar archivo de ejemplo", "curateBtn": "Curar este archivo",
        "target": "Minutos objetivo", "maxItems": "Máx. de piezas", "onlyCleared": "Solo derechos liberados",
        "itemsJson": "Piezas del archivo (lista JSON)",
        "hint": "Cada pieza: id, title, choreographer, year, style, region, durationMin, format, condition, rights, rarity, themes.",
        "programme": "Programa en la barra", "minutes": "Minutos del programa",
        "archive": "Piezas del archivo", "score": "nota", "min": "min",
        "rights": "derechos", "preservation": "preservación", "context": "contexto",
        "byStyle": "Por estilo", "byDecade": "Por década", "gaps": "Vacíos y notas honestas",
        "noGaps": "Sin vacíos señalados.", "error": "No se pudo curar: ",
        "local": "Local y privado · 127.0.0.1:13500 · nada sale de esta máquina",
        "limits": "Las notas son una heurística sobre tus metadatos. No mira vídeos, no libera derechos y no sustituye a archivistas ni titulares de derechos.",
    },
}


def page_html():
    data = json.dumps(DICTIONARIES, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1350 · Dance Curator</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;font-family:'Segoe UI',system-ui,sans-serif;color:#fff0f4;
background:radial-gradient(900px 520px at 85% -10%,#5c2138,#1c0d15 65%)}}
.wrap{{max-width:1180px;margin:auto;padding:22px}}
header{{display:flex;flex-wrap:wrap;gap:14px;justify-content:space-between;align-items:flex-start}}
.kicker{{letter-spacing:.22em;text-transform:uppercase;color:#ffb7c9;font-size:12px}}
h1{{margin:4px 0;font-size:clamp(34px,6vw,58px)}}.sub{{max-width:640px;color:#ffd7e0;line-height:1.5}}
.langs{{display:flex;gap:6px}}.langs button{{cursor:pointer;border:1px solid #ff8fab66;background:#ffffff14;
color:#fff0f4;border-radius:999px;padding:8px 14px;font-weight:700}}.langs button.on{{background:#ff8fab;color:#33101d}}
/* the barre */
.barre-zone{{margin:26px 0 8px}}
.rail{{height:14px;border-radius:99px;background:linear-gradient(180deg,#ffd7e0,#c97b92 55%,#8e4a5f);
box-shadow:0 10px 26px #000a;position:relative}}
.rail:before,.rail:after{{content:"";position:absolute;top:12px;width:10px;height:64px;background:#6e3a4c;border-radius:6px}}
.rail:before{{left:26px}}.rail:after{{right:26px}}
.hangers{{display:flex;flex-wrap:wrap;gap:14px;padding:0 8px}}
.piece{{flex:1 1 160px;max-width:230px;position:relative;padding-top:44px}}
.piece:before{{content:"";position:absolute;top:-7px;left:50%;width:3px;height:48px;
background:repeating-linear-gradient(180deg,#ffb7c9 0 6px,#ff8fab 6px 12px)}}
.piece .card{{background:linear-gradient(165deg,#ffffff1f,#ffffff0a);border:1px solid #ff8fab55;
border-radius:8px 8px 22px 22px;padding:14px;backdrop-filter:blur(8px);height:100%}}
.piece .year{{font-size:30px;font-weight:800;color:#ffb7c9}}
.piece b{{display:block;margin:2px 0}}.piece span{{font-size:12.5px;color:#ffd7e0;line-height:1.5;display:block}}
.pill{{display:inline-block;border:1px solid #ff8fab77;border-radius:999px;padding:2px 9px;font-size:11px;margin:4px 3px 0 0}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px;margin-top:18px}}
.card2{{background:#ffffff10;border:1px solid #ffffff22;border-radius:20px;padding:18px}}
label{{display:block;font-size:13px;color:#ffb7c9;margin:10px 0 4px}}
input,textarea{{width:100%;border-radius:12px;border:1px solid #ffffff33;background:#00000055;color:#fff0f4;padding:10px}}
textarea{{min-height:170px;font-family:ui-monospace,monospace;font-size:12px}}
button.act{{cursor:pointer;border:0;border-radius:999px;padding:12px 20px;font-weight:800;margin:6px 6px 0 0}}
.primary{{background:linear-gradient(90deg,#ff8fab,#ffc2d1);color:#33101d}}.ghost{{background:#ffffff18;color:#fff0f4}}
.metrics{{display:flex;flex-wrap:wrap;gap:12px}}.metric{{background:#ffffff10;border:1px solid #ffffff20;
border-radius:18px;padding:14px;flex:1 1 160px}}.metric b{{font-size:32px;display:block;color:#ffb7c9}}
.metric span{{font-size:12px;color:#ffd7e0}}li{{margin:6px 0;line-height:1.45}}
.foot{{color:#ffb7c9;font-size:13px;margin:20px 0;line-height:1.6}}
</style></head><body><div class="wrap">
<header><div><div class="kicker" data-i="kicker"></div><h1 data-i="title"></h1><p class="sub" data-i="subtitle"></p></div>
<nav class="langs" aria-label="Language">
<button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>

<h2 data-i="programme"></h2>
<section class="barre-zone"><div class="rail"></div><div class="hangers" id="hangers"></div></section>

<div class="grid">
<section class="card2"><div class="metrics" id="metrics"></div>
<h3 data-i="byStyle"></h3><p id="byStyle"></p>
<h3 data-i="byDecade"></h3><p id="byDecade"></p>
<h3 data-i="gaps"></h3><ul id="gaps"></ul></section>
<section class="card2">
<label data-i="target"></label><input id="target" type="number" value="75" min="5">
<label data-i="maxItems"></label><input id="maxItems" type="number" value="6" min="1">
<label><input id="onlyCleared" type="checkbox" style="width:auto"> <span data-i="onlyCleared"></span></label>
<label data-i="itemsJson"></label><textarea id="items"></textarea>
<p class="foot" data-i="hint"></p>
<button class="act ghost" id="demoBtn" data-i="demoBtn"></button>
<button class="act primary" id="curateBtn" data-i="curateBtn"></button>
<p id="err" role="alert"></p></section>
</div>
<p class="foot"><span data-i="local"></span><br><span data-i="limits"></span></p>
</div>
<script id="i18n-data" type="application/json">{data}</script>
<script>
const D=JSON.parse(document.getElementById('i18n-data').textContent);
let lang=localStorage.getItem("ara1350-lang") || "en"; if(!D[lang]) lang="en";
let last=null; const $=id=>document.getElementById(id);
const t=k=>D[lang][k];
function apply(){{document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll('[data-i]').forEach(e=>e.textContent=t(e.dataset.i));
 document.querySelectorAll('[data-lang]').forEach(b=>b.classList.toggle('on',b.dataset.lang===lang));
 if(last) render(last);}}
document.querySelectorAll('[data-lang]').forEach(b=>b.onclick=()=>{{lang=b.dataset.lang;
 localStorage.setItem("ara1350-lang",lang);apply();}});
function render(r){{last=r;
 $('hangers').innerHTML=r.programme.map(it=>'<article class="piece"><div class="card"><div class="year">'+it.year+'</div><b>'
  +it.title+'</b><span>'+it.choreographer+' · '+it.style+' · '+it.region+'</span><span>'
  +it.durationMin+' '+t('min')+' · '+t('score')+' '+it.score+'/100</span>'
  +'<span class="pill">'+t('rights')+': '+it.rights+'</span><span class="pill">'+t('preservation')+': '+it.preservationPriority+'</span>'
  +'<span>'+t('context')+': '+it.context+'</span></div></article>').join('');
 $('metrics').innerHTML=[[r.programmeMinutes+' / '+r.targetMinutes,t('minutes')],[r.archiveSize,t('archive')]]
  .map(x=>'<div class="metric"><b>'+x[0]+'</b><span>'+x[1]+'</span></div>').join('');
 const fmt=o=>Object.entries(o).map(([k,v])=>k+': '+v).join(' · ');
 $('byStyle').textContent=fmt(r.byStyle); $('byDecade').textContent=fmt(r.byDecade);
 $('gaps').innerHTML=r.gaps.length?r.gaps.map(g=>'<li>'+g+'</li>').join(''):'<li>'+t('noGaps')+'</li>';}}
async function demo(){{const r=await fetch('/api/demo');const d=await r.json();render(d);
 const all=[...d.programme]; $('items').value=JSON.stringify(all.map(({{id,title,choreographer,year,style,region,durationMin,format,condition,rights,rarity,themes}})=>({{id,title,choreographer,year,style,region,durationMin,format,condition,rights,rarity,themes}})),null,1);}}
$('demoBtn').onclick=demo;
$('curateBtn').onclick=async()=>{{try{{$('err').textContent='';
 const body={{items:JSON.parse($('items').value),targetMinutes:+$('target').value,
  maxItems:+$('maxItems').value,onlyClearedRights:$('onlyCleared').checked}};
 const r=await fetch('/api/curate',{{method:'POST',headers:{{'content-type':'application/json'}},body:JSON.stringify(body)}});
 const d=await r.json(); if(!r.ok) throw new Error(d.error||r.status); render(d);
}}catch(e){{$('err').textContent=t('error')+e.message}}}};
apply(); demo();
</script></body></html>"""
