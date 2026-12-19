import { chromium } from 'playwright';
import path from 'node:path';
import fs from 'node:fs';
import {pathToFileURL} from 'node:url';
const root=process.argv[2],out=process.argv[3];fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({headless:true});
let checks=0;const ok=(v,m)=>{if(!v)throw Error(m);checks++};
try {for(const width of [1440,390]){
 const ctx=await b.newContext({viewport:{width,height:width===1440?960:844},reducedMotion:'reduce'});
 const p=await ctx.newPage(),errors=[],network=[];p.on('pageerror',e=>errors.push(e.message));p.on('console',m=>{if(m.type()==='error')errors.push(m.text())});ctx.on('request',r=>{if(/^https?:/.test(r.url()))network.push(r.url())});
 const load=async slug=>{await p.goto(pathToFileURL(path.join(root,slug+'.html')).href);await p.evaluate(()=>document.querySelectorAll('img').forEach(i=>i.loading='eager'));await p.waitForTimeout(300);ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),slug+' horizontal overflow');};
 const shot=async (slug,selector)=>{const el=p.locator(selector);await el.scrollIntoViewIfNeeded();await p.waitForTimeout(250);await el.screenshot({path:path.join(out,'P10-'+slug+'-'+(width>500?'Desktop':'Mobile')+'.jpg'),type:'jpeg',quality:88});};
 const checkImage=async pid=>{const x=p.locator('main img[data-subject="'+pid+'"]').first();await x.scrollIntoViewIfNeeded();await p.waitForFunction(id=>{const i=document.querySelector('main img[data-subject="'+id+'"]');return i&&i.complete&&i.naturalWidth>0},pid);ok(await x.evaluate(i=>i.naturalWidth>0),'asset loads '+pid)};
 await load('e-props-dealer-support');
 const tiles=await p.locator('#markets .ep3-mosaic a').evaluateAll(a=>a.map(e=>{const b=e.getBoundingClientRect();return {w:Math.round(b.width),h:Math.round(b.height),x:Math.round(b.x),y:Math.round(b.y),text:e.querySelector('b').innerText}}));
 ok(tiles.length===6,'six markets');ok(new Set(tiles.map(e=>e.w)).size<=2&&new Set(tiles.map(e=>e.h)).size===1,'equal tile dimensions');
 const rows=new Map();tiles.forEach(e=>rows.set(e.y,(rows.get(e.y)||0)+1));ok([...rows.values()].every(n=>n===(width>500?3:2)),'balanced grid rows '+JSON.stringify(tiles));
 ok(tiles.some(e=>e.text==='Specialized'),'Specialized integrated');
 await shot('Market-grid','#markets');
 await load('e-props-specialized');
 const order=await p.locator('main section').evaluateAll(s=>s.map(x=>x.querySelector('h2')?.innerText||''));
 ok(order.indexOf('One engine, three different propeller problems.')<order.indexOf('Two families, reviewed configuration by configuration.'),'glider precedes range');
 await checkImage('eprops-factory-taurus');
 ok(!(await p.locator('main').innerText()).includes('Specialized work evidence'),'empty records section removed');
 ok(!(await p.locator('main').innerText()).includes('We have not yet published'),'negative sales copy removed');
 await shot('Specialized-glider','.ep3-why-market');
 await load('e-props-warranty');
 for(const id of ['eprops-customs-spinner-documents','eprops-return-tracker-blades','eprops-spinner-return-paperwork'])await checkImage(id);
 ok(await p.locator('#return-evidence .ep3-return-photos figure').count()===3,'three genuine return photos');
 ok((await p.locator('#return-evidence').innerText()).includes('Carrier tracking + Apple AirTag.'),'AirTag benefit');
 ok((await p.locator('#return-evidence').innerText()).includes('not continuous GPS tracking'),'accurate limitations');
 ok(await p.locator('#return-evidence .ep3-return-documents figure').count()===2,'original redacted records');
 // Capture real viewport slices because element screenshots across the lazy gallery can omit painted images.
 const gallery=p.locator('#return-evidence');
 await gallery.locator('img').evaluateAll(async a=>{a.forEach(i=>i.loading='eager');await Promise.all(a.map(i=>i.decode()));});
 const geo=await gallery.evaluate(e=>{const b=e.getBoundingClientRect();return {top:Math.round(b.top+scrollY),height:Math.round(b.height),left:Math.round(b.left),width:Math.round(b.width)}});
 const vh=width>500?960:844;const parts=[];
 for(let y=0;y<geo.height;y+=vh-100){
   const desired=geo.top+y-50;
   await p.evaluate(y=>window.scrollTo({top:y,behavior:'instant'}),desired);
   await p.waitForTimeout(350);
   const actual=await p.evaluate(()=>Math.round(scrollY));
   const height=Math.min(vh-100,geo.height-y);
   const file=path.join(out,'P10-Warranty-return-'+width+'-slice-'+y+'.png');
   await p.screenshot({path:file});
   parts.push({file,y,cropTop:geo.top+y-actual,height,left:geo.left,width:geo.width});
 }
 fs.writeFileSync(path.join(out,'warranty-parts-'+width+'.json'),JSON.stringify({height:geo.height,width:geo.width,parts}));
 for(const slug of ['e-props-dealer-support','e-props-light-sport','e-props-gyroplanes','e-props-ultralights','e-props-paramotors','e-props-experimental','e-props-specialized','e-props-warranty','e-props-engineering']){
   await load(slug);
   const captions=await p.locator('main figcaption,main .ep3-credit').allTextContents();
   ok(captions.every(t=>!/(manufacturer (?:image|gallery|photograph)|not an LCA installation|not LCA work)/i.test(t)),slug+' succinct credits');
 }
 ok(errors.length===0&&network.length===0,'browser errors and offline network '+errors.join());await ctx.close();
}}finally{await b.close()}
console.log(JSON.stringify({status:'PASS',checks,viewports:[1440,390]}));
