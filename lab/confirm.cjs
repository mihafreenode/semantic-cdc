// SPDX-License-Identifier: Apache-2.0
const {chromium}=require('playwright');
const [addr,secret,job,v]=JSON.parse(require('fs').readFileSync(0,'utf8'));
(async()=>{
 const b=await chromium.launch({headless:true,...(process.env.LAB_BROWSER?{channel:process.env.LAB_BROWSER}:{})});
 try{
 const p=await b.newPage({locale:'en-US',timezoneId:'UTC'});
 const base='http://'+addr;
 await p.goto(base+'/web/login?db=workshop');
 await p.locator('input[name=login]').fill('admin');
 await p.locator('input[name=password]').fill(secret);
 await p.locator('button[type=submit]').first().click();
 await p.waitForURL(u=>!u.pathname.includes('login'));
 if(v==='18'){
   await p.locator('button[title="Home Menu"]').click();
   await p.getByText('Purchase',{exact:true}).first().click();
   await p.locator('tr.o_data_row').filter({hasText:job.name}).first().click();
 }else await p.goto(base+'/web#id='+job.id+'&model=purchase.order&view_type=form');
 const f=p.locator('.o_form_view:visible').first();
 await f.locator('button[name=button_confirm]:visible').first().waitFor();
 await f.getByText('Rubber Foot',{exact:false}).first().waitFor();
 const before=(await f.innerText())+' '+(await f.locator('input:visible').evaluateAll(nodes=>nodes.map(x=>x.value).join(' ')));
 for(const x of ['Larch Components',job.name,...job.items.map(x=>x[1])]) if(!before.includes(x))throw Error('wrong draft '+x);
 await f.locator('button[name=button_confirm]:visible').first().click();
 await f.locator('button[name=button_confirm]:visible').first().waitFor({state:'hidden'});
 await f.locator('button[name=button_confirm]:visible').first().waitFor({state:'detached',timeout:1500}).catch(()=>{});
 await p.waitForTimeout(1000);
 const after=await f.innerText();
 if(!after.includes(job.name)||!after.includes('Purchase Order'))throw Error('confirmation not visible');
 console.log(JSON.stringify({reference:job.name,action:'Confirm Order',before,after}));
 }finally{await b.close()}
})().catch(e=>{console.error(e.message);process.exitCode=1});
