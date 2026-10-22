# Exact native statement range read for the optional example

fact_id: 710f3a7e2925744b
This is statement Part B only, not a claim to have reread its entire proof.

## B. A specified one-port realization of A's source hypothesis

Put R=π/k, L=(π+1)/k. Let V be the actual field for the filled ball B_L,
and let g0=∂r V|S_L. Select y in S_L with
B=g0(y)≠0 and a=d_(S_L) arg g0(y)≠0; existence follows from accepted
fact_id 2c98210dc59fde04, part 1, only at its nonflat-current scope.
Write ξ=y/L. Let P_y be the complete outgoing exterior Poisson kernel
of B_L for physical-area trace δ_y, and let P_y^∞ be its ordinary far
field, so P_y(rω)=exp(ikr)P_y^∞(ω)/r+O(r^(-2)).
Put J=∫S²|P_y^∞|²>0.

Fix a sufficiently small physical length ε>0, before choosing h, and set
aε=-1/(2πε³), zε=B/(aε-ikJ), Wε=V+zεP_y.
All these coefficients use the same original-plane background and port.

Here is the complete finite-h material, with dimensionless h>0.
In z=kx coordinates let
Gin=(|z|²-π²)/(2π), Gout=((π+1)²-|z|²)/(2(π+1)),
Gtube=(|z|²-(z·ξ)²-h²)/(2h)+2(π+1)(1-ζ(z·ξ)).
Choose once a smooth nondecreasing ζ which is zero below π/4 and one above
π/2. Fix an even nonnegative ϱ∈C∞_c((-1,1)) of integral one.
Let mδ be the minimum of three real coordinates convolved with three
copies of δ^(-1)ϱ(·/δ), and put
Dhat_h={m_(h²/100)(Gin,Gout,Gtube)>0}.
Choose once a real smooth χ supported away from zero and in r<R+1/(2k),
equal to one near R. Set Ts(rω)=(r+Rχ(r)s)ω.

The normalized complete closed-cavity kernel is the single ground state
φ(x)=sin(k|x|)/(|x|sqrt(2πR)) on B_R, with its smooth limit at zero,
extended by zero elsewhere. Let q*=φ'(R)<0. On a fixed ball B_Rcut with Rcut>L, set
V_h={u∈H¹(B_Rcut;C):u=0 almost everywhere in k^(-1)Dhat_h},
ℓ(u)=∫B_R φu, and W_h={u∈V_h:ℓ(u)=0}, with their inherited H¹ norms.
The restriction of a bilinear form to W_h is regarded as an operator
W_h→W_h' in these norms.
For the pulled-back full outgoing bilinear form
B_s(u,t)=∫B_Rcut(A_s∇u·∇t-k²J_sut)-〈Λ_(S_Rcut)u,t〉,
J_s=det DTs and A_s=J_s DTs^(-1)DTs^(-T),
let w_s∈φ+W_h satisfy B_s(w_s,t)=0 for all t∈W_h, and put
Z_h(s)=B_s(w_s,w_s). The whole complement is used. Boundary terms in
B_s include the full S_Rcut traces of both arguments.
For real s the physical lift is w_s^phys=w_s∘Ts^(-1), with its complete
outgoing extension beyond S_Rcut. Small complex s are used only in the
holomorphic coefficient family J_s,A_s and its fixed-space inverse;
no complex physical obstacle is asserted.

For the unit disk Dunit, let (λ_j,ψ_j) be all Dirichlet eigenpairs with
ψ_1>0 and ||ψ_1||_2=1; μ=sqrt(λ_1). Here Dunit={z'∈R²:|z'|<1}; all eigenfunctions ψ_j are real and
orthonormal in its physical two-dimensional Lebesgue area, and
0<λ_1<λ_2≤λ_3≤... are counted with multiplicities.
The trace space X=H^(1/2)_(00)(Dunit) is used in this explicit energy
realization: complete C∞_c(Dunit) in the norm
||f||_X²=Σ_j sqrt(λ_j)|∫Dunit fψ_j|²
                +∫R² |ζ| |Fourier(E0 f)(ζ)|² dζ.
E0 is zero extension to R², and the Fourier transform has unitary
normalization (2π)^(-1)∫R² exp(-iζ·z')f(z')dz'.
Let D0 and Λhalf be the continuous maps X→X' obtained by the complex
bilinear extension of, respectively, the two real quadratic energy
forms in this norm. Thus D0=sqrt(-Δ_Dunit) in the full eigenbasis,
and Λhalf is the positive half-space DtN of the zero-extended trace.
An inverse of D0+Λhalf is always the full energy inverse X'→X;
1 and ψ_1 on its right side mean the functionals
f↦∫Dunit f and f↦∫Dunit ψ_1 f. All brackets in the cell formulas are
these bilinear pairings, agreeing with ordinary integrals for functions.
Set
f_in=(D0+Λhalf)^(-1)1, A_in=〈f_in,ψ_1〉>0,
f_out=(D0+Λhalf)^(-1)(2μψ_1), m=-2μ A_in² q*/k³>0,
t_h=h³exp(-μ/h), Aε=m²aε.
For each fixed ε and all sufficiently small h>0 there is a unique small
real s_h=O(h³) satisfying the exact equation Re Z_h(s_h)=t_h²Aε.
Define D_(h,ε)=T_(s_h)(k^(-1)Dhat_h).

This is a legal material with connected genus-zero boundary and connected
own fluid through a positive channel. Its actual field is for the same p.
For every compact K in S_L\{y} and each fixed integer j≥0,
∂n U_(D_(h,ε)) → ∂r Wε in C^j(K), as h→0 with ε fixed.

Here exp_y denotes the Riemannian exponential map of S_L and a^sharp
is the metric-dual tangent vector to the covector a.
Choose an oriented orthonormal tangent frame (e1,e2) at y with
e1=a^sharp/|a|. The limiting conormal has two distinct transverse zeros
x_(ε,±)=exp_y(ε(±e2+o(1))) as ε→0. Its real Jacobian determinants in
these coordinates are |B|² ε^(-1)(∓3|a|+o(1)).
For the already fixed small ε, the actual finite-h conormal has a transverse
zero near each of these for all sufficiently small positive h. Their
patches can be chosen at distance >ε/4 from the whole mouth and rounding.
This asserts at least these two zeros, not a classification of all zeros.


