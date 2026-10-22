# Main derivation03 — the leading shifted jet may encode transport

2026-10-11T07:19Z. UNVERIFIED main synthesis of max2's UNVERIFIED round7 coupling calculation. No fact, formal convergence, physical field or geometry construction is claimed. This note tests what the first computed shift can and cannot tell us about a relation space.

## Exact starting object and normalization

Use the notation of results/max2/round7/COUPLING_WORKING.md. For a leading degree n and signed angular frequency m with
  m²=1/4+b(n+1)(n+2), b>0,
the displayed coupling contribution from a fixed fifth-wall Fourier coefficient g_q is
  B_(m+q)/A_m = c n(n+4)/(n+3) g_q
   [-2mq-q²+4b(n+2)-4(k/kappa)²/(n+1)]/[6b(n+3)-2mq-q²],
where c=2/(kappa eta zeta). This is only one coefficient of B; the rotational forcing, denominator-zero compatibility and free homogeneous part remain. Main has not independently checked the entire recurrence at writing.

Put a=sqrt(b). Along an unbounded sequence of admissible n and m=±a n+O(1), for fixed integer q with q≠±3a, division of the two linear leading terms gives
  B_(m+q)/A_m = c n g_q (2a∓q)/(3a∓q)+O_q(1).
No estimate uniform in q is asserted. Resonant denominators are not discarded.

## Real transport decomposition of the two branches

Define
  h_q = c (6a²-q²)/(9a²-q²) g_q,
  v_q = i c q/(9a²-q²) g_q.
Then the two leading multipliers are exactly n h_q+i m v_q, up to O_q(1), since
  h_q+i a v_q = c(2a-q)/(3a-q)g_q,
  h_q-i a v_q = c(2a+q)/(3a+q)g_q.
For real g, g_-q=conjugate(g_q); the even real coefficient for h and odd imaginary coefficient for v give real periodic h and v. For finitely many modes g these are ordinary smooth functions. Thus the O(n) growth has the form of a degree/amplitude transport plus an angular derivative, rather than an arbitrary unbounded synthesis defect.

This calculation warns against deducing failure of every bounded deformed space merely from an O(n) jet coefficient. For example differentiation at epsilon=0 of f(theta+epsilon v(theta)) is v f', which is unbounded on L², although each sufficiently small real diffeomorphism acts boundedly and invertibly on L². Likewise differentiating a degree-dependent normal-coordinate scaling produces n times its generator. This is a method analogy, not an identification of the actual wall/PDE recurrence with a coordinate transform.

## The unpaid step is not hidden in that analogy

The output coefficient here multiplies H_(n+3), whereas the input is H_n. A genuine change of a two-dimensional normal coordinate must produce the full polynomial change, not only this harmonic component. The infinitesimal map z↦z+epsilon h(theta)z⁴ produces n h H_(n+3) for real h. An angular change theta↦theta+2epsilon v(theta)Re(z³), however, produces
  2i m v Re(z³) H_n = i m v [H_(n+3)+T³ H_(n-3)]
for n≥3, with T=|z|²; the extra nonharmonic term is retained. Such transformations also change the Laplacian and every wall coefficient. They cannot be applied to the fixed Euclidean Helmholtz equation without those changes.

The first test worth asking is therefore a full normal-form calculation: can a real analytic tube-coordinate transformation remove the leading shift while retaining the exact transformed elliptic operator, and is its remainder compact on a specified synthesis norm? The leading algebra alone does not answer this. Even a successful local transform would still need one well-defined restriction relation, actual convergence, safe-fluid continuation, and the original source-end condition. It would not prove general X or justify a formal-jet-to-field arrow.

## Source use and status

Only the round7 working formula is consumed here, explicitly conditionally. Existing accepted X facts do not assert this formula or a coordinate normal form. This note gives max2 a possible next probe after its complete current report, not a mid-round reassignment. No independent mathematical computation was used. General N/X/CB/SC remain OPEN.

## A distinct possible convergence question (07:30UTC; exploratory only)

The completed round7 candidate's compact-space obstruction assumes infinitely many admissible leading profiles are actually realized by full formal jets (or germs). That is a separate unpaid premise. A useful continuation probe could target it directly, instead of building another abstract consumer.

For exactly analytic walls f_i=a_i t^4+epsilon_i cos(r theta)t^5 (optionally fixed higher constant coefficients), the angular dependence has finite initial Fourier support. The first computed resonant step raises normal degree by3 and shifts angular frequency by at most r. This suggests testing a triangular support bound of the form |ell-m_n|<=r j for the coefficient block near normal degree n+3j, with every nonlinear wall-substitution term checked rather than assumed to respect it.

If such a bound is true, and a=sqrt(b)>r/3, then for sufficiently large admissible initial n the later positive resonance m_(n+3j) should lie strictly outside the forcing cone, as should its negative counterpart. Indeed the continuous function m(x)=sqrt(1/4+b(x+1)(x+2)) has derivative tending to a; choose n so its derivative thereafter exceeds r/3. Then m(n+3j)-m(n)>rj. This is only an elementary conditional separation, not a proof of the support bound, a solution of the recurrence, or convergence.

The next technical issue would be quantitative inversion on the retained Fourier support and a majorant for the complete wall/PDE recursion. Near j>=1 the distance from the resonance would give a quadratic spectral denominator of scale j(n+j), but all free coefficients and lower blocks must still be tracked. An individual germ may have a radius depending on n; no uniform synthesis norm follows. If the support cone fails, the first offending term is the useful output. If it holds and formal solutions exist, convergence is still an independent required proof.

This is a possible X producer/obstruction probe inside the already specified local model. It proposes no global obstacles, target counterpair, new physical source, or conclusion about arbitrary CB. Main will compare it with the completed worker report before any assignment; no theorem or progress credit is attached to this conjectural paragraph.
