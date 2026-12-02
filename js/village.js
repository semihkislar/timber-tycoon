'use strict';
/* ===================== v2.64 VILLAGE REQUESTS & SERVICES =====================
   The village by the south gate becomes a local customer. It does not need house kits to start: settlers on the empty
   lot already ask for timber once the Sawmill runs and VIL_OPEN × forest value is earned this run.
   - Requests: up to vilMax() at once (1, +1 with a Phase II line, +1 from the Village stage). Each asks for a Phase 1–2
     good the factory makes, sized with ordPlan() over VIL_DUR s. They take only the surplus (never a share of the line,
     so nothing downstream starves), or deliver from storage. They need no slot, and an expired one costs nothing.
     Reward = ordPay(amt, good, VIL_DUR, VIL_LO 1.1, VIL_HI 1.4, VIL_INC_K) (a local buyer pays less than a client) × (1 + VIL_STAGE_K × stage) × Post Office, plus goodwill 🤝
     (1 + stage). A new request calls VIL_GAP s after one ends.
   - Services: goodwill buys three village services, Lv 0..VIL_PERK_MAX, prices VIL_PERK_COST[L]:
       🛒 Market Hall  +1% Town Market demand per level (on top of the stage bonus)
       🪓 Woodcutters' Guild  collectors +4% per level
       📯 Post Office  client order and village rewards +5% per level
   Replant clears requests, goodwill and services (the village itself is cleared too); lifetime counters stay. */
const VIL_OPEN=500, VIL_DUR=360, VIL_GAP=75, VIL_LO=1.1, VIL_HI=1.4, VIL_INC_K=.04, VIL_STAGE_K=.1, VIL_PERK_MAX=5, VIL_PERK_COST=[3,6,12,24,48];
const VIL_PERKS=[
  {k:'mkt',e:'🛒',n:'Market Hall',d:L=>`+${L}% Town Market demand`},
  {k:'guild',e:'🪓',n:"Woodcutters' Guild",d:L=>`collectors +${4*L}%`},
  {k:'post',e:'📯',n:'Post Office',d:L=>`order rewards +${5*L}%`},
];
const VIL_FOLK=['🧑‍🌾 Farmer Ilse','👩‍🍳 Baker Mara','🧑‍🏫 Teacher Oren','👨‍🔧 Smith Tavi','👵 Granny Wren','🧑‍⚕️ Doctor Lune','👷 Builder Aki','🎻 Fiddler Pim'];
function vilFresh(){return {req:[],next:0,gw:0,gwLife:0,done:0,failed:0,earned:0,perks:{mkt:0,guild:0,post:0}};}
function vilNorm(s){const f=vilFresh(),v=s.vil&&typeof s.vil==='object'&&!Array.isArray(s.vil)?s.vil:f;
  for(const k of ['next','gw','gwLife','done','failed','earned']) if(!(isFinite(v[k])&&v[k]>=0)) v[k]=0;
  const p=v.perks&&typeof v.perks==='object'&&!Array.isArray(v.perks)?v.perks:{};v.perks={};for(const x of VIL_PERKS) v.perks[x.k]=Math.max(0,Math.min(VIL_PERK_MAX,Math.floor(+p[x.k]||0)));
  v.req=Array.isArray(v.req)?v.req.filter(r=>r&&RMAP[r.item]&&isFinite(r.amt)&&r.amt>0&&isFinite(r.got)&&isFinite(r.reward)&&isFinite(r.ends)).slice(0,3):[];
  s.vil=v;return v;}
function vilState(){if(!S.vil||typeof S.vil!=='object'||!Array.isArray(S.vil.req)) vilNorm(S);return S.vil;}
function vilPerk(k){const v=S.vil;return v&&v.perks?v.perks[k]||0:0;}
function vilOpen(){return !!(S.buildings.sawmill&&S.buildings.sawmill.lvl>0&&S.totalEarned>=VIL_OPEN*cs());}
function vilStage(){return typeof townStage==='function'?townStage():0;}
function vilMax(){return 1+(BUILDINGS.some(b=>BTIER[b.id]===2&&S.buildings[b.id].lvl>0)?1:0)+(vilStage()>=2?1:0);}
function vilGoods(){return RES.filter(r=>typeof townMarketGood==='function'&&townMarketGood(r.id)&&prodRate(r.id)>0.02).map(r=>r.id);}
function vilMake(force){
  const v=vilState(),taken=new Set(v.req.map(r=>r.item)),pool=[];
  for(const k of vilGoods()){if(taken.has(k)&&!force) continue;const pl=ordPlan(k,VIL_DUR,.2);if(pl.ok||force===k) pool.push([k,pl]);}
  const pick=force?pool.find(x=>x[0]===force):pool[Math.floor(Math.random()*pool.length)];if(!pick) return null;
  const [k,pl]=pick,s=vilStage();
  const reward=niceNum(ordPay(pl.amt,k,VIL_DUR,VIL_LO,VIL_HI,VIL_INC_K)*(1+VIL_STAGE_K*s)*(M.orderPay||1));
  return {id:Math.floor(Math.random()*1e9),item:k,amt:pl.amt,got:0,reward,gw:1+s,ends:S.time+VIL_DUR,who:VIL_FOLK[Math.floor(Math.random()*VIL_FOLK.length)]};
}
function vilOffer(force){const v=vilState(),r=vilMake(force);if(!r) return false;v.req.push(r);vilSig='';
  if(typeof toast==='function') toast(`🏘️ ${r.who} asks the mill for <b>${fmt(r.amt)} × ${resName(r.item)}</b>. Open the village to see.`,3600);return true;}
function vilDone(r,offline){const v=vilState(),ix=v.req.indexOf(r);if(ix<0) return;v.req.splice(ix,1);earn(r.reward);v.gw+=r.gw;v.gwLife+=r.gw;v.done++;v.earned+=r.reward;v.next=Math.min(v.next||Infinity,S.time+VIL_GAP);vilSig='';
  if(!offline&&typeof toast==='function') toast(`🏘️ ${r.who} thanks you! +🪙${fmt(r.reward)} · +${r.gw} 🤝 goodwill`,3600,'ms-toast');}
// surplus only, after orders and contracts, before auto-sell
function vilCollect(demand,dt,offline){const v=S.vil;if(!v||!v.req||!v.req.length) return;
  for(const r of v.req.slice()){const k=r.item,reserve=(demand[k]/dt)*Math.max(BUFFER_SEC,dt*1.5),take=Math.min(r.amt-r.got,Math.max(0,S.res[k]-reserve));
    if(take>1e-9){S.res[k]-=take;r.got+=take;} if(r.got>=r.amt-1e-6) vilDone(r,offline);}}
function vilDeliver(id){const v=vilState(),r=v.req.find(x=>x.id===id);if(!r) return 0;const n=Math.min(S.res[r.item]||0,r.amt-r.got);if(n<=0) return 0;S.res[r.item]-=n;r.got+=n;if(r.got>=r.amt-1e-6) vilDone(r,false);if(typeof render==='function') render();return n;}
function vilTick(dt,offline){const v=vilState();
  for(const r of v.req.slice()) if(S.time>=r.ends){v.req.splice(v.req.indexOf(r),1);v.failed++;v.next=Math.min(v.next||Infinity,S.time+VIL_GAP);vilSig='';}
  if(offline||!vilOpen()) return;
  if(!(v.next>0)){v.next=S.time+VIL_GAP;return;}
  if(v.req.length<vilMax()&&S.time>=v.next){v.next=S.time+(vilOffer()?VIL_GAP:20);}
}
function vilPerkCost(k){const L=vilPerk(k);return L>=VIL_PERK_MAX?Infinity:VIL_PERK_COST[L];}
function buyVilPerk(k){const v=vilState(),c=vilPerkCost(k);if(!(c<Infinity)||v.gw<c) return false;v.gw-=c;v.perks[k]++;M=computeMods();vilSig='';
  if(typeof sfx==='function') sfx('buy');if(typeof haptic==='function') haptic(8);if(typeof render==='function') render();return true;}
function vilApply(m){const g=vilPerk('guild'),p=vilPerk('post');if(g) m.colAll*=1+.04*g;if(p) m.orderPay=(m.orderPay||1)*(1+.05*p);}
function vilMktBonus(){return .01*vilPerk('mkt');}
function vilAttn(){const v=S.vil;return v&&v.req?v.req.length:0;}
/* ---------- UI: requests + services under the Town sheet ---------- */
let vilSig='';
function vilHtml(){
  const v=vilState(),open=vilOpen();
  let h=`<h4>📜 Village requests <span class="vil-gw">🤝 ${fmt(v.gw)} goodwill</span></h4>`;
  if(!open) h+=`<div class="hint">🔓 The villagers start asking for timber once your <b>Sawmill</b> runs and you have earned 🪙${fmt(VIL_OPEN*cs())} this run.</div>`;
  else if(!v.req.length) h+=`<div class="hint" id="vilNone">☎️ The villagers are talking it over… a request comes in soon.</div>`;
  else h+=v.req.map(r=>{const R=RMAP[r.item];return `<div class="ord-card vil-card" data-vid="${r.id}"><div class="oc-h"><span class="oc-e big">${r.who.split(' ')[0]}</span><div class="oc-t"><small>Village request</small><b>${r.who.split(' ').slice(1).join(' ')}</b></div></div>
    <div class="io" style="margin:6px 0"><div class="r">${svgIcon(R.svg,22)}<div>${fmt(r.amt)}<small>${R.name}</small></div></div><span class="arr">➜</span><div class="r">${svgIcon('coins',22)}<div>${fmt(r.reward)}<small>+${r.gw} 🤝</small></div></div></div>
    <div class="bstatus"><div class="bar"><i id="vilB${r.id}"></i></div><span class="chip" id="vilT${r.id}"></span></div>
    <div class="brow"><button class="btn wood" data-vdel="${r.id}" id="vilD${r.id}" style="flex:1"></button></div></div>`;}).join('');
  h+=`<h4>🏘️ Village services</h4><div class="list">${VIL_PERKS.map(x=>{const L=vilPerk(x.k),c=vilPerkCost(x.k),max=!(c<Infinity);
    return `<div class="card vil-perk"><div class="ic">${x.e}</div><div><div class="nm">${x.n} <span class="cnt">Lv ${L}/${VIL_PERK_MAX}</span></div><div class="ds">${L?x.d(L):'not built'}${max?'':` · next: ${x.d(L+1)}`}</div></div>
      <button class="btn buy" data-vperk="${x.k}" ${max||v.gw<c?'disabled':''}>${max?'Max':`${L?'Upgrade':'Build'}<small>🤝 ${c}</small>`}</button></div>`;}).join('')}</div>`;
  h+=`<div class="legend">Villagers ask for Phase 1–2 goods your mills make. Requests take only spare stock (your lines never run short for them) and need no order slot. A bigger village asks for more and pays more. Goodwill 🤝 builds village services. Replant clears requests, goodwill and services.</div>`;
  return h;
}
function vilUpdate(){
  if(typeof curSheet==='undefined'||curSheet!=='town') return;const box=$('vilBox');if(!box) return;const v=vilState();
  const sig=vilOpen()+'|'+v.gw+'|'+v.req.map(r=>r.id).join(',')+'|'+VIL_PERKS.map(x=>vilPerk(x.k)).join(',');
  if(sig!==vilSig){vilSig=sig;box.innerHTML=vilHtml();
    box.querySelectorAll('[data-vperk]').forEach(b=>b.onclick=()=>buyVilPerk(b.dataset.vperk));
    box.querySelectorAll('[data-vdel]').forEach(b=>b.onclick=()=>{const k=vilDeliver(+b.dataset.vdel);if(k>0&&typeof floatText==='function'){const rc=b.getBoundingClientRect();floatText(rc.left+rc.width/2,rc.top-4,'+'+fmt(k),$('fxLayer'));}});}
  for(const r of v.req){const b=$('vilB'+r.id),t=$('vilT'+r.id),d=$('vilD'+r.id);if(b) b.style.width=Math.min(100,r.got/r.amt*100).toFixed(1)+'%';
    if(t){const tx=`${fmt(r.got)} / ${fmt(r.amt)} · ⏱ ${fmtTime(Math.max(0,r.ends-S.time))}`;if(t._t!==tx){t.textContent=tx;t._t=tx;}}
    if(d){const k=Math.min(S.res[r.item]||0,r.amt-r.got),dh=`📦 Deliver from storage (${fmt(k)})`;if(d._h!==dh){d.innerHTML=dh;d._h=dh;}d.disabled=k<1;}}
}
