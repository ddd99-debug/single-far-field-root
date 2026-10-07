# Independent derivation and hostile check of the ideal cubic-sector theorem

The reviewed final proof has SHA-256 `be1fa516952e292cdf9c26a8a1a49e0bf3a07265301cdf46ccc74eb7dfed9999`. This note independently reconstructs its carrying estimates, rather than accepting a native verdict or the finite Fraction check as proof of an asymptotic theorem. The reviewer authored the earlier actual-symbol and completed-transfer interfaces; that prior involvement is disclosed. The reviewer did not author this ideal Watson proof.

## 1. Exact beta representation and dominant root

Write X=w³ with |arg X|≤π−ε and the principal w. The identity

    (3n)!=3^{3n}n!(1/3)_n(2/3)_n

makes B_*(X)=1/3 Σ_{ω³=1}e^{3ωw} single-valued and entire. Taking independent Beta(1/3,1/6) and Beta(2/3,5/6) moments cancels (1/3)_n and (2/3)_n and inserts (1/2)_n,(3/2)_n. Thus their compact expectation is exactly the complete F(X) series.

On the fixed sector, Re w≥c_ε|w|. The other two root directions satisfy Re w−max(0,Re(ωw))≥g_ε|w| for g_ε>0. Each compact beta multiplier lies in [0,1], so the entire nonprincipal-root integrals are at most a polynomial times e^{3 max(0,Re(ωw))}. Their contribution relative to the principal e^{3w} is exponentially small uniformly away from the Stokes boundary. This verifies the actual dominant exponential; a formal differential equation alone would not do so.

## 2. Main endpoint constant and first coefficient

Put v_j=1−U_j. The endpoint powers are b_1=1/6 and b_2=5/6, with sum 1. Direct expansion gives

    3[(1−v_1)(1−v_2)]^{1/3}
      =3−v_1−v_2−(v_1²+v_2²−v_1v_2)/3+O((v_1+v_2)^3).

The two regular density factors expand as

    (1−v_1)^{−2/3}(1−v_2)^{−1/3}
      =1+(2/3)v_1+(1/3)v_2+O((v_1+v_2)²).

A fixed sufficiently small endpoint neighborhood makes the absolute quadratic exponential correction at most half the damping supplied by Re w(v_1+v_2). The complete omitted integrand is then bounded by

    C[L²+|w|L³+|w|²L⁴]e^{−c|w|L},  L=v_1+v_2,

after removal of e^{3Re w}, with the endpoint power weights retained. Integrating these three terms over the positive quadrant gives O(e^{3Re w}|w|^{-3}). The part of the original compact beta integral outside that neighborhood has a fixed exponential gap, even where the other beta endpoints are singular, since those densities remain integrable. Extending only the retained polynomial Laplace terms to the full quadrant incurs an exponentially small error. Thus the author has a uniform relative O(w^{-2}) remainder, not just a formal Watson series.

The exact principal constant is

    Γ(1/2)Γ(3/2)/[3Γ(1/3)Γ(2/3)]=1/(4sqrt(3)).

The stated elementary gamma simplification is correct: Γ(1/2)Γ(3/2)=π/2 and Γ(1/3)Γ(2/3)=2π/sqrt(3), the latter also following from the displayed rational integral after t=s³.

The first density contribution is (2/3)(1/6)+(1/3)(5/6)=7/18. The quadratic exponent contributes

    [−(1/6)(7/6)−(5/6)(11/6)+(1/6)(5/6)]/3=−19/36.

Their sum is −5/36. This independently gives

    F(X)=(1/(4sqrt(3)))e^{3w}w^{−1}[1−5/(36w)+O(w^{−2})].

## 3. Derivative coefficients and nonvanishing

The normalized error is holomorphic in w on the sector. Running the same estimates on the slightly larger ε/2 sector permits Cauchy disks of radius proportional to |w| around the original closed sector. Every fixed derivative of an O(w^{-2}) normalized error is consequently O(w^{-2−j}). This justifies repeated differentiation; it is not inferred from a one-ray estimate.

For θ=(w/3)∂_w, applying θ to e^{3w}w^p(1+b/w+...) adds p/3 to the first correction and raises the power by one. Starting with p=−1 yields −5/36+m(m−3)/6. A polynomial in θ of degree m adds its next-to-leading coefficient divided by its leading coefficient to that correction. Hence P_QF/P_WF=2(1−1/w+O(w^{-2})) for the exact polynomials displayed in the author proof.

For the shifted leading kernel, the power begins at p=3 and its first correction is 19/36. Iteration gives 19/36+m(m+5)/6. The ordinary derivative formula is also correct: t^m∂_t^m=θ_t^m−m(m−1)θ_t^{m−1}/2+lower powers. Its first correction after dividing by K is

    m(m+5)/6−m(m−1)/2=m(4−m)/3.

In particular K'/K=(w+1−19/(108w)+O(w^{-2}))/t, so it is O(|t|^{-2/3}). Every claimed denominator is eventually nonzero because its sector-uniform leading coefficient is nonzero. No compact spectral or sign argument is substituted for this asymptotic lower bound.

## 4. Exact whole angular normalization

The measure 8(1−u²)^{3/2}du/(3π) has even moments (1/2)_r/(3)_r. Summing its generating function gives P_{n+2}''=3C_n^{5/2} and exactly the integral in author equation (2.3), including every lower polynomial power.

The double-factorial identity and the displayed degree-seven polynomial are correct. A direct normalization check is

    D_{n−1}D_nD_{n+1}
      =8^n(1/2)_n²(3/2)_n/(2n−1),

while the third beta factor contributes (1)_n/(3/2)_n. These give the complete H kernel. Its P_7 zeros at n=0,1 match the absent l=2,3 terms. The scaling is σ², because l=n+2, and the sign is negative because (−i)^{n+2}=−(−i)^n.

Replacing sqrt(t²−1) by t in this exact integral keeps precisely the leading Taylor monomial in every P_l''. The resulting polynomial is P_W(n)=n(n−1)(2n−1)(2n+3)/2. It is a comparison kernel, not the original angular function. For instance the n=2 leading coefficient is 7γχ^6/30, consistent with g_4P_4'' and with −γP_W(θ)F(X). The all-index identity in the proof, rather than this example, supplies the result.

## 5. Independent check of the complete O(w^{-5}) angular error

For u≥0 put s=(1+u)/2≥1/2 and s_t=(1+u sqrt(1−t^{-2}))/2. Then s_t/s=1+O(t^{-2}) uniformly. Each root-polynomial exponential changes by at most

    C|t|^{-2}(1+|w|)^8
      exp(3Re(ωw)(sU_1U_2U_3)^{1/3}+C|w||t|^{-2}).

This estimate does not divide by a vanishing beta variable: the change of the root variable has an extra factor (U_1U_2U_3)^{1/3}, which can be bounded above by one.

The variable s has Beta(5/2,5/2) law. The four upper endpoint exponents are 5/2,1/6,5/6,1/2 and sum to 4. For q_j∈[0,1],

    1−(q_1q_2q_3q_4)^{1/3}≥Σ(1−q_j)/12.

This follows from 1−product≥max(1−q_j) and division by 1+product^{1/3}+product^{2/3}≤3. Each of the four compact beta integrals is therefore O(|w|^{-b_j}) after removing e^{3Re w}. Their product is O(|w|^{-4}), including all lower endpoints. The integrated principal-root difference is thus O(|t|^{-2}|w|^4e^{3Re w}); the other root terms retain their fixed exponential gap.

The region u<0 requires a separate argument, and the author supplies one. Here 0≤s<1/2, so using a relative perturbation of s near zero would be invalid. Instead define h(Z)=3max_{a³=Z}Re a. For any root a of Z+η, at least one of its three distances to the roots of Z is ≤|η|^{1/3}, because their product has modulus |η|. Hence h(Z+η)≤h(Z)+3|η|^{1/3}.

As X=w³ and s_t=s+O(t^{-2}), this gives

    h(Xs_t)≤3Re w·2^{-1/3}+C|w||t|^{-2/3}.

The last term is O(|w|^{-1}) uniformly for σ∈[δ,1]. Both complete u<0 integrals are therefore exponentially smaller than the main one. This covers the entire near-zero angular endpoint and every possible perturbed root direction there.

The main comparison has modulus bounded below by cσ²|w|³e^{3Re w}. Dividing the complete angular difference by it gives O(|t|^{-2}|w|)=O(|w|^{-5}), uniformly for each fixed δ>0. Cauchy estimates on a larger sector give its fixed normalized derivatives. This is a valid relative estimate in the reflected sector; replacing it by a global absolute bound at |t| would lose the needed phase information.

## 6. Scaling and the localized-symbol endpoint

The exact scaling ratio follows from σ² and w_σ³=σw_1³:

    K_σ/K_1=σ³e^{3w_1(σ^{1/3}−1)}
      [1+(19/(36w_1))(σ^{−1/3}−1)+O(w_1^{-2})].

Its modulus has the stated exponential gap because 1−σ^{1/3}≥(1−σ)/3 and Re w_1≥c|w_1|. The estimate is available for every fixed δ, not uniformly as δ→0; this is exactly the quantifier needed by the earlier actual-symbol interface.

For a localized coefficient symbol, choose a single sufficiently small δ which also works on the slightly larger sector needed for Cauchy. The O(δ^l) coefficient error times the exact ideal g_l has global growth bounded by a polynomial times e^{3δ^{1/3}|w_1|+o(|w_1|)}. Choosing δ^{1/3}<c_ε/2 gives a strict gap from the ideal lower bound. This handles the entire geometric remainder; no finite truncation or unsupported lower-order assignment is involved.

After the signed-measure integral is interchanged with the entire series, its mass-one atom at 1 gives one exactly. All support separated from 1 has a fixed exponential gap. In a neighborhood of 1 let v=1−σ. The complete ratio has exponent −w_1v+O(|w_1|v²), prefactor 1+O(v), and density ρ(1)+O(v). The same damped complex Laplace estimate gives the integral ρ(1)/w_1+O(w_1^{-2}). The first scaling-bracket correction is only O(v/|w_1|), hence does not alter this first coefficient. Signed densities cause no problem because every remainder estimate uses finite total variation or a fixed local C^1 norm.

The normalized remainder is holomorphic, even when the real density is only C^1, since the resulting W is entire. The larger-sector Cauchy argument supplies all stated derivatives. An entire addition of order p<1/3 is exponentially smaller than the ideal sector lower bound and has the same negligible normalized derivatives. Thus eventual nonvanishing and W'/W=O(|t|^{-2/3}) follow with actual errors.

## 7. Global hypotheses for completed transfer

The frozen proof adds the needed global estimate explicitly. For any one fixed cutoff, the finite measure and geometric error bound imply sup_l|c_l/g_l|<∞ in the tail. The positive full angular majorant is bounded by C(1+|t|)^Mexp(A(1+|t|)^{1/3}); finite initial polynomials and the permitted p<1/3 addition preserve it. Thus the actual localized W is globally entire of order at most 1/3, not just small on the chosen ray.

Choose a physical closed sub-sector strictly away from its Stokes ray, then a slightly larger still-admissible sector. The frozen ideal/localized theorem supplies all three hypotheses used by `COMPLETED_SECTOR_TRANSFER.md`: global E_σ with some σ<1; eventual zero-free behavior on the larger sector; and G'/G=O(|t|^{-2/3}) there, so ρ=1/3 is allowed. Reflection uses t→−t and the appropriate sign in X. For the physical W_R the exact phase-preserving identity is supplied by its first-Born definitions; an arbitrary non-phase-preserving added error would not by itself assert the exact identity W#=W(−t), although its reflected asymptotic remains controlled.

These conditions also pass to fixed polynomial factors and to fixed finite Euler-polynomial expressions with a nonzero leading asymptotic, by the proved derivative expansions and their global entire bounds. They do not automatically cover an unidentified infinite D/Q transform or a cancellation of several leading terms. In particular the formal sector expression W/w, with w proportional to t^{1/3}, is not a global entire function and cannot itself be substituted into the completed-transfer resolvent theorem. One must use the exact entire physical expression and prove its nonzero sector asymptotic and logarithmic derivative. This boundary was communicated to root and Meitner; Meitner confirmed that the actual assembly uses the exact entire D_a^0(W_a^0)# once its separate proof is complete.

## 8. Finite checks, versions, and conclusion

The final source was compared with its preserved 20161-byte draft. The only changes add 0≤p to the smaller-order error hypothesis and explicitly prove the global order-at-most-one-third estimate. Both are consistent with the argument above. The final statement matches the complete final proof.

The entire 4798-byte Fraction program was read. Its formal θ action correctly represents conjugation by e^{3w}; its ODE residual coefficients were independently recomputed, including the first formal coefficient −5/36. That formal check cannot select a dominant root. The actual selection and all tail bounds are the compact-integral proofs reviewed above.

The program was copied unchanged into the authorized review directory and independently executed once with the existing interpreter, -B, and -X utf8. All 277 checks passed, exit code 0. The complete replay JSON is byte-identical to the original; source and output hashes are recorded separately. No author file was overwritten. This is finite algebraic replay evidence, not a native or infinite-tail certificate.

No material mathematical gap was found in the complete ideal theorem or its precisely stated localized-symbol consequence. This audit neither verifies the pending actual D/Q assembly nor proves the final actual completed contrast or the original unrestricted obstacle uniqueness Goal.
