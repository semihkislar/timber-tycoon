'use strict';
/* ===================== v2.64 LOG YARD STORAGE =====================
   The Log Yard used to hold 3 minutes of the collectors' output, so it filled almost at once and the crews stood idle.
   - Base: the yard holds YARD_SEC (10 min) of the collectors' potential output, never less than 600 × forest value logs.
   - Upgrades: S.yard.lvl 0..YARD_MAX, each level +YARD_STEP of that (Lv 10 = 60 min). Prices follow forest value
     (YARD_COST0 × YARD_GROW^L × cs()) and at least YARD_INC_SEC × YARD_INC_GROW^L seconds of income. The price of the next level
     is set once, when that level comes up (S.yard.pl / S.yard.price), so it does not chase a growing income. Rebuilt each run.
   - Scrap sale: logs that neither the Wood Chipper's chute nor the Power Plant take are sold as scrap at YARD_SCRAP of a log's
     price, so the collectors keep working. Logs stay unsellable on the Market (canSell('logs') is false); this is a
     separate, cheap outlet. The scrap buyer takes at most YARD_SCRAP_CAP × the logs the mills use, so hiring collectors far
     beyond what the mills can saw still idles them (the gain stays bounded). S.yard.sell turns it off (the pre-v2.64
     behaviour: collectors idle). */
const YARD_SEC=600, YARD_STEP=.5, YARD_MAX=10, YARD_COST0=2000, YARD_GROW=4, YARD_INC_SEC=20, YARD_INC_GROW=1.5, YARD_SCRAP=.3, YARD_SCRAP_CAP=.5;
let yardScrapCapS=0;   // last tick's scrap limit per second (UI)
function yardState(){let y=S.yard;if(!y||typeof y!=='object'||Array.isArray(y)) y=S.yard={lvl:0,sell:true,sold:0,earned:0,pl:-1,price:0};return y;}
function yardNorm(s){const y=s.yard&&typeof s.yard==='object'&&!Array.isArray(s.yard)?s.yard:{};
  s.yard={lvl:Math.max(0,Math.min(YARD_MAX,Math.floor(+y.lvl||0))),sell:y.sell!==false,sold:isFinite(y.sold)&&y.sold>0?+y.sold:0,earned:isFinite(y.earned)&&y.earned>0?+y.earned:0,
    pl:Number.isInteger(y.pl)?y.pl:-1,price:isFinite(y.price)&&y.price>0?+y.price:0};return s.yard;}
function yardLvl(){return yardState().lvl;}
function yardMul(l){return 1+YARD_STEP*(l===undefined?yardLvl():l);}
function yardSecs(l){return YARD_SEC*yardMul(l);}
function yardPrice(l){return Math.max(YARD_COST0*cs()*Math.pow(YARD_GROW,l),YARD_INC_SEC*Math.pow(YARD_INC_GROW,l)*(coinRate||0));}
function yardCost(l){const y=yardState(),cur=l===undefined||l===y.lvl;l=cur?y.lvl:l;if(l>=YARD_MAX) return Infinity;
  if(!cur) return yardPrice(l);
  if(y.pl!==l||!(y.price>0)){y.pl=l;y.price=yardPrice(l);}   // v2.64.1: set once when the level comes up (same rule as priceLock)
  return y.price;}
function buyYard(){const y=yardState(),c=yardCost();if(!(c<Infinity)||S.coins+1e-9<c) return false;S.coins-=c;y.lvl++;
  if(typeof sfx==='function') sfx('buy');if(typeof haptic==='function') haptic(8);
  if(typeof toast==='function') toast(`🪵 Log Yard Lv <b>${y.lvl}</b>: room for <b>${fmtTime(yardSecs())}</b> of logs.`,2600);
  if(typeof render==='function') render();return true;}
function yardSellOn(){return yardState().sell!==false;}
function yardScrapPrice(){return price('logs')*YARD_SCRAP;}
// the logs left after the chute and the boiler: sold as scrap (returns [logs sold, coins])
function yardScrap(n,use,dt){const cap=YARD_SCRAP_CAP*Math.max(0,use||0);if(dt>0) yardScrapCapS=cap/dt;n=Math.min(n,cap);if(!(n>1e-12)||!yardSellOn()) return [0,0];const y=yardState(),c=n*yardScrapPrice();y.sold+=n;y.earned+=c;return [n,c];}
/* ---------- UI: the Log Yard card on the Crew sheet ---------- */
let yardSig='';
function updateYard(){
  if(typeof curSheet!=='undefined'&&curSheet!=='crew') return;const box=$('yardBox');if(!box) return;
  const y=yardState(),cap=logCap(),c=yardCost(),max=y.lvl>=YARD_MAX,f=Math.min(1,S.res.logs/Math.max(1e-9,cap)),lr=logRatePot();
  const sig=y.lvl+'|'+y.sell+'|'+max;
  if(sig!==yardSig){yardSig=sig;
    box.innerHTML=`<div class="card yard-card"><div class="ic">🪵</div><div><div class="nm">Log Yard <span class="cnt">Lv ${y.lvl}/${YARD_MAX}</span></div><div class="ds" id="yardDs"></div><div class="pbar"><i id="yardBar"></i></div></div>
      <button class="btn buy" id="yardBuy"></button></div>
      <label class="yard-sell"><input type="checkbox" id="yardSell" ${y.sell?'checked':''}> 🪙 Sell overflow logs as scrap (${Math.round(YARD_SCRAP*100)}% of a log's price). The buyer takes up to ${Math.round(YARD_SCRAP_CAP*100)}% of what your mills use</label>`;
    $('yardBuy').onclick=()=>buyYard();
    $('yardSell').onchange=e=>{yardState().sell=!!e.target.checked;yardSig='';if(typeof render==='function') render();};}
  const ds=$('yardDs'),t=`${fmt(S.res.logs)} / ${fmt(cap)} logs · holds ${fmtTime(yardSecs())} of output${lr>0?` · full in ${fmtTime(Math.max(0,(cap-S.res.logs)/Math.max(1e-9,lr-(rates.logs?rates.logs.c:0))))}`:''}${y.sell&&yardScrapCapS>0?` · scrap ≤ ${fr(yardScrapCapS)}/s`:''}${y.sold>0?` · scrap sold 🪙${fmt(y.earned)}`:''}`;
  if(ds&&ds._t!==t){ds.textContent=t;ds._t=t;}
  const bar=$('yardBar');if(bar) bar.style.width=(f*100).toFixed(1)+'%';
  const b=$('yardBuy');if(b){const h=max?'Max':costBtnHtml(`⬆ +${fmtTime(YARD_SEC*YARD_STEP)}`,c);if(b._h!==h){b.innerHTML=h;b._h=h;}b.disabled=max||S.coins+1e-9<c;}
}
