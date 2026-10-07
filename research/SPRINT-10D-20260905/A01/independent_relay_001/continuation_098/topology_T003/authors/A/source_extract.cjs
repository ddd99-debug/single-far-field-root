const fs=require('fs'),path=require('path');
for(const name of ['10.49','10.51','10.53','10.54']){
const p=path.join(__dirname,'downloads',name+'.html'),h=fs.readFileSync(p,'utf8');
const alt=Array.from(h.matchAll(/alttext="([\s\S]*?)"/g),m=>m[1].replace(/&#x([\da-f]+);/gi,(_,x)=>String.fromCodePoint(parseInt(x,16))).replace(/&amp;/g,'&').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&quot;/g,'"'));
fs.writeFileSync(path.join(__dirname,'downloads',name+'.math.txt'),alt.join('\n\n'));
}
