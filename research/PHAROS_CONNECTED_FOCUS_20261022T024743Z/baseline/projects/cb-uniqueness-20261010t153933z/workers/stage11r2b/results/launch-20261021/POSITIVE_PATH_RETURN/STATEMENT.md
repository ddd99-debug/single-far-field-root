# A strictly positive smoothing unitary path with a singular return vector

Let S² be the unit sphere with ordinary surface area dσ, and let
H=L²(S²,dσ;C). Inner products are linear in the first argument. A complex
distribution is a continuous complex-linear functional on C∞(S²); for
f∈D'(S²) and g∈C∞(S²) put ⟨f,g⟩=f(conjugate(g)), extending
∫f conjugate(g)dσ. Fix any d∈S² and let δ_d(φ)=φ(d).

Let Δ be the nonpositive Laplace–Beltrami operator. Choose a real orthonormal
spherical-harmonic basis Y_{ℓj}, ℓ≥0, 1≤j≤2ℓ+1, with
ΔY_{ℓj}=−ℓ(ℓ+1)Y_{ℓj} and Y_{01}=e=(4π)^{-1/2}.
Define the fixed smoothing operator K by
K Y_{ℓj}=exp(−ℓ(ℓ+1))Y_{ℓj}, extended to distributions by the same
series. Set a=e(d)=(4π)^{-1/2}, h=Kδ_d, and
m=⟨δ_d,Kδ_d⟩=h(d). For a smooth vector v, write
P_v f=⟨f,v⟩v; thus P=P_e is an orthogonal projection on H.
Define, for real t,

    B=K−m^{-1}P_h,
    R(t)=I+(exp(it)−1)P,
    γ(t)=δ_d+a(exp(it)−1)e,
    h_t=R(t)h,
    A(t)=R(t)B R(t)*+P
        =K−m^{-1}P_{h_t}+P,
    U(t)=R(t)exp(itB).

The adjoint in this formula is the H-adjoint, extended to distributions;
exp(itB) is initially defined by its operator-norm power series on H.
A smoothing operator here means one represented by a C∞ kernel on S²×S²,
with its resulting continuous extension D'(S²)→C∞(S²).

Then m>a² and the following assertions hold.

1. K and A(t) have smooth kernels; A has a jointly C∞ kernel on
   R×S²×S² and is 2π-periodic in t. Each A(t) is self-adjoint on H.
   Define ρ=(1−a²/m)^{1/2}, c=1−ρ, C=1+ρ. Thus 0<c<C<2.
   For every complex distribution f and every real t,

       c⟨f,Kf⟩ ≤ ⟨f,A(t)f⟩ ≤ C⟨f,Kf⟩.

   All these pairings are finite real numbers, and ⟨f,Kf⟩>0 for
   f≠0. In particular A(t) is strictly positive on every nonzero
   distribution, and ker_{D'} A(t)={0}.

2. U is C∞ in the operator norm on H, is unitary there, and satisfies

       U'(t)=iA(t)U(t),       U(0)=I.

   It is the unique H evolution with this initial value. The operator
   U(t)−I has a kernel jointly C∞ in (t,x,y). The identity plus this
   kernel gives a continuous automorphism of D'(S²), agrees with U
   on H, and satisfies the same differential equation on distributions.

3. The evolution returns the nonsmooth point mass after a nonconstant
   orbit:

       U(t)δ_d=γ(t),
       A(t)γ(t)=a exp(it)e,
       ⟨γ(t),A(t)γ(t)⟩=a²>0,
       U(2π)δ_d=δ_d.

   More precisely,

       ker_{D'(S²)}(U(2π)−I)=C δ_d,
       ker_H(U(2π)−I)={0}.

Consequently even a C∞ periodic path of smoothing, self-adjoint generators
that are strictly positive on every nonzero distribution, and uniformly
comparable as forms to one fixed strictly positive smoothing operator,
does not force its distributional return vectors to be smooth.

This is an abstract operator counterexample. It does not assert realization
by a path of scattering obstacles, preserve any additional physical
scattering identities, or settle uniqueness for an original CB pair.

