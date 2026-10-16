# M / R002 / precise harmonic-lifting repair for M013

This correction is part of the proof dependency of M_HIDDEN_CROSS_BARRIER_013.md. Preserve the original draft. Its countable-dense-point shorthand does not by itself justify domination of an arbitrary upper semicontinuous subharmonic envelope. Replace that paragraph by the following point-based Perron argument. No conclusion of M013 is strengthened.

Let F be the family of subharmonic v on G with v<=1 and v<=0 on E. Replacing v by max(v,0) permits 0<=v<=1 without changing its supremum s. Fix a disk B compactly contained in G\closure(E) and x0 in B.

For a bounded subharmonic v, let T_B v be its harmonic replacement in B, patched to v outside B. It dominates v, is bounded by 1, and is subharmonic on G. These assertions follow from the disk Poisson solution for bounded upper semicontinuous boundary data and the comparison characterization of subharmonicity. More explicitly, Poisson upper approximation gives boundary limsup at most v; interior subharmonic comparison gives v<=T_B v; comparison against any harmonic test function crossing the circle then proves the patched submean/comparison inequality. The boundary data can be decreased through continuous majorants, so no smoothness of v is assumed. Since B misses E, the patched function is still admissible.

Choose v_n in F with v_n(x0) tending to s(x0). Replace the sequence by its successive finite maxima with 0, so it increases. Set H_n=T_B v_n on B. The H_n increase, are harmonic and lie in [0,1]; their limit H is harmonic by the Poisson formula and local derivative bounds. Admissibility gives H_n(x0)<=s(x0), while H_n(x0)>=v_n(x0), hence H(x0)=s(x0).

For ANY fixed v in F, set K_n=T_B max(v,v_n) on B. These again increase to a bounded harmonic K. They satisfy K>=H and K(x0)<=s(x0)=H(x0). Thus K-H is nonnegative harmonic with an interior zero, so K=H. Since v<=K_n, it follows that v<=H throughout B. Taking the supremum over all v gives s<=H. Conversely every patched H_n is admissible, so H_n<=s and H<=s. Therefore s=H on B.

It follows that the raw supremum is already continuous harmonic on G\closure(E), and so agrees there with its upper regularization h. It is 0 on E because the entire admissible family is <=0 there and contains 0. The explicit tangent-disk competitors in M013 prove its wall limit 1. These are all properties of h used in the hidden-component proof; a global pluripotential envelope theorem is not needed.

Scope: the strict hidden inequality h_1+h_2>1 is still an author derivation, dependent on M013 with this repaired lifting proof. The classical cross extension theorem remains screened but NOT imported because its full bearing proof was not acquired. No original scattering exclusion or hidden-field identity follows.

