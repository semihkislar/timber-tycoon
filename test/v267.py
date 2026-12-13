# v2.67: price audit. After 1, 3 and 6 Replants, coin prices and rewards still follow
# forest value. The Loading Dock benefit line does not print +0/s once forest value
# is above ×1. A first run keeps the old line. Older saves load. Desktop click and
# iPhone 13 / Pixel 7 touch open Shipping.
from playwright.sync_api import sync_playwright
import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ['TT_NEW']='1'
from _server import URL, BASE, ROOT, ver
from _pace import ready, paint, touch_at
from shots import shot_path
FAILS=[]
def ok(c, msg):
    print(('PASS ' if c else 'FAIL ')+msg, flush=True)
    if not c: FAILS.append(msg)
def E(pg, js):
    js=js.strip()
    if js.startswith('()=>') or js.startswith('() =>'): js='('+js+')()'
    return pg.evaluate(js)
def near(a, b, rel=1e-6, abs_=1e-6):
    return abs(a-b)<=abs_+rel*max(abs(a), abs(b), 1)
OLD=BASE+'releases/v2.66/index.html'
CLEAR='if(!sessionStorage.getItem("_c")){sessionStorage.setItem("_c","1");try{localStorage.clear()}catch(e){}}'
SEED='(()=>{let s=26701;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};})();'
QUIET=r'''()=>{S.events=[];S.nextEvent=1e15;S.fires={};S.fireCool=1e15;if(S.orders){S.orders.next=1e15;S.orders.chNext=1e15;S.orders.offers=[];S.orders.acts=[];}if(S.mish)S.mish.next=1e15;S.prefs.autoFocus=false;if(S.ob)S.ob.st="skip";if(S.wx){S.wx.w="clear";S.wx.next=1e15;}if(typeof ntClear==="function")ntClear();window.toast=()=>{};window.save=()=>{};window.sfx=()=>{};window.confettiBurst=()=>{};document.querySelectorAll(".toast,.confetti,.modal-bg").forEach(e=>e.remove());}'''
CATALOG=r'''()=>{
  window.toast=()=>{}; window.save=()=>{}; window.sfx=()=>{}; window.confettiBurst=()=>{};
  coinRate=0; if(S.run){S.run.inc=0;S.run.incE=0;}
  S.plock={}; if(S.yard){S.yard.pl=-1;S.yard.price=0;}
  M=computeMods();
  const o={};
  const put=(k,v)=>{if(typeof v==="number"&&isFinite(v)) o[k]=v;};
  for(const b of BUILDINGS) put("bld:"+b.id, bulkCost(b.cost,b.scale,0,1));
  for(const c of COLLECTORS) put("col:"+c.id, colCost(c.id,0,1));
  for(const p of PLANTERS) put("plant:"+p.id, plCost(p.id,1));
  for(const u of UPGRADES) put("up:"+u.id, upCost(u,1));
  if(TREES[1]) put("tree:oak", treeCost(TREES[1]));
  for(const b of BUILDINGS) if(typeof wsHas==="function"&&wsHas(b.id)) put("ws:"+b.id, wsCost(b.id,0,1));
  for(const b of BUILDINGS) if(b.out&&Object.keys(b.out).length) put("sto:"+b.id, b.cost*5*cs());
  put("prem:0", (typeof PREM_UNLOCK==="number"?PREM_UNLOCK:0)*cs());
  put("yard:0", yardPrice(0));
  put("logi:0", logiCost(0));
  if(typeof BELT_LINKS!=="undefined") for(const L of BELT_LINKS) put("belt:"+L.src, beltCost(L.src,0));
  put("drone:0", cdCost(0));
  put("ins:0", insCost(0));
  put("fire:0", stationAsk(0));
  put("power:0", pwAsk(0));
  put("by:0", byAsk(0));
  put("harbor:0", keptCoin(HARBOR_COST, HB_SEC[0]));
  for(const c of CITIES) put("route:"+c.id, routeCost(c));
  for(const k of ["dock","fork","fspd","crane"]) put("ship:"+k, shCost(k));
  for(const m of MANAGERS){put("mgr:"+m.id, mgrHireCost(m)); put("mgrup:"+m.id, mgrUpCost(m,1).coins);}
  put("fm:1", fmCost(1)); put("fm:2", fmCost(2)); put("fm:3", fmCost(3));
  put("focus:1", fmFocusCost()); put("pm:1", pmCost());
  const w={skill:1,rarity:"C",founding:false};
  put("hire:c", staffHireCostOf(w)); put("train:c", staffTrainCost(w)); put("wage:c", staffWageOf(w));
  put("drill:1", drBase());
  put("golden:1", Math.max(50*cs()+chopPower()*25, (coinRate||0)*75));
  put("firepay:tap", Math.max(150*cs(), (coinRate||0)*30));
  put("storm:1", Math.max(40*cs(), (typeof logRate==="function"?logRate():0)*45));
  put("yardcap:1", logCap());
  put("town:1", townNeed(1));
  put("vessel:1", vesselCap("planks","ship"));
  put("bay:1", shBayCap(false));
  put("reveal:prem", premReveal());
  put("reveal:ord", ORD_OPEN*cs());
  put("reveal:daily", DAILY_OPEN*cs());
  put("reveal:vil", VIL_OPEN*cs());
  put("goal:e5", 1e5*cs());
  put("claim:1", Math.max(20*mishInc(), CL_MIN*cs()));
  o._cs=cs(); o._inc=mishInc(); o._dock=shNextGain("dock");
  o._saw=SAW_LOGS; o._sell=canSell("logs");
  o._rp=rpCost(RNODES[0]); o._seed=SHMAP.soil.cost(0); o._gw=VIL_PERK_COST[0];
  o._plank=price("planks"); o._scrap=yardScrapPrice();
  return o;
}'''
REPLANT=r'''()=>{
  window.toast=()=>{}; window.save=()=>{}; window.sfx=()=>{}; window.confettiBurst=()=>{};
  S.totalEarned=Math.max(S.totalEarned||0, 1e12*Math.max(1,cs()));
  S.lifetimeEarned=Math.max(S.lifetimeEarned||0, S.totalEarned);
  S.coins=1e40;
  const ok=doPrestige();
  S.events=[]; if(S.orders){S.orders.next=1e15;S.orders.offers=[];S.orders.acts=[];}
  if(S.mish) S.mish.next=1e15; if(S.ob) S.ob.st="skip"; if(S.wx) S.wx.next=1e15;
  coinRate=0; if(S.run){S.run.inc=0;S.run.incE=0;}
  let n=0;
  for(let i=0;i<80;i++){let b=false; for(const u of SHOP){if(u.id==="charter") continue; if(buyShop(u.id)){b=true;n++;}} if(!b) break;}
  return {ok:ok!==false, cs:cs(), prestiges:S.prestiges, legacy:S.legacy, shop:n};
}'''
DEALS=r'''()=>{
  window.toast=()=>{}; window.save=()=>{}; window.sfx=()=>{}; window.confettiBurst=()=>{};
  S.coins=1e40; S.totalEarned=Math.max(S.totalEarned||0, 1e18); S.premium.lvl=Math.max(2,S.premium.lvl||0);
  S.research=S.research||{}; for(const id of ["tar","plywood","toys","boats"]) S.research[id]=S.research[id]||1;
  if(S.trade) S.trade.lvl=Math.max(1,S.trade.lvl||0);
  if(S.ob) S.ob.st="skip";
  for(const c of COLLECTORS){try{TT.buyCollector(c.id,6);}catch(e){}}
  for(const b of BUILDINGS){try{TT.buyBuilding(b.id, b.premium||b.tech?4:8);}catch(e){}}
  S.coins=1e40;
  for(const r of RES) if(canSell(r.id)) S.autosell[r.id]=true;
  if(S.forest) S.forest.m=1e7;
  M=computeMods();
  for(let k=0;k<20;k++){if(S.forest) S.forest.m=1e7; if(S.wx) S.wx.next=1e15; tick(1,false);}
  if(S.orders){S.orders.next=1e15;S.orders.offers=[];S.orders.acts=[];S.orders.done=4;}
  M=computeMods();
  const inc=mishInc(), bad=[];
  const note=(kind,id,amt,pay)=>{
    if(!(pay>0)||pay<inc) bad.push(kind+" "+id+" pay "+pay+" < inc "+inc);
    if(!(amt>=20)) bad.push(kind+" "+id+" amt "+amt);
    if(fmt(pay)==="0"||fmt(pay)==="0.00"||fmt(amt)==="0") bad.push(kind+" "+id+" shows 0");
  };
  let nOk=0;
  for(const r of RES){
    if(!canSell(r.id)) continue;
    const pl=ordPlan(r.id,180,.3);
    if(!pl.ok) continue; nOk++;
    note("order", r.id, pl.amt, ordPay(pl.amt,r.id,180,1.5,2.5,.15));
    const sc=scLine(r.id,600); if(sc.ok) note("season", r.id, sc.amt, scLineReward(sc,600));
    const vil=ordPlan(r.id,360,.2); if(vil.ok) note("village", r.id, vil.amt, ordPay(vil.amt,r.id,360,1.1,1.4,.04));
  }
  offerOrder("planks");
  const o=S.orders&&S.orders.offers&&S.orders.offers[0];
  if(o) note("liveOrder", o.item, o.amt, o.reward);
  if(typeof makeDailyOffers==="function") makeDailyOffers(true);
  const d=S.daily&&S.daily.offers&&S.daily.offers[0];
  if(d) note("daily", d.item, d.amt, d.reward);
  if(typeof offerChain==="function") offerChain();
  const ch=S.orders&&S.orders.chain;
  if(ch&&ch.steps){ch.steps.forEach((s,i)=>note("chain", i+":"+s.item, s.amt, s.reward)); if(!(ch.bonus>0)||ch.bonus<inc) bad.push("chain bonus "+ch.bonus);}
  const off=shMakeOffer();
  if(off) note("export", off.res, off.qty, shReward(off));
  return {inc, coin:coinRate, cs:cs(), nOk, live:!!o, daily:!!d, chain:!!ch, exp:!!off, bad:bad.slice(0,12)};
}'''
EARLY=r'''(()=>{if(typeof vilOpen==='function') vilOpen=()=>false;if(typeof mktWaves==='function') mktWaves=()=>false;
  const __t=Date.now();Date.now=()=>__t;let sd=12345;Math.random=()=>{sd=(sd*1103515245+12345)%2147483648;return sd/2147483648;};
  window.toast=()=>{};window.save=()=>{};window.sfx=()=>{};window.confettiBurst=()=>{};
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
LATE=r'''()=>{S.coins=1e16;S.totalEarned=1e16;S.premium.lvl=2;if(S.ob)S.ob.st="skip";
  for(const b of BUILDINGS) if(!b.tech){try{TT.buyBuilding(b.id,8);}catch(e){}}
  TT.buyCollector("lumberjack",40);M=computeMods();
  TT.setClock(10*60);if(S.wx){S.wx.w="clear";S.wx.next=1e15;}
  fitCamera(true);const c=scene.cam;c.fly=null;c.vx=c.vy=0;
  for(let k=0;k<8;k++) stepScene(1/30);
  return S.buildings.sawmill.lvl;}'''
def shot_clean(pg):
    E(pg, QUIET)
    E(pg, r'''()=>{if(typeof checkAch==="function")checkAch(true);for(const k in achFresh) delete achFresh[k];if(typeof ntClear==="function")ntClear();document.querySelectorAll(".toast,.confetti,.modal-bg").forEach(e=>e.remove());const f=document.getElementById("fxLayer");if(f)f.innerHTML="";if(scene.particles)scene.particles.length=0;scene.floats.length=0;}''')
    paint(pg, 2)
def crunch(path):
    from PIL import Image
    im=Image.open(path).convert('RGB')
    for colors in (96,64,48,32):
        q=im.quantize(colors=colors, method=Image.Quantize.MEDIANCUT)
        q.save(path, optimize=True)
        if os.path.getsize(path)<280000: break
    return os.path.getsize(path)
def ratios(base, now):
    cs=now['_cs']; bad=[]
    for k,a in base.items():
        if not isinstance(k,str) or k.startswith('_') or not isinstance(a,(int,float)) or not (a>0): continue
        b=now.get(k)
        if not isinstance(b,(int,float)) or not (b>0):
            bad.append(f'{k} missing ({b})'); continue
        # The golden-log coin line is 50× forest value plus chops. Chops follow the legacy
        # bonus, which is not the same curve as forest value, so the sum is checked on its floor.
        if k=='golden:1': continue
        ratio=(b/a)/cs
        if ratio<0.99: bad.append(f'{k} {a:.4g} -> {b:.4g} ({ratio:.3f}× forest value)')
    return bad
def dock_ok(text, cs):
    if re.search(r'\+0(?:\.0+)?/s', text or ''): return False
    if '0.00' in (text or ''): return False
    m=re.search(r'≈ \+([0-9.]+)([KMBTQ][a-zA-Z]*)?/s', text or '')
    if m and not m.group(2) and float(m.group(1))<1: return False
    if cs>1 and '+0/s' in (text or ''): return False
    return True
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
    sw=open(os.path.join(ROOT,'sw.js'),encoding='utf-8').read()
    ok(ver(re.search(r"timber-tycoon-v([\d.]+)", sw).group(1))>=(2,67), 'service worker cache is 2.67 or newer')
    pg=page(); E(pg, QUIET)
    ok(ver(E(pg,'TT.VERSION'))>=(2,67), f"VERSION is 2.67 or newer ({E(pg,'TT.VERSION')})")
    ok(E(pg,'canSell("logs")') is False and E(pg,'sellAll("logs")')==0, 'logs stay unsellable')
    base=E(pg, CATALOG)
    ok(base['_dock']=='+2% on every sale (≈ +0/s)', f"a first run still shows the old dock line ({base['_dock']})")
    ok(base['_saw']==40 and base['_sell'] is False and base['_seed']==4 and base['_gw']==3, f"40-log sawmill, seeds and goodwill stay put ({base['_saw']}, {base['_seed']}, {base['_gw']})")
    snaps={0:base}; reps=[]; done=0
    for goal in (1,3,6):
        while done<goal:
            reps.append(E(pg, REPLANT))
            done=E(pg,'S.prestiges') or 0
        snap=E(pg, CATALOG); snaps[goal]=snap
        bad=ratios(base, snap)
        ok(not bad and snap['_cs']>1, f"after {goal} Replant{'s' if goal>1 else ''} prices follow forest value ×{snap['_cs']:.1f} ({bad[:4]})")
        ok(dock_ok(snap['_dock'], snap['_cs']), f"after {goal} Replants the dock line is not +0/s ({snap['_dock']})")
        ok(snap['_saw']==40 and snap['_sell'] is False and snap['_rp']==base['_rp'] and snap['_seed']==4 and snap['_gw']==3, f"after {goal} Replants the 40-log sawmill, research, seeds and goodwill stay ({snap['_saw']}, rp {snap['_rp']})")
        ok(snap['golden:1']>=50*snap['_cs'], f"after {goal} Replants a golden log is at least 50× forest value ({snap['golden:1']:.4g})")
        unit=(snap['_plank']/base['_plank'])/snap['_cs']
        ok(unit<0.5, f"a plank's sale price does not follow forest value ({snap['_plank']} vs {base['_plank']})")
    ok(all(r.get('ok') for r in reps) and snaps[6]['_cs']>snaps[1]['_cs']>1, f"six Replants raised forest value ({[round(r.get('cs',0),1) for r in reps]})")
    deals=E(pg, DEALS)
    ok(deals['nOk']>=3 and not deals['bad'] and deals['live'] and deals['coin']>deals['inc']*0.5, f"orders and contracts stay above one second of income ({deals})")
    # the quiet dock line, read from the sheet, before this page's income is the point of the fix
    pg.close()
    pg=page(); E(pg, QUIET)
    one=E(pg, REPLANT)
    quiet=E(pg, r'''()=>{coinRate=0;if(S.run){S.run.inc=0;S.run.incE=0;}S.plock={};openSheet("ship");if(typeof render==="function")render();
      const t=document.getElementById("shD_dock")?document.getElementById("shD_dock").textContent:"";
      return {cs:cs(), t, line:shNextGain("dock"), sheet:TT.curSheet};}''')
    ok(one['ok'] and quiet['cs']>1 and quiet['sheet']=='ship' and dock_ok(quiet['t'], quiet['cs']) and '+0/s' not in quiet['t'], f"Shipping shows a dock line that is not +0/s ({quiet})")
    E(pg, 'closeSheet()')
    pg.locator('#bbShip').click(); paint(pg, 2)
    ok(E(pg,'TT.curSheet')=='ship' and dock_ok(E(pg,'document.getElementById("shD_dock").textContent'), E(pg,'cs()')), 'desktop click opens Shipping and the dock line is not +0/s')
    E(pg, '()=>{closeSheet();('+LATE+')();}')
    shot_clean(pg)
    E(pg, r'''()=>{closeSheet();fitCamera(true);const c=scene.cam;c.fly=null;TT.setClock&&TT.setClock(10*60);}''')
    paint(pg, 6); shot_clean(pg)
    pg.screenshot(path=shot_path('desktop.png')); n_d=crunch(shot_path('desktop.png'))
    ok(n_d>8000 and n_d<400000, f'desktop shot is a small png ({n_d} bytes)')
    pg.close()
    # opening script matches v2.66
    pg=page(); e_new=E(pg, EARLY); pg.close()
    pg=page(url=OLD); e_old=E(pg, EARLY); pg.close()
    ok(e_new[5] is False and e_old[5] is False and e_new[1:]==e_old[1:] and near(e_new[0], e_old[0], 1e-6), f"opening script matches v2.66 ({e_new[0]:.4f} vs {e_old[0]:.4f})")
    for ver_s, saw in (('2.66', 9), ('2.65.2', 7), ('2.63', 5), ('2.24', 3)):
        raw=json.dumps(json.dumps({'version':ver_s,'coins':42000,'buildings':{'sawmill':{'lvl':saw,'on':True}},'res':{'logs':12,'planks':3}}))
        pg=page(init='localStorage.setItem("timberTycoon_save_v1",'+raw+');')
        r=E(pg, r'''()=>{let s=0;for(let k=0;k<3;k++){S.forest.m=1e6;tick(1,false);s+=S.coins;}
          return {v:S.version,saw:S.buildings.sawmill.lvl,logs:canSell("logs"),ok:isFinite(S.coins)&&s>0&&isFinite(price("planks"))};}''')
        ok(r['ok'] and ver(r['v'])>=(2,67) and r['saw']==saw and r['logs'] is False, f"{ver_s} save loads ({r})")
        pg.close()
    for dev in ('iPhone 13','Pixel 7'):
        pg=page(dev); E(pg, QUIET); E(pg, REPLANT)
        tap(pg, '#bbMore'); paint(pg, 2)
        if E(pg,'TT.curSheet')!='more':
            tap(pg, '#bbMore'); paint(pg, 2)
        ok(E(pg,'TT.curSheet')=='more', f"{dev}: touch opens More")
        box=pg.locator('#moreGrid [data-s="ship"]').bounding_box()
        ok(box and box['height']>=44, f"{dev}: Shipping is a 44px target ({box})")
        tap(pg, '#moreGrid [data-s="ship"]'); paint(pg, 2)
        if E(pg,'TT.curSheet')!='ship':
            tap(pg, '#moreGrid [data-s="ship"]'); paint(pg, 2)
        line=E(pg, r'''()=>{const t=document.getElementById("shD_dock");return {sheet:TT.curSheet, cs:cs(), t:t?t.textContent:""};}''')
        ok(line['sheet']=='ship' and line['cs']>1 and dock_ok(line['t'], line['cs']), f"{dev}: touch opens Shipping and the dock line is not +0/s ({line})")
        if dev=='iPhone 13':
            E(pg, '()=>{closeSheet();('+LATE+')();}')
            E(pg, r'''()=>{closeSheet();fitCamera(true);const c=scene.cam;c.fly=null;TT.setClock&&TT.setClock(10*60);}''')
            paint(pg, 6); shot_clean(pg)
            pg.screenshot(path=shot_path('mobile.png')); n_m=crunch(shot_path('mobile.png'))
            ok(n_m>8000 and n_m<400000, f'mobile shot is a small png ({n_m} bytes)')
        pg.close()
    ok(not errs, f"no console errors ({errs[:4]})")
    ok(not missing, f"no missing files ({missing[:3]})")
    b.close()
print(f"\n{'ALL PASS' if not FAILS else str(len(FAILS))+' FAIL'}")
sys.exit(1 if FAILS else 0)
