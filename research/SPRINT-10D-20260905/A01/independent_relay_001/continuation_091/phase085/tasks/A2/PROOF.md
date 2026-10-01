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

