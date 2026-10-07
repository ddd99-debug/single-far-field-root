# C122 A1 — exact remaining finite matching structure, same object v001

This record gives A2 an explicit full system on the SAME corrugated torus. The system is not asserted solved. Radius/corrugation compensation has the local obstruction of 004–005; nonzero-pitch congruent screw matching is excluded by 001.

## Both actual complete responses and the global matching equations

For a>0,a<L, b real, let f_m^(a,b)(mu) denote the azimuthal Fourier coefficients of the ACTUAL full far field of D(a,b,0,0), with original p=exp(ikz). No density or illumination is freely selected. Since D and p are invariant under phi->phi+2pi/3, forward uniqueness gives only m in 3Z, with all their polar content retained.

For q_j=(a_j,b_j,z_j,tau_j), whole-field rigid covariance gives exact equality of both complete far fields precisely when

    exp(ik z1(1-mu)-im tau1) f_m^(a1,b1)(mu)
      =exp(ik z2(1-mu)-im tau2) f_m^(a2,b2)(mu),
    every m in 3Z and every -1<=mu<=1.                       (8)

All omitted m vanish by exact symmetry, not a numerical approximation. Equation (8) is equivalent to R=0 on fixed Sigma. It does NOT estimate R from a far-field norm. For equal (a,b) the nonzero-pitch obstruction of 001 applies. For distinct (a,b), the spectra f_m^(a,b) are different actual responses and cannot be held fixed during retuning.

## An explicit full-wall response representation

For each (a,b) separately use X(chi,phi) of 004 and its actual normal/area. Let Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|), eta>0 fixed, and

    s(x)=int_boundary [partial_nu_y Phi_k(x,y)-i eta Phi_k(x,y)] mu(y) dS_y,
    (1/2 I+K-i eta S) mu=-exp(ik[b cos(3phi)+a sin chi]).    (9)

K is the principal-value double layer trace, S the single layer, with material-outward normal and the exterior double-layer jump +1/2. The exact distance kernel is

    |X-X'|^2=rho^2+rho'^2-2rho rho' cos(phi-phi')
       +[b cos(3phi)-b cos(3phi')+a sin chi-a sin chi']^2,
    rho=L+a cos chi, rho'=L+a cos chi'.

The combined operator has an actual inverse at every fixed smooth geometry and k>0: it is identity/2 plus a compact operator on a smooth-boundary trace scale, hence Fredholm index zero. If its exterior field has zero boundary value, outgoing uniqueness makes that field zero. Its interior trace is -mu by the double-layer jump, and its interior normal derivative is -i eta mu by the single-layer normal jump. Thus the interior field obeys partial_nu v-i eta v=0. The imaginary part of its Green identity forces its boundary trace to vanish. Its Cauchy data then vanish, so weak zero extension and analyticity give v=0 and mu=0. This proves injectivity and the fixed-geometry inverse. This proof relies on the stated layer jump identities; they can also be established directly by isolating the local Laplace singularity in Phi_k, whose smoother remainder does not change a jump. This representation is secondary; the PDE/variational formulation of 005 already supplies the actual response without layer identities.

The far field used in (8) is exactly

    f(hat x)=(1/4pi) int_boundary [-ik hat x.nu_y-i eta]
                         exp(-ik hat x.y) mu(y) dS_y.      (10)

mu is a solved mathematical representation of the same physical whole-wall response, not a free complex physical load. Neither mu nor f has been numerically evaluated. Existence of this forward inverse is not the missing real-shape inverse.

The boundary forcing in (9) has the COMPLETE Fourier expansion

    exp(ik[b cos(3phi)+a sin chi])
       =sum_(n,j in Z) J_n(ka) i^j J_j(kb) exp(in chi+i3j phi).

This follows directly by expanding the exponentials and grouping Fourier coefficients, with the usual entire Bessel power series. Every meridian mode n and azimuthal multiple 3j occurs in the system. It cannot be reduced to a few low rows. For n>=0, |J_n(t)| <= (|t|/2)^n exp(t^2/4)/n!; this is a bound on the INCIDENT coefficients only, not a bound on the resulting density or response inverse.

## Exact strictly nested subfamily and the complete annular PDE

For equal b,z0,tau and 0<a1<a2<L the materials are strictly nested with no shared wall. Their comparison shell is exactly a toroidal annulus. Write

    rho=L+r cos chi, z=b cos(3phi)+r sin chi, a1<r<a2,
    c(phi)=b cos(3phi), Z=sin chi partial_r+(cos chi/r)partial_chi.

The actual cylindrical derivatives satisfy

    partial_z=Z,
    partial_rho=cos chi partial_r-(sin chi/r)partial_chi,
    partial_phi|_(rho,z)=partial_phi-c'(phi) Z.

Thus the exact Helmholtz equation on this shell is

    [partial_r^2+r^-1 partial_r+r^-2 partial_chi^2
      +rho^-1(cos chi partial_r-(sin chi/r)partial_chi)
      +rho^-2(partial_phi-c' Z)^2+k^2] U=0.                (11)

The square includes -c''Z, -2c'Z partial_phi, and (c')^2 Z^2. Omitting those terms would change the geometry. The true p in these coordinates is exp(ik[c(phi)+r sin chi]); it solves (11).

At a zero torus r=a, tangential derivatives vanish. With N=sqrt(1+c'^2 sin^2 chi/rho^2), its actual outward normal derivative equals

    partial_nu U=N partial_r U,
    dS=a rho N dchi dphi.                               (12)

If the two actual far fields match, equality holds on the ENTIRE outer torus exterior because of strict nesting. The inner-obstacle field restricts to the shell with zero values on both r=a1 and r=a2, and its full derivative at r=a2 must equal the ACTUAL outer-obstacle derivative N partial_r U_outer, not an arbitrary member of the shell conormal range. Conversely those actual values/normal data plus the unchanged outgoing exterior data permit physical gluing. A shell resonance alone does not supply this match, and multiplicities may not be assumed simple.

## Explicit full angular coupling and honest tail ownership

For r<L set Delta=L^2-r^2 and q_r=r/(L+sqrt(Delta)). The exact coefficients are

    (L+r cos chi)^-1=sum_(n in Z) [(-q_r)^|n|/sqrt(Delta)] exp(in chi),
    (L+r cos chi)^-2=sum_(n in Z)
           [(L+|n|sqrt(Delta))(-q_r)^|n|/Delta^(3/2)] exp(in chi).  (13)

The second follows by differentiating the first in L. These series converge absolutely and uniformly on a compact annulus with a2<L. Coefficient tails beyond |n|>N are bounded respectively by

    2 q_r^(N+1)/(sqrt(Delta)(1-q_r)),
    2 q_r^(N+1)/Delta^(3/2) *
       [L/(1-q_r)+sqrt(Delta){(N+1)/(1-q_r)+q_r/(1-q_r)^2}].

c',c'' mix azimuthal modes by +/-3; (c')^2 also by +/-6. Their repeated coupling propagates through ALL m in 3Z. Equation (13) couples ALL meridian modes. These are exact metric coefficient tails, not a claimed solution-tail estimate, inverse estimate or convergence certificate. No truncation was made anywhere in (8)–(13).

## First remaining failure

The explicit whole-wall equation (9), complete matching conditions (8), and annular PDE (11) still do not produce a finite non-diagonal solution or a uniform exclusion for arbitrary separated radii/corrugations. The unproved arrow is actual simultaneous satisfaction of (8), equivalently the full physical shell Cauchy matching where nesting is used, for some distinct parameter values outside 005's local neighborhood. It is not enough to find a shell eigenvalue or free conormal vector.

This is the SAME object for a fresh A2. A2 should first reconstruct the exact finite correlation and signed normal rank, then attack whether the explicit coefficient coupling plus specified p gives a useful global response constraint. There is no mandate to repeat C095, continue a generic homotopy, impose an artificial source ball, make floating scattering calls, or spend the entire next role rechecking the easy rigid obstruction.
