import fs from 'node:fs';
const dir='results/c018_topology/T003/downloads/lead';
const decode=s=>s.replace(/&amp;/g,'&').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&quot;/g,'"').replace(/&#39;/g,"'");
for(const sec of ['10.49','10.53','10.60']){
 const html=fs.readFileSync(`${dir}/DLMF_${sec}.html`,'utf8');
 const matches=[...html.matchAll(/<(?:table|tbody)\b[^>]*\bid="(E\d+)"[\s\S]*?<\/(?:table|tbody)>/g)];
 const lines=matches.map(m=>`${sec}.${m[1]}\n`+[...m[0].matchAll(/alttext="([\s\S]*?)"/g)].map(v=>decode(v[1])).join('\n'));
 const text=`Source: https://dlmf.nist.gov/${sec}\nExtracted exact equation alttext from downloaded primary HTML.\n\n`+lines.join('\n\n');
 fs.writeFileSync(`${dir}/DLMF_${sec}_equations.txt`,text);
 console.log(text);
}
