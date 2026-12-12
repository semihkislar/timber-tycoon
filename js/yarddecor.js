/* v2.66 yard detail.
   Low props around a built workshop, greenery inside the Phase 3 fence, a few parked carts,
   and a worn tint on the walk from each door to the aisle. Stacks, carts and greenery are
   cached sprites (one picture per kind, one live picture per workshop). The worn tint,
   grass tufts and rocks are painted into the ground chunks, so a settled frame only blits.
   Low graphics skips all of it (the ground chunk key includes that). The late-game phone
   fit view skips the sprites. Nothing here is simulated and nothing is saved. */
const YD={off:false,plan:null,hits:[],drawn:false};
function ydStep(lvl){if(!lvl) return 0; return 1+Math.min(3,msCount(lvl));}   // 1 .. 4, same idea as stockStep
function ydGroundOn(){return !(typeof gfxLow==='function'&&gfxLow());}
function ydSpritesOn(){return !YD.off&&ydGroundOn()&&!(typeof dcCalm==='function'&&dcCalm());}
function ydLayoutSig(){
  let s='';
  for(const b of BUILDINGS){if(b.tech) continue; const st=S.buildings[b.id]; s+=(st&&st.lvl?ydStep(st.lvl):0);}
  return s;
}
function ydChunkTag(){
  let h=2166136261;
  h=Math.imul(h^(ydGroundOn()?1:2),16777619);
  if(typeof BUILDINGS==='undefined'||!S||!S.buildings) return h>>>0;
  for(let i=0;i<BUILDINGS.length;i++){
    const b=BUILDINGS[i]; if(b.tech) continue;
    const st=S.buildings[b.id];
    h=Math.imul(h^((st&&st.lvl?ydStep(st.lvl):0)+3),16777619);
  }
  return h>>>0;
}
function ydOverlap(a,b){return a.i0<b.i1-1e-4&&a.i1>b.i0+1e-4&&a.j0<b.j1-1e-4&&a.j1>b.j0+1e-4;}
function ydRectAt(i,j,w,h){return {i0:i-w/2,j0:j-h/2,i1:i+w/2,j1:j+h/2,cx:i,cy:j};}
function ydPt(i,j,rad){return {i0:i-rad,j0:j-rad,i1:i+rad,j1:j+rad};}
function ydSegHit(r,a,b,pad){
  let x0=r.i0-pad,y0=r.j0-pad,x1=r.i1+pad,y1=r.j1+pad;
  const dx=b[0]-a[0],dy=b[1]-a[1],p=[-dx,dx,-dy,dy],q=[a[0]-x0,x1-a[0],a[1]-y0,y1-a[1]];
  let t0=0,t1=1;
  for(let i=0;i<4;i++){
    if(Math.abs(p[i])<1e-8){if(q[i]<0) return false;}
    else{const t=q[i]/p[i]; if(p[i]<0){if(t>t1) return false; if(t>t0) t0=t;} else {if(t<t0) return false; if(t<t1) t1=t;}}
  }
  return true;
}
function ydVRange(r){const vs=[r.i0-r.j0,r.i0-r.j1,r.i1-r.j0,r.i1-r.j1]; let lo=vs[0],hi=vs[0]; for(const v of vs){if(v<lo) lo=v; if(v>hi) hi=v;} return [lo,hi];}
/* true when a prop footprint would sit on a building, a door, a rack, a belt, the lane or a road */
function ydBlocked(r,self){
  const cx=r.cx!==undefined?r.cx:(r.i0+r.i1)/2, cy=r.cy!==undefined?r.cy:(r.j0+r.j1)/2;
  if(typeof isForestPt==='function'&&isForestPt(cx,cy)) return 'forest';
  const vr=ydVRange(r);
  if(vr[0]<2.25&&vr[1]>-2.25) return 'lane';
  if(typeof zoneAt==='function'){const z=zoneAt(cx,cy); if(z==='road'||z==='dirt'||z==='river') return 'road';}
  if(typeof hStrip==='function'&&hStrip(cx,cy)) return 'strip';
  if(typeof premLane==='function'&&premLane(Math.floor(cx),Math.floor(cy))) return 'aisle';
  if(typeof sGate==='function'&&sGate(cx,cy)) return 'gate';
  for(const L of Object.values(LOTS)){
    const st=S.buildings[L.id];
    let box;
    if(st&&st.lvl){const B=lotBox(L); box={i0:B.i0-.1,j0:B.j0-.1,i1:B.i1+.1,j1:B.j1+.1};}
    else {const e=L.prem?(L.bs0||2.45)*.78:2.15; box={i0:L.ci-e,j0:L.cj-e,i1:L.ci+e,j1:L.cj+e};}
    if(ydOverlap(r,box)) return 'lot:'+L.id;
    if(!(st&&st.lvl)) continue;
    const d=doorOf(L);
    if(ydOverlap(r,ydPt(d[0],d[1],.5))) return 'door:'+L.id;
    if(!L.prem&&!L.tech){
      const c=convOf(L), e=c.end;
      const cr=c.axis==='i'
        ?{i0:Math.min(c.a0,c.a1)-.15,i1:Math.max(c.a0,c.a1)+.15,j0:c.k-.4,j1:c.k+.4}
        :{i0:c.k-.4,i1:c.k+.4,j0:Math.min(c.a0,c.a1)-.15,j1:Math.max(c.a0,c.a1)+.15};
      if(ydOverlap(r,cr)||ydOverlap(r,ydPt(e[0],e[1],.42))) return 'conv:'+L.id;
      const G=stockGeom(L), sz=G.inp[2];
      if(ydOverlap(r,{i0:G.inp[0]-.06,j0:G.inp[1]-.06,i1:G.inp[0]+sz+.06,j1:G.inp[1]+sz+.06})) return 'stock:'+L.id;
      if(ydOverlap(r,{i0:G.out[0]-.06,j0:G.out[1]-.06,i1:G.out[0]+sz+.06,j1:G.out[1]+sz+.06})) return 'stock:'+L.id;
      const lane=lanePt(d,0);
      if(ydSegHit(r,d,lane,.4)) return 'path:'+L.id;
    } else if(L.prem){
      const u=d[0]+d[1];
      if(ydSegHit(r,d,uvIJ(u,PROW.va),.42)) return 'path:'+L.id;
    }
  }
  if(typeof BELT_LINKS!=='undefined'&&typeof beltGeom==='function'){
    for(const L of BELT_LINKS){const g=beltGeom(L); if(!g) continue;
      for(let k=1;k<g.pts.length;k++) if(ydSegHit(r,g.pts[k-1],g.pts[k],.4)) return 'belt:'+L.src;}
  }
  const pads=[[YARD,2.3],[DOCK,3.1]];
  for(const [L,e] of pads) if(L&&ydOverlap(r,{i0:L.ci-e,j0:L.cj-e,i1:L.ci+e,j1:L.cj+e})) return 'pad:'+L.id;
  if(typeof PWZ!=='undefined'&&ydOverlap(r,PWZ)) return 'power';
  if(typeof BYZ!=='undefined'&&ydOverlap(r,{i0:BYZ.i0-.3,j0:BYZ.j0-.3,i1:BYZ.i1+.3,j1:BYZ.j1+.3})) return 'builders';
  if(typeof CAMPUS!=='undefined'&&ydOverlap(r,CAMPUS)) return 'campus';
  if(typeof HARBOR!=='undefined'&&ydOverlap(r,HARBOR)) return 'harbor';
  if(typeof STATION!=='undefined'&&ydOverlap(r,ydPt(STATION.ci,STATION.cj,1.7))) return 'fire';
  if(typeof OFFICE!=='undefined'&&ydOverlap(r,ydPt(OFFICE.ci,OFFICE.cj,1.6))) return 'office';
  if(typeof PDOCK!=='undefined'&&ydOverlap(r,ydPt(PDOCK.ci,PDOCK.cj,2.4))) return 'pdock';
  if(typeof PSLOT_MID!=='undefined'){
    for(const u of PSLOT_MID){
      const a=uvIJ(u,PROW.v0+.45), b=uvIJ(u,PROW.v1-.38);
      if(ydOverlap(r,ydPt(a[0],a[1],.6))||ydOverlap(r,ydPt(b[0],b[1],.55))) return 'post';
    }
  }
  if(YD._occ) for(const o of YD._occ){if(o.id===self) continue; if(ydOverlap(r,o)) return 'prop:'+o.id;}
  return '';
}
function ydPlace(cands,sizes){
  for(const [w,h] of sizes) for(const [i,j] of cands){
    const r=ydRectAt(i,j,w,h);
    if(!ydBlocked(r)) return r;
  }
  return null;
}
function ydOuterCands(L,sign){
  const B=lotBox(L), mid=(B.j0+B.j1)/2, im=(B.i0+B.i1)/2;
  const pads=[[.62,0],[.78,.4],[.78,-.4],[.5,.62],[.5,-.55],[.95,.2],[.95,-.25],[1.15,0]];
  const out=[];
  for(const [di,dj] of pads) out.push(sign>0?[B.i1+di,mid+dj]:[B.i0-di,mid+dj]);
  out.push([im,B.j0-.62],[im,B.j1+.62],[im-.4,B.j0-.7],[im+.35,B.j1+.7]);
  // the outer shoulder can be a stock rack (the kiln sits against the dock). The lane side is
  // still clear of the aisle; the door and the lane reject themselves.
  for(const [di,dj] of [[.72,0],[.9,-.5],[.85,.4],[.6,-.85]]) out.push(sign>0?[B.i0-di,mid+dj]:[B.i1+di,mid+dj]);
  return out;
}
function ydAdd(props,kind,id,r,extra){
  const p=Object.assign({id,kind,i0:r.i0,j0:r.j0,i1:r.i1,j1:r.j1,cx:r.cx,cy:r.cy,k:r.cx+r.cy},extra||{});
  props.push(p); YD._occ.push(p);
}
function ydBuildPlan(){
  const props=[], sig=ydLayoutSig();
  YD._occ=[];
  const sizes=[[.86,.64],[.68,.5]];
  for(const b of MAIN_BLD){
    const st=S.buildings[b.id]; if(!st||!st.lvl) continue;
    const L=LOTS[b.id]; if(!L) continue;
    const r=ydPlace(ydOuterCands(L,L.side==='L'?-1:1),sizes);
    if(r) ydAdd(props,'stack',b.id,r,{res:OUT_OF[b.id]||'planks',step:ydStep(st.lvl)});
  }
  if(typeof premOpen==='function'&&premOpen()) for(const b of PREM_BLD){
    const st=S.buildings[b.id]; if(!st||!st.lvl) continue;
    const L=LOTS[b.id]; if(!L) continue;
    const r=ydPlace(ydOuterCands(L,-1),sizes);
    if(r) ydAdd(props,'stack',b.id,r,{res:OUT_OF[b.id]||'giftbox',step:ydStep(st.lvl)});
  }
  // parked pieces in open bays: north of the premium row, south of it, and the phase-2 verge
  const vehicles=[
    ['pickup',[[18.6,-23],[19.4,-26.5],[20.2,-21.5]],[[1.05,.62],[.86,.52]]],
    ['cart',[[89.2,-24],[87.5,-27],[26,-10.1],[39,-9.8]],[[.72,.48],[.58,.4]]],
    ['jack',[[25.4,-10.3],[53,-9.7],[46,8.6],[33,8.4]],[[.7,.42],[.56,.36]]]
  ];
  for(const [kind,uvs,sz] of vehicles){
    const cands=uvs.map(([u,v])=>uvIJ(u,v));
    const r=ydPlace(cands,sz);
    if(r) ydAdd(props,kind,kind,r,{res:'',step:0});
  }
  if(typeof premOpen==='function'&&premOpen()){
    let n=0;
    for(let u=PROW.u0+2.6;u<PROW.u1-2.2;u+=5.2){
      const kind=n%6===5?'bench':n%3===2?'planter':'hedge';
      const v=kind==='bench'?PROW.v0+1.65:PROW.v0+1.02;
      const [i,j]=uvIJ(u,v);
      const sz=kind==='hedge'?[[.9,.4],[.7,.34]]:kind==='bench'?[[.72,.4]]:[[.46,.4]];
      const r=ydPlace([[i,j],[i+.35,j-.1],[i-.3,j+.08]],sz);
      if(r) ydAdd(props,kind,kind+':'+n,r,{res:'',step:0});
      n++;
    }
    // a few low hedges on the empty outer paving, between the phase rows
    for(const [u,v] of [[25,9.15],[39,9.15],[53,9.05],[67,-9.55],[81,-9.55]]){
      const [i,j]=uvIJ(u,v);
      const r=ydPlace([[i,j]],[[.8,.36]]);
      if(r) ydAdd(props,'hedge','hedge:e'+u,r,{res:'',step:0});
    }
  }
  // one lamp and one bin on the cleared grass just outside the west fence
  for(const [kind,uvs,sz] of [['lamp',[[30,-32.05],[48,-32.15],[62,-32]],[[.36,.3]]],['bin',[[33.2,-32.05],[51,-32.1]],[[.4,.32]]]]){
    const cands=uvs.map(([u,v])=>uvIJ(u,v));
    const r=ydPlace(cands,sz);
    if(r) ydAdd(props,kind,kind,r,{res:'',step:0});
  }
  YD._occ=null;
  return {sig,props};
}
function ydPlan(){
  const sig=ydLayoutSig();
  if(!YD.plan||YD.plan.sig!==sig) YD.plan=ydBuildPlan();
  return YD.plan;
}
/* ---------- drawing ---------- */
function ydStackRaw(g,p){
  const res=p.res, step=p.step, col=(typeof RCOL!=='undefined'&&RCOL[res])||'#c98a4a';
  const i0=p.i0,j0=p.j0,i1=p.i1,j1=p.j1,cx=(i0+i1)/2,cy=(j0+j1)/2;
  const sh=P(cx,cy,0);
  ell(g,sh[0]+2,sh[1]+1,12,5,'rgba(28,20,10,.24)');
  box(g,i0+.05,j0+.08,i1-.05,j0+(j1-j0)*.58,0,1.2,'#a87848',{hl:false,top:'#c49662'});
  const spots=[[.3,.32,1.35],[.66,.36,1.35],[.42,.24,4.1],[.7,.3,4.3]];
  const n=Math.min(spots.length,step+1);
  for(let k=0;k<n;k++){
    const s=spots[k];
    const q=P(i0+(i1-i0)*s[0],j0+(j1-j0)*s[1],s[2]);
    cargoIconRaw(g,q[0],q[1]-1,res,k>=2?.62:.8);
  }
  if(step>=3) box(g,i0+(i1-i0)*.48,j0+(j1-j0)*.46,i1-.06,j1-.06,0,2.2+(step-3)*1.3,col,{hl:false,top:shade(col,1.16)});
  if(SEAS===3){const t=P(cx,cy,3.4); ell(g,t[0],t[1]-1,8,3,'rgba(255,255,255,.75)');}
}
function ydHedgeRaw(g,x,y){
  ell(g,x+2,y+1,16,4.5,'rgba(20,40,10,.22)');
  const C=SEAS===3?['#66786c','#d5dee4','#f4f7f8']:SEAS===2?['#8a5524','#c48438','#e6b15a']:['#2c6430','#3d8640','#6bb456'];
  ell(g,x-8,y-3,7.5,4.6,C[0]); ell(g,x+7,y-3,7.5,4.6,C[0]); ell(g,x,y-6,8,5,C[1]); ell(g,x-1,y-8,3.6,2.2,C[2]);
}
function ydPotRaw(g,x,y){
  ell(g,x+1,y+1,7,3,'rgba(0,0,0,.2)');
  g.fillStyle='#7a4030'; g.beginPath(); g.moveTo(x-6,y-8); g.lineTo(x+6,y-8); g.lineTo(x+4.6,y); g.lineTo(x-4.6,y); g.closePath(); g.fill();
  g.fillStyle='#a85c40'; g.fillRect(x-6.4,y-10,12.8,2.5);
  const leaf=SEAS===3?'#c5d0c8':SEAS===2?'#d09040':'#3c8638';
  ell(g,x,y-14,6.2,5,leaf); ell(g,x-2,y-16,3,2.2,SEAS===3?'#e8eeea':'#72c25c');
  if(SEAS===0){ell(g,x-2.2,y-17,1.3,1.15,'#ffb4cc'); ell(g,x+2.4,y-15,1.15,1,'#ffe070');}
}
function ydBenchRaw(g,x,y){
  ell(g,x+1,y+1,12,3.6,'rgba(0,0,0,.18)');
  g.fillStyle='#6a4228'; g.fillRect(x-10,y-2,2.6,6); g.fillRect(x+7.4,y-2,2.6,6);
  g.fillStyle='#c9a06a'; g.fillRect(x-12,y-5,24,3.2);
  g.fillStyle='#8a5e3a'; g.fillRect(x-12,y-11,24,2);
  g.fillStyle='#6a4228'; g.fillRect(x-10,y-11,2,6); g.fillRect(x+8,y-11,2,6);
}
function ydCartRaw(g,x,y){
  ell(g,x+2,y+2,13,4,'rgba(0,0,0,.2)');
  g.fillStyle='#3a2c24'; g.beginPath(); g.arc(x-7,y,4.2,0,TAU); g.arc(x+6,y,4.2,0,TAU); g.fill();
  g.fillStyle='#efe4d4'; g.beginPath(); g.arc(x-7,y,1.7,0,TAU); g.arc(x+6,y,1.7,0,TAU); g.fill();
  g.fillStyle='#8a5a34'; g.fillRect(x-10,y-7,18,4.2);
  g.strokeStyle='#5a3a22'; g.lineWidth=1.5; g.beginPath(); g.moveTo(x+8,y-5); g.lineTo(x+15,y-13); g.moveTo(x+6,y-5); g.lineTo(x+12,y-13); g.stroke();
  g.fillStyle='#c48448'; g.fillRect(x-4,y-13,8,6); g.fillStyle='#e8c088'; g.fillRect(x-4,y-14.2,8,2);
}
function ydJackRaw(g,x,y){
  ell(g,x+1,y+1,12,3.4,'rgba(0,0,0,.18)');
  g.strokeStyle='#3e4650'; g.lineWidth=2.1; g.beginPath(); g.moveTo(x-11,y-1); g.lineTo(x+7,y-1); g.moveTo(x-9,y+1.6); g.lineTo(x+5,y+1.6); g.stroke();
  g.fillStyle='#2e343c'; g.fillRect(x+3,y-5,7,4.5);
  g.fillStyle='#e2b030'; g.fillRect(x+4.2,y-8,4,3.2);
  g.strokeStyle='#2a3036'; g.lineWidth=1.7; g.beginPath(); g.moveTo(x+6.2,y-8); g.lineTo(x+6.2,y-16); g.lineTo(x+12,y-16); g.stroke();
  g.fillStyle='#1a1c20'; g.beginPath(); g.arc(x-2,y+1,2.3,0,TAU); g.fill();
}
function ydPickupRaw(g,x,y){
  ell(g,x+2,y+3,20,6.5,'rgba(0,0,0,.22)');
  g.fillStyle='#6b5140'; g.fillRect(x-18,y-8,20,8);
  g.fillStyle='#8b6a4c'; g.fillRect(x-18,y-10,20,3);
  g.fillStyle='#b87440'; g.fillRect(x-15,y-14,7,4); g.fillRect(x-7,y-15,8,4);
  g.fillStyle='#e6c090'; g.fillRect(x-15,y-14,2.2,4);
  g.fillStyle='#2c5e86'; g.fillRect(x+2,y-16,13,12);
  g.fillStyle='#d5eaf6'; g.fillRect(x+4,y-14,8,6);
  g.fillStyle='#1a3348'; g.fillRect(x+2,y-5,13,3);
  g.fillStyle='#1a1c20'; g.beginPath(); g.arc(x-8,y+1,3.4,0,TAU); g.arc(x+8,y+1,3.4,0,TAU); g.fill();
  g.fillStyle='#d5d8dc'; g.beginPath(); g.arc(x-8,y+1,1.4,0,TAU); g.arc(x+8,y+1,1.4,0,TAU); g.fill();
}
function ydBinRaw(g,x,y){
  ell(g,x+1,y+1,6,2.6,'rgba(0,0,0,.2)');
  g.fillStyle='#3d4e3c'; g.fillRect(x-5,y-12,10,12);
  g.fillStyle='#2a3828'; g.fillRect(x-5.4,y-13.4,10.8,2.2);
  g.fillStyle='#8aaa6a'; g.fillRect(x-3,y-8,6,1.8);
}
function ydLampRaw(g,x,y){
  ell(g,x+1,y+1,5,2.2,'rgba(0,0,0,.2)');
  g.fillStyle='#2a2622'; g.fillRect(x-1.3,y-22,2.6,22);
  g.fillStyle='#c9ced4'; g.fillRect(x-1.3,y-22,.7,22);
  g.fillStyle='#f6e7b0'; g.beginPath(); g.arc(x,y-24,3.1,0,TAU); g.fill();
  g.strokeStyle='#3a342c'; g.lineWidth=1; g.beginPath(); g.arc(x,y-24,3.6,0,TAU); g.stroke();
}
const YD_ART={
  hedge:['yd:hedge',[-20,-16,22,8],ydHedgeRaw],
  planter:['yd:pot',[-12,-22,14,6],ydPotRaw],
  bench:['yd:bench',[-16,-16,16,8],ydBenchRaw],
  cart:['yd:cart',[-16,-20,20,8],ydCartRaw],
  jack:['yd:jack',[-16,-20,16,8],ydJackRaw],
  pickup:['yd:pickup',[-24,-24,22,10],ydPickupRaw],
  bin:['yd:bin',[-10,-18,10,6],ydBinRaw],
  lamp:['yd:lamp',[-8,-32,10,6],ydLampRaw]
};
function ydDrawProp(ctx,p){
  // liveSprite, not sprite(): once the picture exists it blits even when the per-frame
  // miss budget is already spent (night fit spends that budget on lit windows).
  if(p.kind==='stack'){
    const head=58;
    const box=[Math.floor((p.i0-p.j1)*HW-26),Math.floor((p.i0+p.j0)*HH-head),Math.ceil((p.i1-p.j0)*HW+26),Math.ceil((p.i1+p.j1)*HH+12)];
    const sig=p.res+'|'+p.step+'|'+SEAS+'|'+p.i0.toFixed(2)+'|'+p.j0.toFixed(2);
    liveSprite(ctx,'ydc:'+p.id,box,sig,1e-6,g=>ydStackRaw(g,p));
    return;
  }
  const A=YD_ART[p.kind]; if(!A) return;
  const [x,y]=P(p.cx,p.cy), b=A[1];
  const box=[x+b[0],y+b[1],x+b[2],y+b[3]];
  liveSprite(ctx,'yds:'+p.id,box,SEAS+'|'+p.cx.toFixed(2)+'|'+p.cy.toFixed(2),1e-6,g=>A[2](g,x,y));
}
function ydDropCache(){
  if(typeof LIVE!=='undefined') for(const id of [...LIVE.keys()]){const s=String(id); if(s.indexOf('ydc:')===0||s.indexOf('yds:')===0) LIVE.delete(id);}
}
function ydObjs(ctx,objs,inView){
  if(!ydSpritesOn()){
    if(YD.drawn){ydDropCache(); YD.drawn=false;}
    YD.hits=[];
    return;
  }
  const plan=ydPlan();
  YD.hits=plan.props;
  YD.drawn=true;
  for(const p of plan.props){
    const q=P(p.cx,p.cy);
    if(!inView(q[0],q[1],120)) continue;
    objs.push({k:p.k,f:()=>ydDrawProp(ctx,p)});
  }
}
function ydCached(){
  const keys=[]; let n=0;
  if(typeof LIVE!=='undefined') for(const [id,e] of LIVE){const s=String(id); if((s.indexOf('ydc:')===0||s.indexOf('yds:')===0)&&e&&e.sig){n++; keys.push(s+'='+e.sig+'@'+(e.sc||0).toFixed(4));}}
  keys.sort();
  return {n,key:keys.join('|')};
}
function ydInfo(){
  const on=ydSpritesOn(), c=on?ydCached():{n:0,key:''};
  const props=on&&YD.plan?YD.plan.props:[];
  const kinds={};
  for(const p of props) kinds[p.kind]=(kinds[p.kind]||0)+1;
  return {n:c.n,key:c.key,on,ground:ydGroundOn(),
    hits:props.map(p=>({id:p.id,kind:p.kind,i0:+p.i0.toFixed(3),j0:+p.j0.toFixed(3),i1:+p.i1.toFixed(3),j1:+p.j1.toFixed(3)})),
    stacks:props.filter(p=>p.kind==='stack').map(p=>p.id), kinds};
}
function ydAudit(){
  const props=YD.plan?YD.plan.props:[];
  YD._occ=props;
  const bad=[];
  for(const p of props){const why=ydBlocked(p,p.id); if(why) bad.push({id:p.id,kind:p.kind,why});}
  YD._occ=null;
  return bad;
}
/* worn paving, baked into the ground chunks */
function ydWearSegs(){
  const sig=ydLayoutSig();
  if(YD._wseg&&YD._wsig===sig) return YD._wseg;
  const segs=[];
  for(const b of MAIN_BLD){
    if(!S.buildings[b.id]||!S.buildings[b.id].lvl||!LOTS[b.id]) continue;
    const d=doorOf(LOTS[b.id]);
    segs.push([d,lanePt(d,0)]);
  }
  if(typeof premOpen==='function'&&premOpen()) for(const b of PREM_BLD){
    if(!S.buildings[b.id]||!S.buildings[b.id].lvl||!LOTS[b.id]) continue;
    const d=doorOf(LOTS[b.id]);
    segs.push([d,uvIJ(d[0]+d[1],PROW.va)]);
  }
  YD._wseg=segs; YD._wsig=sig; return segs;
}
function ydWearHit(i,j){
  const ci=i+.5,cj=j+.5, segs=ydWearSegs();
  for(let s=0;s<segs.length;s++){
    const a=segs[s][0],b=segs[s][1],abx=b[0]-a[0],aby=b[1]-a[1],l2=abx*abx+aby*aby||1;
    const t=((ci-a[0])*abx+(cj-a[1])*aby)/l2;
    if(t<.14||t>.86) continue;
    const dx=ci-(a[0]+abx*t), dy=cj-(a[1]+aby*t);
    if(dx*dx+dy*dy<.2) return true;
  }
  return false;
}
function ydWearMark(ctx,i,j,lane){
  if(!ydGroundOn()) return;
  if(typeof premPlinth==='function'&&premPlinth(i,j)) return;
  if(!ydWearHit(i,j)) return;
  if(lane){const [x,y]=P(i+.38,j+.62); ell(ctx,x,y,2.4,1.15,SEAS===3?'rgba(60,70,80,.2)':'rgba(90,62,32,.24)'); return;}
  fillP(ctx,[P(i+.1,j+.1),P(i+.9,j+.1),P(i+.9,j+.9),P(i+.1,j+.9)],SEAS===3?'rgba(70,80,90,.14)':'rgba(78,52,28,.16)');
}
function ydGrassSpots(){
  if(YD._grass) return YD._grass;
  const out=[];
  const push=(i,j,k)=>{if(zoneAt(i,j)!=='grass'||isForestPt(i,j)) return; out.push([i,j,k]);};
  if(typeof PROW!=='undefined'){
    for(let u=PROW.u0+1.2;u<PROW.u1+5;u+=2.35){
      const v=PROW.v0-1.05, h=hash2((u*10)|0,(v*10)|0);
      push((u+v)/2,(u-v)/2,h);
      if(h>.72) push((u+.4+v)/2,(u+.4-v)/2,hash2((u*3)|0,9));
    }
  }
  for(const [i,j] of [[-1.2,6.5],[2.4,-2.8],[8.2,-3.4],[1.5,14],[44.5,6.2]]) push(i,j,hash2((i*7)|0,(j*5)|0));
  YD._grass=out; return out;
}
function ydGrassDraw(ctx,x0,y0,x1,y1){
  if(!ydGroundOn()) return;
  for(const [i,j,h] of ydGrassSpots()){
    const [x,y]=P(i,j); if(x<x0-16||x>x1+16||y<y0-16||y>y1+16) continue;
    if(h>.62){ell(ctx,x+1,y+1,3.2,1.6,'#8d8a84'); ell(ctx,x-1,y-.6,2.2,1.3,'#b7b3ab');}
    else {ctx.strokeStyle=SEAS===2?'rgba(120,90,30,.45)':'rgba(40,90,30,.4)'; ctx.lineWidth=1.15; ctx.beginPath();
      ctx.moveTo(x-3,y-2); ctx.lineTo(x,y+1); ctx.lineTo(x+3,y-3); ctx.moveTo(x+4,y-1); ctx.lineTo(x+5,y+1); ctx.stroke();}
  }
}
