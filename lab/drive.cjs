// SPDX-License-Identifier: Apache-2.0
const fs=require('fs'), {chromium}=require('playwright')
const [address,secret,dir,version]=JSON.parse(fs.readFileSync(0,'utf8'))
const host='http://'+address
const steps=fs.readFileSync(__dirname+'/'+version+'.steps','utf8').trim().replaceAll('TODAY',new Date().toLocaleDateString('en-US',{timeZone:'UTC'}))
;(async()=>{
 const b=await chromium.launch({headless:true,...(process.env.LAB_BROWSER?{channel:process.env.LAB_BROWSER}:{})})
 try {
 const ctx=await b.newContext({locale:'en-US',timezoneId:'UTC',viewport:{width:1500,height:950},serviceWorkers:'block'})
 await ctx.route('**/*',route=>new URL(route.request().url()).origin===host?route.continue():route.abort())
 const p=await ctx.newPage();p.setDefaultTimeout(90000)
 const log=x=>fs.appendFileSync(dir+'/actions.jsonl',JSON.stringify({time:new Date().toISOString(),...x})+'\n')
 const pending=new Set()
 p.on('request',req=>{if(/\/web\/(dataset|action)\//.test(req.url()))pending.add(req)})
 for(const event of ['requestfailed','requestfinished'])p.on(event,req=>pending.delete(req))
 async function drain(){
    const end=Date.now()+60000
    do{
       if(Date.now()>end)throw Error('pending requests')
       await p.waitForTimeout(300)
    }while(pending.size)
 }
 async function act(a){
  const [op,...rest]=a.split(' '),v=rest.join(' '),[sel,val]=v.split('|')

  switch(op){

  case 'login':
    await p.goto(host+'/web/login?db=workshop')
    await p.locator('#login').fill('admin')
    await p.locator('#password').fill(secret)
    await p.locator('button[type=submit]').first().click()
    break
  case 'wait':await p.waitForTimeout(Number(v));break
  case 'mark':
    require('child_process').execFileSync(process.env.LAB_PYTHON,[ '-B',__dirname+'/history.py',dir,v,version],{stdio:'inherit'})
    log({mark:v,url:p.url()})
    break
case 'pick':{
    const target=p.locator(sel).first()
    await target.click();await target.fill(val);await p.waitForTimeout(600)
    await p.locator('ul.ui-autocomplete:visible li, .o-autocomplete--dropdown-menu:visible a').filter({hasText:val}).first().click({timeout:40000})
    await p.waitForTimeout(800);break
 }
 case 'screen':await p.locator('.breadcrumb-item:visible').filter({hasText:v}).first().waitFor({state:'visible'});await drain();break
  case 'expect':await p.getByText(v,{exact:true}).first().waitFor({state:'visible',timeout:30000});break
  case 'go':await p.goto(host+v);break
  case 'key':await p.keyboard.press(v);break
  case 'click':await p.locator(sel).first().click();break
  case 'text':await p.getByText(v,{exact:true}).last().click();break
case 'reverseBound': {
    const expected=JSON.parse(fs.readFileSync(dir+'/binding.json','utf8'))
    const icons=p.locator('a.js_payment_info:visible')
    if(await icons.count()!==2)throw Error('ambiguous payment inventory')
    const pop=p.locator('.popover:visible').filter({hasText:'Unreconcile'})
    if(version==='13'){
    const inspect=async()=>{
      await pop.waitFor({state:'visible',timeout:8000})
      return pop.evaluate(el=>{
        const text=el.innerText.replace(/\s+/g,' ')
        return [text.split('Memo:')[1].split('Date:')[0].trim(),text.split('Amount:')[1].split('Memo:')[0].trim()]
      })
    }
    const matches=pair=>pair[0]===expected[0]&&pair[1]===expected[1]
    for(const i of [0,1]){
      await icons.nth(i).click()
      const seen=await inspect();log({candidate:seen})
      if(matches(seen)){
        await act('mark selected')
        if(!matches(await inspect()))throw Error('changed selection')
        await pop.getByRole('button',{name:'Unreconcile',exact:true}).click()
        log({executed:expected})
        return
      }
      await p.mouse.click(8,340);await p.waitForTimeout(500)
      if(await pop.count())await icons.nth(i).click({timeout:4000})
      await pop.waitFor({state:'hidden',timeout:5000})
    }
    } else {
const inspect=async()=>{
      await pop.waitFor({state:'visible',timeout:8000})
      return pop.evaluate(el=>{
        const b=el.querySelector('button[partial-id]')
        const val=key=>[...el.querySelectorAll('tr')].find(row=>row.cells[0].innerText.trim()===key).cells[1].innerText.trim().replace(/\s+/g,' ')
        return [val('Memo:'),val('Amount:'),...['partial-id','payment-id','move-id'].map(k=>Number(b.getAttribute(k)))]
      })
    }
    for(const i of (expected[2]===2?[1,0]:[0,1])){
      await icons.nth(i).click()
      const seen=await inspect();log({candidate:seen})
      if(JSON.stringify(seen)===JSON.stringify(expected)){
        await act('mark selected')
        if(JSON.stringify(await inspect())!==JSON.stringify(expected))throw Error('changed selection')
        await pop.locator('button[partial-id="'+expected[2]+'"][payment-id="'+expected[3]+'"][move-id="'+expected[4]+'"]').filter({hasText:'Unreconcile'}).click()
        log({executed:expected})
        return
      }
      await p.mouse.click(8,340);await p.waitForTimeout(500)
      if(await pop.count())await icons.nth(i).click({timeout:4000})
      await pop.waitFor({state:'hidden',timeout:5000})
    }
        }
    throw Error('no matching payment')
  }

  case 'button':await p.getByRole('button',{name:v,exact:true}).first().click();break
  case 'fill':await p.locator(sel).first().fill(val);break
  case 'remaining':{
    const rows=JSON.parse('['+fs.readFileSync(dir+'/first.jsonl','utf8').trim().split('\n').join(',')+']')
    const pick=rows.filter(x=>x.table==='stock_picking' && x.row.state==='assigned')
    if(pick.length!==1||!pick[0].row.backorder_id)throw Error('unclear pending receipt')
    const url=new URL(p.url());url.pathname=url.pathname.replace(/\/\d+$/,'/'+pick[0].row.id)
    await p.goto(url.href);await p.getByText(pick[0].row.name,{exact:true}).first().waitFor()
    break
  }
  case 'pending':
  case 'original':{
    const shots=fs.readFileSync(dir+'/shipone.jsonl','utf8').trim().split(String.fromCharCode(10)).map(x=>JSON.parse(x))
    const out=shots.filter(x=>x.table==='stock_picking' && x.row.location_dest_id===5).map(x=>x.row)
    const first=out.find(x=>x.state==='done' && !x.backorder_id)
    const second=out.find(x=>x.state==='assigned' && x.backorder_id===first.id)
    if(out.length!==2||!first||!second)throw Error('unclear delivery identity')
    const pick=op==='pending'?second:first
    const base=fs.readFileSync(dir+'/actions.jsonl','utf8').trim().split('\n').map(x=>JSON.parse(x)).find(x=>x.mark==='reserved'&&x.url.endsWith('/'+first.id))
    const u=new URL(base.url)
    u.pathname=u.pathname.slice(0,u.pathname.lastIndexOf('/')+1)+pick.id
    await p.goto(u.href,{waitUntil:'domcontentloaded'})
    await p.getByText(pick.name,{exact:true}).first().waitFor({timeout:40000})
    break
  }
  case 'choose':{
    const target=p.locator(sel).first()
    await target.fill(val)
    const prefix={'Birch Panel':'[P] ','Folding Bracket':'[B] ','Rubber Foot':'[F] ','Boxed Stand':'[S] '}[val]||''
    const choice=p.locator('.o-autocomplete--dropdown-menu:visible').getByText(prefix+val,{exact:true})
    await choice.click({timeout:15000})
    await p.waitForTimeout(850)
    break
  }
  
  default:throw Error('unknown action '+op)
  }
 }
 for(const a of steps.split(/;;|\r?\n/).filter(Boolean)){
   log({intent:a})
   try {
     await act(a);await drain()
     await p.locator('.o_loading:visible').first().waitFor({state:'hidden'})
   } catch(e) {
     log({failed:a})
     throw Error(a+' '+e.message.split('\n')[0])
   }
 }
 console.log(JSON.stringify({version,complete:true}))
 }finally{await b.close()}
})().catch(e=>{console.error(e.message);process.exitCode=1})
