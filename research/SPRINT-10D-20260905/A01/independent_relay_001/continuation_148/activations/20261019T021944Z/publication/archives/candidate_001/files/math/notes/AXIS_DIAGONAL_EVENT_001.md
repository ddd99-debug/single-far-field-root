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
