const {chromium}=require('playwright');const path=require('path');
const FILE='file://'+path.resolve(process.argv[2]||'v34.html');
const H='ff11264c0acff254f46697d79d27394328b521d649acc85fb719c610a8859c13';
module.exports=async function(fn,opt={}){const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:opt.w||1440,height:opt.h||900},deviceScaleFactor:opt.dsf||1});
 await ctx.addInitScript(([h,l])=>{try{localStorage.setItem('e360uz-g',h);if(l)localStorage.setItem('e360uz-l',l)}catch(e){};window.print=()=>{}},[H,opt.l||'tr']);
 const p=await ctx.newPage();p.on('pageerror',e=>console.log('PE',e.message));p.on('console',m=>{if(m.type()==='error'&&!/ERR_FILE_NOT_FOUND/.test(m.text()))console.log('CE',m.text())});
 p.go=async r=>{await p.goto(FILE+'#'+r);await p.evaluate(r=>{location.hash='#'+r;render()},r);await p.waitForTimeout(80)};
 try{await fn(p,FILE)}finally{await b.close()}};
