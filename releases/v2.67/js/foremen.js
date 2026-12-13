'use strict';
/* ===================== v2.59 STAFF CAREERS, PART 1: PHASE FOREMEN =====================
   A hired worker at skill 5 or higher can be promoted to run one phase column
   (Phase 1, 2 or 3). One foreman per phase. The column gets a small speed aura:
   +5% at skill 5, +10% at skill 10, and never more than +10%. It multiplies with
   managers, workstation sets and research. While they run the column they are not
   also working their old job, so a mill worker's own speed bonus does not stack
   on top of the aura.
   The promotion is a coin cost: the sticker times forest value, and after a Replant
   at least FM_SEC seconds of income (keptCoin). A first run pays the sticker.
   It opens in the mid game (Sawmill Lv 25, a Phase 2 line at Lv 10, or any Replant),
   so a fresh run's first minutes do not promote anyone and do not change output.
   Replant keeps the staff, and the phase foreman stays with them (docs/replant-v2.18.md).
   The aura only reaches buildings that exist this run. Founding foremen (the old
   managers) are a different job and cannot take a column.
   In the world they walk that column. The name tag is a cached pill. Low graphics
   draws no tag and no extra hat. Late-game phones at the fit zoom hide the tag
   the same way other info pills do ({lo:1} / dcOn).

   v2.63 STAFF CAREERS, PART 2: a focus, and a Plant Manager.
   Each phase foreman has one focus. Speed is the v2.59 aura and the default, so a
   save that never picked a focus loads as Speed and produces the same numbers.
   Thrift turns the aura off and cuts that column's input by the same 5..10%
   (fmIn, on the bInMult path the engineer and the Lean Line manager already use).
   Output is unchanged, so the next phase is not starved and the previous phase is
   not asked for more. Safety turns the aura off and multiplies fire risk and
   breakdown odds in that column by the same 5..10% (fmSafe). It stacks with the
   Fire Marshal, the Fire Station and insurance, and it never reaches 0. Breakdown
   length uses the same mishBldMult hook the engineers already use, so a Safety
   column is also repaired sooner.
   The first focus change for each foreman each run is free. Later changes cost
   keptCoin(FM_FOCUS_BASE, FM_FOCUS_SEC). A Replant keeps the focus and makes the
   next change free again (ffn cleared with the run).
   The Plant Manager is the step above the three foremen. The post opens only when
   all three phases have a foreman. One more hired worker, at skill 10, not a
   founding manager and not already a foreman, can take it. They add +3% speed
   (PM_SPD) to every built building that is not in a phase column. Premium
   workshops are Phase 3 (BTIER), so the only such building today is the Research
   Lab. The foreman cap stays +10%: raising it would pull a single Speed column
   further from the v2.59 made/need table, and the lab bonus is the small effect.
   The price is keptCoin(PM_BASE, PM_SEC). They stay with the staff on Replant.
   In the world they wear a white hard hat and walk the central lane and the
   ground by the contract office. The name tag is the same cached pill, with the
   same Low-graphics and {lo:1} / dcOn rules as a foreman. */
const FM_SKILL=5, FM_LO=.05, FM_HI=.10, FM_CAP=.10, FM_BASE=80000, FM_SEC=40;
const FM_PHASE_K={1:1,2:1.5,3:2};
const FM_FOCUS_BASE=25000, FM_FOCUS_SEC=20;
const PM_SKILL=10, PM_SPD=1.03, PM_BASE=400000, PM_SEC=60;
const FM_FOCI={speed:1,thrift:1,safety:1};
const FM={drawn:0};
function fmOpen(){
  if(!S) return false;
  if((S.prestiges||0)>0) return true;
  if(S.buildings&&S.buildings.sawmill&&(S.buildings.sawmill.lvl||0)>=25) return true;
  if(typeof BUILDINGS==='undefined'||typeof BTIER!=='object') return false;
  for(const b of BUILDINGS){if(BTIER[b.id]===2&&S.buildings[b.id]&&S.buildings[b.id].lvl>=10) return true;}
  return false;
}
function fmEligible(w){
  if(!w||w.founding||w.train||w.pm) return false;
  if(typeof STAFF_ROLES==='undefined'||!STAFF_ROLES[w.role]) return false;
  const sk=+w.skill;
  return isFinite(sk)&&sk>=FM_SKILL;
}
function fmPhase(w){const ph=w&&+w.fm;return ph===1||ph===2||ph===3?ph:0;}
function fmFocus(w){const f=w&&w.ff;return FM_FOCI[f]?f:'speed';}
function fmOf(ph){
  ph=+ph; if(ph!==1&&ph!==2&&ph!==3) return null;
  const t=staffState().team;
  for(let i=0;i<t.length;i++) if(fmPhase(t[i])===ph) return t[i];
  return null;
}
function fmCount(){let n=0;for(let ph=1;ph<=3;ph++) if(fmOf(ph)) n++;return n;}
function fmOffSpeed(){
  if(!S||!S.staff||!Array.isArray(S.staff.team)) return 0;
  let n=0; for(const w of S.staff.team) if(fmPhase(w)&&fmFocus(w)!=='speed') n++; return n;
}
function fmPct(w){
  if(!w) return 0;
  const sk=Math.max(FM_SKILL,Math.min(typeof STAFF_SKILL_MAX==='number'?STAFF_SKILL_MAX:10,+w.skill||FM_SKILL));
  const span=(typeof STAFF_SKILL_MAX==='number'?STAFF_SKILL_MAX:10)-FM_SKILL;
  const t=span>0?(sk-FM_SKILL)/span:1;
  const p=FM_LO+(FM_HI-FM_LO)*t;
  return (p>0&&isFinite(p))?Math.min(FM_CAP,p):0;
}
function fmPhaseOfBld(id){const t=typeof BTIER==='object'?(BTIER[id]||0):0;return t===1||t===2||t===3?t:0;}
function fmAura(id){
  const t=fmPhaseOfBld(id); if(!t) return 1;
  const w=fmOf(t); if(!w||fmFocus(w)!=='speed') return 1;
  const p=fmPct(w);
  return 1+(p>0&&isFinite(p)?Math.min(FM_CAP,p):0);
}
/* Thrift: less input, same output. 0.95 at skill 5, 0.90 at skill 10, never below 0.90. */
function fmIn(id){
  const t=fmPhaseOfBld(id); if(!t) return 1;
  const w=fmOf(t); if(!w||fmFocus(w)!=='thrift') return 1;
  const p=fmPct(w); const cut=(p>0&&isFinite(p))?Math.min(FM_CAP,p):0;
  return Math.max(1-FM_CAP,1-cut);
}
/* Safety: multiply fire and breakdown odds. 0.95 at skill 5, 0.90 at skill 10, never 0. */
function fmSafe(id){
  const t=fmPhaseOfBld(id); if(!t) return 1;
  const w=fmOf(t); if(!w||fmFocus(w)!=='safety') return 1;
  const p=fmPct(w); const cut=(p>0&&isFinite(p))?Math.min(FM_CAP,p):0;
  const m=1-cut; return (m>0&&isFinite(m))?m:1;
}
function fmPhaseBuilt(ph){
  ph=+ph; if(ph!==1&&ph!==2&&ph!==3||typeof BUILDINGS==='undefined') return false;
  for(const b of BUILDINGS){
    if(BTIER[b.id]!==ph) continue;
    const st=S.buildings[b.id];
    if(!st||!(st.lvl>0)) continue;
    if(b.premium&&!(S.premium&&S.premium.lvl>0)) continue;
    return true;
  }
  return false;
}
function fmCost(ph){
  ph=+ph; if(ph!==1&&ph!==2&&ph!==3) return Infinity;
  const base=FM_BASE*(FM_PHASE_K[ph]||1);
  return typeof keptCoin==='function'?keptCoin(base,FM_SEC):base*(typeof cs==='function'?cs():1);
}
function fmFocusFree(w){return !!(w&&fmPhase(w)&&!(+w.ffn>0));}
function fmFocusCost(){return typeof keptCoin==='function'?keptCoin(FM_FOCUS_BASE,FM_FOCUS_SEC):FM_FOCUS_BASE*(typeof cs==='function'?cs():1);}
function fmFocusLabel(f){return f==='thrift'?'Thrift':f==='safety'?'Safety':'Speed';}
function fmEffectText(w){
  const pct=Math.round(fmPct(w)*1000)/10, f=fmFocus(w);
  if(f==='thrift') return '−'+pct+'% input';
  if(f==='safety') return '−'+pct+'% fire and breakdown risk';
  return '+'+pct+'% speed';
}
function fmPromote(wid,ph){
  ph=+ph;
  if(ph!==1&&ph!==2&&ph!==3) return false;
  if(!fmOpen()) return false;
  const w=staffState().team.find(x=>x&&x.id===wid);
  if(!fmEligible(w)) return false;
  if(!fmPhaseBuilt(ph)) return false;
  const holder=fmOf(ph);
  if(holder&&holder.id!==w.id) return false;
  if(fmPhase(w)===ph) return false;
  const cost=fmCost(ph);
  if(!(cost>0)||!isFinite(cost)||S.coins+1e-9<cost) return false;
  S.coins-=cost;
  w.fm=ph;
  if(!FM_FOCI[w.ff]) w.ff='speed';
  if(!(+w.ffn>=0)||!isFinite(+w.ffn)) w.ffn=0;
  if(w.assign&&(w.role==='mill'||w.role==='engineer')) w.assign=null;
  if(typeof computeMods==='function') M=computeMods();
  if(typeof staffSig!=='undefined') staffSig='';
  if(typeof SW!=='undefined') SW.sig='';
  const label=typeof TIER_S!=='undefined'?TIER_S[ph]:String(ph);
  if(typeof toast==='function') toast(`🧢 <b>${w.name}</b> runs Phase ${label} · ${fmEffectText(w)} on that column`);
  if(typeof sfx==='function') sfx('unlock');
  if(typeof checkAch==='function') checkAch();
  return true;
}
function fmDemote(wid){
  const w=staffState().team.find(x=>x&&x.id===wid);
  if(!w||!fmPhase(w)) return false;
  const ph=w.fm; w.fm=0;
  if(typeof computeMods==='function') M=computeMods();
  if(typeof staffSig!=='undefined') staffSig='';
  if(typeof SW!=='undefined') SW.sig='';
  const label=typeof TIER_S!=='undefined'?TIER_S[ph]:String(ph);
  if(typeof toast==='function') toast(`🧢 <b>${w.name}</b> steps down from Phase ${label}`);
  if(typeof sfx==='function') sfx('buy');
  return true;
}
function fmSetFocus(wid,f){
  if(!FM_FOCI[f]) return false;
  const w=staffState().team.find(x=>x&&x.id===wid);
  if(!w||!fmPhase(w)) return false;
  if(fmFocus(w)===f) return false;
  const free=fmFocusFree(w);
  const cost=free?0:fmFocusCost();
  if(cost>0&&(!(cost>0)||!isFinite(cost)||S.coins+1e-9<cost)) return false;
  if(cost>0) S.coins-=cost;
  w.ff=f; w.ffn=(+w.ffn>0?Math.floor(+w.ffn):0)+1;
  if(typeof computeMods==='function') M=computeMods();
  if(typeof staffSig!=='undefined') staffSig='';
  if(typeof SW!=='undefined') SW.sig='';
  const label=typeof TIER_S!=='undefined'?TIER_S[w.fm]:String(w.fm);
  const pay=cost>0?` · 🪙 ${typeof fmt==='function'?fmt(cost):Math.round(cost)}`:'';
  if(typeof toast==='function') toast(`🧢 <b>${w.name}</b> · Phase ${label} focus: ${fmFocusLabel(f)} · ${fmEffectText(w)}${pay}`);
  if(typeof sfx==='function') sfx(cost>0?'buy':'unlock');
  if(typeof checkAch==='function') checkAch();
  return true;
}
/* ---------- Plant Manager: one skill-10 hire, once all three phases have a foreman ---------- */
function pmIs(w){return !!(w&&w.pm&&!w.founding&&!fmPhase(w));}
function pmOf(){
  if(!S||typeof staffState!=='function') return null;
  const t=staffState().team;
  for(let i=0;i<t.length;i++) if(pmIs(t[i])) return t[i];
  return null;
}
function pmGate(){return fmOpen()&&fmCount()===3;}
function pmEligible(w){
  if(!w||w.founding||w.train||w.pm||fmPhase(w)) return false;
  if(typeof STAFF_ROLES==='undefined'||!STAFF_ROLES[w.role]) return false;
  const sk=+w.skill;
  return isFinite(sk)&&sk>=PM_SKILL;
}
function pmAura(id){
  if(!pmOf()) return 1;
  if(fmPhaseOfBld(id)) return 1;
  return PM_SPD;
}
function pmCost(){return typeof keptCoin==='function'?keptCoin(PM_BASE,PM_SEC):PM_BASE*(typeof cs==='function'?cs():1);}
function pmPromote(wid){
  if(!pmGate()||pmOf()) return false;
  const w=staffState().team.find(x=>x&&x.id===wid);
  if(!pmEligible(w)) return false;
  const cost=pmCost();
  if(!(cost>0)||!isFinite(cost)||S.coins+1e-9<cost) return false;
  S.coins-=cost;
  w.pm=1;
  if(w.assign&&(w.role==='mill'||w.role==='engineer')) w.assign=null;
  if(typeof computeMods==='function') M=computeMods();
  if(typeof staffSig!=='undefined') staffSig='';
  if(typeof SW!=='undefined') SW.sig='';
  if(typeof toast==='function') toast(`🎩 <b>${w.name}</b> is Plant Manager · +3% speed on the Research Lab`);
  if(typeof sfx==='function') sfx('unlock');
  if(typeof checkAch==='function') checkAch();
  return true;
}
function pmDemote(wid){
  const w=staffState().team.find(x=>x&&x.id===wid);
  if(!w||!w.pm) return false;
  w.pm=0;
  if(typeof computeMods==='function') M=computeMods();
  if(typeof staffSig!=='undefined') staffSig='';
  if(typeof SW!=='undefined') SW.sig='';
  if(typeof toast==='function') toast(`🎩 <b>${w.name}</b> steps down as Plant Manager`);
  if(typeof sfx==='function') sfx('buy');
  return true;
}
/* door-side points along a phase column, in chain order. Empty when that phase has no building. */
function fmSpots(ph){
  const out=[];
  if(typeof BUILDINGS==='undefined'||typeof swBldPts!=='function') return out;
  ph=+ph;
  for(const b of BUILDINGS){
    if(BTIER[b.id]!==ph) continue;
    const st=S.buildings[b.id];
    if(!st||!(st.lvl>0)) continue;
    const L=typeof LOTS!=='undefined'?LOTS[b.id]:null;
    if(L&&L.prem&&!(S.premium&&S.premium.lvl)) continue;
    const P2=swBldPts(b.id,0);
    if(P2&&P2.c) out.push(P2.c);
  }
  return out;
}
/* the central lane, plus one step off the contract office. The office sits in the helper strip; the lane is the aisle between the phase columns. */
function pmSpots(){
  const out=[];
  if(typeof uvIJ==='function'){for(const u of [18,26,34]) out.push(uvIJ(u,1.15));}
  if(typeof OFFICE!=='undefined') out.push([OFFICE.ci+.15, OFFICE.cj+1.65]);
  return out;
}
/* full-speed supply and demand per good (logs left out: they are not sold). Tests and the balance note read this. */
function fmBalance(){
  const made={},need={};
  if(typeof BUILDINGS==='undefined') return {};
  for(const b of BUILDINGS){
    const st=S.buildings[b.id];
    if(!st||!(st.lvl>0)||st.on===false) continue;
    if(b.premium&&!(S.premium&&S.premium.lvl)) continue;
    const sp=bSpeed(b.id);
    if(!(sp>0)||!isFinite(sp)) continue;
    for(const k in b.out){if(!(b.out[k]>0)) continue; made[k]=(made[k]||0)+b.out[k]*sp*bOutK(b.id,k);}
    for(const k in b.inp){if(!(b.inp[k]>0)) continue; need[k]=(need[k]||0)+b.inp[k]*sp*bInMult(b.id);}
  }
  const goods={};
  const keys={}; for(const k in made) keys[k]=1; for(const k in need) keys[k]=1;
  for(const k in keys){
    if(k==='logs') continue;
    const m=made[k]||0, n=need[k]||0;
    goods[k]={made:m,need:n,r:n>1e-12?m/n:null};
  }
  goods.logs={made:0,need:need.logs||0,r:null};
  return goods;
}
/* name tags. Cached pills. Low graphics and the late-game phone fit zoom draw none. */
function fmTagsDraw(ctx){
  if(typeof gfxLow==='function'&&gfxLow()) return;
  if(typeof dcOn==='function'&&dcOn()) return;
  if(typeof SW==='undefined'||!SW.hits) return;
  const z=scene.cam.z;
  for(const a of SW.hits){
    const w=a.w; if(!w) continue;
    const fore=fmPhase(w), plant=!!w.pm&&!fore;
    if(!fore&&!plant) continue;
    const p=P(a.i,a.j), s=w2s(p[0],p[1]);
    const y=s[1]-62*z;
    if(s[0]<-80||s[0]>scene.w+80||y<-40||y>scene.h+40) continue;
    const name=(w.name||(plant?'Manager':'Foreman')).split(' ')[0];
    if(plant) pill(ctx,s[0],y,name,{lo:1,fs:10,bg:'#f7fbff',fg:'#1e3348',stroke:'#9eb4cc',lw:1.5,padX:8,padY:3,pri:36,stick:1});
    else pill(ctx,s[0],y,name,{lo:1,fs:10,bg:'#fff8e4',fg:'#3a2410',stroke:'#e0b040',lw:1.5,padX:8,padY:3,pri:36,stick:1});
    FM.drawn++;
  }
}
function fmFlowLine(){
  const bits=[];
  for(let ph=1;ph<=3;ph++){
    const w=fmOf(ph); if(!w) continue;
    const label=typeof TIER_S!=='undefined'?TIER_S[ph]:String(ph);
    bits.push(`${label} ${(w.name||'').split(' ')[0]} ${fmEffectText(w)}`);
  }
  const pm=pmOf();
  if(pm) bits.push(`Plant ${(pm.name||'').split(' ')[0]} +3% lab`);
  if(!bits.length) return '';
  return `<div class="lg-flow fm-flow">🧢 <b>Foremen</b> ${bits.join(' · ')}</div>`;
}
/* old and damaged saves: one foreman per phase, at most one Plant Manager, focus is Speed unless it is a real pick */
function fmNorm(o){
  const st=o&&o.staff; if(!st||!Array.isArray(st.team)) return o;
  const seen={};
  let pm=0;
  for(const w of st.team){
    if(!w||typeof w!=='object') continue;
    const ph=+w.fm;
    const sk=+w.skill;
    const trained=isFinite(sk)&&sk>=FM_SKILL&&!w.founding;
    if(ph!==1&&ph!==2&&ph!==3||!trained||seen[ph]) w.fm=0;
    else {seen[ph]=1; w.fm=ph;}
    if(!FM_FOCI[w.ff]) w.ff='speed';
    const n=+w.ffn; w.ffn=(n>0&&isFinite(n))?Math.min(99,Math.floor(n)):0;
    const want=!!w.pm;
    w.pm=0;
    if(!want||pm||w.founding||fmPhase(w)||!(sk>=PM_SKILL)||!isFinite(sk)) continue;
    w.pm=1; pm=1;
  }
  return o;
}
