const fs=require('fs'),path=require('path');
const file=path.join(__dirname,'REPORT.md');
let inDisplay=false;const edits=[];
const output=fs.readFileSync(file,'utf8').split('\n').map((line,idx)=>{
 if(line.trim()==='\\['){inDisplay=true;return line;}
 if(line.trim()==='\\]'){inDisplay=false;return line;}
 if(inDisplay)return line;
 let depth=0,start=-1,inCode=false,pairs=[];
 for(let i=0;i<line.length;i++){
  if(line[i]==='`'){inCode=!inCode;continue;}if(inCode)continue;
  if(line[i]==='('){if(depth++===0)start=i>0&&line[i-1]==='\\'?i-1:i;}
  if(line[i]===')'&&depth>0&&--depth===0){const a=line[start]==='\\'?start+2:start+1,b=i>0&&line[i-1]==='\\'?i-1:i;const inner=line.slice(a,b);pairs.push([start,i+1,inner]);edits.push({line:idx+1,inner});}
 }
 for(const [a,b,s] of pairs.reverse())line=line.slice(0,a)+'$'+s+'$'+line.slice(b);
 return line;
}).join('\n').replace('The fixed positive real denominators do not vanish, by the real Bessel Wronskian.','At positive real kR, the complex Hankel denominators do not vanish, by the real Bessel Wronskian.');
if(process.argv[2]==='write'){fs.writeFileSync(file,output);fs.writeFileSync(path.join(__dirname,'FORMATTING_LOG.json'),JSON.stringify(edits,null,2)+'\n');}
console.log(JSON.stringify(edits));
