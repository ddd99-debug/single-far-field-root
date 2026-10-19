# Axis local composite barrier, including real transverse sources

Evidence: AUTHOR_RESEARCH. This is a scoped geometric proposition, not physical uniqueness, not a new middle arrival, and not a global obstruction to finite Z excursions. No native acceptance is claimed.

## Statement and hypotheses

Keep the original direction t. Assume it is a coordinate direction, t2*t3=0. The orthonormal computational coordinates (x,v,w)=(y1,t2*y2+t3*y3,-t3*y2+t2*y3) give exactly

P=f(x)+f(v)+f(w)-1, f(z)=z^4+z^2.

Put a^2=(sqrt(5)-1)/2, c=2^(-1/4), L=a, |ell0|<a,
psi0=a^2/(a^2-ell0^2), psi(w)=psi0*(1-w^2/a^2),
W=psi(w)*(-f'(v),f'(x),0), Z=(1+x)*(-f'(w),0,f'(x)).
These are the exact original fields; no new direction or leaf weight is selected. Write F=FZ_zeta o FW_tau on the local continuation from real sources. All squares are bilinear. Let s0=s_a(1), h=s0/psi0, where

s_a(E)=(1/2)*integral_0^1 [(1-z^2)^2+4E(1+z^4)]^(-1/2) dz.

There are explicitly specified positive constants eta,cstar below such that, for EVERY complex zeta with 0<|zeta|<=eta, there are distinct actual real sources on Gamma whose F images have a null nonzero chord at a real imaginary-time height

H(zeta) <= h-cstar*|zeta|^2/(64*psi0) < h.

Their common real W phase can be adjusted to any nearby Re tau. Thus a compatible all-source nonvanishing branch cannot cross from below the continuous local zero graphs to Im tau>=h while staying in the specified local product neighborhood. This is not an assertion about general non-axis t, about the first event of the entire wall, or about paths leaving that neighborhood.

## 1. Actual trajectories and energy derivative

For E near 1 define a_E>0 by f(a_E)=E. The imaginary V trajectory from (a_E,0,0) has the form (x,iu,0), with
x'=2u-4u^3, u'=4x^3+2x, f(x)+u^4-u^2=E.
For E=1 and 0<=u<=c, x=sqrt((sqrt(5+4u^2-4u^4)-1)/2)>0. It stays below 1. At u=c, x=c. The swapped initial pair (0,+/-a_E,0) has images +/-(-iu,x,0).

Let Q(E,s)=x(E,s)^2-u(E,s)^2. At its first zero x=u=(E/2)^(1/4), Q_s=-8E. To derive the displayed time integral, set z=u/x. Then
z'=2*sqrt((1-z^2)^2+4E(1+z^4)); the first contact is z=1.
Differentiation under this positive finite integral gives

s_a'(1)=-integral_0^1 (1+z^4)/[(1-z^2)^2+4(1+z^4)]^(3/2) dz <0,
Q_E(1,s0)=8*s_a'(1).

For a real transverse source coordinate m, E(m)=1-m^2-m^4 and the effective V time at the fixed W time ih is s0*(1-m^2/a^2). Therefore

Q(E(m),s0*(1-m^2/a^2))=k0*m^2+O(m^4),
k0=8*(s0/a^2-s_a'(1))>0.

The term s0/a^2 is the transverse time shear from the original W. It must not be omitted. At either central pair q_tau=32i*psi0 and q_Imtau=-32*psi0.

## 2. Three DIFFERENT real source families

All coordinates in this paragraph are (x,v,w). Set a(m)=a_{E(m)}.

X(m): X_+(m)=(a(m),0,m), X_-(m)=(-a(m),0,-m). This is an antipodal pair on opposite leaves.

T(0): T_+=(0,a,0), T_-=(0,-a,0). This is the fixed second central pair.

T_same(m): T_+(m)=(0,a(m),m), T_-(m)=(0,-a(m),m). This pair lies on the SAME leaf and is not antipodal for m!=0.

Their images at (tau,zeta)=(ih,0) have xy components governed by Q above. Consequently q_X=4(Q+m^2), q_Tsame=4Q. Their Hessians are respectively 8(k0+1) and 8k0, both positive and different. In physical coordinates for the original beta=0,t=e3 choice, w=-y2: the user family +/-(x(s),s,0) is X(m) with m=-s, so its mixed derivative has the opposite sign.

## 3. Exact Z jets

At a central point Y=(x,v,0), write p=f'(x). For the antipodal central pair, Delta=2Y, Delta_zeta=(0,0,2p). Direct differentiation of Z gives

q_zeta=0,
(1/2)q_zetazeta=4[p^2-2(1+x^2)xp]=8x^3p.

The last equality uses p=4x^3+2x. Thus at Y=(c,ic,0) the coefficient is K1=8(sqrt(2)+1); at Y=(-ic,c,0) it is -K2=-8(sqrt(2)-1).

For X(m), the two W-image first m derivatives at m=0 are +e_w and -e_w. Hence Delta_m=2e_w and (Delta_zeta)_m=(-4,0,0). It follows that
q_mzeta=2 Delta_m dot Delta_zeta+2 Delta dot (Delta_zeta)_m=8p-16c=32c^3.

For T_same(m), both W-image first m derivatives equal e_w, so Delta_m=0, (Delta_zeta)_m=(-4x,0,0) and
q_mzeta=-16x^2=16c^2.

Thus, at fixed tau=ih,

q_X(m,zeta)=4(k0+1)m^2+32c^3*m*zeta+K1*zeta^2+O((|m|+|zeta|)^3),
q_T(0,zeta)=-K2*zeta^2+O(zeta^4),
q_Tsame(m,zeta)=4k0*m^2+16c^2*m*zeta-K2*zeta^2+O((|m|+|zeta|)^3).

The fourth-order assertion only applies to the fixed central pair: w reflection fixes its initial data and conjugates Z_zeta to Z_-zeta. No such evenness in zeta alone is claimed for m!=0.

These jets include the complete factor (1+x). An exact rational polynomial program checks the pure and mixed derivatives. The independent helper's frozen axis calculation agrees on the two fixed pairs; the coordinator's same-leaf note agrees on T_same. Neither external author calculation contains the opposite-leaf enhancement as an accepted theorem.

## 4. Actual real-source zero graphs and quantitative negative bound

Use normalized time sigma=psi0*tau and epsilon=sigma-i*s0. For each source family, q_epsilon=32i at (0,0,0), and both linear m,zeta derivatives vanish. Holomorphic zero graphs epsilon_j(m,zeta) exist. Their quadratic terms are i/32 times the quadratic q numerators just displayed.

For zeta=u+iv choose the real value m_X=-4c^3*u/(k0+1). Let
M=64c^6/(k0+1), A=K1, D=K2,
cstar=D*M/[2(A+D)-M]>0.
Since 0<M<A+D=16sqrt(2), the maximum on u^2+v^2=1 of
min{A(u^2-v^2)-M*u^2, -D(u^2-v^2)}
is exactly -cstar. Indeed put q=u^2; the increasing first affine function and decreasing second affine function intersect at q=(A+D)/[2(A+D)-M] in (1/2,1). The smaller function has its maximum there. This pays all complex angles, including u^2=v^2.

For clarity a different valid enhancement uses T_same: choose m_T=-2c^2*u/k0. Together with the fixed first central pair its two numerators are A(u^2-v^2) and -D(u^2-v^2)-8u^2/k0. Their maximum minimum is -c0, where c0=A/(4sqrt(2)*k0+1)>0. This is a different source family and is not used to identify the Hessian of X(m). The explicit neighborhood below is proved using X(m) and T(0).

For real m let epsilon_j=r_j+i d_j. At any nearby tau with Im tau=(s0+d_j)/psi0, replace both REAL initial sources of that family by FW_{r_j/psi0-Re tau} of those sources. Real W is a complete diffeomorphism of the compact real Gamma. The compatible flow law makes the composite images precisely the images at the holomorphic zero time. They therefore have q=0. The images remain distinct by continuity from their nonzero Hermitian separation 2sqrt(2)c. This is a zero of a genuine off-diagonal source pair, not merely a fixed-coordinate complex root.

## 5. An explicit, conservative remainder neighborhood

The following powers of two are exact real numbers, not floating-point radii. Set

R=2^(-1024), r_e=R^2/2^16, d=R^2/2^24,
eta=min{d/8, cstar*d^3/(65536*r_e)}.

We justify the holomorphic domains and the constants rather than leaving an unspecified O term. Normalize W to W0=W/psi0. On |x|,|v|,|w|<=2, a^2>1/2 gives
|W0|_infty<=324, ||DW0||_infty<=738<800,
|Z|_infty<=108, ||DZ||_infty<=186.
The central imaginary W0 trajectories up to s0 lie in the unit polydisk and s0<1/4, since the denominator in the time integral is strictly greater than 2 except at an irrelevant endpoint inequality. More explicitly (1-z^2)^2+4(1+z^4)=5-2z^2+5z^4>=24/5>4.

The analytic root a(m)=sqrt((sqrt(5-4m^2-4m^4)-1)/2) continued from a is defined for |m|<=1/16, with |a(m)-a|<=2|m|^2. This follows either by differentiating f(a(m))=1-m^2-m^4 on the positive-root disk or directly by the two displayed square roots; their arguments remain in disks disjoint from the negative real axis and zero.

For |m|<=R, initial perturbations have infinity norm at most 2R. Gronwall along the fixed straight imaginary-time segment bounds their image perturbation by 2R*exp(200)<1/4. This is a bootstrap estimate: while the trajectory remains within the radius-one buffer inside the 2-polydisk the derivative bound applies; the estimate prevents its first exit. Finite-time continuation and local complex ODE uniqueness therefore supply the entire trajectory and analytic dependence. An additional terminal normalized time |epsilon|<=R and Z time |zeta|<=R change coordinates by at most 324R and 108R respectively, with the same bootstrap. All final coordinates remain strictly below 2. This establishes q holomorphic on a neighborhood of the CLOSED three-variable polydisk of radius R with |q|<=48. This argument applies to X(m), T_same(m), and the fixed T(0). It constructs only their neighborhoods, not the whole wall.

Cauchy coefficients satisfy |q_abc|<=48R^(-a-b-c). For |epsilon|<=r_e and |m|,|zeta|<=d, put t=r_e/R<1/10. Summing the differentiated majorant gives
|q_epsilon-32i| <=(48/R)*[(1-t)^(-4)-1] <=768*r_e/R^2 <1.
Because q(0,0,0)=q_m=q_zeta=0,
|q(0,m,zeta)|<=384*d^2/R^2<r_e.
On |epsilon|=r_e the difference from 32i*epsilon is less than 2r_e. Rouché gives exactly one zero in that disk for each (m,zeta) in the d-polydisk, and the derivative estimate makes it simple. It follows by the implicit theorem and uniqueness that epsilon_j is holomorphic there and |epsilon_j|<r_e.

Applying two-variable Cauchy estimates to this zero graph, its remainder after total degree two obeys
|Rem_j(m,zeta)|<=16*r_e*(max(|m|,|zeta|)/d)^3
whenever max(|m|,|zeta|)<=d/2. The bound uses sum_{n>=3}(n+1)t^n<=16t^3 for 0<=t<=1/2.

Since |m_X|<=4|zeta|, both required graphs satisfy
|Rem_j|<=1024*r_e*|zeta|^3/d^3.
For 0<|zeta|<=eta this is at most cstar*|zeta|^2/64. The exact quadratic minimum from section 4 consequently yields

min_j Im tau_j <= h-cstar*|zeta|^2/(64*psi0).

Thus the remainder is uniform over the full complex angular circle, and a definite nonempty real neighborhood has been paid. No numerical usefulness is claimed for its very small size.

One precise local product neighborhood is |Re(psi0*tau)|<r_e, |Im(psi0*tau)-s0|<2r_e, |zeta|<eta. The graph minimum is continuous, lies between h-r_e/psi0 and h+r_e/psi0, and is at most h. Every continuous path in this neighborhood starting below both graphs and reaching Im tau>=h crosses a true source-pair zero graph. Compatible local branch matching is essential. An excursion outside this neighborhood is outside this proposition.

## Dependencies, reproducibility and scope

Only the displayed quartic, the original W,Z, elementary finite-dimensional complex ODE existence/uniqueness and Gronwall, Cauchy estimates, Rouché, and the holomorphic implicit function theorem are used. No C147 transport result or physical boundary operator theorem is consumed. The local zero-graph step can equivalently be obtained by contraction; Rouché here explicitly counts its unique root.

Reproduce the polynomial jets with results/c148/code/geometry_checks_v002.cjs and inspect its raw output. The energy integral, derivative, majorants and negative bound are analytic proof, not certified by floating point. Source hashes and exact requested scope belong to the frozen review packet.

The first unproved arrow for C148 remains construction of a finite path to a predeclared useful same-Q target with common WHOLE-wall existence and all source-pair/diagonal/normal/root margins. This proposition supplies a local obstruction, not that path. It establishes no new actual field, no S3 holomorphy, no Calderon residual propagation, no complete Cauchy germ, no new old-atlas exit, and no physical obstacle-pair exclusion.


# Dependency boundary for the exact native request

The proposition is self-contained in PROOF.md. Its mathematical premises are exactly the quartic, original coordinate-direction subcase, original weight and specified W,Z stated there. No C147 theorem is imported. C147 A–E and N1–N5 are background only; neither their acceptance nor their transport conclusions are asserted here.

The elementary results used are: local holomorphic existence and uniqueness for a polynomial ODE with its usual continuation criterion on compact subsets; the Gronwall bound for differences on a region with a uniform derivative bound; the Cauchy coefficient bound M/R^degree on a polydisk; Rouche's theorem (a strictly smaller boundary perturbation preserves the number of zeros counted with multiplicity); and the holomorphic implicit function theorem at a nonzero scalar derivative. Every required domain and nonzero derivative is proved in the submitted text. No specialized literature result, operator theory, numerical enclosure, or historical proof is assumed.

Exact symbolic scripts below check polynomial jets only. Quadrature outputs are explicitly UNVALIDATED_FLOAT_DIAGNOSTIC_ONLY and are not premises. The helper axis note and coordinator same-leaf note are author comparisons, not accepted theorems. The full helper's general-t claims are excluded from this request. Its full frozen files remain provided in deps for provenance; they are not required to establish or verify the submitted axis proposition.


# Complete author arithmetic / source comparison: deps/AUTHOR_GEOMETRY_CHECKS.cjs

// Exact jets in Q[c,i]/(c^4=1/2,i^2=-1), followed by explicitly non-certified quadrature.
const fs=require('fs');
function rat(n,d=1n){n=BigInt(n);d=BigInt(d);let a=n<0n?-n:n,b=d<0n?-d:d;while(b){let t=a%b;a=b;b=t;}if(!a)a=1n;if(d<0n)a=-a;return [n/a,d/a];}
const ra=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const rm=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
const rn=a=>[-a[0],a[1]];
function sc(n){let a=Array.from({length:8},()=>rat(0));a[0]=rat(n);return a;}
function sym(k,j=0){let a=sc(0);a[k+4*j]=rat(1);return a;}
const add=(a,b)=>a.map((x,i)=>ra(x,b[i])),neg=a=>a.map(rn),sub=(a,b)=>add(a,neg(b));
function mul(a,b){let c=sc(0);for(let j=0;j<8;j++)for(let k=0;k<8;k++){let deg=j%4+k%4,im=(j>=4?1:0)+(k>=4?1:0);let f=rm(a[j],b[k]);if(deg>=4){deg-=4;f=rm(f,rat(1,2));}if(im>=2){im-=2;f=rn(f);}c[deg+4*im]=ra(c[deg+4*im],f);}return c;}
const scale=(a,n)=>mul(a,sc(n)),pow=(a,n)=>{let r=sc(1);for(let k=0;k<n;k++)r=mul(r,a);return r;};
const eq=(a,b)=>a.every((v,k)=>v[0]*b[k][1]===b[k][0]*v[1]);
const fmt=a=>a.map((v,k)=>v[0]===0n?'':`${v[0]}/${v[1]}*c^${k%4}${k>=4?'*i':''}`).filter(Boolean).join(' + ')||'0';
const sum=a=>a.reduce(add,sc(0)),dot=(a,b)=>sum(a.map((v,k)=>mul(v,b[k])));
const vadd=(a,b)=>a.map((x,k)=>add(x,b[k])),vsub=(a,b)=>a.map((x,k)=>sub(x,b[k]));
const vmul=(a,n)=>a.map(x=>scale(x,n));
const pp=x=>add(scale(pow(x,3),4),scale(x,2));
const hp=x=>add(scale(pow(x,2),12),sc(2));
// coordinate order (x,v,w), axis t=e3, ell=w.
function Z(y){let [x,v,w]=y;return [neg(mul(add(sc(1),x),pp(w))),sc(0),mul(add(sc(1),x),pp(x))];}
function DZ(y,e){let [x,v,w]=y;return [neg(add(mul(pp(w),e[0]),mul(mul(add(sc(1),x),hp(w)),e[2]))),sc(0),mul(add(pp(x),mul(add(sc(1),x),hp(x))),e[0])];}
function V(y){return [neg(pp(y[1])),pp(y[0]),sc(0)];}
const c=sym(1),ii=sym(0,1),zero=sc(0),one=sc(1);
const jets=[];
for(const [name,y] of [['x_pair',[c,mul(ii,c),zero]],['t_pair',[neg(mul(ii,c)),c,zero]]]){
 const yn=vmul(y,-1),D=vmul(y,2),zp=Z(y),zn=Z(yn),D1=vsub(zp,zn),D2=vsub(DZ(y,zp),DZ(yn,zn));
 const q0=dot(D,D),q1=scale(dot(D,D1),2),q2=add(dot(D1,D1),dot(D,D2));
 const qTau=scale(dot(D,V(y)),4);
 const expected=name==='x_pair'?add(scale(pow(c,2),16),sc(8)):sub(sc(8),scale(pow(c,2),16));
 if(!eq(q0,zero)||!eq(q1,zero)||!eq(q2,expected)||!eq(qTau,scale(ii,32)))throw Error('jet failed '+name);
 // common source w derivative at the W image is e_w; D_m=0, but Z difference changes.
 const ew=[zero,zero,one],D1m=vsub(DZ(y,ew),DZ(yn,ew));
 const qmZ=scale(dot(D,D1m),2);
 const expm=name==='x_pair'?scale(pow(c,2),-16):scale(pow(c,2),16);
 if(!eq(qmZ,expm))throw Error('mixed jet failed');
 jets.push({name,q0:fmt(q0),q_zeta:fmt(q1),coefficient_zeta2:fmt(q2),q_tau:fmt(qTau),q_m_zeta:fmt(qmZ)});
}
function simpson(f,a,b,n=20000){if(n%2)n++;let s=f(a)+f(b),h=(b-a)/n;for(let j=1;j<n;j++)s+=(j%2?4:2)*f(a+j*h);return s*h/3;}
const aa=(Math.sqrt(5)-1)/2,cc=2**(-.25);
const sa=E=>.5*simpson(z=>1/Math.sqrt((1-z*z)**2+4*E*(1+z**4)),0,1);
const saPrime=-simpson(z=>(1+z**4)/((1-z*z)**2+4*(1+z**4))**1.5,0,1);
const h=sa(1),k0=8*(h/aa-saPrime),K1=8*(Math.sqrt(2)+1),K2=8*(Math.sqrt(2)-1),c0=K1/(4*Math.sqrt(2)*k0+1);
const xc=B=>Math.sqrt((Math.sqrt(5+4*B*B-4*B**4)-1)/2);
const b=.8,r=xc(b)-b,Bz=Math.sqrt((1+Math.sqrt(5))/2);
const time=B=>simpson(u=>1/(4*xc(u)**3+2*xc(u)),0,B);
const geom={evidence:'UNVALIDATED_FLOAT_DIAGNOSTIC_ONLY',axis:{a2:aa,rho:cc,h_a:h,sa_prime:saPrime,k0,c0,b,r,Bz,theta_b_im:time(b),old_G_radius_threshold:Math.hypot(cc-xc(b),cc-b)},targets:[.81,.84,cc,.85,.9,1].map(B=>({B,x:xc(B),theta_im:time(B),central_wall_crossed:B>=cc,distance_from_Ystar:Math.hypot(xc(B)-xc(b),B-b)}))};
fs.mkdirSync('results/c148/logs',{recursive:true});
const antipodalY=[c,mul(ii,c),zero], oppositeY=vmul(antipodalY,-1), ew=[zero,zero,one];
const antiDelta=vmul(antipodalY,2),antiDm=vmul(ew,2),antiDz=vsub(Z(antipodalY),Z(oppositeY));
const antiDzm=vadd(DZ(antipodalY,ew),DZ(oppositeY,ew));
const antiMixed=scale(add(dot(antiDm,antiDz),dot(antiDelta,antiDzm)),2);
if(!eq(antiMixed,scale(pow(c,3),32)))throw Error('opposite-leaf mixed derivative');
jets.push({name:'x_pair_opposite_leaf_antipodal',q_m_zeta:fmt(antiMixed),Hessian:'8*(k0+1)',source:'+/-(a(E(m)),0,m)'});
const M=64*cc**6/(k0+1);geom.axis.cstar=K2*M/(2*(K1+K2)-M);geom.axis.M=M;
const report={exact_ring:'Q[c,i]/(c^4-1/2,i^2+1)',exact_jets:jets,diagnostic:geom};
fs.writeFileSync('results/c148/logs/geometry_checks_002.json',JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify(report,null,2));


# Complete author arithmetic / source comparison: deps/AUTHOR_GEOMETRY_OUTPUT.json

{
  "exact_ring": "Q[c,i]/(c^4-1/2,i^2+1)",
  "exact_jets": [
    {
      "name": "x_pair",
      "q0": "0",
      "q_zeta": "0",
      "coefficient_zeta2": "8/1*c^0 + 16/1*c^2",
      "q_tau": "32/1*c^0*i",
      "q_m_zeta": "-16/1*c^2"
    },
    {
      "name": "t_pair",
      "q0": "0",
      "q_zeta": "0",
      "coefficient_zeta2": "8/1*c^0 + -16/1*c^2",
      "q_tau": "32/1*c^0*i",
      "q_m_zeta": "16/1*c^2"
    },
    {
      "name": "x_pair_opposite_leaf_antipodal",
      "q_m_zeta": "32/1*c^3",
      "Hessian": "8*(k0+1)",
      "source": "+/-(a(E(m)),0,m)"
    }
  ],
  "diagnostic": {
    "evidence": "UNVALIDATED_FLOAT_DIAGNOSTIC_ONLY",
    "axis": {
      "a2": 0.6180339887498949,
      "rho": 0.8408964152537145,
      "h_a": 0.21796830076537768,
      "sa_prime": -0.09685087817392969,
      "k0": 3.5962479782589636,
      "c0": 0.9049009369863539,
      "b": 0.8,
      "r": 0.04659133821484995,
      "Bz": 1.272019649514069,
      "theta_b_im": 0.20797493455999042,
      "old_G_radius_threshold": 0.04129102721097547,
      "cstar": 0.40448094409474605,
      "M": 4.923019189782853
    },
    "targets": [
      {
        "B": 0.81,
        "x": 0.8454325920701166,
        "theta_im": 0.21040552027255024,
        "central_wall_crossed": false,
        "distance_from_Ystar": 0.010066910778780887
      },
      {
        "B": 0.84,
        "x": 0.8410495443577061,
        "theta_im": 0.21774756380100316,
        "central_wall_crossed": false,
        "distance_from_Ystar": 0.04038206878250633
      },
      {
        "B": 0.8408964152537145,
        "x": 0.8408964152537145,
        "theta_im": 0.21796830076537846,
        "central_wall_crossed": true,
        "distance_from_Ystar": 0.04129102721097547
      },
      {
        "B": 0.85,
        "x": 0.8392642366725176,
        "theta_im": 0.22021511394237656,
        "central_wall_crossed": true,
        "distance_from_Ystar": 0.05053401247686199
      },
      {
        "B": 0.9,
        "x": 0.8275644151743448,
        "theta_im": 0.23275801489373715,
        "central_wall_crossed": true,
        "distance_from_Ystar": 0.10179402634923773
      },
      {
        "B": 1,
        "x": 0.7861513777574233,
        "theta_im": 0.25952711856353045,
        "central_wall_crossed": true,
        "distance_from_Ystar": 0.20893297686123002
      }
    ]
  }
}


# Complete author arithmetic / source comparison: deps/HELPER_AXIS_SECOND_PAIR.md

# Axis-direction second-pair calibration

**AUTHOR_RESEARCH; supplemental to S1--S4.** This is only the original-direction subcase `t2*t3=0`, not a replacement of the original t. It gives two explicit local source-pair walls and does not settle arbitrary small complex composite parameters.

In `(x,v,w)` coordinates, `c=1,e=gamma=0` and

\[
 P=x^4+x^2+v^4+v^2+w^4+w^2-1.
\]

Retain the original `psi0` and let `a,rho,R,h` be as in S1. Take the *second* real antipodal source pair `b_pm=pm(0,a,0)`. Its pure imaginary W trajectory is

\[
 F^W_{is}(b_\pm)=\pm Y_2(s),\qquad
 Y_2(s)=(-ir,x(r),0),\quad u(r)=\psi_0s.
\]

Indeed `dx_coordinate/du=-i A(x(r))` and `dv_coordinate/du=k(r)` follow from the same ODE as for the first pair, now with the x and v roles exchanged and the indicated factor -i. Its square is again `4(x(r)^2-r^2)` and first vanishes at the same h, with `q_{2,tau}=32i psi0`.

For the prescribed Z, at `Y_2(h)=(-i rho,rho,0)` one has

\[
 P_w=0,\quad P_{ww}=2,\quad P_x=-ik,
 \qquad k=2\rho(1-2R),\quad x=-i\rho.
\]

The derivative calculation in PROOF section 6 applies to any central point with w=0, even when x is complex. It gives `q_{2,zeta}=0` and

\[
\begin{aligned}
 q_{2,\zeta\zeta}
 &=8\left[P_x^2-(1+x^2)xP_{ww}P_x\right]\\
 &=8\left[-k^2+2(1-R)\rho k\right]\\
 &=32R^2(1-2R)<0,
 \qquad R=1/\sqrt2.
\end{aligned}
\]

Thus its fixed-pair holomorphic zero graph is

\[
 \tau_{2,*}(\zeta)=ih+
 i\frac{R^2(1-2R)}{2\psi_0}\zeta^2+O(\zeta^4).
\]

For comparison the first pair gives

\[
 \tau_{1,*}(\zeta)=ih+
 i\frac{R^2(2R+1)}{2\psi_0}\zeta^2+O(\zeta^4).
\]

The fourth-order remainder is justified, rather than assumed: reflection in w preserves P and the bilinear square, fixes every initial central point, and conjugates Z-time zeta to -zeta. W preserves w=0. Therefore each pair square is even in zeta; uniqueness of the implicit zero graph makes each tau_j,* even as well.

For small nonzero real zeta, the first graph moves above h and the second moves below h. For small nonzero purely imaginary zeta the signs reverse. The same real W-source reparameterization as S3 converts each fixed-pair graph into a graph of zeros for actual distinct real source pairs. In particular the proposed real-zeta delay of the first axis pair does not remove the axis obstruction: this second pair already produces a lower local wall.

For general `zeta=u+iv`, their leading height changes are their displayed real coefficients times `u^2-v^2`. These second-order terms do not decide the directions `u^2=v^2`. No fourth-order computation, all-source-pair claim, or general-small-complex-parameter exclusion is made here. Other source pairs or diagonal/flow failures can also occur earlier.


# Complete author arithmetic / source comparison: deps/COORDINATOR_SAME_LEAF.md

# Coordinator calculation 001: same transverse coordinate source pair

AUTHOR_RESEARCH only; not a fresh review. This records an independent algebraic check of the actual native author's GEOMETRY_DISCOVERY_001, using its original coordinate-direction subcase. It does not assign the original t anew.

In coordinates (x,v,w), P=x^4+x^2+v^4+v^2+w^4+w^2-1 and psi(w)=psi0(1-w^2/a^2). Use the SECOND pair with the same real transverse coordinate m: (0,+a_E,m),(0,-a_E,m), where E=1-m^2-m^4 and a_E^4+a_E^2=E. These are distinct actual real source points, not an antipodal pair for m nonzero. Their imaginary W-flow images at the central collision are of the form (-ir,+x,m),(+ir,-x,m).

Set z=r/x on the central planar orbit. Its ODE gives
z_u=4*x^2*(1+z^4)+2*(1-z^2)=2*sqrt((1-z^2)^2+4*E*(1+z^4)).
Therefore
s_a(E)=1/2 integral_0^1 [(1-z^2)^2+4E(1+z^4)]^(-1/2) dz,
s_a'(E)=-integral_0^1 (1+z^4)[(1-z^2)^2+4E(1+z^4)]^(-3/2) dz <0.
Differentiation is valid uniformly for E in a compact positive neighborhood of 1. At the central collision the chord derivative in V imaginary time is -32E.

At the original W time h=s_a(1)/psi0 the V time on the m-leaf is s_a(1)*(1-m^2/a^2), whereas the new collision V time is s_a(1)-s_a'(1)m^2+O(m^4). Hence the chord square at fixed h is
q(h,m,0)=32*[s_a(1)/a^2-s_a'(1)]m^2+O(m^4)=4*k0*m^2+O(m^4),
k0=8*[s_a(1)/a^2-s_a'(1)]>0.
This explicitly keeps the cross-leaf time shear. It is not the Hessian for antipodal sources with opposite transverse coordinates.

For the second pair D=(-2ir,2x,0). With Z=(1+x)(P_x partial_w-P_w partial_x), the difference of x velocities is 2ir*P_w. Thus q_zeta=2*(-2ir)*(2ir*P_w)=8*r^2*P_w and q_(m,zeta)=16*rho^2 at m=0. The other diagonal contribution at the original event is -K2*zeta^2, K2=8*(sqrt(2)-1). The first fixed pair contributes K1*zeta^2, K1=8*(sqrt(2)+1).

For zeta=u+iv choose the real source parameter m=-2*rho^2*u/k0. The two collision-height quadratic numerators are
f1=K1*(u^2-v^2),
f2=-K2*(u^2-v^2)-8*u^2/k0.
Writing w=(u^2-v^2)/(u^2+v^2), their normalized minimum is the minimum of two affine functions on [-1,1]. Their intersection occurs at w=-1/(4*sqrt(2)*k0+1), inside this interval. Thus
min(f1,f2) <= -c0*(u^2+v^2),
c0=K1/(4*sqrt(2)*k0+1)>0.

The real source relabeling, finite local flow neighborhoods, common O(|zeta|^3) remainders and branch identities are still required in the final proof; this calculation alone is not the complete theorem. Nor does it control general t, finite Z excursions, all earlier source events, spatial Cauchy regularity or new middle arrival. The full native statement/proof must bind these exclusions before verification.
