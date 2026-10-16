function j(n,x){let t=Math.pow(x/2,n);for(let k=2;k<=n;k++)t/=k;let s=t;for(let m=1;m<200;m++){t*=-(x*x/4)/(m*(n+m));s+=t;if(Math.abs(t)<1e-16*Math.max(1,Math.abs(s))&&m>x)break;}return s;}
function ys(x,N){const gamma=.5772156649015328606;let t=1,H=0,s=0,sd=0;for(let m=1;m<200;m++){H+=1/m;t*=-(x*x/4)/(m*m);s-=H*t;sd-=m*H*t;if(Math.abs(t)<1e-18&&m>x)break;}let arr=[2/Math.PI*((Math.log(x/2)+gamma)*j(0,x)+s),2/Math.PI*((Math.log(x/2)+gamma)*j(1,x)-j(0,x)/x-2*sd/x)];for(let n=1;n<N;n++)arr.push(2*n/x*arr[n]-arr[n-1]);return arr;}
function qGauge(a,theta,N=70){const Y=ys(a,N);let re=0,im=0;for(let n=0;n<=N;n++){const J=j(n,a),den=J*J+Y[n]*Y[n],fr=J/den,fi=-Y[n]/den,m=n%4,cos=[1,0,-1,0][m],sin=[0,1,0,-1][m],f=n?2*Math.cos(n*theta):1;re+=f*(cos*fr-sin*fi);im+=f*(cos*fi+sin*fr);}const ph=-a*Math.cos(theta),vr=(re*Math.cos(ph)-im*Math.sin(ph)),vi=(re*Math.sin(ph)+im*Math.cos(ph));return {re:2*vi/(Math.PI*a),im:-2*vr/(Math.PI*a)};}

const forward=[];
for(let a=.5;a<=20;a+=.5){const y=ys(a,70);let re=0,im=0;for(let n=0;n<=70;n++){const J=j(n,a),Y=y[n],f=n?2:1;re+=f*4*J*Y/(J*J+Y*Y);im+=f*4*J*J/(J*J+Y*Y);}forward.push([a,re,im]);}
const boundary=[1,2,5,10,15].map(a=>({a,values:[0,Math.PI/8,Math.PI/4,Math.PI/2,3*Math.PI/4,Math.PI].map(theta=>({theta,...qGauge(a,theta)}))}));
console.log(JSON.stringify({forward,boundary},null,2));

