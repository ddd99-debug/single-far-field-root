// Exact polynomial author self-check. No packages, filesystem, or network.
// Invoke runAlgebraChecks() in a JavaScript engine with BigInt support.
// This checks algebraic coefficients only, not PDE existence or X0.
function runAlgebraChecks() {
  const names = ["u","v","e","s","eta","gu2","gv2","dot"];
  const zeroKey = names.map(() => 0).join(",");
  const constant = n => n === 0n ? new Map() : new Map([[zeroKey,n]]);
  const variable = name => {
    const key = names.map(() => 0); key[names.indexOf(name)] = 1;
    return new Map([[key.join(","),1n]]);
  };
  function add(...terms) {
    const result = new Map();
    for (const term of terms) for (const [key,value] of term) {
      const sum = (result.get(key) || 0n) + value;
      if (sum === 0n) result.delete(key); else result.set(key,sum);
    }
    return result;
  }
  function scale(term,n) {
    return new Map([...term].map(([key,value]) => [key,value*n]).filter(([,value]) => value !== 0n));
  }
  function mul(...terms) {
    let result = constant(1n);
    for (const term of terms) {
      const product = new Map();
      for (const [ka,va] of result) for (const [kb,vb] of term) {
        const ea = ka.split(",").map(Number), eb = kb.split(",").map(Number);
        const key = ea.map((a,i) => a+eb[i]).join(",");
        const value = (product.get(key) || 0n) + va*vb;
        if (value === 0n) product.delete(key); else product.set(key,value);
      }
      result = product;
    }
    return result;
  }
  const power = (term,n) => mul(...Array(n).fill(term));
  const lines = [];
  function check(label,left,right) {
    if (add(left,scale(right,-1n)).size) throw new Error(label+" failed");
    lines.push("EXACT_POLYNOMIAL_CHECK_PASS: "+label);
  }
  const [u,v,e,s,eta,gu2,gv2,dot] = names.map(variable);
  const a = add(power(u,2),power(e,2));
  const weak = add(mul(power(a,2),gv2),scale(mul(u,v,a,dot),-2n),
    scale(mul(add(power(e,2),scale(power(u,2),-1n)),power(v,2),gu2),-1n));
  const squareMinusDefect = add(mul(power(a,2),gv2),scale(mul(u,v,a,dot),-2n),
    mul(power(u,2),power(v,2),gu2),scale(mul(power(e,2),power(v,2),gu2),-1n));
  check("5.3 square and nodal-defect sign",weak,squareMinusDefect);
  check("5.3 eigenvalue residual numerator",add(a,scale(power(u,2),-1n)),power(e,2));
  const b = add(u,eta);
  const square = add(mul(power(b,2),gv2),scale(mul(v,b,dot),-2n),mul(power(v,2),gu2));
  const weakPositive = add(mul(power(b,2),gv2),
    scale(add(scale(mul(v,b,dot),2n),scale(mul(power(v,2),gu2),-1n)),-1n));
  check("5.5 positive-nodal-domain square",square,weakPositive);
  check("5.5 residual numerator",add(b,scale(u,-1n)),eta);
  const rho2 = add(power(s,2),scale(power(e,2),-1n));
  const numeratorA = add(mul(e,power(rho2,2)),scale(mul(power(e,3),power(s,2)),3n),
    scale(power(e,5),-1n),scale(mul(power(e,2),power(s,3)),-2n));
  check("5.9 A coefficient",numeratorA,mul(e,power(s,2),power(add(s,scale(e,-1n)),2)));
  const numeratorB = add(power(rho2,3),scale(mul(power(e,3),power(s,3)),2n),
    scale(mul(power(e,4),power(s,2)),-3n),power(e,6));
  check("5.9 B coefficient",numeratorB,
    mul(power(s,3),power(add(s,scale(e,-1n)),2),add(s,scale(e,2n))));
  check("5.9 C coefficient",add(mul(e,power(s,2)),scale(mul(power(e,2),s),-1n)),
    mul(e,s,add(s,scale(e,-1n))));
  lines.push("Scope: exact BigInt polynomial author self-check only; no PDE or original-target verification.");
  return lines;
}

