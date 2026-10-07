# Complete proof packet for fresh native verification M92


# Part 1: genuine physical critical circle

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



# Part 2: smooth second-wall phase obstruction

# Complete proof and the next-step physical diagnostic

## 0. Coordinate-invariant smooth-boundary version

We first prove the general smooth-wall assertion of STATEMENT.md. Let
y(s,z) be surface Fermi coordinates near p, with C given by s=0 and s the
signed surface-normal arclength to C. Write the exterior tubular coordinates
as x=y(s,z)+t nu(y(s,z)), t>=0. The Euclidean Laplacian has the form

 Delta=partial_t²+H_t partial_t+Delta_(Sigma_t),

where H_t=partial_t log J_t and J_t is the volume Jacobian of the normal
map. This identity follows from the block diagonal tubular metric and the
coordinate divergence formula for the Laplacian. The tangential metric on
Sigma_t is smooth in t; the symbols H_t and Delta_(Sigma_t) have real smooth
coefficients. At t=0, all tangential derivatives of U vanish because its
boundary trace vanishes identically. Consequently

 U_tt|_0=-H_0 q,
 U_ttt|_0=(H_0²-partial_t H_t|_0-k²)q-Delta_Sigma q.     (G1)

To obtain the second line, differentiate the PDE before restricting to0.
The t derivative of the tangential operator applied to U contributes zero
there because all tangential derivatives of the zero trace are zero. Its
remaining term is Delta_Sigma U_t=Delta_Sigma q. Formula(G1) needs no sign
convention for principal curvatures beyond the definition of H_t, and the
coefficient multiplying q is real. In particular it drops out on C.

As in Section1 below, F(t,s,z)=U(t,s,z)/t extends smoothly from t>0. Put
c(z)=q_s(0,z), which is nonzero after shrinking around p. Because q(0,z)=0
on the whole curve, the real function Re(F/c(z)) at t=0 has derivative1
in s and derivative0 in t. The real implicit function theorem with
parameters (t,z) represents all its nearby zeros by s=psi(t,z), with
psi(0,z)=0 and psi_t(0,z)=0. Write psi(t,z)=alpha(z)t²+O(t³), uniformly in
a smaller z interval, where alpha is real. Formula(G1) and the Taylor
expansion give

 F(t,psi(t,z),z)/c(z)
   =t²[alpha(z)-Delta_Sigma q(0,z)/(6c(z))]+O(t³).     (G2)

All terms proportional to q in(G1), and the term -H_0 t q/2 in F, have
order at least3 after substitution. The real part of(G2) is zero, while
its imaginary part has nonzero t² coefficient at p by hypothesis. By
continuity this coefficient stays bounded away from zero on a smaller z
interval, and smooth Taylor bounds are uniform there. Hence for all small
t>0 the imaginary part does not vanish on this entire real-zero graph.
Any complex zero would have to lie on it, a contradiction. This proves
absence of all other exterior zeros in a sufficiently small coordinate
product neighborhood. The smooth extension used for the implicit function
theorem, if desired, is not required to solve the PDE at negative t.

The conclusion is a local necessary-condition test on a candidate zero wall,
not a global uniqueness theorem. In particular the vanishing of the phase
quantity would leave this test inconclusive; it would not construct another
wall. At an actual simple transverse intersection curve of two zero walls,
the absence conclusion shows that this quantity must vanish wherever both
walls would supply exterior zeros in the neighborhood covered by the
statement. No assertion is made about an unexposed wall hidden entirely on
the other side or about a critical curve whose transverse derivative c is0.

## 1. Normal expansion with all coefficients fixed

Put t=r-a. Since U(a,mu)=0 identically, its tangential derivatives vanish
on that whole local spherical patch. The stated PDE gives

 U_rr(a,mu)=-2q(mu)/a.

Differentiate the PDE once in r before setting r=a. The derivative of
2U_r/r is 2U_rr/r-2U_r/r², and the derivative of r^(-2)L_mu U is
r^(-2)L_mu U_r-2r^(-3)L_mu U. Substituting the boundary identities gives

 U_rrr(a,mu)=(6/a²-k²)q(mu)-L_mu q(mu)/a².

The quotient F(t,mu)=U(a+t,mu)/t for t>0 extends smoothly to t=0 by

 F(t,mu)=integral_0^1 U_r(a+s t,mu) ds.

Its one-sided Taylor expansion, locally uniform in mu with all needed
derivatives, is therefore

 F(t,mu)=q(mu)-t q(mu)/a
   +(t²/6)[(6/a²-k²)q(mu)-L_mu q(mu)/a²]+O(t³).       (1)

Only smoothness on the closed exterior side is used. No continuation as a
Euclidean Helmholtz solution through the physical wall is assumed.

## 2. A real graph containing every possible additional zero

Divide F by the fixed nonzero complex number c=q'(mu0). This is solely an
algebraic device in the proof; it does not change the physical illumination.
Let A(t,mu)=Re(F(t,mu)/c) and B(t,mu)=Im(F(t,mu)/c). At (0,mu0),

 A=0,  A_mu=1,  A_t=0.

The real implicit function theorem on a sufficiently small neighborhood
therefore represents all the zeros of A there by a unique real smooth graph
mu=psi(t), psi(0)=mu0. One may use a smooth extension of F to t<0 to apply
the usual theorem, or its parameter version on the closed half-neighborhood.
Such an extension is only a smooth extension, never an asserted PDE
continuation. Restrict the resulting graph to t>=0. The uniqueness can also
be seen from A_mu being bounded away from zero and the intermediate value
theorem in a small mu interval, uniformly for small t.

The first derivative gives psi'(0)=0. Write
psi(t)=mu0+alpha t²+O(t³), alpha real. Substituting into (1), using q(mu0)=0,
q'(mu0)=c and psi'(0)=0, gives

 F(t,psi(t))/c
   =t²[alpha-L_mu q(mu0)/(6a² c)]+O(t³).             (2)

Since its real part is zero by construction,

 alpha=Re(L_mu q(mu0)/(6a² c)),
 B(t,psi(t))=-t² Im(L_mu q(mu0)/(6a² c))+O(t³).      (3)

Now

 Im(L_mu q(mu0)/c)
   =(1-mu0²) Im(q''(mu0)/q'(mu0)),                  (4)

because -2mu0 is real. By hypothesis this is nonzero. After shrinking the
positive t interval, the right side of (3) has a fixed nonzero sign whenever
t>0. A complex zero of F would first have to lie on the graph A=0 and then
have B=0, which is impossible. Taking a smaller product neighborhood gives
the stated absence of additional exterior zeros of U=tF. Axisymmetry makes
the result uniform in the azimuthal coordinate along the whole latitude.

If instead a C² zero graph were given, differentiating its real-part equation
would identify it with psi, and the full complex version of (2) would force
alpha=L_mu q/(6a² c) to be real. Equivalently mu''(0)/2 equals that number.
This proves the necessary condition as well as the stronger exclusion.

## 3. Exact auxiliary critical circle without a second wall

Take k=a=1. For l=0,1,2 let j_l and y_l be the real spherical Bessel
solutions of the radial Helmholtz equation, normalized by
W(j_l,y_l)(r)=j_l(r)y_l'(r)-j_l'(r)y_l(r)=1/r². Define, for r>0,

 w_l(r)=j_l(1)y_l(r)-y_l(1)j_l(r).

Then w_l solves w_l''+2w_l'/r+[1-l(l+1)/r²]w_l=0,
w_l(1)=0, and w_l'(1)=1. These statements follow by linearity and the
displayed Wronskian; no small-frequency approximation is involved. Set

 U(r,mu)=w_1(r)P_1(mu)
           +i[(2/3)w_2(r)P_2(mu)+(1/3)w_0(r)P_0(mu)].       (5)

The Legendre identity L_mu P_l=-l(l+1)P_l shows term by term that (5)
solves the three-dimensional axisymmetric Helmholtz equation on r>0.
It is analytic in any annulus about r=1 and vanishes on the whole sphere.
Since P_0=1, P_1=mu, P_2=(3mu²-1)/2,

 q(mu)=U_r(1,mu)=mu+i mu².

Thus q(0)=0, q'(0)=1 and Im(q''(0)/q'(0))=2. The gradient of U vanishes
along the equator, while Sections1–2 prove that no second zero surface lies
in its nearby exterior side. This is an exact countertest to the implication
“a boundary critical circle automatically produces an additional zero wall.”
It is an auxiliary annular field and is not represented as a physical
coefficient-one plane-wave scattering example or a same-data obstacle pair.

## 4. Actual physical diagnostic, without upgrading its evidence

The current numerical two-ball solution uses k=1, d=e_z, equal radii3 and
centers0 and (6+g)e_z. Root's independent diagnostic.py reads the current
two_ball.py implementation without modifying it, uses g approximately
2.71056433896696 and mu approximately0.789490405837654, and differentiates
the physical q (not its varying complex normalization) by five-point formulas.
Modes22,28,36,48 and four difference steps are all preserved in OUTPUT.json.

For the more stable modes28–48 and step0.001, the computed ratio is close to

 q''/q' = 1.93471336 + 2.60904102 i,

and L_mu q/(6a²q') is close to

 -0.0157437928 + 0.0182007136 i.

This sizable imaginary part suggests that the first numerical physical
critical-circle candidate fails the second-wall condition. It is still a
floating computation from a finite approximation at approximate parameters;
neither the physical root nor this exact ratio is certified here. The
complete local theorem above is independent of these numbers. An interval
certificate for the physical root and its phase ratio would be required
before applying the theorem conclusively to that actual obstacle.

The first remaining original-target issue is to exclude or realize a second
whole physical zero boundary, not merely a critical curve. A real ratio would
only pass this necessary second-order test; higher-order compatibility and
global boundary closure, incidence and radiation would still have to be proved.

Root also performed a finite Newton continuation of this two-equal-ball
candidate in the common radius, keeping k=1 and the same incident field.
branch_scan.py and BRANCH_SCAN.json preserve the actual run. Along the
computed branch from radii2.1 to8 the sampled imaginary ratios were positive,
approximately2.11 to4.28; the decreasing-radius continuation failed to
converge at2.05. This is not a connected-branch existence theorem, a proof
of phase nonvanishing between samples, or an exclusion of other branches.
The finite search only tests whether this immediate continuation readily
produces a candidate passing the necessary phase condition; it did not.

# Part 3: exact all-degree coaxial translation

# Complete translation proof and derivative-exchange bounds

All wavenumbers in this proof equal 1. The Hankel choice is h^(1), with
exp(+i r) outgoing convention. The surface basis is the unnormalized
Legendre basis, P_n(1)=1, not orthonormal spherical harmonics.

## 1. Basic identities and their normalizations

The finite Hankel expression and regular Bessel series are

    h_l(z)=exp(i z) sum_{q=0}^l i^(q-l-1) A_lq z^(-q-1),
    A_lq=(l+q)!/[2^q q!(l-q)!],                        (1.1)

    j_l(z)=sum_{p=0}^infinity
             (-1)^p z^(l+2p)/[2^p p!(2l+2p+1)!!].    (1.2)

Here (-1)!!=1. These are the standard normalizations in DLMF 10.49.1,
10.49.6 and 10.53.1. In particular (1.1) gives

    h_0(z)=-i exp(i z)/z,
    h_1(z)=-exp(i z)(1+i/z)/z.

For an algebraic check of all orders, the factorial coefficients satisfy,
for l>=1,

    A_{l+1,q}=(2l+1)A_{l,q-1}+A_{l-1,q}

with out-of-range coefficients zero. Substitution in (1.1) gives the
standard three-term Hankel recurrence starting at h_0,h_1. The factorial
identity A_{l+1,q}=A_lq+(l+q)A_{l,q-1} likewise gives

    h_l'(r)=l h_l(r)/r-h_{l+1}(r),       l>=0.         (1.3)

Both identities can also be checked by putting the stated factorials
over a common denominator. Thus induction in (1.3) gives the exact
radial differentiation identity

    [(1/r)d/dr]^m h_0(r)=(-1)^m r^(-m)h_m(r).        (1.4)

Indeed differentiate r^(-m)h_m(r) and use (1.3); the two terms involving
m r^(-m-1)h_m cancel. This establishes the Rayleigh identity with its
sign for every m, not only m=1. The same first-derivative identity holds
for j_l (DLMF 10.51.2), and can also be verified term by term in (1.2).

The real spherical functions solve

    f''+2f'/r+[1-l(l+1)/r^2]f=0.

Their Wronskian is W(j_l,y_l)=1/r^2 and consequently
W(j_l,h_l)=i/r^2. One direct normalization check is that the ODE gives
W'= -2W/r, while their leading real-axis large-r terms are
j_l=sin(r-l*pi/2)/r+O(r^-2) and
y_l=-cos(r-l*pi/2)/r+O(r^-2), fixing the constant to 1. These leading
terms follow from (1.1) and h_l=j_l+i y_l. In particular real j_l and
y_l cannot vanish simultaneously at any positive r. Hence h_m(a_j)!=0.
This check agrees with DLMF 10.50.1 and does not assume that j_m(a_j)
itself is nonzero.

## 2. Uniform all-l bounds, including every fixed R derivative

Fix a>0 and a real reference separation R_0>a. Choose delta>0 such that
b=R_0-delta>a, and put B=R_0+delta. For complex z with
|z-R_0|<=delta, we have b<=|z|<=B.

From (1.2), for 0<=r<=a,

    |j_l(r)| <= r^l/(2l+1)!!
                  * exp(r^2/[2(2l+3)])
              <= exp(a^2/6) a^l/(2l+1)!!.            (2.1)

For (1.1), the last coefficient A_ll=(2l-1)!!. If 0<=d<=l, cancellation
of factorials gives

    A_{l,l-d}/A_ll
      = (1/d!) product_{t=0}^{d-1} [2(l-t)/(2l-t)]
      <= 1/d!.                                      (2.2)

The empty product equals 1, so this also covers l=d=0. Consequently

    |h_l(z)| <= exp(|Im z|+|z|) (2l-1)!! |z|^(-l-1).

The standard real-interval bound |P_l(mu)|<=1, mu in [-1,1], then yields

    |(2l+1) j_l(r) h_l(z) P_l(mu)|
      <= C_0 (a/b)^l,
    C_0=exp(a^2/6+delta+B)/b.                        (2.3)

The double-factorial ratio has canceled exactly; no l-dependent
constant is hidden in C_0. This is an absolutely summable geometric
majorant, uniform in the stated r,mu,z ranges.

Each term is holomorphic in z on this disk. The Cauchy estimate on its
boundary gives, for every fixed integer p>=0,

    |(2l+1)j_l(r)partial_R^p h_l(R_0)P_l(mu)|
       <= p! delta^(-p) C_0(a/b)^l.                 (2.4)

Equivalently, uniform convergence on a slightly larger disk gives a
locally uniformly convergent holomorphic sum whose derivatives are the
termwise sums. Thus every fixed finite number of R derivatives can be
interchanged with the complete l series. The argument works locally
around every R_0>a. Constants are not claimed uniform as m tends to
infinity or as the separation margin shrinks to zero.

For the radial derivative needed later, fix 0<r_min<=r<=a. The identity
j_l'=l j_l/r-j_{l+1} and (2.1) replace the right side of (2.3) by at
most C(l+1)(a/b)^l. This is again summable. Applying the same complex-z
argument also permits the mixed radial derivative and any fixed finite
number of R derivatives. Angular derivatives are not needed for the
surface-coefficient or radial-derivative assertions.

## 3. The base h_0 addition formula, with its coefficient derived

We prove

    h_0(|x-R e_z|)
       =sum_{l=0}^infinity (2l+1)j_l(r)h_l(R)P_l(mu),
       r=|x|<R, mu=x_z/r.                            (3.1)

First, distributionally,

    (Delta+1)h_0(|x-R e_z|)=4*pi*i delta_{R e_z}.     (3.2)

For normalization, Delta(1/|x|)=-4*pi delta_0 follows by integration
of its normal derivative on a small sphere. The pointwise Helmholtz
equation holds away from zero and exp(i|x|)/|x| has the same 1/|x|
singular coefficient. Multiplication by -i gives (3.2).

Let f_l(r) be the Legendre coefficient of the left side of (3.1),
namely (2l+1)/2 times its integral against P_l on [-1,1]. Projection of
(3.2) onto P_l gives

    (r^2 f_l')'+[r^2-l(l+1)]f_l
        =i(2l+1)delta_R.                            (3.3)

Here the squared L2 norm of P_l on the sphere is 4*pi/(2l+1), and its value at
the north pole is 1. These are exactly the two angular normalization
factors in (3.3). The angular projection can be justified distributionally
by testing with a smooth compactly supported radial factor times P_l.

The kernel is smooth at the target center, so f_l is a constant multiple
of the regular solution j_l for r<R. The large-r outgoing condition
selects a constant multiple of h_l for r>R. Across r=R, (3.3) imposes
continuity and the flux jump

    R^2[f_l'(R+)-f_l'(R-)]=i(2l+1).

These matching conditions also follow directly by integrating (3.3);
a jump in f_l would produce a delta derivative, which is absent. The
projected kernel is locally integrable, and its smooth homogeneous
radial forms on either side have finite limits at the positive radius R.
The Wronskian in Section 1 is nonzero, so the unique matched solution is

    f_l(r)=(2l+1)j_l(min(r,R))h_l(max(r,R)).          (3.4)

Indeed its derivative jump is (2l+1)W(j_l,h_l)(R), giving (3.3) exactly.

For fixed r<R, the right side of (3.1) converges uniformly by (2.3) and
has precisely these Legendre coefficients, by their usual orthogonality
integral 2/(2l+1) on [-1,1]. Completeness of the Legendre polynomials
(equivalently, density of polynomials in continuous functions on this
compact interval) shows equality in L^2, and continuity makes equality
pointwise. The r=0 value follows by continuity from (1.2).

As an independent primary-source normalization check, combine NIST DLMF
10.60.1 and 10.60.2 with u=R, v=r, cos(alpha)=mu and
w=sqrt(R^2+r^2-2Rr mu). Their real-argument condition is r<R. Their
sine formula plus i times their spherical-y sum is exactly
sin(w)/w-i cos(w)/w=h_0(w), confirming (3.1). No extra i, 4*pi,
or source-degree factor is missing.

## 4. Solid harmonic differentiation in the center variable

The Legendre coefficients in the statement follow by expanding Rodrigues'
formula P_m(t)=(2^m m!)^(-1)d^m/dt^m (t^2-1)^m. Define its homogeneous
solid harmonic polynomial

    H_m(y)=|y|^m P_m(y_z/|y|)
           =sum_j c_mj y_z^(m-2j)(y dot y)^j.        (4.1)

This is a polynomial, including at y=0, homogeneous of degree m.
The Legendre ODE shows Delta H_m=0: the polar-coordinate Laplacian
equals |y|^(m-2) times
m(m+1)P_m+[(1-t^2)P_m''-2t P_m'], which vanishes.

We now prove the radial solid-harmonic differential identity rather
than appealing to an unspecified normalization of Hobson's formula.
For any homogeneous harmonic polynomial H of degree m, write
H(y)=C_{i_1...i_m}y_{i_1}...y_{i_m}, with C symmetric. Harmonicity
says every contraction of a pair of indices in C is zero. If f(r) is
smooth for r>0, put F(s)=f(sqrt(s)). In m derivatives of F(y dot y),
the term in which every derivative hits F is

    2^m F^(m)(y dot y)y_{i_1}...y_{i_m}.

Every other term contains a Kronecker delta joining at least two of
these derivative indices: it arises when a derivative hits one of the
existing y factors. After contraction with C all such terms vanish.
Therefore

    H(partial_y) f(|y|)
       =H(y)[(1/r)d/dr]^m f(r),     r=|y|>0.        (4.2)

The cases m=0 and m=1 are included. There is no additional m!, double
factorial or phase factor in (4.2).

Apply this identity to y=c-x and f=h_0, differentiating with respect
to the full three-dimensional center c. By (1.4) and the parity of
the homogeneous polynomial,

    H_m(partial_c)h_0(|x-c|)
      =H_m(c-x)(-1)^m h_m(rho)/rho^m
      =h_m(rho)P_m((x_z-c_z)/rho),   rho=|x-c|.      (4.3)

The (-1)^m from the radial raising operator cancels the (-1)^m from
reversing x-c to c-x. The source polar direction in (4.3) is always
the fixed global +e_z direction.

On the other hand, (4.1) gives the constant-coefficient operator

    H_m(partial_c)=sum_j c_mj
                     partial_{c_z}^{m-2j} Delta_c^j. (4.4)

For c!=x, the kernel solves Delta_c h_0=-h_0. All these derivatives
commute on its smooth region. Apply that equation in (4.4) first,
and only then restrict c=R e_z. The result is

    [H_m(partial_c)h_0(|x-c|)]_{c=R e_z}
       =L_m(partial_R)h_0(|x-R e_z|).               (4.5)

It is essential that (4.5) concerns a center-Helmholtz solution. The
statement H_m(partial_c)=L_m(partial_R) is not an operator equality
on arbitrary functions of c. In particular one must not restrict to
the axis and then simply discard the transverse center derivatives.

## 5. Applying the differential polynomial and projecting

Apply the finite operator L_m(partial_R) to (3.1). The termwise
operation is rigorously allowed by (2.4) for each of its degrees.
Equations (4.3)--(4.5) yield

    h_m(rho)P_m(mu_s)
      =sum_l (2l+1)j_l(r)L_m(partial_R)h_l(R)P_l(mu).

Divide by the nonzero h_m(a_j) to prove (T1). In applying partial_R,
a_j and the source surface amplitude are held fixed. At r=a_i the
strict gap hypothesis gives a_i<R, and also rho>=R-a_i>a_j, so the
entire target sphere is in the physical exterior of the source sphere.

Uniform convergence permits integration against P_l. The orthogonality
normalization gives (T2). Thus multiplication by b_m produces b_m T_lm,
with no extra 2m+1, phase or 4*pi factor. The regular expansion coefficient
before multiplication by j_l(r) is (2l+1)L_m h_l(R)/h_m(a_j); it is
important to distinguish it from the target surface coefficient T_lm.

The radial derivative exchange in Section 2 gives the stated formula
with j_l'(a_i). Neither derivation divides by j_l(a_i), so zeros of
the target regular Bessel function cause no exceptional case.

## 6. Source below the target and the parity factor

Let f_m^- denote the same source surface mode centered at -R e_z,
again with its polar axis along global +e_z. Direct substitution and
P_m(-t)=(-1)^m P_m(t) give

    f_m^- (x)=(-1)^m f_m^+(-x).                     (6.1)

Changing x to -x leaves r fixed and replaces target mu by -mu.
Apply the target Legendre parity P_l(-mu)=(-1)^l P_l(mu) in (T1).
Equation (6.1) yields the factor (-1)^(l+m), proving (T3). Radial
differentiation keeps this parity factor. Reversing one of the local
polar-axis conventions would change the corresponding parity rule;
the stated rule is for the common fixed +e_z convention only.

## 7. Finite Gaussian-rational evaluation and exact low-order checks

Since c_mj already has sign (-1)^j, the coefficients of L_m are
positive rational numbers. In particular,

    L_0=1,                    L_1=D,
    L_2=(3D^2+1)/2,           L_3=(5D^3+3D)/2,
    L_4=(35D^4+30D^2+3)/8.

Write h_l=exp(iR)Q_l(R) using the finite Laurent polynomial in (1.1).
One ordinary derivative acts as

    d/dR[exp(iR)Q]=exp(iR)(iQ+Q').                  (7.1)

Repeated application and the exact rational coefficients of L_m give
a finite Laurent polynomial Q_lm such that

    L_m(partial_R)h_l(R)=exp(iR)Q_lm(R).             (7.2)

All its coefficients are exact pairs of rational real and imaginary
parts. Functions lm_coefficients, hankel_laurent,
differentiate_exp_laurent and translation_numerator in diagnostic.py
implement precisely (1.1) and (7.1)--(7.2) using Fraction objects. No
finite differences or angular quadrature enter these coefficient
constructions. Exponentials, divisions, j_l values and final products
still need controlled evaluation when used in a rigorous certificate.

Two analytic checks of the sign are useful. At x=0, (4.3)--(4.5)
give L_m(D)h_0(R)=(-1)^m h_m(R), agreeing with the fact that the
origin lies at the south pole as seen from the upper source. At m=1,
the left side is h_0'(R)=-h_1(R), consistent with that value. At m=2,
(3h_0''+h_0)/2=3h_1/R-h_0=h_2, using the recurrence. These checks
are consequences of, and consistent with, the all-order proof.

## 8. Precisely what has been established

The proof establishes each exact transfer entry for every pair l,m
and the full regular expansion in l for each fixed source mode m,
including the derivative exchanges needed for target radial traces.
Finite linear combinations of source modes follow by linearity. An
infinite sum over source modes requires its own convergence or operator
norm argument and is not silently interchanged here.

The numerical Gauss comparisons are independent diagnostics for finite
orders and specified geometries; their errors do not enter this proof.
No conclusion is drawn here about full-system inversion, infinite-source
tails, a normal-trace root, or an exact same-far-field obstacle pair.
