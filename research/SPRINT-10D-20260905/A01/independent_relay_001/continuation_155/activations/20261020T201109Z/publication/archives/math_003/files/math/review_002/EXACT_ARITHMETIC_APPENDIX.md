

# Exact author arithmetic material supplied to this review

This code and its recorded output only check the stated rational inequalities; they do not independently prove the analytic or physical theorem. They are supplied as complete author dependencies.

```javascript
// Exact rational inequalities only. No floating-point scattering or scan.
const fs=require('fs');
const gcd=(a,b)=>b?gcd(b,a%b):a;
function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0){a=-a;b=-b}const g=gcd(a<0?-a:a,b);return {a:a/g,b:b/g}}
const add=(x,y)=>R(x.a*y.b+y.a*x.b,x.b*y.b);
const mul=(x,y)=>R(x.a*y.a,x.b*y.b);
const pow=(x,n)=>R(x.a**BigInt(n),x.b**BigInt(n));
const lt=(x,y)=>x.a*y.b<y.a*x.b;
const show=x=>`${x.a}/${x.b}`;
const r=R(25,28),c1=mul(pow(r,3),R(1,3));
const c2=add(mul(pow(r,5),R(1,3)),mul(pow(r,3),R(8,27)));
const D=mul(R(31,140),add(mul(R(12,5),c1),mul(R(4,5),c2)));
const eps=mul(R(550,273),D);
const checks={
  D0_lower:lt(pow(R(151,100),2),R(1691,735)),
  Rstrip_upper:lt(R(200,251),pow(r,2)),
  rstar_lower:lt(pow(add(mul(pow(R(39,50),2),R(2)),R(1)),2),R(5)),
  chord_relative_error:lt(eps,R(2,5)),
  root_improves_old:lt(pow(R(37234,21609),2),R(3)),
  root_upper:show(R(125,147)),
  epsilon_upper:show(eps), D_upper:show(D)
};
if(Object.values(checks).some(x=>x===false))throw new Error(JSON.stringify(checks));
fs.writeFileSync('results/c155/ROTATION_RATIONAL_CERTIFICATE.json',JSON.stringify(checks,null,2)+'\n');
process.stdout.write(JSON.stringify(checks,null,2)+'\n');

```

Recorded output:
```json
{
  "D0_lower": true,
  "Rstrip_upper": true,
  "rstar_lower": true,
  "chord_relative_error": true,
  "root_improves_old": true,
  "root_upper": "125/147",
  "epsilon_upper": "176174453125/444001678848",
  "D_upper": "640634375/3252759552"
}

```
