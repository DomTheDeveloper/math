"""Build the standalone cut explorer. Only the three local experiment CSVs are inputs."""
from pathlib import Path
import csv
import json

HERE = Path(__file__).resolve().parent
MODES = ('sum', 'factor', 'sum_index', 'factor_index')
def read(name):
    with (HERE / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def pack():
    products = read('products.csv')
    cuts = read('results/Cuts.csv')
    costs = read('results/Costs.csv')
    out = []
    for i, row in enumerate(products, 1):
        n = int(row['N'])
        w = int(row['bits'])
        assert n.bit_length() == w
        out.append(dict(id=i, n=str(n), bits=w, runs={}))
    for r in costs:
        x = out[int(r['id'])-1]
        name = r['mode']
        assert name in MODES + ('fused',) and name not in x['runs']
        assert int(r['bits']) == x['bits']
        q, s = int(r['q']), int(r['S'])
        assert 1 < q < s-q and q*(s-q)==int(x['n'])
        assert int(x.setdefault('q', str(q))) == q and int(x.setdefault('s', str(s)))==s
        x['runs'][name] = dict(total=int(r['total_ns']), work=int(r['counts']),
                               d=int(r['decisions']), data=[])
    for r in cuts:
        x=out[int(r['id'])-1]
        mode = r['mode']
        assert mode in MODES and int(r['bits'])==x['bits']
        a=x['runs'][mode]['data']
        no,lo,stop,split,hit,slots,work,ns=(int(r[k]) for k in
            ['cut','lo','stop','prefix','hit','tested_slots','counts','ns'])
        assert no==len(a)+1 and lo < split < stop and slots==split-lo and ns>0
        assert hit==(int(x['q']) <= 2*split+1)
        if mode.startswith('sum'):
            assert hit==(int(x['s']) > int(r['threshold']))
        else:
            assert int(r['threshold'])==0
        if a:
            old=a[-1]
            assert (lo, stop) == ((old[1],old[3]) if old[5] else (old[3],old[2]))
        assert all(abs(v)<2**53 for v in (lo,stop,split,hit,slots,work,ns))
        a.append([ns,lo,stop,split,r['threshold'],hit,work])
    for x in out:
        assert set(x['runs'])==set(MODES+('fused',))
        for mode in MODES:
            r=x['runs'][mode]
            assert len(r['data'])==r['d'] and r['d']>0
            assert sum(a[0] for a in r['data'])<=r['total']<2**53
            assert sum(a[6] for a in r['data'])==r['work']
            if mode.endswith('_index'):
                assert [a[1:6] for a in r['data']]==[a[1:6] for a in x['runs'][mode[:-6]]['data']]
    assert out[40]['bits']==64 and all(x['bits']!=64 for x in out[:40])
    return json.dumps(out,separators=(',',':'),ensure_ascii=True).replace('<',r'\u003c')

HTML = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="author" content="Dom the Developer">
<meta name="color-scheme" content="light">
<title>The cost of a halving · Dom the Developer</title>
<style>
:root{--bg:#f4f6f5;--ink:#162f3b;--dim:#526975;--line:#dce5e4;--paper:#fff;--teal:#006960;--active:#006960;--pale:#e7f4f0}
*{box-sizing:border-box}
body{margin:0;color:var(--ink);background:var(--bg);font:15px/1.5 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;font-variant-numeric:tabular-nums}
main,header,footer{max-width:1120px;margin:auto;padding:0 28px}
header{padding-top:25px}
.mast,.flex,.toolbar,.headline,.cap,.rowctl,.pair,.charthead{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
.mast{border-bottom:1px solid #cfdcd9;padding-bottom:15px;gap:6px 15px}
.eyebrow,.sub{font-size:11px;font-weight:750;letter-spacing:.12em;text-transform:uppercase;color:var(--teal)}
.sub{color:var(--dim);letter-spacing:.07em}
p,h1,h2,h3,dl,dd,figure{margin:0}
h1{font-family:Georgia,"Times New Roman",serif;font-size:clamp(34px,5vw,56px);font-weight:500;letter-spacing:-.044em;line-height:1.06;margin:26px 0 10px}
h2{font-size:19px;letter-spacing:-.024em;line-height:1.28}
h3{font-size:15px}
p{color:var(--dim)}
.lede{max-width:790px;font-size:16px}
.small,figcaption,footer{font-size:13px;color:var(--dim)}
.panel{background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:22px 24px;margin-top:16px}
.picker{margin-top:23px;display:grid;grid-template-columns:155px 175px 1fr;gap:18px;align-items:center}
label{font-weight:600}
select,button,input{color:inherit;font:inherit;accent-color:var(--active)}
button,select{cursor:pointer;background:white;border:1px solid #cbd8d8;border-radius:8px}
button:hover,select:hover{border-color:var(--active)}
button:focus-visible,select:focus-visible,input:focus-visible,summary:focus-visible{outline:3px solid #94c5ff;outline-offset:3px}
button[disabled]{opacity:.4;cursor:default}
select{display:block;width:100%;padding:0 10px;margin-top:5px;font-weight:600;font-size:15px;height:44px;line-height:normal}
.numbers{display:grid;grid-template-columns:auto auto;gap:3px 12px;border-left:1px solid var(--line);padding-left:20px}
.numbers div:first-child{grid-column:1/-1}
.numbers div{overflow-wrap:anywhere}
.numbers i{font-family:Georgia,serif;font-weight:600;color:var(--teal);margin-right:7px}
.numbers strong{font-weight:630;letter-spacing:.01em}
.tools{margin:20px 0 12px}
.modes{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.mode{text-align:left;border-radius:12px;padding:13px 15px;line-height:1.35;background:#fff;min-width:0}
.mode[aria-pressed=true]{border-color:var(--c);box-shadow:inset 0 0 0 1px var(--c);background:var(--wash)}
.dot{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:7px;background:var(--c)}
.mode .name{font-size:14px;font-weight:650}
.mode b{font-size:24px;letter-spacing:-.04em;display:block;margin:6px 0 1px}
.mode .small{display:block}
.charthead{align-items:baseline}
.charthead>div:first-child{max-width:660px}
.charthead p{margin-top:5px;font-size:14px}
.charthead label{display:flex;align-items:center;gap:5px;font-size:13px;cursor:pointer}
input[type=checkbox]{width:17px;height:17px}
#plot{width:100%;position:relative;margin-top:14px}
#chart{display:block;width:100%;height:310px;touch-action:pan-y;cursor:crosshair;overflow:visible}
#chart text{font-family:inherit;font-size:12px;fill:var(--dim)}
#chart .tag{fill:#fff;font-size:12px;font-weight:650}
#chart .axis{font-size:11px}
.caption{border-top:1px solid var(--line);padding-top:13px;margin-top:4px}
.details{margin:18px -24px -22px;padding:19px 24px 22px;border-top:1px solid var(--line);border-radius:0 0 16px 16px;background:#f9fbfa}
.rowctl{display:grid;grid-template-columns:34px 1fr 34px;gap:12px;margin:10px 0}
.rowctl input{width:100%;cursor:pointer;margin:0;height:32px;min-width:0}
button.arrow{height:34px;font-weight:700;padding:0;font-size:19px}
button.jump{font-size:13px;padding:6px 11px;font-weight:600}
.quick{display:flex;gap:5px}
#stepName{font-size:16px;letter-spacing:-.015em}
#stepName b{color:var(--active)}
.readout{display:grid;grid-template-columns:1.1fr 1.45fr 1fr 1fr;gap:16px;margin:12px 0}
dt{color:var(--dim);font-size:12px;font-weight:550}
dd{font-size:19px;font-weight:650;letter-spacing:-.025em;overflow-wrap:anywhere}
.readout div:first-child dd{color:var(--active)}
#decision{display:grid;grid-template-columns:1fr auto;gap:11px;align-items:center;padding-top:11px;border-top:1px solid var(--line)}
#question{font-size:16px;font-weight:600;overflow-wrap:anywhere}
#answer{border:1px solid var(--line);border-radius:7px;background:#fff;padding:4px 12px;font-size:14px;font-weight:700}
#bounds{margin-top:5px;overflow-wrap:anywhere}
#takeaway{margin-top:16px;padding:14px 19px;border-radius:11px;background:var(--pale);color:#134f48;font-size:14px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:30px}
.split p{font-size:14px;margin-top:9px}
details{margin-top:16px;border-top:1px solid var(--line);padding-top:13px}
summary{cursor:pointer;font-size:14px;font-weight:630;color:var(--teal)}
.scroll{overflow:auto;max-height:370px;margin-top:12px}
table{border-collapse:separate;border-spacing:0;white-space:nowrap;width:100%;font-size:13px;text-align:right}
td,th{padding:8px 11px;border-bottom:1px solid var(--line)}
th{position:sticky;top:0;background:#eff5f3;text-align:right}
tr.chosen{background:var(--pale)}
td:first-child,th:first-child{text-align:left}
footer{margin-top:18px;padding-bottom:35px}
#scope{margin-top:12px;font-size:13px}
@media(max-width:830px){.picker{grid-template-columns:1fr 1fr;gap:12px}.numbers{grid-column:1/-1;border:none;padding:0}.mode{padding:11px}.mode b{font-size:21px}.readout{grid-template-columns:1fr 1fr}.mode .name{font-size:13px}.charthead{align-items:start}}
@media(max-width:650px){header,main,footer{padding-left:15px;padding-right:15px}header{padding-top:16px}.panel{padding:16px}.modes{grid-template-columns:1fr 1fr;gap:8px}.details{margin:15px -16px -16px;padding:16px}.split{grid-template-columns:1fr;gap:16px}.split p{font-size:14px}.charthead>div:first-child{width:100%}.numbers{display:block;font-size:14px}.numbers div+div{margin-top:3px}.quick{gap:4px}button.jump{padding:6px 9px}#chart{height:265px}.mode .small{font-size:12px}.lede{font-size:15px}.sub{font-size:10px}.mode .name{font-size:13px}.mode .dot{width:8px;height:8px;margin-right:5px}dd{font-size:17px}.tools{margin:17px 0 10px}.charthead p{font-size:13px}#question{font-size:15px}.small{font-size:12px}.rowctl{gap:9px}}
@media(max-width:360px){header,main,footer{padding-left:10px;padding-right:10px}.panel{padding:13px}.details{margin:12px -13px -13px;padding:13px}.picker{gap:9px}.mode .name{font-size:12px}.mode b{font-size:19px}.mode{padding:10px}.readout{gap:9px}.numbers{font-size:13px}}
@media print{body{background:#fff;font-size:11pt}header,main,footer{padding:0}.panel,.modes{break-inside:avoid}.quick,.rowctl,.charthead label,.scroll,details{display:none}.panel{margin-top:10px}#chart{height:235px}button{color:#111}}
.pick{display:flex;position:relative;height:44px;align-items:center;justify-content:space-between;border:1px solid #cbd8d8;border-radius:8px;padding:0 12px;margin-top:5px;background:#fff}.pick:focus-within{outline:3px solid #94c5ff}.pick select{position:absolute;inset:0;margin:0;opacity:0}.pick:hover{border-color:var(--active)}
</style>
</head>
<body>
<header>
 <div class="mast"><span class="eyebrow">Semiprimes &nbsp;/&nbsp; Experiment log</span><span class="small">Dom the Developer</span></div>
 <h1>The cost of a halving</h1>
 <p class="lede">Which decision took the longest? Follow the search for the prime sum <i>S</i> or the smaller prime <i>q</i>, then see how building an index changes the timing of each cut.</p>
</header>
<main>
 <noscript>This offline viewer requires JavaScript to display its embedded measurements.</noscript>
 <section class="panel picker" aria-label="Choose a synthetic product">
   <label><span class="sub">Product size</span><span class="pick"><span aria-hidden="true" id="readSize"></span><span aria-hidden="true">⌄</span><select id="size"></select></span></label>
   <label><span class="sub">Synthetic input</span><span class="pick"><span aria-hidden="true" id="readSample"></span><span aria-hidden="true">⌄</span><select id="sample"></select></span></label>
   <div class="numbers">
    <div><i>N</i><strong id="n"></strong></div>
    <div><i>q</i><span id="q"></span></div>
    <div><i>S</i><span id="s"></span></div>
   </div>
 </section>
 <section aria-label="Measured run times">
   <div class="flex tools"><h2>Choose a search</h2><span class="small">Cards show end-to-end times</span></div>
   <div id="modes" class="modes"></div>
 </section>
 <section class="panel">
  <div class="charthead"><div><h2 id="chartTitle"></h2><p id="summary"></p></div>
   <label><input id="compare" type="checkbox" checked> Compare all four paths</label>
  </div>
  <figure>
   <div id="plot"><svg xmlns="http://www.w3.org/2000/svg" id="chart" role="img" aria-labelledby="chartTitle" aria-describedby="summary caption"></svg></div>
   <figcaption id="caption" class="caption">Each point is one measured decision. The vertical scale is logarithmic. Moving up one grid line means ten times as long. Dashed lines show the indexed runs. The horizontal axis gives the cut number within each search.</figcaption>
  </figure>
  <div class="details">
   <div class="flex"><div id="stepName"></div><div class="quick"><button class="jump" id="first">First</button><button class="jump" id="peak">Slowest</button><button class="jump" id="last">Last</button></div></div>
   <div class="rowctl">
     <button class="arrow" id="prev" aria-label="Previous cut">‹</button>
     <input type="range" id="slider" min="1" step="1" aria-label="Inspect cut">
     <button class="arrow" id="next" aria-label="Next cut">›</button>
   </div>
   <div aria-live="polite" aria-atomic="true">
    <dl class="readout">
     <div><dt>Cut time</dt><dd id="duration"></dd></div>
     <div><dt>Time through this cut</dt><dd id="cumulative"></dd></div>
     <div><dt>Odd slots in test</dt><dd id="slots"></dd></div>
     <div><dt>Recorded work count</dt><dd id="work"></dd></div>
    </dl>
    <div id="decision"><div id="question"></div><span id="answer"></span></div>
    <p class="small" id="bounds"></p>
   </div>
  </div>
 </section>
 <p id="takeaway"></p>
 <section class="panel">
  <div class="split">
    <div>
      <h2>What the cuts mean</h2>
      <p>Each product is <i>N</i> = <i>p</i> × <i>q</i> with distinct odd primes, <i>p</i> &gt; <i>q</i> and <i>S</i> = <i>p</i> + <i>q</i>. A sum cut asks whether <i>S</i> is above a chosen threshold. A factor cut asks whether <i>q</i> lies at or below a chosen odd number.</p>
      <p>The smaller prime lies below √<i>N</i>. Over that range, <i>q</i> + <i>N</i>/<i>q</i> decreases as <i>q</i> increases. A larger sum therefore corresponds to a smaller factor. The two searches can test very different numbers of odd slots on the same cut.</p>
    </div>
    <div>
      <h2>What the clock includes</h2>
      <p>The first call of each indexed search pays for constructing its index. Later decisions can reuse that work. Index construction still costs exponential work in the bit length. Fast lookups alone do not give polynomial-time recovery.</p>
      <p id="overhead"></p>
      <p id="fused"></p>
    </div>
  </div>
  <details>
   <summary id="tableTitle">All measured cuts</summary>
   <div class="scroll" tabindex="0" role="region" aria-label="Full measurement table">
    <table>
     <thead><tr><th>Cut</th><th>Elapsed ns</th><th>Through cut ns</th><th>Question</th><th>Answer</th><th>Odd slots</th><th>Work count</th></tr></thead>
     <tbody id="raw"></tbody>
    </table>
   </div>
  </details>
 </section>
 <p id="scope"></p>
</main>
<footer><div class="mast"><span>Dom the Developer &nbsp;·&nbsp; Mathematical experiments</span><span>Offline viewer &nbsp;·&nbsp; Embedded data</span></div></footer>
<script id="measurements" type="application/json">__DATA__</script>
<script>
'use strict';
const data=JSON.parse(document.getElementById('measurements').textContent);
const series={
 sum:{label:'Sum',color:'#00695d',wash:'#e8f6f0'},
 factor:{label:'Factor',color:'#ad4b17',wash:'#fff1e8'},
 sum_index:{label:'Sum + index',color:'#3454ae',wash:'#edf2ff'},
 factor_index:{label:'Factor + index',color:'#7a4199',wash:'#f6edfb'}
};
const names=Object.keys(series), $=id=>document.getElementById(id);
const fmt=x=>Number(x).toLocaleString('en-US');
const exact=x=>String(x).replace(/\B(?=(\d{3})+(?!\d))/g,',');
const set=(id,v)=>{$(id).textContent=v};
const percent=(u,v)=>{const p=100*u/v;return p>0&&p<0.01?'<0.01%':p<100&&p>99.99?'>99.99%':p.toFixed(2)+'%'};
function time(t){
  let unit='ns',n=t;
  if(t>=1e9){unit='s';n=t/1e9}
  else if(t>=1e6){unit='ms';n=t/1e6}
  else if(t>=1e3){unit='µs';n=t/1e3}
  return n.toLocaleString('en-US',{maximumSignificantDigits:4})+' '+unit
}
const peakIndex=rows=>rows.reduce((k,r,i)=>r[0]>rows[k][0]?i:k,0);
const add=(s,r)=>s+r[0];
let row=data.find(r=>r.id===41), mode='sum', step=0, projection=null;
const run=()=>row.runs[mode];
const ask=(r,key=mode)=>key.startsWith('sum')?'S > '+exact(r[4]):'q ≤ '+fmt(2*r[3]+1);
function selectOptions(el,arr,value){el.innerHTML=arr.map(([v,k])=>'<option value="'+v+'">'+k+'</option>').join('');el.value=String(value)}
function samples(id){
 const subset=data.filter(r=>r.bits===+$('size').value);
 row=subset.find(x=>x.id===id)||subset[0];
 selectOptions($('sample'),subset.map(x=>[x.id,'Input '+String(x.id).padStart(2,'0')]),row.id);
 refresh()
}
function cards(){
 for(const k of names){
  const b=$('mode-'+k),r=row.runs[k];
  b.setAttribute('aria-pressed',k===mode?'true':'false');
  b.innerHTML='<span class="name"><span class="dot"></span>'+series[k].label+'</span><b>'+time(r.total)+'</b><span class="small">'+r.d+' cuts</span>';
  b.title=fmt(r.total)+' ns total'
 }
}
function table(){
 let total=0;
 $('raw').innerHTML=run().data.map((r,i)=>{
  total+=r[0];
  return '<tr id="raw'+i+'"><td>'+(i+1)+'</td><td>'+fmt(r[0])+'</td><td>'+fmt(total)+'</td><td>'+ask(r).replace('>','&gt;')+'</td><td>'+(r[5]?'Yes':'No')+'</td><td>'+fmt(r[3]-r[1])+'</td><td>'+fmt(r[6])+'</td></tr>'
 }).join('');
 set('tableTitle','All '+run().d+' measured cuts for this search')
}
function refresh(){
 set('readSize',row.bits+' bits');set('readSample','Input '+String(row.id).padStart(2,'0'));
 const r=run(),first=r.data[0][0],p=peakIndex(r.data),sum=r.data.reduce(add,0);
 document.documentElement.style.setProperty('--active',series[mode].color);
 for(const k of ['n','q','s'])set(k,exact(row[k]));
 cards();
 set('chartTitle',series[mode].label+' · time per cut');
 set('summary','Cut '+(p+1)+' was slowest at '+time(r.data[p][0])+'. The first cut took '+percent(first,r.total)+' of the full run.');
 const base=mode.startsWith('sum')?'sum':'factor',direct=row.runs[base],idx=row.runs[base+'_index'];
 const t0=idx.data[0][0],later=idx.data.slice(1).reduce(add,0);
 set('takeaway','On this input the '+base+' search took '+time(direct.total)+' without an index and '+time(idx.total)+' with one. The first indexed cut took '+time(t0)+'. Its '+(idx.d-1)+' remaining cuts together took '+time(later)+'.');
 set('overhead','Recorded cuts total '+time(sum)+'. The full run includes another '+time(r.total-sum)+' outside the individual cut timers. The work count adds new linear factors used to build polynomials, block evaluations and individually processed slots. It excludes arithmetic inside polynomial operations.');
 set('fused','A separate fused run took '+time(row.runs.fused.total)+'. It has no individual cut timings and is excluded from the chart.');
 $('slider').max=r.d;
 table();
 inspect(p)
}
function inspect(i){
 const r=run(),a=r.data;
 step=Math.min(r.d-1,Math.max(0,i));
 const z=a[step],lo=z[1],stop=z[2],m=z[3],hit=z[5];
 $('slider').value=String(step+1);
 $('slider').setAttribute('aria-valuetext','Cut '+(step+1)+' of '+r.d+', '+time(z[0]));
 $('prev').disabled=step===0;$('next').disabled=step===r.d-1;
 $('stepName').innerHTML='<b>Cut '+(step+1)+'</b> of '+r.d+(step===0&&mode.endsWith('_index')?' · includes index build':'');
 set('duration',time(z[0]));$('duration').title=fmt(z[0])+' ns';
 set('cumulative',time(a.slice(0,step+1).reduce(add,0)));
 set('slots',fmt(m-lo));set('work',fmt(z[6]));
 set('question',ask(z)+' ?');set('answer',hit?'Yes':'No');
 const odd=(start,end)=>start===end?fmt(start):fmt(start)+' to '+fmt(end);
 set('bounds','The test covers '+(m-lo===1?'q = ':'odd q from ')+odd(2*lo+3,2*m+1)+'. The answer keeps '+odd(2*(hit?lo:m)+3,2*(hit?m:stop)+1)+'.');
 for(const tr of $('raw').children)tr.classList.toggle('chosen',tr.id==='raw'+step);
 draw()
}
function draw(){
 const chart=$('chart'),W=Math.round(chart.clientWidth||720),H=Math.round(chart.clientHeight||310);
 const all=$('compare').checked,keys=all?names.filter(k=>k!==mode).concat(mode):[mode];
 const rows=run().data,allRows=names.flatMap(k=>row.runs[k].data);
 const y0=Math.floor(Math.log10(Math.min(...allRows.map(r=>r[0])))),y1=Math.ceil(Math.log10(Math.max(...allRows.map(r=>r[0]))));
 const maxN=Math.max(...keys.map(k=>row.runs[k].d));
 const l=W<500?54:63,r=W-13,t=33,b=H-36;
 const X=i=>l+(r-l)*i/(maxN-1),Y=v=>b-(Math.log10(v)-y0)*(b-t)/(y1-y0);
 projection={l,r,maxN};
 chart.setAttribute('viewBox','0 0 '+W+' '+H);
 let svg='';
 const line=(x,y,X1,Y1,c,more='')=>'<line x1="'+x+'" y1="'+y+'" x2="'+X1+'" y2="'+Y1+'" stroke="'+c+'" '+more+'/>';
 const text=(x,y,value,anchor='middle',cls='')=>'<text x="'+x+'" y="'+y+'" text-anchor="'+anchor+'" class="'+cls+'">'+value+'</text>';
 for(let e=y0;e<=y1;e++){
  const yy=Y(10**e);
  svg+=line(l,yy,r,yy,'#dce5e4')+text(l-8,yy+4,time(10**e),'end','axis')
 }
 const skip=[1,2,5,10,15,20,25,30,40,50].find(x=>(r-l)*x/(maxN-1)>=34)||maxN;
 const ticks=[1];
 for(let j=skip;j<maxN;j+=skip)if(X(j-1)-X(ticks.at(-1)-1)>25&&X(maxN-1)-X(j-1)>23)ticks.push(j);
 ticks.push(maxN);
 for(const j of ticks)svg+=line(X(j-1),b,X(j-1),b+4,'#9bb1b4')+text(X(j-1),b+17,j,'middle','axis');
 svg+=text((l+r)/2,H-2,'Cut number','middle','axis');
 const x=X(step),y=Y(rows[step][0]),col=series[mode].color;
 svg+=line(x,24,x,b,col,'stroke-dasharray="4 4" opacity="0.62"');
 for(const k of keys){
   const a=row.runs[k].data,chosen=k===mode,color=series[k].color;
   const points=a.map((z,i)=>X(i).toFixed(2)+','+Y(z[0]).toFixed(2)).join(' ');
   svg+='<g opacity="'+(chosen?1:.42)+'"><polyline fill="none" stroke="'+color+'" stroke-width="'+(chosen?2.5:1.55)+'" stroke-linejoin="round" '+(k.endsWith('_index')?'stroke-dasharray="5 3"':'')+' points="'+points+'"/>';
   for(let j=0;j<a.length;j++)svg+='<circle cx="'+X(j)+'" cy="'+Y(a[j][0])+'" r="'+(chosen?(W<420?1.75:2.5):1.35)+'" fill="'+color+'"/>';
   svg+='</g>'
 }
 svg+='<circle cx="'+x+'" cy="'+y+'" r="5.5" stroke="'+col+'" stroke-width="2.8" fill="white"/>';
 const caption='Cut '+(step+1)+' · '+time(rows[step][0]),tw=caption.length*7.15+17,cx=Math.max(tw/2+1,Math.min(W-1-tw/2,x));
 svg+='<rect x="'+(cx-tw/2)+'" y="0.5" width="'+tw+'" height="23" rx="6" fill="'+col+'"/>'+text(cx,16,caption,'middle','tag');
 chart.innerHTML=svg
}
for(const k of names){
 const b=document.createElement('button');b.id='mode-'+k;b.className='mode';
 b.style.setProperty('--c',series[k].color);b.style.setProperty('--wash',series[k].wash);
 b.addEventListener('click',()=>{const was=step,keep=mode.split('_')[0]===k.split('_')[0];mode=k;refresh();if(keep)inspect(was)});
 $('modes').appendChild(b)
}
$('size').addEventListener('change',()=>samples(null));
$('sample').addEventListener('change',()=>{row=data.find(r=>r.id===+$('sample').value);refresh()});
$('slider').addEventListener('input',e=>inspect(Number(e.target.value)-1));
$('compare').addEventListener('change',draw);
$('prev').addEventListener('click',()=>inspect(step-1));
$('next').addEventListener('click',()=>inspect(step+1));
$('first').addEventListener('click',()=>inspect(0));
$('last').addEventListener('click',()=>inspect(run().d-1));
$('peak').addEventListener('click',()=>inspect(peakIndex(run().data)));
function pick(e){
 const {l,r,maxN}=projection;
 const rect=$('chart').getBoundingClientRect();
 const v=Math.round((e.clientX-rect.left-l)*(maxN-1)/(r-l));
 inspect(v)
}
$('chart').addEventListener('click',pick);
window.addEventListener('resize',draw);
window.addEventListener('beforeprint',draw);
window.addEventListener('afterprint',draw);
const sizes=[...new Set(data.map(x=>x.bits))];
selectOptions($('size'),sizes.map(w=>[w,w+' bits']),row.bits);
samples(row.id);
const cuts=data.reduce((n,r)=>n+names.reduce((s,k)=>s+r.runs[k].d,0),0);
set('scope',fmt(cuts)+' timed decisions on '+data.length+' synthetic products across '+sizes.length+' sizes. These are individual observations on a shared system. All recorded nanoseconds are available in the cut table. Setup outside the cut timers is included in the full run.');
</script>
</body>
</html>
"""
def main():
    dest=HERE/'Cut_Timings.html'
    dest.write_text(HTML.replace('__DATA__',pack()),encoding='utf-8')
    print(dest.name, dest.stat().st_size, 'bytes')
if __name__=='__main__':
    main()
