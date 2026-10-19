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
