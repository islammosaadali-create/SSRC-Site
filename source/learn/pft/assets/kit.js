/* Shared helpers for SSRC lesson scenes. Loaded before each lesson's data. */
window.SSRC=(()=>{
const L2=window.L2||((a,e)=>({ar:a,en:e}));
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
 steps:'<path d="M7 3c2 0 3 2 3 5s-1 5-3 5-3-2-3-5 1-5 3-5zM5 16h4v3a2 2 0 0 1-4 0zM17 7c2 0 3 2 3 5s-1 5-3 5-3-2-3-5 1-5 3-5zM15 20h4"/>',
 home:'<path d="M3 11l9-7.5 9 7.5M5.5 9.5V20h13V9.5M10 20v-5.5h4V20"/>',
 gym:'<path d="M3 20V9l9-5 9 5v11M3 20h18M7.5 14.5v-2M16.5 14.5v-2M7.5 13.5h9"/>',
 band:'<path d="M4 6c0 9 16 3 16 12M4 6a2 2 0 1 1 0 .1M20 18a2 2 0 1 1 0 .1"/>',
 log:'<path d="M6 3h11a2 2 0 0 1 2 2v16H6a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2zM8 8h7M8 12h7M8 16h4"/>',
 gauge:'<path d="M3.5 17a8.5 8.5 0 1 1 17 0M12 17l4-6"/><circle cx="12" cy="17" r="1"/>',
 list:'<path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"/>',
 fire:'<path d="M12 21.5c4 0 7-2.8 7-6.8 0-4.2-3.5-6.7-4.5-10.2-1 2.4-2.5 3.5-4 4.2.2-2-.3-4-1.5-5.2C8.5 7 5 9.8 5 14.7c0 4 3 6.8 7 6.8z"/>'
};
const svg=k=>`<svg viewBox="0 0 24 24" aria-hidden="true">${IC[k]}</svg>`;
const ico=(k,c,x,y,s,cls='pop d1')=>`<div class="ico ${cls}" style="left:${x};top:${y};width:${s}cqw;height:${s}cqw;background:${c};color:#fff">${svg(k)}</div>`;

/* Stick figures for movement patterns, 100x100 box. */
const FIGS={
 squat:'<circle cx="52" cy="16" r="7"/><path d="M50 23L44 50M44 50L66 52L62 80M62 80H72M48 30L74 34"/>',
 hinge:'<circle cx="74" cy="28" r="7"/><path d="M68 33L38 46M38 46L40 82M40 82H50M60 37V62M48 62H72"/>',
 push:'<circle cx="18" cy="52" r="7"/><path d="M25 55L86 68M30 57V76M86 68V76M8 78H94"/>',
 pull:'<path d="M26 8H74"/><circle cx="50" cy="26" r="7"/><path d="M38 8L36 24L45 34M62 8L64 24L55 34M50 33V62M50 62L45 90M50 62L55 90"/>',
 lunge:'<circle cx="50" cy="14" r="7"/><path d="M50 21V50M50 50L70 52L70 80M50 50L38 70L22 80M50 28V48"/>',
 carry:'<circle cx="50" cy="12" r="7"/><path d="M50 19V54M50 54L44 88M50 54L56 88M50 26L36 52M50 26L64 52"/><rect x="31" y="52" width="10" height="14" rx="2"/><rect x="59" y="52" width="10" height="14" rx="2"/>'
};
const fig=(k,x,y,s,cls='pop d1',c='#fff')=>`<svg class="${cls}" viewBox="0 0 100 100" style="position:absolute;left:${x};top:${y};width:${s}cqw;height:${s}cqw;fill:none;stroke:${c};stroke-width:5;stroke-linecap:round;stroke-linejoin:round">${FIGS[k]}</svg>`;
return {L2,IC,svg,ico,FIGS,fig};
})();
