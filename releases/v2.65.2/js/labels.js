/* v2.65.2 scene labels.
   A pill used to sit on a fixed offset from its building. On a full factory the level
   tag and the status chip of one building covered each other, a Phase 1 chip reached
   the next roof, and the lot tags by the Research Lab piled up.
   Every screen-space pill now joins one list. After the overlays have asked for their
   labels, lbFlush places them by priority: a higher pill keeps its anchor, a lower one
   steps aside, and an info-only label hides when it still cannot find a gap. The
   result is cached on the label set, so a settled camera does not lay them out again.
   {lo:1} still drops out first while dcCalm() (v2.44). Alerts, level tags and status
   chips stay. Nothing here writes the save or the economy. */
function lbBegin(){
  scene.lbOn=true; scene.lbQ=[]; scene.lbBoxes=[]; scene.lbHid=0;
}
function lbPri(o,txt){
  if(o&&o.pri) return o.pri;
  const t=txt||'';
  if(/🔥|⛔|🔧|⚠|Broken|Damaged|FULL|Retool|No fuel|depleted/.test(t)) return 100;
  if(/daily contract|New order|orders!/.test(t)) return 66;
  if(/^Lv | Lv /.test(t)) return 72;
  if(/⏳|♻/.test(t)) return 76;
  if(o&&o.lo) return 44;
  return 60;
}
/* the visible pill box, in the same units pillRaw returns */
function lbSize(txt,o){
  o=o||{}; const fs=o.fs||11, g=scene.ctx;
  g.save(); g.font='800 '+fs+'px system-ui,sans-serif';
  const tw=g.measureText(txt).width; g.restore();
  const ic=o.icon?fs+4:0;
  return {w:tw+ic+(o.padX!=null?o.padX:14), h:fs+(o.padY!=null?o.padY:9)};
}
function lbPill(ctx,x,y,txt,o){
  o=o||{};
  const sz=lbSize(txt,o);
  const rec={x,y,w:sz.w,h:sz.h,txt,o,pri:lbPri(o,txt),pin:!!o.pin,stick:!!o.stick,lo:!!o.lo,near:o.near,a:ctx.globalAlpha==null?1:ctx.globalAlpha};
  if(o.pin){
    const r=pillCached(ctx,x,y,txt,o);
    rec.drawn=true; rec.fx=r[0]; rec.fy=r[1]; rec.fw=r[2]; rec.fh=r[3];
    rec.w=r[2]; rec.h=r[3]; rec.x=r[0]+r[2]/2; rec.y=r[1]+r[3]/2;
    scene.lbQ.push(rec);
    return r;
  }
  scene.lbQ.push(rec);
  return [x-sz.w/2,y-sz.h/2,sz.w,sz.h];
}
/* a chip drawn by hand (the round advisor badge) that later pills must clear */
function lbObstacle(x,y,w,h){
  if(!scene.lbOn||!(w>0)||!(h>0)) return;
  scene.lbQ.push({x:x+w/2,y:y+h/2,w,h,txt:'',o:null,pri:90,pin:true,box:true,lo:false,a:1,fx:x,fy:y,fw:w,fh:h,drawn:true});
}
function lbHit(a,b,gap){
  return a.x0<b.x0+b.w+gap && a.x0+a.w+gap>b.x0 && a.y0<b.y0+b.h+gap && a.y0+a.h+gap>b.y0;
}
function lbSolve(q){
  const gap=3, n=q.length;
  const ord=q.map((_,i)=>i).sort((a,b)=>{
    const pa=q[a].pin?1000:q[a].pri, pb=q[b].pin?1000:q[b].pri;
    if(pb!==pa) return pb-pa;
    if(q[a].y!==q[b].y) return q[a].y-q[b].y;
    return a-b;
  });
  const placed=[], out=new Array(n);
  const onScreen=b=>b.y0>=4 && b.x0>=2 && b.y0+b.h<=scene.h-4 && b.x0+b.w<=scene.w-2;
  const free=b=>{for(let i=0;i<placed.length;i++) if(lbHit(b,placed[i],gap)) return false; return true;};
  for(const i of ord){
    const r=q[i];
    if(r.pin){
      const b={x0:r.fx!=null?r.fx:r.x-r.w/2,y0:r.fy!=null?r.fy:r.y-r.h/2,w:r.fw||r.w,h:r.fh||r.h};
      out[i]={x:b.x0+b.w/2,y:b.y0+b.h/2,hide:false,b};
      if(b.w>0&&b.h>0) placed.push(b);
      continue;
    }
    const stepY=r.h+gap, stepX=Math.min(64,Math.max(18,r.w*0.4));
    const lim=r.stick?1:(r.near!=null?r.near:8);
    let spot=null;
    const tryAt=(x,y)=>{
      const b={x0:x-r.w/2,y0:y-r.h/2,w:r.w,h:r.h};
      if(!onScreen(b)||!free(b)) return false;
      spot={x,y,b}; return true;
    };
    tryAt(r.x,r.y);
    for(let s=1;s<=lim && !spot;s++){
      const ys=[s,-s], xs=r.stick?[0]:[0,1,-1];
      for(const sy of ys){if(spot) break; for(const sx of xs){if(tryAt(r.x+sx*stepX, r.y+sy*stepY)) break;}}
    }
    if(!spot && !r.stick && (r.pri>=50||!r.lo)){
      for(let row=-14;row<=18 && !spot;row++){
        if(row===0) continue;
        for(const col of [0,1,-1,2,-2]){if(tryAt(r.x+col*stepX, r.y+row*stepY)) break;}
      }
    }
    if(!spot){
      const keep=!r.lo || r.pri>=68;
      if(keep){const b={x0:r.x-r.w/2,y0:r.y-r.h/2,w:r.w,h:r.h}; spot={x:r.x,y:r.y,b,forced:true};}
      else {out[i]={hide:true}; scene.lbHid++; continue;}
    }
    out[i]=spot;
    placed.push(spot.b);
  }
  return out;
}
function lbKey(q){
  let s='';
  for(const r of q) s+=r.pri+'|'+(r.pin?1:0)+'|'+(r.lo?1:0)+'|'+r.txt+'|'+(r.x|0)+','+(r.y|0)+'|'+(r.w|0)+'x'+(r.h|0)+';';
  const c=scene.cam;
  return s+'@'+(c.x|0)+','+(c.y|0)+','+((c.z*100)|0)+'|'+scene.w+'x'+scene.h;
}
function lbFlush(ctx){
  const q=scene.lbQ||[]; scene.lbOn=false;
  const key=lbKey(q);
  let plan;
  if(scene.lbKey===key && scene.lbPlan && scene.lbPlan.length===q.length){plan=scene.lbPlan; scene.lbHit=(scene.lbHit||0)+1;}
  else {
    const t0=typeof performance!=='undefined'?performance.now():0;
    const solved=lbSolve(q);
    scene.lbMs=typeof performance!=='undefined'?performance.now()-t0:0;
    scene.lbKey=key;
    scene.lbPlan=solved.map((p,i)=>p&&!p.hide?{dx:p.x-q[i].x,dy:p.y-q[i].y,hide:false,forced:!!p.forced}:{hide:true});
    scene.lbMiss=(scene.lbMiss||0)+1;
    plan=scene.lbPlan;
  }
  const boxes=[];
  for(let i=0;i<q.length;i++){
    const r=q[i], p=plan[i];
    if(!p||p.hide){if(r.lo) scene.dcHid=(scene.dcHid||0)+1; continue;}
    let x,y,rect;
    if(r.drawn){
      rect=[r.fx,r.fy,r.fw,r.fh];
    } else {
      x=r.x+(p.dx||0); y=r.y+(p.dy||0);
      /* a freshly solved plan has x,y; a cached plan has dx,dy */
      if(p.x!=null){x=p.x; y=p.y;}
      ctx.save(); ctx.globalAlpha=r.a==null?1:r.a;
      rect=pillCached(ctx,x,y,r.txt,r.o);
      if(r.o&&r.o.pulse){const k=(scene.t*1.3)%1; ctx.globalAlpha=(1-k)*(r.a==null?1:r.a); ctx.strokeStyle=r.o.pulse; ctx.lineWidth=2.5; ctx.beginPath(); ctx.arc(x,y,rect[2]/2+k*16,0,TAU); ctx.stroke();}
      ctx.restore();
    }
    if(rect&&rect[2]>0&&rect[3]>0) boxes.push({x:rect[0],y:rect[1],w:rect[2],h:rect[3],t:r.txt||'',pri:r.pri});
  }
  scene.lbBoxes=boxes; scene.lbQ=null;
}
/* one building, two slots: the level tag above, the status chip below, both shifted
   off the lane so a Phase 1 chip does not sit on the Phase 2 roof. */
function bldLvTxt(b,st){
  const ms=msCount(st.lvl);
  return 'Lv '+st.lvl+(ms?' '+'★'.repeat(Math.min(ms,6)):'')+(typeof specTag==='function'?specTag(b.id):'')+(typeof wsBlocked==='function'&&wsBlocked(b.id)?' 🔒':'')+(typeof wsSetTag==='function'?wsSetTag(b.id):'');
}
function bldSlots(L){
  const top=L.top||P(L.ci,L.cj,28);
  let sx,sy; [sx,sy]=w2s(top[0],top[1]);
  const z=scene.cam.z;
  let di=0,dj=0;
  if(L.prem){const west=L.col==='B'; di=west?-0.9:0.9; dj=west?0.9:-0.9;}
  else if(L.face==='I'){di=-0.9; dj=0.9;}
  else if(L.face==='J'){di=0.9; dj=-0.9;}
  sx+=(di-dj)*32*z; sy+=(di+dj)*16*z;
  return {lv:[sx,sy-16], st:[sx,sy+10]};
}
function bldLabels(ctx,b,L,st,showTags){
  const bs=bstat[b.id]; if(!bs||!L.top) return '';
  const bfs=isFinite(bs.fs)?bs.fs:bs.f, starved=st.on&&!!bs.lim&&bfs<0.95;
  const hov=scene.hover===b.id||(typeof sheetBld!=='undefined'&&sheetBld===b.id);
  const sl=bldSlots(L), ms=msCount(st.lvl);
  const rt=typeof specRetool==='function'?specRetool(b.id):0;
  if(rt>0&&!S.fires[b.id]) pill(ctx,sl.lv[0],(showTags?sl.lv[1]:sl.st[1])-22,'🔧 Retooling '+Math.ceil(rt)+'s',{fs:10.5,bg:'#5b6067',fg:'#fff',stroke:'#c9d0d8',padX:12,padY:7,pri:100,near:6});
  if(showTags){
    pill(ctx,sl.lv[0],sl.lv[1],bldLvTxt(b,st),{lo:!hov,fs:hov?12:10.5,bg:hov?'#fff6e0':'rgba(43,27,14,.78)',fg:hov?'#7a4a10':(ms?'#ffe27a':'#fff6e0'),stroke:hov?'#e8a020':null,padX:12,padY:7,pri:72,near:5});
  }
  if(S.fires[b.id]) return 'fire';
  if(bs.full&&st.on){pill(ctx,sl.st[0],sl.st[1],'⛔ FULL',{bg:'#c4463d',fg:'#fff',fs:11.5,stroke:'#ffd2cc',padX:12,padY:7,pri:100,near:4}); return 'full';}
  if(starved){advBadge(ctx,b.id,sl.st[0],sl.st[1]+8,scene.t); return 'wait';}
  if(!st.on) return 'zzz';
  return '';
}
