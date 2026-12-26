// İnternet kesilse de açılan bölümler çalışsın. Kod her zaman önce ağdan alınır; ses, model ve resimler bir kez indirilir.
const M='nur-medya-SURUM',K='nur-kod-1',MED=/\/(audio|models|tex|hero|simge)\//; // SURUM: site.yml medya değişince yeniler
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith('nur-')&&k!==M&&k!==K)await caches.delete(k);await clients.claim()})()));
const put=async(n,q,r)=>{try{await(await caches.open(n)).put(q,r)}catch{}}; // yer kalmadıysa oyun yine sürer
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!='GET')return;const own=u.origin==location.origin,font=/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);if(!own&&!font)return;
 // tek cümlelik ses isteği: paket önbellekteyse oradan kesilir
 const rg=/^bytes=(\d+)-(\d+)$/.exec(q.headers.get('range')||'');if(q.headers.has('range')){if(rg&&MED.test(u.pathname))e.respondWith(caches.match(q.url).then(async c=>{if(!c)return fetch(q);const b=await c.blob(),x=b.slice(+rg[1],+rg[2]+1);return new Response(x,{status:206,headers:{'Content-Type':'audio/mpeg','Content-Range':`bytes ${rg[1]}-${+rg[1]+x.size-1}/${b.size}`}})}));return}
 const med=font||MED.test(u.pathname),n=med?M:K,save=r=>{if(r.status==200||font&&r.type=='opaque')e.waitUntil(put(n,q,r.clone()));return r};
 e.respondWith(med?caches.match(q).then(c=>c||fetch(q).then(save)):fetch(q).then(save).catch(async x=>{const c=await caches.match(q,{ignoreSearch:true})||q.mode=='navigate'&&await caches.match('./');if(c)return c;throw x}))});
