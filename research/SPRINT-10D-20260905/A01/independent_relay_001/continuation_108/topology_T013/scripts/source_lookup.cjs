// Read-only targeted lookup in the already staged C107 corpus index.
const fs=require('fs');
const targets=['e935c5d2026b1879b3fb3e5b2d5c122e26cee4a53f7befe918e62f27a36ce513','ee387c97ce5e4b202142b8331765d58909c66359','1b5fd7038d2a7173073c1f4664c1ed659d3cb2f4'];
for(const line of fs.readFileSync('inputs/c107/BLOB_INDEX.jsonl','utf8').split(/\r?\n/)){
 if(!line.trim())continue;
 const b=JSON.parse(line);
 if(targets.includes(b.blob_oid)||targets.includes(b.sha256))
  process.stdout.write(JSON.stringify({blob_oid:b.blob_oid,sha256:b.sha256,bytes:b.bytes,line_count:b.line_count,staged_path:b.staged_path,aliases:b.aliases})+'\n');
}
