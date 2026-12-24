/* Zet de puzzels op datum open (Nederlandse tijd) en toont een banner op de site. */
(function(){
  const open=["2027-01-01","2027-01-11","2027-01-18","2027-01-25"].map(d=>new Date(d+"T00:00:00+01:00"));
  const files=["index.html","week2.html","week3.html","week4.html"];
  const base=new URL(".",document.currentScript.src).href;
  const preview=new URLSearchParams(location.search).has("preview");
  const live=preview?4:open.filter(d=>Date.now()>=d).length;
  const T={nl:["Help de robot! Speel de januaripuzzel →","Deze storing gaat open op","Naar BoomkampOnline"],
    en:["Help the robot! Play the January puzzle →","This outage opens on","To BoomkampOnline"],
    de:["Hilf dem Roboter! Spiele das Januar-Rätsel →","Diese Störung öffnet am","Zu BoomkampOnline"]};
  const lang=()=>{const l=(new URLSearchParams(location.search).get("lang")||document.documentElement.lang||"nl").slice(0,2);return T[l]?l:"en"};
  const week=Number(document.currentScript.dataset.week||0);

  if(week){                      // puzzelpagina
    if(week<=live)return;
    const l=lang(),main=document.querySelector("main");
    const date=open[week-1].toLocaleDateString(l,{day:"numeric",month:"long",year:"numeric",timeZone:"Europe/Amsterdam"});
    const h=document.createElement("h1");h.textContent="🔒 "+T[l][1]+" "+date;
    const a=document.createElement("a");a.className="btn";a.href="/";a.textContent=T[l][2];
    const box=document.createElement("main");box.append(h,a);main.hidden=true;main.after(box);
    return;
  }
  if(!live||Date.now()>=new Date("2027-02-01T00:00:00+01:00"))return;   // banner op de site
  const a=document.createElement("a");
  a.style.cssText="display:block;position:sticky;top:0;z-index:200;background:#ff9d3c;color:#14181f;font-weight:700;text-align:center;padding:10px;text-decoration:none";
  const set=()=>{const l=lang();a.textContent="🤖 "+T[l][0];a.href=base+files[live-1]+"?lang="+l+(preview?"&preview":"")};
  set();document.body.prepend(a);
  // voorkom dat een vaste header de banner overlapt
  const adjust=()=>{
    const h=document.querySelector('.header');
    if(h && getComputedStyle(h).position==='fixed'){
      h.style.top = a.getBoundingClientRect().height + 'px';
      document.body.style.scrollPaddingTop = (a.getBoundingClientRect().height + h.getBoundingClientRect().height) + 'px';
    }
  };
  requestAnimationFrame(adjust);
  window.addEventListener('resize', adjust);
  new MutationObserver(set).observe(document.documentElement,{attributes:true,attributeFilter:["lang"]});
})();
