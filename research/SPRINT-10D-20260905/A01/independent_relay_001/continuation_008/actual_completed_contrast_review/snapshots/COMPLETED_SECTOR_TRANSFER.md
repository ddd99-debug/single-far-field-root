# Exact completed-sector transfer and a distribution-free resolvent estimate

Author: /root/azimuthal_audit, GPT-6 Astra/ultra. New bounded interface proof, independent of the pending ideal cubic Watson calculation and of the final actual-contrast assembly. No native verification is a premise or was initiated by this worker.

This proof treats the exact Gegenbauer output operator on a completed product. It establishes a complex-sector pure-exponential multiplier, its relative action on an entire sublinear factor with a zero-free logarithmic-derivative bound, and an absolute bound for arbitrary sublinear remainders. It does not establish those zero-free sector hypotheses for a particular physical factor or prove a final defect asymptotic.

## 1. Operator and parameter domains

Let C_n(t)=C_n^{3/2}(t)=P_{n+1}'(t). If f is entire of exponential type, write its Gegenbauer expansion f=Σ_{n≥0}f_n^G C_n and define

    S_s f=Σ_{n≥0}s^{n+2}f_n^G C_n,  0<s≤1.       (1.1)

All series below converge normally on compact subsets of the complex t plane. Fix I=[s_0,s_1] with 0<s_0≤s_1≤1. Constants may depend on I; nothing is asserted uniformly as s_0→0.

For a relative multiplier estimate, fix a complex disk |w−w_0|≤R and a closed angular sector Σ_+ such that for a constant c>0,

    Re(wt)≥c|t|  whenever |w−w_0|≤R and t∈Σ_+.   (1.2)

The intended choices w_0=−iz with z>0 and t near the positive imaginary ray satisfy this after choosing a sufficiently small fixed disk and sector. A smaller closed sector Σ is assumed to lie strictly inside Σ_+. This margin will be used for short complex translations, not suppressed in a limiting argument. One may use a slightly larger disk/sector when Cauchy derivative estimates are needed.

The elementary entire class E_σ below means |G(z)|≤C exp(A(1+|z|)^σ) on the full complex plane, with fixed 0<σ<1. This is a global entire hypothesis, not merely a bound on one ray.

## 2. Exact pure-exponential coefficients

The norm and weighted Rodrigues identities are

    ∫_{−1}^1(1−v²)C_n(v)²dv=2(n+1)(n+2)/(2n+3),
    (1−v²)C_n(v)
      =[(-1)^n(n+2)/(2^{n+1}n!)] ∂_v^n(1−v²)^{n+1}.          (2.1)

For completeness the Rodrigues polynomial has degree n, is orthogonal to lower degrees after n integrations by parts, and has leading coefficient 2^n(3/2)_n/n!, which identifies it with C_n. The norm follows by integration by parts in the Legendre equation for P_{n+1}, together with its normalization ∫P_{n+1}²=2/(2n+3).

Integrating e^{wv} against (2.1), expanding the remaining even exponential terms, and using the beta integral yields exactly

    (e^{wt})_n^G
      =w^n/[2^n(3/2)_n] 0F1(;n+5/2;w²/4).       (2.2)

Indeed ∫_{−1}^1e^{wv}(1−v²)^{n+1}dv equals B(1/2,n+2) times that 0F1 series; the constants in (2.1) and its norm reduce to 1/[2^n(3/2)_n]. This is an exact coefficient identity for every complex w, including w=0, with no large-degree approximation.

Let

    σ_w(x)=x^{3/2} Σ_{m≥1}(w²/4)^m(1−x)^{m−1}/[m!(m−1)!],
    dν(v)=(1/2)(1−v)^{−1/2}dv,  0≤v≤1,
    dμ(u)=(2/π)sqrt(1−u²)du,  −1≤u≤1,
    Φ(Q)=(Q²+4Q+2)e^Q/2.                        (2.3)

The series for σ_w converges uniformly for x∈[0,1] and w in any compact set. In particular |σ_w(x)|≤C on such a set. The beta identity proves

    0F1(;n+5/2;w²/4)=1+∫_0^1σ_w(x)x^n dx.       (2.4)

The measure ν has moments (1)_n/(3/2)_n. Since (3)_n/(1)_n=(n+1)(n+2)/2, summing the exact coefficients produces Φ, not just its leading monomial.

The complete Gegenbauer angular integral is

    C_n(t)=(3)_n/n! ∫[t+u sqrt(t²−1)]^n dμ(u).   (2.5)

It follows either by expanding the even moments (1/2)_r/(2)_r or by summing its generating function, which is (1−2tz+z²)^{−3/2}. The result is independent of the square-root sign, by u→−u.

Combining (2.2)–(2.5) gives the exact compact integral

    S_s(e^{w·})(t)/s²
      =∫∫ [Φ(Z_u v)+∫_0^1σ_w(x)Φ(Z_u v x)dx]dν(v)dμ(u),
    Z_u=sw[t+u sqrt(t²−1)]/2.                   (2.6)

All exchanges are justified first by absolute uniform convergence on compact w,t sets, then by the identities above. For example (2.2) is bounded on compact w sets by C|w|^n/[2^n(3/2)_n], which dominates the geometric growth of (2.5) on compact t sets. Thus (2.6) includes the full infinite spectrum and every lower angular term.

## 3. Uniform holomorphic multiplier in an amplifying sector

Define

    M_{s,t}(w)=S_s(e^{w·})(t)/[s²e^{swt}].        (3.1)

For each fixed s,t this is entire in w. Under (1.2), uniformly for s∈I, w in the fixed disk, and t∈Σ_+ with |t|→∞,

    M_{s,t}(w)=1+O(|t|^{-1}).                    (3.2)

Here is a direct endpoint proof. Put Z=swt. Then Re Z≥c_1|t| and |Z| is bounded above and below by positive multiples of |t|. For |t|>2 choose sqrt(t²−1)=t sqrt(1−t^{−2}); uniformly in u,

    Z_u=Z(1+u)/2+O(|t|^{-1}).                   (3.3)

In the part of (2.6) without x, substitute u=1−2p and v=1−q. The combined measures and the factor 1/2 in Φ give

    (2/π)∫_0^1∫_0^1 p^{1/2}(1−p)^{1/2}q^{−1/2}
                         (Q²+4Q+2)e^{Q−Z}dpdq,              (3.4)

where Q=Z(1−p)(1−q)+O(|t|^{-1}). The error is uniform on the full square. The quadratic term with that O(|t|^{-1}) perturbation omitted is

    (2/π)Z²∫∫p^{1/2}q^{−1/2}(1−p)^{5/2}(1−q)²
                                      e^{−Z(p+q−pq)}dpdq.   (3.5)

It equals 1+O(|Z|^{-1}) uniformly in the present complex right-half-plane sector. To see this without a complex Poisson absolute-value argument, replace the two bounded endpoint factors by 1 and p+q−pq by p+q. The endpoint-factor errors are bounded by C(p+q). For the exponential error use

    |e^{−Z(p+q−pq)}−e^{−Z(p+q)}|
       ≤|Z|pq e^{−(Re Z)(p+q)/2},               (3.6)

since p+q−θpq≥(p+q)/2 on the entire square for 0≤θ≤1. All resulting gamma-type integrals give O(|Z|^{-1}) after multiplication by Z². Extending the two separated integrals from [0,1] to [0,∞) changes them exponentially little. Their exact main value is

    (2/π)Z²[Γ(3/2)Z^{−3/2}][Γ(1/2)Z^{−1/2}]=1,             (3.7)

with the principal powers in Re Z>0.

The lower terms 4Q+2 in (3.4) give O(|Z|^{-1}) and O(|Z|^{-2}). The perturbation in Q from (3.3) changes its exponential by O(|t|^{-1}) and its polynomial by at most C(|Z|+1)|t|^{-1}; the same full-square bounds show a total O(|t|^{-1}) error. These estimates cover the entire p,q domain, including the part away from its dominant corner.

For the x part of (2.6), boundedness of σ_w and (3.3) give the normalized exponential bound

    |e^{Z_u v x−Z}|
      ≤C exp{−(Re Z)[1−x(1−p)(1−q)]}.

The bracket is at least [(1−x)+p+q]/3: it is separately at least each of the three summands, so it is at least their average. Integrating the weights p^{1/2}, q^{−1/2}, and the bounded x density supplies O(|Z|^{-3}), while the polynomial in Φ costs at most O(|Z|²). Thus the complete x contribution is O(|Z|^{-1}). This proves (3.2) with no discarded infinite tail.

Because M is holomorphic in w and (3.2) holds on a fixed larger disk, all fixed w derivatives of M−1 are also O(|t|^{-1}) on a smaller disk, with the usual Cauchy constants. In particular the estimate is a uniform analytic multiplier estimate, not merely pointwise asymptotics at real w.

## 4. A pure-exponential absolute bound for both carrier signs

There is also an unconditional bound without (1.2). For w in any fixed compact subset of C, s∈I, and all complex t,

    |S_s(e^{w·})(t)|
       ≤C(1+|t|)² exp(max{0,Re(swt)}).          (4.1)

For large |t|, (3.3) holds uniformly on the whole complex plane with the branch asymptotic to t. Each exponent in (2.6) is θswt+O(|t|^{-1}) for a real θ∈[0,1]. Its real part is therefore at most max{0,Re(swt)}+C|t|^{-1}. The polynomial Φ has size at most C(1+|t|)², the two probability measures have finite mass, and σ_w has a uniform L¹ bound. Bounded t is covered by compact convergence of the exact kernel. This proves (4.1).

The maximum with zero is essential in the claimed domain. We do not extend (3.2) to a sector where Re(wt) is negative. The estimate (4.1) is sufficient for arbitrary small-order remainder factors with either carrier sign.

## 5. Entire sublinear functions and the exact resolvent

For G∈E_σ define its Borel transform and translated resolvent by

    BG(ζ)=Σ_{n≥0}G^{(n)}(0)ζ^{−n−1},
    R_ζG(z)=Σ_{n≥0}G^{(n)}(z)ζ^{−n−1},  ζ≠0.  (5.1)

Both series converge normally on compact subsets of ζ≠0 (and compact z sets for the second). Indeed global order below one implies, for every ε>0, |G(z)|≤C_εe^{ε|z|}; Cauchy estimates on a circle of radius n/ε give |G^{(n)}(z)|≤C_ε' e^{ε|z|}sqrt(n+1)ε^n. Since ε is arbitrary, the derivative sequence has zero geometric growth rate.

The exact contour and ray formulas are

    G(z)=(1/(2πi))∮_{|ζ|=r} BG(ζ)e^{ζz}dζ,
    R_ζG(z)=∫_{0}^{∞e^{−i arg ζ}}e^{−ζu}G(z+u)du.            (5.2)

The first follows by multiplying absolutely convergent series. For the second, the global sublinear bound gives absolute convergence on that ray. The derivative estimate just given, with ε sufficiently smaller than |ζ|, permits termwise integration of the Taylor series of G(z+u); ∫e^{−ζu}u^n du=n!/ζ^{n+1}. Thus the ray integral equals (5.1), independently of the representation of arg ζ. No sector assumption is needed for these identities.

Suppose now that G is zero-free for sufficiently large z in the slightly larger sector Σ_+, and that, for some 0<ρ<1,

    |G'(z)/G(z)|≤C|z|^{ρ−1}                    (5.3)

there, uniformly on the sector. Such a bound must come from the actual factor's sector analysis; it is not a consequence of global order alone. A differentiated uniform nonzero unique-root asymptotic is one sufficient way to verify it.

On a fixed circle |ζ|=r_0>0, uniformly for z in the smaller sector Σ and |z|→∞,

    |R_ζG(z)/G(z)|≤C_{r_0},
    R_ζG(z)/G(z)=1/ζ+O(|z|^{ρ−1}).              (5.4)

Here are the whole-path estimates. Choose h>0 so small that the disk |u|≤h|z| about z stays inside Σ_+ and has |z+u| comparable with |z|. This is possible precisely because Σ has a fixed angular margin. On every initial ray segment of that length, integration of G'/G gives

    |G(z+u)/G(z)|≤exp(C|z|^{ρ−1}|u|),
    |G(z+u)/G(z)−1|
       ≤C|z|^{ρ−1}|u|exp(C|z|^{ρ−1}|u|).       (5.5)

The zero-free hypothesis ensures this integration is valid throughout that short segment. Multiplication by exp(−r_0|u|) and integration prove a uniform bound and an O(|z|^{ρ−1}) difference from the constant resolvent on the short part.

For the long part, a lower bound for G(z) follows from (5.3), rather than being left implicit. On a sufficiently large fixed-radius arc in Σ_+, G has a positive minimum modulus. Integrating (5.3) along radial segments gives |G(z)|≥c exp(−C|z|^ρ) in the smaller sector. The global E_σ upper bound then gives, for |u|≥h|z|,

    |G(z+u)/G(z)|≤C exp(C'|u|^σ+C''|u|^ρ).

The right side is subexponential in |u| and is absorbed by exp(−r_0|u|/2) after multiplication by the ray's exp(−r_0|u|), once |z| is large enough. The resulting long tail is O(exp(−c|z|)). The same holds for the omitted long part of the constant resolvent integral. This proves both estimates in (5.4). The infinite ray need not stay in Σ_+; only its explicitly short segment does.

Consequently, if m is analytic on a disk containing |ζ|≤r_0 and ||m||≤M there, the exact analytic multiplier action

    m(∂)G(z):=(1/(2πi))∮_{|ζ|=r_0}m(ζ)R_ζG(z)dζ
             =Σ_{n≥0}m_nG^{(n)}(z)             (5.6)

satisfies

    |m(∂)G(z)|≤C M|G(z)|,
    m(∂)G(z)/G(z)=m(0)+O(M|z|^{ρ−1}).          (5.7)

This is a uniform relative bound for a whole bounded analytic multiplier, not a finite Taylor truncation. Normal convergence of (5.1) and of the Taylor series of m on a smaller circle justifies (5.6).

## 6. Exact action on a completed product

For any entire G of global order below one, the exact identity is

    S_s[e^{w_0·}G](t)
       =s²e^{sw_0t} M_{s,t}(w_0+∂)G(st).       (6.1)

The meaning of the right side is (5.6), with m(ζ)=M_{s,t}(w_0+ζ). To verify it, insert the Borel contour for G into the completed input e^{w_0z}G(z). The exact pure-exponential series permits interchange with S_s on that fixed compact ζ circle, giving

    s²e^{sw_0t}(1/(2πi))∮ BG(ζ)e^{sζt}M_{s,t}(w_0+ζ)dζ.

Expanding the analytic multiplier on a smaller circle makes the contour of ζ^n BG(ζ)e^{sζt} equal G^{(n)}(st). This proves (6.1). The multiplication is completed before S_s acts; (6.1) is not a claim that S_s factors into two independent transfers.

Assume (1.2), the sector margin, and the actual G hypotheses (5.3) with its global E_σ bound. Fix r_0<R. Equations (3.2), (5.7) and (6.1) yield the uniform relative theorem

    S_s[e^{w_0·}G](t)
       =s²e^{sw_0t}G(st)[1+O(|t|^{-1})],        (6.2)

for s∈I and t in Σ. Indeed apply the first estimate of (5.7) to m=M−1, whose whole circle norm is O(|t|^{-1}). A slightly stronger recorded identity is

    S_s[e^{w_0·}G](t)/(s²e^{sw_0t}G(st))
       =M_{s,t}(w_0)+O(|t|^{ρ−2}),              (6.3)

by the second estimate of (5.7) applied to the same m. The scale st has the same angular sector and comparable modulus uniformly on I. These are full-product results, including all derivative orders in the multiplier and the complete translated resolvent tail.

Neither (6.2) nor (6.3) asserts the required nonzero/logarithmic-derivative properties for an as-yet unanalyzed cubic factor. Those hypotheses remain explicit interfaces to the separate ideal/actual sector proof.

## 7. Absolute completed bounds for arbitrary E_7 remainders

No lower bound, zero-free sector, or logarithmic-derivative estimate is needed for the following statement. Let G∈E_σ, 0<σ<1, and let w_0 range over any fixed compact subset of C. Then for s∈I and every complex t,

    |S_s[e^{w_0·}G](t)|
       ≤C(1+|t|)²
          exp(max{0,Re(sw_0t)}+C'(1+|t|)^σ).    (7.1)

The constants are uniform for any family G with uniform global E_σ constants.

To prove it, use the ray representation BG(ζ)=R_ζG(0). For r=|ζ|≤1, Young's elementary maximization bound A u^σ−ru/2≤C r^{−σ/(1−σ)} gives

    |BG(ζ)|≤(C/r)exp(C' r^{−σ/(1−σ)}).          (7.2)

In the exact completed Borel formula before normalization, choose the circle radius r_t=c_0(1+|t|)^{σ−1}, with any fixed sufficiently small c_0>0. All w_0+ζ stay in a fixed compact set. The pure bound (4.1) and

    max{0,Re(s(w_0+ζ)t)}
       ≤max{0,Re(sw_0t)}+s|ζ||t|

bound the integrand. The contour length cancels the 1/r_t in (7.2), and both r_t|t| and r_t^{−σ/(1−σ)} are O((1+|t|)^σ). This proves (7.1) without an absolute-value estimate on a complex Poisson tail.

For σ=1/7 the required contour radius is proportional to (1+|t|)^{−6/7}. The theorem applies to w_0=±izq with z in any fixed finite positive set and q in any compact [δ,1]. Multiplying G by a fixed polynomial preserves its E_σ class after adjusting constants, so polynomial carrier factors are also covered. Integration over a finite measure of carrier parameters is legitimate when the E_σ bounds and parameter ranges are uniform; it follows from the same entire-kernel bounds and finite total variation.

This absolute theorem controls an exact carrier times a small-order entire remainder. It does not silently replace an arbitrary standing function by a pure carrier, or show that multiplication and transfer preserve E_7 without the displayed carrier factor.

## 8. Scope and dependencies

The proof is self-contained at the level of entire functions, elementary beta integrals, and the exact derivative-Legendre definition of S_s. The exact pure kernel agrees with the complete geometric operator in the earlier localized-output proof; no numerical truncation or native verdict is used. The working actual-contrast file was read to determine the required interface, not accepted as a proved final asymptotic.

The unconditional conclusions are the pure-exponential analytic estimate (3.2), its both-sign bound (4.1), the resolvent estimates under the explicitly stated G hypotheses, the exact completed-product action (6.1), and the arbitrary E_σ completed bound (7.1). Relative transfer (6.2) requires the stated global entire and larger-sector zero-free logarithmic-derivative hypotheses. The separate ideal cubic Watson theorem, actual D/Q analysis, completed Mellin output integration, and final two-radius/# contrast have not been supplied by this interface alone. The original unrestricted fixed-plane obstacle uniqueness Goal remains unresolved.
