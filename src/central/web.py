"""UI-objeto do ARA 599: planetário — cúpula noturna com as 99 estrelas
da família 5xx em espiral, painel do astrônomo ao lado e busca que
acende a constelação. Sem CDN, sem fonte externa."""
import json

from . import core


def pagina_html():
    dados = json.dumps({"agentes": core.agentes(), "resumo": core.resumo(),
                        "cores": core.CORES_CATEGORIA}, ensure_ascii=False)
    return """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 599 — Central Suprema de Domínios · Planetário</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#0b1120;background-image:radial-gradient(#1a2440 1px,transparent 1px);background-size:26px 26px;font-family:Georgia,'Times New Roman',serif;color:#f3ead8;padding:24px 14px 40px}
.cupula{max-width:1060px;margin:0 auto;background:radial-gradient(ellipse at 50% 0%,#1d2a4d,#10182e 70%);border:3px solid #3a4a75;border-radius:50% 50% 18px 18px/120px 120px 18px 18px;box-shadow:0 22px 50px rgba(0,0,0,.65);padding:44px 34px 26px}
h1{margin:0;text-align:center;font-size:32px;letter-spacing:2px;font-variant:small-caps}
.sub{text-align:center;color:#a9b6d8;font-style:italic;margin:6px auto 16px;max-width:720px}
.controles{display:flex;gap:10px;flex-wrap:wrap;justify-content:center;margin-bottom:8px}
.controles input,.controles select{font-family:inherit;font-size:15px;padding:8px 11px;border:1px solid #3a4a75;border-radius:20px;background:#0b1120;color:#f3ead8}
.controles button{font-family:inherit;background:#e8c872;color:#10182e;border:0;padding:9px 16px;border-radius:20px;cursor:pointer;font-size:15px;font-weight:bold}
.ceu{position:relative;height:560px}
.estrela{position:absolute;transform:translate(-50%,-50%);border:0;background:none;cursor:pointer;padding:6px}
.estrela i{display:block;border-radius:50%;margin:0 auto;box-shadow:0 0 8px currentColor}
.estrela span{display:none;position:absolute;left:50%;top:16px;transform:translateX(-50%);white-space:nowrap;background:#0b1120;border:1px solid #3a4a75;border-radius:6px;padding:3px 8px;font-size:12px;color:#f3ead8;z-index:3}
.estrela:hover span,.estrela:focus span,.estrela.acesa span{display:block}
.estrela.apagada{opacity:.14}
.legenda{display:flex;gap:16px;flex-wrap:wrap;justify-content:center;font-size:13px;color:#a9b6d8;margin-top:4px}
.legenda i{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:5px}
.painel{max-width:1060px;margin:16px auto 0;background:#141d36;border:2px solid #3a4a75;border-radius:14px;padding:20px 26px;display:flex;gap:26px;flex-wrap:wrap;align-items:center}
.painel h2{margin:0 0 4px;font-variant:small-caps;letter-spacing:1px}
.painel p{margin:3px 0;color:#c6d0ea}
.painel a{color:#e8c872}
.contagens{margin-left:auto;font-size:14px;color:#a9b6d8;text-align:right}
.rodape{max-width:1060px;margin:14px auto 0;color:#7c8ab0;font-size:13px;font-style:italic;text-align:center}
@media(max-width:640px){.ceu{height:440px}.cupula{padding:36px 12px 20px}}
</style></head><body>
<div class="cupula">
<h1>Planetário dos Domínios</h1>
<p class="sub">ARA 599 — Central Suprema de Domínios · as 99 estrelas da família ARA 5xx (501–599). Clique numa estrela para ver nome, linguagem e porta local.</p>
<div class="controles">
<input id="q" type="search" placeholder="buscar estrela: saúde, 521, pets…" aria-label="Buscar agente">
<select id="categoria" aria-label="Categoria"><option value="">todas as constelações</option></select>
<select id="linguagem" aria-label="Linguagem"><option value="">todas as linguagens</option></select>
<button id="sondar" type="button">Sondar portas locais</button>
</div>
<div class="ceu" id="ceu"></div>
<div class="legenda" id="legenda"></div>
</div>
<section class="painel">
<div><h2 id="p-nome">★ 599 · Central Suprema de Domínios</h2>
<p id="p-detalhe">O hub que encerra e conecta toda a família 5xx.</p>
<p id="p-link"></p></div>
<div class="contagens" id="contagens"></div>
</section>
<p class="rodape" id="ressalva"></p>
<p class="rodape">Planetário gerado localmente pelo ARA 599 · 127.0.0.1:5990 · sonda só em portas locais, nenhum dado sai da máquina.</p>
<script>
var DADOS = __DADOS__;
var ceu=document.getElementById('ceu');
function posicao(i,total){var ang=i*2.399963229728653;var raio=18+40*Math.sqrt((i+0.5)/total);
  return {x:50+raio*Math.cos(ang)*1.42,y:50+raio*Math.sin(ang)}}
DADOS.agentes.forEach(function(a,i){
  var p=posicao(i,DADOS.agentes.length);
  var b=document.createElement('button');
  b.className='estrela';b.dataset.numero=a.numero;
  b.style.left=p.x+'%';b.style.top=p.y+'%';b.style.color=DADOS.cores[a.categoria]||'#fff';
  var tam=a.numero===599?13:7;
  b.innerHTML='<i style="width:'+tam+'px;height:'+tam+'px;background:'+(DADOS.cores[a.categoria]||'#fff')+'"></i><span>'+a.numero+' · '+a.nome+' · :'+a.porta+'</span>';
  b.title=a.numero+' '+a.nome;
  b.addEventListener('click',function(){mostrar(a)});
  ceu.appendChild(b);
});
function mostrar(a){
  document.getElementById('p-nome').textContent='★ '+a.numero+' · '+a.nome;
  document.getElementById('p-detalhe').textContent=a.categoria+' · linguagem '+a.linguagem+' · porta local '+a.porta;
  document.getElementById('p-link').innerHTML='<a href="'+a.url+'" target="_blank" rel="noopener">abrir '+a.url+'</a> (só funciona se o agente estiver rodando nesta máquina)';
  document.querySelectorAll('.estrela').forEach(function(e){e.classList.toggle('acesa',Number(e.dataset.numero)===a.numero)});
}
var cats=Object.keys(DADOS.resumo.porCategoria),langs=Object.keys(DADOS.resumo.porLinguagem);
cats.forEach(function(c){var o=document.createElement('option');o.value=c;o.textContent=c+' ('+DADOS.resumo.porCategoria[c]+')';document.getElementById('categoria').appendChild(o)});
langs.forEach(function(l){var o=document.createElement('option');o.value=l;o.textContent=l+' ('+DADOS.resumo.porLinguagem[l]+')';document.getElementById('linguagem').appendChild(o)});
document.getElementById('legenda').innerHTML=cats.map(function(c){
  return '<span><i style="background:'+(DADOS.cores[c]||'#fff')+'"></i>'+c+'</span>'}).join('');
document.getElementById('contagens').innerHTML=DADOS.resumo.total+' agentes · '+DADOS.resumo.faixa+'<br>'+
  langs.map(function(l){return l+' '+DADOS.resumo.porLinguagem[l]}).join(' · ');
document.getElementById('ressalva').textContent=DADOS.resumo.ressalva;
function filtrar(){
  var q=document.getElementById('q').value,cat=document.getElementById('categoria').value,lang=document.getElementById('linguagem').value;
  var params=new URLSearchParams();if(q)params.set('q',q);if(cat)params.set('categoria',cat);if(lang)params.set('linguagem',lang);
  fetch('/api/catalogo?'+params.toString()).then(function(r){return r.json()}).then(function(d){
    var visiveis={};d.agentes.forEach(function(a){visiveis[a.numero]=true});
    document.querySelectorAll('.estrela').forEach(function(e){e.classList.toggle('apagada',!visiveis[e.dataset.numero])});
    if(d.agentes.length===1)mostrar(d.agentes[0]);
  });
}
['q','categoria','linguagem'].forEach(function(id){
  document.getElementById(id).addEventListener('input',filtrar);
  document.getElementById(id).addEventListener('change',filtrar);
});
document.getElementById('sondar').addEventListener('click',function(){
  var btn=this;btn.textContent='sondando 127.0.0.1…';btn.disabled=true;
  fetch('/api/sondar',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}'})
  .then(function(r){return r.json()}).then(function(d){
    var noAr=d.resultado.filter(function(x){return x.noAr});
    document.querySelectorAll('.estrela').forEach(function(e){
      var achou=noAr.some(function(x){return x.numero===Number(e.dataset.numero)});
      e.classList.toggle('apagada',!achou);e.classList.toggle('acesa',achou);
    });
    document.getElementById('p-detalhe').textContent='Sonda local: '+noAr.length+' de '+d.resultado.length+' agentes no ar agora'+(noAr.length?': '+noAr.map(function(x){return x.numero}).join(', '):' (nenhum respondendo em 127.0.0.1)')+'.';
  }).finally(function(){btn.textContent='Sondar portas locais';btn.disabled=false});
});
mostrar(DADOS.agentes[DADOS.agentes.length-1]);
</script></body></html>
""".replace("__DADOS__", dados)
