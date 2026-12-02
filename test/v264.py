# v2.64: room to play.
# - A client project runs in its own slot: it starts while every client order slot is busy, and its step does not count
#   against ordSlots(). The board shows n/slots for client orders only.
# - A seasonal contract that is delivered brings the next buyer of the same season SC_AGAIN s later, while the season
#   still has SC_MIN_LEFT + 60 s left. Near the season's end it stays "done" as before.
# - Log Yard: 10 min of the collectors' output (was 3 min), +50% per level up to Lv 10, prices follow forest value.
#   Overflow logs that the chute and the boiler don't take are sold as scrap at 30% of a log's price, so collectors keep
#   working; logs stay unsellable on the Market. Turning scrap off gives the old idle yard.
# - Older saves load (no yard block, v2.63 seasonal block).
from playwright.sync_api import sync_playwright
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ['TT_NEW']='1'   # v2.64.2: Market truck waves and price locks on (test/_server.py)
from _server import URL, ROOT, ver
from _pace import ready, paint
FAILS=[]
def ok(c, msg):
    print(('PASS ' if c else 'FAIL ')+msg, flush=True)
    if not c: FAILS.append(msg)
def E(pg, js):
    js=js.strip()
    if js.startswith('()=>'): js='('+js+')()'
    return pg.evaluate(js)
CLEAR='if(!sessionStorage.getItem("_c")){sessionStorage.setItem("_c","1");try{localStorage.clear()}catch(e){}}'
STOP='window.__ttStop=1;'
QUIET="(()=>{window.save=()=>{};window.sfx=()=>{};window.toast=()=>{};document.querySelectorAll('.toast,.modal-bg').forEach(t=>t.remove());S.events=[];S.nextEvent=S.time+1e6;S.fires={};S.fireCool=S.time+1e6;S.orders.next=S.time+1e6;S.orders.chNext=S.time+1e6;if(S.mish) S.mish.next=S.time+1e9;S.prefs.autoFocus=false;S.wx.w='clear';S.wx.ends=0;S.wx.next=1e15;if(S.ob)S.ob.st='skip';})()"
SETUP='''(()=>{S.coins=1e15;S.totalEarned=1e15;TT.buyCollector("lumberjack",60);TT.buyCollector("chainsaw",40);TT.buyCollector("truck",30);TT.buyCollector("harvester",15);
  for(const [b,n] of [["sawmill",160],["chipper",60],["kiln",40],["peeler",40],["carpentry",120],["pellet",40],["paper",30],["furniture",20],["beamsaw",30],["glulam",15]]) TT.buyBuilding(b,n);
  S.premium.lvl=1;S.coins=1e15;for(const b of ["atelier","parquet","stationer","cabinetry"]) TT.buyBuilding(b,10);
  S.coins=1e15;M=computeMods();for(let k=0;k<60;k++){S.forest.m=1e9;tick(1,false);}S.events=[];M=computeMods();})()'''
GO='''((i,y)=>{setClock(TT.DAY_LEN*TT.SEASON_DAYS*(4*(y||0)+i)+30);S.seas.next=0;tick(.1,false);S.seas.next=0;S.time+=1;tick(.1,false);return S.seas;})'''
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    def page(init=CLEAR):
        ctx=b.new_context(viewport={'width':1280,'height':800},service_workers='block'); ctx.add_init_script(init); pg=ctx.new_page()
        pg.on('pageerror',lambda e: errs.append(str(e))); pg.on('console',lambda m: errs.append('console: '+m.text) if m.type=='error' else None)
        pg.goto(URL,wait_until='domcontentloaded'); ready(pg); E(pg,QUIET); return ctx,pg
    ctx,pg=page()
    # ---------------- Log Yard: base and levels on a fresh run ----------------
    r=E(pg,"()=>({cap:logCap(),lvl:yardLvl(),sell:yardSellOn(),can:canSell('logs'),cost:yardCost(),sec:yardSecs()})")
    ok(r['cap']==600 and r['lvl']==0 and r['sell'] and r['can'] is False and r['sec']==600, f'fresh run: yard floor 600 logs, Lv 0, scrap on, logs unsellable ({r})')
    r=E(pg,"()=>{S.coins=0;TT.buyCollector('lumberjack',1);S.coins=1e9;TT.buyCollector('lumberjack',30);const lr=logRatePot();return {lr,cap:logCap(),ratio:logCap()/lr};}")
    ok(abs(r['ratio']-600)<1e-6 or r['cap']==600, f'the yard holds 10 min of the collectors\' output ({r})')
    r=E(pg,"()=>{const c0=logCap(),k=yardCost();S.coins=k;const a=buyYard();return {a,lvl:yardLvl(),c0,c1:logCap(),left:S.coins,k};}")
    ok(r['a'] and r['lvl']==1 and abs(r['c1']/r['c0']-1.5)<1e-9 and r['left']<1e-6, f'Lv 1 costs yardCost() and adds +50% room ({r})')
    r=E(pg,"()=>{S.coins=1e30;let n=0;while(buyYard()) n++;return {lvl:yardLvl(),n,sec:yardSecs(),inf:yardCost()===Infinity};}")
    ok(r['lvl']==10 and r['sec']==3600 and r['inf'], f'Lv 10 holds 60 min of output and is the top level ({r})')
    r=E(pg,"""()=>{S.runCS=50;S.plock={};coinRate=1e6;if(S.run){S.run.inc=0;S.run.incE=0;}const a=[stationCost(),byCost(),pwCost(),harborCost()];coinRate=1e12;if(S.run){S.run.inc=1e12;S.run.incE=1e12;}
      const b=[stationCost(),byCost(),pwCost(),harborCost()];S.plock={};const c=[stationCost(),byCost(),pwCost(),harborCost()];S.runCS=1;coinRate=0;S.plock={};return {a,b,c};}""")
    ok(r['a']==r['b'] and all(c>a for a,c in zip(r['a'],r['c'])), f'Fire Station, Builders\' Yard, Power Plant and Harbour keep their price while income grows; a new level draws it again ({r})')
    r=E(pg,"()=>{const k=[];S.runCS=50;S.yard.lvl=0;S.yard.pl=-1;coinRate=0;k.push(yardCost()/2000);S.runCS=1;coinRate=1e6;S.yard.pl=-1;k.push(yardCost());coinRate=1e9;k.push(yardCost());S.yard.lvl=1;k.push(yardCost());S.yard.lvl=0;coinRate=0;S.yard.pl=-1;return k;}")
    ok(abs(r[0]-50)<1e-9 and r[1]==2e7 and r[2]==2e7 and r[3]==3e10, f'prices follow forest value and at least 20 s of income; the price is set once per level and does not chase the income ({r})')
    # ---------------- scrap sale on a full yard with no other sink ----------------
    r=E(pg,"""()=>{for(const b of BUILDINGS) S.buildings[b.id].lvl=0;S.yard.lvl=0;S.yard.sold=0;S.yard.earned=0;M=computeMods();S.res.logs=logCap();const c0=S.totalEarned;tick(1,false);
      return {sell:ovfLast.sell,paid:S.totalEarned-c0,run:S.yardRun,st:ovfState()};}""")
    ok(r['sell']==0 and r['paid']==0, f'no mill yet: the scrap buyer takes nothing (it follows what the mills use) ({r})')
    r=E(pg,"""()=>{S.coins=1e9;TT.buyBuilding('sawmill',5);M=computeMods();S.res.logs=logCap()*2;for(let k=0;k<4;k++) tick(1,false);S.res.logs=logCap();const c0=S.totalEarned,lr=logRate();tick(1,false);
      const use=rates.logs.d;return {sell:ovfLast.sell,lr,use,paid:S.totalEarned-c0,run:S.yardRun,st:ovfState(),logs:S.res.logs<=logCap()+1e-6};}""")
    ok(r['sell']>0 and r['sell']<=.5*r['use']+1e-6 and r['logs'], f'full yard with a Sawmill: overflow is sold as scrap, at most half of what the mills use ({r})')
    r=E(pg,"""()=>{S.yard.sold=0;S.yard.earned=0;const c0=S.totalEarned;tick(1,false);return {ratio:S.yard.earned/Math.max(1e-12,S.yard.sold),exp:price('logs')*YARD_SCRAP};}""")
    ok(abs(r['ratio']-r['exp'])<1e-9, f'scrap pays 30% of a log ({r})')
    r=E(pg,"()=>{S.yard.sell=false;const e0=S.yard.earned;for(let k=0;k<10;k++) tick(1,false);return {sell:ovfLast.sell,paid:S.yard.earned-e0,run:S.yardRun,st:ovfState()};}")
    ok(r['sell']==0 and r['paid']==0 and r['run']<.7 and r['st']=='idle', f'scrap off: the old idle yard ({r})')
    E(pg,"()=>{S.yard.sell=true;}")
    # ---------------- Crew sheet card ----------------
    r=E(pg,"()=>{openSheet('crew');render();const b=document.getElementById('yardBuy'),c=document.getElementById('yardSell');return {b:!!b,c:!!c&&c.checked,t:(document.getElementById('yardDs')||{}).textContent||''};}")
    ok(r['b'] and r['c'] and 'logs' in r['t'], f'Crew sheet shows the Log Yard card with the scrap switch ({r})')
    ctx.close()
    # ---------------- projects have their own slot ----------------
    ctx,pg=page(); E(pg,SETUP); E(pg,QUIET)
    r=E(pg,"""()=>{const O=S.orders;O.acts=[];O.offers=[];O.chain=null;if(!offerChain('hotel')) return 'no chain';for(let i=0;i<ordSlots();i++){offerOrder('planks');acceptOrder(O.offers[O.offers.length-1].id);}
      for(const o of O.acts) o.amt=1e30;const full=ordBusy()===ordSlots();const a=acceptChain();const busy=ordBusy();
      offerOrder('planks');const o=O.offers[O.offers.length-1];const b=acceptOrder(o.id);
      return {full,a,st:O.chain.state,busy,slots:ordSlots(),acts:O.acts.length,b};}""")
    ok(isinstance(r,dict) and r['full'] and r['a'] and r['st']=='run' and r['busy']==r['slots'] and r['acts']==r['slots']+1 and r['b'] is False, f'a project starts while every client slot is busy and runs beside them; a new client order still waits ({r})')
    r=E(pg,"()=>{openSheet('ord');ordTab='clients';ordSig='';updateOrders();const t=(document.querySelector('.ord-board')||{}).textContent||'';return t;}")
    ok('3/3' in r and 'project' in r, f'the board counts client orders only and names the project ({r})')
    r=E(pg,"""()=>{const O=S.orders,ch=O.chain;const o=chActOf(ch);for(const x of O.acts) if(x!==o) x.amt=x.got+1;S.res.planks+=10;for(const x of O.acts.slice()) if(x!==o) deliverFromStock(x.id);
      return {busy:ordBusy(),still:!!chActOf(ch)};}""")
    ok(r['busy']==0 and r['still'], f'finishing client orders frees their slots and leaves the project running ({r})')
    # ---------------- seasonal: a second contract in the same season ----------------
    r=E(pg,f"""()=>{{const s=({GO})(0,3);if(!scAccept()) return 'no offer';const c=S.seas.c;for(const l of c.lines) S.res[l.item]+=l.amt;scDeliver();const st1=S.seas.st,w1=S.seas.won.spring;
      S.time+=SC_AGAIN-5;tick(.1,false);const st2=S.seas.st;S.time+=10;tick(.1,false);S.time+=1;tick(.1,false);
      return {{st1,w1,st2,st3:S.seas.st,c:!!S.seas.c,left:scLeft()}};}}""")
    ok(isinstance(r,dict) and r['st1']=='done' and r['st2']=='done' and r['st3']=='offer' and r['c'], f'a delivered contract brings the next buyer of the same season after SC_AGAIN s ({r})')
    r=E(pg,"""()=>{scAccept();const c=S.seas.c;for(const l of c.lines) S.res[l.item]+=l.amt;scDeliver();return {st:S.seas.st,won:S.seas.won.spring,tot:S.seas.total};}""")
    ok(r['st']=='done' and r['won']>=2, f'the second contract pays and counts ({r})')
    r=E(pg,f"""()=>{{({GO})(1,3);const L=scLen();setClock(TT.DAY_LEN*TT.SEASON_DAYS*(4*3+1)+L-SC_MIN_LEFT-30);S.seas.st='done';S.seas.again=S.time+1;S.time+=5;tick(.1,false);return {{st:S.seas.st,left:scLeft()}};}}""")
    ok(r['st']=='done', f'near the season\'s end a delivered contract stays done ({r})')
    ctx.close()
    # ---------------- village requests and services ----------------
    ctx,pg=page()
    r=E(pg,"()=>({open:vilOpen(),req:S.vil.req.length,gw:S.vil.gw,mult:townMult()})")
    ok(r['open'] is False and r['req']==0 and r['gw']==0 and r['mult']==1, f'a fresh run: no village requests yet, Town demand ×1 ({r})')
    E(pg,SETUP); E(pg,QUIET)
    r=E(pg,"()=>{const v=S.vil;v.req=[];v.next=S.time;tick(.5,false);return {open:vilOpen(),n:v.req.length,max:vilMax(),r:v.req[0]&&{item:v.req[0].item,tier:resTier(v.req[0].item),amt:v.req[0].amt,gw:v.req[0].gw,rw:v.req[0].reward,val:v.req[0].amt*price(v.req[0].item)}};}")
    ok(r['open'] and r['n']==1 and r['max']>=2 and r['r'] and r['r']['tier'] in (1,2) and r['r']['gw']>=1 and r['r']['rw']>=1.05*r['r']['val'] and r['r']['rw']<=1.4*1.2*r['r']['val']*1.01, f'mid game: a villager asks for a Phase 1–2 good, paid 1.1–1.4× its value plus goodwill ({r})')
    r=E(pg,"()=>{const v=S.vil,q=v.req[0],c0=S.totalEarned,g0=v.gw;S.res[q.item]+=q.amt;const n=vilDeliver(q.id);return {n:n>0,paid:S.totalEarned-c0,rw:q.reward,gw:v.gw-g0,want:q.gw,left:v.req.length};}")
    ok(abs(r['paid']-r['rw'])<1e-6*max(1,r['rw']) and r['gw']==r['want'] and r['left']==0, f'deliver from storage pays the reward and the goodwill ({r})')
    r=E(pg,"()=>{const v=S.vil;v.req=[];vilOffer('planks');const q=v.req[0];q.amt=1e30;const t=q.ends;S.time=t+1;tick(.1,false);return {gone:!v.req.some(x=>x.id===q.id),failed:v.failed};}")
    ok(r['gone'] and r['failed']>=1, f'an expired request leaves without a penalty ({r})')
    r=E(pg,"()=>{const v=S.vil;v.gw=100;const c0=M.colAll,o0=M.orderPay||1,t0=townMult();const a=buyVilPerk('guild'),b=buyVilPerk('post'),c=buyVilPerk('mkt');M=computeMods();return {a,b,c,col:M.colAll/c0,op:(M.orderPay||1)/o0,mk:townMult()-t0,gw:v.gw};}")
    ok(r['a'] and r['b'] and r['c'] and abs(r['col']-1.04)<1e-9 and abs(r['op']-1.05)<1e-9 and abs(r['mk']-.01)<1e-9 and r['gw']==91, f'goodwill builds the Guild (+4% collectors), Post Office (+5% rewards) and Market Hall (+1% demand) ({r})')
    r=E(pg,"()=>{const v=S.vil;v.gw=1e9;for(let i=0;i<9;i++) buyVilPerk('guild');return {L:vilPerk('guild'),c:vilPerkCost('guild')===Infinity};}")
    ok(r['L']==5 and r['c'], f'services stop at Lv 5 ({r})')
    r=E(pg,"()=>{S.vil.req=[];vilOffer('planks');openSheet('town');render();const b=document.getElementById('vilBox');return {req:b.querySelectorAll('.vil-card').length,perk:b.querySelectorAll('[data-vperk]').length};}")
    ok(r['req']==1 and r['perk']==3, f'the Town sheet lists the request and three services ({r})')
    r=E(pg,"""()=>{S.vil.req=[];vilOffer('planks');S.town.made=30;openSheet('town');render();const sc=document.querySelector('.town-scroll');sc.scrollTop=400;const t0=sc.scrollTop;S.town.made+=3;render();const sc2=document.querySelector('.town-scroll');return [t0,sc2.scrollTop];}""")
    ok(r[0]>0 and r[1]==r[0], f'the Town sheet keeps its scroll while new house kits come in, so the village requests stay reachable ({r})')
    r=E(pg,"()=>{const g=S.vil.gwLife;S.totalEarned=1e15;S.seeds=0;S.legacy=Math.max(S.legacy||0,2000);doPrestige();return {req:S.vil.req.length,gw:S.vil.gw,perk:vilPerk('guild'),life:S.vil.gwLife,g};}")
    ok(r['req']==0 and r['gw']==0 and r['perk']==0 and r['life']==r['g'], f'Replant clears requests, goodwill and services; lifetime goodwill stays ({r})')
    ctx.close()
    # ---------------- building Flow tab ----------------
    ctx,pg=page(); E(pg,SETUP); E(pg,QUIET)
    r=E(pg,"""()=>{S.vil.req=[];vilOffer('planks');openSheet('bld','sawmill');render();const go=document.getElementById('bpFlGo');const vis=!!go&&!go.classList.contains('hidden');go.click();render();
      const W=document.getElementById('bpFl'),t=W.innerText;return {vis,tab:bpTabSel,shown:!W.classList.contains('hidden'),rows:W.querySelectorAll('.bf-row').length,logs:t.includes('Log Yard'),carp:t.includes('Carpentry'),vil:t.includes(S.vil.req[0].who.split(' ').slice(1).join(' ')),money:t.includes('Pays back'),
        buy:getComputedStyle(document.getElementById('bpBuy').parentElement).display};}""")
    ok(r['vis'] and r['tab']=='fl' and r['shown'] and r['rows']==2 and r['logs'] and r['carp'] and r['vil'] and r['money'] and r['buy']=='none', f'Flow tab: logs from the Log Yard, planks to Carpentry and a village request, next-level payback; the buy row steps aside ({r})')
    r=E(pg,"""()=>{const b=[...document.querySelectorAll('#bpFl [data-bfgo]')].find(x=>x.dataset.bfgo==='carpentry');b.click();render();return {s:sheetBld,tab:bpTabSel};}""")
    ok(r=={'s':'carpentry','tab':'fl'}, f'a supplier or user button opens that building on its Flow tab ({r})')
    r=E(pg,"""()=>{const c=document.querySelector('#bpFl [data-bfsell=chairs]')||document.querySelector('#bpFl [data-bfsell]');if(!c) return null;const k=c.dataset.bfsell,a=S.autosell[k];c.checked=!a;c.dispatchEvent(new Event('change'));const b=S.autosell[k];S.autosell[k]=a;return [a,b];}""")
    ok(r and r[0]!=r[1], f'the Market switch on the Flow tab turns auto-sell for that good ({r})')
    r=E(pg,"""()=>{bpTab('ov');render();return {tab:bpTabSel,fl:document.getElementById('bpFl').classList.contains('hidden'),buy:getComputedStyle(document.getElementById('bpBuy').parentElement).display!=='none'};}""")
    ok(r['tab']=='ov' and r['fl'] and r['buy'], f'back to Overview: the Flow block hides, the buy row returns ({r})')
    r=E(pg,"""()=>{S.buildings.atelier.lvl=0;openSheet('bld','atelier');render();return document.getElementById('bpFlGo').classList.contains('hidden');}""")
    ok(r, 'an unbuilt lot has no Flow button')
    ctx.close()
    # ---------------- layout: rows 7 tiles apart, Phase 3 in two staggered columns ----------------
    ctx,pg=page()
    r=E(pg,"""()=>{const u=id=>LOTS[id].ci+LOTS[id].cj;const R=['sawmill','chipper','kiln','peeler','beamsaw'].map(u),L=['carpentry','pellet','paper','furniture','glulam','panelpress'].map(u);
      const P3=PREM_BLD.map(b=>LOTS[b.id]),A=P3.filter(x=>x.col==='A'),B=P3.filter(x=>x.col==='B');
      const box=id=>lotBox(LOTS[id]),over=(a,b)=>a.i0<b.i1&&b.i0<a.i1&&a.j0<b.j1&&b.j0<a.j1;let hits=[];const ids=Object.keys(LOTS).filter(id=>BMAP[id]);
      for(let x=0;x<ids.length;x++) for(let y=x+1;y<ids.length;y++) if(over(box(ids[x]),box(ids[y]))) hits.push(ids[x]+'/'+ids[y]);
      const gapB=B.every(b=>A.every(a=>Math.abs((a.ci+a.cj)-(b.ci+b.cj))>=7));
      return {R,L,a:A.length,b:B.length,av:new Set(A.map(x=>+(x.ci-x.cj).toFixed(2))).size,bv:new Set(B.map(x=>+(x.ci-x.cj).toFixed(2))).size,gapB,hits,town:townPlot(LOTS.panelpress.ci,LOTS.panelpress.cj),
        gate:zoneAt(SGATE_I+2,SGATE_J),hw:hwI(SGATE_J,0)>LOTS.glulam.ci};}""")
    ok(r['R']==[18,32,46,60,74] and r['L']==[18,32,46,60,74,88], f'rows of Phases I and II are 14 apart along the lane ({r["R"]}, {r["L"]})')
    ok(r['a']==4 and r['b']==3 and r['av']==1 and r['bv']==1 and r['gapB'], f'Phase 3: four workshops by the aisle, three behind them in the gaps ({r})')
    ok(not r['hits'] and r['town'] is False and r['gate']=='road' and r['hw'], f'no two lots overlap, the village and the south gate sit clear of the yard ({r})')
    r=E(pg,"()=>{fitCamera(true);const z0=scene.cam.fitZ;S.buildings.panelpress.lvl=1;fitCamera(true);const z1=scene.cam.fitZ;S.buildings.panelpress.lvl=0;fitCamera(true);return [z0,z1];}")
    ok(r[1]<r[0], f'the fit view grows when a lot further down the lane is built ({r})')
    ctx.close()
    # ---------------- market trucks: the stock area fills between trucks ----------------
    ctx,pg=page()
    r=E(pg,"""()=>{S.coins=1e9;S.totalEarned=1e9;TT.buyCollector('lumberjack',40);TT.buyBuilding('sawmill',20);vilOpen=()=>false;S.vil.req=[];M=computeMods();
      const run=(lvl,night)=>{S.storage.sawmill=lvl;M=computeMods();S.res.planks=0;S.mkt.next={};const e0=S.totalEarned;let mx=0,lo=1e9,trucks=0,last=0;
        for(let t=0;t<480;t+=.5){S.wx.clock=night?0:DAY_LEN*.5;S.wx.next=1e15;S.forest.m=1e9;const nx=S.mkt.next.planks;tick(.5,false);if(nx>0&&S.mkt.next.planks!==nx) trucks++;mx=Math.max(mx,S.res.planks/stockCaps().planks);}
        return {lvl,night,earn:(S.totalEarned-e0)/480,mx:+mx.toFixed(2),trucks};};
      return [run(0,false),run(0,true),run(1,true),run(3,true)];}""")
    d0,n0,n1,n3=r
    ok(0.5<d0['mx']<1 and d0['trucks']>=9, f'by day a truck comes about every 45 s and the stock fills part of a Lv 0 area in between ({d0})')
    ok(n0['mx']>=.99 and n0['trucks']<=5 and n0['earn']<n1['earn']*.97, f'at night trucks come every 120 s: a Lv 0 area fills and the line slows, so Lv 1 earns more ({n0} vs {n1})')
    ok(n3['mx']<.5 and abs(n3['earn']-n1['earn'])<=.03*n1['earn'], f'a bigger area keeps the line running through the night ({n3})')
    r=E(pg,"""()=>{openSheet('bld','sawmill');render();return document.getElementById('bpStTx').innerText;}""")
    ok('truck' in r and 'next in' in r, f'the stock area names the Market truck and when it comes ({r[:120]})')
    r=E(pg,"""()=>{const s=JSON.parse(JSON.stringify(S));delete s.mkt;delete s.plock;sanitizeState(s);return [s.mkt,s.plock];}""")
    ok(r==[{'next':{}},{}], f'an older save gets an empty truck schedule and no price locks ({r})')
    ctx.close()
    # ---------------- old save without a yard block ----------------
    ctx,pg=page()
    r=E(pg,"""()=>{const o=JSON.parse(JSON.stringify(S));delete o.yard;delete o.vil;o.version='2.63';if(o.seas){delete o.seas.again;delete o.seas.round;}const s=migrateSave(o);sanitizeState(s);return {y:s.yard,a:scNorm(s.seas).again,v:s.vil&&s.vil.req.length===0&&s.vil.perks.guild===0};}""")
    ok(r['y']=={'lvl':0,'sell':True,'sold':0,'earned':0,'pl':-1,'price':0} and r['a']==0 and r['v'], f'a v2.63 save loads with a Lv 0 yard, scrap on and an empty village block ({r})')
    ctx.close()
    ok(not errs, f'no page errors ({errs[:3]})')
    b.close()
print(f"\n{'ALL PASS' if not FAILS else str(len(FAILS))+' FAIL'}"); sys.exit(1 if FAILS else 0)
