// Optional reader reproduction only. Does not overwrite archived runs.
// Requires an already available Node runtime; no packages.
"use strict";
const fs = require("fs");
const path = require("path");
const vm = require("vm");
const {mfsAxial} = require("./mfs_diagnostic.js");
const parityScope = {};
vm.createContext(parityScope);
vm.runInContext(fs.readFileSync(path.join(__dirname,"parity_diagnostic.js"),"utf8"),parityScope);
const configs = [
  {n:32,nq:256,shrink:0.8},
  {n:64,nq:512,shrink:0.8},
  {n:96,nq:1024,shrink:0.92},
  {n:144,nq:1024,shrink:0.96}
];
const selected = process.argv[2];
if (selected && !["1","2","3","4"].includes(selected)) {
  throw new Error("Choose run 1, 2, 3, or 4; omit for all archived configurations.");
}
for (let i=0;i<configs.length;i++) {
  if (selected && Number(selected)!==i+1) continue;
  const result=mfsAxial({R:4,a:1,c:0.5,tol:1e-11,...configs[i]});
  process.stdout.write(JSON.stringify({run:i+1,result,parity:parityScope.parityDiagnostic(result)})+"\n");
}

