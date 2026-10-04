'use strict';
const fs=require('fs'), path=require('path'), crypto=require('crypto'), cp=require('child_process');
if(path.resolve(process.cwd())!==path.resolve(__dirname))throw Error('Own reproduction cwd only');
const actual=cp.execFileSync(process.execPath,['pencil_sign_exact.cjs'],{cwd:__dirname,timeout:60000});
const expected=fs.readFileSync('EXPECTED_PENCIL.txt');
fs.writeFileSync('RETURNED_PENCIL.txt',actual,{flag:'wx'});
const h=x=>crypto.createHash('sha256').update(x).digest('hex');
const receipt={utc:new Date().toISOString(),exit_code:0,source_sha256:h(fs.readFileSync('pencil_sign_exact.cjs')),expected_sha256:h(expected),actual_sha256:h(actual),bytes_equal:actual.equals(expected),scope:'exact coarse pencil inequalities only; not actual core sign'};
if(!receipt.bytes_equal)throw Error('Pencil output mismatch');
fs.writeFileSync('PENCIL_RECEIPT003.json',JSON.stringify(receipt,null,2)+'\n',{flag:'wx'});
process.stdout.write(JSON.stringify(receipt,null,2)+'\n');

