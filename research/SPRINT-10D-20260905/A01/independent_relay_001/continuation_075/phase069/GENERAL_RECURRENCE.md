# All rational angles: complete normal-jet compatibility — AUTHOR_RESEARCH

Let alpha=p*pi/q in (0,pi), gcd(p,q)=1, be the ACTUAL common-fluid sector angle. If theta is the angle between outward normals, alpha=pi-theta. Choose e2=n1 and e1=(n2+cos(alpha)n1)/sin(alpha). These are orthonormal, and n2=sin(alpha)e1-cos(alpha)e2. The common-fluid sector is 0<phi<alpha. Along arclength s use t'=kappa1 e1+kappa2 e2, e1'=-kappa1 t+tau e2, e2'=-kappa2 t-tau e1. Put a=1-kappa1 X-kappa2 Y, J=-Y dX+X dY, D=ds-tau J. The exact Laplacian is Delta_perp-(kappa dot grad)/a+a^-1 D(a^-1 D).

Set v1=(1,0), w1=(0,1), v2=(cos alpha,sin alpha), w2=(-sin alpha,cos alpha). The ACTUAL wall graphs at fixed s are r vi+fi(s,r)wi, fi=sum_(ell>=2) f_i,ell(s) r^ell at the level of jets. No convergence is assumed. Write the common actual field jet sum P_j, P_j homogeneous of transverse degree j.

Given all lower P_l, define

 F_(j-2)=[degree j-2] { (kappa dot grad)/a - a^-1 D(a^-1D)-k^2 } sum_(l<j) P_l,
 b_ij=-[r^j] sum_(l<j) P_l(s,r vi+fi(s,r)wi).

Every coefficient here is a FINITE sum. Thus every intermediate degree, curvature derivative, twist derivative, graph coefficient and tangential derivative is retained. F uses only P_l with l<j; b uses graph coefficients through j-n+1 if n is the first nonzero transverse degree.

Define a particular polynomial R_j F by writing F=sum_(l=0)^(j-2) f_l X^(j-2-l)Y^l, setting c0=c1=0 and

 c_(l+2)=[f_l-(j-l)(j-l-1)c_l]/[(l+2)(l+1)], l=0,...,j-2.

Then R_j F=sum c_l X^(j-l)Y^l and Delta_perp R_j F=F. All solutions are R_jF+c Re(X+iY)^j+d Im(X+iY)^j. Take c=b_1j (R_jF(v1)=0). If q does not divide j, the unique d is

 d=[b_2j-R_jF(v2)-c cos(j alpha)]/sin(j alpha).

If q divides j, the EXACT solvability condition is

 b_2j-R_jF(v2)-b_1j cos(j alpha)=0,                       (R_j)

and d is a new free smooth complex coefficient at THIS degree. It may be constrained by later resonances. There is one such condition at every multiple of q; intervening coefficients are uniquely determined. P0=P1=0. The first nonidentically zero degree is n divisible by q, with P_n=A Im(X+iY)^n. A finite n exists by physical finite boundary order.

This is also an exact algorithm over C[[s-s0]] at a fixed point, allowing lower smooth coefficients to be flat but not identically zero. A compatible full sequence of periodic coefficient functions is exactly a formal normal jet satisfying every PDE and whole-wall Taylor identity. It does NOT imply any convergent solution or outgoing physical field.

At the first subsequent resonance j=n+q there are no intermediate free coefficients. Its expression is a real linear differential operator in A of order at most 2 floor(q/2). The dependence on the TOP graph coefficients is explicit:

 Rcondition = L_lower[A]+n cos(n alpha) [(-1)^p f_1,q+1-f_2,q+1] A.

L_lower uses only the curvature/twist and wall coefficients of orders2,...,q and their finitely many tangential derivatives. Proof of the top term: grad H_n dot wi at vi equals n cos(n phi_i), so the new wall graph contributes -n A f_i,q+1 cos(n phi_i) to b_ij; F and previous coefficients do not use these top graph coefficients. Each two s derivatives cost at least two transverse degrees in the recursion, proving the differential-order bound. On a closed curve all coefficient functions must be smooth and periodic, including through every twist zero. No division by tau occurs anywhere in this algorithm.
