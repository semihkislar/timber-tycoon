# v2.62: research specialist capstones. One pick per branch once Tier V is open and that
# branch's Tier V node is researched. First pick is free, a switch costs RP, Replant clears
# the picks. Early game matches v2.61. Forest value ×1 / ×50 / ×675. Old and damaged saves.
from playwright.sync_api import sync_playwright
import os, sys, json, re, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _server import URL, BASE, ROOT, ver
from _pace import ready, paint, touch_at, STOP
from shots import shot_path, highlight_path
FAILS=[]
def ok(c, msg):
    print(('PASS ' if c else 'FAIL ')+msg, flush=True)
    if not c: FAILS.append(msg)
def E(pg, js, arg=None):
    return pg.evaluate(js) if arg is None else pg.evaluate(js, arg)
def near(a, b, rel=1e-6, abs_=1e-6):
    return abs(a-b)<=abs_+rel*max(abs(a), abs(b), 1)
OLD=BASE+'releases/v2.61/index.html'
CLEAR='if(!sessionStorage.getItem("_c")){sessionStorage.setItem("_c","1");try{localStorage.clear()}catch(e){}}'
SEED='(()=>{let s=262;Math.random=()=>{s=(s*1103515245+12345)%2147483648;return s/2147483648;};})();'
QUIET=r'''()=>{S.events=[];S.nextEvent=1e15;S.fires={};S.fireCool=1e15;if(S.orders){S.orders.next=1e15;S.orders.offers=[];S.orders.acts=[];}if(S.mish)S.mish.next=1e15;S.prefs.autoFocus=false;if(S.ob)S.ob.st="skip";if(S.wx){S.wx.w="clear";S.wx.next=1e15;}if(typeof ntClear==="function")ntClear();window.toast=()=>{};window.save=()=>{};window.sfx=()=>{};document.querySelectorAll(".toast,.modal-bg,.confetti").forEach(e=>e.remove());}'''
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
LOGIC=r'''()=>{
  window.toast=()=>{}; window.save=()=>{}; window.sfx=()=>{};
  const N=CAPN;
  const rel=(a,b)=>Math.abs(a-b)<=1e-8+1e-8*Math.max(Math.abs(a),Math.abs(b),1);
  function snap(){
    M=computeMods();
    return {bld:M.bldAll, lab:M.lab, labSpd:M.bld.lab*M.bldAll, off:M.offH,
      col:M.colAll, yld:M.yield, grow:M.grow,
      saw:M.bld.sawmill, ply:M.bld.plymill, car:M.bld.carpentry, press:M.bld.panelpress,
      plank:price('planks'), lux:price('luxfurn'), toy:price('toys'), chair:price('chairs'),
      log:price('logs'), paper:price('paper'),
      ord:M.orderPay, trade:M.trade, trip:M.tripSpd,
      sell:canSell('logs'), sale:saleValue('logs')};
  }
  function quiet(){S.events=[];S.nextEvent=1e15;if(S.wx){S.wx.w='clear';S.wx.next=1e15;}if(S.mish)S.mish.next=1e15;}
  function arm(nodes){
    quiet(); S.legacy=2500; S.runCS=1; S.buildings.sawmill.lvl=200;
    for(const b of BUILDINGS) if(b.id!=='sawmill') S.buildings[b.id].lvl=0;
    S.research={}; for(const id of nodes) S.research[id]=1;
    S.cap={}; M=computeMods();
  }
  function ratios(node, pick){
    arm([node]); const base=snap(); S.cap={}; S.cap[CAPMAP[pick].b]=pick; const on=snap();
    const r={};
    for(const k of ['bld','lab','labSpd','col','yld','grow','saw','ply','car','press','plank','lux','toy','chair','log','paper','ord','trade','trip']) r[k]=on[k]/base[k];
    r.off=on.off-base.off; r.sell=on.sell; r.sale=on.sale; r.logSame=rel(on.log, base.log);
    return r;
  }
  arm([]); const bare=snap();
  S.cap={sci:'field',for:'clear',mil:'volume',cra:'run',log:'desk'}; const blocked=snap();
  const noGate=rel(blocked.bld,bare.bld)&&rel(blocked.lab,bare.lab)&&rel(blocked.col,bare.col);
  S.legacy=2499; S.buildings.sawmill.lvl=200; S.research={unified:1}; S.cap={}; const lowBase=snap();
  S.cap={sci:'field'}; const lowOn=snap();
  const lowOk=rel(lowOn.bld,lowBase.bld)&&rel(lowOn.lab,lowBase.lab);
  S.legacy=2500; S.buildings.sawmill.lvl=199; S.cap={}; const lvBase=snap();
  S.cap={sci:'field'}; const lvOn=snap();
  const lvOk=rel(lvOn.bld,lvBase.bld)&&rel(lvOn.lab,lvBase.lab);
  S.buildings.sawmill.lvl=200; S.research={}; S.cap={sci:'field'}; const noNode=snap();
  const noNodeOk=rel(noNode.bld,bare.bld)&&rel(noNode.lab,bare.lab);
  S.research={unified:1}; S.cap={}; const nodeOnly=snap();
  S.cap={sci:'nope'}; const badId=snap();
  const badOk=rel(badId.bld,nodeOnly.bld)&&rel(badId.lab,nodeOnly.lab);
  const picks={
    field:ratios('unified','field'), archive:ratios('unified','archive'),
    clear:ratios('eternal','clear'), stand:ratios('eternal','stand'),
    volume:ratios('zerowaste','volume'), grade:ratios('zerowaste','grade'),
    run:ratios('heritage','run'), edition:ratios('heritage','edition'),
    desk:ratios('exchange','desk'), house:ratios('exchange','house')
  };
  arm(['unified','eternal','zerowaste','heritage','exchange']);
  const done5=resDone();
  const cost5=capSwapCost();
  const expect5=Math.round(CAP_BASE*TIER_K[5]*(1+RES_GROW*resDone()));
  S.rp=100000; const rp0=S.rp;
  S.legacy=0; const gated=!capPick('sci','field') && capOf('sci')===null && S.rp===rp0;
  S.legacy=2500;
  const free=capPick('sci','field') && capOf('sci')==='field' && S.rp===rp0;
  const same=!capPick('sci','field') && S.rp===rp0;
  const wrong=!capPick('sci','clear') && capOf('sci')==='field';
  S.rp=cost5-1; const poor=!capPick('sci','archive') && capOf('sci')==='field' && S.rp===cost5-1;
  S.rp=cost5; const swapped=capPick('sci','archive') && capOf('sci')==='archive' && S.rp===0;
  const oneSlot=S.cap.sci==='archive' && Object.keys(S.cap).length===1;
  for(const n of RNODES) if(!n.rep) S.research[n.id]=1;
  const costAll=capSwapCost();
  const expectAll=Math.round(CAP_BASE*TIER_K[5]*(1+RES_GROW*resDone()));
  const t5=rpCost(RNMAP.unified);
  const cap1=!!(S.ach&&S.ach.cap1), cap5before=!!(S.ach&&S.ach.cap5);
  S.cap={sci:'archive',for:'clear',mil:'grade',cra:'edition',log:'house'};
  S.totalEarned=1e12; S.runCS=1; S.coins=0;
  const did=doPrestige()===true;
  const cleared=!capOf('sci') && !capOf('for') && !capOf('mil') && !capOf('cra') && !capOf('log');
  const kept=!!(S.research&&S.research.unified&&S.research.eternal&&S.research.zerowaste&&S.research.heritage&&S.research.exchange);
  const notReady=!capReady('sci') && S.buildings.sawmill.lvl===0;
  const trophyKept=!!(S.ach&&S.ach.cap1);
  S.buildings.sawmill.lvl=200;
  const again=capReady('sci') && capPick('sci','field') && capOf('sci')==='field';
  capPick('for','stand'); capPick('mil','volume'); capPick('cra','run'); capPick('log','desk');
  const five=capCount()===5 && !!(S.ach&&S.ach.cap5);
  const ids=RBRANCH.map(b=>capOf(b.id));
  const fv={};
  for(const scale of [1,50,675]){
    S.runCS=scale; S.legacy=2500; S.buildings.sawmill.lvl=200;
    S.research={unified:1,eternal:1,zerowaste:1,heritage:1,exchange:1};
    S.cap={}; for(const c of COLLECTORS) S.collectors[c.id]=0;
    S.res.logs=0; S.coins=0; quiet(); M=computeMods(); const base=snap();
    S.cap={sci:'field',for:'clear',mil:'volume',cra:'run',log:'desk'}; M=computeMods(); const on=snap();
    const logs0=S.res.logs, coins0=S.coins; tick(2,false);
    const r={};
    for(const k of ['bld','lab','labSpd','col','yld','grow','saw','ply','car','plank','lux','toy','chair','log','ord','trade','trip']) r[k]=on[k]/base[k];
    r.sawCost=bulkCost(BMAP.sawmill.cost,BMAP.sawmill.scale,0,1);
    r.swap=capSwapCost(); r.pay=ordPay(20,'planks',180,1.5,2.5,.15);
    r.sell=canSell('logs'); r.sale=saleValue('logs'); r.dLogs=S.res.logs-logs0; r.dCoins=S.coins-coins0; r.cs=cs();
    fv[scale]=r;
  }
  const desc={}; for(const c of CAPS) desc[c.id]=c.d;
  const nodes={}; for(const b of RBRANCH) nodes[b.id]=capNode(b.id)&&capNode(b.id).id;
  return {N, noGate, lowOk, lvOk, noNodeOk, badOk,
    picks, done5, cost5, expect5, free, same, wrong, poor, swapped, oneSlot, gated,
    costAll, expectAll, t5, cap1, cap5before, did, cleared, kept, notReady, trophyKept, again, five, ids, fv, desc, nodes,
    sell:canSell('logs')};
}'''
def save_init(body):
    raw=json.dumps(json.dumps(body))
    return 'localStorage.setItem("timberTycoon_save_v1",'+raw+');'
def shot_clean(pg):
    E(pg, QUIET)
    paint(pg, 2)
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]; missing=[]
    def page(dev=None, init=CLEAR, url=URL, vp=None):
        if dev:
            d=dict(p.devices[dev]); d.pop('default_browser_type', None)
            ctx=b.new_context(**d, service_workers='block')
        else:
            ctx=b.new_context(viewport=vp or {'width':1280,'height':800}, service_workers='block')
        ctx.add_init_script(SEED+STOP+init); pg=ctx.new_page()
        pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('response', lambda r: missing.append(r.url) if r.status>=400 and 'favicon' not in r.url else None)
        pg.goto(url); ready(pg); return pg
    pg=page(); E(pg, QUIET)
    ok(ver(E(pg,'TT.VERSION'))>=(2,62), f"VERSION is 2.62 or newer ({E(pg,'TT.VERSION')})")
    ok(E(pg,"document.getElementById('verBadge').textContent")=='v'+E(pg,'TT.VERSION'), 'verBadge shows the current version')
    ok(E(pg,"document.getElementById('footerVer').textContent")=='v'+E(pg,'TT.VERSION'), 'footer shows the current version')
    sw=open(os.path.join(ROOT,'sw.js'), encoding='utf-8').read()
    m=re.search(r"timber-tycoon-v([\d.]+)", sw)
    ok(m and ver(m.group(1))>=(2,62), 'service-worker cache is timber-tycoon-v2.62 or newer')
    ok(E(pg,'canSell("logs")') is False and E(pg,'sellAll("logs")')==0, 'logs stay unsellable')
    r=E(pg, LOGIC)
    N=r['N']
    ok(r['noGate'] and r['lowOk'] and r['lvOk'] and r['noNodeOk'] and r['badOk'],
       'no effect without Tier V, the Tier V node, and a real pick')
    ok(r['nodes']=={'sci':'unified','for':'eternal','mil':'zerowaste','cra':'heritage','log':'exchange'}, f"each branch's Tier V node is the gate ({r['nodes']})")
    P=r['picks']
    def ratio(name, key, exp, msg):
        ok(near(P[name][key], exp), f"{msg} ({P[name][key]} vs {exp})")
    ratio('field','bld', N['fast'], 'Field Trials workshops')
    ratio('field','lab', N['rp'], 'Field Trials research points')
    ratio('field','labSpd', 1, 'Field Trials leaves the lab\'s paper use')
    ratio('field','off', 0, 'Field Trials adds no offline hours')
    ratio('field','col', 1, 'Field Trials does not copy the forestry bonus')
    ratio('archive','bld', N['slow'], 'Archive Shift workshops')
    ratio('archive','lab', N['fast'], 'Archive Shift research points')
    ratio('archive','labSpd', 1, 'Archive Shift leaves the lab\'s paper use')
    ratio('archive','off', N['off'], 'Archive Shift offline hours')
    ratio('clear','col', N['col'], 'Clear Cut collectors')
    ratio('clear','yld', N['yld'], 'Clear Cut tree yield')
    ratio('clear','grow', N['growDn'], 'Clear Cut sapling growth')
    ratio('stand','grow', N['growUp'], 'Standing Timber saplings')
    ratio('stand','col', N['ease'], 'Standing Timber collectors')
    ratio('stand','yld', 1, 'Standing Timber does not stack a second yield bonus')
    ratio('stand','plank', N['timber'], 'Standing Timber phase 1–2 prices')
    ratio('stand','lux', 1, 'Standing Timber leaves premium prices')
    ratio('stand','log', 1, 'Standing Timber does not price logs')
    ratio('volume','saw', N['mill'], 'High Volume primary mills')
    ratio('volume','ply', 1, 'High Volume leaves the Plywood Mill')
    ratio('volume','plank', N['millP'], 'High Volume mill prices')
    ratio('volume','lux', 1, 'High Volume leaves premium prices')
    ratio('grade','saw', N['millS'], 'Finish Grade primary mills')
    ratio('grade','plank', N['grade'], 'Finish Grade mill prices')
    ratio('grade','ply', 1, 'Finish Grade leaves the Plywood Mill')
    ratio('run','car', N['craft'], 'Production Run craft workshops')
    ratio('run','press', N['craft'], 'Production Run includes the Panel Press')
    ratio('run','lux', N['luxDn'], 'Production Run premium and tech prices')
    ratio('run','plank', 1, 'Production Run leaves mill prices')
    ratio('edition','car', N['craftS'], 'Atelier Edition craft workshops')
    ratio('edition','lux', N['lux'], 'Atelier Edition premium prices')
    ratio('edition','toy', N['lux'], 'Atelier Edition tech prices')
    ratio('edition','chair', 1, 'Atelier Edition leaves ordinary goods')
    ratio('desk','ord', N['ord'], 'Bulk Desk orders')
    ratio('desk','trade', N['tr'], 'Bulk Desk trade payouts')
    ratio('desk','trip', N['trip'], 'Bulk Desk trip time')
    ratio('desk','plank', N['street'], 'Bulk Desk street prices')
    ratio('desk','log', 1, 'Bulk Desk does not price logs')
    ratio('house','plank', N['bout'], 'Boutique House street prices')
    ratio('house','lux', N['bout'], 'Boutique House premium prices')
    ratio('house','ord', N['ordDn'], 'Boutique House orders')
    ratio('house','trade', N['trDn'], 'Boutique House trade payouts')
    ratio('house','trip', 1, 'Boutique House does not speed trips')
    ratio('house','log', 1, 'Boutique House does not price logs')
    for name in P:
        ok(P[name]['sell'] is False and P[name]['sale']==0 and P[name]['logSame'], f'{name} still cannot sell logs')
    ok(r['gated'] and r['free'] and r['same'] and r['wrong'] and r['poor'] and r['swapped'] and r['oneSlot'],
       f"first pick is free, the other pick replaces it, a short RP wallet cannot switch ({r['free']}, {r['swapped']}, {r['poor']})")
    ok(r['cost5']==r['expect5'] and r['done5']==5 and r['costAll']==r['expectAll'] and r['costAll']*20<r['t5'],
       f"switch cost uses the research formula and stays far below a Tier V node ({r['cost5']}, {r['costAll']}, {r['t5']})")
    ok(r['cap1'] and not r['cap5before'] and r['did'] and r['cleared'] and r['kept'] and r['notReady'] and r['trophyKept'] and r['again'] and r['five'],
       f"Replant clears the picks, keeps the nodes, and a new pick is allowed once a line is Lv 200 ({r['cleared']}, {r['kept']}, {r['again']}, {r['five']}, {r['ids']})")
    ok(len(set(r['ids']))==5, f'one capstone per branch ({r["ids"]})')
    fv=r['fv']
    a,mid,late=fv['1'],fv['50'],fv['675']
    for key,exp,label in (
        ('bld',N['fast'],'workshops'),('lab',N['rp'],'research points'),('labSpd',1,'lab paper use'),
        ('col',N['col'],'collectors'),('yld',N['yld'],'yield'),('grow',N['growDn'],'growth'),
        ('saw',N['mill'],'mills'),('ply',1,'plywood mill'),('car',N['craft'],'craft'),
        ('plank',N['millP']*N['street'],'plank price'),('lux',N['luxDn']*N['street'],'luxury price'),
        ('chair',N['street'],'chair price'),('log',1,'log sticker'),
        ('ord',N['ord'],'orders'),('trade',N['tr'],'trade'),('trip',N['trip'],'trips')):
        ok(near(a[key], exp) and near(mid[key], exp) and near(late[key], exp),
           f'{label} is the same multiplier at ×1, ×50 and ×675 ({a[key]}, {mid[key]}, {late[key]})')
    ok(near(mid['sawCost']/a['sawCost'], 50) and near(late['sawCost']/a['sawCost'], 675),
       f'sawmill cost still follows forest value ({a["sawCost"]}, {mid["sawCost"]}, {late["sawCost"]})')
    ok(a['swap']==mid['swap']==late['swap']==r['cost5'], f'switch cost is Research Points, the same at every forest value ({a["swap"]})')
    ok(a['pay']>=50 and mid['pay']>=50*50 and late['pay']>=50*675 and a['sell'] is False and mid['sale']==0 and late['sale']==0,
       f'order pay keeps the forest-value floor and logs stay unsellable ({a["pay"]}, {mid["pay"]}, {late["pay"]})')
    ok(a['dLogs']==0 and mid['dLogs']==0 and late['dLogs']==0 and abs(a['dCoins'])<1e-6 and abs(mid['dCoins'])<1e-6 and abs(late['dCoins'])<1e-6,
       f'capstones grant no flat logs or coins ({a["dLogs"]}, {a["dCoins"]}, {late["dLogs"]})')
    D=r['desc']
    ok('×1.25' in D['field'] and '×0.80' in D['field'] and '+2 h' in D['archive'] and '×0.88' in D['archive'], f"science text matches the numbers ({D['field']})")
    ok('×1.25' in D['clear'] and '×0.85' in D['clear'] and 'not logs' in D['stand'], f"forestry text names the trade-off ({D['stand']})")
    ok('×1.20' in D['volume'] and '×0.90' in D['volume'] and '×1.25' in D['grade'], 'milling text matches the numbers')
    ok('×1.25' in D['run'] and '×0.90' in D['run'] and '×1.25' in D['edition'], 'craft text matches the numbers')
    ok('15% faster' in D['desk'] and '×0.90' in D['desk'] and '×1.25' in D['house'] and '×0.85' in D['house'], f"trade text matches the numbers ({D['desk']})")
    pg.close()
    # opening minutes match v2.61
    pg=page(); e_new=E(pg, EARLY); pg.close()
    pg=page(url=OLD); e_old=E(pg, EARLY); pg.close()
    ok(e_new[5] is False and e_old[5] is False and e_new[1:]==e_old[1:] and near(e_new[0], e_old[0]),
       f'opening script matches v2.61 ({e_new[0]:.4f} vs {e_old[0]:.4f}, levels {e_new[1:]})')
    # old saves have no picks
    for ver_s, lvl in (('2.61', 8), ('2.60', 7), ('2.55', 6), ('2.39', 4), ('2.24', 3)):
        pg=page(init=save_init({'version':ver_s,'coins':9000,'buildings':{'sawmill':{'lvl':lvl,'on':True}},'res':{'logs':15,'planks':4}}))
        s=E(pg, r'''()=>{let n=0;for(let k=0;k<3;k++){S.forest.m=1e6;tick(1,false);n+=S.coins;} return {v:S.version,saw:S.buildings.sawmill.lvl,logs:canSell("logs"),cap:Object.keys(S.cap||{}).length,ok:isFinite(S.coins)&&n>0};}''')
        ok(s['ok'] and ver(s['v'])>=(2,62) and s['saw']==lvl and s['logs'] is False and s['cap']==0, f'a v{ver_s} save loads with no capstone ({s})')
        pg.close()
    # damaged blocks
    pg=page(init=save_init({'version':'2.61','coins':'lots','cap':'nope','research':None,'legacy':'x',
                            'buildings':{'sawmill':{'lvl':-4,'on':'yes'}},'res':{'logs':-8,'planks':'x'}}))
    d=E(pg, r'''()=>{let n=0;try{for(let k=0;k<3;k++){S.forest.m=1e6;tick(1,false);n+=S.coins;}}catch(e){return {throw:String(e)};}
      return {v:S.version,saw:S.buildings.sawmill.lvl,logs:canSell("logs"),cap:S.cap,ok:isFinite(S.coins)&&n>=0&&S.res.logs>=0};}''')
    ok(d.get('ok') and d['logs'] is False and d['cap']=={} and d['saw']==0, f'a damaged save loads with no picks ({d})')
    pg.close()
    pg=page(init=save_init({'version':'2.60','coins':50,'lastSave':9000000000000,'legacy':2500,'runCS':1,
                            'research':{'unified':1,'zerowaste':1},
                            'buildings':{'sawmill':{'lvl':200,'on':True}},
                            'cap':{'sci':'field','for':3,'mil':'grade','log':'not-a-cap','extra':'house'}}))
    g=E(pg, r'''()=>{M=computeMods(); const baseB=1.3, baseSaw=2; return {v:S.version,cap:S.cap,ready:capReady("sci"),
      bld:M.bldAll/baseB, saw:M.bld.sawmill/baseSaw, lab:M.lab, for:capOf("for"), log:capOf("log"),
      sell:canSell("logs"), sale:saleValue("logs")};}''')
    ok(g['cap'].get('sci')=='field' and g['cap'].get('mil')=='grade' and 'for' not in g['cap'] and 'log' not in g['cap'],
       f'only real capstone ids survive a damaged block ({g["cap"]})')
    ok(near(g['bld'], N['fast']) and near(g['lab'], N['rp']) and near(g['saw'], N['millS']) and g['for'] is None and g['sell'] is False and g['sale']==0,
       f'a loaded pick applies only for a researched Tier V node ({g})')
    pg.close()
    # desktop mouse
    errs.clear(); missing.clear()
    pg=page(); E(pg, QUIET)
    E(pg, r'''()=>{S.coins=1e9;TT.buyCollector("lumberjack",8);TT.buyBuilding("sawmill",6);TT.buyBuilding("chipper",3);fitCamera(true);TT.render();document.querySelectorAll(".confetti").forEach(e=>e.remove());}''')
    paint(pg, 2); shot_clean(pg)
    pg.screenshot(path=shot_path('desktop.png'))
    E(pg, r'''()=>{S.legacy=2500;S.buildings.sawmill.lvl=200;S.research.unified=1;S.rp=0;S.cap={};resBr="sci";resSig="";openSheet("rnd");if(typeof setSheetState==="function")setSheetState("full");}''')
    paint(pg, 2)
    why=E(pg, 'document.getElementById("capBox")?document.getElementById("capBox").innerText:""')
    # unified is already researched and the line is Lv 200, so the pair is open. Check the locked copy on a fresh gate first.
    E(pg, r'''()=>{S.legacy=0;S.buildings.sawmill.lvl=6;S.cap={};resSig="";TT.render();}''')
    paint(pg, 1)
    why=E(pg, 'document.getElementById("capBox").innerText')
    nbtn=E(pg, 'document.querySelectorAll("#capBox .cap-pick").length')
    ok('2.50K' in why and 'Lv 200' in why and nbtn==0, f'locked capstone names the Tier V gate ({why!r}, buttons {nbtn})')
    E(pg, r'''()=>{S.legacy=2500;S.buildings.sawmill.lvl=200;S.research.unified=1;S.cap={};resBr="sci";resSig="";TT.render();}''')
    paint(pg, 1)
    why=E(pg, 'document.getElementById("capBox").innerText')
    ok('Field Trials' in why and 'Archive Shift' in why and 'pick again' in why.lower(), f'an open branch shows both choices and the Replant reminder ({why[:240]!r})')
    field=pg.locator('#capBox .cap-pick[data-cap="field"]')
    box=field.bounding_box()
    ok(box and box['height']>=44 and box['width']>=44, f'desktop capstone button is at least 44px ({box})')
    field.click(); paint(pg, 1)
    ok(E(pg,'capOf("sci")')=='field' and E(pg,'document.querySelectorAll("#capBox .cap-pick.on").length')==1, 'desktop click picks Field Trials and only that one')
    arch=pg.locator('#capBox .cap-pick[data-cap="archive"]')
    arch.click(); paint(pg, 1)
    ok(E(pg,'capOf("sci")')=='field', 'desktop click cannot switch without the RP cost')
    E(pg, 'S.rp=1e9;resSig="";TT.render();')
    paint(pg, 1)
    pg.locator('#capBox .cap-pick[data-cap="archive"]').click(); paint(pg, 1)
    ok(E(pg,'capOf("sci")')=='archive' and E(pg,'document.querySelectorAll("#capBox .cap-pick.on").length')==1, 'desktop click switches to Archive Shift')
    ok('rb-spec' in (E(pg, 'document.querySelector(\'.rb[data-b="sci"]\').innerHTML') or ''), 'the Science chip shows the active capstone')
    E(pg, r'''()=>{resBr="for";resSig="";TT.render();}''')
    paint(pg, 1)
    for_txt=E(pg, 'document.getElementById("capBox").innerText')
    ok('Eternal Forest' in for_txt and E(pg,'document.querySelectorAll("#capBox .cap-pick").length')==0, f'a branch without its Tier V node stays locked ({for_txt[:180]!r})')
    E(pg, r'''()=>{S.totalEarned=1e12;S.runCS=1;rpConfirm();}''')
    paint(pg, 1)
    modal=E(pg, 'document.querySelector(".modal")?document.querySelector(".modal").innerText:""')
    ok('capstone' in modal.lower() and 'pick again' in modal.lower(), f'the Replant confirm tells the player to pick again ({modal[:300]!r})')
    pg.locator('.modal .btn.wood').click(); paint(pg, 1)
    E(pg, r'''()=>{S.research.unified=1;S.legacy=2500;S.buildings.sawmill.lvl=200;resBr="sci";resSig="";openSheet("rnd");if(typeof setSheetState==="function")setSheetState("full");const box=document.getElementById("capBox");if(box)box.scrollIntoView({block:"start"});document.querySelectorAll(".toast,.modal-bg,.confetti").forEach(e=>e.remove());}''')
    paint(pg, 2); shot_clean(pg)
    pg.screenshot(path=shot_path('research-capstones.png'))
    shutil.copy(shot_path('research-capstones.png'), highlight_path('research-capstones.png'))
    ok(not errs and not missing, f'desktop: no console errors or 404s ({errs[:2]} {missing[:2]})')
    pg.close()
    for dev in ('iPhone 13', 'Pixel 7'):
        errs.clear(); missing.clear()
        pg=page(dev); E(pg, QUIET)
        E(pg, r'''()=>{S.coins=1e9;TT.buyCollector("lumberjack",6);TT.buyBuilding("sawmill",4);TT.buyBuilding("chipper",2);fitCamera(true);TT.render();}''')
        paint(pg, 2)
        if dev=='iPhone 13':
            shot_clean(pg)
            pg.screenshot(path=shot_path('mobile.png'))
        E(pg, r'''()=>{S.legacy=2500;S.buildings.sawmill.lvl=200;S.research.unified=1;S.rp=1e9;S.cap={};resBr="sci";resSig="";}''')
        E(pg, r'''()=>{const sh=document.getElementById("sheet"); if(sh) sh.style.transition="none";
          openSheet("rnd");if(typeof setSheetState==="function")setSheetState("full");TT.render();
          const body=document.getElementById("shBody"), box=document.getElementById("capBox");
          if(body&&box){const br=box.getBoundingClientRect(), rr=body.getBoundingClientRect(); body.scrollTop+=br.top-rr.top-8;}
        }''')
        paint(pg, 1)
        def place(sel):
            # Keep the button in the sheet's scrollport. A later render rebuilds the list and would undo this.
            return E(pg, r'''(sel)=>{const body=document.getElementById("shBody"), el=document.querySelector(sel); if(!el) return null;
              if(body){const er=el.getBoundingClientRect(), br=body.getBoundingClientRect(); body.scrollTop+=er.top-(br.top+16);}
              const r=el.getBoundingClientRect(); const x=r.x+r.width/2, y=r.y+Math.min(r.height/2, 28);
              const hit=document.elementFromPoint(x,y); const btn=hit&&hit.closest&&hit.closest("[data-cap]");
              return {x,y,w:r.width,h:r.height,hit:btn&&btn.dataset.cap||""};}''', sel)
        box=place('#capBox .cap-pick[data-cap="field"]')
        ok(box and box['h']>=44 and box['w']>=44 and box['hit']=='field', f'{dev}: capstone button is at least 44px and receives the touch ({box})')
        field=pg.locator('#capBox .cap-pick[data-cap="field"]')
        try: field.tap(timeout=3000)
        except Exception: pass
        paint(pg, 1)
        if E(pg,'capOf("sci")')!='field' and box and box['hit']=='field':
            touch_at(pg, box['x'], box['y']); paint(pg, 1)
        ok(E(pg,'capOf("sci")')=='field', f'{dev}: touch picks Field Trials')
        other=place('#capBox .cap-pick[data-cap="archive"]')
        ok(other and other['h']>=44 and other['hit']=='archive', f'{dev}: the other capstone is a 44px target ({other})')
        arch=pg.locator('#capBox .cap-pick[data-cap="archive"]')
        try: arch.tap(timeout=3000)
        except Exception: pass
        paint(pg, 1)
        if E(pg,'capOf("sci")')!='archive' and other and other['hit']=='archive':
            touch_at(pg, other['x'], other['y']); paint(pg, 1)
        ok(E(pg,'capOf("sci")')=='archive' and E(pg,'document.querySelectorAll("#capBox .cap-pick.on").length')==1,
           f'{dev}: touch switches to Archive Shift and clears the other')
        ok(E(pg,'canSell("logs")') is False, f'{dev}: logs stay unsellable')
        ok(not errs and not missing, f'{dev}: no console errors or 404s ({errs[:2]} {missing[:2]})')
        pg.close()
    b.close()
print(('FAIL' if FAILS else 'PASS')+f' {len(FAILS)} failed', flush=True)
sys.exit(1 if FAILS else 0)
