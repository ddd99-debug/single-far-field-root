The construction and all of its analytic extensions are proved directly.
No project finding, historical scattering construction, or external paper is
used as a mathematical predecessor.

## 1. Harmonic series, smooth kernels, and distribution pairings

Write λ_ℓ=ℓ(ℓ+1) and κ_ℓ=exp(−λ_ℓ). The real spherical-harmonic
basis in the statement is complete in H. Its finite-dimensional degree-ℓ
space is invariant under rotations. The diagonal of its orthogonal
projection is therefore constant on the sphere, and its integral is the
dimension 2ℓ+1. Consequently

    Σ_{j=1}^{2ℓ+1}Y_{ℓj}(x)²=(2ℓ+1)/(4π).                 (1)

Here is also a direct derivative bound that will control every series below.
For the three infinitesimal rotation fields X_1,X_2,X_3 one has
Δ=Σ_ν X_ν², each X_ν is skew-adjoint in H and preserves the degree-ℓ
space. Integration by parts gives, for v in that space,

    Σ_ν ||X_ν v||_H²=λ_ℓ||v||_H².

Each X_ν consequently has norm at most λ_ℓ^{1/2} on that space.
The evaluation bound following from (1) is
||v||_∞≤((2ℓ+1)/(4π))^{1/2}||v||_H.
Apply it to words in the X_ν. On each coordinate patch the X_ν span the
tangent space, so a coordinate derivative of order r is a finite sum of
such words of length at most r with smooth coefficients. A finite cover
of the compact sphere therefore gives constants D_r, independent of ℓ,j,
such that

    ||Y_{ℓj}||_{C^r}≤D_r(1+ℓ)^{r+1/2}.                  (2)

Any distribution f has finite order on this compact manifold: continuity
on C∞ gives |f(φ)|≤D||φ||_{C^r} for some D,r. Thus its harmonic
coefficients f_{ℓj}=⟨f,Y_{ℓj}⟩=f(Y_{ℓj}) have polynomial growth.
For a smooth test function φ, integration by parts with (I−Δ)^N gives

    |(φ,Y_{ℓj})_H|
      ≤(1+λ_ℓ)^{-N}||(I−Δ)^Nφ||_H.                  (3)

Equations (2)–(3) show that the harmonic expansion of φ converges with
every derivative. It is φ, since it agrees in H by completeness.
In particular all f_{ℓj} together determine f.

The series

    k(x,y)=Σ_{ℓ=0}^∞ κ_ℓ
                    Σ_{j=1}^{2ℓ+1}Y_{ℓj}(x)Y_{ℓj}(y)       (4)

converges uniformly with every mixed derivative: by (2) each derivative
is bounded by a polynomial in ℓ times exp(−ℓ(ℓ+1)), which is summable.
It is a real symmetric C∞ kernel. Acting on a distribution gives

    Kf=Σ_{ℓ,j}κ_ℓ f_{ℓj}Y_{ℓj}∈C∞(S²).               (5)

The same argument with exp(−λ_ℓ/2) defines a smoothing operator denoted
K^{1/2}, with (K^{1/2})²=K. Its notation records this explicitly
constructed positive square root. Distributional continuity of these
maps follows either from (2)–(5) or directly from their smooth kernels:
every output-derivative seminorm is bounded by the strong-dual seminorm
of f on the bounded family of the corresponding kernel test functions.

Apply f to the conjugate of the C∞-convergent series (5). Absolute
convergence, including after the finite number of derivatives controlling
f, proves

    ⟨f,Kf⟩=Σ_{ℓ,j}κ_ℓ|f_{ℓj}|²
           =||K^{1/2}f||_H².                             (6)

This is finite, real, and strictly positive when f≠0. Indeed all κ_ℓ
are positive, and all zero coefficients would imply f=0 by (3).
The same observation proves that K is injective on D'(S²).
More generally, for any two distributions f,g,

    ⟨f,Kg⟩=(K^{1/2}f,K^{1/2}g)_H.                       (7)

The identity is again justified by the absolutely convergent coefficient
series, rather than by pairing two arbitrary distributions.

For f=δ_d the coefficients are Y_{ℓj}(d). Thus h=Kδ_d=k(·,d)
is real and smooth, and

    m=h(d)=Σ_{ℓ,j}κ_ℓY_{ℓj}(d)².

Its degree-zero term is a². Equation (1) for ℓ=1 gives

    m≥a²+3exp(−2)/(4π)>a².                               (8)

In particular m is finite and the divisions in the statement are valid.
The coefficient of h along e is a, and Ke=e.

For any smooth v the operator P_v has kernel v(x)conjugate(v(y)).
It is self-adjoint on H, extends to distributions, and satisfies

    ⟨f,P_v f⟩=|⟨f,v⟩|².                                (9)

This equation also fixes the conjugation convention in every rank-one
operator used in the construction.

## 2. The auxiliary operator B and its distributional kernel

The kernel of B is

    b(x,y)=k(x,y)−h(x)h(y)/m.                            (10)

It is real, symmetric, and smooth. Put z_0=K^{1/2}δ_d, so that
||z_0||_H²=m. Equations (6)–(7) give, for every distribution f,

    ⟨f,Bf⟩=||K^{1/2}f||_H²
              −|(K^{1/2}f,z_0)_H|²/m≥0.               (11)

The inequality is the Hilbert-space Cauchy–Schwarz inequality, applied
to the two smooth functions K^{1/2}f and z_0. In particular B is a
bounded nonnegative self-adjoint operator on H and 0≤B≤K≤I there.

The exact distributional kernel is also explicit. Since
⟨δ_d,h⟩=h(d)=m, one has Bδ_d=0. If Bf=0, then

    Kf=m^{-1}⟨f,h⟩h
      =K(m^{-1}⟨f,h⟩δ_d).

Injectivity of K on D' proves

    ker_{D'}B=Cδ_d.                                     (12)

The point mass is not in H: an L² function defining a distribution
supported at the single point d would vanish almost everywhere, and
could not equal the nonzero δ_d. Thus B has no nonzero H kernel.

For the exact endpoint calculation we need the strict operator-norm
bound ||B||_{H→H}<1. It can be proved without any spectral assertion
about B. Put η=exp(−2)<1 and h_⊥=h−ae. Given f∈H write
f=u e+g with u=(f,e)_H and g⊥e. All nonconstant eigenvalues of K
are at most η. With

    w=a u+(g,h_⊥)_H=(f,h)_H,

one obtains

    E_f:=(f,(I−B)f)_H
        =(f,(I−K)f)_H+|w|²/m
        ≥(1−η)||g||_H²+|w|²/m.                         (13)

The equality a u=w−(g,h_⊥)_H gives

    |u|²≤2|w|²/a²+2||h_⊥||_H²||g||_H²/a².

Define the finite positive number

    M_0=max{2m/a²,
            (1+2||h_⊥||_H²/a²)/(1−η)}.

Combining these inequalities proves ||f||_H²≤M_0 E_f. Here M_0>2
by (8). Hence, as quadratic forms on H,

    0≤B≤(1−M_0^{-1})I,
    ||B||_{H→H}≤1−M_0^{-1}<1.                          (14)

The implication from the form bound to the norm bound uses the elementary
norm identity for a bounded self-adjoint operator: its norm is the
supremum of the absolute values of its quadratic form on unit vectors.

## 3. Smoothness and strict positivity of the entire generator path

P is the orthogonal projection onto Ce. It follows directly from P²=P
that

    R(t)*=R(−t),   R(t)R(−t)=I,   R'(t)=iP R(t).

These identities also hold on distributions because R(t) is the identity
plus a smooth rank-one operator. The diagonal definition of K and Ke=e
give KP=PK=P. Thus R(t) commutes with K and with K^{1/2}.
Moreover

    R(t)δ_d=γ(t),      Kγ(t)=R(t)h=h_t,
    h_t=h+a(exp(it)−1)e.                                (15)

Conjugating the rank-one operator gives
R(t)P_hR(t)*=P_{h_t}. This proves both formulas for A(t) in the
statement. Its integral kernel is exactly

    a_t(x,y)=k(x,y)−h_t(x)conjugate(h_t(y))/m
                         +e(x)e(y).                    (16)

The kernel is Hermitian in x,y, is jointly C∞ in (t,x,y), and is
2π-periodic in t. Consequently A(t) is self-adjoint on H and is a
smoothing operator on distributions.

It remains to prove the claimed uniform lower bound; merely observing
that the summands in A are nonnegative would not suffice. Put

    α=a/√m,       ρ=√(1−a²/m),
    w_0=(K^{1/2}δ_d−ae)/√(m−a²).

By (6), (8), and the e coefficient of K^{1/2}δ_d, the vectors e,w_0
are orthonormal, α>0, 0<ρ<1, and α²+ρ²=1. In particular

    v_t=K^{1/2}γ(t)/√m=α exp(it)e+ρ w_0
    and ||v_t||_H=1.                                    (17)

For an arbitrary distribution f put q=K^{1/2}f∈H. Equations
(6)–(7), Ke=e, and (15) show that

    ⟨f,A(t)f⟩
       =||q||_H²−|(q,v_t)_H|²+|(q,e)_H|²
       =(q,(I−P_{v_t}+P)q)_H.                          (18)

On the orthogonal complement of span{e,w_0}, the middle operator in
(18) is I. On span{e,w_0}, in the ordered orthonormal basis e,w_0,
its matrix is

    [ 1+ρ²           −αρ exp(it) ]
    [ −αρ exp(−it)       α²     ].                      (19)

This Hermitian matrix has trace 2 and determinant α². Its two
eigenvalues are 1−ρ and 1+ρ, since
(λ−1)²=1−α²=ρ². Therefore

    (1−ρ)||q||_H²
       ≤(q,(I−P_{v_t}+P)q)_H
       ≤(1+ρ)||q||_H².

Substituting (6) into this inequality proves the two-sided comparison
for every complex distribution f, with constants independent of t.
It also proves all the stated strict positivity assertions and shows
that A(t) has no distributional zero vector.

## 4. The actual unitary evolution and its smooth kernel

Because B is bounded on H, the series

    E(t)=exp(itB)=Σ_{n=0}^∞ (it)^n B^n/n!

converges in the H operator norm, with all t derivatives uniformly on
compact real intervals. It satisfies E'(t)=iB E(t).
Self-adjointness of B gives E(t)*=E(−t). Multiplication of the
absolutely convergent power series gives E(t)E(−t)=I. Thus E(t)
is unitary and C∞ in the operator norm.

We now prove that S(t):=E(t)−I has a jointly smooth kernel, with
enough convergence to act on every distribution. This is stronger
than merely showing that E(t) is an H evolution.

Let b_y=b(·,y)∈H, using the smooth real symmetric kernel (10).
For n≥2 the kernel of B^n is

    b_n(x,y)=(B^{n−2}b_y,b_x)_H.                         (20)

For n=2 this follows directly from kernel composition. Multiplying
by one additional B proves the formula for each n≥3.
If D_x and D_y are any fixed local differential operators, differentiation
in (20) yields

    |D_x D_y b_n(x,y)|
       ≤||B||^{n−2}
          ||D_y b_y||_H ||D_x b_x||_H.                  (21)

The two norms on the right have finite uniform bounds on compact
coordinate patches; a finite cover gives a global bound for any fixed
derivative orders. For n=1 the kernel is b itself. Consequently

    s(t,x,y)=it b(x,y)
                +Σ_{n=2}^∞ (it)^n b_n(x,y)/n!          (22)

converges uniformly with every derivative in x,y and every derivative
in t on compact t intervals. For example, an r-th time derivative
of the n-th term for n≥r replaces t^n/n! by
t^{n−r}/(n−r)!, and the bound (21) remains summable. The finitely
many terms of lower degree cause no difficulty. Hence s is jointly
C∞ and is the kernel of S(t), since (22) also agrees with the
operator-norm series on H.

Define E(t) on distributions to be I+S(t), using this kernel. It is a
continuous map D'→D'. For fixed f∈D', the difference E(t)f−f
is C∞ in (t,x). Composition of identity-plus-smoothing maps is again
of that form. The identities E(t)E(−t)=I and E'(t)=iB E(t)
extend from H to D': subtracting the two sides leaves a smoothing
operator whose kernel vanishes, because the operator vanishes on every
smooth test function. Thus E(t) is a continuous automorphism on D'.

Set U(t)=R(t)E(t). Both factors are unitary on H and C∞ in the
operator norm. The product rule gives

    U'(t)=iP R(t)E(t)+iR(t)B E(t)
          =i(P+R(t)B R(t)*)U(t)
          =iA(t)U(t),                                   (23)

and U(0)=I. Uniqueness on H follows by differentiating U(t)^{-1}V(t)
for any other operator evolution V with the same equation and initial
value: the derivative is zero and its initial value is I. Equivalently
the same argument applies to each H-valued solution.

The decomposition

    U(t)−I=(R(t)−I)+S(t)+(R(t)−I)S(t)                   (24)

proves that U(t)−I has a jointly C∞ kernel. The last term is a product
of a smooth rank-one operator and a smooth-kernel operator, so its
kernel and all its derivatives are obtained by an integral over the
compact sphere. Its inverse E(−t)R(−t) is also identity plus a
smooth kernel. The identity on H again extends to D', proving
the asserted continuous automorphism and the distributional version
of (23).

This construction is also the canonical distributional extension of U:
its H-adjoint preserves C∞, and the identity
⟨U(t)f,φ⟩=⟨f,U(t)*φ⟩ for a test function φ follows directly
from its kernel. No undefined norm of a point mass is used.

## 5. The nonconstant return and the exact endpoint kernel

Equation (12) gives Bδ_d=0. Acting with the C∞-convergent kernel
series (22) therefore gives E(t)δ_d=δ_d, because every B^nδ_d,
n≥1, vanishes. Combining this with (15) proves

    U(t)δ_d=R(t)δ_d=γ(t).

It is not a constant orbit: a>0 and
γ(t)−δ_d=a(exp(it)−1)e is nonzero for 0<t<2π.
Using A(t)=R(t)BR(t)*+P and γ(t)=R(t)δ_d yields

    A(t)γ(t)=R(t)Bδ_d+Pγ(t)=a exp(it)e.

Since ⟨γ(t),e⟩=a exp(it), conjugate-linearity of the second
slot gives

    ⟨γ(t),A(t)γ(t)⟩
       =a exp(−it)⟨γ(t),e⟩=a²>0.                      (25)

At T=2π one has R(T)=I and γ(T)=δ_d. Hence U(T)=E(T)
and the point mass returns.

For completeness, the return kernel has no other directions.
Define the entire scalar function

    Q(z)=(exp(2πiz)−1)/z for z≠0,   Q(0)=2πi.

Its zeros are the nonzero integers, so it has no zero for |z|<1.
The reciprocal 1/Q is analytic on this disk. By (14), ||B||<1.
Choose any radius r with ||B||<r<1. Cauchy's coefficient estimate
on |z|=r shows that the Taylor series of 1/Q, evaluated at B,
converges absolutely in the H operator norm. Multiplication of the
convergent series for Q and 1/Q proves that Q(B) is invertible
on H.

For every f∈D', the function Bf is smooth and hence belongs to H.
The kernel series (22), or its termwise factorization, gives the
valid identity

    (E(2π)−I)f=Q(B)(Bf).                                (26)

All series in this equality converge on Bf in H and agree with the
distributional kernel extension on the left. Invertibility of Q(B)
on H implies that (E(2π)−I)f=0 if and only if Bf=0.
Equation (12) now gives

    ker_{D'}(U(2π)−I)=Cδ_d.

Its intersection with H is {0}, as established after (12). Thus
the endpoint is not the identity operator, and its singular return
does not arise from an L² fixed vector.

The constants and formulas in (16)–(26) prove all the required
smoothness, pairing, positivity, uniform-comparison, evolution, and
return assertions. The conclusion concerns precisely the abstract
operator assumptions in the statement. It makes no transfer from this
operator path to a geometric scattering path.

