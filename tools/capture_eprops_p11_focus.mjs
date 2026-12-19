import { chromium } from 'playwright';
import path from 'node:path';
import fs from 'node:fs';
import {pathToFileURL} from 'node:url';
const root=process.argv[2],out=process.argv[3];fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({headless:true});
let checks=0;const ok=(v,m)=>{if(!v)throw Error(m);checks++};
try{for(const width of [1440,390]) {
 const vh=width>500?960:844;
 const ctx=await b.newContext({viewport:{width,height:vh},reducedMotion:'reduce',deviceScaleFactor:1});
 const page=await ctx.newPage(),errors=[],network=[];page.on('pageerror',e=>errors.push(e.message));page.on('console',m=>{if(m.type()==='error')errors.push(m.text())});ctx.on('request',r=>{if(/^https?:/.test(r.url()))network.push(r.url())});
 await page.goto(pathToFileURL(path.join(root,'e-props-warranty.html')).href);
 const order=await page.locator('main section').evaluateAll(a=>a.map(e=>e.id));
 ok(['journey','return-evidence','service-benefit','limits'].every((id,i,a)=>order.indexOf(id)>=0&&(i===0||order.indexOf(id)>order.indexOf(a[i-1]))),'warranty sequence');
 ok(await page.locator('#journey .ep3-journey-steps>li').count()===5,'five journey steps');
 ok(await page.locator('#journey .ep3-journey-heading img[data-subject="eprops-blade-damage-closeup-800"]').count()===1,'damage photo deliberate placement');
 ok(await page.locator('main img[data-subject="eprops-blade-damage-closeup-800"]').count()===1,'one damage photo');
 for(const id of ['eprops-customs-spinner-documents','eprops-return-tracker-blades','eprops-spinner-return-paperwork']) {
   const im=page.locator('#return-evidence img[data-subject="'+id+'"]');
   await im.scrollIntoViewIfNeeded();await page.waitForFunction(id=>{const x=document.querySelector('img[data-subject="'+id+'"]');return x&&x.complete&&x.naturalWidth>0},id);
   ok(await im.getAttribute('width')==='900'&&await im.getAttribute('height')==='1200','native image dimensions '+id);
   ok(await im.evaluate(i=>!i.closest('a')&&!i.closest('button')),'normal image, no zoom control');
 }
 ok((await page.locator('#return-evidence').innerText()).includes('Carrier tracking + Apple AirTag.'),'AirTag copy');
 ok(await page.locator('#return-evidence .ep3-return-documents figure').count()===2,'existing supporting documents');
 ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'no overflow');
 const capture=async (id,key)=>{
   const section=page.locator('#'+id);
   await section.locator('img').evaluateAll(async a=>{a.forEach(i=>i.loading='eager');await Promise.all(a.map(i=>i.decode()));});
   const geo=await section.evaluate(e=>{const b=e.getBoundingClientRect();return {top:Math.round(b.top+scrollY),height:Math.round(b.height),left:Math.round(b.left),width:Math.round(b.width)}});
   const parts=[];
   for(let y=0;y<geo.height;y+=vh-100){
     await page.evaluate(y=>window.scrollTo({top:y,behavior:'instant'}),geo.top+y-50);await page.waitForTimeout(300);
     const sy=await page.evaluate(()=>Math.round(scrollY));const height=Math.min(vh-100,geo.height-y);
     const file=path.join(out,key+'-'+width+'-slice-'+y+'.png');await page.screenshot({path:file});
     parts.push({file,y,cropTop:geo.top+y-sy,height,left:geo.left,width:geo.width});
   }
   fs.writeFileSync(path.join(out,key+'-'+width+'.json'),JSON.stringify({height:geo.height,width:geo.width,parts}));
 };
 await capture('journey','P11-Warranty-journey');
 await capture('return-evidence','P11-Warranty-return');
 ok(errors.length===0&&network.length===0,'offline no errors or network '+errors.join());await ctx.close();
}}finally{await b.close()}
console.log(JSON.stringify({status:'PASS',checks,viewports:[1440,390]}));
