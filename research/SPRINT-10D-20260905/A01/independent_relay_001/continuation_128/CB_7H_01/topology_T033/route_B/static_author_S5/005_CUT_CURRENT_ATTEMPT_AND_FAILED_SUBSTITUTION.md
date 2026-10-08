# 005. The cut-current/source attempt reaches an automatic identity

This is the substantive follow-through requested by M, within the same exact-zero nested toroidal object and the original clock. It does not introduce another geometry, device, mode truncation, or source. Read 004 for the whole original-p condition that remains in force.

## 1. Retain the difficult cases, but first test the favorable branch

For the cut-energy calculation only, add that u is nonzero throughout Omega and both actual normals are nonzero on their whole walls. These are extra hypotheses, not conclusions. This favorable branch already contains the nontrivial toroidal periods that defeat M8's lift argument. If even this branch yields no new source restriction, the full branch with vortex/normal zeros is still unpaid.

Choose intrinsic meridian/longitude coordinates for the product shell and two smooth oriented cuts C_1,C_2, dual to its two circle coordinates. Cutting open gives a fundamental cell; the embedding of the shell in R^3 may be knotted and is not made symmetric. The cuts are artificial integration surfaces, never extra material walls. Their oriented fluxes are

    F_i=integral_(C_i) J dot n_i,
    J=Im(conjugate(u) grad u)=|u|^2 beta,
    beta=Im(du/u).

Take the orientation so that the positive face of the cut is the end of an increasing circle-coordinate circuit. Let the corresponding phase increments be 2 pi m_i, m_i integers.

## 2. Exact phase-cut balance

On the cut cell choose a real lift phi of u/|u|. It extends smoothly to each face up to the whole zero walls after division of u by a real boundary defining function: that quotient has nonzero boundary value by the additional normal hypothesis. Thus phi is bounded on the cell closure, and no unbounded-lift integration is being presumed.

Since div J=0 and J=0 on each zero wall, integration by parts gives

    E := integral_Omega |u|^2 |grad phi|^2
       = 2 pi (m_1 F_1 + m_2 F_2).                         (5.1)

At paired faces J has the same value and opposite outward normals, while phi differs by 2 pi m_i. This proves the sign in (5.1). Intersections of the two cuts have surface measure zero. The physical wall terms vanish because J has zero trace.

The energy is strictly positive: if it were zero, the phase would be constant on the shell. The real Helmholtz solution Im(exp(-i alpha)U_A) would then vanish on an open subset of connected G_A and everywhere by unique continuation. On points t d tending to infinity one can choose k t-alpha=pi/2 modulo 2 pi, where its value is 1+O(1/t), a contradiction. This reuses the fully read M8 infinity argument, not a new exclusion.

Consequently

    m_1 F_1+m_2 F_2 > 0.                                  (5.2)

The nonzero phase class is supported by a nonzero weighted cut flux; topology does not set that flux to zero.

## 3. Substitute the actual source without discarding interference

For each cut use (4.4) or (4.6), with the actual pair's q_A^p,q_B^p. Thus (5.1) reads, exactly,

    E = 2 pi sum_i m_i Im integral_(C_i)
                 conjugate(p-S_A q_A^p)
                    partial_(n_i)(p-S_A q_A^p),             (5.3)

under the complete conditions

    S_B q_B^p=p in B,
    S_A q_A^p=p in A,
    u=S_B q_B^p-S_A q_A^p in the entire shell,
    u=0 on both whole walls,
    q_A^p=partial_(n_A)u, q_B^p=partial_(n_B)u.

There is no unspecified incoming wave, free normal density, or lost resonance relation in this substitution. In particular, the k integral_(C_i) d dot n_i contribution from the plane must be added to BOTH the layer self-current and the complete interference current displayed in (4.5).

The attempted contradiction needs a new implication such as

    the full original-p source conditions above
       => sum_i m_i F_i <= 0,                               (5.4)

or the stronger F_1=F_2=0. Neither conclusion follows from the calculations. Equation (5.3) is the same positive energy expressed in actual source variables. No inequality of the required opposite sign was obtained. This is the first unsupported substitution of this cut-current attack.

## 4. Directly test the proposed source/flux cancellation

The current difference is compactly supported and divergence-free by (4.7). For any globally single-valued smooth test function f on the shell,

    integral_Omega J dot grad f=0.                         (5.5)

In particular f=x_j gives integral_Omega J=0. The globally defined incident phase f=k d dot x also gives

    integral_Omega J dot (k d)=0.                          (5.6)

These are exact consequences for the actual physical pair. They are not vanishing of F_i. A cut dual to a torus cycle is nonseparating. When its two faces are exposed, testing div J with a constant gives F_i-F_i=0, not F_i=0. A globally single-valued step function with just this jump cannot be used in (5.5). A multivalued phase instead gives the jump terms in (5.1). This identifies the precise invalid substitution in the naive compact-current argument.

The existence of the plane's globally defined phase does not repair that substitution: phi-k d dot x has exactly the same integer jumps as phi. Writing z=exp(-ik d dot x)u retains the actual transformed normals exp(-ik d dot x)q_A^p and exp(-ik d dot x)q_B^p and gives

    (Delta+2 i k d dot grad)z=0,
    z=0 on both whole walls,
    J=Im(conjugate(z)grad z)+k d |z|^2.

If psi is its phase on the cut cell, then phi=psi+k d dot x. Substitution in the energy calculation yields

    E=integral_Omega J dot grad psi
       + integral_Omega J dot (k d)
     =2 pi sum_i m_i F_i,

using (5.6). Gauging out the original plane therefore removes no period and supplies no new sign. The whole interior source identity S_B q_B^p=p must still be used separately; the gauge-transformed local PDE is not a replacement for it.

## 5. What source-sensitive input is still absent

We retained the strongest exact source input (4.2), not just the incident asymptote. We tested it through (5.3), the current difference, and the original-plane gauge. All resulting equalities were automatic, and no bound for the open-cut quadratic form on the actual density was proved. In particular, outgoing positivity on a far enclosing sphere does not apply to the open C_i kernel. The interference terms are not sign-definite from the stated data.

For this favorable zero-free branch, the precise missing new input is a source-sensitive estimate of the actual cut pairing in (5.4), with both whole-wall matches retained. In the general branch, one additionally needs a formulation and restriction covering the extra periods in each component of Omega\{u=0}; two torus numbers alone are insufficient, as 002 demonstrates conditionally for actual normal zeros. No absence, transversality, finiteness, or sign of all vortices has been assumed to dispose of those cases.

## 6. Outcome and dependence

This attempt returns an automatic phase/current identity after the ACTUAL source was substituted. It has not supplied a new physical restriction or a complete second zero wall. There is no original-p state promotion. The specific failed arrow is (5.4); the broader terminal source-to-period arrow remains open.

Dependencies: the complete physical object in OBJECT_AND_SOURCE.md; the independently written distribution/source calculation in 004; smooth cut integration, the local phase definition, and the fully read M8 constant-phase infinity contradiction. No old or peer verdict is used. No external literature theorem, numerical approximation, freely realized current, or arbitrary shell eigenfield is a premise.

Reproduction: verify (4.1)-(4.6), check the paired-face orientation in (5.1), and then substitute the same actual normals into (5.3). Trying to remove either cut flux requires precisely the unsupported step stated in (5.4), or its equivalent. This is a researched mechanism boundary, not evidence of impossibility.
