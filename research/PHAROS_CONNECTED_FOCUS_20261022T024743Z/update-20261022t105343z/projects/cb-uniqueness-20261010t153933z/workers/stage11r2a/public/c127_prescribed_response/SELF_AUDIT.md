# Author self-audit of R2A13

This is the author's check, not an independent review or a native verdict.
Status remains AUTHOR_UNVERIFIED.

1. **Original physical load.** The sole plane is fixed before geometry,
   coefficient one. The graph changes the material; ε normalizes the
   actual response only. The whole outgoing DtN, metric and mass enter
   the fixed-domain inverse and the complete Taylor remainder.
2. **Coefficient.** NZ_N=(i/2)E_D[r/conjugate(q)]+O_X(1/N), and the
   Taylor coefficient is t²/2 with t²=εN. The result is ε(i/4)E_D,
   with symbol error O(ε/N).
3. **Independent exponent cross-check.** At ε≈N^(-(2M+3)), t≈N^(-(M+1)).
   Linear decay order M+3 gives t m_N=O(N^(-(2M+4))). Symbol error has
   the same order. The nonlinear bound is t³N⁵=O(N^(-3M+2)), at most
   O(N^(-(2M+4))) precisely when M≥6. The C^j leading cost is
   N^(j-M-1), and the acceleration-to-leading upper ratio is
   tN³=O(N^(-(M-2))). This independently matches P §§2–3.
4. **No m_N inversion.** The choice uses ε alone. Only the fixed upper
   estimate at L=M+3 is used. Positivity, a lower decay rate, monotonicity
   and an algorithm to evaluate the norm are unnecessary.
5. **All remainder terms.** The t³ h,g and t⁴ g,g Hessian terms and full
   cubic graph remainder are listed before the tN³ reduction. All use
   the same X and the same Taylor radius, which (17) pays.
6. **Physical observations.** Γ′ and the whole B collar are fixed and
   separated. The graph support is inside Γ′. No opponent field is
   evaluated in solid. Every fixed complete B value/normal C^j norm is
   controlled by X with its own fixed constant, even for nonanalytic B.
7. **Geometry.** A global small-derivative contraction proves the ambient
   inverse and all connectedness conditions. A separate C²-controlled
   normal-tube map proves reach≥r₀. The displacement bound gives gap≥γ/2.
   C⁰ closeness alone is not substituted for these stronger controls.
8. **Low-order requests.** m=0 or 1 still use M=6, paying C¹, C² and
   C⁶ as well as the claimed lower-order rates. No claim that C¹ alone
   controls the actual conormal in C¹ is made.
9. **Known-zero consumer.** The accepted 9c6765dbbdd8695f map controls
   the ACTUAL scalar pullback in C¹ from C⁶ ambient displacements. Its
   derivative is locally bounded at zero, yielding the used Lipschitz
   estimate. A contraction in a fixed transverse chart gives a unique
   nearby zero and its rate. Only specified transverse zeros persist;
   710f3a7e2925744b is not read as global transversality.
10. **Uniform family.** Every physical operator and observation kernel
    stays fixed. Derivative products, L integrations by parts, the
    original finite-seminorm oscillatory lemma and the smoothing part
    are checked separately. Uniform positive q/phase bounds and fixed
    supports are explicit. A finite R_osc is retained without claiming
    a numerical derivative count absent from the original source.
    Parameter compactness is not used to bound arbitrary unnamed
    pointwise constants. The lower response is uniform only if the
    continuous compact family contains no zero generated direction.
11. **Selection.** Integer N(ε) has positive switch discontinuities in
    general. Fixed-ε parameter continuity is valid; ε-continuity for
    degree is not inferred. Fixed M gives finite-order smallness, not
    C∞ convergence; the proof includes its actual high-order lower bound.
12. **Endpoint.** This is one supplied positive-scale single-profile
    direction. No signed or arbitrary-r range, inverse, moving-base
    uniformity, exact residual root, whole second wall or equal-data pair
    is asserted. Arithmetic summability is not an iteration theorem.
13. **Operations and records.** No new actor, native gate, mathematical
    computation, external message, upload, model/account/Goal change,
    root-strategy edit or autonomous successor was made. Public source
    reads were explicitly named by TASK.md. New evidence is native GM
    proof_attempt plus the required timestamped complete worker report.

The assignment's cost/scale question has a complete author-level positive
answer. The original CB problem remains open, and native acceptance of
this new proposition has not been obtained or requested.
