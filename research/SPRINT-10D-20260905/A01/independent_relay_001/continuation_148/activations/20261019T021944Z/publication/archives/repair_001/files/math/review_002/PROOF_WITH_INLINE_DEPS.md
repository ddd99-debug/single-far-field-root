# Complete proof, review_002

# A strictly earlier axis W tangent and area event

AUTHOR_RESEARCH. Discovered AFTER review_001 was frozen; not part of that request. This does not invalidate the scoped local pair barrier there, which never asserted global earliest incidence.

## Precise statement

Retain the original coordinate-direction subcase and all notation of AXIS_LOCAL_BARRIER_001. Set d0=sqrt((sqrt(3)-1)/2); Xd=(d0,d0,0) is an actual real source in the (x,v,w) computational coordinates. Let qd be the unique root in (5,49/9) of

2q^3-15q^2+24q+1=0,

rd=(sqrt(qd)-1)/(sqrt(qd)+1),
sd=(1/2) integral_0^rd (3-14r^2+3r^4)^(-1/2) dr,
hd=sd/psi0.

The first zero of the squared transported real tangent W(Xd) along tau=is, 0<=s<=hd, is at hd. At that point the normal square also vanishes. The trajectory and flow derivative remain finite. On any common compatible autonomous W continuation, real relabeling makes Im tau=+/-hd genuine diagonal-degeneracy barriers. Earlier full-wall failures are not excluded.

In particular sd<31/200<1/(4sqrt(2))<=sa. The central source-pair height h=sa/psi0 is therefore NOT the earliest full-wall obstruction in this actual subclass.

## Proof and exact root

Normalize time by sigma=psi0*tau. On w=0 the normalized field is V. Its imaginary-time trajectory from Xd has x=A-iB, v=A+iB, A>0,B>=0. Direct substitution into iV gives

A'=2B+12A^2B-4B^3,
B'=2A+4A^3-12AB^2,
2(A^4-6A^2B^2+B^4+A^2-B^2)=1.

For r=B/A and 0<=r<=2/5, D(r)=3-14r^2+3r^4 is positive. The actual root and speed are

A^2=1/[1-r^2+sqrt(D(r))],
r'=2sqrt(D(r))>0.

These formulas start at A=d0,B=0 and directly verify the ODE. They are finite throughout this interval. Let p=f'(x)=U-iV1 and f'(v)=U+iV1. Since the flow transports its own vector field,

DFW_tau(Xd) W(Xd)=W(FW_tau Xd).

The latter tangent has square psi0^2*[p^2+conjugate(p)^2]=2psi0^2*(U^2-V1^2). This is also psi0^2 times the full normal square, since Pw=0. U,V1 are positive up to the event; this follows from r<2/5: U=2A+4A^3(1-3r^2)>0 and V1=2Ar+4A^3(3r-r^3)>0 for r>0. Thus the first possible zero is U=V1.

Put xi=A-B>0, eta=A+B>0, t=eta/xi>1. On this symmetry line the curve equation is

-(xi^4+eta^4)/2+3xi^2 eta^2+2xi eta-1=0.

The condition U=V1 is equivalently eta^3-3xi^2 eta-xi=0. Hence t^2>3 and xi^2=1/[t(t^2-3)]. Substitution in the curve gives exactly
2t^6-15t^4+24t^2+1=0.
For q>3 the cubic is negative through q=4 and strictly increasing for q>4, because its derivative is 6(q-1)(q-4). Its values at 5 and 49/9 are -4 and 7148/729 respectively. Thus there is exactly one permissible root before r=2/5, and rd<2/5. Conversely the positive root supplies the positive xi,eta,A,B solving both equations on the selected trajectory, so no spurious root was introduced.

The vector W(Xd) is a nonzero real tangent initially. At the event its image is a nonzero complex tangent of zero bilinear square (the gradient is not the zero vector). Analytic ODE continuation and the variational equation remain finite on the compact trajectory. Since div W=0, det DFW=1; the cofactor normal equals gradP(FW Xd)/|gradP(Xd)| and its square vanishes at the same event. Thus complex smoothness of Q does not repair this tangent or area root.

The strict time ordering has a rational proof. The integrand (2sqrt(D(r)))^(-1) is increasing on [0,2/5]. At r=1/10,2/10,3/10,4/10 it is respectively less than 30/100,32/100,38/100,55/100, as follows by squaring positive rational inequalities. Four upper rectangles give
sd < (1/10)*(30+32+38+55)/100=31/200.
Meanwhile 5-2z^2+5z^4<=8 on [0,1], hence sa>=1/(2sqrt(8))=1/(4sqrt(2)). Squaring gives 31/200<1/(4sqrt(2)).

For a common compatible W path, relabel the source by the complete real flow FW_{-Re tau}(Xd) and use its real tangent W at that real source. The autonomous flow law transports it to W of the displayed pure imaginary orbit. Therefore a first crossing of Im tau=hd hits a null real-source tangent. Conjugation gives -hd. This argument is along the compatible branch and does not reset roots or choose a new sheet.

## Actual 017 comparison

In the centered case alpha=beta=0 the original t is a coordinate direction, psi0=1, theta(B)=i*s(B), where s(B)=integral_0^B du/P1(xc(u)). There is a unique Bd in (0,c) with s(Bd)=sd. For the original Bgoal=b+2Rg, use the ORIGINAL Rg: if Bgoal>=Bd the proposed whole-wall W route necessarily hits this diagonal barrier by B=Bd (unless another event stops it earlier). If Bgoal<Bd, only this necessary check is passed. Y* itself is before this barrier exactly when b<Bd; the earlier fact b<c proves only that Y* precedes the CENTRAL PAIR barrier. No contradiction arises between these statements.

For noncentered coordinate t, compare the entire actual theta segment with +/-hd. For non-axis t this particular symmetry orbit is unavailable; no extension is asserted. The general central wall remains a necessary check there.

## Scope and reproducibility

node results/c148/code/axis_diagonal_event.cjs gives unvalidated diagnostic values rd~0.38833985, sd~0.13217511, sa~0.21796830. The exact cubic, root isolation, integral formulas and rational bounds above carry the assertion, not those decimals. No certificate for the remaining continuous full-wall infimum or any finite Z bypass is supplied here.


# Earlier normal event: four real sources obstruct every small complex Z perturbation

AUTHOR_RESEARCH, new after review_001. This proof does not inherit review_001 acceptance. It is a local failure certificate for the prescribed geometric mechanism, not physical uniqueness or global impossibility of a finite composite bypass.

## Exact signature

Assume the ORIGINAL t is a coordinate direction. In the computational coordinates (x,v,w) the original quartic is P=f(x)+f(v)+f(w)-1, f(z)=z^4+z^2. Let a^2=(sqrt(5)-1)/2, |ell0|<a, psi0=a^2/(a^2-ell0^2),
W=psi0*(1-w^2/a^2)*(-f'(v),f'(x),0),
Z=(1+x)*(-f'(w),0,f'(x)), F=FZ_zeta o FW_tau.

Use d0,rd,sd,hd=sd/psi0 and A,B from AXIS_DIAGONAL_EVENT_001 (whose full proof is included in the request):
qd is the unique root in (5,49/9) of 2q^3-15q^2+24q+1=0;
rd=(sqrt(qd)-1)/(sqrt(qd)+1),
A^2=1/[1-rd^2+sqrt(3-14rd^2+3rd^4)], B=rd*A,
sd=(1/2)*integral_0^rd (3-14r^2+3r^4)^(-1/2)dr.

There are explicit eta_N,c_N>0 below such that for EVERY complex zeta with 0<|zeta|<=eta_N, at least one of FOUR specified, genuinely real source families has a normal/area-square zero at a height

H(zeta)<=hd-c_N*|zeta|^2/(2*psi0)<hd.

The families are common real W relabelings of (d0,d0,0),(-d0,-d0,0),(d0,-d0,0),(-d0,d0,0), where d0^2=(sqrt(3)-1)/2. They remain real sources on the original Gamma. A compatible all-wall branch cannot cross the resulting local graphs while retaining nonzero normal/area roots. Arbitrary finite Z excursions, general non-axis t, and globally earliest wall incidence are explicitly excluded.

## 1. Four actual images, same branch and nonzero time derivative

Normalize time sigma=psi0*tau. At sigma=i*sd, the four continued images, in the listed order, are
(x,bar x,0), (-x,-bar x,0), (bar x,-x,0), (-bar x,x,0),
x=A-iB.
These follow from the real polynomial ODE and its sign/reflection symmetries along the finite initial trajectories; they are not alternative root choices at the endpoint. Put p=f'(x)=U(1-i), U>0. The diagonal-event proof gives f'(bar x)=U(1+i) and chi=sum_j f'(yj)^2=0.

For sigma-flow V on w=0,
chi_sigma=2 f'(x)f'(v)[f''(v)-f''(x)].
At the first point this equals 192i*A*B*U^2. At the second point both first derivatives reverse signs and the second derivatives do not. At the third and fourth points their product changes sign, as does v^2-x^2. Thus ALL FOUR have

chi_sigma=i*D0, D0=192*A*B*U^2>0,
chi_tau=i*psi0*D0, chi_Imtau=-psi0*D0<0.

In particular their zero graphs are simple. For later explicit estimates D0>64: A>18/25>7/10, B>27/100>1/4 and U=2A+4A^3(1-3rd^2)>36/25>7/5 imply D0>192*(7/10)*(1/4)*(7/5)^2>64.

## 2. Complete Z acceleration and quadratic zero times

At w=0 write h=1+x, p=f'(x), H=f''(x). The first Z velocities are x'=0,w'=hp. The second x velocity is x''=-2h^2p. Since chi_x=2pH, chi_w=0, chi_ww=8 there,

chi_zeta=0,
chi_zetazeta=8h^2p^2+(2pH)*(-2h^2p)
                 =-48*x^2*(1+x)^2*p^2.

This includes both the (1+x) factor and the full acceleration. Let g_+=x^2*(1+x)^2, g_-=x^2*(1-x)^2. The unique local holomorphic zero times sigma_j=i*sd+epsilon_j(zeta) have quadratic terms

epsilon_1=-g_+*zeta^2/(4AB),
epsilon_2=-g_-*zeta^2/(4AB),
epsilon_3=conjugate(g_+)*zeta^2/(4AB),
epsilon_4=conjugate(g_-)*zeta^2/(4AB).

Each formula has a remainder O(zeta^4). Reflection w->-w fixes the initial w=0 trajectories, preserves chi, and conjugates Z_zeta to Z_-zeta. Thus chi and, by uniqueness, its simple implicit zero graph are even in zeta. This also fixes the signs of the conjugate cases: the factor p^2 changes from -2iU^2 to +2iU^2, whereas chi_sigma is the SAME iD0 in all four cases.

## 3. Exact sign enclosure and a uniform negative bound

From qd>5 and qd<49/9, 3/8<rd<2/5. The formula for A gives 18/25<A<19/25. For a rational check, D decreases on this interval; its lower-end square root is less than 67/64 and its upper-end square root exceeds 114/125. Therefore A^2>32/61>(18/25)^2 and A^2<125/219<(19/25)^2.

Let T=A+2A(A^2-B^2), S=3A^2-B^2. Direct expansion gives
Im g_+=-2B(T+S)<0,
Im g_-=2B(S-T)>0.
Indeed S-T=A[A(3-rd^2)-1-2A^2(1-rd^2)] and the bracket is bounded below by
(18/25)*(71/25)-1-2*(19/25)^2*(55/64)=1041/20000>0.
Also G=Re g_+>0: for z=x(1+x), Re z>abs(Im z) because
1-rd+A(1-2rd-rd^2)>0;
both terms are positive for rd<2/5. Hence Re(z^2)>0.

Define the positive numbers Pplus=-Im g_+, N=Im g_-, G=Re g_+, and
cbar=min{Pplus, N*G/sqrt((Pplus+N)^2+G^2)}, c_N=cbar/(4AB)>0.

Writing R=Re(zeta^2), I=Im(zeta^2), the FOUR quadratic normalized-height numerators are the scalar products of (R,I) with
(Pplus,-G), (-N,-Re g_-), (Pplus,G), (-N,Re g_-),
all divided by 4AB. Their convex hull contains the triangle with vertices (Pplus,+G),(Pplus,-G),(-N,0). That triangle contains the closed disk of radius cbar centered at zero: the distances from zero to its three sides are Pplus and N*G/sqrt((Pplus+N)^2+G^2). It follows that the minimum of the four height quadratics is at most

-c_N*sqrt(R^2+I^2)=-c_N*|zeta|^2.

This is an exact all-angular comparison, not just real/imaginary-axis testing or a positive value at one fixed source.

## 4. Explicit common holomorphic and real remainder neighborhood

Set R0=2^(-1024), e0=R0^2/2^20, d=R0^2/2^30, and
eta_N=min{d/2, d^2*sqrt(c_N/(4e0))}>0.

These are exact positive real constants. They are deliberately conservative and do not claim a useful finite target radius. The bounds establishing their legitimacy are as follows. On the complex 2-polydisk, the normalized field W0=W/psi0 satisfies |W0|_infty<=324 and ||DW0||_infty<=738<800; Z satisfies |Z|_infty<=108 and ||DZ||_infty<=186. The four base trajectories up to sd<31/200 stay strictly in the unit polydisk. The buffer and Gronwall estimates 2R0*exp(200)<1/4, together with terminal displacements 324R0 and 108R0, give holomorphic flow maps for all |epsilon|,|zeta|<=R0 near the four endpoints, with final coordinates strictly below 2. Strict estimates give neighborhoods of these closed polydisks. This is ordinary finite polynomial-ODE continuation and its analytic dependence, not a whole-wall existence assertion.

Since |f'(yj)|<=36 there, |chi|<=3888<4096=M. Cauchy coefficients of chi(epsilon,zeta) are bounded by M*R0^(-degree). On |epsilon|<=e0, |zeta|<=d, the differentiated two-variable geometric series yields
|chi_epsilon-iD0|<=8M*e0/R0^2<1.
There is no constant or linear zeta term, hence
|chi(0,zeta)|<=2M*d^2/R0^2<e0.
On |epsilon|=e0, the difference of chi from iD0*epsilon is less than 2e0, while |iD0*epsilon|>64e0. Rouche gives exactly one zero in that disk; the derivative bound makes it simple and the implicit theorem gives one holomorphic graph epsilon_j on |zeta|<=d, with |epsilon_j|<e0.

Evenness and one-variable Cauchy estimates then bound its remainder by
|Rem_j(zeta)|<=2e0*|zeta|^4/d^4 for |zeta|<=d/2.
For |zeta|<=eta_N, this is at most (c_N/2)*|zeta|^2. Combining with section 3 proves
min_j Im sigma_j <= sd-(c_N/2)*|zeta|^2.

## 5. Real sources, cofactor normal and local obstruction

For a fixed small complex zeta write sigma_j=r_j+i*s_j. At any nearby tau with Im tau=s_j/psi0, relabel the corresponding ORIGINAL real source X_j by FW_{r_j/psi0-Re tau}(X_j). Real W is complete and tangent to the compact real Gamma, so this is an actual real source. The compatible local flow law then gives precisely the four continued zero-graph images after the same Z flow. No branch is reset. A common full-wall continuation, if it exists, must restrict to these same local branches.

Both W and Z preserve P, but div W=0 and div Z=-P_w. The composite determinant is the nonzero exponential integral of div Z. Differentiating P o F=P shows its cofactor normal at any real source X is
N_F=det(DF)*grad P(FX)/|grad P(X)|.
Consequently N_F dot N_F=det(DF)^2*chi(FX)/|grad P(X)|^2. The above zeros therefore force actual cofactor-area-square zeros. The gradient itself is nonzero: any critical point of P has each coordinate 0 or +/-i/sqrt(2), at which P=-1-n/4, never zero. Smoothness of Q thus does not save the normal square or its root.

The minimum of the four graph heights is continuous. In the product neighborhood |Re sigma|<e0, |Im sigma-sd|<2e0, |zeta|<eta_N, a path starting below all four graphs and reaching Im sigma>=sd must cross one of these actual zero graphs. This conclusion is conditional only on the compatible local flow branch specified above. Leaving the product neighborhood is not ruled out.

## 6. Original theta, old atlas and exact unproved arrow

For coordinate t, the actual W marked curve theta(B) must satisfy max_{[0,Bgoal]}|Im theta|<hd to pass even the pure-W normal precheck; the opposite sign follows by real-coefficient conjugation. The centered case has theta=i*s(B) and a unique Bd in (0,c) with s(Bd)=sd. Preserve the original Bgoal=b+2Rg and original Rg. Crossing Bd may precede Y* when b>Bd, whereas b<c only puts Y* before the later central PAIR wall. Strictly passing this normal test is not all-wall admissibility.

General t lacks this axis symmetry and is not covered. Finite Z excursions outside the local product may alter the parameter domain; the finite scans in FINITE_Z_SCAN_001 have no certified continuous margins and pay no such route. A changed marked target FZ_zeta(Y(Bgoal)) still needs a full old-atlas and field-label comparison. No target already in original G/A0/A1/015/paid leaves is counted as progress.

The unique first unproved arrow remains: construct a finite path to a predeclared useful same-Q target with common whole-wall existence and strict source-pair/diagonal/normal/root margins. This new calculation instead supplies a concrete earlier local obstruction to the proposed W/Z mechanism. It proves no global physical nonextension, no q_K transport, no T_QN contradiction, and no general CB uniqueness.


# Complete dependency boundary

The two proof parts below are self-contained for the requested geometry. The original axis t and original ell0 are retained. Polynomial ODE local holomorphic existence/uniqueness, continuation on bounded compact trajectories, Gronwall, Cauchy coefficient estimates, Rouche and the scalar holomorphic implicit function theorem are used with their concrete hypotheses verified in the proof. No C147 or review_001 accepted mathematical claim is imported. The full original target input is provided for scope only; no physical theorem is submitted. Exact polynomial output verifies the indicated derivative identity only; quadrature is not a premise. The remaining theta/atlas discussion is conditional scope control and does not claim arrival.


# Exact arithmetic source

'use strict';
const fs=require('fs');
// Exact BigInt polynomial ring Z[x,w], no numerical zero tests.
const p=(...terms)=>new Map(terms),zero=()=>new Map(),c=n=>p(['0,0',BigInt(n)]),x=p(['1,0',1n]),w=p(['0,1',1n]);
function add(...ps){const q=zero();for(const a of ps)for(const[k,v]of a){const n=(q.get(k)||0n)+v;if(n)q.set(k,n);else q.delete(k);}return q;}
const sc=(p,n)=>new Map([...p].map(([k,v])=>[k,v*BigInt(n)]).filter(([,v])=>v));
function mul(a,b){let q=zero();for(const[k,v]of a)for(const[l,u]of b){const e=k.split(',').map(Number),f=l.split(',').map(Number),s=e.map((a,j)=>a+f[j]).join(',');q=add(q,p([s,v*u]));}return q;}
function pow(p,n){let a=c(1);for(let i=0;i<n;i++)a=mul(a,p);return a;}
function diff(p,j){const q=zero();for(const[k,v]of p){const e=k.split(',').map(Number);if(e[j]){const n=v*BigInt(e[j]);e[j]--;q.set(e.join(','),n);}}return q;}
const fp=t=>add(sc(pow(t,3),4),sc(t,2));
const px=fp(x),pw=fp(w),h=add(c(1),x),Zx=sc(mul(h,pw),-1),Zw=mul(h,px),chi=add(pow(px,2),pow(pw,2));
const lie=f=>add(mul(diff(f,0),Zx),mul(diff(f,1),Zw));
const on0=f=>new Map([...f].filter(([k])=>k.split(',')[1]==='0'));
const first=on0(lie(chi)),second=on0(lie(lie(chi))),expected=sc(mul(mul(pow(x,2),pow(h,2)),pow(px,2)),-48);
const residual=add(second,sc(expected,-1));if(first.size||residual.size)throw Error('exact normal derivative failed');
const out={evidence:'AUTHOR_RESEARCH_EXACT_ARITHMETIC_ONLY',ring:'Z[x,w]',checks:[{claim:'chi_zeta at w=0 equals zero',passed:first.size===0},{claim:'chi_zetazeta at w=0 equals -48*x^2*(1+x)^2*fp(x)^2',passed:residual.size===0}],scope:'Derivative identity only; flow domains, source graphs, convex hull and margins require the proof.'};
fs.writeFileSync('results/c148/logs/normal_four_source_check_001.json',JSON.stringify(out,null,2)+'\n');console.log(JSON.stringify(out,null,2));


# Actual exact arithmetic output

{
  "evidence": "AUTHOR_RESEARCH_EXACT_ARITHMETIC_ONLY",
  "ring": "Z[x,w]",
  "checks": [
    {
      "claim": "chi_zeta at w=0 equals zero",
      "passed": true
    },
    {
      "claim": "chi_zetazeta at w=0 equals -48*x^2*(1+x)^2*fp(x)^2",
      "passed": true
    }
  ],
  "scope": "Derivative identity only; flow domains, source graphs, convex hull and margins require the proof."
}
