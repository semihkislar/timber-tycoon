'use strict';

/* ===================== MAIN RENDER (HUD + open sheet) ===================== */
let chopRateDisplay=0;
function render(){
  if(!M) M=computeMods();
  const target=S.coins;
  if(Math.abs(dispCoins-target)>0.5){dispCoins+=(target-dispCoins)*0.25;if(Math.abs(dispCoins-target)<1) dispCoins=target;} else dispCoins=target;
  const coinEl=$('hCoins'); const shown=fmt(dispCoins);
  if(coinEl.textContent!==shown){coinEl.textContent=shown;
    if(target>lastDispCoins+0.5){coinEl.classList.remove('tick');void coinEl.offsetWidth;coinEl.classList.add('tick');}
    lastDispCoins=target;}
  $('hIncome').textContent='+'+fr(coinRate)+'/s';
  {const ov=typeof ovfHud==='function'?ovfHud():(yardFull()?['Yard full','yardfull','Log Yard full']:null),t=ov?ov[0]:fr(logRate()+chopRateDisplay*chopPower())+'/s',e=$('hLogs');if(e.textContent!==t) e.textContent=t;   // v2.20.1 · v2.40 overflow
    const hc=e.parentNode,cl=ov?ov[1]:'',ti=ov?ov[2]:'Logs per second';if(hc._yf!==cl){hc._yf=cl;hc.classList.remove('yardfull','yardovf','part');if(cl) hc.classList.add(...cl.split(' '));}if(hc.title!==ti) hc.title=ti;}
  $('hSeeds').textContent=fmt(S.seeds)+(S.legacy?` · ×${legacyMult()<10?legacyMult().toFixed(2):fmt(legacyMult())}`:'');   // v2.18: spendable Seeds · Legacy bonus
  const L=$('sceneLabel'); if(!golden.cur){const tx=sceneLabelText(); if(L.textContent!==tx) L.textContent=tx;}
  updateBuildingSheet(); updateCollectors(); if(typeof updateYard==='function') updateYard(); updateMarket(); updateUpgrades(); updateTrees(); updateCompany(); updateAch(); renderEvents();
  renderOrderCard(); if(typeof ntOrderCard==='function') ntOrderCard(); renderDailyChip(); updateOrders(); updatePrem(); updateWx(); updateScBadge(); updateStaff(); updateRnd(); updateForestUI(); updatePower(); if(typeof updateRisk==='function') updateRisk(); updateBuilders(); updateShip(); updateFlowLegend(); if(typeof updateBpChip==='function') updateBpChip(); if(typeof townUpdate==='function') townUpdate(); if(typeof obTick==='function') obTick();   // v2.38 first-steps guide · v2.55 town sheet
  if(curSheet==='set'){const t=$('sndToggle'); t.checked=!S.muted;}
  mobileRender();
}
function rebuildAll(){cSig='';scSig='';scBadgeSig='';plSig='';bpSig='';mktSig='';upgSig='';treeSig='';evSig='';achSig='';yardSigV='';scene._fsig='';ordSig='';dailySig='';dailyChipSig='';premSig='';ordCardSig='';wxSig='';staffSig='';resSig='';tradeSig='';pwSig='';bySig='';M=computeMods();render();}
function toggleMute(){S.muted=!S.muted; updateMuteBtn(); save(true);}
function updateMuteBtn(){const b=$('muteBtn'); if(b) b.textContent=S.muted?'🔇':'🔊'; const t=$('sndToggle'); if(t) t.checked=!S.muted;}

/* ===================== INPUT (HUD) ===================== */
function setupUI(){
  $('kCoins').innerHTML=svgIcon('coins',24);
  $('kLogs').innerHTML=svgIcon('logs',24);
  $('kSeeds').innerHTML=svgIcon('seeds',24);
  $('logoIcon').innerHTML=svgIcon('tree',24);
  $('verBadge').textContent='v'+VERSION; $('footerVer').textContent='v'+VERSION;
  document.querySelectorAll('#bottombar .bb').forEach(b=>{b.querySelector('.bi').innerHTML=UI_ICONS[b.dataset.s];
    b.onclick=()=>{if(curSheet===b.dataset.s) closeSheet(); else openSheet(b.dataset.s);};});
  $('shClose').onclick=closeSheet;
  document.querySelectorAll('.seg.mult button').forEach(b=>b.onclick=()=>setMult(b.dataset.m));
  $('bpBuy').onclick=()=>{if(sheetBld&&S.buildings[sheetBld].lvl&&wsHas(sheetBld)&&wsRoom(sheetBld)<1){if(typeof HOLD==='object'&&HOLD.el===$('bpBuy')&&HOLD.n>0){holdStop();return;} bpTab('ws');return;} if(sheetBld){buyBuilding(sheetBld,undefined,sheetBld==='sawmill'&&sawByLogs()?{logsOnly:true}:undefined);render();}};   // v2.20.1: the first Sawmill is paid in logs · v2.22: at a gate a hold-repeat stops, a fresh tap opens the Workstations
  $('bpOn').onchange=()=>{if(sheetBld){S.buildings[sheetBld].on=$('bpOn').checked;render();}};
  $('bpPrev').onclick=()=>cycleBuilding(-1); $('bpNext').onclick=()=>cycleBuilding(1);
  $('saveBtn').onclick=()=>save();
  $('muteBtn').onclick=()=>toggleMute();
  $('sndToggle').onchange=()=>{S.muted=!$('sndToggle').checked;updateMuteBtn();save(true);};
  $('fitBtn').onclick=()=>{fitCamera(false);};
  $('resetBtn').onclick=()=>confirmModal('Reset everything?','This permanently wipes your save, including Seeds. This cannot be undone.','Wipe save',hardReset);
  $('prestigeBtn').onclick=()=>rpConfirm();   // v2.18 Replant 2.0 confirm sheet (js/replant.js)
  setupReplantUI();
  document.addEventListener('visibilitychange',()=>{if(document.hidden) save(true);});
  window.addEventListener('beforeunload',()=>save(true));
  setupPremiumUI(); setupWx(); setupRndUI(); if(typeof setupBlueprintUI==='function') setupBlueprintUI(); if(typeof setupOnboardUI==='function') setupOnboardUI();
  $('forestChip').onclick=()=>{if(curSheet==='crew') closeSheet(); else openSheet('crew');};
  setupMobile();
  updateMuteBtn();
}
function dockSale(v){scene.earnAcc+=0;const p=P(DOCK.ci+.4,DOCK.cj+.2,74);scene.floats.push({x:p[0],y:p[1]-14,text:'+'+fmt(v),coin:true,t:0,dur:1.4,big:true});scene.lastEarned=S.totalEarned;}

/* ===================== LOOP ===================== */
let lastNow=Date.now(), lastSaveAt=Date.now(), lastAchAt=Date.now();
let lastRenderAt=0;
function loop(){
  if(document.hidden) return;   // v2.8: no tick/DOM work while hidden; the elapsed time is caught up (offline sim) on return
  const now=Date.now(); let dt=(now-lastNow)/1000; lastNow=now;
  if(dt>15){
    const r=simulateOffline(Math.min(dt,offCap())); if(r.coins>0) toast(`⏱️ Caught up ${fmtTime(dt)}: +🪙${fmt(r.coins)}`);
  } else if(dt>0){ while(dt>0){const d=Math.min(dt,0.25);tick(d,false);dt-=d;} }
  chopRateEma*=0.9; chopRateDisplay+=(chopRateEma-chopRateDisplay)*0.2;
  if(now-lastAchAt>1000){lastAchAt=now;checkAch();}
  if(now-lastRenderAt>=240){lastRenderAt=now;render();}
  if(now-lastSaveAt>30000){lastSaveAt=now;save(true);}
}
function welcomeBack(elapsed,r){
  const capped=elapsed>offCap();
  const lines=RES.filter(x=>r.p[x.id]>0.5).map(x=>`<div>${x.icon} ${x.name} produced</div><div>${fmt(r.p[x.id])}</div>`).join('');
  const bl=r.built>0?`<br>🏗️ Your builders added <b>${fmt(r.built)}</b> building level${r.built>1?'s':''}.`:'';
  const mi=typeof mishActive==='function'&&mishActive()?`<br>🍀 No bad luck while you were away: setbacks (storms, floods, thefts, breakdowns…) only happen while you play.${r.fixed?` Your crews finished ${r.fixed} repair${r.fixed>1?'s':''}.`:''}`:'';   // v2.26
  const pl=r.planted>0.5?`<br>🌱 Your planters put <b>${fmt(r.planted)}</b> saplings in the ground; the forest now stands at <b>${Math.round((1-S.forest.st/forestPlots())*100)}%</b> covered.`:'';
  modal('🌲 Welcome back, Tycoon!',`You were away for <b>${fmtTime(elapsed)}</b>${capped?` (offline progress capped at ${Math.round(offCap()/3600)}h)`:''}.<br>Your crews kept working and earned <b style="color:#b06a00">🪙 ${fmt(r.coins)}</b>.${pl}${bl}${mi}
    ${lines?`<div class="gainlist">${lines}</div>`:''}`,[{label:'Back to work!',cls:'gold'}]);
}
function hardResetScene(){scene.workers=[];scene.jacks=[];scene.forklifts=[];yardSigV='';scene._fsig='';scene.lastEarned=S.totalEarned;}
function bootHide(){
  const el=document.getElementById('boot'); if(!el||el.dataset.bye) return;
  el.dataset.bye='1'; el.style.pointerEvents='none';
  try{performance.mark('tt-splash-off');}catch(e){}
  if(navigator.webdriver){el.remove(); return;}
  el.classList.add('off');
  setTimeout(()=>{if(el.parentNode) el.remove();}, 380);
}
function init(){
  loadAtlas();
  const loaded=load();
  if(typeof staffMigrateFromMgr==='function'){staffMigrateFromMgr(); if(S._needStaffMig) delete S._needStaffMig;}
  if(S.staff&&!(S.staff.candidates&&S.staff.candidates.length)&&typeof staffRefreshCandidates==='function') staffRefreshCandidates(false);
  M=computeMods();
  if(typeof tierIntro==='function') tierIntro();   // v2.20 factory tiers (one-time note)
  setupUI();
  initScene();
  if(loaded){
    const elapsed=(Date.now()-S.lastSave)/1000;
    if(elapsed>10){const sec=Math.min(elapsed,offCap());const r=simulateOffline(sec);welcomeBack(elapsed,r);}
    tick(0.1,false);
    checkAch(true);
  }
  scene.lastEarned=S.totalEarned;
  rebuildAll();
  if(!loaded&&typeof obStart==='function') obStart(false);   // v2.38: the first-steps guide, brand-new saves only
  // The old first scene was one long task, so the first loop tick covered that stall.
  // Spreading the scene removes the stall; this catch-up keeps the opening minutes in step.
  lastNow=Date.now()-320;
  setInterval(loop,100);
  document.addEventListener('visibilitychange',()=>{if(document.hidden){save(true);lastSaveAt=Date.now();} else loop();});
  window.addEventListener('pagehide',()=>save(true));
  bootHide();
}

// test / debug hook
window.TT={get S(){return S;},set S(v){S=v;},GFX,gfxSet,gfxLow,gfxMode,simulate,simulateOffline,tick,chop,buyCollector,
  buyBuilding:(id,n,opt)=>buyBuilding(id,n,Object.assign({wsAuto:true},opt||{})),   // v2.22: the test/dev API also buys the workstation levels a purchase needs
  buyBuildingRaw:buyBuilding,bldNextCost,buyWs,wsLvl,wsCap,wsRoom,wsGate,wsNext,wsCost,wsNeedFor,wsBlocked,wsGrandfather,wsSpd,wsOut,wsIn,wsMult,wsSetTier,wsSetSpd,wsSetMgr,wsSetCount,wsSetNeed,WS_SETS,WS_DEF,WS_GATES,WS_MAX,WS_LV,
  upLvl,upMax,upCost,upReqOk,upReqTxt,upDesc,buyUpgrade,buyTree,sellAll,doPrestige,hardReset,save,load,
  pendingSeeds,logRate:()=>{M=computeMods();return logRate();},price:id=>{M=computeMods();return price(id);},bstat,rates,get coinRate(){return coinRate;},
  triggerEvent,render,rebuildAll,ACH,checkAch,achCount,spawnGolden,catchGolden,golden,get M(){return M;},COLLECTORS,BUILDINGS,UPGRADES,TREES,bulkCost,COL_SCALE,setBuyMult:m=>{buyMult=m;},VERSION,migrateSave,scene,MILESTONES,msCount,nextMs,totStars,bSpeed,workersFor,
  // v2.0 iso scene helpers
  LOTS,YARD,DOCK,P,w2s,s2w,hitTest,sceneTap,fitCamera,zoomAt,openSheet,closeSheet,get curSheet(){return curSheet;},get sheetBld(){return sheetBld;},
  lotScreen:id=>{const L=id==='yard'?YARD:id==='dock'?DOCK:LOTS[id];const p=P(L.ci,L.cj,14);return w2s(p[0],p[1]);},
  forestScreen:()=>{const [tb,bb]=barH();for(let y=tb+60;y<scene.h-bb-40;y+=23) for(let x=40;x<scene.w-40;x+=29){const h=hitTest(x,y);if(h.type==='forest'&&!(golden.cur&&Math.hypot(x-golden.cur.x,y-golden.cur.y)<80)) return [x,y];} return null;},
  // v2.1 entity helpers
  LANDINGS,
  forestPeople:()=>{const [tb,bb]=barH();const all=[...scene.jacks,...(scene.foreman?[scene.foreman]:[]),...(scene.planters||[])];
    return all.map(p=>{const q=P(p.i,p.j);const s=w2s(q[0],q[1]);return {st:p.st,type:p.type||'crew',pose:p.pose,i:p.i,j:p.j,sx:s[0],sy:s[1],vis:s[0]>8&&s[0]<scene.w-8&&s[1]>tb+20&&s[1]<scene.h-bb-4};});},
  vehicles:()=>({log:scene.logTrucks.map(v=>({li:v.li,s:v.s,v:v.v,load:v.load,done:!!v.done,i:v.i,j:v.j,yaw:v.yaw})),dock:scene.dockTrucks.map(v=>({li:v.li,s:v.s,v:v.v,load:v.load,i:v.i,j:v.j,yaw:v.yaw})),market:(scene.marketVans||[]).map(v=>({li:v.li,s:v.s,v:v.v,load:v.load,done:!!v.done,i:v.i,j:v.j,yaw:v.yaw,cargo:v.cargo,cart:!!v.cart,bid:v.bid})),forklifts:scene.forklifts.length,harvesters:scene.harvesters.length}),
  // v2.2 premium / orders / storage helpers
  MAIN_BLD,PREM_BLD,PREM,buyPremium,premCost,buyStorage,stoCost,stoLvl,stockCaps,bldCap,offerOrder,acceptOrder,declineOrder,deliverFromStock,makeOrder,prodRate,focusPrem,ordPlan,ordPay,ordInc,ordRate,ordSlots,ordBoardMax,ordNorm,dailyResize,CHAINS,CH_STEPS,CH_MULT,CH_STEP,CH_BONUS,CH_GROW,makeChain,offerChain,acceptChain,declineChain,chPlanStep,chPlanAll,chainsOpen,chBonus,dailyReady,dailyGoods,shMakeOffer,shReward,
  premScreen:()=>{const p=P(PREM.ci,PREM.cj,10);return w2s(p[0],p[1]);},PROW,PGATES,PDOCK,inPremRow,premLinks:()=>premLinks(),plifts:()=>(scene.plifts||[]).map(f=>({src:f.src,dst:f.dst,res:f.res,i:f.i,j:f.j})),
  // v2.3 world clock / seasons / weather helpers
  DAY_LEN,SEASON_DAYS,SEASONS,WEATHER,dayPhase,dayNum,seasonIdx,weatherId,setWeather,setClock,clockStr,dayState,isNight,
  // v2.55 town growth
  TOWN_STAGES,TOWN_BONUS,townNorm,townStage,townBest,townMade,townMult,townMarketGood,marketPrice,townCredit,townFoot,townPlot,townVanExtra,townStageName,townPctLabel,focusTown,townScreen,townHit,
  get townHide(){return townHide;},set townHide(v){townHide=!!v;},
  // v2.5 research / trade helpers
  RNODES,CITIES,CMAP,bldUnlocked,freeSlot,harborAvail,labBuilt,nodeAvail,openResearch,openTrade,vesselPose,hasRes,doResearch,canResearch,labRP,buyHarbor,openRoute,dispatch,departNow,harborLvl,harborCost,routeOpen,tradeMult,tradeGoods,campusOpen,harborOpen,HOME,
  CAPS,CAPN,CAP_BASE,MILL_GOODS,capNode,capOpen,capReady,capOf,capWhy,capPick,capSwapCost,capCount,capSummary,capReplantNote,capNorm,
  // v2.6 daily contracts
  // v2.37 seasonal export contracts
  SC_THEMES,SC_IDS,SC_LINES,SC_WIN,SC_FRAC,SC_MULT,SC_PAY,SC_SHARE,SC_UNLOCK,SC_MIN_LEFT,scLen,scKey,scLeft,scState,scNorm,scOpen,scGoods,scLine,scReward,scMake,scResize,scOffer,scAccept,scSkip,scDeliver,scPct,scTick,scKeep,scYear,scWon,scAttn,openSeason,updateScBadge,
  dailyOpen,makeDailyOffers,acceptDaily,declineDaily,deliverDaily,makeDailyContract,dayKey,streakMult,openDaily,dailyAwaiting,dailyActiveN,DAILY_MAX_ACTIVE,DAILY_DIFFS,OFFICE,spawnCourierVan,get ordTab(){return ordTab;},set ordTab(v){ordTab=v;},

  // v2.4 managers / fire helpers
  MANAGERS,RARITY,SKILLS,portraitSVG,mgrLvl,hireMgr,levelMgr,mgrHireCost,mgrUpCost,mgrSpd,mgrIn,mgrOut,mgrSto,mgrOrders,startFire,tapFire,fireRisk,buyStation,stationCost,stationLvl,onFire,STATION,
  // v2.14 staff system
  STAFF_ROLES,STAFF_TRAITS,staffState,staffFresh,staffHireCandidate,staffAssign,staffUnassign,staffStartTrain,staffMigrateFromMgr,staffRefreshCandidates,staffRerollFree,
  staffTrainCost,staffTrainTime,staffTrainGain,staffTrainAllPlan,staffTrainAll,staffTrainAllSheet,staffEco,staffIncRef,STAFF_FX,STAFF_R0,
  staffWageOf,staffHireCostOf,staffWageTotal,staffOutputRate,staffMillSpd,staffEngIn,staffForkBonus,staffChopBonus,staffHaulBonus,staffSlots,staffCanAssign,staffAtBuilding,staffHiredCount,staffTick,
  staffCap,staffCapNow,staffCapCount,staffCapRoom,staffCapsAll,staffOverCap,staffLetGo,staffAssignSheet,staffPickForBld,staffPickClose,STAFF_CAPS,staffColumn,
  FM_SKILL,FM_LO,FM_HI,FM_CAP,FM_BASE,FM_SEC,FM_FOCUS_BASE,FM_FOCUS_SEC,PM_SKILL,PM_SPD,PM_BASE,PM_SEC,FM,fmOpen,fmEligible,fmPhase,fmFocus,fmOf,fmCount,fmOffSpeed,fmPct,fmAura,fmIn,fmSafe,fmPhaseBuilt,fmCost,fmFocusFree,fmFocusCost,fmFocusLabel,fmEffectText,fmPromote,fmDemote,fmSetFocus,pmIs,pmOf,pmGate,pmEligible,pmAura,pmCost,pmPromote,pmDemote,fmSpots,pmSpots,fmBalance,fmNorm,fmFlowLine,fmTagsDraw,
  get staffTabCur(){return staffTab;},set staffTabCur(v){staffTab=v;},
  // v2.15 staff in the world
  SW,SW_ROLE,SW_CAP,swLook,swHit,swOpenCard,swFind,swStatus,swSync,staffOnBreak,staffBreakRate,STAFF_BREAK_AT,STAFF_BREAK_REFILL,
  staffPeople:()=>SW.list.map(a=>{const p=P(a.i,a.j);const s=w2s(p[0],p[1]);return {wid:a.wid,role:a.role,st:a.st,pose:a.pose,rest:a.rest,i:a.i,j:a.j,sx:s[0],sy:s[1],vis:a.vis,alpha:a.alpha,seat:a.seat};}),
  fireScreen:bid=>{const L=LOTS[bid];return L.top?w2s(L.top[0],L.top[1]):null;},stationScreen:()=>{const p=P(STATION.ci,STATION.cj,12);return w2s(p[0],p[1]);},
  // v2.7 forest / planting crew helpers
  PLANTERS,PMAP,buyPlanter,plCost,plRate,plantCap,fellDemand,forestPlots,forestEff,growMult,logRatePot:()=>{M=computeMods();return logRatePot();},forestState,FELL,FOREST_BASE,LAND_PER,planterPeople:()=>scene.planters||[],forestScreenAt:(i,j)=>{const p=P(i,j);return w2s(p[0],p[1]);},
  SPR,sprClear,shadeCacheSize:()=>_sh.size,
  YD,ydInfo,ydAudit,ydSpritesOn,ydGroundOn,ydChunkTag,   // v2.66 yard detail
  canSell,saleValue,logCap,yardRun,yardFull,SAW_LOGS,sawByLogs,sawLogsOk,colCost,canFirstBuild,   // v2.20.1 logs are raw material
  // v2.9 mobile / camera helpers
  GI,flyTo,flyToWorld,camLimits,camBusy,camOut,focusLot,JUMPS,jumpTo,toggleJump,attentionList,nextAttention,autoFocus,SH,shSnaps,setSheetState,applySheetState,
  HOLD,buyMaxBld,toggleHud,railMode,compactMode,haptic,prefs,viewBand,sceneTapAt:(x,y)=>handleTap(x,y),get ground(){return scene.gl;},
  // v2.10 power plant helpers
  PW_MAX,PW_FUELS,PW_PERKS,PWZ,pwLvl,pwCost,pwUnlocked,pwVisible,pwShare,pwEff,pwBoost,pwNeed,pwCapacity,pwStatus,buyPower,setPowerFuel,setPowerOn,openPower,
  MISH_DEF,MISH_GAP,INS_MAX,mishState,mishRoll,mishApply,mishWeights,mishGrace,mishActive,mishBroken,mishRepair,mishRepairCost,buyInsurance,insLvl,insCost,insCut,mishInc,mishBldMult,mishKeep,insBase,INS_SEC,   // v2.26 (+ v2.42 insBase/INS_SEC)
  CL_MAX,CL_TTL,CL_DISC,CL_DISC_MAX,CL_SEC,DR_DUR,DR_COOL,DR_DODGE,DR_REPAIR,clState,clAdd,clFile,clBank,clPay,clDisc,drActive,drLeft,drCool,drCost,drCan,runDrill,   // v2.41
  PW_LOGMODES,PW_RESERVES,PW_LOG_FUEL,pwLogMode,pwReserveSec,pwLogReserve,pwLogUse,setPowerLogs,setPowerReserve,chainYield,shareAlloc,SHARED_GOODS,TAR_GLUE,paperYieldAt,pelletYieldAt,PAPER_FROM,PAPER_STEP,PELLET_FROM,PELLET_STEP,BYPROD,byProd,PRI_RATE,advExport,advGap,   // v2.24
  powerScreen:()=>{const p=P(PWZ.ci,PWZ.cj,20);return w2s(p[0],p[1]);},
  // v2.12 builders' yard helpers
  BY_MAX,BY_LV,BY_PLANS,BY_BUDGETS,BY_PERKS,BY_WAIT,BYZ,byLvl,byCost,byUnlocked,byVisible,byCrews,byBatch,byDur,byBudget,byAfford,byPick,byStatus,byJobOf,byAllowed,
  buyBuilders,setBuildersOn,setBuildersPlan,setBuildersBudget,setBuildersAllow,byTrucks:()=>(scene.by?scene.by.trucks:[]).map(t=>({id:t.job,bid:t.bid,li:t.li,s:t.s,v:t.v,i:t.i,j:t.j,crew:t.crew,done:!!t.done,walk:!!t.walk})),
  byScreen:()=>{const p=P(BYZ.ci,BYZ.cj,16);return w2s(p[0],p[1]);},byPeople:()=>scene.by?scene.by.people:[],
  // v2.35 Replant Blueprints
  BP_SLOTS,BP_GAP,BP_BATCH,BP_BUDGETS,BP_PRI,BP_STEP,bpTier,bpUnlocked,bpSlotsOpen,bpClean,bpState,bpPlan,bpActive,bpCapture,bpClear,bpSetTarget,bpBump,bpSetPri,bpCyclePri,bpSetRun,bpSetBudget,bpSetSlot,bpSetInc,
  OB_STEPS,OB_FAR,OB_BLD,obFar,obStart,obSkip,obNext,obActive,obState,obTarget,obNorm,obPointer,   // v2.38 onboarding
  bpSteps,bpBudget,bpDo,bpApplySettings,bpStartRun,bpKeep,bpProgress,bpLeft,bpStatus,bpTick,updateBlueprint,updateBpChip,bpOpenTab,rpTabOpen,
  get cam(){return scene.cam;}, backingDpr, MAX_BACKING};
window.__booted=false;
init();
window.__booted=true;
