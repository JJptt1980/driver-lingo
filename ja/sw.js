const C='dl-ja-v2';
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('dl-ja-')&&x!=C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
async function audio(req){const c=await caches.open(C);let r=await c.match(req.url);
 if(!r){r=await fetch(req.url);if(r.status!=200)return r;await c.put(req.url,r.clone())}
 const m=/bytes=(\d+)-(\d*)/.exec(req.headers.get('range')||'');if(!m)return r;
 const b=await r.arrayBuffer(),s=+m[1],e=m[2]?Math.min(+m[2],b.byteLength-1):b.byteLength-1;
 if(s>=b.byteLength)return new Response(null,{status:416,headers:{'Content-Range':'bytes */'+b.byteLength}});
 return new Response(b.slice(s,e+1),{status:206,headers:{'Content-Type':'audio/mpeg','Accept-Ranges':'bytes','Content-Length':e-s+1,'Content-Range':`bytes ${s}-${e}/${b.byteLength}`}})}
async function page(req){const c=await caches.open(C);try{const r=await fetch(req);if(r.ok)c.put(req,r.clone());return r}catch(err){const r=await c.match(req,{ignoreSearch:true});if(r)return r;throw err}}
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!='GET'||u.origin!=location.origin)return;e.respondWith(u.pathname.endsWith('.mp3')?audio(e.request):page(e.request))});
