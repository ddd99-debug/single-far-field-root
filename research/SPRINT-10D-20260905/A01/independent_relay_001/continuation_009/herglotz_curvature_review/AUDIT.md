# Independent full review of Herglotz curvature and its actual corollary

Reviewer: azimuthal_audit / Peirce, GPT-6 Astra/ultra. Continuation 009.
The exact completion timestamp, source snapshots, hashes, and mechanical checks are in this directory's manifest and source binding.

## Finding and independence

No remaining material mathematical gap was found in the final mapping proof, complete actual corollary, or standalone statement. A pre-freeze forcing-example wording clarification was requested and adopted: the prescribed noncanonical Q* solves the complete second-order boundary equations, but is not asserted to equal f_R(W^+)'. The final text states this explicitly. This was a scope clarification before freeze, not a native mathematical rejection or repair of the main mapping identity.

I read all of PROOF.md, ACTUAL_HERGLOTZ_OBSTRUCTION.md, and STATEMENT.md, then reread the complete final mapping proof after its wording changes. I also read the complete homogeneous-kernel proof and the earlier complete all-first-velocity physical corollary to check the all-mode and genuine shape-derivative bridges. The required fixed-domain/collar arguments were already read in full in the continuous task. The source hashes are checked against their actual files; no verifier verdict replaces a proof.

I did not author the new Herglotz mapping or its actual corollary. I did author its new physical-ray Stokes dependency and contributed earlier first-order, Bessel, and collar material. Accordingly this is an independent review of the new mapping and assembly, including their compatibility with the exact N; it is not a second independent review of my own Stokes proof or a blind review of the historical dependencies. No new numerical replay or native verifier was invoked.

Final author hashes:

- PROOF.md: `e74c5bcc1f6e8a10fe98d5e7a9b93ec59ea94826642cb3ac179b3b7a443291ab`.
- ACTUAL_HERGLOTZ_OBSTRUCTION.md: `16a6b857ed79b0e7587474d9a089a650a5ae085c6b17848eddbb186dfce57c1a`.
- STATEMENT.md: `46d6bfed5de16286d0971f30ddbd21c867d20a63ba2ac3e987b305f96a7e4e88`.
- Author FREEZE_MANIFEST.json: `f021c3624d20ac2a41be92d98c5b9005a70e5ef194ae364feb0656131fe4586b`.

## Exact central identity and all modes

The positive Psi P_l' normalization is correct: N_l=4pi l(l+1)/(2l+1). It agrees with the physical-ray N without a Condon--Shortley sign conversion. Taking the two imaginary trace equations gives exactly

    sigma_l Re z_l=n_l+y_l(a)sigma_l Im A_l.

The equality Re(tau_l)j_l(a)-j_l(b)=y_l(a)Im(tau_l) was independently recomputed. It does not divide by y_l(a), so a finite low Neumann zero is harmless. The only real-radius denominator there is |h_l(a)|^2, which is nonzero. For l>=2, sigma_l>0. The regular l=1 incident traces are both zero; the old resonance remains unchanged and its outgoing real coefficient is free. There is no l=0 central mode because P_0'=0 and |m|=1 requires l>=1.

Smooth outgoing traces give rapid coefficients in this polynomially normalized basis. The complete sigma_l double-factorial bound therefore puts the modified defect N+Rop I_a-I_b in E2. This is a necessary condition; E2 alone is not declared sufficient. Other azimuthal pairs cannot remove the imaginary central condition, because the m=1 coefficient of Psi times a real shape is real.

The isolated central criterion is also correct in both directions. Division by y_l(a) occurs only beyond an explicitly chosen nonzero tail. Polynomial normalized target coefficients define a finite-order distribution via their harmonic moments; all finite low degrees are solved separately using sigma_l, without a low y division. A rapid P_l' quotient has all derivatives convergent on [-1,1] and gives real smooth axial shape corrections at both poles. This proves only the isolated m=1 criterion, as stated. It neither solves the other paired sectors nor characterizes finite measures by polynomial coefficients.

## Distribution estimates and completed inner transfer

The Herglotz coefficient identity includes both necessary normalization factors: 4pi i^l from the plane-wave expansion and 1/sqrt(N_l) from the positive orthonormal harmonic. The rotation-word argument bounds degree-l derivatives in L2 by C(1+l)^M and point evaluation by C sqrt(l). The division by sqrt(N_l) cancels the latter growth. Thus |A_l|<=C(1+l)^M holds for every l>=1, and the measure constant 3/sqrt(2) follows from the exact maximum of (2l+1)/sqrt(l(l+1)).

The complex point theta_T has bilinear square one and imaginary norm T. Real azimuthal rotation preserves the Hermitian and imaginary norms and projects the field exactly to sqrt(1+T^2)H_R(iT). The proof correctly evaluates both signs before taking Im_#, rather than using the numerical imaginary part at iT. Hence the outer envelope is polynomial times exp(bT)/sqrt(1+T^2), uniformly for a fixed chosen distribution, including arbitrary other azimuthal content.

The inner term is the exact completed multiplier Re(tau_l), not nu_l. Its whole derivative-Legendre series bound yields c=3a^2/(2b), and the root intervals imply c/b<27/32. All finite degrees are in the constant. The resulting strict gap absorbs both the inner term and the E2 outgoing term into C(1+T)^(M-1)exp(bT), including M=0. No product factorization or uniformity over unbounded distribution orders is introduced.

## First-velocity freedom and the sharpness example

The all-first-velocity extension is supported by the complete all-mode kernel proof. The 0/2 pair uses the actual infinite commutator inverse and its full tail, after which the negative l=0 contribution is absent. The positive signs of Im tau_l for l>=2 then remove every higher mode by the real pairing identity. The l=1 phase partners leave only c i h1 Psi. This is not an assumed canonical azimuthal ansatz.

The quadratic cross term of this freedom has only m=0,2, and its square is entirely l=m=1. Thus the nonresonant central sequence is exactly unchanged, not merely asymptotic. The l=1 imaginary increment c^2 y1(R) obeys its resonance automatically. The interpolation shift is real in the central coefficient and also leaves N unchanged.

The explicit v_*=i(x_x+i x_y)exp(ix_z) is correctly generated by the indicated first derivative of a north-pole distribution. Its analytic imaginary quotient is R cos(Rt). With the independently prescribed Q_R^*=-v_*(Rtheta), the modified defect vanishes while the unmodified one is (b/2)exp(bT)(1+o(1)). This establishes the claimed sharp forcing-interface countertest: N not in E2 or positive exp(bT) growth alone would not exclude such a correction. The final proof and statement now explicitly disclaim a quadratic-load realization for Q* and an obstacle-pair construction.

## Actual corollary and parameter topology

The physical corollary includes the new incident right side in the fixed-domain Taylor recursion:

    A0 u2=F2-A1 u1-A2 u0.

Consequently the second total coefficient is v2 plus an outgoing coefficient, not itself outgoing. At the fixed outer sphere the remainder has the incident remainder plus the outgoing Poisson extension of its scattered trace; the complete collar proof and the assumed local C2 field topology justify the o(epsilon^2) remainder. The C0 far-field little-o assumption then suffices to make both outgoing Taylor coefficients common by their smooth-kernel expansion and Rellich. The inner problem supplies their extension to r>=a; no unjustified inward extension through an arbitrary obstacle is made. The whole boundary Taylor formula has h_R=g_R-f_R-f_R^2/R and retains reality and pole smoothness.

The actual N obtained this way is exactly the canonical N of the Stokes proof. Its explicit cosine-one subsequence exceeds the necessary Herglotz envelope by exp(3r_n/2) times a power, contradicting every fixed finite distribution order. The corollary uses an actual boundary-ray theorem with additive error, not a strict-sector limit, and does not require a lower bound at the infinitely many intervening zeros.

The conclusion is correctly restricted to a second coefficient v2 that is distribution Herglotz. Strong-D' C2 density paths supply such a coefficient by continuity of testing the kernels over compact spatial sets. Merely being Herglotz at each parameter, with C2 local field regularity, does not. The independent Gaussian harmonic-regularization example in INDEPENDENT_CALCULATIONS.md proves this distinction concretely, even for C-infinity local field paths. That example preserves the same second jet only; it is not flat and is not a physical agreement path. It does not rely on root's separate dyadic construction.

The exact standalone statement matches these hypotheses. In particular it does not exclude unrestricted entire curvature, merely pointwise Herglotz local-field paths, arbitrary original obstacles, or lack of C2 shape regularity. The incidence has plane coefficient epsilon near the auxiliary base, and no continuation to epsilon=1 is asserted.

## Preservation and final boundary

All final author sources are unchanged and snapshotted. The review binds all 22 author-listed complete sources mechanically, while distinguishing that check from a new mathematical replay of every historical proof. No native-verifier status is used as a premise. No new numerical experiment, Git/GitHub, Goal/B, installation, paid action, or publication was performed.

The only requested pre-freeze clarification was implemented before the exact final hashes above. There is no remaining repair request. The original fixed coefficient-one plane obstacle Goal remains unresolved.
