# v2.66: yard detail. Cached stacks, fence greenery and parked carts on a late factory.
# Low graphics and the late-game phone fit skip the sprites. Prop footprints stay off
# buildings, doors and the lane. Frame cost stays within 20% + 1 ms of the same view
# with the props switched off. Older saves load. Desktop click and phone touch still
# open a workshop.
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
def E(pg, js):
    js=js.strip()
    if js.startswith('()=>') or js.startswith('() =>'): js='('+js+')()'
    return pg.evaluate(js)
def near(a, b, rel=1e-6, abs_=1e-6):
    return abs(a-b)<=abs_+rel*max(abs(a), abs(b), 1)
OLD=BASE+'releases/v2.65.2/index.html'
CLEAR='if(!sessionStorage.getItem("_c")){sessionStorage.setItem("_c","1");try{localStorage.clear()}catch(e){}}'
SEED='(()=>{let s=26601;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};})();'
QUIET=r'''()=>{S.events=[];S.nextEvent=1e15;S.fires={};S.fireCool=1e15;if(S.orders){S.orders.next=1e15;S.orders.chNext=1e15;S.orders.offers=[];S.orders.acts=[];}if(S.mish)S.mish.next=1e15;S.prefs.autoFocus=false;if(S.ob)S.ob.st="skip";if(S.wx){S.wx.w="clear";S.wx.next=1e15;}if(typeof ntClear==="function")ntClear();window.toast=()=>{};window.save=()=>{};window.sfx=()=>{};window.confettiBurst=()=>{};document.querySelectorAll(".toast,.confetti,.modal-bg").forEach(e=>e.remove());}'''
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
  for(const b of BUILDINGS) if(!b.tech) TT.buyBuilding(b.id,10);
  TT.buyCollector("lumberjack",80);if(S.logi){S.logi.fk=6;S.logi.drone=10;}M=computeMods();
  gfxSet("high");S.prefs.dcAll=false;YD.off=false;
  TT.setClock(10*60);if(S.wx){S.wx.w="clear";S.wx.next=1e15;}
  fitCamera(true);const c=scene.cam;c.fly=null;c.vx=c.vy=0;
  for(let k=0;k<36;k++) stepScene(1/30);
  return ydInfo();}'''
WARM=r'''()=>{const c=scene.cam;c.fly=null;c.vx=c.vy=0;for(let k=0;k<8;k++) stepScene(1/30);return ydInfo().key;}'''
def shot_clean(pg):
    E(pg, QUIET)
    E(pg, r'''()=>{if(typeof checkAch==="function")checkAch(true);for(const k in achFresh) delete achFresh[k];if(typeof ntClear==="function")ntClear();document.querySelectorAll(".toast,.confetti,.modal-bg").forEach(e=>e.remove());const f=document.getElementById("fxLayer");if(f)f.innerHTML="";if(scene.particles)scene.particles.length=0;scene.floats.length=0;}''')
    paint(pg, 2)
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
    ok(ver(re.search(r"timber-tycoon-v([\d.]+)", sw).group(1))>=(2,66), 'service worker cache is 2.66 or newer')
    pg=page(); E(pg, QUIET)
    ok(ver(E(pg,'TT.VERSION'))>=(2,66), f"VERSION is 2.66 or newer ({E(pg,'TT.VERSION')})")
    r=E(pg, r'''()=>({cost:BMAP.sawmill.cost,inp:BMAP.sawmill.inp,prem:BMAP.atelier.cost,logs:canSell("logs"),src:typeof ydObjs})''')
    ok(r['cost']==100 and r['inp']=={'logs':4} and r['prem']==1.5e6 and r['logs'] is False and r['src']=='function', f"recipes unchanged and yard detail is loaded ({r})")
    info=E(pg, LATE)
    audit=E(pg, '()=>ydAudit()')
    key2=E(pg, WARM)
    want=["sawmill","chipper","kiln","peeler","beamsaw","carpentry","pellet","paper","furniture","glulam","panelpress","atelier","parquet","stationer","cabinetry","showroom","framer","decorstudio"]
    miss=[x for x in want if x not in info['stacks']]
    kinds=info['kinds']
    ok(not miss and info['n']>0 and info['on'] and key2==info['key'], f"every workshop has a cached stack and the cache key is steady ({len(info['stacks'])} stacks, {info['n']} cached, missing {miss})")
    ok(kinds.get('hedge',0)>=4 and kinds.get('planter',0)>=1 and kinds.get('bench',0)>=1 and kinds.get('pickup',0)>=1 and kinds.get('cart',0)>=1 and kinds.get('jack',0)>=1 and kinds.get('lamp',0)>=1, f"greenery, carts and a lamp are in the plan ({kinds})")
    ok(audit==[], f"no prop footprint overlaps a building, door, lane or path ({audit[:4]})")
    # the settled view does not rebuild the yard sprites (other buildings may still refresh)
    calm=E(pg, r'''()=>{const snap={};for(const [id,e] of LIVE) if(String(id).indexOf("ydc:")===0) snap[id]=e.sig+"@"+e.sc;
      const k0=ydInfo().key;for(let k=0;k<6;k++) stepScene(1/30);
      let changed=0;for(const id in snap){const e=LIVE.get(id);if(!e||e.sig+"@"+e.sc!==snap[id]) changed++;}
      return {same:ydInfo().key===k0,changed,n:Object.keys(snap).length,live:LIVE.has("ydc:sawmill")&&LIVE.has("ydc:atelier")};}''')
    ok(calm['same'] and calm['changed']==0 and calm['n']>=8 and calm['live'], f"a settled view keeps the yard sprites ({calm})")
    # Low graphics drops them, including the cached pictures
    low=E(pg, r'''()=>{gfxSet("low");for(let k=0;k<4;k++) stepScene(1/30);const i=ydInfo();
      const left=[...LIVE.keys()].filter(id=>String(id).indexOf("ydc:")===0).length;
      gfxSet("high");return {n:i.n,on:i.on,ground:i.ground,left};}''')
    ok(low['n']==0 and low['on'] is False and low['ground'] is False and low['left']==0, f"Low graphics skips the yard props ({low})")
    # frame cost against the same view with the props switched off
    cost=E(pg, r'''()=>{const med=a=>{const b=a.slice().sort((x,y)=>x-y);return b[b.length>>1];};
      gfxSet("high");YD.off=false;fitCamera(true);const c=scene.cam;c.fly=null;c.vx=c.vy=0;
      for(let k=0;k<28;k++) stepScene(1/30);
      const on=[];for(let k=0;k<18;k++){const t0=performance.now();stepScene(1/30);on.push(performance.now()-t0);}
      YD.off=true;for(let k=0;k<10;k++) stepScene(1/30);
      const off=[];for(let k=0;k<18;k++){const t0=performance.now();stepScene(1/30);off.push(performance.now()-t0);}
      YD.off=false;return {on:med(on),off:med(off)};}''')
    ok(cost['on']<=cost['off']*1.2+1.0, f"frame cost {cost['on']:.2f} ms vs props off {cost['off']:.2f} ms")
    # opening script matches v2.65.2 (a fresh page: the late save above is not a new game)
    pg.close()
    pg=page(); e_new=E(pg, EARLY); pg.close()
    pg=page(url=OLD); e_old=E(pg, EARLY); pg.close()
    ok(e_new[5] is False and e_old[5] is False and e_new[1:]==e_old[1:] and near(e_new[0], e_old[0], 1e-6), f"opening script matches v2.65.2 ({e_new[0]:.4f} vs {e_old[0]:.4f})")
    # saves
    for ver_s, extra, saw, at in (
        ('2.65.2', {'premium':{'lvl':1},'buildings':{'sawmill':{'lvl':7,'on':True},'atelier':{'lvl':2,'on':True}}}, 7, 2),
        ('2.64.2', {'premium':{'lvl':1},'buildings':{'sawmill':{'lvl':7,'on':True},'atelier':{'lvl':2,'on':True}}}, 7, 2),
        ('2.63', {'buildings':{'sawmill':{'lvl':5,'on':True}}}, 5, 0),
        ('2.24', {'buildings':{'sawmill':{'lvl':3,'on':True}}}, 3, 0)):
        body={'version':ver_s,'coins':42000,'res':{'logs':12,'planks':3}}
        body.update(extra)
        raw=json.dumps(json.dumps(body))
        pg=page(init='localStorage.setItem("timberTycoon_save_v1",'+raw+');')
        r=E(pg, r'''()=>{let s=0;for(let k=0;k<3;k++){S.forest.m=1e6;tick(1,false);s+=S.coins;}
          const pl=price("planks");
          return {v:S.version,saw:S.buildings.sawmill.lvl,at:S.buildings.atelier?S.buildings.atelier.lvl:0,prem:S.premium?S.premium.lvl:0,logs:canSell("logs"),ok:isFinite(S.coins)&&s>0&&isFinite(pl)&&pl>1};}''')
        ok(r['ok'] and ver(r['v'])>=(2,66) and r['saw']==saw and r['at']==at and r['logs'] is False, f"{ver_s} save loads ({r})")
        pg.close()
    # desktop click still opens a workshop, then the release shots
    pg=page(); E(pg, QUIET); E(pg, LATE)
    E(pg, r'''()=>{for(let k=0;k<25;k++){S.forest.m=1e9;tick(1,false);}M=computeMods();}''')
    pt=E(pg, r'''()=>{const L=LOTS.showroom,p=P(L.ci,L.cj,18),c=scene.cam;c.fly=null;c.vx=c.vy=0;c.z=c.tz=1.6;c.x=c.tx=p[0];c.y=c.ty=p[1]-16;
      for(let k=0;k<4;k++) stepScene(1/30);const s=w2s(p[0],p[1]);return {x:s[0],y:s[1]};}''')
    pg.mouse.click(pt['x'], pt['y']); paint(pg, 2)
    ok(E(pg,'TT.curSheet')=='bld' and E(pg,'TT.sheetBld')=='showroom', f"desktop click opens the showroom ({E(pg,'TT.sheetBld')})")
    shot_clean(pg)
    E(pg, r'''()=>{closeSheet();TT.setClock&&TT.setClock(10*60);S.wx.w="clear";fitCamera(true);const c=scene.cam;c.fly=null;}''')
    paint(pg, 8); shot_clean(pg)
    pg.screenshot(path=shot_path('desktop.png'))
    E(pg, r'''()=>{const [i,j]=uvIJ(48,-22),p=P(i,j,0),c=scene.cam;c.fly=null;c.z=c.tz=Math.min(c.maxZ,(c.fitZ||.4)*1.65);c.x=c.tx=p[0];c.y=c.ty=p[1];}''')
    paint(pg, 8); shot_clean(pg)
    pg.screenshot(path=shot_path('desktop-yard.png'))
    ok(os.path.getsize(shot_path('desktop.png'))>8000 and os.path.getsize(shot_path('desktop-yard.png'))>8000, 'desktop shots were written')
    pg.close()
    # phones: fit view skips the props; one touch still opens a workshop
    for dev in ('iPhone 13','Pixel 7'):
        pg=page(dev); E(pg, QUIET); E(pg, LATE)
        fit=E(pg, r'''()=>{fitCamera(true);const c=scene.cam;c.fly=null;c.vx=c.vy=0;scene._dcT=-1;for(let k=0;k<6;k++) stepScene(1/30);
          const i=ydInfo();return {on:i.on,n:i.n,calm:dcOn(),w:scene.w};}''')
        ok(fit['calm'] and fit['on'] is False and fit['n']==0, f"{dev}: late-game fit skips the yard props ({fit})")
        pt=E(pg, r'''()=>{const L=LOTS.atelier,p=P(L.ci,L.cj,16),c=scene.cam;c.fly=null;c.vx=c.vy=0;c.z=c.tz=Math.min(c.maxZ,1.55);c.x=c.tx=p[0];c.y=c.ty=p[1]-30;
          for(let k=0;k<4;k++) stepScene(1/30);const s=w2s(p[0],p[1]);return {x:s[0],y:s[1],h:innerHeight};}''')
        if pt['y']>pt['h']*0.62:
            E(pg, r'''()=>{const c=scene.cam;c.y-=36;c.ty=c.y;}''')
            paint(pg, 2)
            pt=E(pg, r'''()=>{const L=LOTS.atelier,p=P(L.ci,L.cj,16),s=w2s(p[0],p[1]);return {x:s[0],y:s[1],h:innerHeight};}''')
        touch_at(pg, pt['x'], pt['y']); paint(pg, 2)
        opened=E(pg,'TT.curSheet')=='bld' and E(pg,'TT.sheetBld')=='atelier'
        if not opened:
            pg.evaluate("""(xy)=>{const c=document.getElementById('scene');const o={bubbles:true,cancelable:true,clientX:xy[0],clientY:xy[1],pointerId:1,pointerType:'touch',isPrimary:true,button:0,buttons:1};c.dispatchEvent(new PointerEvent('pointerdown',o));c.dispatchEvent(new PointerEvent('pointerup',Object.assign({},o,{buttons:0})));}""", [pt['x'], pt['y']])
            paint(pg, 2)
            opened=E(pg,'TT.curSheet')=='bld' and E(pg,'TT.sheetBld')=='atelier'
        ok(opened, f"{dev}: touch opens the atelier ({E(pg,'TT.sheetBld')})")
        if dev=='iPhone 13':
            E(pg, r'''()=>{closeSheet();fitCamera(true);const c=scene.cam;c.fly=null;TT.setClock&&TT.setClock(10*60);}''')
            paint(pg, 6); shot_clean(pg)
            pg.screenshot(path=shot_path('mobile.png'))
            ok(os.path.getsize(shot_path('mobile.png'))>8000, 'mobile shot was written')
        pg.close()
    ok(not errs, f"no console errors ({errs[:4]})")
    ok(not missing, f"no missing files ({missing[:3]})")
    b.close()
print(f"\n{'ALL PASS' if not FAILS else str(len(FAILS))+' FAIL'}")
sys.exit(1 if FAILS else 0)
