# R005/A — Actual source phase, common-zero normal ratio, and a failed defect closure

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH. This is a second source-sensitive attack on mixed arrivals. It preserves the original coefficient-one p, actual q, both phases, all resonant kernels, actual S and arriving logarithms. It supplies auxiliary exact deductions and a precise failed closure; it does not prove M.

## 1. Full hypotheses and dependencies

Use the original strict nested hypothetical pair and the same canonical R002 M004 lift. Put lambda=(ik/2)e^(-i alpha), eta=(ik/2)e^(i alpha), so lambda eta=-k^2/4. On the logarithm cover X, f=U and g=U# solve f_zw=-k^2 f/4, g_zw=-k^2 g/4, and vanish on S.

Every z or w derivative is taken in an ACTUAL local branch chart of X. In the ambient notation exp(ell)=(z-a0)(w-bar(a0)), the corresponding globally defined lifted vector fields are D_z=partial_z+(z-a0)^(-1)partial_ell and D_w=partial_w+(w-bar(a0))^(-1)partial_ell. In particular these are not derivatives of V-H ell/(4pi) with ell artificially held fixed. Their compositions and restrictions to S are holomorphic.

The complete R001 B/BOUNDARY_JET_PROOF_001 was read, including its conformal flattening, bounded-potential Carleman estimate, first harmonic polynomial, normal quotient and every-fixed-phase nontriviality. Its actual consequence used here is: for every fixed real beta, every zero of Re(exp(-i beta)q(s)) has finite tangential order. The original plane wave proves each such real field is nontrivial, because its undamped incident cosine cannot be canceled by the outgoing O(r^-1/2) field. This is an operation on the original field, not another illumination. No statement about H or off-physical source kernels is inferred from this boundary theorem.

R002 full source/one-sided trace and M004, and R003 actual angular measure, are the same fully read dependencies as MIXED_BOUNDARY_SYMBOL_001. Complete current formulas below are direct calculations. No external theorem from search_002 is imported.

## 2. Projective source phase has a finite critical set

### Statement

The map

    r_q(s)=bar(q(s))/q(s)

extends uniquely to a smooth circle-valued map across every zero of q. Its derivative has only finitely many zeros on the compact source circle. Every such zero has finite order. Consequently the original source circle can be divided into finitely many open intervals on which its projective phase is strictly monotone, with isolated critical and zero-density points kept as endpoints. This does not assert a fixed orientation or a nonzero topological degree.

### Proof

The original fixed-phase theorem makes the zero set of q finite. At a zero s0, choose the least m for which q^(m)(s0)!=0. It exists because the real normal trace already has finite order. Repeated smooth division gives

    q(s)=(s-s0)^m c(s),  c(s0)!=0.

Hence r_q=bar(c)/c is a unique smooth extension through s0. Away from q zeros this is ordinary division.

On each such local chart choose a smooth real argument theta of c, so c=|c|exp(i theta). Then r_q=exp(-2i theta). Suppose theta'(s) were flat at s0. Integrating shows theta(s)-theta(s0) is flat there. Therefore

    Im(exp(-i theta(s0))q(s))
      =(s-s0)^m |c(s)| sin(theta(s)-theta(s0))

is flat at s0. This contradicts the finite-order theorem for the ONE fixed phase theta(s0)+pi/2. The argument also applies at a nonzero q point with m=0. Thus theta', and equivalently r_q', cannot be flat at any point where it vanishes.

A smooth real function with finite order at a zero has no other zeros in a sufficiently small punctured interval around it, by its first nonzero Taylor monomial. Apply this to theta' in each chart. The zero set of r_q' is closed and every zero is isolated; compactness makes it finite. Between these finitely many points the derivative of a local real phase has constant nonzero sign. This proves the assertion.

Equivalently, W_q=Im(bar(q)q') satisfies W_q=(s-s0)^(2m) Im(bar(c)c'); its finite-order zeros and the projective extension must be distinguished. Merely saying q is nonzero almost everywhere would not prove this stronger phase statement.

## 3. The actual normal ratio on S is nonconstant and angularly noncritical

On a noncharacteristic graph w=phi(z), set

    A=U_w(z,phi(z)), B=U#_w(z,phi(z)), rho=B/A.

The ratio is the restriction of a globally meromorphic function on S, since the ambient derivative fields are holomorphic on X and the actual R is holomorphic. It is not a second density or a free phase parameter. Define the actual ambient derivative expression

    W_S=U_w U#_ww-U#_w U_ww.                         (3.1)

Its pullback to S is holomorphic. Neither U_w, U#_w nor W_S vanishes identically on S. For the first two assertions, use an actual physical outer-wall point with nonzero normal derivative. Such a point exists by smooth-wall Cauchy uniqueness and nontriviality of U. At the physical wall U_w=-i q_+/(2 bar(tau_+)), and the same formula holds for U# with bar(q_+).

Suppose W_S vanished identically. On an initial physical graph where A!=0 and phi'!=0, the PDE gives U_wz=U#_wz=0, so

    d rho/dz=phi' W_S/A^2=0.                         (3.2)

Thus rho=kappa is constant there. The holomorphic Helmholtz solution h=U#-kappa U then has both h=0 and h_w=0 on that graph. Also h_z=-phi' h_w=0. In the analytic coordinates (z,t=w-phi(z)), the coefficient of h_tt in the Helmholtz equation is -phi'(z), nonzero. Differentiating the equation repeatedly expresses each next transverse derivative through previously zero Cauchy jets and tangential derivatives. Hence every transverse Taylor coefficient is zero. The analytic identity theorem gives h=0 on a neighborhood, then on connected X.

On the physical far exterior this would imply

    exp(-ik d.x)-kappa exp(ik d.x)=O(|x|^-1/2).

Along a ray with d.theta!=0 the two frequencies are distinct. Multiplying by each opposite frequency and averaging on [R,2R] forces both coefficients 1 and -kappa to vanish, an impossibility. Therefore W_S is not identically zero. This proof uses the original plane, rather than an arbitrary real-phase Helmholtz wave.

The actual finite angular arrivals carry finite R and finite one-sided derivatives of the full source fields. Thus U_w, U#_w and W_S, composed with the actual disk cover, have finite angular traces. Each is a holomorphic disk function not identically zero. R003's no-growth angular uniqueness therefore makes each zero-trace set mu-null. On a regular mixed collar, phi' is also nonzero, and (3.2) proves that rho has nonzero one-sided derivative at almost every actual mixed arrival.

This conclusion does not control the derivative uniformly over all sheets. It does not imply |rho|=1 at a mixed point, nor identify rho with r_q.

## 4. The exact remaining phase mismatch

The symbol defect in the first draft is

    Delta=qB-bar(q)A=qA(rho-r_q).                     (4.1)

Both factors q and A are nonzero at almost every actual source mixed arrival. The two preceding sections therefore reduce its generic vanishing to the precise mismatch rho-r_q. They do not prove that mismatch nonzero or finite type.

In particular, two noncritical phase maps can agree to infinite order. An explicit phase-only diagnostic on a small real interval is

    epsilon(t)=exp(-1/t^2) for t!=0, epsilon(0)=0,
    q_0(t)=exp(i[t+epsilon(t)]),
    rho_0(z)=exp(-2iz).

After shrinking the interval, 1+epsilon'(t)>0. Every real fixed-phase projection of q_0 has only simple zeros there, and rho_0 is entire and noncritical. Yet

    rho_0(t)-bar(q_0(t))/q_0(t)
      =exp(-2it)[1-exp(-2i epsilon(t))]

is flat and nonzero in every punctured neighborhood of zero. This tests only the proposed implication from the TWO phase regularity conclusions to a finite-order mismatch. It is not an actual scattering density, does not satisfy the full source equations, and does not refute the original target. Its role is to show exactly why an actual-source correlation theorem is still needed.

If Delta vanishes on an entire actual source interval, then rho|Gamma=r_q and rho maps that source interval into the unit circle. Nonzero rho' provides an intrinsic conformal boundary coordinate. It does not extend the original physical coordinate through a nonanalytic Gamma. Invoking Schwarz reflection of rho across a real line after replacing the original geometry by that coordinate would not establish a Schwarz function for Gamma.

One can also see the retained forcing directly. Wherever rho(z) is defined, set H_0=U#-rho(z)U. On the actual graph H_0=0 and (H_0)_w=0, but

    (partial_z partial_w+k^2/4)H_0=-rho'(z) U_w.       (4.2)

Thus zero Cauchy data on S do not make H_0 zero unless the right side is also zero. The nonzero derivative conclusion in section 3 is precisely why that forcing must remain. Formula (4.2) is a different defect from the old action variation; it does not cancel into a positivity statement.

### Exact local PDE test of the degenerate branch

The stronger proposed implication, that the local Helmholtz equations plus nonconstant physical phase and nonconstant normal ratio prohibit Delta=0 on a mixed collar, also fails. This is an abstract local test of this specific new arrow, not a physical experiment or obstacle construction.

Fix the SAME k>0 and set

    a=2k/sqrt(3), gamma=k/sqrt(3), ell=2pi/a,
    h(y)=exp(gamma y)+i exp(-gamma y),
    h#(y)=exp(gamma y)-i exp(-gamma y),
    V(x,y)=sin(a x)h(y), V#(x,y)=sin(a x)h#(y).

Since a^2-gamma^2=k^2, both fields solve Helmholtz. They are conjugates on the real plane and vanish on x=0 and x=ell. At x=0, with normal toward x>0,

    q_0(y)=a h(y),
    Im(bar(q_0) q_0')=-2a^2 gamma !=0.                (4.3)

The second common zero graph is w=2ell-z. At the mixed source point z=iy, w=2ell-iy, its complex physical coordinates are X=ell, Y=y+i ell. Now a ell=2pi and gamma ell=pi, so h(Y)=-h(y), h#(Y)=-h#(y). Hence

    A=V_w=-(a/2)h(y)=-q_0/2,
    B=V#_w=-(a/2)h#(y)=-bar(q_0)/2,
    Delta=q_0 B-bar(q_0)A=0.                         (4.4)

Nevertheless rho=B/A=h#/h is nonconstant. Direct differentiation gives

    d rho/dy=4i gamma/h(y)^2 !=0,
    W_S=V_w V#_ww-V#_w V_ww=-a^2 gamma !=0.           (4.5)

The graph is regular with phi'=-1 and, for z in a sufficiently small x>0 collar, w lies strictly in Re w>0. Thus it has exactly the local mixed geometry, noncritical source projective phase, noncritical common-zero normal ratio, and identically zero mixed defect. Equations (4.3)-(4.5) are exact algebraic calculations; no numerical residual is involved.

This example lacks a compact Jordan source and the original unit-plane-plus-outgoing condition. It therefore does not satisfy the full task and cannot refute M. It shows that ALL the preceding local phase/PDE conditions still need a global original-source input. In particular replacing (4.2)'s forcing by zero would wrongly exclude this explicit local solution.

## 5. The plane-annihilated current on the same graph

This calculation was pursued as a different global input, then checked against the prior pressure identity. It does not promote that old identity.

Let r=phi'(z), A=U_w|S, B=U#_w|S, and prime denote differentiation along z on the actual graph. Since U=U#=0 and U_zw=U#_zw=0 there,

    U_z=-rA, U#_z=-rB,
    U_ww=A'/r, U#_ww=B'/r,
    U_zz=-(rA)', U#_zz=-(rB)'.                       (5.1)

Define the original-plane annihilators

    v_z=(partial_z-lambda)U,
    v_w=(partial_w-eta)U.

On the physical exterior these act only on the outgoing s, because they annihilate the EXACT original p. Their reflected companions are

    v_z#=(partial_w+eta)U#,
    v_w#=(partial_z+lambda)U#.

For alpha(f,g)=g(f_z dz-f_w dw)-f(g_z dz-g_w dw), substitution of (5.1), including the derivatives of the annihilator terms, gives

    alpha(v_z,v_z#)|S
       =[-(rAB)'+2r(lambda-eta r)AB]dz,
    alpha(v_w,v_w#)|S
       =[(rAB)'+2r(lambda-eta r)AB]dz.                (5.2)

The difference is the exact differential -2 d(rAB). The common period comes from

    2r(lambda-eta r)AB dz.                            (5.3)

On a physical zero wall with positive unit tangent tau and material-to-fluid normal nu=-i tau,

    r=bar(tau)/tau,
    A=-i q/(2 bar(tau)), B=-i bar(q)/(2 bar(tau)),
    (5.3)=(k/2)(d.nu)|q|^2 ds.                       (5.4)

The outgoing far-field multipliers are (ik/2)(exp(-i theta)-exp(-i alpha)) and its opposite-characteristic counterpart. Their squared moduli agree and equal (k^2/2)(1-d.theta). With the fixed two-dimensional normalization, an outgoing field v satisfies integral alpha(v,v#)=-||F_v||^2/(4pi) on a positive physical loop. Therefore (5.2)-(5.4) yield exactly

    -integral_Gamma(d.nu)|q|^2 ds
        =k/(4pi) integral_S1(1-d.theta)|F(theta)|^2 dtheta.      (5.5)

This is the prior pressure identity. On equal-data walls its periods agree. The original off-physical expression (5.3) has the full complex A,B,r; it is not a positive density on mixed collars. No new period obstruction is obtained from (5.2).

## 6. Full original-source elimination, including the interior identity

To test whether the missing phase correlation follows merely by adjoining the interior identity, fix an actual source point b with q(b)!=0 and set kappa_b=bar(q(b))/q(b). This is now one fixed constant while the source variable a and field variables z,w vary. Define

    r_b(a)=bar(q(a))-kappa_b q(a),
    P_b=p^(-1)-kappa_b p-(i/2)H#.

The exact original kernel difference is Phi-Phi^c=(i/2)J. Consequently, with the SAME outgoing single-layer kernel S on the SAME continued logarithm,

    U#-kappa_b U=P_b-S r_b.                          (6.1)

The two complete interior identities Sq=p and S^c bar(q)=p^(-1) give

    S r_b=P_b throughout D,                         (6.2)

with the H# term in P_b retained. No injectivity on boundary densities, no spectral inversion, and no deletion of an interior Dirichlet kernel is involved. These are algebraic operations on the original two fields; no new physical illumination is solved or supplied as data.

If q(b)=|q(b)|exp(i theta_b), then

    r_b(a)=-2i exp(-i theta_b) Im(exp(-i theta_b)q(a)).  (6.3)

Thus r_b has one fixed complex phase times a REAL original normal trace. The old fixed-phase theorem gives its finite-order zero at b; it does not make it identically zero. On the actual mixed graph, (6.1) vanishes and

    partial_w(P_b-S r_b)(b,phi(b))
        =B-kappa_b A=Delta(b)/q(b).                  (6.4)

Equations (6.1)-(6.4) retain the original plane pair, the entire H# correction, the full E/log source, and the actual arriving integer. In particular P_b cannot be replaced by p^(-1)-kappa_b p. The zero value in (6.4), when Delta=0, is a second Cauchy zero at an OFF-PHYSICAL point of a real-phase component; it is not a zero normal derivative on an open arc of the original physical wall.

This fully source-preserving elimination does not yield an independent third relation: (6.1) is an invertible constant linear combination of the old two phase equations, while (6.2) is their actual interior combination. Its genuine additional usable property is (6.3)'s fixed-real-phase finite order, already exploited in section 2. Turning (6.4) into physical infinite-order vanishing would require a further argument, contradicted as a local-only inference by (4.3)-(4.5). The compact original source may impose more, but no such implication is obtained by this elimination alone.

## 7. Source constraints retained and exact failure

All quantities in (3.1)-(5.3) are derivatives of the actual full E-Jlog source fields on the actual lift. Thus the full regular source terms, both p terms, actual source turns, and off-diagonal pairings remain. No source-series truncation, interior nonresonance, or adjustable density enters.

This attack adds two precise original-source facts: the projective phase r_q has finitely many critical points, and the common-zero normal ratio is nonconstant with nonzero derivative at almost every actual arrival. The attempted closure fails at the NEXT line: these two facts do not control rho-r_q, which is the actual mismatch in Delta. Equation (4.2) explicitly retains the nonzero forcing when one tries to convert phase matching into homogeneous Cauchy uniqueness. The independent current calculation pays no more than the known force period.

The first open arrow remains: the complete original-source relations force positive angular-mu mixed collars to be impossible. The present phase consequences alone neither prove that arrow nor refute it. Corner-only tails, N2, X2 and the whole problem remain unproved.

Reproduce the smooth division at q zeros, the fixed-phase contradiction for a flat phase derivative, the noncharacteristic Cauchy recurrence for W_S, the actual angular uniqueness step, and the exact derivatives in (5.1)-(5.2). No numerical evidence or whole-problem verification was used.

Terminal verdict: CHECKPOINT.
