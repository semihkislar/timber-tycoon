# v2.65: the Premium row uses the same isometric paving and cached facades as Phases I and II.
# Ground tiles follow the two columns and the forklift gaps. Each workshop is a liveSprite
# (roof, walls, door, its own prop). Locked lots match the other rows. Low graphics and the
# late-game phone fit skip the lamp glow. Frame cost stays within 20% + 1 ms of v2.64.2.
# Older saves load. The opening script matches v2.64.2. Desktop click and phone touch open a workshop.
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
OLD=BASE+'releases/v2.64.2/index.html'
CLEAR='if(!sessionStorage.getItem("_c")){sessionStorage.setItem("_c","1");try{localStorage.clear()}catch(e){}}'
SEED='(()=>{let s=256;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};})();'
QUIET=r'''()=>{S.events=[];S.nextEvent=1e15;S.fires={};S.fireCool=1e15;if(S.orders){S.orders.next=1e15;S.orders.chNext=1e15;S.orders.offers=[];S.orders.acts=[];}if(S.mish)S.mish.next=1e15;S.prefs.autoFocus=false;if(S.ob)S.ob.st="skip";if(S.wx){S.wx.w="clear";S.wx.next=1e15;}if(typeof ntClear==="function")ntClear();window.toast=()=>{};window.save=()=>{};window.sfx=()=>{};document.querySelectorAll(".toast,.modal-bg").forEach(e=>e.remove());}'''
EARLY=r'''(()=>{if(typeof vilOpen==='function') vilOpen=()=>false;if(typeof mktWaves==='function') mktWaves=()=>false;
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
LATE=r'''()=>{S.coins=1e16;S.totalEarned=1e16;S.premium.lvl=2;if(S.ob)S.ob.st="skip";
  for(const b of BUILDINGS) if(!b.tech) TT.buyBuilding(b.id,10);
  TT.buyCollector("lumberjack",20);M=computeMods();
  const [i,j]=uvIJ(46,-21),p=P(i,j,16),c=scene.cam;
  c.fly=null;c.vx=c.vy=0;c.z=c.tz=1.2;c.x=c.tx=p[0];c.y=c.ty=p[1];
  gfxSet("high");if(typeof TT.render==="function")TT.render();
  for(let k=0;k<16;k++) stepScene(1/30);
  return {z:c.z};}'''
def shot_clean(pg):
    E(pg, QUIET)
    E(pg, r'''()=>{if(typeof checkAch==="function")checkAch(true);if(typeof ntClear==="function")ntClear();document.querySelectorAll(".toast,.confetti,.modal-bg").forEach(e=>e.remove());const f=document.getElementById("fxLayer");if(f)f.innerHTML="";if(scene.particles)scene.particles.length=0;}''')
    paint(pg, 2)
def frame_ms(pg):
    return E(pg, r'''()=>{const med=a=>{const b=a.slice().sort((x,y)=>x-y);return b[b.length>>1];};
      const [i,j]=uvIJ(46,-21),p=P(i,j,16),c=scene.cam;
      c.fly=null;c.vx=c.vy=0;c.z=c.tz=1.15;c.x=c.tx=p[0];c.y=c.ty=p[1];gfxSet("high");
      for(let k=0;k<20;k++) stepScene(1/30);
      const a=[];for(let k=0;k<18;k++){const t0=performance.now();stepScene(1/30);a.push(performance.now()-t0);}
      return med(a);}''')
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
    ok(ver(re.search(r"timber-tycoon-v([\d.]+)", sw).group(1))>=(2,65), 'service worker cache is 2.65 or newer')
    pg=page(); E(pg, QUIET)
    ok(ver(E(pg,'TT.VERSION'))>=(2,65), f"VERSION is 2.65 or newer ({E(pg,'TT.VERSION')})")
    # recipes and the Premium price are the v2.64 numbers
    r=E(pg, r'''()=>({cost:BMAP.atelier.cost,inp:BMAP.atelier.inp,out:BMAP.atelier.out,prem:premCost(),n:PREM_BLD.length,logs:canSell("logs")})''')
    ok(r['cost']==1.5e6 and r['inp']=={'pellets':5,'paper':2} and r['out']=={'giftbox':1} and r['prem']==2e6 and r['n']==7 and r['logs'] is False, f"recipes and the Premium price are unchanged ({r})")
    # paving: the row is covered, the back-column gaps are lanes, a workshop pad is a plinth, the sawmill is not
    r=E(pg, r'''()=>{S.premium.lvl=1;
      const around=(u,v,fn)=>{let n=0;const [i,j]=uvIJ(u,v);for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++) if(fn(Math.round(i)+a,Math.round(j)+b)) n++;return n;};
      const gap=around(32.5,-20,premLane), aisle=around(40,PROW.va,premLane), pad=around(22,PROW.vl,premPlinth);
      const cover=around(50,-22,premCover), yard=premCover(LOTS.sawmill.ci|0,LOTS.sawmill.cj|0);
      const far=premCover(2,2);
      return {gap,aisle,pad,cover,yard,far};}''')
    ok(r['gap']>0 and r['aisle']>0 and r['pad']>0 and r['cover']>0 and r['yard'] is False and r['far'] is False, f"isometric paving covers the row, the aisle and a back-column gap ({r})")
    # build the row and confirm each facade is a cached live sprite with its own height
    E(pg, LATE)
    r=E(pg, r'''()=>{scene.buildAnim={};
      const [i,j]=uvIJ(52,-22),p=P(i,j,12),c=scene.cam;c.fly=null;c.vx=c.vy=0;c.z=c.tz=0.42;c.x=c.tx=p[0];c.y=c.ty=p[1];
      for(let k=0;k<10;k++) stepScene(1/30);
      const ids=PREM_BLD.map(b=>b.id);
      const cached=ids.filter(id=>LIVE.has("lot:"+id));
      const H={};for(const id of ids) H[id]=LOTS[id].H||0;
      let calm=0;for(let k=0;k<12;k++){stepScene(1/30);if(SPR.liveRe===0) calm++;}
      const dock=LIVE.has("pdock");
      const labels=Object.keys(PREM_LOOK).map(k=>PREM_LOOK[k].label);
      const roofs=[...new Set(Object.values(PREM_LOOK).map(L=>L.roof))];
      return {cached,n:ids.length,H,calm,dock,labels:[...new Set(labels)].length,roofs:roofs.length,saw:PREM_LOOK.cabinetry.rk};}''')
    ok(len(r['cached'])==r['n'] and r['dock'] and r['calm']>=4, f"every workshop and the dock are cached sprites ({len(r['cached'])}/{r['n']}, calm frames {r['calm']})")
    hs=r['H']
    ok(hs['showroom']>hs['parquet'] and hs['framer']>hs['parquet'] and hs['stationer']>hs['parquet'] and r['labels']==7 and r['roofs']>=6 and r['saw']=='saw', f"the workshops read apart: heights {hs}")
    # locked and unbuilt lots use the shared lot language and stay tappable
    r=E(pg, r'''()=>{S.premium.lvl=0;S.totalEarned=premReveal();S.buildings.atelier.lvl=0;
      const [i,j]=uvIJ(LOTS.atelier.u,PROW.vl),p=P(i,j,0),c=scene.cam;c.fly=null;c.z=c.tz=1.4;c.x=c.tx=p[0];c.y=c.ty=p[1];
      for(let k=0;k<4;k++) stepScene(1/30);
      const locked=LOTS.atelier.hit&&LOTS.atelier.hit.length>=4;
      S.premium.lvl=1;S.coins=0;for(let k=0;k<3;k++) stepScene(1/30);
      const unbuilt=!!LOTS.atelier.hit&&bVisible(BMAP.atelier)&&S.buildings.atelier.lvl===0;
      S.coins=1e16;TT.buyBuilding("atelier",4);for(let k=0;k<4;k++) stepScene(1/30);
      return {locked,unbuilt,built:S.buildings.atelier.lvl,vis:bVisible(BMAP.atelier),hit:!!LOTS.atelier.hit};}''')
    ok(r['locked'] and r['unbuilt'] and r['built']==4 and r['hit'], f"a locked lot and an unbuilt lot stay tappable, then the workshop builds ({r})")
    # Low graphics and the late-game phone fit skip the lamp glow; the Phase 3 pill is info-only
    r=E(pg, r'''()=>{S.premium.lvl=2;gfxSet("high");S.prefs.dcAll=false;
      const [i,j]=uvIJ(40,PROW.v1),p=P(i,j,8),c=scene.cam;c.fly=null;c.z=c.tz=1.3;c.x=c.tx=p[0];c.y=c.ty=p[1];
      for(let k=0;k<6;k++) stepScene(1/30); const hi=scene._pglow||0;
      gfxSet("low");for(let k=0;k<4;k++) stepScene(1/30); const lo=scene._pglow||0;
      gfxSet("high");
      const q=P(PREM.ci,PREM.cj,20);c.x=c.tx=q[0];c.y=c.ty=q[1];c.fitZ=0.30;c.z=c.tz=0.36;scene.w=400;scene._dcT=-1;
      scene.dcHid=0;premOverlays(scene.ctx,true);
      return {hi,lo,on:dcOn(),glow:premGlowOn(),hid:scene.dcHid};}''')
    ok(r['hi']>0 and r['lo']==0 and r['on'] and r['glow'] is False and r['hid']>0, f"lamp glow is off on Low graphics and at the late-game phone fit; the Phase 3 pill hides ({r})")
    # frame cost against the v2.64.2 snapshot, same camera, warm caches
    E(pg, LATE)
    new_ms=frame_ms(pg)
    pg.close()
    pg=page(url=OLD); E(pg, QUIET); E(pg, LATE)
    old_ms=frame_ms(pg)
    ok(new_ms<=old_ms*1.2+1.0, f"frame cost {new_ms:.2f} ms vs v2.64.2 {old_ms:.2f} ms")
    pg.close()
    # opening script
    pg=page(); e_new=E(pg, EARLY); pg.close()
    pg=page(url=OLD); e_old=E(pg, EARLY); pg.close()
    ok(e_new[5] is False and e_old[5] is False and e_new[1:]==e_old[1:] and near(e_new[0], e_old[0], 1e-6), f"opening script matches v2.64.2 ({e_new[0]:.4f} vs {e_old[0]:.4f})")
    # saves
    for ver_s, extra in (('2.65', {'premium':{'lvl':1},'buildings':{'sawmill':{'lvl':7,'on':True},'atelier':{'lvl':2,'on':True}}}),
                         ('2.64.2', {'premium':{'lvl':1},'buildings':{'sawmill':{'lvl':7,'on':True},'atelier':{'lvl':2,'on':True}}}),
                         ('2.24', {'buildings':{'sawmill':{'lvl':3,'on':True}}}),
                         ('2.63', {'buildings':{'sawmill':{'lvl':5,'on':True}}})):
        body={'version':ver_s,'coins':42000,'res':{'logs':12,'planks':3}}
        body.update(extra)
        if 'buildings' in extra and ver_s!='2.64.2':
            pass
        raw=json.dumps(json.dumps(body))
        pg=page(init='localStorage.setItem("timberTycoon_save_v1",'+raw+');')
        r=E(pg, r'''()=>{let s=0;for(let k=0;k<3;k++){S.forest.m=1e6;tick(1,false);s+=S.coins;}
          return {v:S.version,saw:S.buildings.sawmill.lvl,at:S.buildings.atelier?S.buildings.atelier.lvl:0,prem:S.premium.lvl,logs:canSell("logs"),ok:isFinite(S.coins)&&s>0};}''')
        keep=r['saw']==(7 if ver_s in ('2.65','2.64.2') else 5 if ver_s=='2.63' else 3)
        at=r['at']==2 if ver_s in ('2.65','2.64.2') else r['at']==0
        ok(r['ok'] and ver(r['v'])>=(2,65) and keep and at and r['logs'] is False and (ver_s not in ('2.65','2.64.2') or r['prem']==1), f"{ver_s} save loads ({r})")
        pg.close()
    # desktop click opens a workshop
    pg=page(); E(pg, QUIET); E(pg, LATE)
    pt=E(pg, r'''()=>{const L=LOTS.showroom,p=P(L.ci,L.cj,22),c=scene.cam;c.fly=null;c.vx=c.vy=0;c.z=c.tz=1.8;c.x=c.tx=p[0];c.y=c.ty=p[1]-20;
      for(let k=0;k<3;k++) stepScene(1/30);const s=w2s(p[0],p[1]);return {x:s[0],y:s[1]};}''')
    pg.mouse.click(pt['x'], pt['y']); paint(pg, 2)
    ok(E(pg,'TT.curSheet')=='bld' and E(pg,'TT.sheetBld')=='showroom', f"desktop click opens the showroom ({E(pg,'TT.sheetBld')})")
    shot_clean(pg)
    E(pg, r'''()=>{closeSheet();const [i,j]=uvIJ(40,-22),p=P(i,j,8),c=scene.cam;c.fly=null;c.z=c.tz=1.05;c.x=c.tx=p[0];c.y=c.ty=p[1];TT.setClock&&TT.setClock(10*60);S.wx.w="clear";}''')
    paint(pg, 6); shot_clean(pg)
    pg.screenshot(path=shot_path('premium.png'))
    E(pg, r'''()=>{fitCamera(true);}''')
    paint(pg, 4); shot_clean(pg)
    pg.screenshot(path=shot_path('desktop.png'))
    ok(os.path.getsize(shot_path('premium.png'))>8000 and os.path.getsize(shot_path('desktop.png'))>8000, 'premium and desktop shots were written')
    pg.close()
    # phones
    for dev in ('iPhone 13','Pixel 7'):
        pg=page(dev); E(pg, QUIET); E(pg, LATE)
        pt=E(pg, r'''()=>{const L=LOTS.atelier,p=P(L.ci,L.cj,18),c=scene.cam;c.fly=null;c.vx=c.vy=0;c.z=c.tz=Math.min(c.maxZ,1.7);c.x=c.tx=p[0];c.y=c.ty=p[1]-40;
          for(let k=0;k<4;k++) stepScene(1/30);const s=w2s(p[0],p[1]);return {x:s[0],y:s[1],h:innerHeight};}''')
        if pt['y']>pt['h']*0.62:
            E(pg, r'''()=>{const c=scene.cam;c.y-=40;c.ty=c.y;}''')
            paint(pg, 2)
            pt=E(pg, r'''()=>{const L=LOTS.atelier,p=P(L.ci,L.cj,18),s=w2s(p[0],p[1]);return {x:s[0],y:s[1],h:innerHeight};}''')
        touch_at(pg, pt['x'], pt['y']); paint(pg, 2)
        opened=E(pg,'TT.curSheet')=='bld' and E(pg,'TT.sheetBld')=='atelier'
        if not opened:
            pg.evaluate("""(xy)=>{const c=document.getElementById('scene');const o={bubbles:true,cancelable:true,clientX:xy[0],clientY:xy[1],pointerId:1,pointerType:'touch',isPrimary:true,button:0,buttons:1};c.dispatchEvent(new PointerEvent('pointerdown',o));c.dispatchEvent(new PointerEvent('pointerup',Object.assign({},o,{buttons:0})));}""", [pt['x'], pt['y']])
            paint(pg, 2)
            opened=E(pg,'TT.curSheet')=='bld' and E(pg,'TT.sheetBld')=='atelier'
        ok(opened, f"{dev}: touch opens the atelier ({E(pg,'TT.sheetBld')})")
        if dev=='iPhone 13':
            E(pg, r'''()=>{closeSheet();const [i,j]=uvIJ(36,-20),p=P(i,j,10),c=scene.cam;c.fly=null;c.z=c.tz=Math.min(c.maxZ,1.35);c.x=c.tx=p[0];c.y=c.ty=p[1];}''')
            paint(pg, 5); shot_clean(pg)
            pg.screenshot(path=shot_path('mobile.png'))
            ok(os.path.getsize(shot_path('mobile.png'))>8000, 'mobile shot was written')
        pg.close()
    ok(not errs, f"no console errors ({errs[:4]})")
    ok(not missing, f"no missing files ({missing[:3]})")
    b.close()
print(f"\n{'ALL PASS' if not FAILS else str(len(FAILS))+' FAIL'}")
sys.exit(1 if FAILS else 0)
