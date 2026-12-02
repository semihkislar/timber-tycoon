# v2.61: forest-value audit. Floors that were still a fixed count now follow cs().
# At ×1 they match v2.60, including a high income. At ×50 and ×675 they scale.
# Old saves load. Desktop click and iPhone 13 / Pixel 7 touch. No console errors.
from playwright.sync_api import sync_playwright
import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _server import URL, BASE, ROOT, ver
from _pace import ready, paint, touch_at
from shots import shot_path
FAILS=[]
def ok(c, msg):
    print(('PASS ' if c else 'FAIL ')+msg, flush=True)
    if not c: FAILS.append(msg)
def E(pg, js, arg=None):
    return pg.evaluate(js) if arg is None else pg.evaluate(js, arg)
def near(a, b, rel=1e-6, abs_=1e-6):
    return abs(a-b)<=abs_+rel*max(abs(a), abs(b), 1)
OLD=BASE+'releases/v2.60/index.html'
CLEAR='if(!sessionStorage.getItem("_c")){sessionStorage.setItem("_c","1");try{localStorage.clear()}catch(e){}}'
SEED='(()=>{let s=261;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};})();'
QUIET=r'''()=>{S.events=[];S.nextEvent=1e15;S.fires={};S.fireCool=1e15;if(S.orders){S.orders.next=1e15;S.orders.offers=[];S.orders.acts=[];}if(S.mish)S.mish.next=1e15;S.prefs.autoFocus=false;if(S.ob)S.ob.st="skip";if(S.wx){S.wx.w="clear";S.wx.next=1e15;}if(typeof ntClear==="function")ntClear();window.toast=()=>{};window.save=()=>{};window.sfx=()=>{};document.querySelectorAll(".toast,.modal-bg").forEach(e=>e.remove());}'''
AUDIT=r'''()=>{
  window.toast=()=>{};
  const quiet=()=>{coinRate=0;if(S.run){S.run.inc=0;S.run.incE=0;}};
  const row=(fv)=>{
    S.runCS=fv; quiet(); S.legacy=0; S.prestiges=0; S.upgrades={};
    for(const c of COLLECTORS) S.collectors[c.id]=0;
    for(const b of BUILDINGS){S.buildings[b.id].lvl=0;S.buildings[b.id].on=true;}
    S.res.logs=0; if(S.town){S.town.made=0;S.town.stage=0;}
    if(S.trade) S.trade.lvl=0; if(S.ship) S.ship.dock=1;
    M=computeMods();
    triggerEvent('storm'); const storm=S.res.logs; S.res.logs=0;
    const u=UPGRADES.find(x=>x.id==='sharp');
    const stageAt1=(S.town.made=1, townStage());
    const stageHam=(S.town.made=townNeed(1), townStage());
    S.town.made=0; townStage();
    return {cs:cs(),storm,yard:logCap(),bay:shBayCap(false),hold:vesselCap('planks','ship'),
      hamlet:townNeed(1),village:townNeed(25),timber:townNeed(250000),stageAt1,stageHam,
      axe:upCost(u,1),saw:bulkCost(BMAP.sawmill.cost,BMAP.sawmill.scale,0,1),
      plank:price('planks'),rp:rpCost(RNMAP.science),seed:shopCost('soil'),logs:SAW_LOGS,
      sell:canSell('logs'),pay:ordPay(20,'planks',180,1.5,2.5,.15),
      pw:pwCost(0),ins:insCost(0),st:stationCost(0),fm:fmCost(1)};
  };
  const out={}; for(const cs of [1,50,675]) out[cs]=row(cs);
  S.runCS=50; coinRate=1000; M=computeMods(); out.bayBusy=shBayCap(false);
  S.runCS=1; coinRate=1e9; if(S.run){S.run.inc=1e9;S.run.incE=1e9;}
  for(const c of COLLECTORS) S.collectors[c.id]=0; M=computeMods();
  out.yardHi=logCap(); out.axeHi=upCost(UPGRADES.find(x=>x.id==='sharp'),1);
  S.runCS=1; coinRate=0; if(S.run){S.run.inc=0;S.run.incE=0;} M=computeMods();
  return out;
}'''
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
  return [S.totalEarned,S.buildings.sawmill.lvl,S.buildings.chipper.lvl,S.buildings.carpentry.lvl,S.buildings.paper.lvl,canSell("logs")];})()'''
def shot_clean(pg):
    E(pg, QUIET)
    E(pg, r'''()=>{if(typeof ntClear==="function")ntClear();document.querySelectorAll(".toast,.confetti,.modal-bg").forEach(e=>e.remove());}''')
    paint(pg, 2)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]; missing=[]
    def page(dev=None, init=CLEAR, url=URL, vp=None):
        if dev:
            d=dict(p.devices[dev]); d.pop('default_browser_type', None)
            ctx=b.new_context(**d, service_workers='block')
        else:
            ctx=b.new_context(viewport=vp or {'width':1280,'height':800}, service_workers='block')
        ctx.add_init_script(SEED+init); pg=ctx.new_page()
        pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('response', lambda r: missing.append(r.url) if r.status>=400 and 'favicon' not in r.url else None)
        pg.goto(url); ready(pg); return pg
    pg=page(); E(pg, QUIET)
    ok(ver(E(pg,'TT.VERSION'))>=(2,61), f"VERSION is 2.61 or newer ({E(pg,'TT.VERSION')})")
    sw=open(os.path.join(ROOT,'sw.js'), encoding='utf-8').read()
    m=re.search(r"timber-tycoon-v([\d.]+)", sw)
    ok(m and ver(m.group(1))>=(2,61), 'service-worker cache is timber-tycoon-v2.61 or newer')
    ok(E(pg,'canSell("logs")') is False and E(pg,'sellAll("logs")')==0, 'logs stay unsellable')
    a=E(pg, AUDIT)
    one, mid, late=a['1'], a['50'], a['675']
    ok(one['storm']==40 and one['yard']==600 and one['bay']==1 and one['hold']==20, f"×1 floors are the v2.60 stickers ({one['storm']}, {one['yard']}, {one['bay']}, {one['hold']})")
    ok(one['hamlet']==1 and one['village']==25 and one['timber']==250000 and one['stageAt1']==1 and one['stageHam']==1, f"×1 village thresholds ({one['hamlet']}, {one['village']}, {one['timber']})")
    ok(one['axe']==40 and near(one['saw'], 100) and near(one['plank'], 3) and one['logs']==40 and one['sell'] is False, f"×1 axe, sawmill, plank and the 40-log sawmill ({one['axe']}, {one['saw']}, {one['plank']})")
    ok(a['axeHi']==40 and a['yardHi']==600, f"a rich first run still pays the axe sticker and the 600-log yard ({a['axeHi']}, {a['yardHi']})")
    for label,row,cs in (('×50', mid, 50), ('×675', late, 675)):
        ok(near(row['storm'], 40*cs) and near(row['yard'], 600*cs) and near(row['bay'], cs) and near(row['hold'], 20*cs),
           f"{label} storm/yard/truck/hold ({row['storm']}, {row['yard']}, {row['bay']}, {row['hold']})")
        ok(near(row['hamlet'], cs) and near(row['village'], 25*cs) and near(row['timber'], 250000*cs) and row['stageAt1']==0 and row['stageHam']==1,
           f"{label} village scales and 1 kit is not yet a hamlet ({row['hamlet']}, stage {row['stageAt1']})")
        ok(near(row['axe'], 40*cs) and near(row['saw'], 100*cs) and near(row['pw'], 2.5e5*cs) and near(row['ins'], 1.5e5*cs) and near(row['st'], 6e4*cs) and near(row['fm'], 8e4*cs) and near(row['saw']/one['saw'], cs),
           f"{label} axe, sawmill, plant, insurance, fire station and foreman ({row['axe']}, {row['pw']}, {row['fm']})")
        ok(near(row['plank'], one['plank']) and row['rp']==one['rp'] and row['seed']==one['seed'] and row['logs']==40 and row['sell'] is False,
           f"{label} plank price, research, seeds and the 40-log sawmill stay put")
        ok(row['pay']>=50*cs and row['pay']>one['pay'], f"{label} an order pays at least 50× forest value ({row['pay']})")
    ok(near(a['bayBusy'], 18000), f"a busy dock is still 18 s of sales, not the coin floor ({a['bayBusy']})")
    # goal line at ×1 and after a Replant
    ok(E(pg, r'''()=>{S.runCS=1;S.town.made=0;townStage();return townGoalText();}''')=='0 / 1 house kit → Hamlet', 'the empty lot still says 0 / 1 house kit')
    goal=E(pg, r'''()=>{S.runCS=50;S.town.made=0;townStage();return townGoalText();}''')
    ok(goal=='0 / 50 house kits → Hamlet', f'after forest value ×50 the sign says 50 kits ({goal})')
    E(pg, 'S.runCS=1;S.town.made=0;townStage();')
    # opening script matches v2.60
    pg.close()
    pg=page(); e_new=E(pg, EARLY); pg.close()
    pg=page(url=OLD); e_old=E(pg, EARLY); pg.close()
    ok(e_new[5] is False and e_old[5] is False and e_new[1:]==e_old[1:] and near(e_new[0], e_old[0]),
       f'opening script matches v2.60 ({e_new[0]:.4f} vs {e_old[0]:.4f}, levels {e_new[1:]})')
    # old saves
    for ver_s, lvl in (('2.60', 8), ('2.59', 7), ('2.55', 6), ('2.39', 4), ('2.24', 3)):
        raw=json.dumps(json.dumps({'version':ver_s,'coins':9000,'buildings':{'sawmill':{'lvl':lvl,'on':True}},'res':{'logs':15,'planks':4}}))
        pg=page(init='localStorage.setItem("timberTycoon_save_v1",'+raw+');')
        r=E(pg, r'''()=>{let s=0;for(let k=0;k<3;k++){S.forest.m=1e6;tick(1,false);s+=S.coins;} return {v:S.version,saw:S.buildings.sawmill.lvl,logs:canSell("logs"),ok:isFinite(S.coins)&&s>0&&isFinite(townStage())};}''')
        ok(r['ok'] and ver(r['v'])>=(2,61) and r['saw']==lvl and r['logs'] is False, f'a v{ver_s} save loads ({r})')
        pg.close()
    # A v2.60 village of 25 kits at forest value ×50 must stay a village.
    # The live run during load is still ×1, so the migration has to read the save's runCS.
    def town_save(ver_s, cs, made, best=2, seen=2):
        body={'version':ver_s,'coins':100,'runCS':cs,'lastSave':9000000000000,
              'town':{'made':made,'stage':0,'best':best,'seen':seen},
              'res':{'logs':15,'planks':4,'houses':0}}
        return json.dumps(json.dumps(body))
    READ=r'''()=>({made:S.town.made,stage:S.town.stage,name:townStageName(),pct:townPct(),
      mult:+townMult().toFixed(4),cots:townLive().filter(p=>p.kind==="cot").length,
      best:S.town.best,seen:S.town.seen,cs:S.runCS,v:S.version,logs:canSell("logs")})'''
    pg=page(init='localStorage.setItem("timberTycoon_save_v1",'+town_save('2.60',50,25)+');')
    r=E(pg, READ)
    ok(ver(r['v'])>=(2,61) and r['cs']==50 and r['made']==1250 and r['stage']==2 and r['name']=='Village'
       and near(r['pct'],5) and near(r['mult'],1.05) and r['cots']==3 and r['best']==2 and r['seen']==2 and r['logs'] is False,
       f'a v2.60 village of 25 kits at ×50 stays a village ({r})')
    poisoned=E(pg, r'''()=>{const keep=S.runCS;S.runCS=7;
      const norm={runCS:50,res:{},town:{made:25,stage:2,best:2,seen:2}};townNorm(norm);
      const mig=TT.migrateSave({version:"2.60",runCS:50,coins:10,town:{made:25,stage:2,best:2,seen:2}});
      const again=TT.migrateSave({version:"2.61",runCS:50,coins:10,town:{made:25,stage:0,best:0,seen:0}});
      S.runCS=keep;
      return {normStage:norm.town.stage,normMade:norm.town.made,
        made:mig.town.made,stage:mig.town.stage,best:mig.town.best,ver:mig.version,
        stayMade:again.town.made,stayStage:again.town.stage};}''')
    ok(poisoned['normStage']==0 and poisoned['normMade']==25,
       f'townNorm at ×50 scores 25 kits as an empty lot even when the live run is ×7 ({poisoned})')
    ok(poisoned['made']==1250 and poisoned['stage']==2 and poisoned['best']==2 and ver(poisoned['ver'])>=(2,61),
       f'migrateSave raises 25 kits at ×50 to the village threshold ({poisoned})')
    ok(poisoned['stayMade']==25 and poisoned['stayStage']==0,
       f'a save already at 2.61 is not raised again ({poisoned})')
    pg.close()
    # ×1 saves keep the kit count they had. 10 is a hamlet, 25 a village, 250000 Timber Town.
    for made, stage, name, cots, pct in ((10,1,'Hamlet',1,2.5),(25,2,'Village',3,5),(250000,6,'Timber Town',7,15)):
        pg=page(init='localStorage.setItem("timberTycoon_save_v1",'+town_save('2.60',1,made,best=stage,seen=stage)+');')
        r=E(pg, READ)
        ok(r['made']==made and r['stage']==stage and r['name']==name and r['cots']==cots and near(r['pct'],pct) and r['cs']==1 and r['logs'] is False,
           f'a ×1 v2.60 save with {made} kits stays {name} ({r})')
        pg.close()
    pg=page()
    fresh=E(pg, READ)
    ok(fresh['made']==0 and fresh['stage']==0 and fresh['name']=='Empty lot' and fresh['cs']==1 and ver(fresh['v'])>=(2,61) and fresh['cots']==0 and fresh['logs'] is False,
       f'a fresh run is still an empty lot at ×1 ({fresh})')
    pg.close()
    # desktop 1280×800
    errs.clear(); missing.clear()
    pg=page(); E(pg, QUIET)
    E(pg, r'''()=>{S.coins=1e9;TT.buyCollector("lumberjack",8);TT.buyBuilding("sawmill",6);TT.buyBuilding("chipper",3);S.runCS=1;M=computeMods();fitCamera(true);TT.render();}''')
    paint(pg, 2); shot_clean(pg)
    pg.screenshot(path=shot_path('desktop.png'))
    E(pg, 'toggleJump(true);TT.render();')
    paint(pg, 1)
    chip=pg.locator('#jumpBar .jchip[data-j=town]')
    chip.scroll_into_view_if_needed()
    chip.click()
    paint(pg, 2)
    ok(E(pg,'TT.curSheet')=='town', 'desktop click on Town opens the sheet')
    E(pg, r'''()=>{closeSheet();S.runCS=50;S.town.made=0;townStage();S.coins=1e9;openSheet("upg");TT.render();}''')
    paint(pg, 2); shot_clean(pg)
    txt=E(pg, r'''()=>{const t=document.getElementById("upgList")?document.getElementById("upgList").innerText:document.body.innerText;return t.slice(0,500);}''')
    ok('2.00K' in txt or '2K' in txt, f'upgrades at ×50 show Sharper Axes at 2.00K ({txt[:180]!r})')
    pg.screenshot(path=shot_path('replant-price.png'))
    E(pg, 'S.runCS=1;closeSheet();')
    ok(not errs and not missing, f'desktop: no console errors or 404s ({errs[:2]} {missing[:2]})')
    pg.close()
    # phones
    for dev in ('iPhone 13', 'Pixel 7'):
        errs.clear(); missing.clear()
        pg=page(dev); E(pg, QUIET)
        E(pg, 'toggleJump(true);TT.render();')
        paint(pg, 2)
        if dev=='iPhone 13':
            shot_clean(pg)
            pg.screenshot(path=shot_path('mobile.png'))
        loc=pg.locator('#jumpBar .jchip[data-j=town]')
        loc.scroll_into_view_if_needed()
        box=loc.bounding_box()
        ok(box and box['height']>=44, f'{dev}: Town chip is a 44px target ({box})')
        if box:
            touch_at(pg, box['x']+box['width']/2, box['y']+min(box['height']/2, 30))
            paint(pg, 3)
        if E(pg,'TT.curSheet')!='town' and box:
            touch_at(pg, box['x']+box['width']/2, box['y']+min(box['height']/2, 30))
            paint(pg, 3)
        ok(E(pg,'TT.curSheet')=='town', f'{dev}: touch opens the Town sheet')
        ok(not errs and not missing, f'{dev}: no console errors or 404s ({errs[:2]} {missing[:2]})')
        pg.close()
    b.close()
print('ALL PASS' if not FAILS else 'FAILS', len(FAILS), FAILS)
sys.exit(1 if FAILS else 0)
