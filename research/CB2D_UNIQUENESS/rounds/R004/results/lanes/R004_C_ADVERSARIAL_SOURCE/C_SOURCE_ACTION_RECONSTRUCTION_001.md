# R004 C / first source-action reconstruction and exact limitation
RH_MODE=RETHLAS_ONLY. Role R004_C_ADVERSARIAL_SOURCE, parent RUN_ID 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf. Status AUTHOR_RESEARCH, not nonauthor verification. Original actual fixed coefficient-one source is unchanged. Abstract diagnostic below is not a physical scattering construction.

## 1. Actual quadratic deck identities
On the actual cover X, U_n=U-inH/2 and U#_n=U#-inH#/2. Put eta=alpha(H,H#) and gamma=alpha(U,H#)-alpha(U#,H). Expanding gives gamma_n=gamma-in eta and omega_n=omega-in gamma/2-n^2 eta/4. Their periods on the physical generator vanish: omega by U=U#=0 on the whole original wall, gamma by the exact cancellation i(-N+N), eta by entire closedness. Thus the actual primitives have
J_n=J-inK,
Psi_n=Psi-inJ/2-n^2 K/4,
K=T-A, dK=eta.
No positivity of A, K, or the mixed action follows from N>0.

A reference sheet on a fixed finite exterior-product chart has bounded U,U#,J,Psi and first derivatives: the original smooth logarithmic source integrals have one-sided C1 extensions, and bounded closed-form coefficients integrated along paths of uniformly controlled length in a slightly larger flattened product chart give bounded primitives. A full small ball may be used only after establishing these bounds on that larger chart. No global uniform sheet bound is used.

For an actual point on S, the same local integer n satisfies all three zero equations, hence
H=2U_0/(in), H#=2U#_0/(in),
K=4Psi_0/n^2-2iJ_0/n.
The last formula's sign agrees with NEW_PROBE. First-exit paths on the SAME S therefore give the advertised isolated joint (H,H#,K) barrier if the common zero is isolated in a full complex neighborhood. The proof cannot replace the full sphere by the source torus: every full sphere near a common curve can meet that curve.

## 2. Diagonal modal sign check of SUPERVISOR_MATH_003
Write h_m=i^m F_m. The original outgoing expansion has s_m=(i/4)h_m H_m^(1)(kr)e^(im theta), while H_m=h_m J_m(kr)e^(im theta). Its reflected companion is s#_m=(-i/4)conjugate(h_m)H_m^(2)(kr)e^(-im theta). The radiation factor is (i/4)i^m sqrt(2/(pi kr))exp[-im pi/2-i pi/4]=exp(i pi/4)/sqrt(8pi kr), as required.

For radial f,g,
alpha(f(r)e^(im theta),g(r)e^(-im theta))
=(2m/r)fg dr+i r(gf'-fg')dtheta.
In gamma_s, the diagonal dtheta coefficient cancels because H^(1)+H^(2)=2J, and the radial coefficient is
gamma_mm=-m |h_m|^2 J_m(kr)Y_m(kr) dr/r.
Also eta_mm=2m |h_m|^2 J_m(kr)^2 dr/r.
A positive z deck at fixed w sends r to exp(i pi)r and theta to theta+pi. For m nonzero, J_m(t)Y_m(t) tends to -1/(pi |m|), including negative m because both Bessel factors acquire the same (-1)^|m|. Therefore its explicit modal loop has
b_mm(0)=i sign(m)|h_m|^2, K_mm(0)=i b_mm(0)=-sign(m)|F_m|^2.
The m=0 diagonal contribution is zero. This checks S3/S4, not yet the infinite actual sum: that passage must retain a fixed exterior loop and a source coefficient bound, never sum a near-origin outgoing series.

## 3. Abstract diagnostic: ambient K nonzero with zero K on a common curve
This addresses the exact weaker inference that entire Helmholtz structure, a smooth Herglotz density, the signed modal offset and ambient K nonvanishing would exclude a zero-K common component. It does not address compatibility with the original Dirichlet plane source.

Let z=x+iy, w=x-iy, t=zw, and define entire functions
a(t)=sum_{j>=0} (-1)^j k^(2j+1)t^j/[2^(2j+1)j!(j+1)!],
b(t)=sum_{j>=0} (-1)^j k^(2j+2)t^j/[2^(2j+2)j!(j+2)!].
Set A=(z+w)a(t)/2, B=(z^2-w^2)b(t)/(2i), H=A+iB, H#=A-iB.
These solve 4f_zw+k^2 f=0 term by term. On the physical slice,
A=J_1(kr)cos theta, B=J_2(kr)sin(2theta),
so A#=A, B#=B. Each is a finite angular-mode Herglotz wave with a smooth trigonometric density.

The nonzero signed-order coefficients in H=sum h_m J_m e^(im theta) are
h_1=1/2, h_-1=-1/2, h_2=1/2, h_-2=-1/2.
Thus sum sign(m)|F_m|^2=0, since |F_m|=|h_m|. Both H and H# vanish on the full complex line z+w=0. The normalized entire primitive T0 satisfies dT0=eta=alpha(H,H#)=-2i alpha(A,B). Therefore eta vanishes as an ambient covector on that common line; T0 is constant there and equals zero because the line contains the origin. Consequently K=T0 has K=0 on this common component.

Nevertheless K is not identically zero. Near x=y=0, A=(k/2)x+O(3), B=(k^2/4)xy+O(4). Using d_minus f=i(f_xdy-f_ydx),
alpha(A,B)=i(k^3/8)x^2 dx+higher degree,
eta=(k^3/4)x^2 dx+higher degree.
Hence K=(k^3/12)x^3+higher degree. This also realizes the cubic normal vanishing asserted in NEW_PROBE. It provides no positive transverse first-order bound.

Every item above is a pure function-theoretic calculation. No obstacle is selected, no additional physical illumination solved, and no density q is optimized. The actual-source and SAME-S reachability constraints remain unpaid.

## 4. First unpaid line
The complete original coefficient-one source and same-S correlation force K to be nonzero on every reachable common H/H# component, or prevent access to a component with K=0. Neither S1/S2 alone nor ambient nontriviality proves this. Positive-mass mixed arrivals are an independent unpaid obligation.

## Reproduction and dependencies
Fully read: R004 NEW_PROBE; R003 M_ACTION_DECK_COCYCLE_002, B/SOURCE_ACTION_002, B/DECK_COCYCLE_005, M_ISOLATED_SOURCE_BARRIER_007, FAILED_COMMON_SOURCE_FACTOR_008; R002 M_GLOBAL_LOG_LIFT_004, I/GLOBAL_PRODUCT_SOURCE_GROWTH_002, M_DIAGONAL_CORNER_BARRIER_008. All are imported with their stated original-source scope; old reviews do not certify this new diagnostic or infinite-sum calculation.
Reproduce by direct alpha expansion, polar differentiation, half-turn integration, and entire power-series substitution. No numerical claim and no whole-problem verifier is used.

