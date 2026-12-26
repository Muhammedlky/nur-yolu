import fs from 'fs';const J=process.cwd()+'/game/js/';const {STORY}=await import(J+'stories.js');const t=await import(J+'text3.js');const t2=await import(J+'text2.js');const t1=await import(J+'text.js');
const L=JSON.parse(fs.readFileSync(process.cwd()+'/conv/lines.json'));const N={};
const P={l:'lut',m:'ismail',k:'ishak',y:'yakub',j:'yusuf',w:'suayb',x:'musa',z:'fil',d:'dogum',h:'hira',v:'hicret'};for(const k in t.SAY3)(N[P[k[0]]]??={})[k]={t:t.SAY3[k].slice(1),v:9};for(const k in t.DEEP3)N[k].deep={t:t.DEEP3[k],v:9};
N.words={...L.words};for(const w of t.WORDS3)N.words[w.id]={t:w.t.map((x,i)=>x+'. '+w.s[i]),v:0};
const pack=(pk,key,q)=>{(N[pk]??={})[key+'_q']={t:q.q,v:0};q.o.forEach((o,i)=>N[pk][key+'_'+i]={t:o.map(x=>x.replace(/[.!?]?$/,'.')),v:0})};
const Q={...t1.QUIZ,...t2.QUIZ2,...t.QUIZ3};for(const c in Q)Q[c].forEach((q,i)=>pack('quiz',c+i,q));for(const c in t.GATE)t.GATE[c].forEach((q,i)=>pack('quiz','g'+c+i,q));
for(const id in STORY){const s=STORY[id],pk='st_'+id[0];(N[pk]??={})[id+'_h']={t:s.h,v:9};pack(pk,id,s.q);N[pk][id+'_f']={t:s.f,v:0}}
const {NE}=await import(J+'text6.js');if(NE)N.isik={ne:{t:NE.p.map((x,i)=>x+' '+NE.q[i]),v:0}};
const oy=fs.readFileSync(J+'oyun.js','utf8');N.oy=Object.fromEntries([...oy.match(/export const OY=\{.*\}/)[0].matchAll(/(\w+):L3\('([^']*)'\)/g)].map(m=>[m[1],{t:m[2].split('|'),v:0}]));
const all={...L,...N};fs.writeFileSync(process.cwd()+'/conv/lines.json',JSON.stringify(all));for(const k in all)console.log(k,Object.keys(all[k]).length,Object.values(all[k]).reduce((a,b)=>a+b.t.join('').length,0));console.log(JSON.stringify(L.words.dua))
