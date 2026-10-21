// Original floating-point V8 exploration; diagnostic only, not certification.
function fact(n){let f=1;for(let j=1;j<=n;j++) f*=j;return f}
function hn(n){let s=0;for(let j=1;j<=n;j++)s+=1/j;return s}
function bessel(n,x){const pi=Math.PI,gam=.5772156649015329;let term=(x/2)**n/fact(n),J=0,S=0;for(let m=0;m<160;m++){J+=term;S+=term*(hn(m)+hn(n+m)-2*gam);term*=-(x*x/4)/((m+1)*(n+m+1));if(m>30&&Math.abs(term)<1e-30)break}let neg=0;for(let m=0;m<n;m++) neg+=fact(n-m-1)/fact(m)*(x/2)**(2*m-n);return [J,2/pi*Math.log(x/2)*J-(neg+S)/pi]}
function q(a,t,N){let re=0,im=0;for(let n=0;n<=N;n++){let [j,y]=bessel(n,a),den=j*j+y*y,f=(n===0?1:2*Math.cos(n*t)),cr=[1,0,-1,0][n%4],ci=[0,1,0,-1][n%4];re+=f*(cr*j+ci*y)/den;im+=f*(ci*j-cr*y)/den}let qr=2/(Math.PI*a)*im,qi=-2/(Math.PI*a)*re;return qr*Math.cos(a*Math.cos(t))+qi*Math.sin(a*Math.cos(t))}
for(let a of [.5,1,2,3,4,5,7,10]){let best=[Infinity,0];for(let j=0;j<=100;j++){let t=Math.PI*j/100,z=q(a,t,45);if(z<best[0])best=[z,t]}text({a,minRePbarQ:best});}
store("bessel_code",String(bessel));
