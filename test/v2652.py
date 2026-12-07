# v2.65.2: scene labels no longer cover each other.
# A late-game factory at the desktop fit view (1280x800) and at the phone fit zoom
# has no overlapping scene-label boxes. Level tags stay readable on desktop.
# A tap on a building still opens its sheet. Frame cost stays within 20% + 1 ms of v2.65.1.
# The opening script matches v2.65.1. Older saves load. Logs stay unsellable.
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
OLD=BASE+'releases/v2.65.1/index.html'
CLEAR='if(!sessionStorage.getItem("_c")){sessionStorage.setItem("_c","1");try{localStorage.clear()}catch(e){}}'
SEED='(()=>{let s=2652;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};})();'
QUIET=r'''()=>{S.events=[];S.nextEvent=1e15;S.fires={};S.fireCool=1e15;if(S.orders){S.orders.next=1e15;S.orders.chNext=1e15;S.orders.offers=[];S.orders.acts=[];}if(S.mish)S.mish.next=1e15;S.prefs.autoFocus=false;if(S.ob)S.ob.st="skip";if(S.wx){S.wx.w="clear";S.wx.next=1e15;}if(typeof ntClear==="function")ntClear();window.toast=()=>{};window.save=()=>{};window.sfx=()=>{};document.querySelectorAll(".toast,.confetti,.modal-bg").forEach(e=>e.remove());const f=document.getElementById("fxLayer");if(f)f.innerHTML="";if(scene.particles)scene.particles.length=0;if(scene.floats)scene.floats.length=0;}'''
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
# Late factory with a status chip on every fed building, and the campus still unbuilt so its tags show.
LATE=r'''()=>{window.toast=()=>{};window.save=()=>{};window.sfx=()=>{};if(S.ob)S.ob.st="skip";
  S.coins=1e16;S.totalEarned=1e16;S.premium.lvl=2;
  for(const b of BUILDINGS) if(!b.tech) TT.buyBuilding(b.id,10);
  TT.buyCollector("lumberjack",30);M=computeMods();
  S.events=[];S.nextEvent=1e15;S.fires={};S.fireCool=1e15;
  if(S.orders){S.orders.next=1e15;S.orders.chNext=1e15;S.orders.offers=[];S.orders.acts=[];}
  if(S.mish)S.mish.next=1e15;S.prefs.autoFocus=false;S.prefs.dcAll=false;
  if(S.wx){S.wx.w="clear";S.wx.next=1e15;}
  if(typeof ntClear==="function")ntClear();
  document.querySelectorAll(".toast,.confetti,.modal-bg").forEach(e=>e.remove());
  for(const b of BUILDINGS){const st=S.buildings[b.id];if(!st.lvl||!st.on) continue;const k=Object.keys(b.inp)[0];if(!k) continue;
    bstat[b.id]={f:0.21,fs:0.21,lim:k,speed:40,full:false};}
  if(S.daily){S.daily.offers=[{id:1},{id:2},{id:3}];S.daily.active=[];S.daily.next=1e15;}
  return true;}'''
LABELS=r'''()=>{fitCamera(true);if(scene.particles)scene.particles.length=0;if(scene.floats)scene.floats.length=0;
  document.querySelectorAll(".toast,.confetti").forEach(e=>e.remove());
  for(let k=0;k<8;k++) stepScene(1/30);
  const boxes=(scene.lbBoxes||[]).filter(b=>b&&b.w>1&&b.h>1);
  const hits=[];
  for(let i=0;i<boxes.length;i++) for(let j=i+1;j<boxes.length;j++){
    const a=boxes[i],b=boxes[j];
    const iw=Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x);
    const ih=Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y);
    if(iw>0.5&&ih>0.5) hits.push(a.t+" ∩ "+b.t);}
  const missing=[];
  for(const b of BUILDINGS){if(b.tech||!S.buildings[b.id].lvl) continue;if(b.premium&&!(S.premium&&S.premium.lvl)) continue;
    const L=LOTS[b.id];if(!L||!L.top) continue;const s=w2s(L.top[0],L.top[1]);
    if(s[0]<36||s[0]>scene.w-36||s[1]<36||s[1]>scene.h-36) continue;
    const lv="Lv "+S.buildings[b.id].lvl;
    const near=boxes.some(r=>r.t&&r.t.indexOf(lv)>=0&&Math.hypot(r.x+r.w/2-s[0],r.y+r.h/2-s[1])<280);
    if(!near) missing.push(b.id);}
  const texts=boxes.map(b=>b.t);
  const chips=texts.filter(t=>/\d+%/.test(t)).length;
  return {n:boxes.length,hits:hits.slice(0,8),nh:hits.length,missing,chips,dc:!!dcOn(),
    research:texts.filter(t=>/Research Plywood Mill|Research Toy Workshop|Research Lab|daily contract/.test(t)),
    lv:texts.filter(t=>/^Lv |🔬 Lv |🪵 Lv /.test(t)||/ Lv \d/.test(t)).length};}'''
def frame_ms(pg):
    return E(pg, r'''()=>{const med=a=>{const b=a.slice().sort((x,y)=>x-y);return b[b.length>>1];};
      const [i,j]=uvIJ(46,-21),p=P(i,j,16),c=scene.cam;
      c.fly=null;c.vx=c.vy=0;c.z=c.tz=1.15;c.x=c.tx=p[0];c.y=c.ty=p[1];if(typeof gfxSet==="function")gfxSet("high");
      for(let k=0;k<20;k++) stepScene(1/30);
      const a=[];for(let k=0;k<18;k++){const t0=performance.now();stepScene(1/30);a.push(performance.now()-t0);}
      return {med:med(a),lb:scene.lbMs||0};}''')
def crunch(path):
    from PIL import Image
    im=Image.open(path).convert('RGB')
    for colors in (192,128,96,64):
        q=im.quantize(colors=colors, method=Image.Quantize.MEDIANCUT)
        q.save(path, optimize=True)
        if os.path.getsize(path)<380000: break
    return os.path.getsize(path)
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
    ok(ver(re.search(r"timber-tycoon-v([\d.]+)", sw).group(1))>=(2,65,2), 'service worker cache is 2.65.2 or newer')
    pg=page(); E(pg, QUIET)
    ok(ver(E(pg,'TT.VERSION'))>=(2,65,2), f"VERSION is 2.65.2 or newer ({E(pg,'TT.VERSION')})")
    ok(E(pg,'typeof lbFlush==="function"&&typeof bldSlots==="function"'), 'the label pass is loaded')
    # desktop late game
    E(pg, QUIET); E(pg, LATE)
    r=E(pg, LABELS)
    ok(r['nh']==0, f"desktop: no scene labels overlap ({r['nh']}: {r['hits']})")
    ok(not r['missing'] and r['lv']>=8, f"desktop: level tags stay on screen ({r['missing']}, {r['lv']} tags)")
    ok(r['chips']>=6, f"desktop: status chips stay readable ({r['chips']})")
    ok(sum(1 for t in r['research'] if 'Plywood' in t or 'Toy' in t or 'daily' in t)>=3, f"desktop: campus and contract labels stay ({r['research']})")
    ok(r['dc'] is False, 'desktop fit is not the phone calm mode')
    # a click still opens the building under the label
    pt=E(pg, r'''()=>{const L=LOTS.carpentry,p=P(L.ci,L.cj,18),c=scene.cam;c.fly=null;c.vx=c.vy=0;c.z=c.tz=Math.min(c.maxZ,1.6);c.x=c.tx=p[0];c.y=c.ty=p[1];
      for(let k=0;k<3;k++) stepScene(1/30);const s=w2s(p[0],p[1]);return {x:s[0],y:s[1]};}''')
    pg.mouse.click(pt['x'], pt['y']); paint(pg, 2)
    ok(E(pg,'TT.curSheet')=='bld' and E(pg,'TT.sheetBld')=='carpentry', f"desktop click opens the carpentry ({E(pg,'TT.sheetBld')})")
    E(pg, 'closeSheet()'); E(pg, QUIET); E(pg, LATE); E(pg, 'fitCamera(true)')
    paint(pg, 3); E(pg, QUIET); paint(pg, 2)
    pg.screenshot(path=shot_path('desktop.png'))
    pg.close()
    # frame cost against the v2.65.1 snapshot
    pg=page(); E(pg, QUIET); E(pg, LATE)
    new=frame_ms(pg); pg.close()
    pg=page(url=OLD); E(pg, QUIET); E(pg, LATE)
    old=frame_ms(pg); pg.close()
    ok(new['med']<=old['med']*1.2+1.0, f"frame cost {new['med']:.2f} ms vs v2.65.1 {old['med']:.2f} ms (layout {new['lb']:.2f} ms)")
    # opening script
    pg=page(); e_new=E(pg, EARLY); pg.close()
    pg=page(url=OLD); e_old=E(pg, EARLY); pg.close()
    ok(e_new[5] is False and e_old[5] is False and e_new[1:]==e_old[1:] and near(e_new[0], e_old[0], 1e-6), f"opening script matches v2.65.1 ({e_new[0]:.4f} vs {e_old[0]:.4f})")
    # saves
    for ver_s, saw in (('2.65.1', 7), ('2.64.2', 7), ('2.63', 5), ('2.24', 3)):
        body={'version':ver_s,'coins':42000,'res':{'logs':12,'planks':3},'buildings':{'sawmill':{'lvl':saw,'on':True}}}
        raw=json.dumps(json.dumps(body))
        pg=page(init='localStorage.setItem("timberTycoon_save_v1",'+raw+');')
        r=E(pg, r'''()=>{let s=0;for(let k=0;k<3;k++){S.forest.m=1e6;tick(1,false);s+=S.coins;}
          return {v:S.version,saw:S.buildings.sawmill.lvl,logs:canSell("logs"),ok:isFinite(S.coins)&&s>0};}''')
        ok(r['ok'] and ver(r['v'])>=(2,65,2) and r['saw']==saw and r['logs'] is False, f"{ver_s} save loads ({r})")
        pg.close()
    # phones: fit zoom has no overlapping labels, and a touch still opens a building
    for dev in ('iPhone 13','Pixel 7'):
        pg=page(dev); E(pg, QUIET); E(pg, LATE)
        r=E(pg, LABELS)
        ok(r['dc'] is True, f"{dev}: late game at fit zoom is calm")
        ok(r['nh']==0, f"{dev}: no scene labels overlap ({r['nh']}: {r['hits']})")
        pt=E(pg, r'''()=>{closeSheet&&closeSheet();const L=LOTS.sawmill,p=P(L.ci,L.cj,18),c=scene.cam;c.fly=null;c.vx=c.vy=0;c.z=c.tz=Math.min(c.maxZ,1.6);c.x=c.tx=p[0];c.y=c.ty=p[1]-20;
          for(let k=0;k<3;k++) stepScene(1/30);const s=w2s(p[0],p[1]);return {x:s[0],y:s[1],h:innerHeight};}''')
        if pt['y']>pt['h']*0.72:
            E(pg, r'''()=>{const c=scene.cam;c.y-=50;c.ty=c.y;}''')
            paint(pg, 1)
            pt=E(pg, r'''()=>{const L=LOTS.sawmill,p=P(L.ci,L.cj,18),s=w2s(p[0],p[1]);return {x:s[0],y:s[1],h:innerHeight};}''')
        touch_at(pg, pt['x'], pt['y']); paint(pg, 2)
        opened=E(pg,'TT.curSheet')=='bld' and E(pg,'TT.sheetBld')=='sawmill'
        if not opened:
            pg.evaluate("""(xy)=>{const c=document.getElementById('scene');const o={bubbles:true,cancelable:true,clientX:xy[0],clientY:xy[1],pointerId:1,pointerType:'touch',isPrimary:true,button:0,buttons:1};c.dispatchEvent(new PointerEvent('pointerdown',o));c.dispatchEvent(new PointerEvent('pointerup',Object.assign({},o,{buttons:0})));}""", [pt['x'], pt['y']])
            paint(pg, 2)
            opened=E(pg,'TT.curSheet')=='bld' and E(pg,'TT.sheetBld')=='sawmill'
        ok(opened, f"{dev}: touch opens the sawmill ({E(pg,'TT.sheetBld')})")
        if dev=='iPhone 13':
            E(pg, 'closeSheet()'); E(pg, QUIET); E(pg, LATE); E(pg, 'fitCamera(true)')
            paint(pg, 3); E(pg, QUIET); paint(pg, 2)
            pg.screenshot(path=shot_path('mobile.png'))
        pg.close()
    for name in ('desktop.png','mobile.png'):
        path=shot_path(name)
        n=crunch(path)
        ok(n>8000 and n<400000, f"{name} is {n/1024:.0f} KB")
    ok(not errs, f"no console errors ({errs[:4]})")
    ok(not missing, f"no missing files ({missing[:3]})")
    b.close()
print(f"\n{'ALL PASS' if not FAILS else str(len(FAILS))+' FAIL'}")
sys.exit(1 if FAILS else 0)
