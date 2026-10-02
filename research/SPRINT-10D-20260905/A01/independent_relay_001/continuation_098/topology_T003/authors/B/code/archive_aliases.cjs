// Exact text aliases for every raw mathematical JSONL, preserving prior runs.
// Parts are <=900000 bytes, so strictly less than the root 1000000-byte cap.
'use strict';const fs=require('fs'),path=require('path'),crypto=require('crypto');
const base=path.resolve('results/c018_topology/T003/authors/B'),raw=path.join(base,'raw'),out=path.join(base,'archive_text');
fs.mkdirSync(out,{recursive:true});const hash=b=>crypto.createHash('sha256').update(b).digest('hex'),CAP=900000;
let entries=[];
for(const filename of fs.readdirSync(raw).filter(x=>x.endsWith('.jsonl')).sort()){
 const b=fs.readFileSync(path.join(raw,filename)),parts=[];let at=0,index=0;
 while(at<b.length){let end=Math.min(at+CAP,b.length);if(end<b.length){let newline=b.lastIndexOf(10,end-1);if(newline>=at)end=newline+1;}
 const slice=b.subarray(at,end);if(slice.length>=1000000||slice.length===0)throw Error('part length');index++;
 const name=filename.replace(/\.jsonl$/,'')+(b.length<=CAP?'':'.part'+String(index).padStart(3,'0'))+'.txt';
 const dest=path.join(out,name);if(fs.existsSync(dest)){if(!fs.readFileSync(dest).equals(slice))throw Error('refusing alias overwrite');}else fs.writeFileSync(dest,slice,{flag:'wx'});
 parts.push({order:index,path:'archive_text/'+name,bytes:slice.length,start_byte:at,end_byte_exclusive:end,sha256:hash(slice)});at=end;}
 const joined=Buffer.concat(parts.map(p=>fs.readFileSync(path.join(base,p.path))));if(!joined.equals(b))throw Error('reassembly mismatch');
 entries.push({original_path:'raw/'+filename,original_bytes:b.length,original_sha256:hash(b),encoding:'original bytes; no newline or encoding conversion',concat_order:parts.map(p=>p.path),parts,reassembled_sha256:hash(joined)});
}
const manifest={format:'ordered byte-exact txt aliases; concatenate part bytes in concat_order without separators',maximum_part_bytes:CAP,entries};
fs.writeFileSync(path.join(out,'ALIAS_MANIFEST.json'),JSON.stringify(manifest,null,2)+'\n');console.log(JSON.stringify({files:entries.length,parts:entries.reduce((a,e)=>a+e.parts.length,0),all_byte_exact:true,largest_part_bytes:Math.max(...entries.flatMap(e=>e.parts.map(p=>p.bytes)))}));
