'use strict';
const $ = id => document.getElementById(id);
function element(tag, value) {
  const node = document.createElement(tag);
  node.textContent = value;
  return node;
}
function tabs(id, labels, action) {
  labels.forEach((text, i) => {
    const btn = element('button', text);
    btn.onclick = () => action(i);
    $(id).append(btn);
  });
}
function selectTab(id, index) {
  [...$(id).children].forEach((button, i) => button.setAttribute('aria-pressed', i === index));
}
let lang = 'en', figure = 0;
function showFigure(i) {
  figure = i;
  selectTab('numbers', i);
  selectTab('langs', lang === 'zh' ? 1 : 0);
  const path = 'assets/' + lang + '/fig' + String(i+1).padStart(2,'0') + '.png';
  $('art').src = $('full').href = $('enlarge').href = path;
  $('caption').textContent = $('art').alt = (lang === 'zh' ? '图 ' : 'Fig. ') + (i+1) + '   ·   ' + DATA.figures[lang][i];
  $('full').textContent = lang === 'zh' ? '原尺寸 ↗' : 'Full size ↗';
}
for (const btn of $('langs').children) {
  btn.onclick = () => {lang = btn.dataset.lang; showFigure(figure);};
}
tabs('numbers', DATA.figures.en.map((_, i) => 'Fig. ' + (i+1)), showFigure);
showFigure(0);

const modes = ['Fig. 5 · Compression','Fig. 6 · Acceleration','Fig. 7 · Serving','Fig. 8a · MagicDec','Fig. 9a · Retention','Fig. 9b · Joint results','Table S2 · Interactions'];
const notes = [
  'MiniLLM scores 23.2 ROUGE-L on SelfInst in Fig. 5b. NAT means natural science. TXT and IMG refer to potentially overlapping contexts. Use the full-precision S1 note for Q-VLM losses.',
  'LayerSkip speedups use mean time per token against same-size AR models trained without LayerSkip. Throughput is reported separately.',
  'InfLLM-V2 uses different settings. ECHO gains 14.4% over EAGLE-3, or 1.14× after rounding.',
  'Llama-2-7B-32K · 8 × A100 · two draft tokens. Points read from the plotted series to two decimals. S1 gives 0.94× and 1.60× at batch 128.',
  'Gain in percentage points equals 100 × (protected − comparator) / full. Each task has its own full baseline.',
  'Quest speedups use full KV at each weight precision. SnapKV + KIVI scores are approximate.',
  'R identifies a reported joint configuration. I identifies a mechanism-based inference. The label applies to the example shown.'
];
const byKey = new Map(DATA.references.map(r => [r.key,r.id]));
const refs = r => r.sources.split(' ').map(k => '[' + byKey.get(k) + ']').join(' ');
function evidence(i) {
  selectTab('modes',i);
  let headers, values, name = 'benchmarks';
  if (i === 3) {
    name = 'magicdec';
    headers = ['Batch size','Context (tokens)','Speedup','Ref.'];
    values = DATA.magicdec.map(r => [r.batch,r.context,r.speedup+'×',refs(r)]);
  } else if (i === 4) {
    name = 'retention';
    headers = ['Task','Comparator','Protected','Full','Gain (pp)','Ref.'];
    values = DATA.retention.map(r => [r.task,r.comparison_method+' · '+r.comparison,r.protected_method+' · '+r.protected,r.full,'+'+(100*(r.protected-r.comparison)/r.full).toFixed(1),refs(r)]);
  } else if (i === 6) {
    name = 'interactions';
    headers = ['Pair','Regime','Evidence','Example','Ref.'];
    values = DATA.interactions.map(r => [r.group_a+' + '+r.group_b,r.interaction,r.evidence,r.example,refs(r)]);
  } else {
    headers = ['Panel','Workload','Metric','A','B','Source','Ref.'];
    values = DATA.benchmarks.filter(r => r.panel.startsWith(i===5?'9b':String(i+5)))
      .map(r => [r.panel,r.model_or_workload,r.metric+' ('+r.unit+')',r.variant_a+' · '+r.value_a,r.variant_b+' · '+r.value_b,r.location,refs(r)]);
  }
  $('download').href='data/'+name+'.csv';
  $('explain').textContent=notes[i];
  const table = $('results');
  table.replaceChildren();
  const head=table.createTHead().insertRow();
  headers.forEach(label => head.append(element('th',label)));
  const body=table.createTBody();
  values.forEach(row => {const tr=body.insertRow();row.forEach(v=>tr.append(element('td',v)));});
  table.parentNode.scrollTo(0,0);
}
tabs('modes',modes,evidence);
evidence(0);
function route(){
  if(location.hash==='#interactions'){
    evidence(6);
    $('evidence').scrollIntoView();
  } else if(location.hash==='#evidence') evidence(0);
}
window.addEventListener('hashchange',route);
window.addEventListener('load',route);
document.querySelector('a[href="#interactions"]').onclick=()=>{evidence(6);$('evidence').scrollIntoView();};

function calculate() {
  const [initial,limit] = DATA[$('basis').value][$('draft').value];
  const context = Number($('context').value), batch = Number($('batch').value);
  const boundary = context < limit ? initial / (1-context/limit) : Infinity;
  $('tokens').textContent=context+' tokens';
  $('requests').textContent=batch;
  $('boundary').textContent=Number.isFinite(boundary) ? boundary.toFixed(2) : 'No finite crossover';
  $('regime').textContent=(batch>boundary?'Compute':'Memory bandwidth')+' limits verification';
  $('limit').textContent='Context asymptote · '+limit.toFixed(1)+' tokens';
}
for(const k of ['basis','draft','context','batch']) $(k).oninput=calculate;
calculate();

let page=0;
const perPage=10;
DATA.topics.forEach(t => $('topic').add(new Option(t,t)));
[...new Set(DATA.references.map(r=>r.year))].sort().reverse().forEach(y=>$('year').add(new Option(y,y)));
function library(){
  const text=$('query').value.trim().toLowerCase();
  const results=DATA.references.filter(r=>
    (!$('year').value||r.year===$('year').value) &&
    (!$('topic').value||r.sections.split(' · ').includes($('topic').value)) &&
    [r.title,r.first_author,r.key,r.venue,'['+r.id+']'].join(' ').toLowerCase().includes(text));
  const pages=Math.ceil(results.length/perPage);
  $('papers').replaceChildren();
  $('count').textContent=results.length+' matches · English numbering. ZH and S identify the Chinese main and supplementary references. Search links use the exact title.';
  for (const r of results.slice(page*perPage,(page+1)*perPage)){
    const row=element('div',''),info=element('div','');
    row.className='paper';
    const link=element('a',r.link.includes('scholar.google')?'Search ↗':'Source ↗');
    link.href=r.link;
    info.append(element('strong',r.title),element('small',[r.first_author,r.year,r.venue].join(' · ')),
      element('small','ZH '+r.zh_id+(r.supp_id?' · S '+r.supp_id:'')+'   /   '+r.key));
    row.append(element('b','['+r.id+']'),info,link);
    $('papers').append(row);
  }
  $('prev').disabled=page===0;
  $('next').disabled=page+1>=pages;
  $('page').textContent=pages ? (page+1)+' / '+pages : 'No matches';
}
for (const id of ['query','year','topic']) $(id).oninput=()=>{page=0;library();};
$('clear').onclick=()=>{for(const k of ['query','topic','year']) $(k).value='';page=0;library();};
for(const [key,direction] of [['prev',-1],['next',1]]) $(key).onclick=()=>{page+=direction;library();$('library').scrollIntoView();};
library();
