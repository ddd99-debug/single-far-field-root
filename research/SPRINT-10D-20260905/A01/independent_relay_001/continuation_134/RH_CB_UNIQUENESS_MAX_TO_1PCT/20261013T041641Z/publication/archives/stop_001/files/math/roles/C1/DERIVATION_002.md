# C1: complete spatial pressure reconstruction for the same interaction

This continues FIRST_DERIVATION_001.md on exactly J-U001, the same k,d,p, actual fields, own normals, domains and sources. There is no second multiplier family. In this file A is the real symmetric gradient tensor difference, rho the compact intensity difference, and T_rel=A-(tr A-k^2 rho)I/2. All identities are author derivations, not service verdicts.

## 1. Distributional derivation independent of the foreign verdicts

For a smooth own-wall Dirichlet field, its mathematical zero extension W is locally Lipschitz. Its square has continuous first derivatives at the wall, since both |W|^2 and grad |W|^2 vanish there. Consequently |W|^2 has no wall delta in its distributional Laplacian. Applying the interior equation on each own fluid gives

    Delta rho = 2 tr A - 2 k^2 rho.                         (C1.3)

Define the entire vector-valued pressure measure

    m=|q_1|^2 nu_1 delta_Gamma1-|q_2|^2 nu_2 delta_Gamma2.

The doubled-stress convention in round34 and the half-stress convention in M001 give, consistently,

    div T_rel = m/2,
    integral T_rel:DX = -integral X.dm/2.                   (C1.4)

To reconstruct the sign directly, the distributional derivative of 1_G across its inner wall is +nu delta_Gamma. The one-sided trace of the half-stress is |q|^2 nu/2. Subtract the own extensions; all smooth fluid divergences vanish. This proves (C1.4) including touching or coincident patches, with no smoothness assumption on a discrepancy cell.

Both rho and A are compactly supported. The local C^{1,1} regularity of rho and boundedness of A are enough for the weak integrations below. Smooth approximation supplies the same identities and their locally integrable limits. No product of two wall delta measures is taken.

## 2. A pointwise reconstruction of the complete nonlinear wall work

For each point y in R^3 define the complete original-wall quantity

    B(y)=integral_Gamma1 nu_1(x).(x-y)/|x-y| |q_1(x)|^2 dS_x
             -integral_Gamma2 nu_2(x).(x-y)/|x-y| |q_2(x)|^2 dS_x.

The value of the integrand at x=y may be assigned arbitrarily: a point has zero surface measure. The bounded kernel makes the integrals finite and continuous in y by dominated convergence. It is not a far-field amplitude or an independently prescribed source. Every q_j is still the actual response to coefficient-one p.

Apply (C1.4) to X_y(x)=grad_x|x-y|. One rigorous route first uses |x-y| smoothed at y and a cutoff equal to one on the fixed compact support of T_rel and m, then passes to the limit. Its Hessian K=(I-e tensor e)/|x-y| is locally integrable in dimension three. The weak identity and (C1.3) give

    -B(y)/2 = integral A(x):K(x-y)dx
                             -(1/4)integral Delta rho(x) Delta|x-y|dx.

Now Delta|x-y|=2/|x-y| and Delta(1/|x-y|)=-4pi delta_y. Moving the Laplacian distributionally is allowed because rho is compactly supported. Hence the exact pointwise formula is

    B(y) = -4pi rho(y) - 2 integral A(x):K(x-y)dx.          (C1.5)

The two distributional constants can also be checked by small spheres: the radial flux of grad(1/r) through S_epsilon is -4pi, while Delta r=2/r away from the origin has no additional delta. This gives Delta^2 r=-8pi delta.

Pair (C1.5) with the actual rho(y). Absolute integrability of the volume pair follows from bounded compact rho,A and the locally integrable 1/|x-y| kernel. For the surface-volume pair the kernel grad|x-y| is bounded. Therefore Fubini gives

    P=integral rho(y)B(y)dy,
    P=-4pi integral rho^2-2 Q,

exactly (C1.2). Thus the pointwise pressure formula reconstructs the complete interaction; it does not remove its boundary work. It also checks all factors in the field-correlated commutator derivation by an independent integration route.

## 3. All actual discrepancy and hidden terms, without a finite partition

For almost every point write

    rho=r_1-r_2+r_H,
    A=A_1-A_2+A_H,

where r_1=1_M1 |U_1|^2, r_2=1_M2 |U_2|^2,
r_H=1_H(|U_1|^2-|U_2|^2), A_1=1_M1 Re(grad U_1 tensor grad conjugate U_1), A_2 similarly, and A_H=1_H(A(U_1)-A(U_2)). On common material and on E every term is zero. These are aggregate measurable sets, not a claim of finitely many smooth cells.

For a scalar r and tensor C, set Q(r,C)=double_integral r(y) C(x):K(x-y)dxdy. The full expansion is

    Q = Q(r_1,A_1)+Q(r_2,A_2)
          -Q(r_2,A_1)-Q(r_1,A_2)
          +Q(r_H,A_1)-Q(r_H,A_2)
          +Q(r_1,A_H)-Q(r_2,A_H)+Q(r_H,A_H).             (C1.6)

Only the first two self terms have a sign from kernel positivity. The cross terms carry their displayed signs. No hidden term is omitted. In particular even declaring H empty would leave the two negative cross interactions. Keeping the hidden terms is not merely a change in notation: the same actual U_1,U_2 supply both r_H and A_H.

There is no pointwise sign from the Helmholtz equation alone. The exact local Helmholtz solutions a(x)=sin(k x_1), b(x)=cos(k x_1) have, at x=0, rho=-1 and A=k^2 e_1 tensor e_1. At y=t e_2, t nonzero, rho(y)=-1 and

    rho(y) A(0):K(-y)=-k^2/|t|<0.

This is a minimal local PDE test of the inference that the mixed kernel integrand is nonnegative. It is neither an outgoing unit-plane obstacle pair nor a counterexample to integrated Q>=0 on actual matching pairs. No radius, root, mode, donor, or physical configuration was searched. It rejects only a suggested local sign argument.

## 4. Strict nesting gives a genuine necessary source inequality, with its cost

If closure(D_1) is contained in D_2, then H is empty, O_2 is empty, and on Omega=D_2 minus closure(D_1),

    rho=|U_1|^2, A=Re(grad U_1 tensor grad conjugate U_1),

with both zero off Omega. No assumption on the shell spectrum has been used. Positivity of K now is legitimate, and (C1.5) yields for every y

    B(y)<=-4pi 1_Omega(y)|U_1(y)|^2<=0.                  (C1.7)

This is a full-source necessary inequality for a hypothetical nested pair. The entire angular field and both actual normal datasets occur in B. Where U_1(y) is nonzero in Omega the inequality is strict. Pairing by rho yields

    P<=-4pi integral_Omega |U_1|^4<0,
    -P=4pi integral_Omega |U_1|^4
             +2 double_integral_Omega^2
                |U_1(y)|^2 |(I-e tensor e)grad U_1(x)|^2/|x-y| dxdy.

The shell field is nonzero by continuation in its own connected exterior and the original p at infinity. Thus this specific interaction has not produced a free positive signal: the original two-wall pressure is necessarily negative. Nothing in (C1.7) contradicts known fixed-frequency data. Calling it an incompatibility would require an additional actual-source argument.

## 5. What exact force and torque cancellation do, including the tail

Let the complete finite tensor and scalar moments be

    G=integral A(x)dx, N=integral rho(x)dx.

Integrating (C1.3) gives tr G=k^2 N. Constant and linear tests in (C1.4), with fixed cutoffs off the compact support, give

    integral dm=0,
    integral x_l dm_i=-2 G_(il).                         (C1.8)

Indeed integral(tr A-k^2 rho)=0, so integral T_rel=G. The matrix G is real symmetric; the antisymmetric moment vanishes (equal torque), but the symmetric moment is generally nonzero. Its trace gives integral x.dm=-2k^2 N, exactly M001's dilation calculation in the nested case.

For y=R eta, |eta|=1 and R outside a ball containing the pressure support,

    (x-y)/|x-y|=-eta+(I-eta tensor eta)x/R+O(R^-2)

uniformly on that support. The constant force term vanishes, but the next term is

    B(R eta)=-(2/R)[tr G-eta.G eta]+O(R^-2).             (C1.9)

The same expansion follows directly from (C1.5), since rho(y)=0 there and K(x-y)=(I-eta tensor eta)/R+O(R^-2). Thus no tail or moment was lost. In the strictly nested case the leading coefficient is minus twice the transverse gradient energy of the full shell field. That energy is positive in every direction: zero transverse gradient of a compact H_0^1 zero extension would make it constant on almost every transverse plane, hence zero. This is a diagnostic identity, not an extra incident measurement.

More generally, P is unchanged on replacing X by X-c for any constant c. Torque also removes any skew-linear piece. Neither operation removes the nonlinear Hessian of X or its symmetric moment. Even a replacement by the first affine Taylor term retains G in (C1.8). Equality of complete farfields at this one fixed k is not equality of shape derivatives, frequency derivatives, or arbitrary off-shell pressure probes.

## 6. Mechanism decision and exact first open arrow

This finishes the selected fixed interaction. It gives the discrepancy square, the complete mixed term, the pointwise spatial pressure formula, a nested necessary pressure inequality, and the exact surviving pressure moment and tail. It does not retain the conditional positive common collar from round34: any common frozen test makes its two E currents identical. Here a positive discrepancy square replaces that canceled signal, and its complete source cost has been paid explicitly.

The ONLY first open arrow for this chain remains an independent actual-source proof of

    2 Q[rho,A]+P[rho,q]>=0

for a distinct lawful matching pair (or on a precisely stated new subclass). The identity itself instead gives -4pi||rho||_2^2. Neither positivity of a kernel, full force/torque cancellation, the own Helmholtz equations, nor the imported complete modulation/cutoff calculations supplies the needed opposite sign. The local test does not refute an estimate exploiting additional actual-source structure.

This is a mechanism boundary, not a proof of impossibility of other comparisons. No source-free positivity statement is promoted to a physical claim. N/X/CB/SC stay OPEN; no coverage increase is claimed.

## Reproducibility and limitations

Use the hypotheses and notation in FIRST_DERIVATION_001.md. Check the zero-trace Laplacian (C1.3), stress divergence (C1.4), the small-sphere constant -4pi, and integrate (C1.5) by the actual rho. Check (C1.8) with coordinate vector tests and use its matrix moment in the explicit Taylor expansion to obtain (C1.9). These are exact analytic computations; no floating-point evidence or executable computation is offered. The role's file hashes bind the text, not mathematical acceptance. FRESH_NOT_SUBMITTED; NOT_FORMALIZED.
