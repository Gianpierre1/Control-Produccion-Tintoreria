const {chromium}=require('playwright'); const fs=require('fs'), path=require('path');
(async()=>{
 const names=['boton'];
 const b=await chromium.launch();
 for(const n of names){
  const dir=path.join(process.cwd(),'vid_'+n); fs.rmSync(dir,{recursive:true,force:true});
  const ctx=await b.newContext({viewport:{width:1000,height:560},recordVideo:{dir,size:{width:1000,height:560}}});
  const p=await ctx.newPage(); await p.goto('file://'+process.cwd()+'/'+n+'.html');
  await p.waitForTimeout(6600); await p.screenshot({path:n+'_still.png'});
  await p.waitForTimeout(8600); await ctx.close();
  const f=fs.readdirSync(dir)[0]; fs.renameSync(path.join(dir,f),n+'_raw.webm');
 }
 await b.close();
})();
