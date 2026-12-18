import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
const root=process.argv[2]||'/home/joe/.local/state/lca-epr-01/p7/offline-draft';
const out=path.join(path.dirname(root),'renders'); fs.mkdirSync(out,{recursive:true});
const browser=await chromium.launch({headless:true});
let checks=0; const ok=(v,msg)=>{checks++;if(!v)throw new Error(msg);};
const results=[];
try {
 for(const width of [1440,390]){
 const ctx=await browser.newContext({viewport:{width,height:width===1440?900:844},reducedMotion:'reduce'});
 const page=await ctx.newPage();const errors=[],network=[];
 page.on('console',m=>{if(m.type()==='error')errors.push(m.text())});
 ctx.on('request',r=>{if(/^https?:/.test(r.url()))network.push(r.url())});
 const load=async slug=>{await page.goto(pathToFileURL(path.join(root,slug+'.html')).href,{waitUntil:'load'});await page.evaluate(()=>document.querySelectorAll('img').forEach(i=>i.loading='eager'));await page.waitForTimeout(250);ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),slug+' overflow');};
 const shot=async n=>{const file=path.join(out,n+'-'+width+'.png');await page.screenshot({path:file});results.push(file)};
 await load('e-props-ultralights');
 ok((await page.locator('main h1').innerText()).includes('Part 103 ultralights.'),'hero title');
 ok(await page.locator('.ep3-hero img').getAttribute('data-subject')==='eprops-factory-air-creation-gte','trike hero');
 await shot('ultralight-hero');
 await page.getByRole('link',{name:'See the propellers'}).click();
 ok(page.url().endsWith('#range'),'CTA anchor');
 const range=page.locator('#range');
 let text=await range.innerText();
 for(const x of ['Rotax 447','40 hp','Rotax 503','Polini Thor 250','Rotax 582','68–156 hp'])ok(text.toLowerCase().includes(x.toLowerCase()),'missing '+x);
 ok(!text.includes('Light blades for light airframes'),'old generic range');
 await range.scrollIntoViewIfNeeded();await shot('ultralight-fitment');
 const legal=await page.locator('#approval > div > p').nth(1).innerText();
 ok(legal.includes('without a U.S. or foreign airworthiness certificate')&&legal.split(' ').length<30,'concise eligibility');
 ok(await page.locator('#approval a[data-offline-url*="section-103.1"]').count()===1,'FAA link');
 await load('e-props-warranty');
 const image=page.locator('#journey img[data-subject="eprops-blade-damage-closeup-800"]');
 ok(await image.count()===1,'warranty image in journey');
 ok(await page.locator('main img[data-subject="eprops-blade-damage-closeup-800"]').count()===1,'no duplicate');
 await image.scrollIntoViewIfNeeded();ok(await image.evaluate(i=>i.naturalWidth>0),'warranty image loaded');await shot('warranty-journey');
 await load('e-props-dealer-support');ok(await page.locator('.ep3-macro').count()===0,'no macro section');ok(await page.locator('main img[data-subject="eprops-factory-glorieuse-blades"]').count()===0,'no composite');ok(await page.locator('.ep3-topic-card').count()===5,'five links');ok(errors.length===0,'console '+errors.join());ok(network.length===0,'network');await ctx.close();
 }
} finally {await browser.close();}
fs.writeFileSync(path.join(out,'p7-focused.json'),JSON.stringify({status:'PASS',checks,results},null,2));console.log(JSON.stringify({status:'PASS',checks,results}));

