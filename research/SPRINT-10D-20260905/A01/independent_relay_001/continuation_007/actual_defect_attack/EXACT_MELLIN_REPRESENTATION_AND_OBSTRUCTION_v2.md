# Exact standing interpolation and an obstruction to a finite-order Mellin model

New author derivation, continuation_007. All identities below retain
the actual integer spherical orders. The final negative result rules
out one precise moment representation; it does not rule out general
Borel, Mellin, or complex-order methods and does not prove nonrange
of the actual second-order defect.

## 1. Exact normalized Neumann coefficients

For R>0 and integer l≥0 put D_l=(2l−1)!!, D_0=1, and

    u_l(R)=−R^(l+1)y_l(R)/D_l,
    A_R(w)=∫_0^∞ exp(−v)(v²+R²)^w dv,
    B_R(w)=R^(2w+1)∫_0^1 sin(Rv)(1−v²)^w dv.

The positive real logarithms define these powers. A_R is entire in w:
on any compact set of w its integrand and all w derivatives are
dominated by an integrable exponential times a fixed polynomial and
logarithmic power. B_R is holomorphic for Re w>−1. For every integer
l≥0 the exact identity is

    u_l(R)=[A_R(l)−B_R(l)]/(2l)!.                       (1)

In particular the positive integral part is

    A_R(l)/(2l)!
      =Σ_(k=0)^l binom(l,k)R^(2k)(2l−2k)!/(2l)!,       (2)

and |B_R(l)|/(2l)!≤R^(2l+1)/(2l)!. The omitted finite segment
would therefore be an A_2 error as a sequence, but is not zero.

Here is a direct proof. Reverse the finite spherical Hankel polynomial
in [DLMF 10.49.1 and 10.49.6](https://dlmf.nist.gov/10.49#E6).
Termwise integration of a polynomial against exp(−s) gives

    iR^(l+1)h_l(R)/D_l
       =exp(iR)/(2l)! ∫_0^∞ exp(−s)s^l(s−2iR)^l ds.

Set v=s−iR. The integrand becomes exp(−v)(v²+R²)^l.
For integer l it is entire in v, and the right vertical segment of
the contour rectangle tends to zero because an exponential dominates
its polynomial factor. Thus the last integral is

    (1/(2l)!) [ A_R(l)
          +iR^(2l+1)∫_0^1 exp(iRv)(1−v²)^l dv ].

Taking real parts proves (1); imaginary parts recover the standard
integral for j_l. Expanding the integer polynomial proves (2).
No contour shift for noninteger l is asserted in this argument.

## 2. Exact meromorphic interpolation of the standing quotient

Define on Re w>−1

    u_R(w)=[A_R(w)−B_R(w)]/Γ(2w+1),
    J_R(w)=R^w/[2^(w+1)Γ(w+1)]
                  ∫_(-1)^1 exp(iRv)(1−v²)^w dv.

The reciprocal Gamma factors are entire. At nonnegative integers,
u_R(l)=u_l(R) and J_R(l)=j_l(R). The latter follows by expanding
the exponential and evaluating the elementary beta integrals.

Use the actual radii a,b from M33 and ξ=a/b. The meromorphic function

    v(w)=ξ^(w+1)u_b(w)/u_a(w)                         (3)

equals ν_l=y_l(b)/y_l(a) at every integer where the denominator is
nonzero. On Re w>1 define meromorphically

    r(w)=exp(−iπw/2)[J_b(w)−v(w)J_a(w)]/2,
    S(w)=[r(w−2)−r(w)]/[v(w)−v(w−2)],
    Y(w)=S(w)−S(w+2).                                (4)

For sufficiently large integers, (4) is exactly S_l^0,Y_l^0 in the
standing comparison of the complete M35 proof. The finitely many
conventions below its threshold remain separate polynomial terms.

Equations (1)–(4) are a concrete integral/complex-order representation
of the actual standing comparison. They do not supply bounds on the
zeros of u_a or v(w)−v(w−2), nor on growth on vertical lines. A
Watson or residue deformation based on (4) still requires those facts.
Neither positivity of A_R(l) nor bounds at real integers imply them.

## 3. A closed generating function

Put a_l=(1/2)_l/l!=binom(2l,l)/4^l. Then, for |z|<1,

    G_R(z):=Σ_(l≥0)a_lu_l(R)z^l
         =cos(R sqrt(1−z))/sqrt(1−z).                  (5)

This also specifies its holomorphic continuation to C\[1,∞),
using the branch equal to 1 at z=0.

To prove (5), write f(s)=cos(sqrt(s))/sqrt(s). The spherical
Rayleigh formula gives

    y_l(R)=−R^l(−2)^l f^(l)(R²).

Since D_l=2^l(1/2)_l, Taylor expansion of R f(R²(1−z)) gives
exactly (5). The Rayleigh formula is stated in
[DLMF 10.49.14](https://dlmf.nist.gov/10.49#E14); it can also be
proved here by applying −R^l(−R^−1 d/dR)^l to cos R/R and checking
the two initial spherical values and their recurrence.

## 4. No tail is a finite-order compact-distribution moment sequence

**Theorem.** Fix R>0 and an integer L≥0. There is no complex
distribution μ of finite order supported in [0,1] satisfying

    u_(n+L)(R)=⟨μ,x^n⟩ for every integer n≥0.           (6)

In particular no positive measure, finite signed measure, or finite
order distribution on this compact interval is an exact scalar
Mellin model for any shifted tail of these normalized coefficients.

**Proof.** Suppose (6). The beta identity is

    a_(n+L)=(1/π)∫_0^1 s^(n+L−1/2)(1−s)^(−1/2) ds.

Define a distribution ρ by integrating the pushforwards under x↦sx:

    ⟨ρ,φ⟩=(1/π)∫_0^1 s^(L−1/2)(1−s)^(−1/2)
                             ⟨μ,x↦φ(sx)⟩ ds.

The beta weight is integrable and differentiation in x only introduces
powers of s≤1. Thus ρ has finite order, is supported in [0,1], and
has moments a_(n+L)u_(n+L)(R). Therefore, initially for |z|<1,

    F_L(z):=[G_R(z)−Σ_(l<L)a_lu_l(R)z^l]/z^L
           =⟨ρ,(1−zx)^−1⟩.                          (7)

The value at zero is removable. Both sides are holomorphic on
C\[1,∞), so (7) holds there by analytic continuation.

Let z=T+i, T≥1. For x∈[0,1], minimization of
(1−Tx)²+x² shows |1−zx|≥(T²+1)^−1/2. Hence, for each j,

    |d_x^j(1−zx)^−1|
       ≤j! (T²+1)^(j+1/2).

If ρ has order m, its right side in (7) is consequently O(T^(2m+1)).
One can use a fixed test-function cutoff equal to one near [0,1];
the same derivative bound on a fixed slightly larger real interval
follows from the minimum over all real x, so this estimate is valid
for the usual compact-distribution seminorm.

On the other hand, for w=sqrt(1−T−i),
|Im w|=sqrt(T)(1+o(1)) and |w|=sqrt(T)(1+o(1)). The elementary
inequality |cos(Rw)|≥[exp(R|Im w|)−exp(−R|Im w|)]/2 gives

    |G_R(T+i)|≥T^(−1/2) exp(R sqrt(T)(1+o(1)))/3.

Subtracting a fixed polynomial and dividing by z^L preserves
superpolynomial growth. This contradicts (7). QED.

This is the exact Mellin assumption ruled out. The theorem does not
say that ν_l itself lacks every useful integral representation; a
quotient of sequences can have properties absent from each factor.
Nor does it exclude infinite-order analytic functionals, different
contours, or a controlled use of the meromorphic interpolation (4).

## 5. Exact explanation of the matched-carrier cancellation

The plane Legendre expansion, differentiated in t, gives

    exp(−izt)=Σ_(l≥1)(2l+1)(−i)^(l−1)j_l(z)P_l'(t)/z.

Consequently the exact coefficient identity for z=b is

    V_1 exp(−ibt)=ξ² M_1 exp(−iat),
    M_l=[b j_l(b)y_l(b)]/[a j_l(a)y_l(a)]                (8)

at all sufficiently large degrees. At any exceptional lower zero
one uses the undivided coefficient identity, rather than defining
a quotient by zero. These finitely many identities do not affect
the following large-degree statement.

The regular and irregular expansions, with their remainder uniform
at either fixed radius, are

    j_l(R)=R^l/(2l+1)!! {
      1−R²/[2(2l+3)]+R^4/[8(2l+3)(2l+5)]+O(l^−3)},
    y_l(R)=−(2l−1)!!R^(−l−1) {
      1+R²/[2(2l−1)]+R^4/[8(2l−1)(2l−3)]+O(l^−3)}.

The first follows from the convergent j series. For the second use
the positive Hankel-square identity in the complete M33 proof.
After division by D_l²R^(−2l−2), its first three terms are
1, R²/(2l−1), and (l−1)R^4/[(2l−3)(2l−1)²]. Successive positive
terms at drop p have ratio at most 2R²/[p(l+1)], so the sum from
p=3 onward is O(l^−3). The normalized j_l² is superfactorially
small. Taking the positive square root and using the eventual
negative sign of y_l gives exactly its displayed expansion.
Multiplying,
the R^4/l² terms cancel as well as the R²/l terms. Thus

    R j_l(R)y_l(R)
       =−(2l+1)^−1 [1+R²/(2l²)+O(l^−3)],
    M_l=1+(b²−a²)/(2l²)+O(l^−3).                     (9)

This identifies the physical regular-times-irregular product behind
the vanishing first 1/T carrier correction at z=b. Its next term is
nonzero. This does not show cancellation of full N: V_1 acts on the
completed q(K,L,P), whose cross terms are still all present. The
independent output-transfer proof supplies the full all-index
summation needed to convert (9) into its claimed ray expansion.

## 6. Research boundary

The new representation (4), the nonexistence theorem (6), and the
matched-carrier identity (8) are exact conclusions. The poles and
vertical growth of the actual standing quotient remain uncontrolled.
No reflected endpoint asymptotic for the full standing field, and
no noncancellation theorem for the completed N, is inferred from them.
