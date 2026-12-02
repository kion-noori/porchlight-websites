async () => {
  const r={};
  // scroll through to trigger lazy images
  for (let y=0;y<document.body.scrollHeight;y+=400){window.scrollTo(0,y);await new Promise(s=>setTimeout(s,60));}
  await new Promise(s=>setTimeout(s,800));
  const W=document.documentElement.clientWidth;
  r.scrollW=document.documentElement.scrollWidth; r.W=W;
  r.broken=[...document.images].filter(i=>!(i.complete&&i.naturalWidth>0)).map(i=>i.currentSrc||i.src);
  r.imgs=document.images.length;
  // elements sticking out horizontally
  r.wide=[];
  for (const e of document.querySelectorAll('body *')){
    const b=e.getBoundingClientRect(); const cs=getComputedStyle(e);
    if(b.width>0 && (b.right>W+1 || (b.left< -1 && b.right>0)) && cs.position!=='fixed'){
      let p=e.parentElement, clipped=false;
      while(p){const pc=getComputedStyle(p); if(pc.overflowX==='hidden'||pc.overflowX==='clip'||pc.overflow==='hidden'){ if(p!==document.body&&p!==document.documentElement){clipped=true;break;} } p=p.parentElement;}
      if(!clipped) r.wide.push(e.tagName+'.'+(e.className||'').toString().slice(0,30)+' '+Math.round(b.left)+'-'+Math.round(b.right));
    }
  }
  r.wide=r.wide.slice(0,8);
  // text cut-off: elements where text overflows its box with hidden overflow
  r.cut=[];
  for (const e of document.querySelectorAll('h1,h2,h3,p,a,span,li,div,blockquote,cite,strong')){
    const cs=getComputedStyle(e);
    if(e.children.length===0 && e.textContent.trim() && (e.scrollWidth>e.clientWidth+2) && (cs.overflow==='hidden'||cs.overflowX==='hidden'||cs.textOverflow==='ellipsis'))
      r.cut.push(e.tagName+': '+e.textContent.trim().slice(0,40));
  }
  // fixed bottom bar
  const fixed=[...document.querySelectorAll('body *')].filter(e=>{const cs=getComputedStyle(e);return (cs.position==='fixed'||cs.position==='sticky') && e.getBoundingClientRect().height>0;});
  r.fixed=fixed.map(e=>{const b=e.getBoundingClientRect();return {tag:e.tagName,cls:(e.className||'').toString().slice(0,40),top:Math.round(b.top),bottom:Math.round(b.bottom),h:Math.round(b.height),pos:getComputedStyle(e).position,disp:getComputedStyle(e).display}});
  window.scrollTo(0,document.body.scrollHeight); await new Promise(s=>setTimeout(s,400));
  const H=window.innerHeight;
  const bars=fixed.filter(e=>{const b=e.getBoundingClientRect();return getComputedStyle(e).position==='fixed' && b.bottom>=H-2 && b.top>H/2;});
  if(bars.length){
    const barTop=Math.min(...bars.map(e=>e.getBoundingClientRect().top));
    // last visible text node element in page (excluding bar)
    const els=[...document.querySelectorAll('footer *, footer')].filter(e=>e.children.length===0&&e.textContent.trim()&&!bars.some(b=>b.contains(e)));
    const last=els.length?els[els.length-1]:null;
    r.bar={barTop:Math.round(barTop), lastText: last?last.textContent.trim().slice(0,30):null, lastBottom: last?Math.round(last.getBoundingClientRect().bottom):null};
    r.bar.covered = last ? last.getBoundingClientRect().bottom > barTop : null;
  }
  // overlapping text check: headings/paragraph pairs whose rects intersect (siblings)
  r.overlap=[];
  const T=[...document.querySelectorAll('h1,h2,h3,p,li,blockquote,.btn,a.btn,button')].filter(e=>{const b=e.getBoundingClientRect();return b.width>0&&b.height>0&&getComputedStyle(e).visibility!=='hidden'});
  for(let i=0;i<T.length;i++)for(let j=i+1;j<T.length;j++){
    const a=T[i],b=T[j]; if(a.contains(b)||b.contains(a))continue;
    const x=a.getBoundingClientRect(),y=b.getBoundingClientRect();
    const ix=Math.min(x.right,y.right)-Math.max(x.left,y.left), iy=Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top);
    if(ix>4&&iy>4) r.overlap.push(a.tagName+':'+a.textContent.trim().slice(0,25)+' X '+b.tagName+':'+b.textContent.trim().slice(0,25));
  }
  r.overlap=r.overlap.slice(0,6);
  const ifr=[...document.querySelectorAll('iframe')]; r.iframes=ifr.map(f=>({src:f.src.slice(0,80),w:Math.round(f.getBoundingClientRect().width),h:Math.round(f.getBoundingClientRect().height)}));
  r.ogimg=(document.querySelector('meta[property="og:image"]')||{}).content||null;
  r.ogtitle=(document.querySelector('meta[property="og:title"]')||{}).content||null;
  r.links=[...document.querySelectorAll('a[href]')].map(a=>a.href);
  window.scrollTo(0,0);
  return r;
}
