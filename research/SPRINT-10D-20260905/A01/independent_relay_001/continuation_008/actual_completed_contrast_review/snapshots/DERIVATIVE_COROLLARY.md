# Derivatives of the completed relative remainder

Use exactly the hypotheses of the relative theorem in `COMPLETED_SECTOR_TRANSFER.md`, including the strict angular margin Σ⊂interior(Σ_+). Choose an intermediate closed sector Σ' with Σ⊂interior(Σ') and Σ'⊂interior(Σ_+). The same relative proof applies on Σ', because its short translation disks still lie in Σ_+.

For s∈I define at sufficiently large t in Σ'

    E_s(t)=S_s[e^{w_0·}G](t)/(s²e^{sw_0t}G(st))−1.

Its numerator is entire, and its denominator is nonzero in that region by the zero-free hypothesis for G; hence E_s is holomorphic there. The complete relative theorem gives |E_s(t)|≤C/|t| uniformly in s and in Σ'. For t∈Σ and sufficiently large |t|, a disk of radius h|t| lies in Σ' and still satisfies the zero-free large-modulus condition, with h>0 independent of s,t. Cauchy's derivative estimate therefore gives, for every fixed nonnegative integer m,

    |∂_t^m E_s(t)|≤C_m |t|^{−m−1}

uniformly for s∈I and t∈Σ. Thus all fixed t derivatives of the completed relative error are controlled on the smaller sector. This conclusion concerns derivatives of the normalized ratio, not an unjustified termwise truncation of an infinite multiplier.

The same nested-sector argument gives t derivatives of M_{s,t}(w)−1 when w lies in a fixed smaller disk satisfying the uniform positive-real-part condition. No new ideal Watson or physical hypothesis is discharged by this elementary corollary.
