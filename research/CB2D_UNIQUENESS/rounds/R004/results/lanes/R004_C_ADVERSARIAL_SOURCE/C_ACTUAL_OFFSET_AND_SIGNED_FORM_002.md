# R004 C / full original-source offset and its exact signed limitation
RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH. This is a reconstruction of SUPERVISOR_MATH_002/003/005, not an exclusion or a nonauthor certificate. Original fixed k,d, unit plane p, actual q and original full F are retained.

## Statement
Let gamma=alpha(U,H#)-alpha(U#,H) on the original logarithm cover, and let b(Q) be its integral over a lifted positive z deck based at Q. Then b=-iK, where K is the already existing M002 invariant. Put lambda_t=(ik/2)e^(-it), mu_t=(ik/2)e^(it), and
E_ts=exp[(lambda_t-lambda_s)z+(mu_t-mu_s)w].
For the original Fourier coefficients F_m=(1/(2pi))int F(t)e^(-imt)dt,
T0(z,w)=(1/(4pi^2))int int F(t)conjugate(F(s)) i cot((t-s)/2)(E_ts-1)dt ds
is the entire primitive dT0=alpha(H,H#), T0(0)=0, and the actual invariant is
K=T0-sum_{m in Z, m!=0} sign(m)|F_m|^2.                       (1)
The complete sum converges. No physical field is extended through its original wall.

On the physical plane x, define f_x(t)=F(t)exp(ik theta_t.x) and its Fourier coefficients f_{x,m}. Then
K(x)=-sum_{m!=0}sign(m)|f_{x,m}|^2,
|K(x)|<=N=(1/(2pi))int|F|^2.                                (2)
This is a signed identity, not positivity. At H(x)=0, f_{x,0}=0, and K(x)=0 means equality of its positive and negative Fourier energies; this alone is not contradictory.

## 1. The normalized entire primitive
The full actual Herglotz formulas are H=(1/(2pi))int F(t)e^(lambda_t z+mu_t w)dt and H#=(1/(2pi))int conjugate(F(s))e^(-lambda_s z-mu_s w)ds. The apparent pole in T0 is removable because E_ts-1 vanishes to first order in t-s on the angular circle. On compact field sets every field derivative has the same cancellation or an extra factor lambda_t-lambda_s or mu_t-mu_s. Compact dominated differentiation is therefore legitimate. The identities
i cot((t-s)/2)(lambda_t-lambda_s)=lambda_t+lambda_s,
i cot((t-s)/2)(mu_t-mu_s)=-(mu_t+mu_s)
give exactly dT0=alpha(H,H#). This integral is ordinary, with no principal value. The zero origin normalization and reflection of its differential give T0#=T0.

## 2. A paid original-source coefficient bound
Choose a>0 with |y|<=a on the full original source and put Q1=int_Gamma |q|ds. The original source formula and the exponential power series (equivalently the integer Jacobi-Anger expansion) give
F_m=-(-i)^m int_Gamma J_m(k|y|)e^(-im arg y)q(y)ds.
At y=0 interpret J_m e^(-im arg y) by its continuous series. The J_n series gives, for n>=0,
|J_n(t)| <= (|t|/2)^n/n! * exp(|t|^2/4).
Integer parity J_-n=(-1)^n J_n therefore yields
|F_m| <= Q1 exp(k^2 a^2/4)(ka/2)^|m|/|m|!.                 (3)
This uses the compact original q, not generic smoothness of an arbitrary angular density.

## 3. Normal convergence on a fixed original exterior deck
Fix R>a and the actual loop z=R exp(it), w=R, 0<=t<=2pi. Its canonical continuation has r=R exp(it/2), theta=t/2; it winds once about the entire original material and hence is one positive deck for log P even if the polar origin differs from a0.

For n>=1 the exact integer Y_n series consists of:
-(zeta/2)^(-n)/pi times sum_{j=0}^{n-1}(n-j-1)!(zeta^2/4)^j/j!;
(2/pi)log(zeta/2)J_n(zeta);
-(zeta/2)^n/pi times sum_{j>=0}[psi(j+1)+psi(n+j+1)](-zeta^2/4)^j/[j!(n+j)!].
On the fixed half-circle zeta=kr, the finite part has modulus <=C_R(n-1)!(2/(kR))^n. The logarithm is bounded on its continued branch. Using |psi(j+1)|+|psi(n+j+1)|<=C(n+j+1), the regular series is <=C_R(n+1)(kR/2)^n/n!. Its ratio to (n-1)!(2/(kR))^n tends to zero as n grows. Thus, after increasing C_R for finitely many n,
|H_n^(1,2)(kr)|<=C_R(n-1)!(2/(kR))^n.                    (4)
Negative orders have the same absolute bound and m=0 is a finite separate term.

Multiplying (3) and (4), and noting |e^(im theta)|=1 on the loop, gives a summable bound C(a/R)^n/n for each outgoing or reflected modal term. The estimate holds normally on a small complex neighborhood of the lifted loop: for m>0 the singular-power factor is governed by (a/|w|)^m, and for m<0 by (a/|z|)^|m|. Choose that neighborhood with min(|z|,|w|)>a. On compact subneighborhoods Cauchy estimates give uniform first-derivative convergence too. Therefore gamma integrals commute with the symmetric truncations |m|<=M.

The expansion itself is the original expansion
H=sum h_m J_m(kr)e^(im theta), s=(i/4)sum h_m H_m^(1)(kr)e^(im theta), h_m=i^m F_m.
It follows without dividing by a possibly resonant J_m: angular Fourier projection of the original smooth exterior solution gives the radial Bessel equation; radiation removes its H^(2) coefficient; the stated far-field convention fixes the H^(1) coefficient as (i/4)i^mF_m. Normal convergence above continues that equality from the physical exterior to the chosen log-covered product neighborhood. Equality on the physical open totally real slice implies equality of holomorphic germs by their real Taylor derivatives. All modes remain.

The exact special-function formulas used here are DLMF 10.2.2 (J series), 10.4.1-4 (integer parity and Hankel connections), 10.8.1 (integer Y series), 10.11.6-8 (continued integer branches). Their definitions and applicable integer/complex-argument conditions were read in primary source returns runtime/WEB_RETURN_001.json and WEB_RETURN_002.json. The factorial estimates are the displayed derivation, not an imported asymptotic theorem.

## 4. Finite modal constants, including cross terms
The plane-wave part of gamma integrates to zero on a projected closed deck loop because alpha(p,H#)-alpha(p#,H) is entire and closed. Thus b is computed with the original s and its reflected s#.

For a finite expansion define the (m,n) pair
gamma_mn=alpha(s_m,H#_n)-alpha(s#_n,H_m),
eta_mn=alpha(H_m,H#_n).
Each is closed and has the same one-deck relation gamma_mn -> gamma_mn-i eta_mn. Its physical-circle period vanishes: if m!=n, the angular coefficient carries e^(i(m-n)theta); if m=n, its angular coefficient is identically zero by the explicit diagonal calculation below. Thus gamma_mn is exact on the log(zw) cover of (C*)^2, whose fundamental group is the physical loop. Its deck integral b_mn is well-defined, is single-valued on the base, and satisfies db_mn=-i eta_mn. Since eta_mn has an entire primitive, b_mn extends to C^2 up to a fixed constant.

Rotation (z,w)->(e^(i beta)z,e^(-i beta)w) gives this pair and its actual deck integral weight e^(i(m-n)beta). The extended value at the fixed origin is therefore zero if m!=n. This is covariance of terms in the ORIGINAL outgoing expansion, not a family of physical experiments.

For m=n, direct polar differentiation gives
gamma_mm=-m|h_m|^2 J_m(kr)Y_m(kr)dr/r,
eta_mm=2m|h_m|^2 J_m(kr)^2dr/r.
Shrinking the explicit modal half-circle, not the original field through its wall, and using J_m(t)Y_m(t)->-1/(pi|m|) for m!=0, gives b_mm(0)=i sign(m)|h_m|^2. The limit follows directly from the first J and Y series terms; for n=1 its error is O(t^2 log t), and for n>1 the remaining singular products have positive even powers. The same estimate is uniform on the half-circle. The m=0 formula vanishes identically. Hence K_M=i b_M=T0_M-sum_{0<|m|<=M}sign(m)|F_m|^2.

On the one fixed exterior loop, (3)-(4) give b_M->b for the ACTUAL source. On every compact set of C^2, H_M,H#_M and their derivatives converge to H,H#, so the radial-integral normalized primitives T0_M converge to T0. Evaluate the equality at the fixed exterior base point, pass to the limit there, and then use the entire primitive identities. This proves (1). No near-origin outgoing infinite series is integrated.

## 5. Signed Fourier representation and limit of its force
For smooth angular factors define the symmetric periodic principal-value bilinear form
I(E)=(1/(4pi^2))PV int int F(t)conjugate(F(s))i cot((t-s)/2)E_ts dt ds.
The difference I(E)-I(1) is the nonsingular T0 integral. Direct integration of the Fourier modes gives
(1/(2pi))PV int i cot(delta/2)e^(im delta)d delta=-sign(m) for m!=0, and zero for m=0.
For m>0 use sin(m delta)cot(delta/2)=1+cos(m delta)+2sum_{j=1}^{m-1}cos(j delta); negative m follows by parity. Fourier convergence for smooth factors justifies passage from polynomials. Therefore I(1)=-sum sign(m)|F_m|^2 and K=I(E).

On the physical slice E_ts=e^(ik theta_t.x)e^(-ik theta_s.x), giving (2) by Parseval. This principal-value rewriting must not be confused with the original ordinary T0 integral. It proves boundedness on physical points and retains signed cancellation; it gives no off-diagonal positivity. In particular the exact abstract diagnostic in C_SOURCE_ACTION_RECONSTRUCTION_001 realizes a zero-K common component despite ambient nonzero K.

## Scope and first unpaid implication
Formula (1) determines the old constant from the original data. It does not exclude corner high-sheet tails or positive-mass mixed arrivals. To do so one still needs that the SAME actual S cannot approach a zero-K common source component while satisfying the complete original source equations and common Psi=0. No assertion here identifies hidden physical fields, changes q, or closes N2, X2 or CB2D.

## Reproduction
Read the actual M002/B002 definitions and C001. Recompute the removable cotangent kernel, (3), the three Y-series bounds, the half-turn signs and rotational cross-term constants. Take the infinite limit on the fixed exterior loop before using the entire extension. Recompute the Fourier multiplier sign on e^(im delta). No executable numerical artifact and no whole-problem verification is claimed.

