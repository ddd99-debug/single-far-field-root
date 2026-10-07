const fs=require('fs'),path=require('path'),crypto=require('crypto');
const root=__dirname, packet=path.resolve(root,'../../review_packet01');
const expected='168ceeb95bfcbba7eeaa38c0b1a4ff7bb5ba2833149ecb10ed81d93a8b679c9f';
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const record=e=>fs.appendFileSync(path.join(root,'read_events.jsonl'),JSON.stringify({utc:new Date().toISOString(),...e})+'\n');
function target(p){const q=path.resolve(packet,p);if(!q.startsWith(packet+path.sep))throw Error('outside packet');return q;}
if(process.argv[2]==='verify'){
 const b=fs.readFileSync(target('MANIFEST.json'));if(hash(b)!==expected)throw Error('manifest mismatch');
 const m=JSON.parse(b);const entries=m.entries.map(e=>{const b=fs.readFileSync(target(e.path));return {path:e.path,bytes:b.length,sha256:hash(b),match:b.length===e.bytes&&hash(b)===e.sha256};});
 const r={manifest_sha256:expected,entry_count:entries.length,all_match:entries.every(e=>e.match),entries};
 fs.writeFileSync(path.join(root,'PACKET_INTEGRITY.json'),JSON.stringify(r,null,2)+'\n');
 record({path:'MANIFEST.json',sha256:expected,mode:'full structured manifest/hash audit'});
 console.log(JSON.stringify({...r,entries:undefined}));for(const e of entries)console.log(e.path,e.bytes,e.match?'OK':'MISMATCH');
}else if(process.argv[2]==='search'){
 const p=process.argv[3],pattern=process.argv[4],b=fs.readFileSync(target(p)),lines=b.toString('utf8').split(/\r?\n/),re=new RegExp(pattern,'i');
 record({path:p,sha256:hash(b),bytes:b.length,mode:'text search',pattern,total_lines:lines.length});
 for(let i=0;i<lines.length;i++)if(re.test(lines[i]))console.log((i+1)+': '+lines[i]);
}else if(process.argv[2]==='read'){
 for(const arg of process.argv.slice(3)){
 const [p,range]=arg.split('::'),b=fs.readFileSync(target(p)),lines=b.toString('utf8').replace(/^\uFEFF/,'').split(/\r?\n/);
 const [lo,hi]=range?range.split('-').map(Number):[1,lines.length];
 record({path:p,sha256:hash(b),bytes:b.length,mode:'text read',lines:[lo,Math.min(hi,lines.length)],total_lines:lines.length});
 console.log('\nFILE',p,'SHA256',hash(b),'LINES',lo,Math.min(hi,lines.length),'OF',lines.length);
 for(let n=lo;n<=Math.min(hi,lines.length);n++)console.log(n+': '+lines[n-1]);
 }
}
