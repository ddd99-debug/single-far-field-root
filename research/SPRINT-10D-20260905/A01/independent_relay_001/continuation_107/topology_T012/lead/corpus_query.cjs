// Read-only text/index navigation. No mathematical verdict is generated.
const fs=require('fs'), path=require('path'), crypto=require('crypto');
const base=process.cwd();
const input=path.join(base,'inputs/c107');
const args=process.argv.slice(2);
const mode=args.shift();
if(mode==='schema') {
  for(const name of ['BLOB_INDEX.jsonl','CLAIM_INDEX.jsonl','C106_PRIOR_HITS.jsonl']) {
    const fd=fs.openSync(path.join(input,name),'r'); const b=Buffer.alloc(65536);
    const n=fs.readSync(fd,b,0,b.length,0);fs.closeSync(fd);
    const first=b.subarray(0,n).toString('utf8').split(/\r?\n/)[0];
    console.log(JSON.stringify({name,first:JSON.parse(first)}));
  }
} else if(mode==='aliases') {
  const rx=new RegExp(args.shift(),'i'); const limit=Number(args.shift()||30);
  let count=0;
  for(const line of fs.readFileSync(path.join(input,'BLOB_INDEX.jsonl'),'utf8').split(/\r?\n/)) {
    if(!line)continue; const row=JSON.parse(line);
    const aliases=row.aliases.filter(a=>rx.test(a.path));
    if(!aliases.length)continue;
    count++;
    if(count<=limit)console.log(JSON.stringify({...row,aliases}));
  }
  console.log(JSON.stringify({matching_blobs:count,printed:Math.min(count,limit),semantic_adjudication:false}));
} else if(mode==='hits') {
  const rx=new RegExp(args.shift(),'i');const limit=Number(args.shift()||25);let count=0;
  for(const line of fs.readFileSync(path.join(input,'C106_PRIOR_HITS.jsonl'),'utf8').split(/\r?\n/)) {
    if(!line)continue;const row=JSON.parse(line);
    if(!rx.test(row.category))continue;count++;
    if(count<=limit)console.log(JSON.stringify({...row,matches:(row.matches||[]).slice(0,2).map(m=>({...m,text:m.text.slice(0,450)}))}));
  }
  console.log(JSON.stringify({matching_records:count,printed:Math.min(count,limit),semantic_adjudication:false}));
} else if(mode==='lines') {
  const file=args.shift();const start=Number(args.shift()),end=Number(args.shift());
  const resolved=path.resolve(base,file);
  if(!resolved.startsWith(base+path.sep))throw Error('outside workspace');
  const bytes=fs.readFileSync(resolved);const lines=bytes.toString('utf8').split(/\r?\n/);
  console.log(JSON.stringify({file,sha256:crypto.createHash('sha256').update(bytes).digest('hex'),bytes:bytes.length,lines:lines.length,start,end}));
  for(let i=start;i<=Math.min(end,lines.length);i++)console.log(`${i}: ${lines[i-1]}`);
} else if(mode==='inventory') {
  for(const name of ['CORPUS_SCOPE.json','CORPUS_COVERAGE.json','BLOB_INDEX.jsonl','CLAIM_INDEX.jsonl','C106_PRIOR_HITS.jsonl','COMMIT_PARENTS.json']) {
    const bytes=fs.readFileSync(path.join(input,name));
    console.log(JSON.stringify({name,bytes:bytes.length,sha256:crypto.createHash('sha256').update(bytes).digest('hex'),...(name==='CORPUS_COVERAGE.json'?{content:JSON.parse(bytes)}:{})}));
  }
} else throw Error('unknown mode');
