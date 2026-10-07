# A006: complete phase-pair test on the SAME actual source

AUTHOR_RESEARCH mechanism boundary. B006 and C003-C005 have now been read FULL. This is a direct test of the combined equations, not a generic Fredholm theorem or a new phase formula claimed as the main result. No third geometry or additional context is introduced.

## 1. Full real-domain operator, with correlated kernel coefficients

Retain B006's exact shell Omega, complete real kernel basis phi_j, outer normal traces t_j, reduced real shell DtN D, full outgoing Lambda_B, original-plane multiplication M, Q=M^(-1)q_B[p], H=M^(-1)(D-Lambda_B)M, and W=M^(-1)span_C{t_j}. A real remaining phase P is allowed only when both cP and sP are compatible with the whole shell kernel, where c=cos(k d.x), s=sin(k d.x).

Its complete equation is

Q=i H P+M^(-1)sum_j (a_j+i b_j)t_j,    with a_j,b_j REAL.       (A6.1)

No coefficient is freely selected independently in two projected equations. Writing T_a=sum a_j t_j and T_b=sum b_j t_j, the kernel term has real and imaginary parts

Re w=c T_a+s T_b,       Im w=c T_b-s T_a.                     (A6.2)

Thus the same pair (T_a,T_b) must reconstruct BOTH discarded residuals. Solving B006's projected J_p and L_p equations separately is insufficient unless (A6.2) is checked. This finite-dimensional correlation is retained at any eigenvalue multiplicity.

## 2. What the combined system really controls

For fixed smooth geometry the shell DtN has principal symbol +|xi| and the full exterior DtN has principal symbol -|xi|, with the material-outward normal convention. Consequently D-Lambda_B retains the elliptic principal2|xi|. Multiplication by the smooth fixed p and finite-dimensional compatibility/kernel projections do not remove that order-one principal part. B006's L_p therefore supplies an order-one high-frequency control; the full J_p includes its order-zero real-skew commutator as well as radiation.

This corrects an overstrong possible reading of 'radiation is weak': weakness of the radiation norm alone does NOT show that the COMPLETE pair lacks strong control. On a fixed geometry, its finite core and kernel coupling can be treated by the full forward boundary problem. No actual inverse norm is assumed here, and no uniform bound is asserted as B changes.

There is an exact source-independent uniqueness check for the COMPLETE homogeneous augmented equation. Suppose two real compatible phases and correlated coefficient vectors solve (A6.1) for the same Q. Subtract them. Glue their full shell difference to the outgoing exterior Dirichlet solution with trace i M deltaP. The kernel coefficients provide exactly the matched full normal trace; the inner wall remains zero. This is one outgoing homogeneous zero-Dirichlet solution on the complete G_A. Exterior uniqueness forces it to vanish, hence deltaP=0. The shell combination then vanishes too, and independent phi_j force all coefficient differences zero. Thus complete solvability, if present, selects one phase. It does not make that phase small or zero.

This is ordinary actual-forward uniqueness, not a wall construction. The incident source of the difference is zero because BOTH compared candidates use the same Q from the same original p; no new illumination is introduced.

## 3. The actual-source test at an exact second wall

At P=0, (A6.1) reduces to the precise nonautomatic condition

q_B[p] in span_C{t_j}.                                     (A6.3)

The full exterior response q_B[p] is fixed by B and the ORIGINAL p. The t_j are full actual shell normal traces. If (A6.3) holds, the corresponding shell eigenfunction glues to U_B[p], zero on A, and exterior uniqueness identifies the glued field with the SAME U_A. Conversely a full second wall gives (A6.3). This test has not been paid for any nonrotational B. There is no reason to replace its entire complex trace by finitely many evaluations or by one positive quadratic form.

When the kernel is empty, (A6.3) would force q_B[p]=0, impossible together with U_B[p]=0 on a wall patch and the unit plane at infinity. At arbitrary resonance it is precisely the full kernel correlation, not an automatically false condition. No simple eigenvalue or nonresonance is assumed in the ongoing construction class.

For this ACTUAL torus, the known infinite azimuthal forcing does not settle (A6.3) for a nonrotational B. Its finite-dimensional Dirichlet eigenspace can have basis functions containing arbitrarily high azimuthal orders; finite multiplicity is not finite Fourier support. This is the exact lost premise of the old rotational argument. The reflection constraints in A004/C003 restrict parity, not angular bandwidth.

## 4. Why this bounded attack has no favorable residual estimate

The combined pair can recover the actual trace on a FIXED geometry. Construction needs the geometric constraint Re(p^(-1)U_A|Sigma)=0 on an actually supplied complete surface, and then needs its resulting whole phase to vanish at positive separation. No such surface or useful estimate for its phase is available.

Attempting to extend the projected equations to two arbitrary real unknown traces also needs care: for F=p(R+iP), full shell compatibility is

integral (cR-sP)t_j=0,    integral (sR+cP)t_j=0,

not separate membership R,P in B006's K_p. A formal Schur complement which assumes both independent real traces lie in K_p can discard physical possibilities or incorrectly manufacture solvability. This prevents an unqualified inversion of just the printed J_p/L_p blocks.

Even after the correct full augmentation, high-frequency ellipticity supplies no source-specific smallness of the actual forcing, no control that drives (A6.3), and no nonlinear shape cost. The order-zero skew symbol's vanishing at critical points of height is likewise no actual-source obstruction. All coefficient correlations, complete modes and the actual q_B[p] remain unpaid in the needed geometric application.

## 5. Result of this bounded attempt

No new complete real wall, matching phase, near-root, protected range or controlled construction was obtained. The substantive additional full-wall deduction is the A004 critical-separator alternative; it is a scoped author-side constraint, overlaps C003's independently obtained finite-critical-point result, and is not selected as a replacement terminal target. It permits reflection-symmetric nonrotational walls and critical separators. Relative novelty of its connected-regular-part strengthening is UNKNOWN.

FIRST OPEN ARROW: derive actual-source information on a complete nonrotational wall of this fixed U_A that resolves its entire phase condition (A6.1), with the correlated shell kernel and legal positive-gap geometry. Mere forward solvability, another h cap, or a single radiation/sign test does not supply it.

No computations, service requests, new source, new geometry, or descendants were needed. The known denied tools remain uncalled. No general theorem about failure of strong estimates is claimed.
