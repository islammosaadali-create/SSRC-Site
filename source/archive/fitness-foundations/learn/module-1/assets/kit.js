/* Shared helpers for SSRC lesson scenes. Loaded before each lesson's data. */
window.SSRC=(()=>{
const L2=(a,e)=>({ar:a,en:e});
const IC={
 heart:'<path d="M12 20.5s-7.2-4.4-9.3-9A5 5 0 0 1 12 6.3a5 5 0 0 1 9.3 5.2c-2.1 4.6-9.3 9-9.3 9z"/>',
 strength:'<path d="M6.5 6.5v11M3.5 9v6M17.5 6.5v11M20.5 9v6M6.5 12h11"/>',
 endur:'<path d="M17 2.5l3.5 3.5-3.5 3.5M3.5 11V9.5A3.5 3.5 0 0 1 7 6h13.5M7 21.5L3.5 18 7 14.5M20.5 13v1.5A3.5 3.5 0 0 1 17 18H3.5"/>',
 flex:'<path d="M3.5 18a8.5 8.5 0 0 1 17 0M12 18l5-6"/>',
 body:'<circle cx="12" cy="4.5" r="2.5"/><path d="M12 8v7M7.5 11h9M9 21.5l3-6.5 3 6.5"/>',
 run:'<circle cx="15" cy="4" r="2"/><path d="M5 21l4-6 3 2 1-5 4 3h3M8 11l3-3 4 1 2 3"/>',
 bed:'<path d="M2.5 18V7M2.5 14h19v4M21.5 14v-2a3 3 0 0 0-3-3H10v5M6.5 11.5a1.5 1.5 0 1 0 0-.1"/>',
 up:'<path d="M3 20h4v-4h4v-4h4V8h4V4h2"/>',
 user:'<circle cx="12" cy="7" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 x:'<path d="M6 6l12 12M18 6L6 18"/>',
 check:'<path d="M4 12.5l5 5L20 6.5"/>',
 ruler:'<path d="M3 17L17 3l4 4L7 21zM7 13l2 2M10 10l2 2M13 7l2 2"/>',
 timer:'<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5M9.5 2.5h5"/>',
 shield:'<path d="M12 21.5s8-3.5 8-10V5l-8-3-8 3v6.5c0 6.5 8 10 8 10z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 brain:'<path d="M9 4a3 3 0 0 0-3 3 3 3 0 0 0-2 5 3 3 0 0 0 2 5 3 3 0 0 0 6 1V5a3 3 0 0 0-3-1zM15 4a3 3 0 0 1 3 3 3 3 0 0 1 2 5 3 3 0 0 1-2 5 3 3 0 0 1-6 1"/>',
 steps:'<path d="M7 3c2 0 3 2 3 5s-1 5-3 5-3-2-3-5 1-5 3-5zM5 16h4v3a2 2 0 0 1-4 0zM17 7c2 0 3 2 3 5s-1 5-3 5-3-2-3-5 1-5 3-5zM15 20h4"/>'
};
const svg=k=>`<svg viewBox="0 0 24 24" aria-hidden="true">${IC[k]}</svg>`;
const ico=(k,c,x,y,s,cls='pop d1')=>`<div class="ico ${cls}" style="left:${x};top:${y};width:${s}cqw;height:${s}cqw;background:${c};color:#fff">${svg(k)}</div>`;
return {L2,IC,svg,ico};
})();
