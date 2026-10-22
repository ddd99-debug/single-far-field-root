# Whole statement-first check of B09's simple-C endpoint theorem

Status: independent mathematical advice only. No native verification or submission.
Reviewer: bounded helper sub53, B_simple_C_01.

## Conclusion and exact object

I found no substantive mathematical gap in the complete B09 theorem at its printed scope. This conclusion covers STATEMENT.md, the entire PROOF.md, and the entire SOURCE_COMPARISON.md together. It does not confer accepted-fact status. The checked whole is 59,492 bytes, SHA-256 5bd78a4621eb02475ac344154b2318c2068b9f69575b93ce8e012fb655319f0d.

The real increment is a smooth singular scalar domain at a simple zero of C, followed by an actual two-source endpoint restriction. It excludes same-origin rank two at normal degrees 2 and 4 and separately excludes distinct origins (2,4). It also proves a common-phase condition for the endpoint Taylor jets of the first four actual conormal coefficients. The fully evaluated n=6 source comparison supplies necessary conditions, not a contradiction. General N, X, CB and SC remain OPEN.

The independent reconstruction was frozen and hashed before reading either author proof file, main26, the author's result or natural report. This was statement/task-exposed work, not blind discovery. FREEZE_RECEIPT.json distinguishes the preparatory clock sample printed in the frozen header from the actual file-write/hash time. The frozen file was not revised after exposure.

## 1. Physical and interval scope

The candidate keeps the original coefficient-one incident plane, the same k and direction, both complete own exteriors, and both actual smooth walls. Equal data identify the fields in the unbounded common-fluid component E. The connected exposed positive quadrant lies in E, so its one-sided limits supply the common full jet. No original field is continued into material; hidden common fluid is not silently identified.

The negative interval I is fixed with C nonzero before choosing the least normal degree and the phase-image rank. This order matters: independence cannot simply be transported through a different singularity by shrinking the interval after selection. The two actual real phases are independent by the incident sinusoidal behavior along the incident ray and the decaying scattered field. Accepted whole-phase finite boundary order supplies a finite normal origin for each nonzero phase on that fixed interval. It does not itself supply finite order of an arbitrarily selected scalar coefficient.

Smoothness makes tau flat at this genuine endpoint; accepted 352e15c5acb74e86 supplies delta flatness without division. Lower sections that vanish on I are flat at zero but may be nonzero on the positive side. The accepted zero-arc equation is used on I, with its smooth coefficients retained at zero. No regular-C endpoint hypothesis is imported.

## 2. Complete smooth scalar domain

Write

    L_r u = C u'' + [C' + (r+2)D]u' + E_r u,
    E_r = (r+1)(r+3)B + (r+1)D'/2 + V,
    C = s c(s), c(0)=c1 != 0, M = -(r+2)D(0)/c1.

Coefficient extraction at degree j-1 gives c1*j*(j-M). The lower coefficient of u_l is

    j*l*C_(j+1-l) + (r+2)*l*D_(j-l) + (E_r)_(j-1-l).

The C u'' and C' u' terms combine to j*l; the source is the entire H_(j-1). For M=1 the compatibility is E_r(0)u_0-H_0=0. For M=2 the first row gives u_1=(E_r(0)u_0-H_0)/c1 and the resonant row retains [2C_2+(r+2)D_1+(E_r)_0]u_1, (E_r)_1 u_0, and H_1. A highest-source-derivative test would miss these terms.

The crucial smooth sufficiency argument is present. After division by c,

    s u'' + (1-M+s p)u' + q u = f.

For Y=(u,su'), this is sY'=A(s)Y+s f e_2, with A(0)=[[0,1],[0,M]]. Choose an integer N>max(M,0), solve all compatible coefficient rows through N, and form P=(P_u,sP_u'). Its residual is exactly s^(N+1)R with smooth R; the first coordinate residual is identically zero. This uses finite Taylor division, not convergence of a formal series.

For Y=P+s^(N+1)Z the integral equation is

    Z(s) = integral_0^1 t^(N Id-A(0))
           [(A(ts)-A(0))Z(ts)+R(ts)] dt.

I checked both kernel exponents and the boundary term. For M nonzero its norm is bounded by a constant times t^N+t^(N-M). For M=0 the kernel is t^N[Id-A(0)log t]. Both are integrable; t^((N+1)Id-A(0)) times a bounded function vanishes at t=0. The repeated root is actually included.

One short interval works for every derivative. In a differentiated successive-iterate difference, the highest derivative retains the small A(ts)-A(0) factor and gains t^j. The same contraction constant below 1/2 therefore controls it. The remaining terms involve lower derivatives. Summing the displayed recursive difference inequality and inducting proves uniform convergence of all derivatives on that interval. Integration by parts recovers the differential equation, whose first coordinate gives Y_2=sY_1'. This closes the analytic step left unpaid in my frozen reconstruction.

For homogeneous solutions, bounded A(s) gives a logarithmic-distance norm estimate. A nonzero solution has a polynomial lower bound and cannot be flat. Interior uniqueness follows from the explicit successive-integral estimate. Two smooth constructions with the same free data have identical full jets and hence coincide.

The resulting classification covers every case:

* M not a positive integer, including zero, negative integers and nonintegral roots: arbitrary u_0, unique smooth germ.
* Positive integral M: complete finite compatibility rho_r u_0+sigma_r(H)=0, with u_M independently free when compatible.
* Homogeneous resonance with rho_r=0: a two-dimensional kernel, orders 0 and M. If rho_r is nonzero, the kernel has dimension one and order M.
* Flat H: a unique flat particular solution with all free data zero, plus the entire homogeneous kernel.

No logarithmic branch is admitted to the smooth domain. No analytic Frobenius or infinite-series realization theorem is needed. This is a scalar one-sided result and does not extend a physical field into material.

## 3. Full undivided tower and delayed source

The homogeneous pieces Q_a agree with the exact gauged operator in accepted 352e15. Expanding h^-2,h^-3,h^-4 gives respectively the coefficients (a+1), a(a+1), a(a+1)/4, and 5a(a-1)(a+1)/24 in PROOF (2.1). Zero-prefactor terms are omitted before negative powers are formed.

The wall shifts are full finite coefficient extractions in f_i^q, using both rays and all lower sections. The harmonic-free transverse inverse has denominator 4(q+1)(m+q+1), including the zero cosine mode. Odd-degree determination uses sin(l*pi/2)=+1 or -1. Even-degree compatibility is exactly the remaining second-wall equation. These reconstruct the entire finite state.

A change z_j restores the complete odd response -j z_j[a C_(j+1)+e H_(j+1)]. With that response the row is K_j T_j z_j+F_j=0, K_j=j(j+2)/(j+1). Removing it would spoil the quadratic-wall cancellation.

The first-wall and averaged representatives differ by eta C_(j+2), eta=-j T_j A/[2(j+1)]. Its next odd response is zero because both first normal derivatives of that even cosine vanish on the rays. At the following degree, the projected PDE term and second-normal wall shifts give the complete Dcal_l in (2.8), including l(l^2-1)(a^2+e^2).

Thus the corrected lower source is exactly

    G_j = G_j^raw + Dcal_(j+2) F_j/[2(j+2)].

Derivatives act on the entire F_j, including geometric multipliers. The corrected row retains the arbitrary next even coordinate. Possible third/fourth derivatives in the raw column have angular modes H_j,C_j with zero Pi_(j+4) projection, justifying order at most two. On I that column is kappa_j L_j. At zero its difference from the zero-twist coefficients is flat.

The scalar recurrence consequently has the full source at every later degree. Only at the first origin is that source necessarily flat. Later source jets remain in the resonance, and a later compatibility cannot remove an earlier free resonant constant.

## 4. Same-origin restriction and arbitrary components

Two independent leading real amplitudes force a two-dimensional smooth scalar kernel: M_n is a positive integer and rho_n=0. After a constant phase choice,

    A = a h_0 + (r_0+i beta)h_M, a>0, beta!=0,
    w = Im(conj(A)A') = s^(M-1)(M a beta+O(s)).

The Abel law agrees with this power. Negative/nonintegral powers violate smoothness. The actual positive extension has the same finite Taylor coefficient, Re A stays nonzero, and (Im A/Re A)'=w/(Re A)^2 has a strict sign. Every fixed nonzero real phase combination therefore has at most one zero in the small positive interval.

On a nonzero-twist component, the entire lower rows reduce to a real triangular system. The recursion E_(i,a+1)=E_(i,a)'+E_(i,a)B includes all lower and geometric derivatives. Interior fundamental matrices and their inverses preserve real column rank. Their iterated-integral construction gives no endpoint norm estimate.

Lower rank zero would make w vanish. If the rank were one, a fixed phase annihilates the entire lower state. Its upper coefficient g and the other phase's least lower coefficient f, of degree m<n, satisfy

    g^(m+1)=c_J tau^((n-m)/2) f^(n+1).

All powers are integers. At an adjacent endpoint this makes g flat, contradicting its nonflat scalar solution on I. At both endpoints of a complete sufficiently close component it gives two zeros of g, contradicting the monotone phase ratio. Constants may depend arbitrarily on the component. If no component is adjacent, the genuine endpoint hypothesis supplies complete components with both endpoints arbitrarily close to zero. Accumulation and intervening zero intervals are therefore covered.

Lower rank must be two, impossible at n=2 or n=4. The n=4 argument retains the order-two source and annihilates its full phase state only after the legitimate component reduction.

## 5. Separate (2,4) exclusion and common phase jets

For distinct origins (2,4), one rotation makes z_2=a real on I and z_4=c+i b. The scalar equations of the two leading actual phases make a,b finite-order nonzero germs. Therefore Delta=Im(conj(z_2)z_4)=ab has finite nonzero endpoint order.

The full reduced order-four source is the real multiple b42 z_2. Only after this complete reduction does it cancel from the determinant. The two rows give

    Delta'=(alpha_2+alpha_4)Delta,
    (|z_2|)'=alpha_2 |z_2|,
    Delta^3=c_J tau |z_2|^8.

The last identity contradicts finite order at an adjacent endpoint and nonvanishing near zero at a complete component endpoint. This argument is separate from the same-origin theorem. Every distinct pair with later origin at least 6 is retained.

The stronger first-block statement also checks. The first homogeneous row makes w_2 zero at nonzero-twist points approaching zero, hence flat. The same determinant identity makes Delta flat without the distinct-origin assumption. Flatness of w_4 needs its separate argument: nonflat w_4 supplies a monotone phase ratio; in the fixed phase of z_2 on a component, f=Re z_2 and g=Im z_4 satisfy g^3=c_J tau f^5. At an adjacent endpoint this makes w_4 flat; at a complete component it gives two phase zeros. Both contradict the supposition. No estimate of a singular b42 times flat Delta is used.

A nonflat formal complex germ with flat Im(conj(z)z') has one constant real phase throughout its Taylor series: the first later imaginary term would otherwise produce a nonzero current coefficient. Flat Delta aligns the lines of z_2,z_4. Every coefficient of W_2 through W_5, and the first four actual conormal coefficients on both walls, is a real finite differential expression in these germs. Their jets share that line modulo flat germs. Their functions need not have constant phase off zero.

## 6. Full F4 and F6

I checked SOURCE_COMPARISON Section 8 against the complete accepted n=2 raw source: the radial inverse factors 16 and 24, the complete z4 odd response, both wall shifts, the Z1,Z2 factors, and every term in Sigma,VJ,Zop,G. In particular,

    F4=6[ Sigma - VJ/10 + Zop/5 + G/15 ], K4=24/5.

Sigma keeps the fifth-wall difference, cubic/quadratic products, both quartic-wall terms, the radial P term, the C4 coefficient J2, and both Z boundary contributions. The zero cosine mode has Pi6(C0)=1/3 and is retained. The actual T2 row makes Q=-delta u, so the averaged and first-wall representatives agree on the actual state. The endpoint quotient F4=(4/5)L2 u is not used instead of the full source before division by tau.

For n=6, Gcal6,Gcal7 include every Q_a W_j at their degrees. W6^0,W7^0 retain the full first-wall and odd second-wall corrections. The load is

    F6=Pi8[-Q0 W6^0-Q1 W5-Q2 W4-Q3 W3-Q4 W2]
       +8[S_(1,8)^0-S_(2,8)^0].

With (2.1)--(2.3), (8.1)--(8.3), and (9.1), this is a finite recipe for every coefficient, with no unnamed remainder. It retains wall coefficients through degree seven and derivatives through order six of u and four of v before projection. Restoring A restores A H6 and its full odd response and gives K6 T6 A with K6=48/7. The free degree-eight harmonic has no contribution.

The printed recursions for b42,b62,b64 eliminate all derivatives, including differentiation of geometric coefficients. They are complete interior formulas and carry no uniform endpoint bound.

## 7. Both original conormals and current orders

The defining functions Y-f_1 and X+f_2 have positive gradients into the respective own fluids. Zero trace makes each actual conormal W_Y or W_X times the positive multiplier in (7.1) or (7.2). The longitudinal metric term f_s+tau(r+f f_r) has the correct sign inside the square. The exact trace-normal identity already includes the longitudinal normal component; no extra A' term is omitted.

The new even coordinate has diagonal coefficient j on wall 1 and -j(-1)^(j/2) on wall 2. Full derivative reduction gives real triangular invertible maps at interior component points. The undivided maps independently preserve flatness.

At the specified orders, exact multiplication gives n^2 w for the longitudinal coefficient on both walls and

    +2n(n+2) Im(conj(A)Z) - n^2 w'/[2(n+1)],
    -2n(n+2) Im(conj(A)Z) - n^2 w'/[2(n+1)]

for the transverse coefficients. The arbitrary successor Z remains. The mixed determinant using unnormalized wall derivatives is

    ((n-1)!)^2 n^2 (M-1)! omega.

At M=1 one uses b_*', not a negative power. These are specified normal coefficients and mixed jets. Later normal sections may contribute at earlier total current degree; no first total current or radiation order is established.

For distinct origins, subtraction of the scalar equations retains the full Q=A_n A_m forcing and potential difference (m-n)[(n+m+4)B+D'/2]. If their endpoint powers agree, the leading Wronskian term cancels. The proof retains the forced equation and the transverse Q term rather than assigning a false rank.

## 8. Evaluated surviving comparison

For n=6, set Delta=Im(conj(u)v), D26=Im(conj(u)A), D46=Im(conj(v)A). The full triangular rows give

    Delta'=(alpha2+alpha4)Delta,
    D26'=(alpha2+alpha6)D26+b64 Delta,
    D46'=(alpha4+alpha6)D46+b42 D26-b62 Delta,
    w_A=-b62 D26-b64 D46.

The original lower conormal determinants are 8Delta and -8Delta. Rank transfer makes them nonzero on each relevant component; the undivided maps make them flat at zero. Their first transverse coefficient is 2Delta_i; their first possible longitudinal coefficient is -2(delta/tau)Delta_i. Derivatives of the real lower coefficient and the complete b42 term cancel as real quantities. The product has a smooth flat extension by its actual source definition, without bounding delta/tau itself.

For A=x_0 u+y_0 v, the full coordinate equations imply

    w_A=Delta(x_0 b64-y_0 b62).

Finite nonzero order of w_A and flat nonzero Delta force the full coefficient on the right to grow faster than every inverse power along relevant component points. Simultaneously,

    Im(conj(A)F6)=-(48/7)tau w_A

is flat, and F6 is flat because all lower sections are flat. These are compatible necessary conditions. No opposing upper bound or physical realizability statement is proved.

For n>6 the lower minor matrix evolves by B D+D B^T. Some minor must be nonzero on each relevant component, but no fixed pair of rows is selected beyond n=6. Later distinct-origin alternatives remain separate.

## 9. Global source and optional straight subcase

The zero extensions represent the actual own-fluid fields distributionally. With normals into fluid, L U_i^0=q_i delta_(Gamma_i) has the plus sign. The relative extension keeps hidden-fluid values and is compactly supported because equality holds outside a containing ball. For a cutoff,

    L(chi_R w_rel)=chi_R S
                  +2 grad chi_R dot grad w_rel
                  +(Delta chi_R)w_rel.

Both annular terms remain. Testing against an entire Helmholtz solution makes the complete complementary source column the negative of the local column. The four-column Gram matrix is [[G,-G],[-G,G]]. This is exact compensation, not an independent smaller-source bound. It applies separately to the actual real phases since L is real.

No regular-C radiation exponent is transplanted. Substitution of the first nonzero Wronskian derivative for its endpoint value would fail to account for arbitrary successor and later-section contributions at the same total degree.

The optional straight-arc formula first requires x=y=0. Its explicit resonance additionally requires the actual functions C=c1 s and B=0 on I. Only with all these hypotheses does j(j-M)u_j+k^2u_(j-2)=0, M=r+2, give

    rho_r=c1 k^M/[4^(M/2-1)((M/2-1)!)^2] != 0.

This excludes same-origin rank two in that subcase and retains distinct origins. It constructs no geometry and proves no general pair exclusion.

## 10. Genuine progress and remaining difficulty

I grade this bounded increment as modest but real progress toward the fixed global problem. Smooth sufficiency is a nontrivial new input at this singular endpoint. The full first-block consumer removes actual physical phase filtrations and is stronger than a formal scalar calculation. The complete resonance and source map identify the remaining obligations precisely.

The finite tower, current conversion and much of the rank-transfer mechanism overlap accepted work. MAIN26 already contained the Wronskian-power and Taylor-diagonal insight. B09 extends their scope through a smooth domain and a first-block consumer. It does not resolve the central higher-source mechanism: flat forcing remains compatible with the required divided amplification, while the exact complementary source cancels local radiation. An independent restriction on the full actual source/geometry is still missing. Other later origins remain.

This assessment records a definite local reduction without claiming a reduction of the principal physical uniqueness obstacle. It neither allocates further work nor authorizes a follow-on task.

## Method and provenance

Checks used written coefficient extraction, finite algebra and analysis. No mathematical computation, new observation, physical construction, child, worker, submission or fact mutation occurred. Six native fact reads succeeded and were identity-bound to the graph; the four carrying facts were read in full. SOURCE_AUDIT.md and READING_EXPOSURE_LEDGER.md distinguish mathematical reading from provenance bindings, overlap-only sections and logs not semantically reread.
