'use strict';
/* ===================== v2.64 BUILDING FLOW TAB =====================
   A third tab on the building sheet (📋 Overview | 📊 Flow | 🛠 Workstations), for every built building:
   - Inputs: per good, what the building wants at full speed, what it gets now, the stock, and who makes it (each supplier
     with its own status and a button that opens its sheet; logs point at the Log Yard / Crew sheet).
   - Outputs: per good, what it makes, and where it goes this second: the next buildings (their use), client orders,
     contracts and village requests that ask for it, the Market (auto-sell) and the stock, with a Keep stock switch.
   - Money: what the building earns per second, what the bottleneck costs, and the next level (cost, speed gain, extra
     earnings and payback time). Read-only except the buttons; it rebuilds its rows at most every BF_DT s. */
const BF_DT=.5;
let bfT=0, bfId='';
function bfSuppliers(k){return BUILDINGS.filter(b=>b.out[k]&&S.buildings[b.id].lvl>0);}
function bfUsers(k,self){return BUILDINGS.filter(b=>b.inp[k]&&b.id!==self&&S.buildings[b.id].lvl>0);}
function bfUse(b,k){const st=S.buildings[b.id],bs=bstat[b.id];if(!st.lvl||!st.on||!bs) return 0;return b.inp[k]*(bs.speed||0)*(bs.f||0)*bInMult(b.id);}
function bfMade(b,k){const bs=bstat[b.id];if(!bs) return 0;return (b.out[k]||0)*(k==='bark'?1:chainYield(b.id))*(bs.speed||0)*(bs.f||0);}
function bfChip(id){const s=statusOf(BMAP[id]);return `<span class="chip ${s.cls}">${Math.round(s.f*100)}%</span>`;}
function bfGo(id,txt){return `<button class="bf-go" data-bfgo="${id}">${txt||BMAP[id].name} →</button>`;}
function bfTakers(k){const a=[],O=S.orders;
  if(O&&O.acts) for(const o of O.acts) if(o.item===k) a.push(`${o.ch!==undefined?'🔗':'📋'} ${o.client} <small>${fmt(o.got)}/${fmt(o.amt)}</small>`);
  if(S.daily&&S.daily.active) for(const o of S.daily.active) if(o.item===k) a.push(`📅 Daily <small>${fmt(o.got)}/${fmt(o.amt)}</small>`);
  const sc=S.seas&&S.seas.st==='run'&&S.seas.c;if(sc) for(const l of sc.lines) if(l.item===k&&l.got<l.amt) a.push(`${sc.e} ${sc.n} <small>${fmt(l.got)}/${fmt(l.amt)}</small>`);
  if(S.vil&&S.vil.req) for(const r of S.vil.req) if(r.item===k) a.push(`🏘️ ${r.who} <small>${fmt(r.got)}/${fmt(r.amt)}</small>`);
  return a;}
function bfNext(b){const st=S.buildings[b.id];if(!st.lvl) return null;const sp0=bSpeed(b.id);st.lvl++;let sp1;try{sp1=bSpeed(b.id);}finally{st.lvl--;}
  const cost=bulkCost(b.cost,b.scale,st.lvl,1),m=typeof bMargin==='function'?bMargin(b.id):0,gain=sp0>0?m*(sp1/sp0-1):0;
  return {cost,spd:sp0>0?sp1/sp0-1:0,gain,pay:gain>1e-9?cost/gain:Infinity,wait:S.coins>=cost?0:(coinRate>1e-9?(cost-S.coins)/coinRate:Infinity)};}
function bfHtml(b){
  const st=S.buildings[b.id],bs=bstat[b.id]||{},sp=bs.speed||0,f=st.on?bs.f||0:0;let h='';
  const ins=Object.keys(b.inp);
  if(ins.length){h+=`<h4>⬇ Inputs</h4>`;
    for(const k of ins){const R=RMAP[k],want=b.inp[k]*sp*bInMult(b.id),got=want*f,short=bs.lim===k&&f<.95,sup=bfSuppliers(k);
      const src=k==='logs'?`<div class="bf-src">🪵 Log Yard <small>${fr(logRate())}/s in · ${fmt(S.res.logs)} stored</small>${bfGo('crew','Crew')}</div>`
        :sup.length?sup.map(s=>`<div class="bf-src">${bfChip(s.id)} ${s.name} <small>makes ${fr(bfMade(s,k))}/s</small>${bfGo(s.id)}</div>`).join('')
        :`<div class="bf-src off">Nothing makes ${R.name.toLowerCase()} yet${BUILDINGS.find(x=>x.out[k])?' '+bfGo(BUILDINGS.find(x=>x.out[k]).id,'Build '+BUILDINGS.find(x=>x.out[k]).name):''}</div>`;
      h+=`<div class="bf-row${short?' short':''}"><div class="bf-h">${svgIcon(R.svg,20)}<b>${R.name}</b><span>${fr(got)} / ${fr(want)}/s</span></div>
        <div class="bar"><i style="width:${want>0?Math.min(100,got/want*100).toFixed(0):0}%"></i></div><small class="bf-st">${fmt(S.res[k])} in stock${short?` · ⏳ this building waits on ${R.name.toLowerCase()}`:''}</small>${src}</div>`;}}
  const outs=Object.keys(b.out);
  if(outs.length){h+=`<h4>⬆ Outputs</h4>`;
    for(const k of outs){const R=RMAP[k],made=bfMade(b,k),use=bfUsers(k,b.id),rt=rates[k]||{s:0},cap=stockCaps()[k],tk=bfTakers(k);
      const dest=use.map(u=>`<div class="bf-src">${bfChip(u.id)} ${u.name} <small>uses ${fr(bfUse(u,k))}/s</small>${bfGo(u.id)}</div>`).join('')
        +tk.map(t=>`<div class="bf-src">${t}</div>`).join('')
        +(canSell(k)?`<div class="bf-src">🛒 Market <small>${S.autosell[k]?`auto-sell ${fr(rt.s)}/s · 🪙${fmt(typeof marketPrice==='function'?marketPrice(k):price(k),2)} each`:'auto-sell off (kept in stock)'}</small><label class="sw"><input type="checkbox" data-bfsell="${k}" ${S.autosell[k]?'checked':''}><span class="tr"></span></label></div>`:'');
      h+=`<div class="bf-row"><div class="bf-h">${svgIcon(R.svg,20)}<b>${R.name}</b><span>+${fr(made)}/s</span></div>
        <small class="bf-st">${fmt(S.res[k])}${cap<Infinity?' / '+fmt(cap):''} in stock${bs.full===k?' · ⛔ store full':''}</small>${dest||'<div class="bf-src off">Nothing uses it yet</div>'}</div>`;}}
  const m=typeof bMargin==='function'?bMargin(b.id):0,lost=typeof advLost==='function'?advLost(b.id,f):0,nx=bfNext(b);
  h+=`<h4>🪙 Money</h4><div class="kv"><div>Earns now</div><div>🪙${fmt(m)}/s</div>${lost>1e-6?`<div>Lost to the bottleneck</div><div class="neg">🪙${fmt(lost)}/s</div>`:''}`;
  if(nx) h+=`<div>Next level</div><div>🪙${fmt(nx.cost)}${nx.wait>0?` · ${nx.wait<Infinity?'in '+fmtTime(nx.wait):'—'}`:' · ready'}</div><div>Speed</div><div>+${(nx.spd*100).toFixed(1)}%</div><div>Extra earnings</div><div>+🪙${fmt(nx.gain)}/s</div><div>Pays back in</div><div>${nx.pay<Infinity?fmtTime(nx.pay):'—'}</div>`;
  h+=`</div>`;
  return h;
}
function bfUpdate(b){
  const W=$('bpFl');if(!W) return;const st=S.buildings[b.id];
  if(!st.lvl||bpTabSel!=='fl'){W.classList.add('hidden');return;}
  W.classList.remove('hidden');
  const now=S.time;if(bfId===b.id&&Math.abs(now-bfT)<BF_DT&&W._h) return;bfT=now;bfId=b.id;
  const h=bfHtml(b);if(W._h===h) return;W.innerHTML=h;W._h=h;
  W.querySelectorAll('[data-bfgo]').forEach(g=>g.onclick=()=>{const id=g.dataset.bfgo;if(id==='crew'){openSheet('crew');if(typeof focusLot==='function') focusLot('yard',true);return;}openSheet('bld',id);if(typeof bpTab==='function') bpTab('fl');if(typeof focusLot==='function') focusLot(id,true);});
  W.querySelectorAll('[data-bfsell]').forEach(c=>c.onchange=()=>{S.autosell[c.dataset.bfsell]=!!c.checked;W._h='';if(typeof render==='function') render();});
}
