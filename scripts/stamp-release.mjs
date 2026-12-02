import {readFile,writeFile,readdir} from 'node:fs/promises';
const version=process.argv[2];if(!/^\d+\.\d+\.\d+$/.test(version||''))throw new Error('Usage: node scripts/stamp-release.mjs 1.4.2');
const modules=(await readdir('src')).filter(name=>name.endsWith('.js'));
for(const name of modules){let text=await readFile(`src/${name}`,'utf8');if(name==='updates.js')text=text.replace(/RELEASE='[^']*'/,`RELEASE='${version}'`);text=text.replace(/(from\s+['"])(\.{1,2}\/[^'"?]+\.js)(?:\?v=[^'"]*)?(['"])/g,`$1$2?v=${version}$3`);await writeFile(`src/${name}`,text);}
let html=await readFile('index.html','utf8');html=html.replace(/((?:src|href)="(?:src\/app\.js|vendor\/wokwi-elements\.bundle\.min\.js|(?:mobile|style)\.css))(?:\?v=[^"]*)?(")/g,`$1?v=${version}$2`);await writeFile('index.html',html);
const assets=['./','./index.html',...['style.css','mobile.css',...modules.map(x=>'src/'+x),'vendor/wokwi-elements.bundle.min.js','vendor/three.module.js'].map(x=>'./'+x+'?v='+version)];
await writeFile('sw.js',`const VERSION='${version}',CACHE='aquafarm-'+VERSION,ASSETS=${JSON.stringify(assets)};
self.addEventListener('install',event=>{event.waitUntil(caches.open(CACHE).then(cache=>cache.addAll(ASSETS)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',event=>event.waitUntil((async()=>{for(const key of await caches.keys())if(key.startsWith('aquafarm-')&&key!==CACHE)await caches.delete(key);await self.clients.claim();for(const client of await self.clients.matchAll())client.postMessage({type:'AQUAFARM_UPDATE',version:VERSION});})()));
self.addEventListener('fetch',event=>{if(event.request.method==='GET'&&new URL(event.request.url).origin===location.origin)event.respondWith(fetch(event.request).then(response=>response.ok?response:caches.match(event.request).then(cached=>cached||response)).catch(()=>event.request.mode==='navigate'?caches.match('./index.html'):caches.match(event.request)))});
`);
console.log('Stamped static assets for release '+version);
