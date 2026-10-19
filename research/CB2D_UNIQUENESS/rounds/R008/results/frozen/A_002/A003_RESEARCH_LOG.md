# R008 A003 live derivation log (author; append by new numbered files)

Started after rereading current task/binding/clock, without resetting T0. Requested gpt-6-astra/ultra; backend UNKNOWN. RH_MODE=RETHLAS_ONLY. Same source, S and original mu. No new model, review, Goal or service operation.

## L1. First attack: quotient PDE and source jump

Put Lc=partial_z partial_w+kappa. If H#=h H near a regular limiting corner, then

    H h_zw+H_w h_z+H_z h_w=0.

For W=U#-hU=V#-hV, on every genuine exterior branch,

    Lc W=-(h_z U_w+h_w U_z+h_zw U).

Thus W is not a homogeneous Helmholtz solution. Its z-source jump is

    [W]z=-(i/2)(A_t[bar q]-h A_t[q]),

and its w-source jump has the opposite sign with A_u. At a corner the complete value is (i/2) int_u^t J(bar q-h(P)q); the full-wall period cancels because H#=hH. Differentiating leaves BOTH endpoint terms and integral terms. Neither W=0 at the limiting point nor the quotient PDE makes this jump zero. This is the first obstruction to the Cauchy-uniqueness shortcut. The fixed unit incident plane and E/Ec parts remain in U,V and in the actual density; the corner identity used the actual interior integral and has not replaced the annular field by the outer interior zero branch.

## L2. Second attack under active checking: same-S first exit

For an alleged regular positive-tangent high-sheet cluster b, take one fixed source chart and roots w=phi_n(z) of H+2i u0/n=0. On its genuine product the domain is 0<r<h_n(s), with h_n -> h_0. Because S is connected to the physical anchor outside the chart, a path from the actual point must exit through s=+delta or -delta: the graph stays strictly inside the chosen w chart, h_n is below the r ceiling, and source faces are not in S. The graph is regular for large n, so no normalization branch switching is possible in the chart. The local integer is fixed along the path.

After choosing one exit side, h_n(s)>0 on a fixed interval joining the starting parameter to that side. If h_0(s)>0 at an interior parameter, that same strip component contains a point in a fixed ambient fluid compact; both phases continue there and properness bounds R, contradicting n -> infinity. Negative h_0 is impossible by uniform convergence. Hence h_0=0 on a whole one-sided interval. This is stronger than point tangency: the entire H-zero graph maps an actual source arc into the conjugate source arc, with positive speed.

## L3. Possible closure requiring full checking, not yet a result

If either endpoint source arc is analytically continuable with its actual density, the full fields continue in that characteristic variable, keeping the other variable in its true exterior. The first-equation graphs then extend to a common fixed point on the other fluid side. Infinite integers force either W identically zero in that extended product, contradicting the actual-unit-plane determinant nonidentity, or u0 vanishes identically on the H-zero graph; the latter would force H identically zero on an open S patch, contradicting the chosen original component. This one-coordinate continuation obstruction is being checked.

If valid, the propagated mixed arcs must have Delta=0 everywhere, since B002 at any Delta!=0 point supplies actual wall/density continuation. The exact R007 A004 open-arc theorem may then apply on a good subarc. Its extra q,A,B,v,h' and P-sector hypotheses must be reconstructed before any conclusion. No claim has yet been promoted, and the A002 corner possibility remains open at this log stage.

This file preserves the live route and its first failure. Subsequent mathematical statements will appear in A003_FULL_DERIVATION.md and RESULT_003.md, with exact status and limitations.
