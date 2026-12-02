# v2.63: staff careers part 2. A phase foreman has a focus. Speed is the v2.59 aura.
# Thrift cuts that column's input by the same 5..10% and does not change its output.
# Safety cuts fire and breakdown risk by the same amount, on top of the other safety
# systems, and never to zero. The first focus change each run is free; the next costs
# keptCoin. A Plant Manager opens once all three phases have a foreman and adds +3%
# speed at the Research Lab. Older saves load. A foreman with no focus is Speed.
# The first minutes of a run match v2.62. Logs stay unsellable.
from playwright.sync_api import sync_playwright
import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _server import URL, BASE, ROOT, ver
from _pace import ready, paint, touch_at
from shots import shot_path
FAILS=[]
FM_BASE=80000
FOCUS_BASE=25000
PM_BASE=400000
def ok(c, msg):
    print(('PASS ' if c else 'FAIL ')+msg, flush=True)
    if not c: FAILS.append(msg)
def E(pg, js, arg=None):
    js=js.strip()
    if js.startswith('()=>') or js.startswith('() =>'):
        js='('+js+')()'
    return pg.evaluate(js) if arg is None else pg.evaluate(js, arg)
def near(a, b, rel=1e-6, abs_=1e-6):
    return abs(a-b)<=abs_+rel*max(abs(a), abs(b), 1)
OLD=BASE+'releases/v2.62/index.html'
CLEAR='if(!sessionStorage.getItem("_c")){sessionStorage.setItem("_c","1");try{localStorage.clear()}catch(e){}}'
SEED='(()=>{let s=256;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};})();'
QUIET=r'''()=>{S.events=[];S.nextEvent=1e15;S.fires={};S.fireCool=1e15;if(S.orders){S.orders.next=1e15;S.orders.chNext=1e15;S.orders.offers=[];S.orders.acts=[];}if(S.mish)S.mish.next=1e15;S.prefs.autoFocus=false;if(S.ob)S.ob.st="skip";if(S.wx){S.wx.w="clear";S.wx.next=1e15;}if(typeof ntClear==="function")ntClear();window.toast=()=>{};window.save=()=>{};window.sfx=()=>{};document.querySelectorAll(".toast,.modal-bg").forEach(e=>e.remove());}'''
EARLY=r'''(()=>{if(typeof vilOpen==='function') vilOpen=()=>false;if(typeof mktWaves==='function') mktWaves=()=>false;   /* v2.64: the village asks for goods from the Sawmill on; v2.64.2: Market trucks come in waves. The rest of the opening must match */
  const __t=Date.now();Date.now=()=>__t;let sd=12345;Math.random=()=>{sd=(sd*1103515245+12345)%2147483648;return sd/2147483648;};
  window.toast=()=>{};window.save=()=>{};window.sfx=()=>{};
  S.coins=50;S.totalEarned=0;S.time=0;S.legacy=0;S.runCS=1;S.upgrades={};if(S.ob)S.ob.st="skip";
  if(S.forest){S.forest.m=1200;S.forest.y=0;S.forest.s=0;S.forest.st=0;}
  if(S.res){for(const k in S.res)S.res[k]=0;}
  if(S.wx){S.wx.clock=126;S.wx.w="clear";S.wx.ends=0;S.wx.next=1e15;}
  coinRate=0;if(S.run){S.run.inc=0;S.run.incE=0;}
  for(const c of COLLECTORS) S.collectors[c.id]=0;
  for(const b of BUILDINGS){S.buildings[b.id].lvl=0;S.buildings[b.id].on=true;}
  const want=["sawmill","chipper","kiln","carpentry","peeler","pellet","paper","furniture"];
  for(let k=0;k<2400;k++){if(k%4==0){TT.buyCollector("lumberjack",1);if(S.collectors.lumberjack>=10)TT.buyCollector("chainsaw",1);if(S.collectors.chainsaw>=10)TT.buyCollector("truck",1);
    for(const id of want) TT.buyBuilding(id,1);}S.wx.next=1e15;tick(.5,false);}
  return [S.totalEarned,S.buildings.sawmill.lvl,S.buildings.chipper.lvl,S.buildings.carpentry.lvl,S.buildings.paper.lvl,canSell("logs"),S.res.logs>0];})()'''
HIRE=r'''((o)=>{const st=staffState();st.seq=(st.seq||0)+1;const w={id:"w"+st.seq,name:o.name||"Ada Berg",role:o.role||"mill",skill:o.skill||5,rarity:o.rarity||"R",traits:o.traits||["steady"],assign:o.assign||null,energy:100,brk:false,founding:!!o.founding,train:null,look:STAFF_LOOKS[0],fm:0};st.team.push(w);M=computeMods();return w.id;})'''
GOODS=["planks","chips","veneer","beams","chairs","pellets","paper","furniture","glulam","plywood","panels","houses"]
def shot_clean(pg):
    E(pg, QUIET)
    E(pg, r'''()=>{if(typeof checkAch==="function")checkAch(true);if(typeof ntClear==="function")ntClear();document.querySelectorAll(".toast,.confetti,.modal-bg").forEach(e=>e.remove());const f=document.getElementById("fxLayer");if(f)f.innerHTML="";if(scene.particles)scene.particles.length=0;}''')
    paint(pg, 2)
def tap(pg, sel):
    loc=pg.locator(sel).first
    try:
        loc.scroll_into_view_if_needed(timeout=4000)
        loc.tap(timeout=4000)
        return True
    except Exception:
        box=loc.bounding_box()
        if not box: return False
        touch_at(pg, box['x']+box['width']/2, box['y']+box['height']/2)
        return True
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]; missing=[]
    def page(dev=None, init=CLEAR, url=URL):
        if dev:
            d=dict(p.devices[dev]); d.pop('default_browser_type', None)
            ctx=b.new_context(**d, service_workers='block')
        else:
            ctx=b.new_context(viewport={'width':1280,'height':800}, service_workers='block')
        ctx.add_init_script(SEED+init); pg=ctx.new_page()
        pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('response', lambda r: missing.append(r.url) if r.status>=400 and 'favicon' not in r.url else None)
        pg.goto(url); ready(pg); return pg
    pg=page(); E(pg, QUIET)
    ok(ver(E(pg,'TT.VERSION'))>=(2,63), f"VERSION is 2.63 or newer ({E(pg,'TT.VERSION')})")
    sw=open(os.path.join(ROOT,'sw.js'), encoding='utf-8').read()
    m=re.search(r"timber-tycoon-v([\d.]+)", sw)
    ok(m and ver(m.group(1))>=(2,63), 'service-worker cache is timber-tycoon-v2.63 or newer')
    ok(E(pg,'canSell("logs")') is False and E(pg,'fmOpen()') is False and E(pg,'pmGate()') is False and E(pg,'fmCount()')==0 and E(pg,'pmOf()') is None, 'a fresh run has no foreman, no Plant Manager, and the career is still closed')
    # ---- rules: speed is the old aura; thrift and safety replace it; one of each ----
    r=E(pg, r'''()=>{const o={};
      S.buildings.sawmill.lvl=30; S.buildings.chipper.lvl=10; S.buildings.carpentry.lvl=12; S.buildings.pellet.lvl=8;
      S.buildings.plymill.lvl=4; S.premium.lvl=1; S.buildings.atelier.lvl=4; S.buildings.lab.lvl=6;
      S.coins=1e12; M=computeMods();
      const id='''+HIRE+r'''({skill:10,name:"Ada Berg"});
      o.promoted=fmPromote(id,1); o.focus=fmFocus(fmOf(1)); o.aura=fmAura("sawmill"); o.inn=fmIn("sawmill"); o.safe=fmSafe("kiln");
      o.free=fmFocusFree(fmOf(1)); const c0=S.coins; o.sw=fmSetFocus(id,"thrift"); o.paid=c0-S.coins; o.ff=fmOf(1).ff; o.ffn=fmOf(1).ffn;
      o.auraT=fmAura("sawmill"); o.innT=fmIn("sawmill"); o.safeT=fmSafe("kiln"); o.labT=pmAura("lab");
      const c1=S.coins; o.sw2=fmSetFocus(id,"safety"); o.paid2=c1-S.coins; o.cost=fmFocusCost();
      o.auraS=fmAura("sawmill"); o.innS=fmIn("sawmill"); o.safeS=fmSafe("kiln");
      o.same=fmSetFocus(id,"safety");
      const w=fmOf(1); const curve=[];
      for(const sk of [5,6,10,99]){w.skill=sk; w.ff="speed"; curve.push(+fmAura("sawmill").toFixed(4)); w.ff="thrift"; curve.push(+fmIn("sawmill").toFixed(4)); w.ff="safety"; curve.push(+fmSafe("kiln").toFixed(4));}
      w.skill=10; w.ff="speed";
      o.curve=curve; o.phase2=fmAura("carpentry"); o.lab=fmAura("lab"); o.logs=canSell("logs");
      o.p2in=fmIn("carpentry");
      return o;}''')
    ok(r['promoted'] is True and r['focus']=='speed' and abs(r['aura']-1.1)<1e-12 and abs(r['inn']-1)<1e-12 and abs(r['safe']-1)<1e-12, f"a new foreman is Speed, the v2.59 aura, with no input or safety change ({r['focus']}, {r['aura']})")
    ok(r['free'] is True and r['sw'] is True and r['paid']==0 and r['ff']=='thrift' and r['ffn']==1, f"the first focus change is free ({r['paid']}, {r['ff']})")
    ok(abs(r['auraT']-1)<1e-12 and abs(r['innT']-0.9)<1e-12 and abs(r['safeT']-1)<1e-12, f"Thrift removes the speed aura and cuts input to 0.90 ({r['auraT']}, {r['innT']})")
    ok(r['sw2'] is True and near(r['paid2'], r['cost']) and r['cost']==FOCUS_BASE and abs(r['auraS']-1)<1e-12 and abs(r['innS']-1)<1e-12 and abs(r['safeS']-0.9)<1e-12, f"the next change costs the sticker and Safety is 0.90 with no speed or input change ({r['paid2']}, {r['cost']})")
    ok(r['same'] is False, 'setting the focus it already has does nothing')
    want=[1.05,0.95,0.95, 1.06,0.94,0.94, 1.10,0.90,0.90, 1.10,0.90,0.90]
    ok(all(abs(a-b)<1e-9 for a,b in zip(r['curve'], want)), f"skill 5 is 5%, skill 10 is 10%, and the cap holds ({r['curve']})")
    ok(r['phase2']==1 and r['lab']==1 and r['p2in']==1 and r['logs'] is False, 'a Phase 1 focus does not touch Phase 2, the lab, or log sales')
    # Plant Manager gate, one only, skill 10, not a foreman, not founding
    r=E(pg, r'''()=>{const o={};
      for(const w of staffState().team){w.fm=0; w.pm=0; w.ff="speed"; w.ffn=0;}
      S.coins=1e14; M=computeMods();
      const a='''+HIRE+r'''({skill:10,name:"Ada Berg",role:"driver"});
      const b='''+HIRE+r'''({skill:10,name:"Bora Lind",role:"mill"});
      const c='''+HIRE+r'''({skill:10,name:"Cem Yilmaz",role:"engineer"});
      const d='''+HIRE+r'''({skill:9,name:"Deniz Ak",role:"driver"});
      const e='''+HIRE+r'''({skill:10,name:"Eda Kaya",role:"dock"});
      o.closed=pmGate();
      fmPromote(a,1); o.one=pmGate();
      S.buildings.carpentry.lvl=12; fmPromote(b,2); o.two=pmGate();
      fmPromote(c,3); o.three=pmGate()&&!pmOf();
      o.low=pmPromote(d); o.fore=pmPromote(a);
      const coins=S.coins; o.ok=pmPromote(e); o.spent=coins-S.coins; o.cost=pmCost();
      o.who=pmOf()&&pmOf().name; o.again=pmPromote(d); o.n=staffState().team.filter(w=>w.pm).length;
      o.lab=pmAura("lab"); o.saw=pmAura("sawmill"); o.prem=pmAura("atelier"); o.mill=staffMillSpd("sawmill");
      const ed=staffState().team.find(w=>w.name==="Eda Kaya"); ed.role="mill"; ed.assign="sawmill"; M=computeMods();
      o.paused=staffMillSpd("sawmill"); ed.assign=null; ed.role="dock"; M=computeMods();
      S.mgr.emre=4; staffMigrateFromMgr(); const f=staffState().team.find(w=>w.founding);
      o.found=f?pmPromote(f.id):"nof";
      o.logs=canSell("logs");
      return o;}''')
    ok(r['closed'] is False and r['one'] is False and r['two'] is False and r['three'] is True, f'the Plant Manager opens only when all three phases have a foreman ({r["closed"]}, {r["one"]}, {r["two"]}, {r["three"]})')
    ok(r['low'] is False and r['fore'] is False and r['found'] is False, f'skill 9, a phase foreman and a founding manager cannot take it ({r["low"]}, {r["fore"]}, {r["found"]})')
    ok(r['ok'] is True and r['who']=='Eda Kaya' and near(r['spent'], r['cost']) and r['cost']==PM_BASE and r['again'] is False and r['n']==1, f'one skill-10 hire becomes Plant Manager and the price is paid once ({r["spent"]})')
    ok(abs(r['lab']-1.03)<1e-12 and r['saw']==1 and r['prem']==1 and r['paused']==1 and r['logs'] is False, f'+3% at the lab only; a phase building and a premium workshop stay put, and the old job pauses ({r["lab"]}, {r["saw"]}, {r["prem"]}, mill {r["paused"]})')
    # safety stacks with the station and the Fire Marshal, and stays above zero. Thrift stacks with an engineer.
    r=E(pg, r'''()=>{const w=fmOf(1); w.skill=10; w.ff="speed"; S.station.lvl=0; S.mgr.mert=0; M=computeMods();
      const bare=fireRisk("kiln");
      w.ff="safety"; M=computeMods(); const cut=fireRisk("kiln");
      S.station.lvl=5; S.mgr.mert=10; M=computeMods(); const both=fireRisk("kiln");
      w.ff="speed"; M=computeMods(); const station=fireRisk("kiln");
      w.ff="safety";
      const eng=staffState().team.find(x=>x.name==="Cem Yilmaz"); eng.fm=0; eng.role="engineer"; eng.assign="sawmill"; eng.skill=10;
      w.ff="speed"; M=computeMods(); const engOnly=bInMult("sawmill");
      w.ff="thrift"; M=computeMods(); const bothIn=bInMult("sawmill");
      w.ff="safety"; M=computeMods(); const dur=mishBldMult("kiln");
      w.ff="speed"; M=computeMods(); const dur0=mishBldMult("kiln");
      eng.assign=null; eng.fm=3; w.ff="speed"; S.station.lvl=0; S.mgr.mert=0; M=computeMods();
      return {bare, cut, both, station, engOnly, bothIn, dur, dur0};}''')
    ok(r['bare']>0 and abs(r['cut']/r['bare']-0.9)<1e-9 and abs(r['both']/r['station']-0.9)<1e-9 and r['both']>0, f"Safety is ×0.90 on top of the station and the Fire Marshal, and the risk stays above zero ({r['bare']:.4g} → {r['cut']:.4g}, stacked {r['both']:.4g})")
    ok(abs(r['dur']/r['dur0']-0.9)<1e-9 and r['dur']>0, f"the same cut shortens a breakdown ({r['dur0']:.4f} → {r['dur']:.4f})")
    ok(r['engOnly']<1 and abs(r['bothIn']/(r['engOnly'])-0.9)<1e-9 and r['bothIn']>0, f"Thrift multiplies the engineer's input cut and does not zero it ({r['engOnly']:.4f} → {r['bothIn']:.4f})")
    # ---- prices at forest value ×1 / ×50 / ×675 ----
    r=E(pg, r'''()=>{function row(cs, inc){S.runCS=cs; coinRate=inc; if(S.run){S.run.inc=0;S.run.incE=0;} M=computeMods();
        return {fm:[1,2,3].map(ph=>fmCost(ph)), focus:fmFocusCost(), pm:pmCost()};}
      const out={x1:row(1,1e9), x50:row(50,0), x50i:row(50,1e6), x675:row(675,0), x675i:row(675,5e6)};
      S.runCS=1; coinRate=0; if(S.run){S.run.inc=0;S.run.incE=0;} M=computeMods();
      return out;}''')
    ok(all(near(a, FM_BASE*(1 if ph==1 else 1.5 if ph==2 else 2)) for ph,a in zip((1,2,3), r['x1']['fm'])) and near(r['x1']['focus'], FOCUS_BASE) and near(r['x1']['pm'], PM_BASE), f"×1 pays the stickers even at a huge income ({r['x1']})")
    ok(all(near(a, b*50) for a,b in zip(r['x50']['fm'], r['x1']['fm'])) and near(r['x50']['focus'], FOCUS_BASE*50) and near(r['x50']['pm'], PM_BASE*50), f"×50 with quiet income is the sticker times forest value ({r['x50']})")
    ok(near(r['x50i']['focus'], 20*1e6) and near(r['x50i']['pm'], 60*1e6) and all(near(a, 40*1e6) for a in r['x50i']['fm']), f"×50 uses 20 s / 40 s / 60 s of income when that is larger ({r['x50i']})")
    ok(near(r['x675']['focus'], FOCUS_BASE*675) and near(r['x675']['pm'], PM_BASE*675) and near(r['x675i']['focus'], 20*5e6) and near(r['x675i']['pm'], 60*5e6), f"×675 follows the same rule ({r['x675']['pm']:.4g} sticker, {r['x675i']['pm']:.4g} income)")
    # ---- balance: made/need. Thrift must not cut output. Safety must not move the ratios. ----
    bal=E(pg, r'''()=>{function clear(){for(const w of staffState().team){w.fm=0;w.pm=0;w.ff="speed";w.assign=null;} M=computeMods();}
      S.coins=1e18; S.premium.lvl=1; S.runCS=1; coinRate=0; if(S.run){S.run.inc=0;S.run.incE=0;}
      S.research={}; S.mgr={}; S.ws={}; if(S.logi){S.logi.fk=0;S.logi.belt={};S.logi.drone=0;} if(S.power)S.power.lvl=0;
      for(const b of BUILDINGS){S.buildings[b.id].lvl=b.premium||b.tech?16:28; S.buildings[b.id].on=true;}
      S.buildings.lab.lvl=8; for(const c of COLLECTORS) S.collectors[c.id]=80;
      for(const k in S.autosell) S.autosell[k]=true;
      clear(); M=computeMods(); const base=fmBalance(); const lab0=bSpeed("lab"); const saw0=bSpeed("sawmill");
      function put(ph, focus){let w=staffState().team.find(x=>!x.founding&&!x.fm&&!x.pm&&x.skill>=5&&x.name&&x.name.indexOf("Bal")===0);
        if(!w){const id='''+HIRE+r'''({skill:10,name:"Bal "+ph,role:"driver"}); w=staffState().team.find(x=>x.id===id);} w.skill=10; w.fm=ph; w.ff=focus; w.pm=0; w.assign=null;}
      put(1,"speed"); M=computeMods(); const sp1=fmBalance();
      clear(); put(1,"thrift"); M=computeMods(); const th1=fmBalance();
      clear(); put(1,"safety"); M=computeMods(); const sa1=fmBalance();
      clear(); put(1,"speed"); put(2,"speed"); put(3,"speed"); M=computeMods(); const all=fmBalance();
      clear(); put(1,"thrift"); put(2,"thrift"); put(3,"thrift"); M=computeMods(); const thAll=fmBalance();
      clear();
      const pmId='''+HIRE+r'''({skill:10,name:"Bal Plant",role:"dock"});
      const pmW=staffState().team.find(x=>x.id===pmId); pmW.pm=1; pmW.fm=0; M=computeMods();
      const just=fmBalance(); const lab1=bSpeed("lab"); const saw1=bSpeed("sawmill");
      put(1,"speed"); put(2,"speed"); put(3,"speed"); M=computeMods(); const both=fmBalance();
      const keys='''+json.dumps(GOODS)+r''';
      function pack(g){const o={}; for(const k of keys){const x=g[k]||{made:0,need:0,r:null}; o[k]={m:+x.made.toPrecision(4), n:+(x.need||0).toPrecision(4), r:x.r==null?null:+x.r.toPrecision(4)};} return o;}
      function fed(){for(const k in S.res) if(k!=="logs") S.res[k]=0; S.res.logs=1e12; S.forest.m=1e9;
        for(let i=0;i<40;i++){S.res.logs=1e12;S.forest.m=1e9;tick(.5,false);} const f={};
        for(const b of BUILDINGS) if(S.buildings[b.id].lvl) f[b.id]=+((bstat[b.id]&&bstat[b.id].f)||0).toFixed(3); return f;}
      clear(); M=computeMods(); const f0=fed();
      put(2,"thrift"); M=computeMods(); const fth=fed();
      clear(); put(1,"speed"); M=computeMods(); const fsp=fed();
      return {base:pack(base), sp1:pack(sp1), th1:pack(th1), sa1:pack(sa1), all:pack(all), thAll:pack(thAll), just:pack(just), both:pack(both),
        lab0, lab1, saw0, saw1, f0, fth, fsp, logs:canSell("logs"), logNeed:[base.logs.need, th1.logs.need]};}''')
    def ratio(block, k):
        x=bal[block][k]['r']
        return None if x is None else round(x, 2)
    show=['planks','chips','veneer','chairs','paper','plywood']
    print('   BALANCE made/need')
    for name in ('base','sp1','th1','sa1','all','thAll','just','both'):
        print('  ', name, {k:ratio(name,k) for k in show})
    worse=[]
    for k in GOODS:
        if bal['th1'][k]['m']+1e-6<bal['base'][k]['m']*0.999: worse.append('thrift made '+k)
        if bal['sa1'][k]['r'] is not None and bal['base'][k]['r'] is not None and abs(bal['sa1'][k]['r']-bal['base'][k]['r'])>1e-6: worse.append('safety '+k)
        if bal['sp1'][k]['m']+1e-6<bal['base'][k]['m']*0.99: worse.append('speed made '+k)
    ok(not worse and bal['logs'] is False, f'Speed does not cut output, Thrift does not cut output, Safety leaves the ratios put ({worse})')
    ok(bal['th1']['planks']['m']==bal['base']['planks']['m'] and bal['th1']['planks']['n']<=bal['base']['planks']['n']*1.001 and bal['logNeed'][1]<bal['logNeed'][0]*0.93, f"Phase 1 Thrift keeps the plank output and uses fewer logs ({bal['logNeed']})")
    # logs need is inside the balance object
    ok(bal['base']['planks']['r'] and abs(bal['sa1']['planks']['r']-bal['base']['planks']['r'])<1e-9, 'Safety ratios match the factory with no foreman')
    flat=[]
    for k in GOODS:
        a,c=bal['base'][k]['r'], bal['all'][k]['r']
        if a and c and abs(c-a)/max(a,1e-6)>0.04: flat.append(f'{k}:{a:.3f}→{c:.3f}')
    ok(not flat, f'all three on Speed keep made/need within 4% ({flat})')
    paper=[]
    for k in GOODS:
        if k=='paper': continue
        if abs(bal['just'][k]['m']-bal['base'][k]['m'])>max(1e-6, abs(bal['base'][k]['m'])*1e-6): paper.append('made '+k)
        if bal['just'][k]['r'] and bal['base'][k]['r'] and abs(bal['just'][k]['r']-bal['base'][k]['r'])/bal['base'][k]['r']>0.005: paper.append('ratio '+k)
    pr=bal['just']['paper']['r'] and bal['base']['paper']['r'] and abs(bal['just']['paper']['r']-bal['base']['paper']['r'])/bal['base']['paper']['r']
    ok(not paper and pr is not None and pr<0.02 and abs(bal['lab1']/bal['lab0']-1.03)<1e-9 and abs(bal['saw1']-bal['saw0'])<1e-6, f'Plant Manager is +3% at the lab and does not move the phase columns ({paper}, paper {pr})')
    phase=E(pg, 'Object.fromEntries(BUILDINGS.map(b=>[b.id,BTIER[b.id]||0]))')
    down=[]
    for bid,fv in bal['fth'].items():
        if phase.get(bid)==3 and fv+0.02<bal['f0'].get(bid,0): down.append(f'{bid}:{bal["f0"][bid]:.2f}→{fv:.2f}')
    for bid,fv in bal['fsp'].items():
        if phase.get(bid) in (2,3) and fv+0.02<bal['f0'].get(bid,0): down.append(f'speed {bid}:{bal["f0"][bid]:.2f}→{fv:.2f}')
    ok(not down, f'a steady run: Thrift on Phase 2 and Speed on Phase 1 do not leave the next phase less fed ({down})')
    # ---- replant keeps focus and the Plant Manager, and the next focus change is free ----
    r=E(pg, r'''()=>{S.coins=1e15; S.totalEarned=Math.max(S.totalEarned,1e12); S.runCS=50; coinRate=1e6; if(S.run){S.run.inc=0;S.run.incE=0;} M=computeMods();
      const w=staffState().team.find(x=>x.name==="Ada Berg"); w.fm=1; w.ff="thrift"; w.ffn=2; w.skill=8; w.pm=0;
      const p=staffState().team.find(x=>x.name==="Eda Kaya"); p.pm=1; p.fm=0; p.skill=10;
      const before=fmFocusCost();
      doPrestige();
      const a=staffState().team.find(x=>x.name==="Ada Berg");
      const q=staffState().team.find(x=>x.name==="Eda Kaya");
      const kept={fm:a&&a.fm, ff:a&&a.ff, ffn:a&&a.ffn};
      const coins=S.coins; const again=a&&fmSetFocus(a.id,"safety");
      return {fm:kept.fm, ff:kept.ff, ffn:kept.ffn, pm:q&&q.pm, saw:S.buildings.sawmill.lvl, aura:a&&fmIn("sawmill"), pres:S.prestiges,
        logs:canSell("logs"), open:fmOpen(), free:again&&a.ff==="safety"&&coins===S.coins, before, lab:pmAura("lab")};}''')
    ok(r['fm']==1 and r['ff']=='thrift' and r['ffn']==0 and r['pm']==1 and r['saw']==0 and abs(r['aura']-1)<1e-12 and r['pres']>=1 and r['logs'] is False and r['open'] is True and r['free'] is True and abs(r['lab']-1.03)<1e-12, f"Replant keeps the focus and the Plant Manager, clears the buildings, and the next focus change is free ({r})")
    # confirm copy
    txt=E(pg, r'''()=>{S.totalEarned=1e15; rpConfirm(); const t=(document.querySelector(".modal-bg")||document.body).innerText; document.querySelectorAll(".modal-bg").forEach(e=>e.remove()); return t;}''')
    ok(txt and 'Plant Manager' in txt and 'focus' in txt and 'foremen' in txt.lower(), 'the Replant confirm says the team, the foremen and the Plant Manager stay')
    # ---- offline: Speed pays about +10%. Thrift uses fewer logs and the same coins. No logs sold. ----
    r=E(pg, r'''()=>{for(const w of staffState().team){w.fm=0;w.pm=0;w.ff="speed";}
      for(const b of BUILDINGS) S.buildings[b.id].lvl=0;
      for(const c of COLLECTORS) S.collectors[c.id]=0;
      S.buildings.sawmill.lvl=12; S.buildings.sawmill.on=true; S.autosell.planks=true; S.forest.m=0; S.runCS=1; M=computeMods();
      function run(focus){S.coins=0; S.res.logs=1e8; S.res.planks=0; const w=staffState().team.find(x=>x.name==="Ada Berg");
        w.fm=focus?1:0; w.ff=focus||"speed"; w.skill=10; w.pm=0; M=computeMods();
        const logs=S.res.logs; for(let i=0;i<20;i++) tick(1,true); return {coins:S.coins, used:logs-S.res.logs};}
      const none=run(null), speed=run("speed"), thrift=run("thrift"), safety=run("safety");
      return {none, speed, thrift, safety, logs:canSell("logs")};}''')
    ok(r['logs'] is False and r['speed']['coins']>r['none']['coins']*1.08 and r['speed']['coins']<r['none']['coins']*1.12, f"Speed earns about +10% ({r['none']['coins']:.4g} → {r['speed']['coins']:.4g})")
    ok(abs(r['thrift']['coins']-r['none']['coins'])/max(r['none']['coins'],1)<0.02 and r['thrift']['used']<r['none']['used']*0.93 and r['thrift']['used']>r['none']['used']*0.87, f"Thrift sells the same planks from about 10% fewer logs ({r['none']['used']:.4g} → {r['thrift']['used']:.4g} logs, coins {r['thrift']['coins']:.4g})")
    ok(abs(r['safety']['coins']-r['none']['coins'])/max(r['none']['coins'],1)<0.02 and abs(r['safety']['used']-r['none']['used'])/max(r['none']['used'],1)<0.02, f"Safety does not change output ({r['safety']['coins']:.4g}, logs {r['safety']['used']:.4g})")
    # ---- world: yellow hat on the column, white hat on the lane, cached tags ----
    r=E(pg, r'''()=>{gfxSet("high"); S.coins=1e15; S.runCS=1;
      S.buildings.sawmill.lvl=30; S.buildings.chipper.lvl=10; S.buildings.carpentry.lvl=12;
      const ada=staffState().team.find(x=>x.name==="Ada Berg"); ada.fm=1; ada.ff="speed"; ada.skill=10; ada.pm=0; ada.energy=100; ada.brk=false;
      const eda=staffState().team.find(x=>x.name==="Eda Kaya"); eda.pm=1; eda.fm=0; eda.skill=10; eda.energy=100; eda.brk=false;
      for(const w of staffState().team){if(w!==ada&&w!==eda&&!w.founding) w.fm=0;}
      SW.sig=""; swSync(); for(let i=0;i<6;i++) swUpdate(0.4);
      const fa=SW.list.find(x=>x.w&&x.w.name==="Ada Berg");
      const pa=SW.list.find(x=>x.w&&x.w.name==="Eda Kaya");
      const nearCol=fmSpots(1).some(p=>fa&&Math.hypot(fa.i-p[0], fa.j-p[1])<1.2);
      const spots=pmSpots();
      const nearPm=spots.some(p=>pa&&Math.hypot(pa.i-p[0], pa.j-p[1])<1.2);
      function inside(i,j){for(const id in LOTS){const L=LOTS[id]; if(!L||L.ci==null) continue; const B=lotBox(L);
        if(i>B.i0&&i<B.i1&&j>B.j0&&j<B.j1) return id;} return "";}
      gfxSet("low"); const lowF=swLook(ada).hatc, lowP=swLook(eda).hatc;
      gfxSet("high"); const hiF=swLook(ada).hatc, hiP=swLook(eda).hatc;
      const cam=scene.cam; const p=P(pa.i,pa.j,0); cam.fly=null; cam.x=cam.tx=p[0]; cam.y=cam.ty=p[1]; cam.z=cam.tz=Math.min(cam.maxZ, Math.max(cam.fitZ*2.4, 1.4));
      FM.drawn=0; for(let i=0;i<6;i++) stepScene(1/30); const drawn=FM.drawn;
      let calls=0; const raw=pillRaw; pillRaw=function(){calls++; return raw.apply(this,arguments);};
      for(let i=0;i<4;i++) stepScene(1/30); calls=0; FM.drawn=0;
      for(let i=0;i<12;i++) stepScene(1/30); const redraws=calls, tags=FM.drawn; pillRaw=raw;
      gfxSet("low"); FM.drawn=0; for(let i=0;i<6;i++) stepScene(1/30); const low=FM.drawn; gfxSet("high");
      return {nearCol, nearPm, lot:pa?inside(pa.i,pa.j):"?", lowF, hiF, lowP, hiP, drawn, redraws, tags, low};}''')
    ok(r['nearCol'] and r['nearPm'] and not r['lot'], f"the foreman is on the column and the Plant Manager is on the lane, off the lots ({r['lot']})")
    ok(r['hiF']=='#f2d21a' and r['lowF']!='#f2d21a' and r['hiP']=='#ffffff' and r['lowP']!='#ffffff', f"High uses a yellow foreman hat and a white Plant Manager hat; Low keeps the ordinary colours ({r['hiF']}, {r['hiP']}, {r['lowF']}, {r['lowP']})")
    ok(r['drawn']>0 and r['redraws']==0 and r['tags']>0 and r['low']==0, f"name tags are cached pills, and Low draws none ({r['redraws']} redraws, {r['tags']} tags, low {r['low']})")
    r=E(pg, r'''()=>{const med=a=>{const b=a.slice().sort((x,y)=>x-y);return b[b.length>>1];};
      const real=fmTagsDraw; let hide=false;
      window.fmTagsDraw=fmTagsDraw=function(){if(!hide) return real.apply(this,arguments);};
      try{gfxSet("high"); for(let k=0;k<30;k++) stepScene(1/30);
        const diffs=[], bases=[];
        for(let p=0;p<7;p++){const order=p%2?[false,true]:[true,false]; const got={};
          for(const h of order){hide=h; const a=[];
            for(let i=0;i<8;i++){const t0=performance.now(); stepScene(1/30); const ms=performance.now()-t0; if(i>=2) a.push(ms);}
            got[h?'z':'d']=med(a);}
          diffs.push(got.d-got.z); bases.push(got.z);}
        const z=med(bases); return [z, z+med(diffs)];
      }finally{hide=false; window.fmTagsDraw=fmTagsDraw=real;}}''')
    ok(r[1]<=r[0]*1.2+1.0, f'flat frame cost: {r[0]:.2f} ms without the tags → {r[1]:.2f} ms with them')
    # ---- saves ----
    pg.close()
    for ver_s, lvl in (('2.62',20),('2.61',16),('2.59',12),('2.55',8),('2.39',6),('2.24',2)):
        raw=json.dumps(json.dumps({'version':ver_s,'coins':22000,'legacy':0,'upgrades':{'sharp':1},'buildings':{'sawmill':{'lvl':lvl,'on':True}},'res':{'logs':30,'planks':8}}))
        pg=page(init='localStorage.setItem("timberTycoon_save_v1",'+raw+');')
        r=E(pg, r'''()=>{let s=0;for(let k=0;k<4;k++){S.forest.m=1e6;tick(1,false);s+=S.coins;}return {v:S.version,saw:S.buildings.sawmill.lvl,logs:canSell("logs"),fm:fmCount(),pm:!!pmOf(),ok:isFinite(S.coins)&&s>0};}''')
        ok(r['ok'] and ver(r['v'])>=(2,63) and r['saw']==lvl and r['logs'] is False and r['fm']==0 and r['pm'] is False, f"{ver_s} save loads (saw {r['saw']})")
        pg.close()
    fore=json.dumps(json.dumps({'version':'2.59','coins':500000,'buildings':{'sawmill':{'lvl':30,'on':True}},
        'staff':{'team':[{'id':'w9','name':'Old Lead','role':'mill','skill':10,'fm':1,'rarity':'R','traits':['steady'],'energy':100}],'seq':3}}))
    pg=page(init='localStorage.setItem("timberTycoon_save_v1",'+fore+');')
    r=E(pg, r'''()=>{const w=fmOf(1); return {name:w&&w.name, ff:w&&fmFocus(w), aura:fmAura("sawmill"), inn:fmIn("sawmill"), safe:fmSafe("kiln"), pm:!!pmOf(), logs:canSell("logs")};}''')
    ok(r['name']=='Old Lead' and r['ff']=='speed' and abs(r['aura']-1.1)<1e-12 and abs(r['inn']-1)<1e-12 and abs(r['safe']-1)<1e-12 and r['pm'] is False and r['logs'] is False, f"a v2.59 foreman loads as Speed with the same aura ({r})")
    pg.close()
    dmg=json.dumps(json.dumps({'version':'2.62','coins':9000,'buildings':{'sawmill':{'lvl':'x','on':True}},'res':{'logs':-3,'planks':'no'},
        'staff':{'team':[
            {'id':'w1','name':'Bad','role':'mill','skill':1,'fm':'boss','ff':'nope','pm':1},
            {'id':'w2','name':'Kept','role':'mill','skill':8,'fm':1,'ff':'thrift','traits':['steady']},
            {'id':'w3','name':'Extra','role':'engineer','skill':9,'fm':1,'ff':'safety'},
            {'id':'w4','name':'Boss','role':'mill','skill':10,'fm':2,'founding':True,'pm':1},
            {'id':'w5','name':'Both','role':'driver','skill':10,'fm':3,'pm':1,'ff':'speed'},
            {'id':'w6','name':'Plant','role':'dock','skill':10,'pm':1},
            {'id':'w7','name':'Second','role':'dock','skill':10,'pm':1},
            {'id':'w8','name':'Young','role':'mill','skill':9,'pm':1}],
            'candidates':'no','seq':'x'}}))
    pg=page(init='localStorage.setItem("timberTycoon_save_v1",'+dmg+');')
    r=E(pg, r'''()=>{const t=staffState().team; const rows=t.map(w=>[w.name,w.fm||0,w.ff,w.pm?1:0]);
      let s=0; for(let k=0;k<3;k++){S.forest.m=1e6;tick(1,false);s+=S.coins;}
      const kept=t.find(w=>w.name==="Kept");
      return {rows, saw:S.buildings.sawmill.lvl, logs:canSell("logs"), ok:isFinite(S.coins)&&s>0, aura:fmAura("sawmill"), inn:kept?fmIn("sawmill"):0, n:t.filter(w=>w.pm).length, who:pmOf()&&pmOf().name};}''')
    ok(r['ok'] and r['logs'] is False and r['saw']==0 and r['inn']<1 and abs(r['aura']-1)<1e-12 and r['n']==1 and r['who']=='Plant', f"a damaged save keeps one Thrift foreman and one Plant Manager ({r['rows']})")
    ok(not any(x[0]=='Extra' and x[1]==1 for x in r['rows']) and not any(x[0] in ('Boss','Both','Bad','Young','Second') and x[3]==1 for x in r['rows']), f"duplicates, a founding manager and a low skill are cleared ({r['rows']})")
    pg.close()
    # ---- early game vs v2.62 ----
    pg=page(); e_new=E(pg, EARLY); pg.close()
    pg=page(url=OLD); e_old=E(pg, EARLY); pg.close()
    ok(e_new[5] is False and e_old[5] is False and e_new[1:7]==e_old[1:7] and near(e_new[0], e_old[0], 1e-6), f"opening script matches v2.62 ({e_new[0]:.4f} vs {e_old[0]:.4f}, saw {e_new[1]})")
    # ---- desktop mouse ----
    pg=page(); E(pg, QUIET)
    E(pg, r'''()=>{S.coins=1e12; S.buildings.sawmill.lvl=30; S.buildings.chipper.lvl=8; S.buildings.carpentry.lvl=12; S.buildings.pellet.lvl=8; S.buildings.lab.lvl=4;
      '''+HIRE+r'''({skill:10,name:"Ada Berg",role:"mill"});
      '''+HIRE+r'''({skill:10,name:"Bora Lind",role:"driver"});
      '''+HIRE+r'''({skill:10,name:"Cem Yilmaz",role:"engineer"});
      '''+HIRE+r'''({skill:10,name:"Eda Kaya",role:"dock"});
      M=computeMods(); TT.render();}''')
    paint(pg, 2)
    pg.locator('#bbStaff').click(); paint(pg, 2)
    ok(E(pg,'TT.curSheet')=='staff', 'desktop click opens the staff sheet')
    pg.locator('[data-fmp]').first.click(); paint(pg, 1)
    pg.locator('[data-fmg][data-ph="1"]').click(); paint(pg, 2)
    ok(E(pg,'fmOf(1)&&fmFocus(fmOf(1))')=='speed', 'desktop click promotes a Speed foreman')
    pg.locator('[data-fff]').click(); paint(pg, 1)
    pg.locator('[data-ff="thrift"]').click(); paint(pg, 2)
    ok(E(pg,'fmOf(1)&&fmOf(1).ff')=='thrift' and E(pg,'fmOf(1).ffn')==1, 'desktop click sets Thrift, and the first change is free')
    txt=E(pg, r'''()=>{openSheet("bld","sawmill"); TT.render(); return document.getElementById("bpFm")&&document.getElementById("bpFm").innerText;}''')
    ok(txt and 'Ada Berg' in txt and 'Thrift' in txt, f'building sheet names the focus ({txt})')
    flow=E(pg, r'''()=>{closeSheet(); toggleFlow(true); TT.render(); const e=document.querySelector("#flowLegend .fm-flow"); return e?e.innerText:"";}''')
    ok(flow and 'Ada' in flow and 'input' in flow, f'Supply Flow names the focus ({flow})')
    E(pg, r'''()=>{toggleFlow(false);
      const names=["Bora Lind","Cem Yilmaz"]; let i=0;
      for(const w of staffState().team){if(names.indexOf(w.name)>=0){w.fm=i+2; i++;}}
      S.buildings.plymill.lvl=2; fmPromote(staffState().team.find(w=>w.name==="Cem Yilmaz").id,3);
      const b=staffState().team.find(w=>w.name==="Bora Lind"); if(b.fm!==2){b.fm=2;}
      M=computeMods(); openSheet("staff"); TT.render();}''')
    paint(pg, 2)
    # phase 3 promote may have failed if carpentry is phase 2 and plymill is phase 2. Set phases directly.
    E(pg, r'''()=>{const b=staffState().team.find(w=>w.name==="Bora Lind"); b.fm=2; b.ff="speed";
      const c=staffState().team.find(w=>w.name==="Cem Yilmaz"); c.fm=3; c.ff="speed"; c.pm=0;
      const a=fmOf(1); a.ff="thrift";
      M=computeMods(); staffSig=""; TT.render();}''')
    paint(pg, 1)
    ok(E(pg,'pmGate()') is True, 'three foremen open the Plant Manager button')
    pg.locator('[data-pmp]').click(); paint(pg, 1)
    box=E(pg, r'''()=>{const el=document.getElementById("pmGo"); if(!el) return null; const r=el.getBoundingClientRect(); const bar=document.getElementById("bottombar").getBoundingClientRect();
      return {h:r.height, top:r.top, bottom:r.bottom, bar:bar.top, vh:innerHeight, w:r.width};}''')
    ok(box and box['h']>=44 and box['w']>=44 and box['top']>=0 and box['bottom']<=box['vh']+1, f'the Plant Manager button is a full touch target on screen ({box})')
    pg.locator('#pmGo').click(); paint(pg, 2)
    ok(E(pg,'pmOf()&&pmOf().name')=='Eda Kaya', 'desktop click promotes the Plant Manager')
    lab=E(pg, r'''()=>{openSheet("bld","lab"); TT.render(); return document.getElementById("bpFm")&&document.getElementById("bpFm").innerText;}''')
    ok(lab and 'Eda' in lab and 'Plant' in lab, f'the lab sheet names the Plant Manager ({lab})')
    # shots
    E(pg, r'''()=>{closeSheet(); S.coins=1e15; for(const id of ["sawmill","chipper","kiln","peeler","beamsaw","carpentry","pellet","paper","furniture","glulam"]) if(S.buildings[id]) S.buildings[id].lvl=Math.max(18,S.buildings[id].lvl);
      S.premium.lvl=1; if(S.buildings.lab) S.buildings.lab.lvl=8; S.collectors.lumberjack=12;
      const a=fmOf(1), p=pmOf(); if(a){a.energy=100;a.brk=false;} if(p){p.energy=100;p.brk=false;p.fm=0;}
      SW.sig=""; swSync(); for(let i=0;i<8;i++) swUpdate(0.35);
      gfxSet("high"); TT.setClock&&TT.setClock(10*60); S.wx.w="clear"; TT.render();}''')
    paint(pg, 3); shot_clean(pg)
    E(pg, r'''()=>{fitCamera(true); TT.render();}''')
    paint(pg, 2); shot_clean(pg)
    pg.screenshot(path=shot_path('desktop.png'))
    E(pg, r'''()=>{const p=pmOf()&&SW.list.find(x=>x.w&&x.w.pm); const c=scene.cam; const q=P(p?p.i:18, p?p.j:10, 0);
      c.fly=null; c.x=c.tx=q[0]; c.y=c.ty=q[1]-20; c.z=c.tz=Math.min(c.maxZ, Math.max(c.fitZ*2.6, 1.5)); TT.render();}''')
    paint(pg, 3); shot_clean(pg)
    pg.screenshot(path=shot_path('plant-manager.png'))
    E(pg, r'''()=>{openSheet("staff"); TT.render(); const b=document.querySelector("[data-fff]"); if(b) b.scrollIntoView({block:"center"}); }''')
    paint(pg, 2); shot_clean(pg)
    pg.screenshot(path=shot_path('focus.png'))
    ok(os.path.getsize(shot_path('desktop.png'))>8000 and os.path.getsize(shot_path('plant-manager.png'))>8000 and os.path.getsize(shot_path('focus.png'))>8000, 'desktop, plant manager and focus shots were written')
    pg.close()
    # ---- phones ----
    for dev in ('iPhone 13','Pixel 7'):
        pg=page(dev); E(pg, QUIET)
        E(pg, r'''()=>{S.coins=1e12; S.buildings.sawmill.lvl=30; S.buildings.carpentry.lvl=12; S.buildings.atelier.lvl=4; S.premium.lvl=1; S.buildings.lab.lvl=4;
          for(const b of BUILDINGS){if(!S.buildings[b.id].lvl) S.buildings[b.id].lvl=1;}
          const a='''+HIRE+r'''({skill:10,name:"Pia Schulz",role:"driver"}); fmPromote(a,1);
          const b='''+HIRE+r'''({skill:10,name:"Bora Lind",role:"mill"}); staffState().team.find(w=>w.id===b).fm=2;
          const c='''+HIRE+r'''({skill:10,name:"Cem Yilmaz",role:"engineer"}); staffState().team.find(w=>w.id===c).fm=3;
          '''+HIRE+r'''({skill:10,name:"Eda Kaya",role:"dock"});
          M=computeMods(); gfxSet("high"); fitCamera(true); TT.render();}''')
        paint(pg, 2)
        calm=E(pg, r'''()=>{SW.sig=""; swSync(); for(let i=0;i<4;i++){swUpdate(0.3); stepScene(1/30);} FM.drawn=0; stepScene(1/30); return {dc:dcOn(), drawn:FM.drawn};}''')
        ok(calm['dc'] is True and calm['drawn']==0, f'{dev}: name tags hide at the fit zoom ({calm})')
        tap(pg, '#bbMore'); paint(pg, 2)
        if E(pg,'TT.curSheet')!='more':
            tap(pg, '#bbMore'); paint(pg, 2)
        ok(E(pg,'TT.curSheet')=='more', f'{dev}: touch opens More')
        E(pg, "if(TT.setSheetState)TT.setSheetState('full')"); paint(pg, 1)
        tap(pg, '#moreGrid [data-s="staff"]'); paint(pg, 2)
        if E(pg,'TT.curSheet')!='staff':
            tap(pg, '#moreGrid [data-s="staff"]'); paint(pg, 2)
        ok(E(pg,'TT.curSheet')=='staff', f'{dev}: touch opens Staff')
        E(pg, r'''()=>{if(TT.setSheetState)TT.setSheetState("full"); const b=document.querySelector("[data-fff]"); if(b) b.scrollIntoView({block:"center"});}''')
        paint(pg, 1)
        geo=E(pg, r'''()=>{const el=document.querySelector("[data-fff]"); const r=el.getBoundingClientRect(); const bar=document.getElementById("bottombar").getBoundingClientRect(); const body=document.getElementById("shBody").getBoundingClientRect();
          return {h:r.height, top:r.top, bottom:r.bottom, bar:bar.top, bodyTop:body.top, bodyBot:body.bottom, vh:innerHeight};}''')
        ok(geo and geo['h']>=44 and geo['bottom']<=geo['bar']+1 and geo['top']>=0, f'{dev}: the Focus control sits above the bottom bar ({geo})')
        tap(pg, '[data-fff]'); paint(pg, 2)
        row=E(pg, r'''()=>{const el=document.querySelector('[data-ff="thrift"]'); if(!el) return null; el.scrollIntoView({block:"center"}); const r=el.getBoundingClientRect();
          return {h:r.height, w:r.width, top:r.top, bottom:r.bottom, vh:innerHeight, dis:el.disabled};}''')
        ok(row and row['h']>=44 and row['w']>=44 and not row['dis'] and row['top']>=0 and row['bottom']<=row['vh']+1, f'{dev}: Thrift is a full row on the focus sheet ({row})')
        if dev=='iPhone 13':
            pg.evaluate(r'''()=>{const s=document.querySelector(".assign-sheet"); if(!s) return null; return Promise.all(s.getAnimations().map(a=>a.finished));}''')
            fc=E(pg, r'''()=>{const el=document.getElementById("asClose"); if(!el) return null; const r=el.getBoundingClientRect(); const bar=document.getElementById("bottombar").getBoundingClientRect();
              return {top:r.top, bottom:r.bottom, bar:bar.top, vh:innerHeight};}''')
            ok(fc and fc['bottom']<=fc['bar'] and fc['bottom']<=fc['vh'], f'{dev}: focus Cancel sits above the toolbar and inside the viewport ({fc})')
        tap(pg, '[data-ff="thrift"]'); paint(pg, 2)
        ok(E(pg,'fmOf(1)&&fmOf(1).ff')=='thrift', f'{dev}: touch sets Thrift')
        E(pg, r'''()=>{if(TT.setSheetState)TT.setSheetState("full"); const b=document.querySelector("[data-pmp]"); if(b) b.scrollIntoView({block:"center"});}''')
        paint(pg, 1)
        tap(pg, '[data-pmp]'); paint(pg, 2)
        if dev=='iPhone 13':
            pg.evaluate(r'''()=>{const s=document.querySelector(".assign-sheet"); if(!s) return null; return Promise.all(s.getAnimations().map(a=>a.finished));}''')
            box=E(pg, r'''()=>{const go=document.getElementById("pmGo"), cl=document.getElementById("asClose"); if(!go||!cl) return null;
              const g=go.getBoundingClientRect(), c=cl.getBoundingClientRect(), bar=document.getElementById("bottombar").getBoundingClientRect();
              return {pmTop:g.top, pmBottom:g.bottom, cancelTop:c.top, cancelBottom:c.bottom, bar:bar.top, vh:innerHeight};}''')
            ok(box and box['pmBottom']<=box['bar'] and box['cancelBottom']<=box['bar'] and box['pmBottom']<=box['vh'] and box['cancelBottom']<=box['vh'],
               f'{dev}: Promote and Cancel sit above the toolbar and inside the viewport ({box})')
        tap(pg, '#pmGo'); paint(pg, 2)
        ok(E(pg,'pmOf()&&pmOf().name')=='Eda Kaya', f'{dev}: touch promotes the Plant Manager')
        if dev=='iPhone 13':
            E(pg, 'closeSheet(); fitCamera(true); TT.render();')
            paint(pg, 3); shot_clean(pg)
            pg.screenshot(path=shot_path('mobile.png'))
            ok(os.path.getsize(shot_path('mobile.png'))>8000, 'mobile shot was written')
        pg.close()
    ok(not errs, 'no console errors: '+'; '.join(errs[:6]))
    ok(not missing, 'no missing files: '+'; '.join(missing[:4]))
    b.close()

sys.exit(1 if FAILS else 0)
