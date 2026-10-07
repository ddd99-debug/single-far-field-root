const fs=require('fs'),path=require('path'),crypto=require('crypto');
const OUT=__dirname,ROOT=path.resolve(OUT,'../../../../..'),PACKET=path.join(ROOT,'results/c018_topology/T004/review_packet01');
const sha=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
function record(rel,extent){const p=path.resolve(PACKET,rel);if(!p.startsWith(PACKET+path.sep))throw Error('outside packet');fs.appendFileSync(path.join(OUT,'read_events.jsonl'),JSON.stringify({path:rel,sha256:sha(p),bytes:fs.statSync(p).size,extent,utc:new Date().toISOString()})+'\n');return p;}
if(process.argv[2]==='verify'){
 const m=path.join(PACKET,'MANIFEST.json'),obj=JSON.parse(fs.readFileSync(m,'utf8').replace(/^\uFEFF/,''));
 const checks=obj.entries.map(e=>{const p=path.resolve(PACKET,e.path);if(!p.startsWith(PACKET+path.sep))throw Error('outside packet');const h=sha(p),b=fs.statSync(p).size;return {path:e.path,expected_sha256:e.sha256,actual_sha256:h,expected_bytes:e.bytes,actual_bytes:b,match:h===e.sha256&&b===e.bytes};});
 fs.writeFileSync(path.join(OUT,'PACKET_INTEGRITY.json'),JSON.stringify({manifest_sha256:sha(m),expected_manifest_sha256:'168ceeb95bfcbba7eeaa38c0b1a4ff7bb5ba2833149ecb10ed81d93a8b679c9f',checks},null,2)+'\n');console.log(JSON.stringify({manifest:sha(m),count:checks.length,mismatches:checks.filter(x=>!x.match)}));
}else if(process.argv[2]==='read'){
 for(const spec of process.argv.slice(3)){const [rel,rng]=spec.split('::'),p=path.join(PACKET,rel),lines=fs.readFileSync(p,'utf8').replace(/^\uFEFF/,'').split(/\r?\n/),[lo,hi]=rng?rng.split('-').map(Number):[1,lines.length];record(rel,{lines_start:lo,lines_end:Math.min(hi,lines.length),total_lines:lines.length});console.log('\nFILE '+rel+' SHA256 '+sha(p));for(let n=lo-1;n<Math.min(hi,lines.length);n++)console.log((n+1)+': '+lines[n]);}
}else if(process.argv[2]==='record'){for(const rel of process.argv.slice(3))record(rel,'full text read before read logger initialization');}
