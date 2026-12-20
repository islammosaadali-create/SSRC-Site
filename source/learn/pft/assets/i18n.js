/* Extra subtitle/notes languages. Video and voice stay English.
   TR[lang][english text] = translation. Missing entries fall back to English. */
window.LANGS=['ar','en','fr','es','de'];
window.TR=window.TR||{fr:{},es:{},de:{}};
window.TRN=s=>String(s).replace(/\s+/g,' ').trim();
window.L2=(a,e)=>{const o={ar:a,en:e},k=TRN(e);for(const l of ['fr','es','de'])o[l]=TR[l][k]??e;return o};
