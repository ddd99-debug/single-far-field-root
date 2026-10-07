# A003 — exact complete outgoing field with four cap jets and a vortex ring

AUTHOR_RESEARCH, finite-constraint construction only. This is neither a matched material pair nor a finite angular/source approximation. The density and resulting field are defined by exact integrals. The role has not submitted this auxiliary lemma for independent acceptance.

## Statement and dependencies

Use A001 with L=1. Fix four distinct real pole coordinates

    c1=2, c2=4, c3=-5/2, c4=-5,

and the candidate interior vortex location (rho_v,z_v)=(3,0). These are field-design coordinates, not an assertion that walls exist. For any finite N>=1, choose a nonzero complex axial derivative eta_j at each pole and a real finite cap jet

    g_j(s)=c_j+sum_{n=1}^N gamma_(j,n) s^n,

with gamma_(j,1)<0 at the north poles and >0 at the south poles if desired. No reflection relation is required between them. Then there is h_N in C-infinity([-1,1];C), hence L2, whose COMPLETE original-plane-plus-outgoing field satisfies

    U_N(sqrt(s),g_j(s))=O(s^(N+1)),
    partial_z U_N(0,c_j)=eta_j,

and at the ring point

    U_N(3,0)=0, partial_rho U_N(3,0)=1,
                           partial_z U_N(3,0)=i.                (V)

The zero in (V) is a transverse complex zero. By real analytic implicit function theory, in a neighborhood its entire real zero set is precisely the rotation circle rho=3,z=0, and the phase on a small transverse linking circle has winding +1 in the (rho,z) orientation. This vortex lies in the genuine source-free domain. It is NOT yet certified to lie between physical zero walls.

Dependencies: A002's convergent axis series, elementary linear independence of analytic kernels, finite-dimensional Gram inversion, and the local real implicit function theorem. No external result beyond these elementary facts is imported; no spectral q_B is assigned.

## 1. Triangular cap equations without an assumed root

For a pole c prescribe f(c)=0,f'(c)=eta!=0. At order s^n in A002(J) after z=g(s), the highest derivative f^(2n)(c) occurs ONLY in the n-th summand with coefficient

    (-1)^n/[4^n(n!)^2] != 0.

Every other occurrence has derivative order <=2n-1. Thus choose the odd derivatives f^(3),f^(5),... freely and recursively solve for each even derivative so that all coefficients through s^N vanish. This is an exact finite linear triangular prescription for the axial jet of f, once the real g coefficients are fixed. In particular it does not require an already known wall or inverse. The eta!=0 ensures that the complex implicit cap has exactly the prescribed real Taylor coefficients through order N; higher coefficients are unconstrained.

For n=1 the prescription is f''=4 gamma1 eta. For n=2, with alpha=gamma1,beta=gamma2, it is

    f''''=-64 eta beta-32 f'' alpha^2
                            +16(f'''+eta)alpha-2f''.

## 2. The actual density interpolation is onto at every finite order

Subtract the KNOWN derivatives of p=exp(iz). Each requested axial derivative is a complex linear functional of h with kernel

    partial_c^q [exp(i(c-t))/(c-t)]       if c>1,
    partial_c^q [exp(i(t-c))/(t-c)]       if c<-1.

The ring constraints likewise use K_v(t),partial_rho K_v(t),partial_z K_v(t), where

    K_v(t)=exp(i sqrt(9+t^2))/sqrt(9+t^2).

All these kernels are smooth on [-1,1]. They are linearly independent over C:

* Near a real pole t=c_j, its highest axial derivative has a pole of order q+1 with nonzero leading coefficient. Lower derivatives at that pole have lower pole order. All kernels at other real poles and the ring kernels are analytic there. Descending the pole order eliminates every coefficient at each of the four distinct c_j.
* Alternatively eliminate ring terms first on the analytic continuation surface. Their only distinct branch points are t=3i,-3i. Let a K_v+b partial_rho K_v+c partial_z K_v be a putative analytic combination. Since K_v=R^-1+i+O(R), its derivatives have leading terms -rho R^-3 and -(z-t)R^-3. At t=3i the R^-3 coefficient forces b-i c=0; at t=-3i it forces b+i c=0. Hence b=c=0. The remaining a R^-1 singularity forces a=0.

These local tests apply to an identity initially holding almost everywhere on [-1,1] by analytic continuation from a neighborhood of that interval. Real-pole continuations can avoid the off-axis branch points. No claim that a physical field extends through material is made; only these explicit kernel functions are analytically continued in their source parameter t for a linear-independence proof.

List the finite kernels as K_i and the prescribed scattered-data vector as b_i. Define the ACTUAL integral Gram matrix

    G_ij=int_{-1}^1 K_i(t) conjugate(K_j(t)) dt.

Independence makes G Hermitian positive definite. Put

    a=G^-1 b,  h_N(t)=sum_j a_j conjugate(K_j(t)).              (D)

Then int K_i h_N=b_i exactly. Formula (D), not a numerical matrix or an arbitrary physical loading, defines the entire source density. Its squared L2 norm is b* G^-1 b. The density is generally nonreal with no parity restriction. It is a finite combination of smooth CONTINUOUS-source profiles, not a finite point-source field. Each profile produces its full infinite angular response under (A1).

The ring entries use the fixed incident p(3,0)=1,partial_rho p=0,partial_z p=i. Thus the actual scattered data in those rows are respectively -1,1,0. Both phases and the original unit plane are retained exactly.

## 3. The vortex is real and all tails are controlled for each N

At (3,0), the Jacobian of (Re U_N,Im U_N) with respect to (rho,z) is the identity by (V). Real analyticity and the inverse function theorem give an isolated zero in the meridian. Rotation gives the complete circular zero line and local winding +1. No small residual or plotted ring is involved.

The source support stays inside the unit segment. On any r>=r0>1, A002(T) bounds the full derivative-multipole remainder by the exact finite value H_N<=sqrt(2)||h_N||2. PDE, outgoing radiation and the entire far field hold on the complete domain R3 minus the segment. No angular order is set to zero. This is an exact full-field interpolation, although the wall conditions are ONLY finite jets.

## 4. First missing implication

There is no N-uniform bound on b*G_N^-1 b here, no solved all-order real-cap hierarchy, and no closed walls. As N grows, either the real cap coefficients must be chosen compatibly with a bounded density and analytic width, or the density norm/jet radius can deteriorate without limit. Finite onto-ness does not decide this. It cannot be promoted to (S), an actual q_B, a sound-soft state, or an original inverse-scattering counterexample.

The substantive information for construction choice is precise: complete outgoing fields in this infinite-source class can carry exact vortex rings concurrently with arbitrarily high FINITE four-pole reality jets. Neither the first curvature obstruction nor the simple zero-free-phase screen ends this structure. The remaining obstruction, if any, lies in the full hierarchy/global closure, not in those finite compatibility tests.

Reproducibility: form the stated explicit kernels, solve the exact positive integral Gram system (D), and use the triangular recurrence of section1. No numerical scattering, finite angular matching, scan or optimization is required or claimed.
