# Two sound-soft balls: complete candidate computer-assisted proof of a physical critical circle

Scope/status: this is an author-side, reproducible integer-interval certificate for an intermediate physical statement. It is NOT a same-far-field obstacle counterexample and does NOT resolve either alternative of ORIGINAL_PROBLEM.md. Independent Rethlas review is pending in the parent task. No Lean verification is claimed. The earlier N64 enclosure failure and the N80 pre-audit output are retained; only the final `certificate_output.txt` corresponds to the corrected final code.

## Exact statement

Let g0=2710564338967/10^12 and m0=7894904058377/10^13. There exist real parameters

    |g−g0| ≤ 1/100000,       |μ−m0| ≤ 1/100000,

such that the unique physical total field for coefficient-one exp(i z), k=1, and

    D_g = B_3(0) ∪ B_3((6+g)e_z)

has ∂νU=0 at every point of the latitude circle on the first ball with xhat·e_z=μ. The normal points from the obstacle into its exterior. The two balls are disjoint since g>0. Their union is bounded and open with real-analytic boundary, and its exterior is connected. The circle is nondegenerate since −1<μ<1. Since the Dirichlet trace U is identically zero, the tangential derivatives also vanish on this circle, so the full spatial gradient vanishes there.

For any already fixed original k>0 and d∈S², rotate e_z to d and divide every length by k. The obstacle is B_(3/k)(0)∪B_(3/k)(((6+g)/k)d). Composing the normalized solution with k times the inverse rotation gives incident exp(ik X·d), still with coefficient one; its normal derivative is k times the normalized derivative. Thus the same critical-circle assertion holds for the original fixed k,d.

## 1. Exact multiple-scattering equation

Use φ_l(μ)=sqrt(2l+1)P_l(μ), an orthonormal basis of H=L²([-1,1],dμ/2). Write H⊕H with its Hilbert direct-sum norm. For a source ball of radius a=3 centered at c_j, a boundary coefficient sequence β_j generates its outgoing field

    (S_j β_j)(X)=Σ_(l≥0) β_jl sqrt(2l+1) h_l(r_j)/h_l(a) P_l(μ_j),

where h_l=h_l^(1), r_j=|X−c_j| and μ_j=(X−c_j)·e_z/r_j. For r_j>a, the series converges locally uniformly for β_j∈ℓ², with differentiated convergence away from the sphere; the estimates below prove this directly. Let K_ij map this outgoing field to the other ball's boundary and let K have these two off-diagonal blocks and zero diagonal.

The exact boundary equation is

    Aβ=f,     A=I+K,
    f_(0,l)=−sqrt(2l+1)i^l j_l(3),
    f_(1,l)=−exp(iR)sqrt(2l+1)i^l j_l(3),       R=6+g.             (1)

Once A is proved invertible, this equation yields the physical solution. Indeed K maps ℓ² data to analytic boundary data since the closed balls are separated. Thus β=f−Kβ is analytic, the reconstructed sum has the required smooth traces, satisfies Helmholtz and the outgoing condition, and has Dirichlet total trace zero. The outgoing condition can also be checked directly: for any fixed r_*>a, the absolute polynomial bound used in (6) dominates r exp(−ir)S_j and its radial-polynomial derivatives for every r≥r_* by summable terms C(r_*)|β_jl|sqrt(2l+1)(l+1)(a/r_*)^l. The finite Hankel polynomial then gives ∂_r S_j−iS_j=O(r^(−2)) uniformly in angle. Translation of the fixed center preserves the Sommerfeld condition. Uniqueness of the exterior outgoing Dirichlet problem identifies the resulting total field with the physical field. Axial symmetry also follows from uniqueness (or directly from this construction).

## 2. Exact finite entries, without quadrature

Let P_N project each block to l=0,…,N. Put A_N=I+P_NKP_N, understood as the identity on the infinite complement. Only its 2(N+1) square finite block needs inversion.

When the source center is above the target center, its matrix entry in the normalized basis is

    T_nl(R)=sqrt((2n+1)(2l+1)) i^(n−l) (−1)^(n+l) j_n(3)/h_l(3)
             ×Σ_p (2p+1)i^p W(n,l,p) h_p(R),                  (2)

where p=|n−l|,|n−l|+2,…,n+l and, with s=(n+l+p)/2,

    W(n,l,p)=(s!)²(2s−2n)!(2s−2l)!(2s−2p)!
             /[(s−n)!²(s−l)!²(s−p)!²(2s+1)!].                (3)

This is the square of the all-zero Wigner 3j symbol. Reversing source/target direction multiplies the entry by (−1)^(n+l).

For completeness, (2) is the scalar outgoing-to-regular addition theorem specialized to azimuthal orders zero and translation vector −Re_z, followed by division by h_l(3) and multiplication by j_n(3). In Dufva–Sarvas–Sten, PIER B 4 (2008), equation (49) gives the general coefficient as a finite sum of an outgoing spherical harmonic at the translation vector times the integral of three harmonics. Substitute Y_l0=sqrt((2l+1)/(4π))P_l, and use ∫_(−1)^1 P_nP_lP_p=2W(n,l,p). The factor at translation −Re_z is P_p(−1)=(−1)^p=(−1)^(n+l), and (−i)^(l−n−p)=i^(n−l+p), giving (2). DLMF 34.3.5 gives (3). Thus the finite matrix used for certification has no numerical integration error.

Differentiating (2) in R replaces h_p(R) by h_p'(R); a and the other factors are constant. The opposite parity relation is unchanged. All these derivatives are included by the interval program.

### All-degree normalization and independent differential identity

There is no truncation or fitted coefficient in (2). The exact Legendre product is

    P_n(t)P_l(t)=Σ_p(2p+1)W(n,l,p)P_p(t),

and orthogonality gives ∫_(−1)^1 P_nP_lP_p dt=2W(n,l,p). These are DLMF 34.3.19 and 34.3.21. Equivalently, the all-zero spherical Gaunt integral is

    ∫_(S²)Y_l0 Y_n0 Y_p0 dΩ
      =sqrt((2l+1)(2n+1)(2p+1)/(4π)) W(n,l,p).

In the scalar addition coefficient, 4π times this integral times Y_p0(−e_z) equals

    sqrt((2l+1)(2n+1))(2p+1)(−1)^p W(n,l,p).

Together with the factor (−i)^(l−n−p)=i^(n−l+p) and the parity p≡n+l mod2, this gives exactly (2), for every nonnegative n,l. The finite support follows from the triangle and parity conditions, not from neglecting higher terms.

An independent all-degree differential form explains the signs. Put H_l(X)=|X|^l P_l(z/|X|), a homogeneous harmonic polynomial, and write P_l(t)=Σ_j c_lj t^(l−2j). For a radial smooth f away from zero, harmonicity cancels the trace contractions in its l-fold chain rule and gives the Hobson identity

    H_l(∇)f(r)=H_l(X)(r^(−1)∂_r)^l f(r).

One can see the cancellation directly by writing f(r)=F(r²): the term with no contracted indices is 2^l H_l(X)F^(l)(r²); every contracted term is a derivative of ΔH_l=0. This proves the identity for arbitrary smooth radial f locally away from r=0. The Rayleigh identity h_l(r)=r^l(−r^(−1)∂_r)^l h_0(r), obtained by induction from the spherical Hankel derivative recurrence, implies

    H_l(∇)h_0(r)=(−1)^l h_l(r)P_l(z/r).

For a source at Re_z, ∂_R=−∂_z and Δh_0=−h_0 away from the source. As H_l(∇)=Σ_j c_lj ∂_z^(l−2j)Δ^j, it follows that

    h_l(|X−Re_z|)P_l((z−R)/|X−Re_z|)
       =L_l(∂_R)h_0(|X−Re_z|),
    L_l(D)=Σ_j c_lj(−1)^j D^(l−2j).

The scalar monopole addition theorem is

    h_0(|X−Re_z|)=Σ_n(2n+1)j_n(r)h_n(R)P_n(μ),  r<R.

Apply the finite-order operator L_l to this locally convergent expansion. Its normalized trace coefficient is sqrt((2l+1)(2n+1))j_n(3)L_l(∂_R)h_n(R)/h_l(3). It equals (2) by uniqueness of the regular spherical expansion. Thus the Wigner formula and the all-degree differential representation agree analytically, independently of the numerical Gauss comparisons.

## 3. Universal radial and operator-tail estimates

The exact positive identity

    |h_l(x)|²=Σ_(n=0)^l [(2n)!(l+n)!/(2^(2n)(n!)²(l−n)!)] x^(−2n−2)   (4)

holds for real x>0. Consequently |h_l(x)| is decreasing in x, and

    |h_l(a)|≥(2l−1)!!/a^(l+1).                                  (5)

The finite polynomial formula for h_l has coefficients

    a_n(l)=(l+n)!/[2^n n!(l−n)!].

For t=0,…,l, a_(l−t)(l)/a_l(l) equals

    (1/t!) ∏_(j=0)^(t−1) [2(l−j)/(2l−j)] ≤ 1/t!.

Taking absolute values in that polynomial and using (5) therefore gives, for 0<a<s,

    |h_l(s)/h_l(a)| ≤ exp(s)(a/s)^(l+1).                         (6)

Let the minimum parameter-box separation be Rmin. Define once and for all

    b=87/20=4.35,       s=Rmin−3,       s_aux=Rmin−b.

Throughout the certified box, 3<b<R−3, s<6 and s_aux<5. For any target sphere whose minimum distance from the source center is s_*, the squared norm of the lth transferred normalized basis vector is bounded by

    (2l+1)|h_l(s_*)/h_l(3)|².                                  (7)

This follows directly from |P_l|≤1, radial monotonicity, and integration with measure dμ/2. Summing (7) gives a Hilbert-Schmidt operator bound. In particular, for transfer B to the auxiliary target sphere of radius b, the script proves B_HS<3 by exact rational evaluation of (4) for l=0,…,40, followed by the tail bound (6) with exp(s_aux)<3^5. This treats the whole source coefficient space, not only retained modes.

The regular spherical Bessel series is

    j_l(t)=t^l/(2l+1)!! × [1−t²/(2(2l+3))+…].

For l>N, both t=3 and t=b have decreasing alternating terms. Let

    γ=1−b²/[2(2N+5)]>0,       ρ=3/b=20/29.

It follows that j_l(b)≥γ b^l/(2l+1)!! and 0<j_l(3)≤3^l/(2l+1)!!. The lth regular coefficient at radius 3 is therefore at most γ^(−1)ρ^l times its coefficient at radius b. Hence

    ||(I−P_N)K|| ≤ ε_out := 3 ρ^(N+1)/γ.                       (8)

Only high regular modes are divided by j_l(b); no assumption about low-mode zeros of j_l(b) is made. This argument is first valid for finite source data and extends by the Hilbert-Schmidt bounds.

Also (6)–(7) imply

    ||K(I−P_N)|| ≤ ε_in
       :=3^6 (3/s) sqrt[Σ_(l>N)(2l+1)(3/s)^(2l)].              (9)

The norm of the off-diagonal two-block operator is the maximum of the two block norms. Thus no extra factor two is needed in (8) or (9). Splitting K−P_NKP_N=(I−P_N)K+P_NK(I−P_N) yields

    ||K−P_NKP_N||≤ε_K:=ε_out+ε_in.                            (10)

## 4. Finite inverse, full solution and its error

The final interval run uses N=80 and proves uniformly over the exact R interval that the finite matrix is invertible and

    ||A_N^(-1)||_2 < 16,       ||β_N||_2<2,                    (11)

where β_N=A_N^(-1)P_N f, embedded by zero on the complement. The same inverse bound holds after the identity complement is added.

The exact arithmetic also proves 16ε_K<1. By the Banach perturbation lemma, A=I+K is invertible and

    ||A^(-1)||≤16/(1−16ε_K).                                  (12)

For t_l=(2l+1)3^(2l)/[(2l+1)!!]²,

    t_(l+1)/t_l =9/[(2l+1)(2l+3)].

The plane-wave coefficient tail consequently satisfies

    ||(I−P_N)f|| ≤ ε_f
       :=sqrt[2 t_(N+1)/(1−9/((2N+3)(2N+5)))].               (13)

The residual of β_N in the complete equation is confined to the omitted output modes, with norm at most 2ε_out+ε_f. Thus

    ||β−β_N||≤δ_β:=16(2ε_out+ε_f)/(1−16ε_K).                 (14)

The exact run checks ||β||≤2+δ_β<3.

## 5. Pointwise normal-derivative error, including the self DN tail

Define

    D_l=i/[9 j_l(3)h_l(3)].

For l≥1 the alternating series gives j_l(3)≥[1−9/(2(2l+3))]3^l/(2l+1)!!>0. The interval Taylor computation separately proves j_0(3)>1/24 (equivalently sin3>1/8). Thus none of these denominators vanishes.

Write the regular exciting field on the first ball as w=p+S_1β_1. Its lth regular radial coefficient is α_l and the first boundary equation gives β_(0,l)=−α_l j_l(3). The Wronskian identity j_l h_l'−j_l'h_l=i/9 then gives the exact physical normal coefficient

    q_l = α_l[j_l'(3)−j_l(3)h_l'(3)/h_l(3)] =D_l β_(0,l).      (15)

This is an equality for the genuine full solution. Define the finite comparison function

    q_N(R,μ)=Σ_(l=0)^N D_l (β_N)_(0,l) φ_l(μ).                 (16)

For γ_l=1−9/[2(2l+3)] and l≥1, |D_l|≤(2l+1)/(3γ_l), while |D_0|=1/sin3<8. Therefore, uniformly for real μ∈[−1,1],

    κ_N²=64+Σ_(l=1)^N (2l+1)^3/(9γ_l²)

bounds the squared norm of the retained point-evaluation functional in (16). The low-mode physical error is at most κ_N δ_β.

For the true exciting field, its auxiliary-sphere trace norm is ≤1+||B||·||β_1||<10. Let c_l=α_l j_l(b) denote its normalized auxiliary trace coefficients. By (5) and the lower bound for j_l(b), the factor mapping c_l to q_l has magnitude at most

    (2l+1)ρ^l/(3γ).

Cauchy–Schwarz, including |φ_l(μ)|≤sqrt(2l+1), proves the high normal-derivative tail bound

    |Σ_(l>N)q_l φ_l(μ)|
       ≤10/(3γ) sqrt[Σ_(l>N)(2l+1)^3 ρ^(2l)].                 (17)

Combining (14), (16), and (17), the script proves by exact integer/rational inequalities the uniform bound

    |q_physical(R,μ)−q_N(R,μ)| < 1/10000000.                  (18)

Its computed upper enclosure is about 2.866×10^(−8), with deliberate slack to 10^(−7). Equation (17) is essential: a mere L² boundary-trace error would not control pointwise self-normal differentiation.

All polynomially weighted geometric tails in this proof are computed as exact rational infinite sums. For an integer power p, Newton's finite-difference identity for the polynomial (2(N+1+j)+1)^p gives

    Σ_(l>N)(2l+1)^p t^l
      = t^(N+1) Σ_(k=0)^p [Δ^k((2(N+1+j)+1)^p)|_(j=0)] t^k/(1−t)^(k+1).

This is the `exact_tail_sums` routine. There is no finite-tail substitution in (8)–(18).

## 6. How the finite arithmetic is certified

`dyadic_interval.py` represents a real interval by integer endpoints divided by Q=2^1024. Addition/subtraction are exact; multiplication and division use integer floor/ceiling outward rounding; square roots use integer `isqrt` bounds. Complex intervals are rectangular pairs with the usual outward operations. No NumPy floating result is trusted as a function enclosure.

For exp(ix), the exact dyadic midpoint is evaluated with 180 Taylor terms. The absolute remainder is bounded by 3^10·10^181/181!, since |x|≤10 and e<3; this bound is constructed as one exact Fraction before conversion to the interval. Sine and cosine at other points of the real interval differ from their midpoint values by at most the interval radius, which is added. Hankel functions and derivatives then follow from their exact initial formulas and three-term recurrence. Spherical j_l(3) uses its power series through term 120 and a symmetric bound by the first omitted term. The remaining alternating tail is decreasing. All factorial ratios in (2)–(3) are exact Fractions; square-root normalization factors are enclosed by integer square roots.

NumPy supplies only approximate inverse and solution vectors. Every such floating entry is converted to its exact dyadic value; the code asserts exact representability of the inverse entries. Let Rhat be that point matrix and let [A_N] enclose the full parameter interval. Every entry of E=I−Rhat[A_N] is enclosed using sums of raw integer products before the final outward division. The program checks ||E||_∞<1 and ||E||_F<1 (using complex absolute-value upper bounds |Re|+|Im|). It also encloses ||Rhat||_F. Thus

    ||A_N^(-1)||_2 ≤ ||Rhat||_F/(1−||E||_F).

For a solution enclosure around any approximate vector x0, let d bound |Rhat(f−A_Nx0)| componentwise and let Eabs bound the complex entry magnitudes. The error is bounded componentwise by

    Σ_(j=0)^23 Eabs^j d + e^24 ||d||_∞/(1−e)·1,
    e=||Eabs||_∞<1.

All these are outward integer operations. This is a genuine Neumann enclosure of the entire finite solution, not a residual-only assertion.

The derivative β_N' is enclosed with the same validated inverse by solving

    A_N β_N' = f'−A_N'β_N.

Differentiating (16) then supplies interval enclosures of q_N,R and q_N,μ over the whole parameter rectangle. The Legendre and derivative recurrences are intersected with their valid bounds |P_l|≤1 and |P_l'|≤l(l+1)/2 on [−1,1]. The center q_N has its own point-parameter interval computation.

The old N64 failed attempt used a wider rectangle and could not bound the finite Jacobian tightly enough. During author-side audit, the initial N80 scalar κ_0² bound was corrected from 64/9 to 64; the final code adds the explicit j_0(3)>1/24 check and was rerun. The final output, not `certificate_output_N80_pre_audit.txt`, is the audit object. The final program explicitly asserts positive γ, 16ε_K<1, positive rectangle half-width, the real/geometry domain restrictions, c<1, and nonzero dyadic determinant of C0. The two JSON files `certificate_core_exact.json` and `certificate_tail_exact.json` record the raw integer interval endpoints and denominator 2^1024 for the core inequalities; decimal displays in the terminal are for readability only.

## 7. Brouwer enclosure of a genuine physical zero

Let X=[g0−ε,g0+ε]×[m0−ε,m0+ε], ε=10^(−5), and F_N=(Re q_N,Im q_N). The program chooses a real dyadic point matrix C0 from a floating inverse of the midpoint finite Jacobian. It then encloses the whole matrix I−C0 DF_N(X) using integer intervals, with row-sum norm c<0.079. Let F=(Re q_physical,Im q_physical).

For x∈X, the mean-value estimate for F_N and the uniform physical error (18) give, componentwise,

    |[x−C0F(x)]_i−[x_center]_i|
       ≤ |[C0F_N(x_center)]_i| + c ε
         +10^(−7) Σ_j |(C0)_ij|.                              (19)

The final code proves both right-hand sides strictly below ε; their displayed upper enclosures are approximately 1.410×10^(−6) and 8.603×10^(−7). Thus the continuous map T(x)=x−C0F(x) maps X into itself. Continuity follows from the uniform inverse construction and the convergent analytic multipole reconstruction. Brouwer's fixed-point theorem gives x*∈X with C0F(x*)=0.

C0 is nonsingular: since ||I−C0DF_N(x)||_∞≤c<1, C0DF_N(x) is invertible at every x∈X, so C0 is invertible. Therefore F(x*)=0. By axial symmetry this is the claimed whole latitude circle of genuine physical boundary critical points. Notice that no physical Jacobian or higher normal derivative was substituted by a finite approximation in this existence argument; only the full uniform function error (18) is needed.

## 8. Source basis and verification boundary

Primary sources actually opened/read in this new branch:

- Dufva, Sarvas and Sten, PIER B 4 (2008), 79–99, DOI 10.2528/PIERB07121203. Publisher full PDF https://www.jpier.org/ac_api/download.php?id=07121203, specifically scalar definitions and Section 4, equations (41), (46)–(49), pages 86–89. Equation (49) supports the exact finite translation identity; this source supplies no critical-circle theorem.
- NIST DLMF https://dlmf.nist.gov/34.3, especially 34.3.5 (all-zero 3j factorial formula) and the Gaunt/Legendre relations.
- NIST DLMF https://dlmf.nist.gov/10.53, spherical Bessel power series.
- The exact identities already independently read in the immediately preceding sphere branch are DLMF 10.49.1, 10.49.6, 10.49.17–18, 10.50.1 and 10.60.7. That frozen branch was not modified.

Only these exact special-function identities, standard orthogonal-expansion facts, the elementary Banach perturbation lemma, and Brouwer's fixed-point theorem are external analytic ingredients. The existence of a critical circle is a new scoped conclusion of the present candidate certificate. Independent verification must audit both this proof and the two integer-interval scripts with their actual final output.

No obstacle with equal far-field data to a distinct obstacle has been constructed here. In particular, a critical circle by itself does not prove that a second real zero surface exists or can be used as a new sound-soft boundary.


