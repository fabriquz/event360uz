const F=process.argv[2],dir=process.argv[3]||'ss',l=process.argv[4]||'tr',w=+(process.argv[5]||1280),h=+(process.argv[6]||800),only=process.argv[7];
process.argv[2]=F;
require('./probe.js')(async p=>{await p.go('uz-ana');let rs=await p.evaluate(()=>ROUTES.map(x=>x[0]));if(only)rs=only.split(',');
 for(const r of rs){await p.go(r);await p.waitForTimeout(250);await p.screenshot({path:dir+'/'+r.split('~')[0]+(r.includes('~')?'-'+r.split('~')[1]:'')+'-'+l+'-'+w+'.png',fullPage:process.argv[8]==='full'});}
 console.log(rs.join(' '))},{l,w,h});
