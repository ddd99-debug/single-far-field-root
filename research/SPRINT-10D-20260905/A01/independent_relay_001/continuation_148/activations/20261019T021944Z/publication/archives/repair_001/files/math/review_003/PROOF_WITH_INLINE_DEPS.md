# C148 review_003: focused dependency repair

AUTHOR_RESEARCH. C148 remains CHECKPOINT. Review_002 was rejected; its bytes and rejection remain intact.

# R0. Complete common definitions and notation boundary

This is a focused repair of the two dependency gaps in review_002. It does not use a verdict from review_001 or review_002 as a mathematical premise.

Let f(z)=z^4+z^2, P(y)=sum_j f(y_j)-1, Gamma={P=0} in real three-space and Q={P=0} in complex three-space. All squares of complex vectors are bilinear. The original transverse direction is t=(0,t2,t3), t2^2+t3^2=1. This packet's geometry assumes the original direction is a coordinate direction, t2*t3=0; it does not choose a replacement direction. In the orthonormal computational coordinates
(x,v,w)=(y1,t2*y2+t3*y3,-t3*y2+t2*y3),
the polynomial remains f(x)+f(v)+f(w)-1.

Write a=sqrt((sqrt(5)-1)/2), so f(a)=1. On the real Gamma, max|w|=a: every f of a real coordinate is nonnegative, and equality is attained at (0,0,+/-a). Retain the original ell0=ell(A_sup), ell(y)=w, |ell0|<a, and define
psi0=a^2/(a^2-ell0^2), psi(w)=psi0*(1-w^2/a^2),
V=(-f'(v),f'(x),0), W=psi(w)V,
Z=(1+x)*(-f'(w),0,f'(x)), F_(tau,zeta)=FZ_zeta o FW_tau.
The real flows are complete on the compact real Gamma, because the fields are real and tangent to it. Their complex flows always mean the compatible continuation from those real flows. No root or flow sheet is reset.

In the centered original-data section below, A_sup=(r,alpha,beta) is the support point, and B is the marked-curve parameter. In the retained diagonal calculation, A,B denote the positive real and imaginary amplitudes of x=A-iB at that event; they are NOT A_sup or the marked-curve parameter. The threshold B_d below is a marked-curve parameter, distinct from the diagonal amplitude B. These conventions separate the existing symbols without changing any formula.

# R1. Self-contained central pair, its first time and the sa integral

Define c=2^(-1/4) and, for 0<=u<=c,

xc(u)=sqrt((sqrt(5+4u^2-4u^4)-1)/2),
P1(xc(u))=4xc(u)^3+2xc(u),
s(u)=integral_0^u [P1(xc(q))]^(-1)dq,
sa=s(c).

All displayed roots are positive real roots. Because c<1, the inner radicand is at least 5 on this interval, xc>=a>0 and P1(xc)>0. Hence s is finite, continuously differentiable and strictly increasing, with s(0)=0. The root equation is
f(xc(u))+u^4-u^2=1.
Differentiating it with respect to the V imaginary time s gives the ODE
dx/ds=2u-4u^3, du/ds=4x^3+2x.
It starts at (x,u)=(a,0). Thus the actual central W trajectories from the distinct real sources +/-(a,0,0) are

FW_(i*h)(+/-(a,0,0))=+/-(xc(u),i*u,0), s(u)=psi0*h.

The field W is odd, so both signs are on the same continued flow branch. Their chord square is 4(xc(u)^2-u^2). Since
f(xc(u))-f(u)=1-2u^4
and f is strictly increasing on nonnegative reals, that square is strictly positive for 0<=u<c and first vanishes at u=c, where xc(c)=c. The first zero for this specified pair is therefore at imaginary W height ha=sa/psi0. The two images there are distinct; their difference is 2(c,ic,0). Differentiation gives dq/ds=-32*x*u*(x^2+u^2), which equals -32 at u=c, so the event is simple. No claim about earliest incidence among all sources is made.

To derive the integral used in the time ordering, set z=u/x on this same trajectory. For 0<=u<=c, z runs from 0 to 1. Substituting u=zx in the root equation gives
(1+z^4)x^4+(1-z^2)x^2=1.
The ODE then yields
dz/ds=4x^2*(1+z^4)+2*(1-z^2)
     =2*sqrt((1-z^2)^2+4*(1+z^4))>0,
where the positive square root is fixed by the positive x^2 solution. Consequently

sa=(1/2)*integral_0^1 [5-2z^2+5z^4]^(-1/2) dz.

The denominator is positive (its square is at least 24/5) and its square is at most 8 on [0,1]; the upper bound follows by convexity of 5-2q+5q^2 for 0<=q=z^2<=1 and its endpoint values 5 and 8. Therefore
sa>=1/(2sqrt(8))=1/(4sqrt(2)).
Together with the separately retained proof sd<31/200 and the exact inequality 31/200<1/(4sqrt(2)), this proves sd<sa and identifies what both times measure. No unavailable notation or accepted prior verdict is needed.

# R2. Actual centered 017 data, root interval and the unique Bd

## R2.1. Source definitions and their limited use

The original support construction takes
r=max{|v_j|:v in closure(D), j=1,2,3}>0,
and an attaining point, after an original signed coordinate permutation preserving P,
A_sup=(r,alpha,beta), r>=alpha>=beta>=0.
Because closure(D) is strictly inside K, P(A_sup)<0. The original support normal is e1. The original 009 rule chooses (t2,t3)=(0,1) when beta=0. No new direction is chosen here.

The original fixed-terminal 017 curve satisfies
S(B)=1-f(alpha+i*B*t2)-f(beta+i*B*t3),
x(B)^4+x(B)^2=S(B),
Y(B)=(x(B),alpha+i*B*t2,beta+i*B*t3),
x(b)=r+b, b=B_*>0,
Y*=A_sup+b*e1+i*b*t.
Its original full endpoint ball is G=B_C3(Y*,Rg), with the ORIGINAL fixed witness 0<Rg<b. The comparison below neither proves nor consumes the physical full-germ assertion on G; it only keeps this already specified radius unchanged. These are quantified data, not invented numerical values.

In this repair the centered subcase means exactly alpha=beta=0. Then f(r)<1, so 0<r<a; the original t is e3, ell(y)=-y2, ell0=ell(A_sup)=0, and psi0=1. The computational coordinates are (x,v,w)=(y1,y3,-y2).

## R2.2. Positive root, original endpoint and its range

Here S(B)=1+B^2-B^4 and the positive root continued from x(0)=a is exactly x(B)=xc(B) from R1. Its entire positive interval is
0<=B<Bz, Bz=sqrt((1+sqrt(5))/2).
Indeed S(B)>0 on this interval and S(Bz)=0. The nested radicands have no zero or cut there, xc(B)>0 and
P1(Y(B))=partial_1 P(Y(B))=4xc(B)^3+2xc(B)>0.
At B=Bz, xc=0 and P1=0. This packet asserts no continuation with nonzero P1 THROUGH that endpoint on the same positive real branch. In particular c<Bz.

The centered original support-contact equation is
H(B)=f(r+B)-(1+B^2-B^4)
    =f(r)-1+(4r^3+2r)B+6r^2*B^2+4r*B^3+2B^4.
It has H(0)<0 and strictly positive derivative on [0,infinity). Since xc(c)=c,
H(c)=f(r+c)-f(c)>0.
It follows that H has exactly one positive root b, and 0<b<c. At this root f(r+b)=f(xc(b)); both arguments are positive, so xc(b)=r+b. Thus this b is precisely the original first centered support contact, not an independently chosen root. The original endpoint is
Y*=(r+b,0,i*b)=Y(b).

## R2.3. Actual theta and the range giving Bd

For the centered original curve Y(B)=(xc(B),0,i*B), define the original marked time
theta(B)=integral_0^B i/[P1(Y(u))]du.
On every compact subinterval of [0,Bz), positivity above proves
theta(B)=i*s(B), s(0)=0, s'(B)=1/P1(xc(B))>0.
The s here is exactly R1's s on [0,c]; hence s(c)=sa. Moreover w=ell0=0 on this curve and psi0=1. Differentiating Y with respect to theta verifies the W ODE: the v component has derivative P1, and the x component is -f'(iB), by differentiating P(Y(B))=0. It follows by uniqueness that FW_theta(B)(Y(0))=Y(B) as the actual marked-point continuation. This equality does NOT assert a common whole-wall flow.

The already proved sd>0, sd<31/200<sa=s(c), continuity and strict monotonicity give exactly one
B_d in (0,c) such that s(B_d)=sd.
This establishes existence, uniqueness, positivity of the integrand, and the required endpoint range without a numerical quadrature. In particular B_d<Bz.

## R2.4. Original Rg, Bgoal and precise comparisons

Keep the original b,Rg,Y*. Define Bgoal=b+2Rg as the expression requested for the centered geometric calibration. Earlier C147 conclusions about the frozen far target expressly assumed C=alpha*t2^3+beta*t3^3!=0. Here C=0. We do NOT extend those far-target or field assertions to this centered subcase. No assertion that this target is useful, outside the old atlas, or actually reached is included.

If Bgoal<Bz, the entire positive marked root and theta are defined on [0,Bgoal]. Since theta is purely imaginary and strictly increasing, it reaches the diagonal/normal height sd exactly when B reaches B_d. Thus this necessary obstruction is encountered iff Bgoal>=B_d, at B=B_d, unless another whole-wall event stops the proposed route earlier. If Bgoal<B_d, only this particular necessary test is passed.

If Bgoal>=Bz, the whole interval to that target is NOT asserted to have a nondegenerate positive root. Nevertheless its initial interval contains B_d<Bz, so any attempt to follow this same centered positive-real-B segment to that Bgoal already encounters the specified whole-wall barrier at B_d before the later positive-root failure at Bz. This is an obstruction to the proposed initial segment, not an evaluation of theta beyond Bz.

Because 0<b<c<Bz, Y* is strictly before this specified diagonal event exactly when b<B_d; equality places it at the event, and b>B_d places it after it along the marked curve. Separately b<c proves that Y* precedes the later CENTRAL PAIR event. These statements compare different events and do not identify the globally first whole-wall failure.

For noncentered coordinate t only the abstract necessary height test is retained: on any already defined continuous compatible marked W path beginning at tau=0, crossing Im tau=+/-hd triggers the specified barrier. No noncentered formula, original-root existence claim, general-t result, or original-target range assertion is added by this focused repair.


# D. Complete retained earlier diagonal-event proof

# A strictly earlier axis W tangent and area event

AUTHOR_RESEARCH, retained diagonal calculation in review_003. Review_002 was rejected for two missing dependencies; R0–R2 above supply those dependencies. No previous verdict is a proof premise.

## Precise statement

Use the complete original coordinate-direction definitions in R0 and the explicitly defined sa and central-pair height in R1. Set d0=sqrt((sqrt(3)-1)/2); Xd=(d0,d0,0) is an actual real source in the (x,v,w) computational coordinates. Let qd be the unique root in (5,49/9) of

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
By the derived integral and central-pair identification in R1, 5-2z^2+5z^4<=8 on [0,1] gives sa>=1/(2sqrt(8))=1/(4sqrt(2)). Squaring gives 31/200<1/(4sqrt(2)).

For a common compatible W path, relabel the source by the complete real flow FW_{-Re tau}(Xd) and use its real tangent W at that real source. The autonomous flow law transports it to W of the displayed pure imaginary orbit. Therefore a first crossing of Im tau=hd hits a null real-source tangent. Conjugation gives -hd. This argument is along the compatible branch and does not reset roots or choose a new sheet.

## Actual 017 comparison — complete definitions in R2

Use exactly R2.1–R2.4, including the original r,alpha,beta,t,ell0,b,Rg,Y*, the positive-root endpoint Bz, and the unique B_d. If Bgoal<Bz, the entire centered theta is defined and the barrier is encountered iff Bgoal>=B_d. If Bgoal>=Bz, only the initial segment through B_d<Bz is used; no theta beyond Bz is claimed. Y* precedes this specified diagonal barrier iff b<B_d. The centered b<c comparison concerns the later central pair. The old C!=0 far-target/field assertions are not inherited. Noncentered coordinate cases retain only the abstract compatible-path precheck, and non-axis t is excluded.

## Scope and reproducibility

node results/c148/code/axis_diagonal_event.cjs gives unvalidated diagnostic values rd~0.38833985, sd~0.13217511, sa~0.21796830. The exact cubic, root isolation, integral formulas and rational bounds above carry the assertion, not those decimals. No certificate for the remaining continuous full-wall infimum or any finite Z bypass is supplied here.


# N. Complete retained four-source nonlinear geometry

# Earlier normal event: four real sources obstruct every small complex Z perturbation

AUTHOR_RESEARCH, focused review_003 repair. Neither review_001 acceptance nor the rejected review_002 submission is a mathematical premise. It is a local failure certificate for the prescribed geometric mechanism, not physical uniqueness or global impossibility of a finite composite bypass.

## Exact signature

Assume the ORIGINAL t is a coordinate direction. In the computational coordinates (x,v,w) the original quartic is P=f(x)+f(v)+f(w)-1, f(z)=z^4+z^2. Let a^2=(sqrt(5)-1)/2, |ell0|<a, psi0=a^2/(a^2-ell0^2),
W=psi0*(1-w^2/a^2)*(-f'(v),f'(x),0),
Z=(1+x)*(-f'(w),0,f'(x)), F=FZ_zeta o FW_tau.

Use d0,rd,sd,hd=sd/psi0 and A,B from the complete diagonal proof immediately above (with all common definitions in R0–R2):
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

R2 supplies the original centered data and the complete comparison. For any coordinate-direction compatible W parameter path starting at zero, a crossing of Im tau=+/-hd is a necessary obstruction. For the centered original data, theta(B)=i*s(B) on [0,Bz), B_d is the unique point in (0,c) with s(B_d)=sd, and all Bgoal/Y* comparisons have exactly the root-interval qualifications of R2.4. The old C!=0 far-target acceptance is not assigned to C=0.

General non-axis t and finite Z excursions outside the explicit local product remain unclassified. Finite scans do not have certified continuous margins and are neither positive nor negative certificates. A changed marked target FZ_zeta(Y(Bgoal)) still needs complete old-atlas and field-label comparison. No old-domain target is counted as new progress.

The unique first unproved arrow remains a finite path to a predeclared useful same-Q target with common whole-wall existence and strict source-pair/diagonal/normal/area/root margins. This repaired local geometry supplies no physical qK transport, full environment germ, T_QN contradiction, or general CB uniqueness.


# Complete dependency boundary, review_003

R0 fixes all fields and coordinate notation. R1 derives the central trajectories and sa integral from the quartic. R2 supplies the original centered definitions, proves the positive-root interval, b in (0,c), theta=i*s, s(c)=sa>sd, the unique B_d, and the correctly qualified Bgoal/Y* comparisons. The complete retained diagonal and four-source proofs follow; every nonlinear four-source section 1–5 is unchanged.

Elementary polynomial-ODE existence, uniqueness, analytic dependence and continuation on compact bounded trajectories; Gronwall; Cauchy coefficient estimates; Rouche; the holomorphic implicit theorem; and real compactness/convexity are used with concrete hypotheses verified in the proof. No review_001 or review_002 verdict is a proof premise. The raw exact derivative script and its actual output are inline. Unvalidated quadrature and finite scans are excluded as premises.

Historical 009,017 and R14 are supplied byte-for-byte only for original-definition provenance, with consumed definition excerpts inline. No historical physical germ or far-target theorem is imported. The centered Bgoal expression is an explicitly scoped calibration using unchanged b,Rg, not an extension of C!=0 target acceptance. The complete original target is supplied for scope; its physical reachability arrow stays OPEN.


# Inline original-definition provenance

# Definition provenance, no imported verdict

All mathematical definitions and required consequences are given and proved in R0–R2. The following exact source excerpts identify the unchanged original data; no physical theorem in those historical files is used as a black box.

Source: data/c148.refs/C147_inherited/C146_review004_full_dependencies/DERIVATION_009_ACTUAL_SUPPORT_Q_APPROACH.md
SHA256: 439d7e9cb8e694f2f6f67971fe498f1fd3c217aa9e5342560435f01810460a26

Keep the fixed P, K, kappa, original unit plane and hypothetical equal-data
pair of the TASK. Let r=max{|v_j|: v in closure(D), j=1,2,3}. Then r>0.
Choose an attaining point A and a signed coordinate permutation so that

    A=(r,alpha,beta),     r>=alpha>=beta>=0,
    closure(D) subset {v_1<=r}.

This coordinate change preserves P exactly. The incident direction and
both full phases are transformed covariantly; they are not replaced.
Smoothness gives nu_D(A)=e1. Other points can attain v_1=r; no uniqueness
of the support point, strict convexity, or curvature condition is assumed.



Source: data/c148.refs/C147_inherited/C146_review004_full_dependencies/DERIVATION_009_ACTUAL_SUPPORT_Q_APPROACH.md
SHA256: 439d7e9cb8e694f2f6f67971fe498f1fd3c217aa9e5342560435f01810460a26

If beta=0, take t=(0,1) in the (2,3) plane and let B increase from0 to
infinity. If alpha=beta>0, take t=(1,-1)/sqrt(2) and again increase B.
In both cases Im P(x,alpha+i B t2,beta+i B t3)=0 identically for real x.



Source: data/c148.refs/C147_inherited/C146_inherited/C145_017.md
SHA256: 6855640c5fc7e67af61a636238af12672046bcf4cb4fd3bfef12cf969bfe686b

Take the actual support endpoint of009, A=(r,alpha,beta), terminal real
t=(t2,t3), t2^2+t3^2=1, and B_*>0. Keep THIS t fixed. Define

    S(B)=1-[(alpha+iBt2)^4+(alpha+iBt2)^2]
           -[(beta+iBt3)^4+(beta+iBt3)^2],
    x(B)^4+x(B)^2=S(B),
    Y(B)=(x(B),alpha+iBt2,beta+iBt3).                 (N1)

The starting root is x(B_*)=r+B_*>0. The complex implicit theorem
gives its unique local branch, and P(Y(B))=0 identically. This path
starts in the paid endpoint ball and uses the original full Q-zero
germs of review002. It is not a proposed forward ray in the old past
cone, which was already excluded by the coordinator's cone tests.



Source: data/c148.refs/R14_STATEMENT_PACKET_002.md
SHA256: d61fa3eee2242c57c2de58802eb2e8916e377f9a0a695946190462395c2261e2

Preserve the actual A=(r,alpha,beta), support frame nu,t,l, b=B_*>0,
Y_*=A+b nu+i b t, and ORIGINAL G=B(Y_*,R), R=R_g<b. Keep the full
A0 principal-source domain, ORIGINAL F and d1 defining A1, all015 pieces,
actual leaf charts and their individual zero-component labels. These
complete domains are supplied premises, not newly minimized witnesses.


Source: data/c148.refs/R14_STATEMENT_PACKET_002.md
SHA256: d61fa3eee2242c57c2de58802eb2e8916e377f9a0a695946190462395c2261e2

For C!=0 the finite paid cap misses the frozen Y_dagger at B=b+2R:
its radius about Y_* is <1.3R while that defined target's distance is
>=2R. For C!=0 its
real core has Im P=-4C(b+tau)((b+tau)^2-b^2)!=0, so its environmental
corner is not on Q. The quantitative thin-tube and exact017 membership
tests in15 are also claimed with their stated conditional scope.





# Exact derivative source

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


# Actual exact output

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


# Repair map

Review_002 actual verdict: wrong; no critical mathematical errors; two explicit dependency gaps. No part of that verdict is promoted to acceptance.

| Native gap | Exact new proof sections | Payment |
|---|---|---|
| G1: undefined sa and unavailable central-pair dependency | PROOF.md R0; R1 (line 21) | Positive central trajectory, first central pair collision, derived sa integral and lower bound. |
| G2: missing centered original 017 data/range | PROOF.md R2.1–R2.4 (line 55) | Original definitions, ell0/psi0, positive root interval, endpoint b, theta, range, unique Bd and correctly qualified comparisons. |

No core four-source calculation is dropped or altered. The centered Bgoal expression is retained as the requested geometric calibration using unchanged original b,Rg, not as inherited C!=0 target acceptance. No comparison beyond the actual positive-root interval is asserted. Noncentered cases keep only the abstract compatible-path precheck. No new research family or physical theorem is submitted.
