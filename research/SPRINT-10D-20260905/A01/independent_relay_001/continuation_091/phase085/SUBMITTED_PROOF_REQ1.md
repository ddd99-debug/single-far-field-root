# C091 A2 complete proof of the selected actual near-diagonal test

Author proof, no independent verification claim. This establishes STATEMENT.md only. The original full inverse obstacle alternative remains open.

## 1. Exact reused forward facts and notation

Use the sphere D0=B_a(0), a=1/k, with outward normal ν0 and surface measure dS=a²dω. Choose the fixed C^{6,1/2} graph neighborhood from the fully read C090 proof §§1–8. Its graph maps X_g and compactly supported ambient extensions are actual diffeomorphisms. All connected exteriors, topology, uniform reach and full outgoing inverse bounds follow there. Shrink the neighborhood to radius ε0>0 if needed.

Write S(g) for the actual normalized far field of p=exp(ikx·d), and A_g=DS(g). Treat Y=L²(S²;C) as a REAL Hilbert space with inner product Re∫ y conjugate(z). The domain H=L²(Γ0;R) is real. The full reciprocal formula gives the smooth integral kernel

A_g h(θ)=-∫Γ0 h(x) J_g(x) a_g(x) q_g(X_gx) K_g(θ,X_gx)dS_x,          (4)

where a_g=ν0·(ν_g∘X_g), J_g is the area Jacobian, q_g is the normal trace of the own original plane response, and K_g is the normal trace of the own response to exp(-ikθ·x). It extends A_g to a bounded real operator H→Y. Uniform smooth kernel bounds and the C⁴ Lipschitz estimates of C090 §3a imply finite constants M,L such that

||A_0||≤M,       ||A_g-A_0||_{H→Y}≤L ||g||_{C⁴}.                  (5)

To see the last implication explicitly, pull the q,K to Γ0, subtract the products in (4), and use their uniform sup bounds and C⁴-Lipschitz differences, along with those of J_g,a_g. The sup difference of the complete kernels is ≤C||g||C⁴. Its Hilbert-Schmidt norm is ≤sqrt(4π|Γ0|) times that supremum; this bounds the operator norm and its real-adjoint norm. No control inverse is claimed.

The uniform critical second derivative gives a finite H0≥0, independent of frequency, with, for every real smooth h whose segment lies in the neighborhood,

||S(th)-S(0)-tA_0h||Y ≤ (H0/2)t²||h||H1/2²,
||A_th h-A_0h||Y ≤ H0 t||h||H1/2²,             t≥0.              (6)

The second line follows by integrating D²S(sh)[h,h] along s∈[0,t]. These are actual nonlinear fields and derivatives, not truncated models.

For R=S(g)-S(0), the real objective E=||R||²/2 has reference gradient

b=(A_g^*R,-A_0^*R).                                               (7)

Taking the real adjoint of (4) gives exactly the two physical wall expressions in STATEMENT.md. The area and graph-normal factors are indispensable.

## 2. Sphere solution, exact azimuthal subspaces and injectivity

Take an orthonormal frame (e1,e2,d). For rotation Rφ about d, uniqueness of the sphere sound-soft problem implies U0(Rφx)=U0(x), hence q0 is axisymmetric. The complete outgoing Dirichlet map F0 commutes with rotations. Therefore A0=-F0 M_q0 commutes with rotations on real boundary functions.

Let H_n^az denote the real functions having only azimuthal orders ±n (the span of cos(nφ),sin(nφ) with arbitrary polar dependence). Let Y_n^az denote the analogous complex far-field space. Both are closed invariant subspaces, and orthogonal for different n. The rotation Fourier projections show A0 H_n^az⊂Y_n^az and A0^*Y_n^az⊂H_n^az. For the latter statement, pair y∈Y_n^az against A0h with h in every other azimuthal subspace and use real orthogonality; real and imaginary parts of the Fourier projection give the same result. Multiplication by the complex axisymmetric q0 and taking a real part preserve the pair ±n.

The real smooth function
h_n(aω)=N_n Re[(ω·e1+iω·e2)^n],
N_n=[(2n+1)!/(a²π2^{2n+1}(n!)²)]^{1/2},                          (8)
is a real-analytic spherical harmonic of degree n and belongs to H_n^az. The homogeneous polynomial (x·e1+ix·e2)^n is harmonic, so its restriction has -ΔΓ0 eigenvalue λ_n=n(n+1)/a². Direct integration gives ∫Γ0 h_n²=1: the azimuth integral of cos²(nφ) is π, and ∫0^π sin^{2n+1}θ dθ=2^{2n+1}(n!)²/(2n+1)!. Thus, with the spectral Sobolev convention,

B_n:=||h_n||H1/2²=(1+λ_n)^{1/2}.                                (9)

Put α_n=||A0h_n||Y. This number is strictly positive. Indeed, if it were zero, the outgoing derivative with whole wall value -h_nq0 would have zero far field. Rellich and exterior uniqueness give a zero derivative field, hence h_nq0=0 on the whole sphere. Since h_n is a nonzero continuous real function, it is nonzero on an open patch. There q0=0 while U0=0. Extend U0 by zero across a small part of that wall; zero Cauchy data remove distributional jump terms. The extension solves Helmholtz, is analytic, and vanishes on its interior open side. Unique continuation in the actual connected exterior yields U0=0, contradicting the coefficient-one plane at infinity. This uses no division by q and no field evaluation inside the other obstacle.

Consequently
y_n=A0h_n/α_n
is an ACTUAL linear response of norm one in Y_n^az. Only the linear response has exact azimuthal support; the nonlinear residual constructed below is not asserted to.

## 3. All-mode factorial decay of the sphere adjoint

This section supplies an explicit bound and avoids relying only on abstract compactness.

Let Y_lm be the usual L²(S²)-orthonormal spherical harmonics, with |m|≤l. For whole wall datum b(aω)=∑b_lmY_lm(ω), separation of the complete outgoing solution gives

w(rω)=∑ b_lm h_l(kr)/h_l(ka) Y_lm(ω),
F0b(ω)=∑ c_l b_lmY_lm(ω),
c_l=(4π/k)(-i)^{l+1}/h_l(ka),                                    (10)

because h_l(kr)=(-i)^{l+1}exp(ikr)/(kr)+O(r^-2) for each l. Equation (10) is an infinite exact operator identity. It follows first for finite smooth harmonic data by the radial ODE and outgoing uniqueness, then for all L² data in the far-field operator norm by the bounded multiplier formula proved below. No finite-mode field is substituted for U0 or R.

At ka=1, use the exact finite radial formula, already derived by radial substitution in C090 §2:

h_l(1)=-i(2l-1)!! exp(i) B_l,
B_l=∑_{j=0}^l (-i)^j/j! ∏_{b=0}^{j-1} 2(l-b)/(2l-b).              (11)

For 0≤j≤l every factor lies in [0,1]. Its deficit from one is b/(2l-b)≤b/l, so
0≤1-∏_{b=0}^{j-1}2(l-b)/(2l-b)≤j(j-1)/(2l).
For j>l, 1≤j(j-1)/(2l) (l≥1). Comparing (11) with exp(-i), summing all absolute errors, gives

|B_l-exp(-i)|≤(1/(2l))∑_{j≥0}j(j-1)/j!=e/(2l).                  (12)

For l≥3, e<3 implies |B_l|≥1/2. Hence for all l≥n≥3,

|h_l(1)|≥(1/2)(2l-1)!!≥(1/2)(2n-1)!!.                          (13)

This also justifies uniform convergence of the tail multiplier in (10). Finite lower modes are nonzero by the real spherical Bessel Wronskian, as proved in C090; no interior eigenvalue assumption is required.

The domain measure is a²dω. Therefore the COMPLEX Hilbert adjoint F0† has coefficients a^-2 conjugate(c_l)y_lm and
||F0†y||L²(Γ0)≤a^-1 sup_{l≥n}|c_l| ||y||Y
for y supported in |m|=n. The REAL adjoint A0^*y equals -Re(conjugate(q0)F0†y), with the convention of (4); equivalently it is -Re(q0∫K0 conjugate(y)). Thus, putting Q0=||q0||∞ and C0=8πQ0 (since a=1/k),

||A0^*y||H ≤ C0 [(2n-1)!!]^-1 ||y||Y,       y∈Y_n^az.           (14)

The equivalence of the two displayed real-adjoint forms follows by conjugating the complex adjoint kernel. No additional physical conjugation is introduced.

Since A0^*y lies in H_n^az, every one of its spherical harmonic degrees is l≥n. For P=exp(τΔΓ0), spectral multiplication therefore gives

||P^{1/2}A0^*y||H
 ≤ C0 exp[-τλ_n/2] [(2n-1)!!]^-1 ||y||Y.                         (15)

Equations (14)-(15) are estimates for the complete physical adjoint, not for a freely specified test normal trace.

For reproducibility α_n itself is defined without a numerical solve: q0 has the convergent plane-wave expansion
q0(aω)=∑_{l≥0}(2l+1)i^l k[j_l'(1)-j_l(1)h_l'(1)/h_l(1)]P_l(ω·d)
      =-i/(ka²)∑_{l≥0}(2l+1)i^l h_l(1)^-1 P_l(ω·d).
Here j_l h_l'-j_l' h_l=i/z². Multiply this exact q0 by (8), take all harmonic coefficients, and apply (10) with the minus sign in A0. Their squared modulus sum is α_n²>0. The series is never truncated in the definition.

## 4. Explicit positive amplitudes and nonlinear realization

Let
d_n=(2n-1)!!,
s_n=exp[-τλ_n/2],
ε_n=s_n/d_n.
Thus 0<ε_n≤1. Let H_n=1+||h_n||C^{6,1/2} and K_n=1+||h_n||C⁴. Choose monotone fixed-atlas C^j norms. Define the positive REAL number

t_n=(1/2) min{
  1,
  ε0/(4H_n),
  2^-n/(1+||h_n||C^{n+7}),
  ε_n α_n/[64(1+M)(1+H0)B_n],
  ε_n/[32(1+L)K_n]
}.                                                               (16)

Every term is finite and strictly positive. Equation (16) is a precise analytic definition; it is not a floating-point prescription. Set g_n=t_nh_n and D_n=D_gn. The full segment s h_n, 0≤s≤t_n, lies inside the safety chart. All graphs are real analytic by (8), and ||g_n||C^m→0 for every fixed m, by the third term of (16), eventually n+7≥m. They are nonzero, so D_n≠D0. The radial graph has a uniform positive radial coordinate and is the boundary of the actual solid radial set; it has the advertised one-component topology and connected exterior. The common safety chart supplies the uniform reach, support and actual outgoing inverse bounds. A uniform interior ball follows by shrinking ε0 below a/2.

Let
R_n=S(g_n)-S(0)=t_n α_n y_n+e_n,
χ_n=H0 t_nB_n/α_n.
From (6),(16),

χ_n≤ε_n/[64(1+M)],
||e_n||≤(χ_n/2)t_n α_n.                                         (17)

Hence r_n≥(1-χ_n/2)t_nα_n>0, so the actual far fields are unequal. Also r_n≤(1+χ_n/2)t_nM→0. Put \hat R_n=R_n/r_n. The elementary normalization inequality gives

||\hat R_n-y_n||
 ≤2||e_n||/r_n
 ≤χ_n/(1-χ_n/2)
 ≤2χ_n≤ε_n/[32(1+M)].                                           (18)

The last term in (16) and (5) also give

||A_gn-A0||≤ε_n/32.                                             (19)

These statements control the ENTIRE nonlinear residual and both own operators. Nonlinear production of azimuthal order zero or any other order is included in e_n; it is not discarded. Because t_n is allowed to depend on the exact tiny α_n, no unproved frequency-uniform Taylor-dominance claim is used.

## 5. Every physical pair is nonstationary

The same exact curve derivative obeys
A_gn h_n=A0h_n+d_n^err,
||d_n^err||≤χ_n α_n
by the second estimate in (6). (The superscript distinguishes this error from the double factorial d_n.) Therefore

Re<R_n,A_gn h_n>
≥t_n α_n²-[t_n α_n||d_n^err||+||e_n||α_n+||e_n||||d_n^err||]
≥t_nα_n²[1-χ_n-(χ_n/2)(1+χ_n)]
≥(1/2)t_nα_n²>0,                                                (20)

since χ_n≤1/64. The left side is the actual derivative of E at (g_n,0) in the real reference direction (h_n,0). Thus b_n≠0. Negative of that finite smooth direction is actual strict local descent for sufficiently small positive parameters; its size does not have a uniform useful inverse estimate. Since heat multipliers are strictly positive, Pτ^{1/2}b_n≠0 as well. This proves the strict lower inequalities in the selected statement without asserting any positive uniform lower bound.

## 6. Complete paired gradient estimates and cost

By (7),
b_n/r_n=(A_gn^*\hat R_n,-A0^*\hat R_n).
Equations (14),(18),(19), and ||P^{1/2}||≤1 give for the fixed member

||P^{1/2}A0^*\hat R_n||
≤C0 ε_n+M ε_n/[32(1+M)]≤(C0+1/32)ε_n.
For the moved member, add the operator-difference bound ε_n/32:
||P^{1/2}A_gn^*\hat R_n||≤(C0+1/16)ε_n.
Consequently

||Pτ^{1/2}b_n||²/r_n²≤2(C0+1)² ε_n²
=2(C0+1)² exp[-τλ_n]/d_n².                                     (21)

For the unsmoothed norm, (14) gives C0/d_n on y_n, and ε_n≤1/d_n handles the same perturbation errors. Hence

||b_n||/r_n≤sqrt(2)(C0+1)/d_n.                                  (22)

Enlarge one constant C to cover both displayed bounds in STATEMENT.md. These are uniform constants at fixed k,d; the finite construction t_n depends on τ, as permitted by the statement.

If a real reference pair v obeys DE_n[v]=<b_n,v>≤-c r_n², Cauchy–Schwarz and (22) imply
c r_n²≤||b_n||||v||≤C r_n||v||/d_n,
which gives (3). This does not require v to be an eigenmode or to share the construction's symmetry. It quantifies a complete physical real-control first-order cost for THESE actual residuals. No finite-step lower bound follows from this alone.

## 7. Residual-generated adjoints and exact backward constraint

For each actual R_n, its smooth far field defines the entire Helmholtz Herglotz field
I_n(x)=∫S² exp(-ikθ·x) conjugate(R_n(θ))dθ.
For each own obstacle, linearity and the uniformly smooth reciprocal testing solutions give
Z_j,n(x)=∫S² U_Dj^(-θ)(x) conjugate(R_n(θ))dθ,
in its OWN exterior, with zero trace on every own wall and outgoing difference Z_j,n-I_n. Taking normal traces reproduces the ζ_j,n used in (4),(7). Thus there is no adjoint-realization gap.

For completeness, full bilinear reciprocity has precisely the normalization used here. For incident planes p_β,p_γ, the two outgoing scattered fields satisfy zero outgoing/outgoing Green Wronskian at infinity. Their wall traces are -p_β,-p_γ, so
∫Γ(p_β∂νs_γ-p_γ∂νs_β)=0.
The entire planes satisfy the interior Green identity on each solid component:
∫Γ(p_β∂νp_γ-p_γ∂νp_β)=0.
Adding yields ∫Γp_β q_γ=∫Γp_γ q_β. The exact normalized representation is
f_D(α;β)=-∫Γp_β q_-α.
Setting γ=-α proves f_D(α;β)=f_D(-β;-α). All terms are bilinear; no conjugate has been inserted.

Let A_j,n be the normalized scattered far field of Z_j,n-I_n. Superposition and reciprocity give
A_j,n(-d)
=∫S² f_Dj(-d;-θ) conjugate(R_n(θ))dθ
=∫S² f_Dj(θ;d) conjugate(R_n(θ))dθ.
Subtracting the two OWN responses proves
A_1,n(-d)-A_2,n(-d)=∫|R_n|²=r_n².                               (23)
This identity is exact for every n and does not rely on the linearized model or a point-evaluation-from-L² bound.

## 8. Hostile checks, deduplication and first open arrow

1. Each D_n is distinct and every R_n is nonzero by (17). There is no exact counterpair. Both obstacles converge to the SAME sphere; their Hausdorff distance is ||g_n||∞→0, so uniform protected distinctness fails.
2. There is no geometric degeneration: the wall count, topology, physical scale, reach, support, smooth bounds and outgoing inverses remain uniformly safe. Unlike C068's shrinking extra component, no reference length scale collapses. What collapses is separation between the two comparison obstacles and residual magnitude.
3. The actual whole first derivative, including all modes and both own gradients, is controlled. No assertion is based on stationarity inside only a finite shape family. Equation (20) proves NONstationarity even in the full class.
4. Only the derivative y_n has pure azimuthal order; nonlinear mode leakage is paid for exactly by (17)-(19). The small physical amplitudes are not guessed polynomial scales.
5. No assertion requires q0 to be everywhere nonzero, and no division by it occurs. Common/intersecting wall points are harmless because every field is evaluated only in its own exterior.
6. Heat damping is not the sole source of inefficiency: (22) proves actual unfiltered adjoint degeneration. The fixed τ is never sent to zero and its heat operator is never inverted.
7. C067's complete second-response span and phase-lock Hessian mechanism concern a projected fixed-shell normal objective, with a different boundary-driven outgoing adjoint. Their exact E proof and scope correction were read; none implies or is reproved by (21). C068's exact small-ball proof was read; its reach and chart scale collapse, while ours retain both. Its constant-phase and rotation seed corrections are not imported as a proof of P.
8. C090's safe remainder is a bearing forward tool, and equations (17)-(20) use it to make a genuinely actual all-mode residual example. No new generic remainder theorem or priority claim is made.
9. The failed stronger inference is: “uniformly safe geometry and every positive residual nonstationary imply a uniform ητ>0 on all unequal pairs.” The constructed actual sequence disproves it if the region includes the diagonal as a limit. Restricting to a protected non-diagonal region removes this counterexample; no such region is addressed by the theorem.

Exactly one first original open arrow remains: produce or exclude controlled actual residual correction while maintaining a uniform positive geometric distinctness margin and sufficient cumulative high-regularity safety. These near-diagonal pairs provide neither side of that implication. No original target claim is promoted.

## 9. Reproduction

All definitions are exact in (8),(9),(11),(16). The source code SYMBOLIC_CHECK.py checks the finite identities in (8),(11) and the lower-bound coefficient comparison using exact rational/complex arithmetic only; its log is diagnostic and not a substitute for the general proofs above. There is no numerical scattering computation. Reconstruct the actual fields by the own exterior problems with the fixed coefficient-one incidence; (10) is an exact sphere dependency, while moved-shape fields are the actual solutions justified by the full C090 operators. Every claimed error constant is an existing finite norm from that fixed safe neighborhood, never a guessed small number.



---
# Complete carrying dependency: C090 exact statement

# Uniform critical-norm remainder for the actual outgoing far field

Complete standalone scoped statement prepared for independent verification. Standalone scoped forward-response theorem; original inverse problem UNRESOLVED.

Fix k>0,d in S² and p(x)=exp(ik x dot d) with coefficient one. Let D0 be any nonempty bounded open one-sided C-infinity obstacle in R³ with connected exterior; its whole boundary Γ0 may have multiple components. Normals point from material into fluid. Normalize the actual scattered far field by s(rθ)=exp(ikr) f(θ)/(4πr)+O(r^-2).

There exist ε>0 and finite C depending only on D0,k and a fixed finite smooth atlas/tubular construction, with the following properties. A sufficient safety norm is C^{6,1/2}(Γ0). For every real smooth g with ||g||C^{6,1/2}<ε, the whole graph Xg(x)=x+g(x)ν0(x) is the boundary of Dg=Tg(D0), where Tg is a compactly supported ambient diffeomorphism equal to identity near a fixed enclosing sphere. All these Dg have connected exteriors, the same component topology, uniformly bounded support, positive uniform reach and nondegenerate graph/Jacobian bounds. Set S(g)=f_(Dg) for the actual SAME-plane sound-soft response on ALL its walls.

For every such basepoint g and every real smooth h, the actual second derivative on this fixed graph chart obeys

 ||D²S(g)[h,h]||L²(S²) ≤ C ||h||H^{1/2}(Γ0)².

The constant is independent of h's oscillation frequency, higher smooth norms, and the choice of g in this one safety neighborhood. The Hessian is taken on finite smooth parameter slices; its continuous H1/2 bilinear extension does NOT assert that arbitrary H1/2 graphs define obstacles. For every real smooth g,h whose whole segment g+t h,0≤t≤1, remains in that neighborhood,

 ||S(g+h)-S(g)-DS(g)h||L² ≤ (C/2)||h||H1/2².

The first derivative is the full outgoing response with wall value -a_g(h composed Xg^-1) q_g, where a_g=(ν0 composed Xg^-1) dot ν_g and q_g=partial_νg U_g for the actual unit-plane total field. No trace is divided by and no zero set is excluded.

For two fixed admissible base obstacles, apply the theorem to each OWN graph chart and actual total field. Their full residual R(g1,g2)=S1(g1)-S2(g2) has a remainder bounded by (C1||h1||H1/2²+C2||h2||H1/2²)/2. At current-normal coordinates the derivative is exactly F1(-h1 q1)-F2(-h2 q2); in original-base coordinates the respective a factors must remain. If the initial obstacles are distinct, neighborhoods can be further restricted to retain distinctness, without requiring nesting or access through the other solid.

This is a forward remainder tool. It gives no residual-direction solution, bounded right inverse, affordable high-regularity control, entry into a contraction regime, cumulative elimination, or distinct smooth zero endpoint. C is proved finite by explicit operator/geometric bounds but is not numerically certified small. It imposes no stationarity and gives no sign for the objective Hessian. No claim of literature priority is made.


---
# Complete carrying dependency: C090 exact full proof

# Complete standalone analytic proof: uniform critical-norm physical remainder

Exact standalone proof prepared for independent review and service verification. No acceptance is asserted by this input. This proof uses the original fixed k,d, coefficient-one plane, complete material boundary and full outgoing response. No old verifier verdict is a premise. The direct outgoing foundation is reproduced below, with the moving-base finite-regularity argument supplied explicitly.

## 1. A finite-regularity safe graph neighborhood

Choose a finite smooth atlas on the compact whole Γ0 and a tubular radius r0>0 such that (x,s)↦x+sν0(x), |s|<r0, is injective with nonsingular derivative. Its image is a neighborhood of every boundary component. Choose χ smooth supported in (-r0,r0), χ=1 near0. Define an ambient extension

 Tg(x+sν0(x))=x+[s+χ(s)g(x)]ν0(x),

and Tg=identity outside the tube. The map Tg-Id is linear in g, and its C^{6,1/2} norm is bounded by a fixed multiple of ||g||C^{6,1/2}. Choose ε so small that ||D(Tg-Id)||∞<1/2. Then Tg is globally bi-Lipschitz: |Tg x-Tg y|≥|x-y|/2; it is a proper local diffeomorphism, hence surjective (its image is both open and closed), and injectivity is already proved. For smooth g it is a smooth ambient diffeomorphism. Put Dg=Tg D0. This proves boundedness, smooth one-sided boundary and connected exterior, and preserves all components/topology. The tube and Tg are inside a fixed ball B_R with positive distance from its outer sphere Σ.

Uniform finite chart derivative bounds, positive metric/Jacobian bounds and curvature bounds follow by differentiating Xg and its inverse, using the fixed C6,1/2 bound. There is also a positive uniform reach. To see this without assuming a generic compactness theorem, choose finitely many smaller graph charts covering Γ0. C2-smallness keeps each moved chart a graph with uniformly bounded second derivatives and slope, so its normal coordinate map is uniformly nonsingular for |s| below a common positive number and injective on a still smaller chart by the quantitative inverse estimate. Pairs outside these smaller chart neighborhoods have a positive minimum original distance by compactness; C0-smallness keeps that distance positive. Two normal feet of a point at distance smaller than half this separation must therefore belong to one common chart, where local uniqueness applies. This gives a common tubular radius/reach. The support and every required fluid channel topology are preserved by Tg; no uniform estimate is asserted on arbitrary degenerating geometries.

All Hilbert trace norms below use the fixed atlas/spectral-equivalent H1/2 norm on Γ0 and its ordinary counterpart on Γg. The pullback P_g b=b∘Xg is uniformly bounded with uniformly bounded inverse. In each two-dimensional chart the fractional seminorm is the integral of |b(x)-b(y)|²/|x-y|³. Changing variables multiplies the measures by bounded positive Jacobians and the distance by uniformly comparable factors. Partition functions add only L2 terms, bounded by the same charts. This proves uniform equivalence, rather than an unsupported rough-shape construction. The analogous H1 lifts in the fixed fluid domain are obtained in flattened charts by Fourier extension exp(-t sqrt(1+|ξ|²)) followed by a cutoff and a finite partition. Plancherel bounds the H1 norm by the H1/2 boundary norm. The lift is supported near the inner boundary and zero near Σ. Pulling it forward gives a uniform lift on each moved domain.

## 2. Complete fixed-sphere outgoing inverse

Let Ω0=B_R\closure(D0) and V={v∈H1(Ω0):v|Γ0=0}. This domain is connected: any exterior path can have excursions outside B_R replaced by paths in the obstacle-free spherical collar. On Σ the exact exterior outgoing operator T has multipliers

 T_l=k h_l'(kR)/h_l(kR),
 h_l(z)=e^{iz} sum_(j=0)^l i^{j-l-1}(l+j)!/[2^j j!(l-j)! z^{j+1}].

The formula follows by substitution into the radial Helmholtz equation and its outgoing leading coefficient. Its real/imaginary parts j_l,y_l have Wronskian j_l y_l'-j_l' y_l=1/z², proved at l=0 and preserved by the radial recurrence; hence h_l(kR)≠0 and Im T_l=1/[kR²|h_l(kR)|²]>0. To check all high modes, write

 h_l(z)=-i(2l-1)!! z^{-l-1}e^{iz} B_l(z),
 B_l(z)=sum_(a=0)^l (-iz)^a/a! product_(b=0)^(a-1) 2(l-b)/(2l-b).

For fixed complex |z|≤M, each product is in[0,1], its difference from1 is at most a(a-1)/(2l) for a≤l, and the missing terms a>l are bounded by a²/l. Summing a²M^a/a! gives B_l=e^{-iz}+O_M(l^-1). Cauchy's formula on a slightly larger disk gives the same bound for its first derivative. Thus T_l=-(l+1)/R+O(l^-1). The finite low modes are already nonsingular. Consequently T:H1/2(Σ)→H-1/2(Σ) is bounded and T-T_0 is compact, where T_0 has multipliers -(l+1)/R.

The reference form a_ref(v,v)=∫Ω0|∇v|²+sum_(lm)(l+1)/R |v_lm|² on Σ is coercive on V for its H1 norm. Otherwise normalized v_n would have gradients and outer traces tending0; compact H1→L2 in a bounded smooth domain gives a constant limit with zero outer trace, hence0, a contradiction. The compact embedding is proved by a finite flatten/reflection extension to a box and the Fourier high-frequency bound M^-2||v||H1². Therefore

 A0(v,φ)=∫Ω0(∇v·∇conjφ-k²v conjφ)-<Tγv,γφ>

is a compact perturbation of a coercive isomorphism V→V*, hence Fredholm index0. For a homogeneous solution, the imaginary part gives sum Im T_l |v_lm|²=0. All sphere trace coefficients vanish, and its outgoing extension vanishes outside. Unique continuation in the connected true exterior then gives v=0. One elementary justification is analyticity of constant-coefficient Helmholtz solutions: e^{kt}v(x) is harmonic in an extra real variable. Fredholm index0 now gives a bounded inverse A0^-1. This argument uses every spherical mode and no interior-resonance exclusion. The total plane-plus-scattered field solves A0 U=F_p, where

 F_p(φ)=<∂r p-Tp,γφ> on Σ.

This is the nonhomogeneous actual incident condition. Replacing F_p by0 would change the physical problem. Arbitrary inner Dirichlet data are solved by subtracting the collar lift and applying A0^-1, with zero incident forcing for a purely outgoing solution.

## 3. Uniform outgoing inverse, DtN and finite-order wall regularity

Pull Ωg back by Tg. Put Jg=det DTg and Ag=Jg DTg^-1 DTg^-T. The pulled form is

 a_g(v,φ)=∫Ω0[Ag∇v·∇conjφ-k²Jg v conjφ]-<Tγv,γφ>.

Since Tg is identity near Σ, both T and F_p are UNCHANGED. For ||g||C1 small, ||Ag-I||∞+||Jg-1||∞≤C0||g||C1, hence ||a_g-A0||L(V,V*)≤C1||g||C1. Reduce ε so that ||A0^-1|| C1 ε<1/2. The actual inverse satisfies

 ||a_g^-1||≤2||A0^-1||,
 a_g^-1-a_f^-1=a_g^-1(a_f-a_g)a_f^-1.

This proves uniform invertibility and operator-norm continuity at every basepoint in the chosen neighborhood. It does not assume compactness of a C∞ family or an inverse for shape control. The total U_g has a uniformly bounded pulled H1 norm. The same is true for the reciprocal testing total fields with incident exp(-ikθ·x), uniformly θ∈S², because their complete outer data F_θ are uniformly bounded. These are forward testing solutions only, not extra measured incidences.

For b∈H1/2(Γg), the uniform collar lift and the same inverse give the complete outgoing solution w with ||w∘Tg||H1≤C||b||H1/2. To define its weak physical material-outward normal trace, pair with a lift Lψ supported away from Σ. Green's identity gives

 <Λ_g b,ψ>=-∫Ωg[∇w·∇conj(Lψ)-k²w conj(Lψ)].

The minus sign is because the fluid-domain inner normal is -νg. Thus ||Λ_g||H1/2→H-1/2 is uniformly bounded. This is the full outgoing map, including all wall components and all interactions. At smooth b it is the classical normal derivative.

Here is the finite-order regularity needed for the smooth multipliers. On a fixed collar of Γ0 flatten its fixed smooth boundary, and write the pulled equation in divergence form with coefficients Ag,Jg. Their W^{3,∞} bounds and uniform ellipticity are controlled by the C^{6,1/2} safety ball (indeed fewer derivatives suffice); no derivatives above that fixed order enter. The trace of the pulled total field is homogeneous. Local tangential difference quotients, tested against the negative difference quotient of a cutoff solution, yield the H2 estimate bounded by H1 norm plus L2 forcing. Coefficient commutators use only first derivatives; Cauchy–Schwarz and a small multiple of the leading elliptic energy absorb the highest terms. The equation then solves for the second normal derivative since its normal-normal coefficient is uniformly positive. This gives all second derivatives. Repeat after tangential differentiation: the H3 estimate uses coefficients through order2 and forcing through H1, and H4 uses coefficients through order3 and forcing through H2. Mixed derivatives with two or more normal differentiations are recovered successively by differentiating the equation; the positive normal-normal coefficient again solves for the highest normal derivative. Nested cutoffs in the finite fixed charts keep all constants uniform. The forcing k²Jg u is successively in L2,H1,H2 by the already obtained lower estimates, since Jg has the required bounded derivatives. Interior collar patches use the same difference quotient argument without a boundary. Therefore

 ||U_g∘Tg||H4(collar) + sup_θ ||U_g^(-θ)∘Tg||H4(collar)≤C.

No regularity estimate at the artificial outer sphere is needed for this collar conclusion; its full inverse has already supplied the H1 control. Trace/embedding on fixed three-dimensional half-charts gives H4→C^{2,β}, any fixed0<β<1/2, after bounded reflection extension. The physical normal derivative pulled to Γ0 is a coefficient with bounded C1 norm multiplying the pulled gradient. Hence

 ||q_g||C1(Γg)+sup_θ||K_g(θ,.)||C1(Γg)≤C,

where q_g=∂νg U_g and K_g=∂νg U_g^(-θ). Their C1 norms, surface derivatives and geometry factors are uniformly comparable in the fixed atlas. These finite-order estimates are the required addition to the old fixed-geometry smoothness statement.

The same variational construction gives twice differentiable dependence along every finite smooth parameter family g+t h+s l. Coefficients depend twice differentiably in L∞, their uniformly invertible form has differentiated inverse -A^-1 A' A^-1 and its iterated product rule, and forcing on Σ stays fixed. Applying the local estimates to difference equations justifies the needed classical boundary derivatives for each smooth direction. Far-field differentiation is legitimate because Tg is identity near Σ and the outgoing sphere extension is a fixed bounded smoothing map from the sphere trace to the far field. No uniform bound in ||h||C6 is being substituted for the claimed critical bound.


### 3a. Weighted conormal continuity and the finite-order estimate in detail

Let W_g b0 denote the pulled outgoing solution with fixed pulled inner trace b0. With a fixed collar lift L, it is Lb0-a_g^-1[a_g(Lb0,.)]. The form and inverse differences above prove ||W_g-W_f||H1/2→H1≤C||g-f||C1. Define C_g by <C_g b0,ψ0>=-a_g(W_g b0,Lψ0). This does not depend on the lift, since differences of lifts lie in V. For smooth data the exact identity is C_g=Jsurf P_g Λ_g P_g^-1, where P_g is scalar composition pullback and Jsurf the area density. Thus C_g is uniformly bounded and Lipschitz in C1 as an H1/2→H-1/2 operator. The unweighted pulled normal operator is Jsurf^-1 C_g; the W1,infinity multiplier bound proved in §6 makes it Lipschitz in C2 and uniformly bounded. This spells out the density convention for distributions.

For clarity, the H4 estimate does not use an unbounded number of chart derivatives. For -div(A∇z)-k²Jz=f with homogeneous flat-face trace, test with -δ_(−t,a)(ζ²δ_(t,a)z) in each tangential direction. Discrete integration by parts leaves the positive elliptic integral of ζ²|∇δ_t z|². Coefficient commutators are bounded by ||DA||∞||∇z||2||ζ∇δ_t z||2; cutoff and forcing terms are controlled by (||z||H1+||f||2) times the same highest quantity plus lower squares. Cauchy's inequality absorbs half that quantity. Let t→0 and solve the expanded PDE for ∂33z using A33≥c>0. This proves H2. Tangential differentiation once gives a zero-trace function whose commutator source is in L2 using z∈H2, A∈W2,infinity and f∈H1; the H2 estimate and one normal differentiation of the PDE give H3. Tangential differentiation twice and the same H2 estimate give order4 derivatives with at least two tangential indices using A∈W3,infinity and f∈H2. Differentiate the normal-solving equation once tangentially and once normally to obtain order4 derivatives with exactly one tangential index. Finally differentiate it twice normally for the pure fourth normal derivative; every other highest derivative on its right has just been controlled. Nested cutoffs absorb fixed collar gaps. This proves ||z||H4(smaller collar)≤C(||z||H1+||f||H2(larger collar)) with uniform finite constants. For the homogeneous equation f=0.

The difference Z_g-Z_f of pulled total fields satisfies that equation with source div((A_g-A_f)∇Z_f)+k²(J_g-J_f)Z_f (up to the chosen overall equation sign). Uniform H4 on a slightly larger collar bounds the source H2 norm by C||g-f||C4. The H1 inverse difference was already controlled. The same H4 estimate therefore proves local Lipschitz continuity of q and K in C1 under C4 graph changes, uniformly in θ. Finite θ derivatives obey the same bounds by differentiating only the fixed smooth incident forcing on Σ. These are forward operator bounds; no controllability inverse appears.

The spectral H1/2 norm convention is also uniform: pullback is a uniformly bounded isomorphism at L2 (with Jsurf) and H1 (with induced inverse metric). In a Laplace eigenbasis with μ=1+λ, the quadratic K-functional for the pair (L2,H1) is sum t²μ/(1+t²μ)|u_λ|². Its interpolation integral at exponent1/2 is (π/2)sum μ^{1/2}|u_λ|². Endpoint operator bounds apply to each decomposition and hence to this integral, proving uniform spectral H1/2 equivalence as well as the chart version.

## 4. Exact physical reciprocal kernel

For any smooth complete inner Dirichlet datum b, let w be its actual outgoing solution and f_w its normalized far field. With P_θ=e^{-ikθ·x}, full exterior Green representation gives

 f_w(θ)=∫Γg[b ∂νP_θ-P_θ ∂νw].

Let U_g^(-θ)=P_θ+s_θ be the actual sound-soft testing total field. The bilinear Green identity for the two OUTGOING fields w,s_θ has zero sphere-at-infinity Wronskian and s_θ=-P_θ on every wall, so ∫Γg[b ∂νs_θ+P_θ ∂νw]=0. Addition yields

 F_g b(θ)=∫Γg b K_g(θ,.) dS.

The kernel is not conjugated. The usual complex norm duality remains valid by conjugating the second argument when converting this bilinear pairing to a sesquilinear one. No actual unit-plane density is replaced by a free loading. All components participate in the forward testing solve.

## 5. Complete moving-base second trace

Fix smooth g,h. On Γg put e=ν0∘Xg^-1, η=h∘Xg^-1, a=e·νg, b=e-aνg, w=aη, τ=bη. The affine material graph X_(g+th) has V=ηe=wνg+τ and acceleration d²X/dt²=0. Write v,z for first and second EULER derivatives of the actual total field. Their incident derivatives are zero, so both are outgoing and solve the homogeneous Helmholtz equation on the actual current exterior. Differentiating the zero trace once gives v=-wq. Twice gives

 z=-2 V·∇v-D²U[V,V].

For a nonaffine material path an additional term -q A·νg would appear; here A=0, not an omitted Euler acceleration. Let H=divΓνg and II(ξ,ζ)=ξ·D_ζνg. On a zero wall, U_nunu=-Hq, D²U(τ,ν)=τ·∇Γq, and D²U(τ,τ)=qII(τ,τ), obtained by differentiating U along wall curves. Also ∇Γv=-∇Γ(wq), ∂νv=Λ_g(-wq). Substitution cancels the two terms with τ·∇q exactly and yields

 z=2w Λ_g(wq)+q[H w²+2τ·∇Γw-II(τ,τ)].

Equivalently, with c=Ha²+2b·∇Γa-II(b,b),

 z=2aη Λ_g(qaη)+q[cη²+2aη b·∇Γη].

This is an Euler derivative boundary condition on the WHOLE current wall, not a normal-only formula copied to a different graph chart. q may vanish; none of these identities divides by it.


The material normal and speed transformations provide an independent transport check. For a general material path with V=wν+τ and acceleration A, differentiating orthogonality of ν to wall tangents gives νdot=-∇Γw+(DΓν)τ. It follows that wdot=A·ν-τ·∇Γw+II(τ,τ), and Jdot/J=Hw+divΓτ. Further qdot=Λ(-wq)-Hwq+τ·∇Γq. Differentiating v_t(X_t)=-w_t q_t using these identities gives the same second trace, including the acceleration term. For the affine original-base graph A=0 but νdot and wdot generally do not vanish.

## 6. Critical dual estimate with every area factor

Each component of Γg is a closed surface. Apply section4 and integrate the final transport term exactly:

 ∫Γg 2Kqa η b·∇Γη = -∫Γg divΓ(Kqa b) η².

There is no edge or artificial cap. On pullback to Γ0, if Jsurf is the area Jacobian and b0=(DXg)^-1 b is the pulled tangent vector, this identity is exactly

 ∫Γ0 [((Kqa)∘Xg) Jsurf] b0·∇0(h²)
   =-∫Γ0 div0[Jsurf ((Kqa)∘Xg) b0] h².

Thus Jsurf is INSIDE the divergence, not discarded. Define W=Kq c-divΓ(Kqa b). We obtain the full far-field formula

 D²S(g)[h,h](θ)=2 <Λ_g(qaη),Kaη>_bilinear +∫Γg W η².

For any C1 multiplier m on a two-dimensional compact surface with these uniformly controlled charts,

 ||m f||H1/2≤C_M||m||C1||f||H1/2.

Indeed split |m(x)f(x)-m(y)f(y)| by adding m(x)f(y). The difference of m is at most Lip(m)|x-y|, and the resulting kernel |x-y|^-1 is locally integrable in surface dimension2; the remaining term is the H1/2 seminorm of f. Finite charts and separated pieces add uniformly bounded L2 terms. This proves the multiplier estimate with a uniform C_M.

Let L bound all ||Λ_g||, P bound inverse pullback H1/2, and let Q and K bound q_g and K_g in C1. Geometry bounds make a,b,c and W uniformly controlled (W needs only first derivatives of K,q,a,b and bounded curvature). For each θ, duality therefore bounds the first term by

 2 L C_M² ||qa||C1 ||Ka||C1 ||η||H1/2²,

and the lower term by ||W||∞||η||L2². All these constants are uniform in g and θ. Taking the L2(S²) norm gives a finite constant

 C=√(4π) P² sup_(g,θ)[2L C_M²||qa||C1||Ka||C1+||W||∞]

with ||D²S(g)[h,h]||2≤C||h||H1/2(Γ0)². The supremum is finite by the proved uniform bounds, not compactness of a smooth graph family. Frequencies and unused higher derivatives of h never enter C. Real polarization and rescaling give the bilinear extension to H1/2×H1/2; this is only an extension of the response form, not a rough obstacle assertion.

## 7. Integrating the actual Hessian and physical limitations

For smooth g,h with segment inside the safety neighborhood, the actual response curve is C2. The Banach-valued fundamental theorem of calculus gives

 S(g+h)-S(g)-DS(g)h=∫_0^1(1-t)D²S(g+t h)[h,h]dt.

Section6 bounds this by C||h||H1/2²/2, uniformly for all segment basepoints. At g=0 the formula reduces to 2<Λ(qh),Kh>+∫KHq h², consistent with the old fixed-base derivative. It also allows the previous linearly growing high-frequency Hessians: ||χcos(ns1)||H1/2² is order n, so no contradiction or weaker-norm improvement is claimed.

Apply the theorem separately to two initial physical obstacles. Subtraction gives the stated sum of remainder bounds and each derivative uses its OWN q and complete outgoing F. For arbitrary crossing or hidden parts, neither field is evaluated inside the other obstacle. At current-normal charts the derivative is F1(-h1q1)-F2(-h2q2); original-base coordinates retain their respective a factors. If the initial closed obstacles have Hausdorff distance δ>0, each ambient displacement smaller than δ/4 preserves a positive Hausdorff distance between the two compact sets by the triangle inequality. This is an optional local distinctness restriction, not an original-class reduction.

The theorem says nothing about solving J h=-R. It supplies a finite forward quadratic upper bound, without a numerically useful value, an actual right inverse, affordable C6,1/2 controls, uniform cumulative margin, or a zero-residual endpoint. An objective Hessian is ||DS h||²+Re<R,D²S[h,h]>; the norm estimate or growth of D²S does not give its sign. No stationary-Hessian claim is reproved. The original full uniqueness/counterpair alternative remains unresolved.


## 8. Complete hostile identity checks

### 8.1 Translation of the actual obstacle and its exact unit-plane field

For a constant c∈R³ let D_t=D+tc. The exact solution is

    U_t(x)=exp(ikt c·d)U(x−tc).

Its incident part is exactly p(x), not a rescaled physical incidence. Thus

    w=(ik c·d−c·∇)U,
    z=(ik c·d−c·∇)²U,
    f_t(θ)=exp(ikt c·(d−θ))f(θ).

Let v=c·ν, τ=c−vν. Then ∇_Γv=(D_Γν)τ, so τ·∇v=II(τ,τ), and

    Λ(vq)=−ik(c·d)q−Hvq+τ·∇q.

Substituting into the complete general second-trace formula in section5, with A=0, yields

    z|Γ=−2ik(c·d)vq−Hv²q+2vτ·∇q+qII(τ,τ),

which is exactly the trace of (ik c·d−c·∇)²U by the wall Hessian decomposition in section5. The outgoing uniqueness then gives the exact second far-field derivative −k²[c·(d−θ)]²f. This checks the H and II signs with an actual physical scattering family.

### 8.2 A fixed surface under tangential reparametrization

Let X_t be a diffeomorphic reparametrization of one unchanged Γ, with V=τ tangential. Then v=0 and differentiating ν·V=0 along surface curves gives A·ν=−II(τ,τ). Formula the complete general second-trace formula in section5 gives z=0, as required by an unchanged physical obstacle. Omitting the acceleration would instead produce the generally false nonzero trace −qII(τ,τ). Conversely, the straight map x+tτ(x) has A=0 and genuinely leaves the surface at second order, so its second trace −qII(τ,τ) is correct.

### 8.3 Pure normal affine base and sphere sign check

At g=0, V=hν₀, τ=0 and A=0. Formula the complete general second-trace formula in section5 is exactly 2hΛ(hq)+Hh²q. On an outward sphere H=2/r, matching U_{νν}=−2q/r. This is the inherited C089 formula with its original orientation.

### 8.4 q zeros and disconnected boundaries

Every proof line involves multiplication by q or tangential derivatives of q, never division. At a zero of q, the nonlocal term 2vΛ(vq) need not vanish; it is retained. Thus replacing the Hessian by a local factor q times a scalar would be an additional false simplification. All integration by parts is componentwise on closed surfaces and every Λ is the complete exterior operator, so no disconnected-component feedback is omitted.

### 8.5 The area-weight hostile test

Already on a periodic one-dimensional parameter circle, an identity without the density term fails: let J(t)=2+sin t, A(t)=1, β=∂t and h(t)=1+cos t. Then

    ∫₀^{2π} J A β(h²)dt=−∫₀^{2π}J' h²dt=−2π,

while the incorrect expression −∫J div(Aβ)h²dt is zero. This is an auxiliary exact chart-density test, not a physical obstacle counterexample. It isolates precisely the missing ∇J contribution that the exact pullback identity in section6 retains. The higher-dimensional surface identity follows from the same product rule and divergence theorem.

### 8.6 High-frequency controls and false endpoint claims

The inherited wall-frequency family h_n=χ cos(ns₁) has ||h_n||_{H^{1/2}}² of order n, consistent with an order-n Hessian. It does not contradict the uniform Hessian bound in section6. The inherited exclusion for H^s-squared remainder bounds at s<1/2 therefore remains intact. This proof does not assert a sharper-than-critical bound, an H^{1/2} geometry class, a residual-energy negative direction, or an actual right inverse.


## 9. Exact source and dependency scope

All bearing analytical mechanisms are proved in sections1–7. The complete fixed-domain outgoing argument was read in the supplied C089 SUBMITTED_PROOF_REQ1.md Appendix F and reproduced here. The exact actual second Euler and reciprocal identities in its A1/A3 modules were read in full; current transport, uniformity and critical bounds are supplied here rather than inferred from an old verdict. The old stationary-Hessian results of phase061/062 and their errata were located/read narrowly for scope and are NOT proof premises. C089 later uniform-bound and finite-family notes remain author research and are NOT silently accepted dependencies.

Primary context: Martin Costabel and Frederique Le Louer, Shape derivatives of boundary integral operators in electromagnetic scattering, Part I; paper_id=CLL2012-PartI, arXiv:1105.2474v2, https://arxiv.org/abs/1105.2474v2. Definitions2.1/2.3, Theorem4.5 and Corollary4.6 with their relevant complete proofs were read in the locally downloaded/extracted text. Their pseudo-homogeneous class denotes order of the surface operator, not simply the homogeneity degree of a kernel. Their shape differentiability is in a smooth Frechet deformation topology and retains the surface Jacobian. It is method provenance, not a supplied finite-C6 critical-norm theorem.

Gang Bao, Haoran Ma, Jun Lai and Jingzhi Li, Shape Taylor expansion for wave scattering problems; paper_id=BMLL2025-preprint-v2, arXiv:2501.03719v2, https://arxiv.org/abs/2501.03719v2. Definitions of flow/material derivatives, complete Theorem3.3 Dirichlet recurrence proof and scalar Section5.1 were read. The flow convention is not silently identified with an affine original-base graph; section5 above derives the appropriate acceleration/transport directly. The final published DOI10.1137/25M1723645 full text was not obtained, and identity of versions is not assumed.

Kress–Paivarinta, DOI10.1137/S0036139997332257: bibliographic/abstract context only; full-text access attempt failed. No theorem from that unavailable full text is imported and no priority judgment is made. Native theorem-search returns are preserved; irrelevant hits are not premises.

The fixed-base duality is a standard consequence of known forward/shape tools. The moving-base theorem is a careful finite-regularity synthesis with all transport and density factors, not a claim of new original inverse-scattering rigidity or worldwide novelty. No numerical solve, finite angular truncation, approximation certificate, formal axiom, reviewer agreement or prior verdict is a mathematical premise.

## 10. Final scoped conclusion

Sections1–3 establish an actual admissible C6,1/2-safe smooth graph neighborhood with uniform complete physical forward bounds. Sections4–6 derive and estimate the complete current-coordinate Hessian with every transport/area term. Section7 integrates it and proves the exact stated two-sided forward remainder and local distinctness preservation. This completes the standalone statement; the first original open arrow remains real residual-direction reachability with sufficient cost and safe high-regularity control. Original full-class uniqueness/exact-counterpair problem remains UNRESOLVED; formalization NOT_FORMALIZED.
