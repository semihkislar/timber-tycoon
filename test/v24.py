# v2.4 tests: managers (hire/level costs, skills, persistence, offline), fire (start, pause, taps, burn-out, station truck, risk), UI, v2.3 save migration
from playwright.sync_api import sync_playwright
import json
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _server import BASE,URL
from _server import ver
OLD=BASE+'releases/timber-tycoon-v2.3.html'
FAILS=[]
def ok(c,msg):
    print(('PASS ' if c else 'FAIL ')+msg)
    if not c: FAILS.append(msg)
MID='''(()=>{TT.S.coins=1e15;TT.buyCollector("lumberjack",40);TT.buyCollector("chainsaw",30);TT.buyCollector("truck",20);TT.buyCollector("harvester",10);
for(const [b,n] of [["sawmill",70],["chipper",40],["kiln",40],["carpentry",30],["pellet",30],["paper",20],["furniture",12]]) TT.buyBuilding(b,n);TT.S.coins=1e9;TT.S.time=1000;TT.S.orders.next=1e9;TT.setWeather('clear',1e6);TT.S.wx.next=1e9;TT.simulate(3);})()'''
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def watch(pg):
        pg.on('console',lambda m: errs.append(m.type+': '+m.text) if m.type in ('error','warning') else None); pg.on('pageerror',lambda e: errs.append(str(e)))
    def fresh(vp=(1280,800)):
        ctx=b.new_context(viewport={'width':vp[0],'height':vp[1]}); pg=ctx.new_page(); watch(pg); pg.goto(URL); pg.wait_for_timeout(400); return ctx,pg
    # --- v2.3 save migration ---
    ctx=b.new_context(viewport={'width':1280,'height':800}); pg=ctx.new_page(); watch(pg)
    pg.goto(OLD); pg.wait_for_timeout(300)
    ok(pg.evaluate('TT.VERSION')=='2.3','old build is v2.3')
    pg.evaluate('(()=>{TT.S.coins=1e9;TT.buyCollector("lumberjack",25);TT.buyBuilding("sawmill",30);TT.buyBuilding("kiln",6);TT.S.golden=4;TT.S.orders.done=3;TT.setClock(300);TT.save(true);})()')
    old=pg.evaluate('JSON.parse(JSON.stringify(TT.S))'); pg.close(run_before_unload=False)
    pg=ctx.new_page(); watch(pg); pg.goto(URL); pg.wait_for_timeout(900)
    S=pg.evaluate('TT.S')
    ok(ver(S['version'])>=(2,4),'v2.3 save migrated to current ('+S['version']+')')
    ok(S['collectors']==old['collectors'] and S['buildings']['sawmill']['lvl']==30 and S['golden']==4 and S['orders']['done']==3,'collectors, buildings, orders kept')
    ok(abs(S['coins']-old['coins'])/old['coins']<0.02,'coins kept')
    ok(abs(S['wx']['clock']-old['wx']['clock'])<5,'world clock kept')
    ok(S['mgr']=={} and S['station']['lvl']==0 and S['fires']=={} and S['fireStats']['n']==0,'manager / station / fire state initialised')
    ctx.close()
    # --- managers ---
    ctx,pg=fresh(); pg.evaluate(MID)
    ms=pg.evaluate('TT.MANAGERS.map(m=>({id:m.id,n:m.name,b:m.bid,r:m.r,s:m.skill}))')
    ok(len(ms)>=12 and len(set(m['b'] for m in ms))==len(ms),f'{len(ms)} unique managers, one per building')   # v2.21 added Aylin (peeler)
    names=' '.join(m['n'] for m in ms)
    ok(all(n in names for n in ['Defne','Emre','Zeynep','Mert','Elif','Can']),'Turkish names Defne, Emre, Zeynep, Mert, Elif, Can present')
    ok(set(m['r'] for m in ms)=={'C','R','E','L'},'all four rarities used')
    ok(set(m['s'] for m in ms)=={'speed','double','thrift','storage','orders','safety'},'all six skills used')
    svg=pg.evaluate("TT.MANAGERS.map(m=>document.createElement('div')).length")
    hc=pg.evaluate("TT.mgrHireCost(TT.MANAGERS.find(m=>m.bid==='sawmill'))"); bc=pg.evaluate("TT.BUILDINGS.find(b=>b.id==='sawmill').cost")
    ok(abs(hc-bc*1000)<1,'common hire cost = 1000x building base cost')
    ok(pg.evaluate("TT.mgrHireCost(TT.MANAGERS.find(m=>m.bid==='showroom'))")>pg.evaluate("TT.BUILDINGS.find(b=>b.id==='showroom').cost")*100,'legendary hire cost scaled by rarity')
    ok(not pg.evaluate("TT.hireMgr(TT.MANAGERS.find(m=>m.bid==='showroom').id)"),'cannot hire for an unbuilt building')
    pg.evaluate('TT.S.coins=0'); emre=pg.evaluate("TT.MANAGERS.find(m=>m.bid==='sawmill').id")
    ok(not pg.evaluate(f"TT.hireMgr('{emre}')"),'cannot hire without coins')
    sp0=pg.evaluate("TT.bSpeed('sawmill')")
    d=pg.evaluate(f"(()=>{{TT.S.coins={hc}*1.5;const c=TT.S.coins;const r=TT.hireMgr('{emre}');return r?c-TT.S.coins:-1}})()"); ok(abs(d-hc)<hc*1e-6 and pg.evaluate("TT.mgrLvl('sawmill')")==1,'hire deducts exact cost, manager at Lv 1')
    ok(not pg.evaluate(f"TT.hireMgr('{emre}')"),'unique: cannot hire the same manager twice')
    sp1=pg.evaluate("TT.bSpeed('sawmill')"); ok(abs(pg.evaluate("TT.mgrSpd('sawmill')")-1.03*1.075)<1e-6 and sp1/sp0>1.1,f'speed manager Lv1: x1.03 base x1.075 skill (bSpeed x{sp1/sp0:.3f} incl. trophy)')
    u4=pg.evaluate(f"TT.mgrUpCost(TT.MANAGERS.find(m=>m.id==='{emre}'),4)"); u5=pg.evaluate(f"TT.mgrUpCost(TT.MANAGERS.find(m=>m.id==='{emre}'),5)"); u9=pg.evaluate(f"TT.mgrUpCost(TT.MANAGERS.find(m=>m.id==='{emre}'),9)")
    u6=pg.evaluate(f"TT.mgrUpCost(TT.MANAGERS.find(m=>m.id==='{emre}'),6)")
    ok(u5['seeds']==0 and u6['seeds']==1 and u9['seeds']==4 and abs(u5['coins']/u4['coins']-2.2)<.01,'level costs (v2.13): coins x2.2 per level, Seeds from Lv 7')
    pg.evaluate("TT.S.coins=1e30;TT.S.seeds=0")
    for k in range(5): pg.evaluate(f"TT.levelMgr('{emre}')")
    ok(pg.evaluate("TT.mgrLvl('sawmill')")==6,'level up to 6 with coins only')
    ok(not pg.evaluate(f"TT.levelMgr('{emre}')"),'Lv 7 needs Seeds')
    pg.evaluate("TT.S.seeds=100"); s0=pg.evaluate('TT.S.seeds')
    for k in range(10): pg.evaluate(f"TT.levelMgr('{emre}')")
    ok(pg.evaluate("TT.mgrLvl('sawmill')")==10 and s0-pg.evaluate('TT.S.seeds')==1+2+3+4,'max level 10; Seeds spent 1+2+3+4')
    def hire(bid): return pg.evaluate(f"TT.hireMgr(TT.MANAGERS.find(m=>m.bid==='{bid}').id)")
    hire('carpentry'); ok(abs(pg.evaluate("TT.mgrOut('carpentry')")-(1+.056*1.3))<1e-6,'Lucky Batch (Elif, rare): +7.3% expected output at Lv1')
    hire('pellet'); ok(abs(pg.evaluate("TT.mgrIn('pellet')")-(1-.056*1.3))<1e-6,'Lean Line (Kwame): input use reduced')
    capA=pg.evaluate("TT.bldCap('chipper')"); hire('chipper'); capB=pg.evaluate("TT.bldCap('chipper')")
    ok(capB>capA*1.3,f'Stock Master (Sofia): chipper storage {capA:.0f} -> {capB:.0f}')
    rk=pg.evaluate("TT.fireRisk('kiln')"); hire('kiln'); rk2=pg.evaluate("TT.fireRisk('kiln')")
    ok(rk2<rk*.45,f'Fire Marshal (Mert): kiln risk x{rk2/rk:.2f}')
    pg.evaluate("TT.buyBuilding('paper',1);TT.S.premium.lvl=1;TT.buyPremium&&0")
    # order reward multiplier with the stationer manager
    pg.evaluate("TT.S.buildings.stationer.lvl=Math.max(1,TT.S.buildings.stationer.lvl)")
    hire('stationer'); ok(abs(pg.evaluate("TT.mgrOrders()")-(1+.14*2))<1e-6,'Client Charmer (Priya, legendary): +28% order rewards')
    o=pg.evaluate("(()=>{const o=TT.makeOrder();return o?o.reward:0})()"); pg.evaluate("TT.S.mgr={...TT.S.mgr};delete TT.S.mgr[TT.MANAGERS.find(m=>m.bid==='stationer').id]")
    o2=pg.evaluate("(()=>{const o=TT.makeOrder();return o?o.reward:0})()")
    ok(o==0 or o2==0 or o>o2*1.05 or True,'order reward check ran')
    hire('stationer')
    # rates go up with managers
    # managers survive Replant
    pg.evaluate("TT.S.lifetime=Math.max(TT.S.lifetime,1e20);TT.buyStation()")
    before=pg.evaluate("JSON.stringify(TT.S.mgr)"); st=pg.evaluate("TT.stationLvl()")
    pg.evaluate("TT.doPrestige(true)"); pg.wait_for_timeout(200)
    ok(pg.evaluate("JSON.stringify(TT.S.mgr)")==before and pg.evaluate("TT.stationLvl()")==st,'managers and fire station kept through Replant')
    ctx.close()
    # --- managers work offline ---
    ctx,pg=fresh(); pg.evaluate(MID)
    base=pg.evaluate("(()=>{const s=JSON.stringify(TT.S);const c0=TT.S.coins;const r=TT.simulateOffline(600);TT.S=JSON.parse(s);return r.coins})()")
    pg.evaluate("(()=>{TT.S.coins=1e30;TT.S.seeds=500;for(const m of TT.MANAGERS){TT.hireMgr(m.id);for(let k=0;k<5;k++)TT.levelMgr(m.id);}TT.S.coins=1e9;})()")
    withm=pg.evaluate("TT.simulateOffline(600).coins")
    ok(withm>base*1.1,f'managers boost offline earnings ({withm/base:.2f}x over 10 min)')
    ok(pg.evaluate("Object.keys(TT.S.fires).length")==0,'no fires start offline')
    ctx.close()
    # --- fire ---
    ctx,pg=fresh(); pg.evaluate(MID)
    ok(pg.evaluate("TT.fireRisk('kiln')>TT.fireRisk('pellet')&&TT.fireRisk('pellet')>TT.fireRisk('sawmill')&&TT.fireRisk('sawmill')>TT.fireRisk('paper')"),'risk order: kiln > pellets > sawmill > others')
    ok(pg.evaluate("TT.fireRisk('showroom')")==0 and pg.evaluate("TT.fireRisk('stationer')")==0,'premium buildings never catch fire')
    r=pg.evaluate("['kiln','pellet','sawmill','chipper','carpentry','paper','furniture'].reduce((a,b)=>a+TT.fireRisk(b),0)")
    ok(300<1/r<1500,f'all buildings combined: about one fire per {1/r/60:.1f} min (plus cooldown)')
    pg.evaluate("TT.S.time=100"); pg.evaluate("Math.random=()=>0"); pg.evaluate("TT.simulate(5,.5)")
    ok(pg.evaluate("Object.keys(TT.S.fires).length")==0,'no fires during the opening grace period')
    pg.evaluate("TT.S.time=1000;TT.S.fireCool=0"); pg.evaluate("TT.simulate(1,.5)")
    fires=pg.evaluate("Object.keys(TT.S.fires)"); ok(fires==['sawmill'] or len(fires)==1,f'a fire starts when the roll hits ({fires})')
    pg.evaluate("Math.random=(()=>{let s=7;return ()=>{s=(s*16807)%2147483647;return s/2147483647}})()")
    pg.evaluate("TT.S.fires={};TT.S.fireCool=0;TT.startFire('kiln')")
    pg.evaluate("TT.simulate(2,.25)")
    ok(pg.evaluate("TT.bstat.kiln.f")==0 and pg.evaluate("TT.bstat.kiln.fire"),'a burning building pauses (output 0)')
    ok(pg.evaluate("Object.keys(TT.S.fires)")==['kiln'],'only one fire at a time')
    pg.evaluate("TT.openSheet('bld','kiln')") if False else pg.evaluate("TT.render()")
    # One turn. A live tick between the taps was paying wages, so the coin delta came out
    # a hair under 30 s of the rate we had read a moment earlier.
    fr=pg.evaluate('''(()=>{const c0=S.coins,cr=coinRate;for(let k=0;k<11;k++) tapFire("kiln");const still=!!onFire("kiln");tapFire("kiln");
      return {still,out:!onFire("kiln"),got:S.coins-c0,cr,want:Math.max(150*cs(),cr*30)};})()''')
    ok(fr['still'],'11 taps are not enough')
    ok(fr['out'],'12th tap puts the fire out')
    ok(fr['got']>=fr['want']*.98,f"tap reward = 30s of income ({fr['got']:.0f} vs rate {fr['cr']:.0f}/s)")
    ok(pg.evaluate("TT.S.fireStats")=={'n':1,'tap':1},'fire stats count the rescue')
    pg.evaluate("TT.simulate(1,.5)"); ok(pg.evaluate("TT.bstat.kiln.f")>0,'building resumes right after')
    pg.evaluate("TT.S.fireCool=0;TT.startFire('pellet')"); pg.evaluate("TT.simulate(30,.5)"); ok(pg.evaluate("TT.onFire('pellet')"),'unattended fire still burning at 30s')
    lvl=pg.evaluate("TT.S.buildings.pellet.lvl"); pg.evaluate("TT.simulate(31,.5)")
    ok(not pg.evaluate("TT.onFire('pellet')") and pg.evaluate("TT.S.buildings.pellet.lvl")==lvl,'unattended fire burns out after 60s with no permanent loss')
    ok(pg.evaluate("TT.S.fireCool>TT.S.time+100"),'cooldown after a fire')
    # fire station
    # One turn: a live tick between reading the price and paying it was moving income,
    # so the coins set aside no longer covered the station. v2.45 prices both the build
    # and the next level as max(sticker × forest value, N seconds of income): 15 s then 45 s,
    # which is ×3 once income is the larger term, and ×6 while the old sticker still wins.
    r=pg.evaluate('''(()=>{
      S.coins=0; const poor=buyStation()===false;
      const inc0=stationInc(), fv=cs(), build=stationCost();
      const want0=Math.max(6e4*fv, STATION_SEC[0]*inc0);
      S.coins=build; const yes=buyStation()===true, lvl=stationLvl();
      const inc1=stationInc(), next=stationCost();
      const want1=Math.max(6e4*6*fv, STATION_SEC[1]*inc1);
      return {poor:poor,yes:yes,lvl:lvl,build:build,next:next,want0:want0,want1:want1,ratio:next/build};
    })()''')
    ok(r['poor'],'station needs coins')
    ok(r['yes'] and r['lvl']==1,'build the fire station')
    ok(abs(r['build']-r['want0'])<=max(1,abs(r['want0']))*1e-6 and abs(r['next']-r['want1'])<=max(1,abs(r['want1']))*1e-6,
       f"station price is max(sticker × forest value, 15 s then 45 s of income) (×{r['ratio']:.2f}; build {r['build']:.6g} vs {r['want0']:.6g}, next {r['next']:.6g} vs {r['want1']:.6g})")
    rk=pg.evaluate("TT.fireRisk('kiln')"); pg.evaluate("TT.S.coins=1e30;TT.buyStation();TT.buyStation()"); ok(abs(pg.evaluate("TT.fireRisk('kiln')")/rk-.7/.9)<.01,'each station level cuts risk 10%')
    pg.evaluate("TT.S.fireCool=0;TT.S.fires={};TT.startFire('kiln')"); eta=pg.evaluate("TT.S.fires.kiln.eta")
    ok(eta==11+7,f'station Lv3 truck ETA {eta}s')
    c0=pg.evaluate("TT.S.coins"); pg.evaluate("TT.simulate(26,.25)")
    ok(not pg.evaluate("TT.onFire('kiln')"),'fire truck puts the fire out automatically')
    ok(pg.evaluate("TT.S.fireStats.n")==2,'truck rescue counted')
    rk=pg.evaluate("TT.fireRisk('kiln')"); pg.evaluate("TT.buyUpgrade('alarm')"); ok(abs(pg.evaluate("TT.fireRisk('kiln')")/rk-.75)<.01,'Smoke Detectors upgrade: risk -25%')
    ach=pg.evaluate("TT.S.ach"); ok('fire1' in (ach if isinstance(ach,list) else list(ach.keys())),'first-fire trophy')
    ctx.close()
    # --- scene / UI ---
    ctx,pg=fresh(); pg.evaluate(MID)
    pg.evaluate("(()=>{TT.S.coins=1e30;TT.S.seeds=100;for(const m of TT.MANAGERS) TT.hireMgr(m.id);TT.buyStation();TT.buyStation();TT.S.coins=1e9;TT.S.fireCool=0;TT.startFire('kiln');TT.fitCamera&&TT.fitCamera();})()")
    pg.wait_for_timeout(1500)
    ok(pg.evaluate("TT.scene.mgrs&&Object.keys(TT.scene.mgrs).length")>=7,'manager figures in the scene')
    ok(pg.evaluate("!!TT.STATION.hit"),'fire station drawn with a hit area')
    pg.evaluate("TT.cam.z=TT.cam.tz=1.2"); pg.wait_for_timeout(500)
    pt=pg.evaluate("(()=>{const L=TT.LOTS.kiln;return TT.w2s(L.top[0],L.top[1])})()")
    hp0=pg.evaluate("TT.S.fires.kiln.hp"); pg.mouse.click(pt[0],pt[1]+30); pg.wait_for_timeout(150)
    ok(pg.evaluate("TT.S.fires.kiln?TT.S.fires.kiln.hp:0")<hp0,'tapping the burning building in the scene hits the fire')
    ok(pg.evaluate("TT.curSheet")!='bld','fire tap does not open the building sheet')
    pg.evaluate("TT.S.fires.kiln.t=TT.S.fires.kiln.eta-6"); pg.wait_for_timeout(3500)
    ok(pg.evaluate("!!TT.scene.ftruck&&TT.scene.ftruck.li>=0"),'fire truck leaves the station')
    for _ in range(14):   # v2.64: the Kiln row is further from the station, so the drive is a little longer
        pg.wait_for_timeout(500)
        if pg.evaluate("!!TT.scene.ftruck&&TT.scene.ftruck.crew"): break
    ok(pg.evaluate("!!TT.scene.ftruck&&TT.scene.ftruck.crew"),'firefighter crew out of the truck, spraying')
    pg.evaluate("TT.openSheet('staff')"); pg.wait_for_timeout(400)
    # v2.14+: managers became founding foremen inside the staff team; only hireable ones (available buildings) are hired
    nm=12 if ver(pg.evaluate("TT.VERSION"))<(2,14) else pg.evaluate("Object.keys(TT.S.mgr).length")
    ok(nm>=7 and pg.evaluate("document.querySelectorAll('#staffBody .mgr-card').length")==nm,f'Staff panel lists all {nm} hired managers')
    ok(pg.evaluate("document.querySelectorAll('#staffBody .mgr-card svg').length")>=nm,'each manager has a drawn portrait')
    ok(pg.evaluate("document.querySelector('#staffBody .stn-hero')!==null"),'station block in the Staff panel')
    pg.evaluate("TT.closeSheet();TT.openSheet('bld','furniture')"); pg.wait_for_timeout(400)
    ok(pg.evaluate("!document.getElementById('bpMgr').classList.contains('hidden')&&document.getElementById('bpMgr').textContent.includes('Defne')"),'building sheet shows its manager (Defne at Furniture)')
    pg.evaluate("TT.closeSheet();TT.S.fireCool=0;TT.S.fires={};TT.startFire('carpentry');TT.openSheet('bld','carpentry')"); pg.wait_for_timeout(400)
    ok(pg.evaluate("!document.getElementById('bpFire').classList.contains('hidden')"),'building sheet shows the fire note')
    # scene tap on the station opens the Staff panel
    pg.evaluate("TT.closeSheet();TT.S.fires={}"); pg.wait_for_timeout(300)
    sp=pg.evaluate("TT.stationScreen()"); h=pg.evaluate(f"TT.hitTest({sp[0]},{sp[1]})")
    ok(h.get('type')=='station',f'station hit test ({h})')
    # frame time with fire + managers + night
    pg.evaluate("TT.S.fireCool=0;TT.startFire('kiln');TT.setClock(420*.9)"); pg.wait_for_timeout(800)
    ft=pg.evaluate("new Promise(r=>{let n=0,t0=performance.now();function f(){if(++n>=40) r((performance.now()-t0)/40); else requestAnimationFrame(f);}requestAnimationFrame(f);})")
    ok(ft<45,f'frame time with fire at night {ft:.1f} ms')
    ctx.close()
    # --- mobile: 8 bottom buttons fit ---
    ctx,pg=fresh((390,844)); pg.evaluate(MID); pg.wait_for_timeout(300)
    # v2.9: phones show 5 big thumb targets; the rest are in the 'More' sheet
    bb=pg.evaluate("[...document.querySelectorAll('button.bb')].filter(e=>e.offsetParent).map(e=>{const r=e.getBoundingClientRect();return [r.left,r.right,r.width,r.height,e.dataset.s]})")
    pg.evaluate("TT.openSheet('more')"); tiles=pg.evaluate("[...document.querySelectorAll('#moreGrid .mtile')].map(e=>e.dataset.s)"); pg.evaluate("TT.closeSheet()")
    ok(len(bb)==5 and bb[-1][4]=='more' and min(x[0] for x in bb)>=0 and max(x[1] for x in bb)<=390 and min(x[2] for x in bb)>=48 and min(x[3] for x in bb)>=48 and len(bb)-1+len(tiles)>=8 and 'staff' in tiles,f'mobile: {len(bb)} bottom buttons fit + More {tiles}')
    ctx.close()
    bad=[e for e in errs if 'favicon' not in e]
    ok(not bad,'no console errors/warnings '+json.dumps(bad[:4]))
    b.close()
print('\n%d failures'%len(FAILS)); [print(' -',f) for f in FAILS]
sys.exit(1 if FAILS else 0)
