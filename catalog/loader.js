/* Local gzip bundle: no server, tracking or external requests. Modern Chromium/Firefox/Safari. */
(async()=>{try{
 const bytes=Uint8Array.from(atob(window.BIBLE_PACKED),c=>c.charCodeAt(0));
 const stream=new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
 window.BIBLE_DATA=JSON.parse(await new Response(stream).text());
 const script=document.createElement('script');script.src='app.js';document.body.appendChild(script);
}catch(error){document.getElementById('gate').textContent='Katalog se nepodařilo načíst. Použijte aktuální prohlížeč nebo Markdown INDEX.md. '+error.message;}})();
