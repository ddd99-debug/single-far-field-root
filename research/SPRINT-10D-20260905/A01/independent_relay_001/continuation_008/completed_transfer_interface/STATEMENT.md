# Completed geometric transfer in complex sectors

Let C_n=C_n^{3/2}=P_{n+1}' and define, on entire functions of exponential type,

    S_s(Σ f_n^G C_n)=Σ s^{n+2} f_n^G C_n.

Fix 0<s_0≤s_1≤1 and I=[s_0,s_1]. All constants below may depend on this compact interval. For the sector assertions let Σ lie strictly inside a slightly larger closed angular sector Σ_+, and suppose a fixed complex disk |w−w_0|≤R satisfies Re(wt)≥c|t|>0 for every nonzero t∈Σ_+ and every w in the disk. If needed for Cauchy estimates, use an intermediate disk or sector strictly inside those specified domains.

1. The entire-in-w multiplier

       M_{s,t}(w)=S_s(e^{w·})(t)/(s²e^{swt})

   satisfies M_{s,t}(w)=1+O(|t|^{-1}) uniformly for s∈I, w in the fixed disk, and t∈Σ_+ as |t|→∞. All fixed w derivatives obey the corresponding O(|t|^{-1}) estimate on a smaller disk. This is proved from the exact compact beta/Gegenbauer kernel, including all angular degrees and all regular 0F1 terms.
2. For w in an arbitrary compact set, without the positive-real-part sector hypothesis,

       |S_s(e^{w·})(t)|≤C(1+|t|)²e^{max(0,Re(swt))}

   uniformly for s∈I and all complex t.
3. Let G be entire with |G(z)|≤C e^{A(1+|z|)^σ} globally for some 0<σ<1. For ζ≠0 define

       R_ζG(z)=Σ_{n≥0}G^{(n)}(z)ζ^{−n−1}
              =∫_0^{∞e^{−i arg ζ}}e^{−ζu}G(z+u)du.

   Both definitions are exact and locally normally convergent in their stated domains. If G is zero-free at large modulus in Σ_+ and |G'/G|≤C|z|^{ρ−1} there for some 0<ρ<1, then for each fixed circle |ζ|=r_0>0,

       R_ζG(z)/G(z)=1/ζ+O(|z|^{ρ−1})

   uniformly on the circle and in the smaller sector Σ. In particular a bounded analytic multiplier m on a neighborhood of |ζ|≤r_0 acts by

       m(∂)G(z)=(1/(2πi))∮m(ζ)R_ζG(z)dζ

   with |m(∂)G(z)|≤C||m|| |G(z)| and ratio m(0)+O(||m|| |z|^{ρ−1}). The proof controls both the short translated path inside Σ_+ and the entire remaining ray using global sublinear growth.
4. For every entire G of global order below one, the exact completed-product identity is

       S_s[e^{w_0·}G](t)=s²e^{sw_0t}M_{s,t}(w_0+∂)G(st).

   Under the positive-sector and zero-free/logarithmic-derivative hypotheses above, this gives uniformly for s∈I and t∈Σ,

       S_s[e^{w_0·}G](t)=s²e^{sw_0t}G(st)[1+O(|t|^{-1})].

   More precisely the normalized ratio equals M_{s,t}(w_0)+O(|t|^{ρ−2}). These relative conclusions retain their explicit hypotheses; this packet does not prove a particular cubic factor's unique-root asymptotic. The optional derivative corollary supplies all fixed t derivatives on a smaller sector.
5. Without any zero-free, logarithmic-derivative, or nonzero-asymptotic hypothesis, the global bound G∈E_σ implies

       |S_s[e^{w_0·}G](t)|
         ≤C(1+|t|)²exp(max(0,Re(sw_0t))+C'(1+|t|)^σ).

   It is uniform for w_0 in any fixed compact set and for families G with uniform E_σ constants. In particular it applies for σ=1/7 to both signs w_0=±izq with z in a fixed finite positive set and q∈[δ,1], δ>0. Fixed polynomial factors can be included in G, and finite-measure carrier integrations are permitted when the stated constants are uniform.

These are assertions about the exact operator on completed products. They neither move it through a product nor infer a complex-sector estimate from absolute values of a complex Poisson sum. They do not replace an actual standing field by a pure carrier, prove a completed two-radius/# contrast, or resolve the original sound-soft obstacle uniqueness Goal.
