# Round23 author audit and scope

AUTHOR CHECK ONLY — UNVERIFIED. This is not a verifier verdict or an
independent review. No fact_submit, repair or review slot was used.

Primary body: FULL_POSITIVE_PART_SOURCE.md. It is preserved whole in
global-memory proof_attempt b4b6744fec797c79. Native gm_get readback
matched the complete proof string exactly;
GLOBAL_MEMORY_READBACK_BINDING.json records that storage check.
The body SHA256 is
f6de4a28320c79191f74a4230d66576a223023d56e1d0991fcc8dd835876ff8a.

## Checks with mathematical consequences

1. Both physical normals were converted separately. Shell-outward is
   -nu_- at the inner wall and nu_+ at the outer wall. The positive
   extension densities are therefore (-Re(q/p))_+ and (Re(r/p))_+.
   The outer density's complete inner-q formula also remains in the
   body; r is not independently prescribed.
2. The one-sided convex approximants have BOTH zero value and zero
   first normal derivative on each wall. Their positive volume
   measures can and do acquire boundary mass in the limit. A symmetric
   smoothing with a nonzero derivative at zero was not substituted.
3. The critical-set cutoff acts on |grad f|, not on a presumed regular
   level. Its annular Hessian integral tends to zero, and the Hessian
   is zero a.e. where grad f is zero by coordinate-line differentiation.
   This proves absence of hidden critical-level or wall-critical mass
   without assuming finite perimeter of E.
4. The signed level current b D1_E is kept as a distribution with its
   exact test pairing and actual-q kernel. Absence of critical mass for
   mu is not asserted to erase degenerate contributions of this current.
5. Fourier modulation uses eta=xi-kd. The derivative term is
   2ik times i(d.eta)That, with its negative real coefficient retained.
   On the characteristic sphere |eta|^2=-2k d.eta. The source transform
   factors identically by k^2-|xi|^2; its vanishing is not an additional
   drift-free equation.
6. For complex Fourier weights, Im is not pulled outside the integral.
   The actual formula uses Z_eta and conjugate(Z_-eta), giving the
   correct q/conjugate-q source terms. For real weights the simpler
   imaginary-part kernel formula is valid.
7. The differentiated single layer is bounded by
   (2k/rho+rho^-2)/(4pi). Both terms are volume-integrable in dimension
   three even at a source point on the inner wall. This justifies the
   full q Fubini formulas and explicit Q1(k ell_0^2+ell_0) bound.
8. The Newtonian potential formula has a MINUS sign because
   Delta(1/(4pi|x|))=-delta. The global measure growth bound makes the
   potential continuous even on its support. Its actual-q load is
   strictly negative wherever T>0; no independent positive lower
   estimate has been obtained.
9. The inverse in Section 5 is the zero-frequency Dirichlet Laplacian
   inverse, defined variationally, not a Helmholtz resolvent with
   resonances deleted. B=-D A^-1 D is positive as a quadratic form but
   retains mixed pairings with 1_E or T. The complete spectral sum
   retains every mode, including any Laplace eigenvalue k^2.
10. The disjoint-bump check only tests an operator inference on the
    existing shell. It does not claim those bumps solve the actual
    coupled equations or arise from the original q. Its standalone
    awareness finding is 1c51d33f544c6b6e, also UNVERIFIED.
11. The probe far field A_E contains 1+d.theta and vanishes at -d,
    but is nonzero near -d because its volume transform tends to |E|.
    It is a mathematical free-space source probe, not a physical
    density or added incident measurement.
12. Splitting Phi_k into cosine+i sine leaves a complex cosine
    pairing and the bilinear radiation factor Q(theta)A_E(-theta).
    This is not |Q|^2. Both wall fluxes equal the original outgoing
    norm and cancel with shell orientation; their difference does
    not control the E-weighted load.
13. Spatial positive definiteness and an angular conditional-positive
    functional are distinct hypotheses. The precise nonhomogeneous
    interior load prevents the direct substitution pT into the shell
    eigenspace. The accepted representation theorem also permits a
    negative forward atom; such a normalization does not force zero.
14. T!=0 is supplied by the accepted component-period clause, but no
    strict positivity of total mu is inferred solely from that fact.
    The strict old N17 energy identity is explicitly credited and is
    not presented as a new opposite sign.

## Outcome and limitation

Outcome (b) is the full author result. All unsuccessful estimates are
inside the same body, Sections 4–7. The first genuinely unpaid step
is an independent physical sign or lower bound for the SAME actual
q-dependent weighted drift, not another formal mass identity.

Method boundary finding d96e5ad74eeca57e closes only the automatic
positivity/nonradiation transfer. General N/X/CB/SC, the old TW sign,
and any stronger original-source inequality remain open. No physical
counterpair has been constructed or asserted. The author recommends
no repetition of the screened automatic transfer; additional source
structure is still an uncertain research direction.

No component extension is claimed. Every proved formula concerns the
full smooth shell with both physical walls. No clipped cap replaces a
nonzero component, and the regular U-nodal set R may be empty.
