# Exact return test: why the atomic construction cannot become one plane

AUTHOR_RESEARCH. AUXILIARY MULTI-PLANE ILLUMINATION. This refines, and does not overwrite, ATOMIC_INCIDENCE_HOSTILE_TEST.md. The original problem remains UNRESOLVED.

## Selected diagnostic statement

There are two explicitly defined distinct nested bounded one-sided real-analytic obstacles D1,D2 with connected exteriors, and a nonzero finite atomic multi-plane entire incidence h, such that both scatter h identically zero. For this fixed pair, the complex vector space of ALL entire Helmholtz incident fields with equal full far fields is exactly span_C{h}. Consequently it contains no coefficient-one traveling plane of ANY direction, and none of its physical matched total fields has independent real and imaginary parts on their intervening shell.

This is an exact failure-of-return test for this auxiliary existence construction. It does not exclude original same-data pairs elsewhere and does not refute angular-density regularization supplemented by genuine two-phase independence.

## Exact finite sum and walls

Use the complete definitions and proof in ATOMIC_INCIDENCE_HOSTILE_TEST.md, replacing n by 10^10 and the radial halfwidth 1/10 by alpha=1/1000. Thus

    mu_j=-1+(2j-1)/n, phi_l=(2l-1)pi/n,
    theta_jl=(sqrt(1-mu_j^2)cos(phi_l),sqrt(1-mu_j^2)sin(phi_l),mu_j),
    h=n^(-2)sum_(j,l)cos(k theta_jl.x).

The exact finite expression has 10^20 cosine terms; no finite truncation is substituted for the physical solution. The unchanged elementary quadrature estimate now gives

    delta_n<1/60000,
    sup_(k|x|<=2pi+alpha)|h-j0(k|x|)|<13/120000,
    sup |grad h-grad j0(k|x|)|<k/8000.

At kr=m pi +/- alpha, m=1,2, the comparison field has opposite signs and modulus at least (alpha-alpha^3/6)/(2pi+alpha)>13/120000. Throughout both strips its radial derivative has constant sign and modulus >k/8. The exact rational script atomic_incidence_refined_bounds.py checks every conservative bound. The intermediate-value theorem and real-analytic implicit-function theorem therefore provide unique analytic roots rho_m(omega) satisfying

    (m pi-alpha)/k < rho_m(omega) < (m pi+alpha)/k.

The full geometric admissibility and exact h-scattering=0 proof are the same explicit radial graph/whole-wall argument as in the unrefined test. Let Omega=D2 minus closure(D1); it is a connected smooth shell. h restricted to Omega is a nonzero real Dirichlet eigenfunction at k^2.

## Complete shell spectral restriction

Omega is contained in the concentric annulus

    A={x:(pi-alpha)/k<|x|<(2pi+alpha)/k}.

Normalize radius t=k|x|. Put a=pi-alpha, b=2pi+alpha and w=b-a=pi+2alpha. The complete real Dirichlet energy on this annulus, after expansion into an orthonormal real spherical-harmonic basis Y_lm and substitution z_lm(t)=t u_lm(t), is

    integral_A |grad u|^2
      = sum_lm integral_a^b [|z_lm'|^2+l(l+1)|z_lm|^2/t^2]dt,
    integral_A |u|^2=sum_lm integral_a^b |z_lm|^2dt,              (1)

in normalized units. Initially (1) follows for smooth compactly supported u by integration by parts; H_0^1 density extends it. The spherical harmonics form a complete orthonormal basis with -Delta_S2 Y_lm=l(l+1)Y_lm; the elementary interval sine expansion has eigenvalues m^2pi^2/w^2. These facts are used on the smooth auxiliary annulus only.

For l=0, the first radial mode has eigenvalue pi^2/w^2<1 and every orthogonal radial mode has energy at least 4pi^2/w^2. For every l>=1, (1) and the interval Poincare inequality give energy at least

    pi^2/w^2 + 2/b^2.

The elementary inequality (1+x)^(-2)>1-2x for x>0 gives

    pi^2/w^2 >1-4alpha/3,
    2/b^2 >8/169.

Therefore all annular modes except the first radial one have normalized energy at least

    beta=min{4(1-4alpha/3),1-4alpha/3+8/169}>1.                (2)

The exact script checks beta=132581/126750>1. In physical units the lower bound is beta k^2.

If Omega had two linearly independent real eigenfunctions at eigenvalues <=k^2, their zero extensions would lie in H_0^1(A). A nonzero vector in their span can be chosen orthogonal to the first radial mode of A; its energy would be <=k^2 times its squared norm, contradicting (2). This is the elementary two-dimensional min-max argument, with no regularity assumption on a hypothetical original defect. Since h is already a nonzero eigenfunction at k^2, the eigenspace of Omega at k^2 is exactly the one-dimensional real span of h, and there is no smaller eigenvalue. In particular every complex k^2-eigenfunction there is c h.

## Exact characterization of the matching-incidence space

Let g be ANY entire Helmholtz solution used as incident field on these fixed obstacles, and let U_j[g]=g+s_j with outgoing s_j. Assume equal full complex far fields. Rellich gives U1[g]=U2[g] throughout G_D2, which is their common unbounded exterior because D1 is nested in D2. Hence U1[g] vanishes on BOTH complete walls of Omega. Its restriction is a Dirichlet eigenfunction there. The preceding one-dimensional result implies

    U1[g]=c h on Omega

for some complex c, allowing c=0. Both sides solve Helmholtz throughout the true connected exterior G_D1; analytic continuation gives U1[g]=c h everywhere there. Thus the ENTIRE field c h-g agrees outside a ball with the outgoing field s1. It is consequently an entire outgoing Helmholtz solution, and so is zero by the no-obstacle Green/Rellich uniqueness proof. Therefore g=c h and s1=0. Equal far fields then give s2=0. Conversely every c h has zero scattering for both original auxiliary obstacles. This proves the exact kernel characterization.

No unknown physical field was evaluated inside its own solid, and no resonant inverse or deleted background was used. This particular constructed pair has no added common background; adding arbitrary material would require a new physical proof and is not claimed.

## Single-atom and two-phase hostile conclusions

The nonzero h is real on real space and has a finite positive atomic angular measure with many directions. If exp(ik d.x)=c h for any real direction d and nonzero c, the plane would have constant complex phase globally. Evaluating it at x=t d for varying real t contradicts k>0. Thus NO original unit single plane belongs to this pair's matching-incidence space.

Similarly Re(c h) and Im(c h) are real-linearly dependent everywhere. There is no auxiliary atomic incidence with independent real and imaginary chamber components for these SAME two walls. The current construction therefore cannot challenge a proposed regularity lemma which specifically requires the C081 two-phase/winding consequences. Such a lemma remains unproved, not refuted by this test.

This also identifies the first physical obstruction to removing the extra atoms while retaining the walls: the exact kernel is one complex line with fixed finite atomic support. Keeping exact equality forces the incidence to remain a scalar multiple of h; changing to a single atom immediately leaves that line. Allowing the walls to change would require a new actual multiple-eigenvalue and full Cauchy-matching mechanism. The present calculation does not provide it.

## Dependencies and reproducibility

The proof is elementary except for standard analytic IFT and own-exterior analytic continuation/direct uniqueness, whose complete carrying proofs were read in C081 F1-F3 and C084 Part II. Complete annulus spectral contents and their energy use are supplied above. Run atomic_incidence_refined_bounds.py with the permitted existing interpreter; ATOMIC_INCIDENCE_REFINED_LOG.json is the actual rational output. This is a diagnostic existence-and-return proof for an auxiliary incidence, not a certified numerical scattering result and not original terminal evidence.
