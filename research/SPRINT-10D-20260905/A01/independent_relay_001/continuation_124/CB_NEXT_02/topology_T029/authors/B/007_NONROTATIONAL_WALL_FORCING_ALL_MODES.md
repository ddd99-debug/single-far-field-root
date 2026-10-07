# 007. What actually replaces high-mode coercivity at a nonrotational wall

AUTHOR_RESEARCH. This is a bounded source-specific attack on the SAME complete torus field, conditional on a proposed exact nested pair. Its outcome is an exact compulsory all-mode boundary transfer and an identified missing source sign, not an exclusion of all nonsymmetric walls. No larger-radius positive seed is posited.

## 1. Actual physical hypothesis, auxiliary domain and source

Let A be A001's torus with axis a perpendicular to the ORIGINAL d; fix the same actual U_A=p+P_A[-p|boundary A]. Suppose a smooth CB material B strictly contains closure(A), its whole boundary Sigma lies in true G_A, and U_A vanishes on the WHOLE Sigma. Retain every connected component of Omega=B minus closure(A); the formulas below use their union. No connected-shell or spectral-simplicity premise is needed here.

Choose a finite R_c with closure(B) strictly inside the ball C={|x|<R_c}. This is a reference container for an exact variational calculation, NOT a sphere scattering seed or a replacement physical object. It has no independently selected incident field. D=C minus closure(A) is rotationally invariant about a and is connected. Put

(7.1) w=U_A in Omega, w=0 in D minus Omega.

Since U_A=0 on every boundary of Omega, w belongs to H^1_0(D). The zero extension is an auxiliary Sobolev function; it is not claimed to be the physical field outside B or inside A. U_A itself is only evaluated in true G_A.

Let nu point out of B and q=partial_nu U_A|Sigma. Exterior uniqueness gives the actual-source identity q=q_B[p]=partial_nu p-Lambda_B(p|Sigma). All possible normal zeros remain; no division by q is used. For every psi in H^1_0(D), integration by parts on all components of Omega gives

(7.2) integral_D (grad w.grad conjugate(psi)-k^2 w conjugate(psi)) dx
      = integral_Sigma q conjugate(psi) dS.

The boundary of A contributes zero because psi has zero trace there. All old and new walls are retained. The right side is the full physical normal source on the proposed second wall, not an adjustable measure.

## 2. Exact decoupling of the container, not of the nonsymmetric wall

Use cylindrical coordinates (rho,z,phi) about a. Let D_2 be the meridian domain, with the material meridian disk removed, and use measure rho d rho dz. Define

w_m(rho,z)=(1/(2pi)) integral_0^(2pi) w(rho,z,phi) exp(-im phi) d phi.

Mode regularity at rho=0 is the finite-energy regularity inherited from w, not an artificial boundary value. The angular Fourier projections preserve H^1_0(D) because BOTH boundaries of D are rotationally invariant. Test(7.2) against psi=chi(rho,z)exp(im phi). The full result is

(7.3) a_m(w_m,chi)=F_m(chi),

a_m(v,chi)=integral_D2 [grad v.grad conjugate(chi)+(m^2/rho^2-k^2)v conjugate(chi)]rho d rho dz,

(7.4) F_m(chi)=(1/(2pi)) integral_Sigma q_B[p](x) exp(-im phi(x)) conjugate(chi(rho(x),z(x))) dS(x).

The distributional interpretation remains valid where the cylindrical coordinates meet the axis, by the angular projection in Cartesian space. On toroidal graph candidates wholly away from the axis, it is directly the displayed surface integral. Every angular mode remains present, and(7.4) includes the true normal and actual area from B004 when that graph chart is lawful.

Because rho<=R_c in D, for |m|>k R_c,

(7.5) a_m(v,v)>=integral_D2 |grad v|^2 rho + (m^2/R_c^2-k^2) integral_D2 |v|^2 rho.

Thus the entire modal variational operator is coercive at those orders. But(7.3) has the generally NONZERO forcing F_m. Coercivity gives its exact response to F_m; it does not force w_m=0. For example, in the energy norm ||v||_a_m=sqrt(a_m(v,v)),

(7.6) ||w_m||_a_m <= ||F_m||_(a_m dual).

No claimed uniform bound on the actual q_B[p] or the moving-surface trace norm is hidden in(7.6). Those norms contain the geometry's gap, reach, strong derivatives and normal-source size.

## 3. The original transverse plane forces EVERY high-mode source distribution to be nonzero

Strict nesting and compactness give a full rotational collar of the entire first torus inside B. In this collar the zero extension equals U_A at all phi, so

(7.7) w_m=(U_A)_m=i^m v_m.

Every v_m is nonzero on any open meridian collar. Otherwise real elliptic unique continuation in the connected actual meridian exterior would make it zero everywhere. But for a fixed rho>0 and |z| tending to infinity, the actual outgoing scattering field gives

v_m(rho,z)=J_m(k rho)+O(1/|z|).

The Bessel incident coefficient J_m(k rho) is not identically zero as a function of rho, as its exact leading power at rho=0 shows. This uses the ORIGINAL transverse plane, not freely chosen angular incident fields. Consequently w_m is nonzero for every integer m, including every |m|>k R_c.

Combining this with(7.3)-(7.5) proves the following actual necessary conditions for a nonrotational exact second wall:

(7.8) F_m is nonzero as a distribution for EVERY |m|>k R_c,

(7.9) F_m(w_m)=a_m(w_m,w_m)>0 is REAL for EVERY |m|>k R_c.

The all-mode projected surface normal source must therefore support a compulsory infinite positive tail of coherent energy pairings. A chosen eigenfunction or a finite spectral block cannot provide this source by declaration.

## 4. Exact cancellation that must be paid by the low angular sector

The full physical w is zero on Sigma, so(7.2) with psi=w gives

(7.10) integral_D(|grad w|^2-k^2|w|^2)=0.

Parseval, with the full H^1 tail retained, gives

(7.11) sum_(m in Z) a_m(w_m,w_m)=0.

The series is absolutely convergent: both the sum of the nonnegative gradient/angular energies and the sum of L2 masses are finite. Since EVERY sufficiently high term is positive, at least one of the finitely many |m|<=k R_c terms must be negative. Thus a proposed nonsymmetric second wall must produce a genuinely source-correlated transfer: its projected physical flux gives positive energy in every forced high mode and enough negative energy in the finite noncoercive sector to balance the entire tail.

This is not a freely chosen low-mode loading. All w_m are projections of the SAME zero extension of U_A, and all F_m are projections of the SAME q_B[p] measure on the SAME actual Sigma.

## 5. Why the rotational predecessor does not close this attempt

For a rotational B, each w_m has zero trace on Sigma separately. Then F_m(w_m)=0, contradicting(7.9). This is the OLD nonaxial-incidence rotational-chamber exclusion; M supplied its exact phase059/Borges-Lai predecessor scope. It is not credited as a T029 novelty or enlarged protected class here.

For nonrotational B, only sum_m w_m exp(im phi) vanishes on Sigma. The individual projected traces need not vanish there. Equations(7.4),(7.8),(7.9) are precisely the boundary source terms that the attempted extension of the rotational proof would lose. The arbitrary-m coercive argument is therefore inhomogeneous and does not exclude B.

Neither the complete optical identity nor the demodulated scalar flux fixes the signs of the individual actual pairings in the noncoercive sector. No sign or lower bound for the required source transfer has been established for the torus. In particular an arbitrary matrix, invented q, finite Fourier approximation or abstract eigenvalue multiplicity cannot decide this actual physical question.

This is the concrete failure boundary of the bounded high-mode attack. The statement 'there is no proof of the required sign' is a missing-evidence finding, not a counterexample to that sign or a uniqueness theorem.

## 6. Dependencies, costs, reproduction and scope

Dependencies: the exact A001 physical Fourier coefficients, elementary cylindrical Fourier projection and H^1 Parseval, the printed weak Green identity, real unique continuation away from the axis, and the actual outgoing asymptotic. No old theorem is used as a premise beyond its cited scope comparison. The meridian argument is used only on open sets rho>0 with smooth coefficients; standard continuation reaches the connected meridian exterior without crossing the torus solid.

Reproduce by inserting the zero extension(7.1), testing with chi exp(im phi), keeping the actual surface term(7.4), and summing the exact energies. There is no floating computation, cutoff, assumed inverse, near-root or free source. The only inverse-type estimate(7.6) is the elementary coercive response to the actual nonzero functional, with its norm left unpaid and explicitly dependent on the actual geometry.

Scope: a full-source necessary condition and a failure analysis for a nested nonrotational competitor to this one actual torus. It is not a new CB exclusion, actual wall construction, quantitative phase bound or demonstrated matching-state increment. Non-nested competitors require a separate common-exterior analysis and are not silently included.

FIRST UNPROVED ARROW: derive from the actual torus field a sign or quantitatively controlled full-source estimate for the nonrotational transfer(7.4)-(7.11), strong enough to exclude or realize a complete second wall. Present exact identities do not pay that step.
