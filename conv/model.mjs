// game/models/*.json paketler: glb'nin sayı dizileri fark + bayt ayrımıyla dizilir, gzip'lenir, base64 yazılır (world.js glb() açar).
// node conv/model.mjs <giriş.glb> <ad>   ·  bitkiler önce gltf-transform quantize ile 16 bite indirilir
import fs from 'fs';import zlib from 'zlib';import {pathToFileURL} from 'url';
const SZ={5120:1,5121:1,5122:2,5123:2,5125:4,5126:4},NC={SCALAR:1,VEC2:2,VEC3:3,VEC4:4,MAT4:16};
export function paket(b){const jl=b.readUInt32LE(12),J=JSON.parse(b.subarray(20,20+jl)),bs=28+jl,z=[],o=Buffer.from(b);const img=new Set((J.images||[]).map(i=>i.bufferView)),V={};
 J.accessors.forEach(a=>{if(a.bufferView==null)return;const s=SZ[a.componentType]*NC[a.type],bv=J.bufferViews[a.bufferView];if(bv.byteStride)(V[a.bufferView]??=[]).push([bs+(bv.byteOffset||0),bv.byteLength,bv.byteStride]);else (V[a.bufferView]??=[]).push([bs+(bv.byteOffset||0)+(a.byteOffset||0),a.count*s,s])});
 for(const k in V){if(img.has(+k))continue;const seen=new Set();for(const [p,l,s] of V[k]){if(seen.has(p))continue;seen.add(p);const n=l/s|0;if(n<8)continue;z.push([p,n,s]);let q=p;for(let c=0;c<s;c++){let e=0;for(let i=0;i<n;i++){const v=b[p+i*s+c];o[q++]=v-e;e=v}}}}
 return JSON.stringify({z,d:zlib.gzipSync(o,{level:9}).toString('base64')})}
if(import.meta.url==pathToFileURL(process.argv[1]).href){const [,,f,n]=process.argv,t=paket(fs.readFileSync(f));fs.writeFileSync(`game/models/${n}.json`,t);console.log(n,t.length)}
