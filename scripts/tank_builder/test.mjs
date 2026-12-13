import fs from 'fs'; import vm from 'vm'; import assert from 'assert';
const g={URLSearchParams}; g.window=g; vm.createContext(g);
for(const f of ['fc-tank-data.js','fc-tank.js']) vm.runInContext(fs.readFileSync(new URL('../../assets/'+f,import.meta.url),'utf8'),g);
const T=g.FCTank, A=(gal,fish,filter='good',plants='none')=>T.analyze({gal,filter,plants,fish});
for(const p of JSON.parse(fs.readFileSync(new URL('presets.json',import.meta.url)))){const a=T.analyze(p);console.log(p.id,a.lv,Math.round(a.pct)+'%',a.water.tLo+'-'+a.water.tHi,a.water.pLo+'-'+a.water.pHi,a.issues.map(i=>i.lv+':'+i.title+' '+i.text).join(' | '),'→',T.suggest(p).map(s=>s.k+s.score).join(','))}
let a=A(20,{neon:8,cory:6}); assert.equal(Math.round(a.pct),85);           // live calculator's default: 17/20
assert.equal(A(20,{guppy:3,betta:1}).lv,'bad'); assert.equal(A(10,{oscar:1}).lv,'bad');
assert.equal(A(20,{betta:2}).lv,'bad'); assert(A(20,{neon:2}).issues.some(i=>i.fixes[0].n===6));
assert(A(75,{discus:5,yellowlab:4}).issues.some(i=>i.kind==='water'&&i.lv==='bad')); // unrated pair still caught
assert.equal(A(20,{}).lv,'empty'); assert.equal(T.fromQuery('?fish=__proto__.5_constructor.2'),null);
const q={gal:29,filter:'advanced',plants:'heavy',fish:{neon:8,bn:1}}; assert.equal(JSON.stringify(T.fromQuery(T.toQuery(q))),JSON.stringify(q));
// adding any suggestion never makes the light worse
for(const p of JSON.parse(fs.readFileSync(new URL('presets.json',import.meta.url)))) for(const s of T.suggest(p,30)){const b=T.analyze({...p,fish:{...p.fish,[s.k]:s.n}});assert(!(b.lv==='bad'),p.id+s.k);if(T.analyze(p).lv==='good'&&b.lv!=='good')console.log('  worse',p.id,s.k,b.issues.map(i=>i.title))}
console.log('ok');
