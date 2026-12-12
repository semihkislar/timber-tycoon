'use strict';

/* ===================== v2.4 MANAGERS, FIRE & FIREFIGHTING (logic + UI) ===================== */
const RARITY={C:{n:'Common',c:'#8a96a4',cm:1,rm:1},R:{n:'Rare',c:'#2f86d8',cm:1.6,rm:1.3},E:{n:'Epic',c:'#9a4ad8',cm:2.5,rm:1.6},L:{n:'Legendary',c:'#e39a18',cm:4,rm:2}};
const MGR_MAX=10;
const SKILLS={
  speed:{n:'Pace Setter',e:'⚡',d:(l,rm)=>`+${Math.round(mgrSkillV('speed',l,rm)*100)}% production speed`},
  double:{n:'Lucky Batch',e:'🎲',d:(l,rm)=>`${Math.round(mgrSkillV('double',l,rm)*100)}% chance to double each batch`},
  thrift:{n:'Lean Line',e:'♻️',d:(l,rm)=>`−${Math.round(mgrSkillV('thrift',l,rm)*100)}% input use`},
  storage:{n:'Stock Master',e:'📦',d:(l,rm)=>`+${Math.round(mgrSkillV('storage',l,rm)*100)}% storage capacity`},
  orders:{n:'Client Charmer',e:'🤝',d:(l,rm)=>`+${Math.round(mgrSkillV('orders',l,rm)*100)}% reward on every client order`},
  safety:{n:'Fire Marshal',e:'🧯',d:(l,rm)=>`−${Math.round(mgrSkillV('safety',l,rm)*100)}% fire risk here, −${Math.round(l*2*rm)}% everywhere`},
};
function mgrSkillV(k,l,rm){
  if(k==='speed') return (.05+.025*l)*rm;
  if(k==='double') return Math.min(.6,(.04+.016*l)*rm);
  if(k==='thrift') return Math.min(.5,(.04+.016*l)*rm);
  if(k==='storage') return (.3+.15*l)*rm;
  if(k==='orders') return (.1+.04*l)*rm;
  if(k==='safety') return Math.min(.9,(.45+.05*l)*rm);
  return 0;
}
// one unique, hand-made manager per building (no random rolls); look indexes SKINS / HAIRS
const MANAGERS=[
  {id:'emre',bid:'sawmill',name:'Emre Yıldız',from:'İzmir',r:'C',skill:'speed',look:{f:0,skin:2,hair:0,style:'short',beard:1,out:'vest',col:'#e8742a'}},
  {id:'aylin',bid:'peeler',name:'Aylin Durmaz',from:'Artvin',r:'R',skill:'thrift',look:{f:1,skin:1,hair:2,style:'pony',out:'vest',col:'#7ab04a',glasses:1}},
  {id:'sofia',bid:'chipper',name:'Sofia Rossi',from:'Torino',r:'C',skill:'storage',look:{f:1,skin:0,hair:3,style:'pony',out:'vest',col:'#3aa0d8'}},
  {id:'mert',bid:'kiln',name:'Mert Demir',from:'Bursa',r:'R',skill:'safety',look:{f:0,skin:1,hair:2,style:'crew',beard:2,out:'vest',col:'#d84a3a',hatc:'#d8301e'}},
  {id:'elif',bid:'carpentry',name:'Elif Kaya',from:'Ankara',r:'R',skill:'double',look:{f:1,skin:1,hair:1,style:'long',out:'suit',col:'#6a3a2a',tie:'#e8c43a',glasses:1}},
  {id:'kwame',bid:'pellet',name:'Kwame Mensah',from:'Accra',r:'R',skill:'thrift',look:{f:0,skin:5,hair:6,style:'bald',beard:1,out:'vest',col:'#9a6ad8',glasses:1}},
  {id:'yuki',bid:'paper',name:'Yuki Tanaka',from:'Osaka',r:'E',skill:'speed',look:{f:1,skin:0,hair:6,style:'bun',out:'suit',col:'#2a4a5a',tie:'#4ac0a0'}},
  {id:'defne',bid:'furniture',name:'Defne Aydın',from:'İstanbul',r:'E',skill:'double',look:{f:1,skin:1,hair:7,style:'long',out:'suit',col:'#2e2e3a',tie:'#e85a9a'}},
  {id:'baran',bid:'beamsaw',name:'Baran Aksoy',from:'Kastamonu',r:'R',skill:'speed',look:{f:0,skin:1,hair:1,style:'crew',beard:1,out:'vest',col:'#c8963a'}},   // v2.28
  {id:'ingrid',bid:'glulam',name:'Ingrid Larsen',from:'Trondheim',r:'E',skill:'thrift',look:{f:1,skin:0,hair:3,style:'bun',out:'vest',col:'#5a8a9a',glasses:1}},   // v2.28
  {id:'lucas',bid:'atelier',name:'Lucas Moreau',from:'Lyon',r:'E',skill:'thrift',look:{f:0,skin:0,hair:4,style:'short',out:'suit',col:'#1c1c22',tie:'#d8a930'}},
  {id:'zeynep',bid:'parquet',name:'Zeynep Çelik',from:'Trabzon',r:'E',skill:'storage',look:{f:1,skin:2,hair:1,style:'pony',out:'suit',col:'#5a3a22',tie:'#f5c84c',glasses:1}},
  {id:'priya',bid:'stationer',name:'Priya Sharma',from:'Mumbai',r:'L',skill:'orders',look:{f:1,skin:3,hair:0,style:'long',out:'suit',col:'#1f3a5a',tie:'#f5c84c'}},
  {id:'can',bid:'cabinetry',name:'Can Öztürk',from:'Antalya',r:'L',skill:'speed',look:{f:0,skin:1,hair:5,style:'short',beard:1,out:'suit',col:'#3a2418',tie:'#d8a930',glasses:1}},
  {id:'hana',bid:'framer',name:'Hana Novák',from:'Brno',r:'L',skill:'storage',look:{f:1,skin:0,hair:4,style:'short',out:'suit',col:'#7a3a24',tie:'#e2b877'}},   // v2.28
  {id:'leyla',bid:'panelpress',name:'Leyla Erdem',from:'Düzce',r:'E',skill:'thrift',look:{f:1,skin:1,hair:0,style:'pony',out:'vest',col:'#b8703a',glasses:1}},   // v2.33
  {id:'matteo',bid:'decorstudio',name:'Matteo Bianchi',from:'Milano',r:'L',skill:'speed',look:{f:0,skin:0,hair:1,style:'short',beard:1,out:'suit',col:'#2e3a2e',tie:'#d8a930'}},   // v2.33
  {id:'isabella',bid:'showroom',name:'Isabella García',from:'Sevilla',r:'L',skill:'double',look:{f:1,skin:2,hair:0,style:'bun',out:'suit',col:'#6a1f3a',tie:'#f5d36a'}},
];
const MGR_OF={}; MANAGERS.forEach(m=>MGR_OF[m.bid]=m);
const MGR_MAP={}; MANAGERS.forEach(m=>MGR_MAP[m.id]=m);
function mgrLvl(bid){const m=MGR_OF[bid];const n=+(m&&S.mgr&&S.mgr[m.id]);return (n>0&&isFinite(n))?Math.min(MGR_MAX,Math.floor(n)):0;}
function mgrRm(bid){return RARITY[MGR_OF[bid].r].rm;}
const MGR_SKCAP={double:.6,thrift:.5,safety:.9};
function mgrSkill(bid,k){const l=mgrLvl(bid);if(!l) return 0;const m=MGR_OF[bid];if(m.skill!==k) return 0;const v=mgrSkillV(k,l,RARITY[m.r].rm),x=typeof wsSetMgr==='function'?wsSetMgr(bid):1;return x>1?Math.min(MGR_SKCAP[k]||Infinity,v*x):v;}   // v2.36: 🏅 Master Set doubles the skill
function mgrSpd(bid){const l=mgrLvl(bid);if(!l) return 1;return (1+.02+.01*l)*(1+mgrSkill(bid,'speed'));}   // every manager: +3..12% base, plus their skill
function mgrIn(bid){return 1-mgrSkill(bid,'thrift');}
function mgrOut(bid){return 1+mgrSkill(bid,'double');}
function mgrSto(bid){return 1+mgrSkill(bid,'storage');}
function mgrOrders(){let b=0;for(const m of MANAGERS) if(m.skill==='orders') b+=mgrSkill(m.bid,'orders');return 1+b;}
/* v2.13 rebalance: level-ups ×2.2 (was ×3.2: Lv 10 cost 35,000× the hire, now ~1,200×), rarity cost = rarity power
   (was ×1.6/×2.5/×4 cost for ×1.3/×1.6/×2 effect, so rarer managers were worse value per coin), Seeds only from Lv 7. */
const MGR_UP=2.2;
/* v2.51: hire stays 1000× the building × rarity on a first run. After a Replant, keptCoin (25 s of income),
   and each level is still ×2.2 on that hire price. Seeds from Lv 7 are unchanged. */
const MGR_SEC=25;
function mgrHireCost(m){return keptCoin(BMAP[m.bid].cost*1000*RARITY[m.r].rm,MGR_SEC);}
function mgrUpCost(m,l){return {coins:mgrHireCost(m)*Math.pow(MGR_UP,l),seeds:l>=6?l-5:0};}
/* value of a building's output per second at the current speed (for the cost-vs-benefit line) */
function bldValueRate(bid){const b=BMAP[bid],st=bstat[bid];if(!b||!st||!S.buildings[bid].lvl) return 0;let v=0;for(const k in b.out) v+=b.out[k]*(st.speed||0)*(st.f||0)*price(k);return v;}
/* what hiring / the next level adds: speed ratio, ≈coins/s and payback time */
function mgrGain(m){const l=mgrLvl(m.bid),R=RARITY[m.r].rm;const sp=L=>L?(1.02+.01*L)*(1+(m.skill==='speed'?mgrSkillV('speed',L,R):0)):1;
  const r=sp(l+1)/sp(l),v=bldValueRate(m.bid)*(r-1),c=l?mgrUpCost(m,l).coins:mgrHireCost(m);return {pct:(r-1)*100,v,pay:v>0?c/v:Infinity};}
function mgrAvail(m){const b=BMAP[m.bid];return S.buildings[m.bid].lvl>0&&(!b.premium||S.premium.lvl>0);}
function hireMgr(id){const m=MGR_MAP[id];if(!m||mgrLvl(m.bid)||!mgrAvail(m)) return false;const c=mgrHireCost(m);if(S.coins+1e-9<c) return false;
  S.coins-=c;S.mgr[m.id]=1;staffMigrateFromMgr();M=computeMods();sfx('unlock');scene.mgrPoof=m.bid;
  toast(`${RARITY[m.r].n==='Legendary'?'🌟':'🤝'} <b>${m.name}</b> now runs the ${BMAP[m.bid].name}! ${SKILLS[m.skill].e} ${SKILLS[m.skill].n}: ${SKILLS[m.skill].d(1,RARITY[m.r].rm)}`,4200,'ms-toast');
  checkAch&&checkAch();return true;}
function levelMgr(id){const m=MGR_MAP[id];const l=m?mgrLvl(m.bid):0;if(!l||l>=MGR_MAX) return false;const c=mgrUpCost(m,l);if(S.coins+1e-9<c.coins||S.seeds<c.seeds) return false;
  S.coins-=c.coins;S.seeds-=c.seeds;S.mgr[m.id]=l+1;{const w=(S.staff&&S.staff.team||[]).find(x=>x.mgrId===m.id);if(w){w.skill=Math.min(5,Math.ceil((l+1)/2));}}M=computeMods();sfx('buy');scene.mgrPoof=m.bid;
  toast(`⬆ <b>${m.name}</b> → Lv ${l+1}: ${SKILLS[m.skill].d(l+1,RARITY[m.r].rm)}`);return true;}

/* ---------- fire ---------- */
const FIRE_BASE=1/4500, FIRE_HP=12, FIRE_BURN=60, FIRE_COOL=120, FIRE_GRACE=300;
const FIRE_RISK={kiln:3,pellet:2,peeler:1,sawmill:1.2,chipper:1,carpentry:.8,paper:.8,furniture:.8,beamsaw:1.2,glulam:.9,panelpress:.9};   // v2.28 · v2.33
const STATION_COST=6e4, STATION_MAX=5;
/* v2.45: keep the v2.4 ladder as the early-game floor, but do not let late-run income or
   Replant forest value make a whole safety system cost less than loose change. */
const STATION_SEC=[15,45,120,300,600];
function stationLvl(){return (S.station&&S.station.lvl)||0;}
function stationBase(l){return STATION_COST*Math.pow(6,l);}
function stationInc(){return typeof mishInc==='function'?mishInc():Math.max(coinRate||0,2*cs());}
function stationAsk(l){return Math.max(stationBase(l)*cs(),STATION_SEC[l]*stationInc());}
function stationCost(l){const cur=l===undefined||l===stationLvl();l=l===undefined?stationLvl():Math.max(0,Math.min(STATION_MAX-1,Math.floor(l)||0));return cur?priceLock('station',l,()=>stationAsk(l)):stationAsk(l);}   // v2.64.1: set once per level
function stationVisible(){return stationLvl()>0||S.buildings.kiln.lvl>0||S.fireStats.n>0;}
function stationDelay(){const l=stationLvl();const cut=typeof staffFireDelayCut==='function'?staffFireDelayCut():0;return Math.max(4,20-3*l-cut);}
function stationSpray(){return 1.5+.5*stationLvl();}
function onFire(bid){return !!(S.fires&&S.fires[bid]);}
function fireRisk(bid){
  if(!FIRE_RISK[bid]) return 0;
  let r=FIRE_BASE*FIRE_RISK[bid]*(1-.1*stationLvl())*(M?M.fire:1);
  r*=1-mgrSkill(bid,'safety');
  for(const m of MANAGERS) if(m.skill==='safety'&&mgrLvl(m.bid)) r*=1-.02*mgrLvl(m.bid)*RARITY[m.r].rm;
  if(typeof staffEngFire==='function') r*=staffEngFire(bid);
  if(typeof staffFireCut==='function') r*=(1-staffFireCut());
  if(typeof fmSafe==='function'){const s=fmSafe(bid); if(s>0&&s<=1&&isFinite(s)) r*=s;}   // v2.63 Safety foreman, on top of the Fire Marshal and the station
  if(S.wx){const w=weatherId();if(w==='rain'||w==='snow') r*=.7;if(seasonIdx()===3) r*=1.2;}
  return r>0?r:0;
}
function startFire(bid){
  if(!S.buildings[bid]||!S.buildings[bid].lvl||onFire(bid)) return false;
  S.fires[bid]={t:0,hp:FIRE_HP,max:FIRE_HP,taps:0,eta:stationLvl()?stationDelay()+7:-1};
  sfx&&sfx('event'); toast(`🔥 <b>Fire at the ${BMAP[bid].name}!</b> ${stationLvl()?'The fire brigade is on its way — tap the flames to help!':'Tap the flames to put it out!'}`,4200);
  return true;
}
function fireTick(dt,offline){
  if(!S.fires) return;
  for(const bid in S.fires){const f=S.fires[bid];f.t+=dt;
    if(f.eta>=0&&f.t>=f.eta){f.hp-=stationSpray()*dt;f.spray=1;}
    if(f.hp<=0){extinguish(bid,f.taps>=f.max*.5?'tap':'truck',offline);continue;}
    if(f.t>=FIRE_BURN){delete S.fires[bid];S.fireCool=S.time+FIRE_COOL;if(!offline) toast(`🧯 The fire at the ${BMAP[bid].name} burnt out. Repairs done, back to work!`);scene.smoulder=scene.smoulder||{};scene.smoulder[bid]=8;}}
  if(offline||S.time<FIRE_GRACE||(S.fireCool||0)>S.time||Object.keys(S.fires).length) return;
  let built=0; for(const b of MAIN_BLD) if(S.buildings[b.id].lvl) built++; if(built<3) return;
  for(const b of MAIN_BLD){const st=S.buildings[b.id];if(!st.lvl||!st.on) continue;if(Math.random()<fireRisk(b.id)*dt){startFire(b.id);break;}}
}
function tapFire(bid){const f=S.fires[bid];if(!f) return false;f.hp-=1;f.taps++;scene.fireTap={bid,t:0};if(f.hp<=0) extinguish(bid,'tap');return true;}
function extinguish(bid,by,offline){
  const f=S.fires[bid];if(!f) return; delete S.fires[bid]; S.fireCool=S.time+FIRE_COOL; S.fireStats.n++; if(by==='tap') S.fireStats.tap++;
  const r=by==='tap'?Math.max(150*cs(),coinRate*30):Math.max(50*cs(),coinRate*10); earn(r);   // v2.51: the coin floor follows forest value; the income term was already there
  scene.smoulder=scene.smoulder||{}; scene.smoulder[bid]=6; scene.fireOut={bid,t:0,r,by};
  if(!offline){toast(by==='tap'?`🧑‍🚒 <b>Fire out!</b> You saved the ${BMAP[bid].name}: +${fmt(r)} coins hero bonus`:`🚒 <b>The fire brigade put out the fire</b> at the ${BMAP[bid].name}. Insurance paid +${fmt(r)}`,3800,'ms-toast');sfx('unlock');}
  checkAch&&checkAch();
}
function buyStation(){const l=stationLvl();if(l>=STATION_MAX) return false;const c=stationCost();if(S.coins+1e-9<c) return false;
  S.coins-=c;S.station.lvl=l+1;M=computeMods();sfx('unlock');stationPoof();
  toast(l?`🚒 Fire Station → Lv ${l+1}: fire risk −${(l+1)*10}%, the truck rolls out in ${stationDelay()}s and sprays faster`:`🚒 <b>Fire Station built!</b> A fire truck now answers every fire automatically.`,4200,'ms-toast');
  for(const bid in S.fires){const f=S.fires[bid];if(f.eta<0) f.eta=f.t+stationDelay()+7;}
  return true;}

/* ---------- portraits (SVG, drawn in code) ---------- */
function portraitSVG(m,size){
  const L=m.look,sk=SKINS[L.skin],hr=HAIRS[L.hair],R=RARITY[m.r],id='pg'+m.id;size=size||56;
  const suit=L.out==='suit', body=suit?L.col:'#e8e4dc';
  let h=`<svg viewBox="0 0 64 64" width="${size}" height="${size}" class="portrait"><defs><radialGradient id="${id}" cx="50%" cy="38%" r="65%"><stop offset="0" stop-color="#fff6e0"/><stop offset="1" stop-color="${R.c}"/></radialGradient>
    <clipPath id="${id}c"><circle cx="32" cy="32" r="29"/></clipPath></defs><circle cx="32" cy="32" r="31" fill="${R.c}"/><circle cx="32" cy="32" r="29" fill="url(#${id})"/><g clip-path="url(#${id}c)">`;
  if(L.style==='long') h+=`<path d="M17 30 Q16 52 22 56 L42 56 Q48 52 47 30 Z" fill="${shade(hr,.85)}"/>`;
  // shoulders / outfit
  h+=`<path d="M8 66 Q9 47 24 44 L40 44 Q55 47 56 66 Z" fill="${body}"/>`;
  if(suit){h+=`<path d="M26 44 L32 56 L38 44 Z" fill="#f6f4ee"/><path d="M30.6 46 L33.4 46 L34.4 58 L32 61 L29.6 58 Z" fill="${L.tie||'#c83a2e'}"/><path d="M24 44 L31 58 L26 60 Z M40 44 L33 58 L38 60 Z" fill="${shade(L.col,.75)}"/>`;}
  else {h+=`<path d="M10 66 Q11 49 22 45.5 L28 45 L30 66 Z M54 66 Q53 49 42 45.5 L36 45 L34 66 Z" fill="${L.col}"/><rect x="11" y="56" width="18" height="2.2" fill="#eef2f4" opacity=".9"/><rect x="35" y="56" width="18" height="2.2" fill="#eef2f4" opacity=".9"/>`;}
  h+=`<rect x="28" y="36" width="8" height="9" rx="3" fill="${shade(sk,.88)}"/><ellipse cx="32" cy="27" rx="11" ry="12.5" fill="${sk}"/><ellipse cx="21.3" cy="28" rx="2" ry="3" fill="${shade(sk,.9)}"/><ellipse cx="42.7" cy="28" rx="2" ry="3" fill="${shade(sk,.9)}"/>`;
  // hair
  if(L.style!=='bald'){
    if(L.style==='crew') h+=`<path d="M21.5 24 Q22 14 32 14 Q42 14 42.5 24 Q38 19 32 19 Q26 19 21.5 24 Z" fill="${hr}"/>`;
    else h+=`<path d="M20.5 27 Q19 13 32 13 Q45 13 43.5 27 Q42 19 35 18.5 Q30 22 22 22 Q21 24 20.5 27 Z" fill="${hr}"/>`;
    if(L.style==='bun') h+=`<circle cx="32" cy="11.5" r="5" fill="${hr}"/>`;
    if(L.style==='pony') h+=`<path d="M42 19 Q50 24 46 36 Q44 28 41 24 Z" fill="${hr}"/>`;
  } else h+=`<path d="M22 22 Q24 15 32 15 Q40 15 42 22" fill="none" stroke="${shade(sk,.85)}" stroke-width="1.5" opacity=".6"/>`;
  if(L.beard===2) h+=`<path d="M26.5 31.6 Q32 29.4 37.5 31.6 Q36 33.4 32 32.4 Q28 33.4 26.5 31.6 Z" fill="${hr}"/>`;
  else if(L.beard) h+=`<path d="M21.5 28 Q22 40 32 40.5 Q42 40 42.5 28 Q41 34 37 35 Q32 33 27 35 Q23 34 21.5 28 Z" fill="${hr}" opacity=".95"/>`;
  // face
  h+=`<ellipse cx="27.5" cy="27.5" rx="1.5" ry="1.8" fill="#2a1a12"/><ellipse cx="36.5" cy="27.5" rx="1.5" ry="1.8" fill="#2a1a12"/><circle cx="28" cy="27" r=".5" fill="#fff"/><circle cx="37" cy="27" r=".5" fill="#fff"/>
    <path d="M25 23.5 Q27.5 22.4 30 23.5 M34 23.5 Q36.5 22.4 39 23.5" stroke="${shade(hr,.8)}" stroke-width="1.1" fill="none" stroke-linecap="round"/>
    <path d="M28.5 33.2 Q32 35.8 35.5 33.2" stroke="#8a3a2a" stroke-width="1.3" fill="none" stroke-linecap="round"/><ellipse cx="25" cy="31.5" rx="2" ry="1.1" fill="#e88a7a" opacity=".35"/><ellipse cx="39" cy="31.5" rx="2" ry="1.1" fill="#e88a7a" opacity=".35"/>`;
  if(L.glasses) h+=`<g fill="none" stroke="#2a2a2e" stroke-width="1.2"><circle cx="27.5" cy="27.6" r="3.4"/><circle cx="36.5" cy="27.6" r="3.4"/><path d="M30.9 27.4 L33.1 27.4"/></g>`;
  if(L.out==='vest') h+=`<path d="M19 16.5 Q20 8 32 8 Q44 8 45 16.5 L47 18 Q32 15 17 18 Z" fill="${L.hatc||'#f7f7f2'}" stroke="${L.hatc?shade(L.hatc,.7):'#c8c8c0'}" stroke-width=".6"/>`;
  h+=`</g><circle cx="32" cy="32" r="30" fill="none" stroke="${shade(R.c,1.25)}" stroke-width="1.5" opacity=".8"/></svg>`;
  return h;
}
function mgrHumanLook(m){if(m._look) return m._look;const L=m.look;
  return m._look={female:!!L.f,skin:SKINS[L.skin],hair:HAIRS[L.hair],style:L.style==='crew'?'crew':L.style,beard:L.beard===1?HAIRS[L.hair]:null,mus:L.beard===2?HAIRS[L.hair]:null,
    hat:L.out==='vest'?'hard':null,hatc:L.hatc||'#f7f7f2',shirt:L.out==='suit'?L.col:'#e8e4dc',vest:L.out==='vest'?L.col:null,suit:L.out==='suit',tie:L.tie,glasses:!!L.glasses,
    plaid:null,pants:L.out==='suit'?shade(L.col,.8):'#2e3440',boots:'#1a1a1e'};}

/* ---------- Staff sheet (managers + fire station) ---------- */
let staffSig='';
function mgrBtnHtml(m){const l=mgrLvl(m.bid);if(!mgrAvail(m)&&!l) return {h:`🔒 Build the ${BMAP[m.bid].name}`,dis:true};
  if(!l){const c=mgrHireCost(m);return {h:costBtnHtml('🤝 Hire',c),dis:S.coins+1e-9<c};}
  if(l>=MGR_MAX) return {h:'★ Max level',dis:true};
  const c=mgrUpCost(m,l);return {h:costBtnHtml(`⬆ Lv ${l+1}`+(c.seeds?` · ${c.seeds}🌱`:''),c.coins),dis:S.coins+1e-9<c.coins||S.seeds<c.seeds};}
function mgrCardHtml(m,compact){const R=RARITY[m.r],sk=SKILLS[m.skill],l=mgrLvl(m.bid);
  return `<div class="mgr-card${l?' hired':''}${compact?' compact':''}" data-id="${m.id}" style="--rc:${R.c}"><div class="mg-p">${portraitSVG(m,compact?50:58)}</div>
    <div class="mg-b"><div class="mg-n">${m.name} <span class="mg-r">${R.n}</span></div><div class="mg-s">${compact?'':`${BMAP[m.bid].icon} ${BMAP[m.bid].name} · `}<span class="mg-lv">${l?'Lv '+l:'from '+m.from}</span></div>
    <div class="mg-k">${sk.e} <b>${sk.n}</b>: <span class="mg-kd"></span></div><div class="mg-g"></div></div><button class="btn buy small mg-btn"></button></div>`;}
function mgrCardUpdate(el){const m=MGR_MAP[el.dataset.id];if(!m) return;const l=mgrLvl(m.bid),R=RARITY[m.r];
  const kd=`${SKILLS[m.skill].d(Math.max(1,l),R.rm)}${l?` · +${Math.round(((1.04+.02*l)-1)*100)}% speed`:''}`;const ke=el.querySelector('.mg-kd');if(ke._t!==kd){ke.textContent=kd;ke._t=kd;}
  {const g=mgrGain(m),ge=el.querySelector('.mg-g');if(ge){const gt=l>=MGR_MAX?'Max level':`${l?'Next level':'Hire'}: +${g.pct.toFixed(1)}% speed${g.v>0?` ≈ +${fmt(g.v)}/s · pays back in ${isFinite(g.pay)?fmtTime(g.pay):'—'}`:''}${m.skill!=='speed'?' + skill':''}`;if(ge._t!==gt){ge.textContent=gt;ge._t=gt;}}}
  el.classList.toggle('hired',!!l);el.querySelector('.mg-lv').textContent=l?'Lv '+l+(l>=MGR_MAX?' ★':''):'from '+m.from;
  const b=mgrBtnHtml(m),bt=el.querySelector('.mg-btn');if(!bt) return;if(bt._h!==b.h){bt.innerHTML=b.h;bt._h=b.h;}bt.disabled=b.dis;}
function wireMgrCards(root){root.querySelectorAll('.mgr-card').forEach(el=>{const _btn=el.querySelector('.mg-btn');if(!_btn||!el.dataset.id) return;_btn.onclick=e=>{e.stopPropagation();const m=MGR_MAP[el.dataset.id];if(!m) return;
  if(mgrLvl(m.bid)) levelMgr(m.id); else hireMgr(m.id); staffSig='';bpSig='';render();};});}
let staffTab='team';
function staffTabBtn(id,label){return `<button class="stab${staffTab===id?' on':''}" data-tab="${id}">${label}</button>`;}
function staffWorkerCard(w){
  const R=RARITY[w.rarity]||RARITY.C, role=STAFF_ROLES[w.role]||{n:w.role,e:'?',effect:()=>'—' };
  const wage=staffWageOf(w), traits=(w.traits||[]).map(t=>STAFF_TRAITS[t]?`${STAFF_TRAITS[t].e} ${STAFF_TRAITS[t].n}`:t).join(' · ');
  const assign=(w.role==='mill'||w.role==='engineer')?(w.assign?`${BMAP[w.assign]?BMAP[w.assign].icon+' '+BMAP[w.assign].name:w.assign}`:'<i>unassigned</i>'):(role.area||'');
  const train=w.train?`🎓 training ${Math.max(0,Math.ceil(w.train.left))}s → ${w.train.to}`:`skill ${w.skill}${w.skill>=STAFF_SKILL_MAX?' ★':''}`;
  const en=Math.round(w.energy||100);
  const col=typeof fmPhase==='function'?fmPhase(w):0;
  const plant=typeof pmIs==='function'&&pmIs(w);
  let btns='';
  if(w.founding&&w.mgrId){
    const m=MGR_MAP[w.mgrId]; if(m){const b=mgrBtnHtml(m); btns=`<button class="btn buy small mg-btn staff-btn" data-mgr="${m.id}" ${b.dis?'disabled':''}>${b.h}</button>`;}
  } else {
    if(!col&&!plant&&(w.role==='mill'||w.role==='engineer')) btns+=`<button class="btn wood small staff-btn" data-assign="${w.id}">${w.assign?'↔ Move':'📍 Assign'}</button>`;
    if(!w.train&&(w.skill||1)<STAFF_SKILL_MAX&&!plant) btns+=`<button class="btn buy small staff-btn" data-train="${w.id}">🎓 Train → ${(w.skill||1)+1}<small>🪙 ${fmt(staffTrainCost(w))}</small></button>`;
    if(typeof fmOpen==='function'&&fmOpen()&&typeof fmEligible==='function'&&fmEligible(w)) btns+=`<button class="btn gold small staff-btn" data-fmp="${w.id}" style="min-height:44px">🧢 Promote</button>`;
    if(col) btns+=`<button class="btn wood small staff-btn" data-fff="${w.id}" style="min-height:44px">${typeof fmFocusLabel==='function'?fmFocusLabel(fmFocus(w)):'Speed'} · Focus</button>`;
    if(col) btns+=`<button class="btn ghost small staff-btn" data-fmd="${w.id}" style="min-height:44px">Demote</button>`;
    if(typeof pmGate==='function'&&pmGate()&&typeof pmEligible==='function'&&pmEligible(w)&&!(typeof pmOf==='function'&&pmOf())) btns+=`<button class="btn gold small staff-btn" data-pmp="${w.id}" style="min-height:44px">🎩 Plant Manager</button>`;
    if(plant) btns+=`<button class="btn ghost small staff-btn" data-pmd="${w.id}" style="min-height:44px">Step down</button>`;
    if(staffCapRoom(w.role)<0) btns+=`<button class="btn ghost small staff-btn sc-go" data-letgo="${w.id}">${staffLetGoArm===w.id?'Tap again to let go':'Let go'}</button>`;   // v2.22.1: only when the role is over its limit
  }
  const fl=(typeof SW!=='undefined'&&SW.flashWid===w.id&&performance.now()<SW.flashUntil)?' sw-flash':'', sl=(typeof SW!=='undefined'&&SW.sel===w.id)?' sw-sel':'';
  const stx=typeof swStatus==='function'?swStatus(w):'';
  return `<div class="mgr-card hired staff-card${fl}${sl}${staffOnBreak(w)?' on-break':''}" data-wid="${w.id}" style="--rc:${R.c}"><button class="mg-p sw-find" data-find="${w.id}" title="Show ${w.name} in the world" aria-label="Show ${w.name} in the world">${staffPortrait(w,52)}<span class="sw-pin">📍</span></button>
    <div class="mg-b"><div class="mg-n">${w.founding?'⭐ ':''}${w.name} <span class="mg-r">${w.founding?'Foreman · ':''}${R.n}</span></div>
    <div class="mg-s">${role.e} ${role.n} · ${train}${w.founding?' · wage waived':` · 🪙 ${fr(wage)}/s`}</div>
    <div class="mg-k">${col?`🧢 Phase ${TIER_S[col]} · ${fmFocusLabel(fmFocus(w))} · ${fmEffectText(w)} on that column`:plant?`🎩 Plant Manager · +3% speed on the Research Lab`:`${role.effect(w.skill)} · ${assign}`}</div>${!w.train&&!plant&&(w.skill||1)<STAFF_SKILL_MAX?`<div class="mg-tg">🎓 Next level: ${staffTrainGain(w).txt}</div>`:''}${stx?`<div class="mg-st">${stx}</div>`:''}
    <div class="mg-g">${traits||'—'}${!(S.prefs&&S.prefs.fatigue===false)&&!(w.traits||[]).includes('steady')?` · ⚡ ${en}%`:''}${staffState().unpaid&&!w.founding?' · <b style="color:#b33">unpaid 50%</b>':''}</div></div>
    <div class="staff-actions">${btns}</div></div>`;
}
function staffCandCard(c){
  const R=RARITY[c.rarity]||RARITY.C, role=STAFF_ROLES[c.role]||{n:c.role,e:'?',effect:()=>'—'};
  const cost=staffHireCostOf({skill:c.skill,rarity:c.rarity});
  const traits=(c.traits||[]).map(t=>STAFF_TRAITS[t]?`${STAFF_TRAITS[t].e} ${STAFF_TRAITS[t].n}`:t).join(' · ');
  const k=staffCapKey(c.role), cap=staffCap(k), n=staffCapCount(k), full=n>=cap, dis=full||S.coins+1e-9<cost;
  return `<div class="mgr-card staff-card${full?' cand-full':''}" data-cid="${c.id}" style="--rc:${R.c}"><div class="mg-p">${staffPortrait(c,52)}</div>
    <div class="mg-b"><div class="mg-n">${c.name} <span class="mg-r">${R.n}</span></div>
    <div class="mg-s">${role.e} ${role.n} · skill ${c.skill} · wage 🪙 ${fr(staffWageOf({skill:c.skill,rarity:c.rarity}))}/s</div>
    <div class="mg-k">${role.effect(c.skill)}</div>
    <div class="mg-g">${traits}</div>
    <div class="cand-cap${full?' full':''}">${STAFF_CAPS[k].e} ${STAFF_CAPS[k].n} <b>${n}/${cap}</b>${full?` · full: ${STAFF_CAPS[k].why}`:''}</div></div>
    <button class="btn buy small mg-btn staff-btn" data-hire="${c.id}" data-full="${full?1:0}" ${dis?'disabled':''}>${full?`🔒 Full<small>${n}/${cap}</small>`:costBtnHtml('🤝 Hire',cost)}</button></div>`;
}
/* ---- v2.22.1 assignment picker ----
   Bug (v2.14 – v2.22): "Assign" appended its building list to the END of the staff sheet's scroll body, below the cards and
   off-screen (the sticky positioning never applied because the list was the only child of its wrapper), so a tap looked like it
   did nothing. On top of that the Team tab is rebuilt whenever a card's numbers change (energy drains every few seconds), and
   that rebuild wiped the hidden list before anyone could scroll to it. The picker is now its own modal bottom sheet in
   #modalRoot (above the sheet, outside the rebuilt body), opened in view on desktop and phones. */
let staffLetGoArm=null, staffCapSel=null;
function staffPickClose(){const o=$('assignOverlay'); if(o){o.remove(); return true;} return false;}
function staffPickOpen(inner,wire){
  staffPickClose();
  const bg=document.createElement('div'); bg.id='assignOverlay'; bg.className='as-bg';
  bg.innerHTML=`<div class="assign-sheet" role="dialog" aria-modal="true">${inner}<button class="btn wood staff-btn as-cancel" id="asClose">Cancel</button></div>`;
  $('modalRoot').appendChild(bg);
  bg.addEventListener('click',e=>{if(e.target===bg) staffPickClose();});
  bg.querySelector('#asClose').onclick=()=>staffPickClose();
  wire(bg); haptic&&haptic(6); return bg;
}
/* what one worker adds at a building (for the picker rows) */
function staffAssignGain(w,bid){
  const e=staffEff(w)||1, sk=(w.skill||1)*e;
  const p=(STAFF_FX[w.role]||{p:0}).p, v=(typeof bldValueRate==='function'?bldValueRate(bid):0)*p*(w.role==='mill'?1:.5)*sk, vt=v>=.05?` ≈ +🪙${fr(v)}/s`:'';
  if(w.role==='mill') return w.founding?'':`⚙️ +${_pc(p*sk)}% speed${vt}`;
  return `🔧 −${_pc(p*sk)}% input${vt}`;
}
function staffSlotHint(bid){const s=staffSlots(bid);return s>=3?'max 3 slots':s>=2?'★4 (Lv 100) adds a slot':'★2 (Lv 25) adds a slot';}
function staffDoAssign(wid,bid){
  const ok=bid?staffAssign(wid,bid):staffUnassign(wid);
  if(ok){staffPickClose(); if(!bid) toast(`⏳ <b>${(staffState().team.find(x=>x.id===wid)||{}).name}</b> is waiting at the log yard`);
    if(typeof swSelect==='function') swSelect(wid); haptic&&haptic(10); sfx&&sfx('buy');}
  staffSig=''; bpSig=''; render(); return ok;
}
/* from a worker card: pick a building */
function staffAssignSheet(wid){
  const w=staffState().team.find(x=>x.id===wid); if(!w||(w.role!=='mill'&&w.role!=='engineer')) return;
  const role=STAFF_ROLES[w.role], bids=BUILDINGS.filter(b=>S.buildings[b.id]&&S.buildings[b.id].lvl>0);
  let h=`<div class="as-head">${staffPortrait(w,44)}<div><div class="as-h">Assign <b>${w.name}</b></div><div class="as-sub">${role.e} ${role.n} · skill ${w.skill} · ${role.effect(w.skill)}</div></div></div>
    <div class="as-lab">Pick a building · slots used / slots</div><div class="as-list">`;
  if(!bids.length) h+=`<div class="legend">Build a factory first: mill workers and engineers work inside buildings.</div>`;
  for(const b of bids){
    const used=staffSlotUsed(b.id), slots=staffSlots(b.id), cur=w.assign===b.id, ok=cur||staffCanAssign(w,b.id);
    h+=`<button class="as-row${cur?' cur':''}" data-as="${w.id}" data-bid="${b.id}" ${ok&&!cur?'':'disabled'}><span class="as-ic">${b.icon}</span>
      <span class="as-tx"><b>${b.name}</b><small>${cur?'✓ Working here now':ok?staffAssignGain(w,b.id):`Full · ${staffSlotHint(b.id)}`}</small></span>
      <span class="as-slots${used>=slots?' full':''}">${used}/${slots}</span></button>`;
  }
  h+=`</div>`;
  if(w.assign) h+=`<button class="btn ghost staff-btn as-un" data-un="${w.id}">⏳ Unassign · wait at the log yard</button>`;
  staffPickOpen(h,bg=>{
    bg.querySelectorAll('[data-as]').forEach(btn=>btn.onclick=()=>staffDoAssign(btn.dataset.as,btn.dataset.bid));
    const un=bg.querySelector('[data-un]'); if(un) un.onclick=()=>staffDoAssign(un.dataset.un,null);
    const cur=bg.querySelector('.as-row.cur'); if(cur) cur.scrollIntoView({block:'nearest'});
  });
}
/* from a building sheet: pick a mill worker / engineer for this building */
function staffPickForBld(bid){
  const b=BMAP[bid]; if(!b||!S.buildings[bid]||!S.buildings[bid].lvl) return;
  const L=staffState().team.filter(w=>(w.role==='mill'||w.role==='engineer')&&!w.founding)
    .sort((a,c)=>(!!a.assign-!!c.assign)||((c.skill||1)-(a.skill||1)));
  const used=staffSlotUsed(bid), slots=staffSlots(bid);
  let h=`<div class="as-head"><span class="as-big">${b.icon}</span><div><div class="as-h">Staff for the <b>${b.name}</b></div><div class="as-sub">Slots <b>${used}/${slots}</b> · ${staffSlotHint(bid)}</div></div></div>
    <div class="as-lab">Pick a mill worker or engineer</div><div class="as-list">`;
  for(const w of L){const R=STAFF_ROLES[w.role], here=w.assign===bid, ok=here||staffCanAssign(w,bid);
    const where=here?'✓ Working here now':w.assign&&BMAP[w.assign]?`now at the ${BMAP[w.assign].name} · move here`:'waiting at the log yard';
    h+=`<button class="as-row${here?' cur':''}" data-as="${w.id}" data-bid="${bid}" ${ok&&!here?'':'disabled'}><span class="as-ic">${staffPortrait(w,34)}</span>
      <span class="as-tx"><b>${w.name}</b><small>${R.e} ${R.n} · skill ${w.skill} · ${ok||here?where:'building full'}</small></span><span class="as-slots">${here?'':staffAssignGain(w,bid)}</span></button>`;}
  if(!L.length) h+=`<div class="legend">No mill workers or engineers yet. Hire one in the Candidates tab.</div>`;
  h+=`</div>`;
  staffPickOpen(h,bg=>bg.querySelectorAll('[data-as]').forEach(btn=>btn.onclick=()=>staffDoAssign(btn.dataset.as,btn.dataset.bid)));
}
/* team limits block (Team tab) */
function staffCapsHtml(){
  const caps=staffCapsAll(), over=caps.filter(c=>c.over>0);
  let h=`<div class="staff-caps"><div class="sc-h">👥 Team limits <small>hired / limit</small></div><div class="sc-grid">`;
  for(const c of caps){const d=STAFF_CAPS[c.k];
    h+=`<button class="sc-chip${c.over?' over':c.full?' full':''}${staffCapSel===c.k?' sel':''}" data-cap="${c.k}" aria-label="${d.n} ${c.n} of ${c.cap}: ${d.why}"><span class="sc-e">${d.e}</span><span class="sc-t"><span class="sc-n">${d.n}</span><b class="sc-v">${c.n}/${c.cap}</b></span><small>${d.why}</small></button>`;}
  h+=`</div>`;
  {const sel=STAFF_CAPS[staffCapSel]; h+=`<div class="sc-why">${sel?`${sel.e} <b>${sel.n}</b>: ${sel.why}`:'Tap a limit to see what raises it.'}</div>`;}
  for(const c of over){const d=STAFF_CAPS[c.k];
    h+=`<div class="sc-over">⚠️ <b>${d.n} ${c.n}/${c.cap}</b>: ${c.over} more than the limit (hired before limits existed). Everyone stays and keeps working; hiring ${d.n.toLowerCase()} is paused until you're under ${c.cap} or the limit grows. “Let go” on a card if you want to cut wages.</div>`;}
  h+=`<div class="legend sc-note">Limits never drop: after a Replant you keep the highest limit you reached. Founding foremen don't count.</div></div>`;
  return h;
}
function updateStaff(){
  const st=staffState();
  const dot=$('staffDot'); if(dot) dot.classList.toggle('hidden',curSheet==='staff'||!(Object.keys(S.fires).length||st.candidates.some(c=>S.coins>=staffHireCostOf(c)&&staffCapRoom(c.role)>0)||MANAGERS.some(m=>!mgrLvl(m.bid)&&mgrAvail(m)&&S.coins>=mgrHireCost(m))));
  if(curSheet!=='staff') return;
  const sig=stationLvl()+'|'+stationVisible()+'|'+Math.round(stationCost())+'|'+staffTab+'|'+st.team.map(w=>w.id+':'+(w.skill||0)+':'+(w.assign||'')+':'+(w.fm||0)+':'+(w.ff||'')+':'+(w.ffn||0)+':'+(w.pm?1:0)+':'+(w.train?1:0)+':'+Math.round(w.energy||0)+(w.brk?'b':'')).join(',')+'|'+(typeof SW!=='undefined'?SW.sel:'')+'|'+st.candidates.map(c=>c.id).join(',')+'|'+MANAGERS.map(m=>mgrLvl(m.bid)+(mgrAvail(m)?'a':'')).join(',')+'|'+Object.keys(S.fires).join()+'|'+(st.unpaid?1:0)+'|'+staffCapsAll().map(c=>c.n+'/'+c.cap).join()+'|'+(staffLetGoArm||'')+'|'+(typeof fmOpen==='function'&&fmOpen()?1:0)+'|'+(typeof pmGate==='function'&&pmGate()?1:0)+'|'+(typeof pmOf==='function'&&pmOf()?1:0);
  if(sig!==staffSig){staffSig=sig;const l=stationLvl(),n=st.team.length;
    const fl=Object.keys(S.fires);
    let h=fl.length?`<div class="fire-note">🔥 <b>Fire at the ${fl.map(b=>BMAP[b].name).join(', ')}!</b> Tap the flames in the scene${l?' — the fire brigade is on its way.':'.'}</div>`:'';
    h+=`<h4>🚒 Fire Safety</h4><div class="stn-hero"><div class="ph-ic">${UI_ICONS.fire}</div><div style="flex:1"><div class="ph-t">${l?`Fire Station · Lv ${l}`:'Fire Station'}</div>
      <div class="legend" style="margin:2px 0 0" id="stnTx"></div><div class="stn-stats">🧯 ${S.fireStats.n} fires put out (${S.fireStats.tap} by hand) · Kiln risk <span id="stnRisk"></span></div></div></div>
      <button class="btn red big" id="stnBuy" style="min-height:44px"></button><div class="legend stn-need hidden" id="stnNeed"></div><div class="legend" id="stnEco" style="margin:4px 0 0">Price follows forest value and income; the early-game price is unchanged.</div>`;

    h+=`<div class="staff-tabs">${staffTabBtn('team',`Team (${n})`)}${staffTabBtn('cand',`Candidates (${st.candidates.length})`)}${staffTabBtn('train','Training')}</div>`;
    h+=`<div id="staffTabBody"></div>`;
    $('staffBody').innerHTML=h;
    $('stnBuy').onclick=()=>{if(buyStation()){staffSig='';render();}};
    $('staffBody').querySelectorAll('.stab').forEach(b=>b.onclick=()=>{staffTab=b.dataset.tab;staffSig='';render();});
    renderStaffTab();
  } else {
    // light updates
    renderStaffTabLight();
  }
  const l=stationLvl(),c=stationCost(),b=$('stnBuy');
  if(b){const bh=l>=STATION_MAX?'Fire Station at max level':costBtnHtml(l?`⬆ Fire Station Lv ${l+1}`:'🚒 Build the Fire Station',c);
    if(b._h!==bh){b.innerHTML=bh;b._h=bh;} b.disabled=l>=STATION_MAX||S.coins+1e-9<c;}
  const nd=$('stnNeed'),short=l<STATION_MAX&&S.coins+1e-9<c,nt=short?`Need 🪙 ${fmt(c-S.coins)} more`:'';if(nd){nd.classList.toggle('hidden',!short);if(nd._t!==nt){nd.textContent=nt;nd._t=nt;}}
  const tx=l?`A red fire truck races to every fire after <b>${Math.max(4,stationDelay())}s</b> and sprays ${stationSpray().toFixed(1)}/s. Fire risk −${l*10}%.`:`Fires break out now and then (kilns most of all). Tap the flames 12× to put one out, or build a fire station to answer every fire automatically. An unattended fire pauses the building for ${FIRE_BURN}s.`;
  const te=$('stnTx'); if(te&&te._t!==tx){te.innerHTML=tx;te._t=tx;}
  const rk=fireRisk('kiln'); const sr=$('stnRisk'); if(sr) sr.textContent=S.buildings.kiln.lvl?(rk>0?'≈ 1 per '+fmtTime(1/rk):'none'):'—';
}
function renderStaffTab(){
  const body=$('staffTabBody'); if(!body) return;
  const st=staffState();
  if(staffTab==='team'){
    const wage=staffWageTotal(), out=staffOutputRate(), pct=wage>0?Math.min(100,Math.max(0,out/wage*50)): (out>0?100:0);
    let h=`<div class="profit-bar"><div class="pb-lab">Wages 🪙 ${fr(wage)}/s → staff output ≈ 🪙 ${fr(out)}/s ${st.unpaid?'· <b style="color:#b33">UNPAID (50% work)</b>':(out>=wage?'· <b style="color:#2a7a2a">profitable</b>':'')}</div>
      <div class="pb-track"><div class="pb-fill" style="width:${pct}%"></div></div></div>`;
    h+=staffCapsHtml();
    if(st.team.some(staffTrainable)) h+=staffTrainAllHtml();   // v2.23
    h+=`<div class="list">`+st.team.map(staffWorkerCard).join('')+`</div>`;
    // Legacy unhired managers still available to hire (become founding foremen)
    const open=MANAGERS.filter(m=>!mgrLvl(m.bid)&&mgrAvail(m));
    if(open.length){h+=`<h4>👔 Available foremen <span class="mg-count">${open.length}</span></h4><div class="list">`+open.map(m=>mgrCardHtml(m)).join('')+`</div>`;}
    // Also show hired managers that somehow lack a staff entry
    const hired=MANAGERS.filter(m=>mgrLvl(m.bid)&&!st.team.some(w=>w.mgrId===m.id));
    if(hired.length){h+=`<h4>👔 Managers <span class="mg-count">${hired.length}</span></h4><div class="list">`+hired.map(m=>mgrCardHtml(m)).join('')+`</div>`;}
    h+=`<div class="legend">Founding foremen (from your old managers) keep their bonuses and pay no wage. New hires take a wage and add role bonuses. Mill workers & engineers need a building assignment. Hiring a foreman follows forest value, and after a Replant at least 25 seconds of income; a first run pays the original price.</div>`;
    if(typeof fmOpen==='function'&&fmOpen()) h+=`<div class="legend fm-note">A worker at skill ${FM_SKILL} or higher can run one phase column. One per phase. Speed is +5% at skill 5 and +10% at skill 10. Thrift cuts that column's input by the same amount, and output stays put. Safety cuts fire and breakdown risk by the same amount, on top of the Fire Marshal, the Fire Station and insurance. The first focus change each run is free. They keep their wage, and while they run the column they are not also working their old job. Once all three phases have a foreman, a skill-10 worker can become Plant Manager: +3% speed at the Research Lab. A Replant keeps the team, the foremen, their focus and the Plant Manager.</div>`;
    body.innerHTML=h;
    wireMgrCards(body);
    body.querySelectorAll('.mgr-card[data-id]').forEach(mgrCardUpdate);
    body.querySelectorAll('[data-assign]').forEach(b=>b.onclick=e=>{e.stopPropagation();staffAssignSheet(b.dataset.assign);});
    body.querySelectorAll('[data-cap]').forEach(b=>b.onclick=e=>{e.stopPropagation();staffCapSel=staffCapSel===b.dataset.cap?null:b.dataset.cap;
      body.querySelectorAll('[data-cap]').forEach(x=>x.classList.toggle('sel',x.dataset.cap===staffCapSel));const d=STAFF_CAPS[staffCapSel],wy=body.querySelector('.sc-why');
      if(wy) wy.innerHTML=d?`${d.e} <b>${d.n}</b>: ${d.why}`:'Tap a limit to see what raises it.';});
    body.querySelectorAll('[data-letgo]').forEach(b=>b.onclick=e=>{e.stopPropagation();const id=b.dataset.letgo;
      if(staffLetGoArm===id){staffLetGoArm=null;staffLetGo(id);} else {staffLetGoArm=id;setTimeout(()=>{if(staffLetGoArm===id){staffLetGoArm=null;staffSig='';}},4000);} staffSig='';render();});
    body.querySelectorAll('[data-train]').forEach(b=>b.onclick=e=>{e.stopPropagation();if(staffStartTrain(b.dataset.train)){staffSig='';render();}});
    body.querySelectorAll('[data-fmp]').forEach(b=>b.onclick=e=>{e.stopPropagation();fmPromoteSheet(b.dataset.fmp);});
    body.querySelectorAll('[data-fff]').forEach(b=>b.onclick=e=>{e.stopPropagation();fmFocusSheet(b.dataset.fff);});
    body.querySelectorAll('[data-fmd]').forEach(b=>b.onclick=e=>{e.stopPropagation();if(fmDemote(b.dataset.fmd)){staffSig='';render();}});
    body.querySelectorAll('[data-pmp]').forEach(b=>b.onclick=e=>{e.stopPropagation();pmPromoteSheet(b.dataset.pmp);});
    body.querySelectorAll('[data-pmd]').forEach(b=>b.onclick=e=>{e.stopPropagation();if(pmDemote(b.dataset.pmd)){staffSig='';render();}});
    wireTrainAll(body);
    body.querySelectorAll('[data-find]').forEach(b=>b.onclick=e=>{e.stopPropagation();if(typeof swFind==='function') swFind(b.dataset.find);});
    body.querySelectorAll('[data-mgr]').forEach(b=>b.onclick=e=>{e.stopPropagation();const id=b.dataset.mgr;if(mgrLvl(MGR_MAP[id].bid)) levelMgr(id); else hireMgr(id); staffMigrateFromMgr(); staffSig='';render();});
  } else if(staffTab==='cand'){
    const left=Math.max(0,(st.nextReroll||0)-(S.time||0));
    let h=`<div class="cand-head"><span class="legend">Pool refreshes every few minutes. Roles at their limit show 🔒 Full.</span>
      <button class="btn wood small staff-btn" id="candReroll" style="min-height:44px" ${left>0?'disabled':''}>${left>0?`Free reroll in ${fmtTime(left)}`:'🔄 Free reroll'}</button></div>`;
    h+=`<div class="list">`+(st.candidates.length?st.candidates.map(staffCandCard).join(''):`<div class="legend">No candidates right now — wait for a refresh.</div>`)+`</div>`;
    body.innerHTML=h;
    const rr=$('candReroll'); if(rr) rr.onclick=()=>{if(staffRerollFree()){staffSig='';render();}};
    body.querySelectorAll('[data-hire]').forEach(b=>b.onclick=e=>{e.stopPropagation();if(staffHireCandidate(b.dataset.hire)){staffSig='';render();}});
  } else {
    const trainable=st.team.filter(w=>(w.skill||1)<STAFF_SKILL_MAX).sort((a,b)=>(!!a.train-!!b.train)||staffTrainCost(a)-staffTrainCost(b));
    let h=`<div class="legend">Each training level raises one worker's skill by 1 (max ${STAFF_SKILL_MAX}) for coins + time (offline counts; 📚 Fast learner trains twice as fast). Prices follow your forest value and this run's income, like everything after a Replant.</div>`;
    h+=staffTrainAllHtml();
    h+=`<div class="list">`;
    if(!trainable.length) h+=`<div class="legend">Everyone is at max skill — or hire someone new.</div>`;
    for(const w of trainable){
      const cost=staffTrainCost(w), t=staffTrainTime(w)/((w.traits||[]).includes('fastlearner')?2:1), g=w.train?null:staffTrainGain(w), R=STAFF_ROLES[w.role];
      h+=`<div class="mgr-card hired staff-card tr-card" data-twid="${w.id}" style="--rc:${(RARITY[w.rarity]||RARITY.C).c}"><div class="mg-p">${staffPortrait(w,48)}</div>
        <div class="mg-b"><div class="mg-n">${w.name} <span class="mg-r">${R.e} ${R.n}</span></div><div class="mg-s">Skill <b>${w.skill} → ${(w.skill||1)+1}</b>${w.train?` · 🎓 ${fmtTime(Math.max(0,Math.ceil(w.train.left)))} left`:` · ${fmtTime(t)}`}${g&&g.own?` · ${g.own}`:''}</div>
        <div class="mg-tg${g&&g.capped?' capped':''}">${w.train?'In training…':'🎓 '+g.txt}</div></div>
        <button class="btn buy small staff-btn" data-train="${w.id}" style="min-height:44px" ${w.train||S.coins+1e-9<cost?'disabled':''}>${w.train?'Training…':costBtnHtml('🎓 Train',cost)}</button></div>`;
    }
    h+=`</div>`;
    body.innerHTML=h;
    body.querySelectorAll('[data-train]').forEach(b=>b.onclick=()=>{if(staffStartTrain(b.dataset.train)){staffSig='';render();}});
    wireTrainAll(body);
  }
}
/* v2.23 Train all: button with the total up front, then a confirm sheet listing who gets trained */
function staffTrainAllHtml(){const P=staffTrainAllPlan();
  const busy=staffState().team.some(w=>w.train);
  const lab=P.n?`🎓 Train all <b>${P.n}</b>${P.all>P.n?` of ${P.all}`:''}`:P.all?'🎓 Train all':busy?'🎓 Everyone is training':'🎓 Nobody to train';
  const sub=P.n?`🪙 ${fmt(P.cost)}`:P.all&&P.next?`next 🪙 ${fmt(P.next.c)}`:busy?'come back soon':'max skill';
  return `<div class="tr-all"><button class="btn gold staff-btn" id="trAll" ${P.n?'':'disabled'}>${lab}<small>${sub}</small></button><span class="legend">Cheapest first · you confirm before paying</span></div>`;}
function wireTrainAll(root){const b=root.querySelector('#trAll');if(b) b.onclick=e=>{e.stopPropagation();staffTrainAllSheet();};}
function staffTrainAllSheet(note){
  const P=staffTrainAllPlan(); if(!P.n){staffPickClose();return false;}
  let h=`${note?`<div class="tr-note">${note}</div>`:''}<div class="as-head"><span class="as-big">🎓</span><div><div class="as-h">Train <b>${P.n}</b> staff for <b>🪙 ${fmt(P.cost)}</b>?</div><div class="as-sub">Cheapest first · you have 🪙 ${fmt(S.coins)}${P.all>P.n?` · ${P.all-P.n} more can't be afforded yet`:''}</div></div></div>
    <div class="as-lab">Who gets trained</div><div class="as-list">`;
  for(const {w,c} of P.list){const R=STAFF_ROLES[w.role],g=staffTrainGain(w);
    h+=`<div class="as-row tr-row"><span class="as-ic">${staffPortrait(w,34)}</span><span class="as-tx"><b>${w.name}</b><small>${R.e} skill ${w.skill} → ${(w.skill||1)+1} · ${g.txt}</small></span><span class="as-slots">🪙 ${fmt(c)}</span></div>`;}
  h+=`</div><button class="btn buy big staff-btn" id="trAllGo">${costBtnHtml(`✓ Train ${P.n}`,P.cost)}</button>`;
  const ids=P.list.map(x=>x.w.id),shown=P.cost;
  staffPickOpen(h,bg=>{bg.querySelector('#trAllGo').onclick=()=>{const r=staffTrainAll(ids,shown);
    if(r.changed){staffTrainAllSheet('⚠️ Prices went up with your income since this opened: here are the new totals. Nothing was charged.');return;}
    staffPickClose();if(r.n){haptic&&haptic([8,30,8]);}staffSig='';render();};});
  return true;}
function renderStaffTabLight(){
  // v2.23: training buttons and the Train-all total follow your coins
  const tb=$('staffTabBody');
  if(tb&&(staffTab==='train'||staffTab==='team')){
    tb.querySelectorAll('[data-train]').forEach(b=>{const w=staffState().team.find(x=>x.id===b.dataset.train);if(!w) return;const d=!!w.train||S.coins+1e-9<staffTrainCost(w);if(b.disabled!==d) b.disabled=d;});
    const ta=$('trAll');if(ta){const P=staffTrainAllPlan(),k=P.n+'|'+fmt(P.cost)+'|'+P.all;if(ta._k!==k){ta._k=k;const tmp=document.createElement('div');tmp.innerHTML=staffTrainAllHtml();const nb=tmp.querySelector('#trAll');ta.innerHTML=nb.innerHTML;ta.disabled=nb.disabled;}}
  }
  // refresh hire button disabled states & profit numbers without full rebuild when sig matches
  if(staffTab==='cand'){
    document.querySelectorAll('#staffTabBody [data-hire]').forEach(b=>{
      const c=staffState().candidates.find(x=>x.id===b.dataset.hire); if(!c) return;
      const cost=staffHireCostOf(c); b.disabled=b.dataset.full==='1'||S.coins+1e-9<cost;
    });
  }
}
/* building sheet: the building's foreman (manager) card, the staff assigned here and the fire note.
   (v2.14 removed this function but ui.js still called it, so every building sheet threw — fixed in v2.15.) */
function updateBldMgr(b){
  const el=$('bpMgr'); if(!el) return;
  const fb=$('bpFire'); if(fb){const f=S.fires[b.id];fb.classList.toggle('hidden',!f);if(f){const ft=`🔥 <b>On fire!</b> Tap the flames in the scene (${Math.ceil(f.hp)} left)${f.eta>=0?(f.t<f.eta?` · 🚒 arriving in ${Math.ceil(f.eta-f.t)}s`:' · 🚒 spraying'):''}`;if(fb._t!==ft){fb.innerHTML=ft;fb._t=ft;}}}
  if(!S.buildings[b.id]||!S.buildings[b.id].lvl){el.classList.add('hidden');el.dataset.sig='';return;}
  const m=MGR_OF[b.id], crew=staffAtBuilding(b.id).filter(w=>!w.founding), slots=staffSlots(b.id), used=staffSlotUsed(b.id);
  const free=staffState().team.filter(w=>(w.role==='mill'||w.role==='engineer')&&!w.assign&&!w.founding&&!(w.fm===1||w.fm===2||w.fm===3)&&!w.pm).length;
  const ph=typeof BTIER==='object'?(BTIER[b.id]||0):0, fw=ph&&typeof fmOf==='function'?fmOf(ph):null;
  const pm=typeof pmOf==='function'?pmOf():null;
  const sig=b.id+'|'+(m?m.id+(mgrAvail(m)?'a':''):'')+'|'+crew.map(w=>w.id+':'+w.skill+':'+(staffOnBreak(w)?1:0)).join(',')+'|'+used+'/'+slots+'|'+free+'|'+(fw?fw.id+':'+fw.skill+':'+(fw.ff||'speed'):'')+'|'+(pm?pm.id:'')+'|'+(typeof fmOpen==='function'&&fmOpen()?1:0);
  if(el.dataset.sig!==sig){el.dataset.sig=sig;let h='';
    if(ph&&fw) h+=`<div class="fm-line" id="bpFm">🧢 <b>${fw.name}</b> runs Phase ${TIER_S[ph]} · ${fmFocusLabel(fmFocus(fw))} · <b>${fmEffectText(fw)}</b> on every building in this column</div>`;
    else if(ph&&typeof fmOpen==='function'&&fmOpen()) h+=`<div class="fm-line" id="bpFm">🧢 No phase foreman on Phase ${TIER_S[ph]} yet</div>`;
    if(!ph&&pm&&b.id==='lab') h+=`<div class="fm-line" id="bpFm">🎩 <b>${pm.name}</b> · Plant Manager · <b>+3%</b> speed at this lab</div>`;
    if(m) h+=`<h4>👔 Foreman</h4>`+mgrCardHtml(m,true);
    h+=`<h4>👷 Staff here <span class="mg-count">${used}/${slots}</span></h4><div class="bst-list">`;
    for(const w of crew){const R=STAFF_ROLES[w.role];
      h+=`<button class="bst-chip staff-btn" data-wcard="${w.id}" style="--rc:${(RARITY[w.rarity]||RARITY.C).c}">${staffPortrait(w,34)}<span><b>${w.name}</b><small>${R.e} ${R.n} · skill ${w.skill}${staffOnBreak(w)?' · ☕ on break':''}</small></span></button>`;}
    if(crew.length&&free&&used<slots) h+=`<button class="btn wood small staff-btn bst-team" data-pick="1">＋ Assign staff (${free} free)</button>`;
    h+=`<button class="btn wood small staff-btn bst-team" data-team="1">${crew.length?'👥 Team':free?`＋ Assign staff (${free} free)`:'👥 Hire mill workers & engineers'}</button></div>`;
    el.innerHTML=h; wireMgrCards(el);
    el.querySelectorAll('[data-wcard]').forEach(x=>x.onclick=()=>{if(typeof swOpenCard==='function') swOpenCard(x.dataset.wcard);});
    const tb=el.querySelector('[data-team]'); if(tb) tb.onclick=()=>{if(free&&!crew.length){staffPickForBld(b.id);return;} staffTab=crew.length||free?'team':'cand';staffSig='';openSheet('staff');};
    const ab=el.querySelector('[data-pick]'); if(ab) ab.onclick=()=>staffPickForBld(b.id);}
  el.classList.remove('hidden');
  const mc=el.querySelector('.mgr-card[data-id]'); if(mc) mgrCardUpdate(mc);
}
/* v2.59: pick a phase column. The row shows the price before anything is charged. */
function fmPromoteSheet(wid){
  const w=staffState().team.find(x=>x.id===wid); if(!w||typeof fmEligible!=='function'||!fmEligible(w)) return;
  let h=`<div class="as-head">${staffPortrait(w,44)}<div><div class="as-h">Promote <b>${w.name}</b></div><div class="as-sub">Skill ${w.skill} · +${Math.round(fmPct(w)*1000)/10}% speed on one phase · one foreman per phase</div></div></div>
    <div class="as-lab">Pick a phase column</div><div class="as-list">`;
  for(let ph=1;ph<=3;ph++){
    const holder=fmOf(ph), here=fmPhase(w)===ph, mine=holder&&holder.id===w.id;
    const built=fmPhaseBuilt(ph), cost=fmCost(ph), afford=S.coins+1e-9>=cost;
    const ok=built&&!here&&(!holder||mine)&&afford;
    const why=here?'Already running this phase':!built?'Build a line in this phase first':holder&&!mine?`${holder.name} already runs it`:!afford?`Need 🪙 ${fmt(cost-S.coins)} more`:`+${Math.round(fmPct(w)*1000)/10}% speed · 🪙 ${fmt(cost)}`;
    h+=`<button class="as-row${here?' cur':''}" data-fmg="${w.id}" data-ph="${ph}" ${ok?'':'disabled'}><span class="as-ic">${TIER_S[ph]}</span>
      <span class="as-tx"><b>${TIER_N[ph]}</b><small>${why}</small></span><span class="as-slots">${here?'':afford&&built?'🪙 '+fmt(cost):''}</span></button>`;
  }
  h+=`</div>`;
  staffPickOpen(h,bg=>{
    bg.querySelectorAll('[data-fmg]').forEach(btn=>btn.onclick=()=>{
      if(fmPromote(btn.dataset.fmg,+btn.dataset.ph)){staffPickClose();staffSig='';render();}
    });
  });
}
/* v2.63: Speed, Thrift or Safety. The first change this run is free; the price is on the row before it is charged. */
function fmFocusSheet(wid){
  const w=staffState().team.find(x=>x.id===wid); if(!w||typeof fmPhase!=='function'||!fmPhase(w)) return;
  const cur=fmFocus(w), free=fmFocusFree(w), cost=fmFocusCost();
  const rows=[
    ['speed','⚡','Speed','The v2.59 aura: the column works faster. Output and input both rise.'],
    ['thrift','♻️','Thrift','The column uses less input. Output stays where it is, so the next phase is not left short.'],
    ['safety','🧯','Safety','Lower fire and breakdown risk in this column, on top of the Fire Marshal, the station and insurance. Repairs finish sooner.']
  ];
  let h=`<div class="as-head">${staffPortrait(w,44)}<div><div class="as-h">Focus for <b>${w.name}</b></div><div class="as-sub">Phase ${TIER_S[w.fm]} · skill ${w.skill} · ${free?'the first change this run is free':`a change costs 🪙 ${fmt(cost)}`}</div></div></div>
    <div class="as-lab">Pick a focus</div><div class="as-list">`;
  for(const [id,e,n,d] of rows){
    const here=cur===id, afford=here||free||S.coins+1e-9>=cost;
    const why=here?'Current focus':free?'Free this run':afford?`🪙 ${fmt(cost)}`:`Need 🪙 ${fmt(cost-S.coins)} more`;
    h+=`<button class="as-row${here?' cur':''}" data-ffs="${w.id}" data-ff="${id}" ${here||!afford?'disabled':''}><span class="as-ic">${e}</span>
      <span class="as-tx"><b>${n}</b><small>${d} ${why}</small></span></button>`;
  }
  h+=`</div>`;
  staffPickOpen(h,bg=>{
    bg.querySelectorAll('[data-ffs]').forEach(btn=>btn.onclick=()=>{
      if(fmSetFocus(btn.dataset.ffs,btn.dataset.ff)){staffPickClose();staffSig='';render();}
    });
  });
}
/* v2.63: one skill-10 hire, only once every phase already has a foreman. */
function pmPromoteSheet(wid){
  const w=staffState().team.find(x=>x.id===wid); if(!w||typeof pmEligible!=='function'||!pmEligible(w)||!pmGate()||pmOf()) return;
  const cost=pmCost(), afford=S.coins+1e-9>=cost;
  const h=`<div class="as-head">${staffPortrait(w,44)}<div><div class="as-h">Plant Manager</div><div class="as-sub">${w.name} · skill ${w.skill} · +3% speed at the Research Lab</div></div></div>
    <div class="legend">Every phase already has a foreman. This is the step above them. The lab is the building that sits outside the three columns. Premium workshops stay with the Phase 3 foreman. The foreman cap stays +10%.</div>
    <button class="btn gold staff-btn" id="pmGo" ${afford?'':'disabled'} style="min-height:48px">${afford?`🎩 Promote · 🪙 ${fmt(cost)}`:`Need 🪙 ${fmt(cost-S.coins)} more`}</button>`;
  staffPickOpen(h,bg=>{
    const g=bg.querySelector('#pmGo'); if(g) g.onclick=()=>{if(pmPromote(w.id)){staffPickClose();staffSig='';render();}};
  });
}
function setupStaffUI(){}

UI_ICONS.staff=`<svg viewBox="0 0 32 32"><circle cx="16" cy="10" r="6" fill="#f0c8a0" stroke="#6a4020" stroke-width="1.4"/><path d="M10 8 Q11 3 16 3 Q21 3 22 8 Q19 6 16 6 Q13 6 10 8Z" fill="#4a2c18"/><path d="M5 30 Q6 19 16 18 Q26 19 27 30Z" fill="#2e3a5a" stroke="#1a2236" stroke-width="1.4"/><path d="M13 18.5 L16 24 L19 18.5Z" fill="#fff"/><path d="M15.2 19.5 L16.8 19.5 L17.4 25 L16 27 L14.6 25Z" fill="#e8a020"/></svg>`;
UI_ICONS.fire=`<svg viewBox="0 0 32 32"><rect x="2" y="13" width="20" height="11" rx="1.5" fill="#d42a1e" stroke="#7a1410" stroke-width="1.2"/><path d="M22 16 L27 16 L30 20 L30 24 L22 24Z" fill="#d42a1e" stroke="#7a1410" stroke-width="1.2"/><rect x="23.5" y="17.2" width="3.5" height="3" fill="#bfe0f0"/><rect x="3" y="10.5" width="17" height="1.6" fill="#ddd"/><path d="M4 10.5 L4 13 M8 10.5 L8 13 M12 10.5 L12 13 M16 10.5 L16 13" stroke="#999"/><rect x="24" y="11.5" width="3" height="2" fill="#4a8af0"/><circle cx="8" cy="25" r="3" fill="#222"/><circle cx="25" cy="25" r="3" fill="#222"/><rect x="2" y="19" width="20" height="1.5" fill="#fff"/></svg>`;
