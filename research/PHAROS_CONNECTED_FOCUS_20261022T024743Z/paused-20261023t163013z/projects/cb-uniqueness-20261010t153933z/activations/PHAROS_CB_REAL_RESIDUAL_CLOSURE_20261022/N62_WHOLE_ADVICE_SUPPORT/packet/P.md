# N62 complete author proof — cellwise scalar subtraction at the old state

AUTHOR_UNVERIFIED. This is one proposed proof of S.md, not a collection
of accepted lemmas. The mathematical predecessor is native fact_id
428d11a65fe08077 at its supplied-family, full complement, receiver,
weighted value and complete cell scopes. Native4137c40c3effdb9e supplies
the literal finite family and ordinary output. Nativeac6edaca56e3ddfa
is used only for its recorded qualification audit. Neither N59 nor N60
is a truth predecessor. The needed new arguments are included here.

We work in z=kx when discussing energy, tubes and cells; constants
contain all powers of the FIXED k needed to return to physical norms.
The prime is the actual a derivative at a=0, with h and the rows fixed.
An h limit always refers to the virtual family with the ENTIRE finite
design and profile fixed, and does not authorize a new physical h.

## P1. Geometry, low jets and the leading scalar

The literal family is defined by S1. The flow carrying a centerline
has smooth bounded jets, nonzero speed and preserved straight normal
ends. Differentiation of its length integral therefore gives finite
ell_p', ell_p'' and the needed curvature jets.

More explicitly, for X_a(y)=y+a f_C(y)nu_C(y) and its current normal
n_a(y), the prescribed velocity in the housing collar is
V_a^C(X_a(y)+t n_a(y))=partial_a X_a(y)+t partial_a n_a(y).
Use the original collar cutoff, equal to one on the smaller straight
end collar and zero near K0 and the controls. Its flow is identity
at a=0, carries each old straight normal end to the stated new one,
and preserves centerline separation. The old housing defining function
and its extension are transported by the inverse flow; inside the
active tube neighborhoods replace its transported tube functions by
the literal new squared-distance functions, joining only where they
are inactive for the zero set. This specifies the same extension law
as the frozen N59 definition. None of these operations transports an
old cross-section to define the new physical tube.

Directly from (1),

 beta_p'=-3 ell_p'/(mu ell_p),
 r_p'/r_p=ell_p'/ell_p+h beta_p'/(1+h beta_p).             (P1.1)

Set s_p=r_p'/r_p and t_p=ell_p'/ell_p. Their difference is O(h).
Expansion of the analytic functions on h|beta_p|<=1/2, r_p<=mu/2 gives

 S_p=mu/h-mu beta_p+O_data(h),
 3s_p-S_p'=O_data(h),
 (kappa_p r_p)'=-r_p r_p'/sqrt(mu²-r_p²)=O_data(h²).      (P1.2)

The O(h) remainder and its derivative follow by differentiating the
convergent power series, not an undifferentiated asymptotic symbol.
For example
 log[(r_p³ exp(-S_p)/theta_h)/(ell_p³ exp(mu beta_p))]
 =h[3beta_p-mu beta_p²+ell_p²/(2mu)]+O_data(h²).
The derivative of ell_p³ exp(mu beta_p) is exactly zero. These identities
use actual ell_p(a); using an old length or radius would fail here.

Here are the parameter charts used in the proof. A comparison chart
does not change the circular-domain definition. Around mouth p first
remove endpoint translation, an orthogonal frame and radius:
 z=y_p(a)+r_p(a)R_p^frame(a)X.
The superscript distinguishes the orthogonal frame from the fixed row.
In these coordinates the two defining functions divided by r_p are
 c_p(a)X_3+O_data(r_p |X|²), (|X_perp|²-1)/2,
and the smoothing width is rho_p=epsilon/r_p. Retain the ACTUAL positive
wall slope c_p(a). Changing it changes the rounded pattern.

Map the sharp faces using their two defining coordinates and a rim
coordinate. On |X|<=2L the first spatial jet of the relative motion,
after removing the preceding similarities, is bounded by C r_p L².
The frame derivative is skew, so it has no first variation in the
Euclidean Dirichlet energy. The same bound holds for the required
second parameter jet, with its own data constant.

On the active rounding band solve both unscaled transport equations
 dG_1(V)=-G_1', dG_2(V)=-G_2'.
Use H^t(HH^t)^-1, H=[dG_1;dG_2]. Its inverse is bounded by the old
gradient-angle and slope margins. After subtracting the sharp-face
transport, the two residuals are O(epsilon); their first parameter
derivatives have the same order. In coordinates G_i/epsilon the
correction is O(epsilon), with bounded first spatial and first two
parameter jets. Its non-small first spatial jet is supported in the
full band N_I or N_O of S2. Cut off in BOTH defining coordinates off
the wall. Where one face alone is active, adjoining velocities satisfy
the same linear face equation, so their partition still transports
that face. This gives an exact chart of the full rounded wall and cap.

Thus, on each cell core, the derivative of the pulled gradient
coefficient Q=det(DPhi) DPhi^-1 DPhi^-t has the form
 Q'=s_p I+E_p, |E_p|<=C[h L²+1_(N_p)],
 J'=3s_p+e_p, |e_p|<=C[h L²+1_(N_p)].                 (P1.3)
At the base Q=I and J=1, apart from the separately fixed control map
on its remote support. On the housing cap
 (dS)'/dS=2s_p+epsilon_p,
 |epsilon_p|<=C[h+1_(fringe_p)].                      (P1.4)
The complete fringe area is <=C h³ in dimensionless units; the cap
area is <=C h². No edge exponent is involved in these area statements.

Inside the cavity this chart is identity outside the inlet neighborhoods
and on the control support. At the receiver it is identity near the
outgoing sphere. In the middle tube use fractional arclength q=s/ell_p
and a parallel normal frame. The ratios ell(a)/ell(0), r(a)/r(0) and
their logarithmic jets are bounded. Straight-cell and fractional charts
have an axial dilation difference s_p-t_p=O(h); an interpolation inside
a straight collar preserves O(h) relative coefficient derivatives.
In particular a cut at q=Mh has scaled position M/(1+h beta_p), whose
derivative is O(h). Cuts at fixed scaled distance M and at fixed q
are compared across a straight strip with this fully priced O(h) shift.

Extend these charts by the original smooth housing/route flows and a
partition on their disjoint neighborhoods. On the annuli Lr_p to 2Lr_p
the first spatial jets remain bounded. Higher spatial derivatives can
contain powers of (Lr_p)^-1 and epsilon^-1; they are not suppressed.
All low-order constants in (P1.3) and the global coefficient bounds are
uniform in admissible L. This proves the claimed exact trace transport.

At a straight disk cut, the decaying full disk extension of
f=sum f_n psi_n has energy sum sqrt(lambda_n)|f_n|². A cutoff and
reflection in a straight strip of length comparable to r_p costs at
most a fixed multiple, by transverse Poincare. It supplies two-sided
trace liftings. The half-space zero-extension energy is bounded by
this disk energy by minimization. This is native428's complete trace
space E. We never identify arbitrary traces on a tangential rounded
cap with E. The actual cap is observed by zero extension of a zero-wall
field and the ambient H¹-to-L⁴ trace on the smooth housing.

## P2. Moving moments, roots and a bounded first weighted derivative

Pull both the weak form and moments to the reference space:
 L_i(a)v=integral_K0 phi_i(Phi_a(x)) v(x) det DPhi_a(x) dx.
The support is the same K0, since Phi preserves it as a set. In
particular L_i' has density div(phi_i V), not zero. Let
 s_j(a)=phi_j composed with Phi_a, E_j=w_j-s_j and
 T=[B_u,-L^t; L,0].
Then Ls_j is the jth coordinate vector and
 T(E_j,Z_.j)=(-r_j,u,0), r_j,u=B_u(s_j,.).             (P2.1)

The complementary inverse from native428, a moment right inverse R
and bounded form give a saddle inverse. For example if their bounds
are W,r0,b0, a sufficient bound is
 M_T=(1+r0 b0)[W+r0(1+W b0)]+r0.
To verify it, write v=Rg+x, Lx=0; then
||x||<=W(||f||+b0 r0|g|), and test against R to bound the multiplier
by r0(b0||v||+||f||). The full small Schur inverse is not used here.

Integration by parts in K0 expresses r_j,0 as the complete inlet-cap
functional of q0 Y_j, with the fixed dimensional conversion. Its first
two material derivatives have bounded densities on the transported
cap. Ambient trace and cap-area Hölder give
 ||r_j,0^(i)||_(H1)'<=C_i h^(3/2), i=0,1,2.           (P2.2)
This remains true for the charts of P1 even when L is large: the source
is supported on the actual O(h)-sized caps, not on the whole cell core.
One must differentiate this integrated cap identity; a separate large
derivative of the transported seed inside K0 would lose its cancellation.
The control residual is supported where Phi is identity. Its fixed-u
a derivative is zero and its size is O(|u|).

Differentiate (P2.1), including L' and L''. With uniformly bounded
T_a,T_aa and their mixed u derivatives this gives, for |u|<=c h²,
 ||E_j||H1+||E_j,a||H1+||E_j,aa||H1<=C h^(3/2),        (P2.3)
and bounded u derivatives. The bounds are generated by
 E0=M_T c0,
 E1=M_T(c1+K1 E0),
 E2=M_T(c2+2K1 E1+K2 E0).
Here c_i include the O(h²) control residual for h<=1, and K_i bound
the entire saddle jets. At the old h take a local Neumann neighborhood
of the old inverse; this is an operator/branch neighborhood only.

Complementary orthogonality gives the exact identity
 Z_ij=D_ij(u)+r_i,u(E_j), D_ij(u)=B_u(s_i,s_j).         (P2.4)
The scalar D_ij is independent of a: the cavity and controls are
physically fixed before root composition, and Phi is a coordinate
change preserving K0. From (P2.2)--(P2.4),
 Z_a,Z_aa=O(h³), Z_au=O(h^(3/2)), Z_uu=O(1).
For J_root=D_u(Re Z-theta_h² A), the SAME branch obeys
 u'=J_root^-1(theta_h² A'-Re Z_a),
 u''=J_root^-1{theta_h² A''-
       Re[Z_aa+2Z_au u'+Z_uu[u',u']]}.               (P2.5)
Native428's invertible six-quadratic limit and the old root margin
bound J_root^-1. All six components therefore satisfy u',u''=O(h³).
The source A',A'' are finite from the sealed solver and the positive
Gram/passive denominators; P7 gives their exact formulas. These root
bounds are consequences of (P2.1), not derivatives of |u|<=C h³.
After composition with the root, (P2.3) remains valid. Moment-density
forcing stays inside the cavity/control collar.

We need a bounded normalized first derivative before differentiating
propagation. In a parallel frame the entire tube form is
 B_T(w,z)=ell_p b_p(w,z),
 b_p=integral[delta_p² g_p^-1 w_q z_q
        +g_p grad_t w.grad_t z-ell_p² delta_p² g_p wz]dqdt,
 delta_p=r_p/ell_p, g_p=1-r_p c_p(ell_p q).t.           (P2.6)
Because delta_p'=h² beta_p', the first principal derivatives of b_p
are relative O(h); the mass derivative has an additional O(h²) from
disk Poincare. Let Q_p(w) be the actual outward cut CONORMAL DENSITY,
including area, frame and cut motion. Differentiation gives exactly
 B_T(w',z)=-ell_p b_p'(w,z)+<Q_p'-t_p Q_p,z>.          (P2.7)
The receiver equation is
 B_R(w',z)=-B_R'(w,z)+<-Q_p',z>.
Thus Q_p' cancels, whereas -t_p Q_p REMAINS.

The complete zero-cut receiver inverse M_R0 and its homogeneous
solution-space coercivity are native428 P3. For a forced receiver
field v, write v=v0+z, v0 zero-cut, ||v0||<=M_R0||f||. The homogeneous
inequality, bounded form and Young give
 Re B_R(v,bar v)>=c_R||v||H1²-C_R||f||dual².          (P2.8)
Here f=-B_R'(w,.) for the differentiated field. It is not set to zero.
Straight-strip liftings give
 |<Q_p,Tr z>|<=C||w||H1(R_h)||z||H1(stub p),           (P2.9)
and the corresponding inlet estimate uses (P2.3) outside K0. This
prices the scalar conormal term in (P2.7) on the correct side.

Choose the fixed-q weight omega=exp[(mu/h-C_*)(q-Mh)/(1-2Mh)],
constant exp(mu/h-C_*) in the receiver. Native428's actual curvature
deficit remains positive after a small branch-neighborhood shrink.
If W=omega v, define
 Q_h(v)=sum_p r_p² integral[|W_s|²
       +r_p^-2(|grad_t W|²-mu²|W|²)+h^-1|W|²]dsdt
       +exp(2mu/h-2C_*)||v||H1(R_h)².                 (P2.10)
The transverse excess is nonnegative after integration on the entire
disk. The weighted identity controls Q_h; all slice corrections from
writing v_s in terms of W_s are retained. Moreover
 ||omega grad v||+||omega^-1 grad(omega² v)||
 <=C h^-1/2 Q_h(v)^1/2.
Thus the O(h) relative derivatives in (P2.6) have pairing at most
C sqrt(Q_h(w)Q_h(w')). Receiver forcing and (P2.9) have that same
price. The penalty in (P2.8) is bounded by C Q_h(w). Inlet terms are
O(h³) by (P2.3), including the weight-boundary correction, paid by
scaled trace plus transverse Poincare. Consequently
 c Q_h(w')<=C h³+C Q_h(w)+C sqrt(Q_h(w)Q_h(w')).
The accepted value estimate Q_h(w)<=C0 h³ and Young imply
 Q_h(w')<=C1 h³,
 ||w'||H1(R_h)<=C h^(3/2)exp(-mu/h).                 (P2.11)
No mode or forced receiver term has been removed. This is boundedness,
not smallness. The full cap trace and its area derivative now give
max_j ||mu_tilde_j'||TV<=M1, without a theta_h^-1 loss in M1.

## P3. The inlet corrector: smallness from BASE energy

Let chi_p equal one on B_(Lr_p), zero outside B_(2Lr_p), with
|grad chi_p|<=C/(Lr_p), and put zeta_I=sum_p s_p chi_p.
These are scalar test multipliers, not new geometric controls. The
supports are disjoint and avoid the six-control patch. Define
 b_j=E_j'-zeta_I E_j.
Differentiating (P2.1) and using B(E_j,t)=-r_j(t)+Z_.j L(t) gives

 B(b_j,t)-Z_.j' L(t)
 =-[r_j'(t)-2r_j(zeta_I t)]-D_I(E_j,t)
                  +Z_.j[L'(t)-2L(zeta_I t)],
 L b_j=-L' E_j-L(zeta_I E_j),
 D_I(E,t)=B'(E,t)+B(zeta_I E,t)-2B(E,zeta_I t).        (P3.1)

This is the exact scalar-test cancellation. In a cell core outside
the rounding band, substitute Q'=s_p I+E_p from (P1.3). The leading
gradient coefficients are s_p+s_p-2s_p=0. The leading mass remainder
is -2s_p k² E t; local Sobolev bounds price it by
C(Lr_p)²||E||H1||t||H1. Rigid translations have zero gradient jet and
frame rotations are skew. The remaining core coefficient costs
C h L²||E||H1||t||H1. The active rounding part costs
C||grad E||L2(N_I)||t||H1.

On the transition annuli use the product rule in (P3.1). Terms with
grad zeta_I have the form E grad zeta_I.grad t or
t grad zeta_I.grad E. The first is bounded by the annular L² term in
(5). For the second, Holder and Sobolev give
||t grad zeta_I||L2(A_p)<=C||t||H1, since
||grad zeta_I||L3(A_p)<=C; hence the outside-core gradient term pays it.
Off all cores the coefficients are merely bounded, and the complete
outside-core H¹ norm of E is used. Thus

 ||D_I(E_j,.)||dual
 <=C h^(3/2)[h L²+nu_I(h,L)].                         (P3.2)

The first residual in (P3.1) also has a direct cap estimate. At the
inlet the cavity normal flux q0Y_j is a fixed smooth physical function.
Its material variation on the cap is O(h), since the entry is fixed
and its tangential velocity is O(h). The leading area derivative is
2s_p, exactly canceled by 2r_j(zeta_I t). The remaining density is
O(h) off the fringe and O(1) on it. A cap has area O(h²); the entire
fringe has area O(h³). Ambient L⁴ trace therefore gives

 ||r_j'-2r_j(zeta_I .)||dual
 <=C h^(3/2)[h+h^(3/4)]+C|u'|.                       (P3.3)

The last term is the actual control-residual derivative on its remote
support. It is O(h³) by (P2.5). There is no division by Y_j, which may
be zero. The multiplier terms are also small. Z_.j=O(h³);
L' and L composed with zeta_I are bounded. On the cavity part of each
core, phi=O(Lr_p) and the inlet velocity is O(Lr_p), so their densities
are O(Lr_p). Holder with E in L⁶ bounds the moment defect by
C(Lh)^(7/2)||E||H1. These estimates are valid for the zero-extended
modes; their wall traces vanish, so there is no characteristic-function
boundary contribution.

Apply the saddle inverse from P2 to (P3.1), retaining the multiplier
Z_.j'. The moment defect, (P3.2), (P3.3), and |u'|<=C h³ yield

 ||b_j||H1<=C h^(3/2)[h L²+h^(3/4)+nu_I(h,L)].        (P3.4)

Terms h^(3/2) and the displayed moment power are absorbed in h L²
for the rule L_h of S2; for arbitrary admissible L the same bound
holds after enlarging its fixed data constant on hL² bounded intervals.
This statement concerns the error E, not the order-one cavity mode.

On a fixed scaled straight inlet strip, write the ground component of
w_j/r_p as A_dec exp(-kappa_p r_p x)+A_ref exp(kappa_p r_p x).
For a smooth unit-integral cutoff chi on that strip the functional
 integral chi(x) exp(kappa_p r_p x)
       [v_1(x)-(kappa_p r_p)^-1 v_1'(x)]/2 dx          (P3.5)
extracts A_dec and annihilates A_ref. It is bounded on H¹ of the
strip. All perpendicular modes are orthogonal to psi_1, not discarded
from the solution. Its coefficient derivative is O(h²) by (P1.2).
The normalized material derivative on that strip is b_j/r_p; the
fixed-q versus scaled-strip shift contributes the already paid O(h).
Thus, if i_pj=A_in,pj/r_p denotes the actual one-way inlet amplitude,

 |i_pj'|<=C[h L²+h^(3/4)+nu_I(h,L)].                  (P3.6)

This is the first direct small derivative estimate. Its only unknown
small quantities are energies of the old undifferentiated fields.

## P4. Differentiate the complete curvature-corrected propagation

Retain the whole parallel-frame tube operator. With U=g^(1/2)w,
native428's directly computed expression is
 H_r=-partial_s g^-2 partial_s-r^-2 Delta_t+V_r,
 V_r=-|c|²/(4g²)-r(c''.t)/(2g³)-5r²(c'.t)²/(4g⁴).
On the ENTIRE psi_1-perpendicular disk space put
 chi=2mu²(-Delta_disk-mu²)^-1[(c.t)psi_1],
 Vplus=exp(kappa s)(psi_1+r chi).
The inverse uses the full positive gap lambda_2-mu². Since psi_1 is
radial, the right side is perpendicular to it. Direct substitution
cancels the complete order-r^-1 term:
 (-Delta_disk-mu²)chi-2mu²(c.t)psi_1=0.
The exponentially divided remaining residual J_curv has bounded L²
norm and bounded first a derivative in fixed q coordinates. Indeed
every remaining term contains only bounded curvature jets, powers of
r, r kappa, and g^-1; the differentiated r^-1 cancellation is still
zero because the defining equation for chi is differentiated too.

No action derivative of order h^-1 appears: at fixed q,
 (kappa ell q)'=S_p' q=O_data(1) by P1. Therefore (P2.10)--(P2.11)
give both
 ||exp(kappa s)U||L2(dsdt)<=C h,
 ||partial_a[exp(kappa s)U]||L2(dsdt)<=C h,
with the moving length density included when differentiating an
integral. The bilinear Green identity pairs U with Vplus. Restoring
the cross-section r², its residual integral I_pj and derivative satisfy
 |I_pj|+|I_pj'|<=C h³.
The corrector vanishes in the straight end collars. The exact Wronskian
there annihilates the reflected ground coefficient and EVERY other
transverse mode. Consequently
 -2kappa_p r_p²[exp(S_p)A_out,pj-A_in,pj]=I_pj,
 |(exp(S_p)A_out,pj-A_in,pj)'|<=C h².                 (P4.1)
The second inequality also differentiates the denominator: its size
is comparable to h and its logarithmic derivative is bounded.

Define o_pj=exp(S_p)A_out,pj/r_p. The accepted value bound and (P4.1)
give
 |o_pj-i_pj|<=C h,
 |o_pj'-i_pj'|<=C h.                                (P4.2)
This derivation differentiates an exact identity with bounded residual
derivative. It does not differentiate native428's O(h) conclusion.

For completeness include the incoming higher-mode sequence at a fixed
scaled outlet cut. On an actual straight collar of length a0>0,
 kappa_n=sqrt(lambda_n/r_p²-1),
 I_n=(f_n(a0)-exp(-kappa_n a0) f_n(0)) /
                         (exp(kappa_n a0)-exp(-kappa_n a0)).          (P4.3)
All f_n are traces of the same complete solution. Use the full weighted
trace bounds at the two ends and their first differentiated versions
from (P2.11). Differentiating (P4.3) introduces the actual collar-end
motion, kappa_n', and endpoint trace derivatives. Their losses are
finite powers of h^-1 and sqrt(lambda_n). For example
|kappa_n'|<=C sqrt(lambda_n)/h, while |a0'| is bounded.
For n>=2 the factors exp[-(kappa_n-kappa_1)a0] and
exp(-2kappa_n a0) remain. After reserving half of the fixed collar,
every such polynomial spectral factor is bounded by the other half
of the exponential. The complete normalized incoming sequence and
its first derivative in the E norm are therefore bounded by
 C_ht h^-N exp(-c_gap/h).                            (P4.4)
Here c_gap can be a fixed positive fraction of
(sqrt(lambda_2)-mu)a0/r_max-times-h on the old margin range;
N is the sum of the finitely many trace/coefficient derivative losses
just described. This is a data-dependent, explicit exponential-tail
majorant. No reflected sequence is discarded. It remains in the full
receiver trace space and is solved there.

## P5. The forced receiver correction and the full cap mass

Use a straight cut at fixed scaled distance M in each outlet collar.
Let f_p be the actual cut trace. With the coordinate x directed from
the cut into the tube, write its full local expansion as
 I_pn exp(kappa_n x)+R_pn exp(-kappa_n x).
Define D_p=( -Delta_disk-r_p² )^(1/2) on ALL Dirichlet disk modes.
Eliminating R_pn gives the exact receiver identity

 Q_R(w,t):=B_R(w,t)+sum_p r_p <D_p f_p,Tr_p t>
                 =sum_p 2r_p <D_p I_p,Tr_p t> =:g(I,t).              (P5.1)

This is the actual continuation into a straight tube, not an imposed
termination. All other mouths interact through B_R. The sign follows
from the receiver outward normal toward the tube: its conormal is
kappa_n(2I_pn-f_pn), with the r_p² area restored. The port energy is
sum_p r_p ||D_p^(1/2)f_p||². It is equivalent to the full disk trace
energy, uniformly on r_p<=mu/2.

There is an inverse estimate for FORCED solutions of (P5.1). If the
interior forcing is f, first solve its zero-cut problem using M_R0.
The forced inequality (P2.8) applies to the resulting v. Adding the
nonnegative entire port energy, and testing against bar v, gives
 c||v||H1²+sum_p r_p||D_p^(1/2)Tr_p v||²
 <=C||f||dual²+C sum_p r_p||D_p^(1/2)I_p||²,           (P5.2)
after Young's inequality. The volume dual norm here is the actual
H¹ dual; a prescribed port forcing is measured by the displayed
trace dual. No homogeneous coercivity is applied to a forced field.

Put A_p^amp=r_p exp(-S_p) and zeta_p=(A_p^amp)'/A_p^amp=s_p-S_p'.
In (P5.1), the incoming ground coefficient at the cut is
A_p^amp o_pj exp(M kappa_p r_p) psi_1. The higher incoming sequence
has the normalized bound (P4.4). The fixed-M exponential has derivative
O(h²) relative to its bounded value, by (P1.2).

Choose the outlet cutoffs chi_p of P3 and set
 zeta_O=sum_p zeta_p chi_p,
 eta_O=sum_p (s_p+zeta_p)chi_p,
 v_j=w_j'-zeta_O w_j.
They are constant on the entire corresponding stub and cap. The exact
equation, obtained by also testing the undifferentiated equation with
eta_O t, is

 Q_R(v_j,t)=g'(I,t)-g(I,eta_O t)-D_O(w_j,t),
 D_O(w,t)=Q_R'(w,t)+Q_R(zeta_O w,t)-Q_R(w,eta_O t).    (P5.3)

In a core, the principal coefficients are
s_p+zeta_p-(s_p+zeta_p)=0. The leading mass remainder is again
-2s_p k² wt. On each port the derivative of r_p D_p is
s_p r_p D_p plus an O(h²) relative operator: the exact spectral
derivative of sqrt(lambda_n-r_p²) is -r_p r_p'/sqrt(lambda_n-r_p²).
Thus ALL leading port terms also cancel in D_O. In the remaining
right side of (P5.3), the leading port forcing is precisely
 2r_p D_p [I_p'-zeta_p I_p].                          (P5.4)
The ground part is controlled by o_pj', and the higher part by (P4.4).

This accounts explicitly for the scalar cut terms left by (P2.7).
The common physical cut density is r_p A_p^amp times the scaled
normal derivative; hence its normalized derivative is
 [Q_p/(r_p A_p^amp)]'
 =Q_p'/(r_p A_p^amp)-(2s_p-S_p')Q_p/(r_p A_p^amp).
The coefficient 2s_p-S_p'=s_p+zeta_p is exactly eta_O on that port.
The -ell_p'/ell_p term produced on the scalar-divided tube side is
therefore retained when converting to this common density. It is
not set to zero or estimated as a new independent order-one error.
The O(h) difference s_p-t_p and scaled-cut motion were paid in P1
and P4. These are identities for density, not just normal derivative.

Apply (P1.3) in the cores and the same commutator bounds as in P3
on the annuli. The rest of the receiver is measured by the complete
base outside-core energy. The distributed forcing in (P5.3) satisfies

 ||D_O(w_j,.)||dual
 <=C h^(3/2)exp(-mu/h)[h L²+nu_O(h,L)].               (P5.5)

The outgoing DtN on the sphere has no coefficient derivative: the
chart and both multipliers are identity/zero there. Its action in
the solution is still present in B_R and in (P5.2). The potential
term in each core costs (Lr_p)² and is bounded by h L². Each port
source in (P5.4) has its correct energy scale
(r_p (A_p^amp)²)^(1/2), comparable to h^(3/2)exp(-mu/h).
Together (P3.6), (P4.2), (P4.4) and (P5.2) prove

 ||v_j||H1(R_h)
 <=C h^(3/2)exp(-mu/h)
       [h L²+h^(3/4)+nu_I(h,L)+nu_O(h,L)+h^-N exp(-c_gap/h)].         (P5.6)

No receiver forcing, reflected mode, or remote energy has vanished.
The unknown small terms are explicitly the base energies in S2.

Differentiate the complete transported physical cap integral. Since
zeta_O=zeta_p on cap p, (P1.4) gives
 m_pj'=theta_h^-1 integral_cap p
       [v_j+(3s_p-S_p')w_j+epsilon_p w_j]dS.          (P5.7)
The forward ambient trace is valid after reflection at the straight
cuts and zero extension through material. The first term is bounded
by cap_area^(3/4) times (P5.6), divided by theta_h; the factors
h^(3/2), h^(3/2)exp(-mu/h) cancel theta_h exactly. The second is O(h)
times the bounded normalized cap mass. Off the fringe the last term
is O(h). On the WHOLE fringe it is bounded by fringe_area^(3/4)
times the accepted receiver H¹ norm, divided by theta_h, which is
C h^(3/4). This controls the fringe rather than deleting it.
Summing the finite caps proves (8). The zero wall trace at the moving
edge, or equivalently integration on the full housing surface with
zero extension, ensures no extra boundary-of-cap term is omitted.

For L_h of S2, h L_h²<=C_data h^(3/4)+C_data h. Both are <=C_data
h^(1/2) on 0<h<=1. Formula (9) follows. This weaker elementary power
says nothing about the concentration rate of rim gradient energy.

## P6. Why the new energy quantity is a base modulus

First, native428's complete value bounds give nu_I,nu_O<=C_data.
For the annular L² terms use the zero extensions and Sobolev:
 (Lr)^-1||v||L2(annulus)<=C||v||L6<=C||grad v||L2.
Receiver cut reflection has a uniformly bounded extension by transverse
Poincare. These are bounded certificates at the old h, with no new
smallness conclusion.

Here is the stronger localization argument. It uses only undifferentiated
fields at a=0. At u=0 native428 P5 identifies every local weak inlet
limit after length/field scaling r_p: its full field is the unique
half-space/tube junction field with background
(q0/k)Y_j(xi_p) min(X3,0). After subtracting that background, its
correction has finite homogeneous H¹ energy and L⁶ norm. The full
disk trace equation is (D0+Lambda_H)f_in=1. At the outlet, after
scaling the field by r_p exp(-S_p), the full unique limit has incoming
amplitude -(q0/k)Y_j(xi_p) A_cell, and its trace equation is
(D0+Lambda_H)f_out=2mu psi_1. Every reflected transverse mode is in
this energy space. Other mouths have already been included in the
complete receiver estimate and move to infinite scaled separation.

These weak local limits are STRONG local gradient limits, including
the rim. On a fixed larger scaled patch choose a compact cutoff chi
equal to one on the smaller patch. The actual full field v_h has
zero trace on the material wall, so chi² bar v_h is admissible. Its
scaled equation gives
 integral chi²|grad v_h|²
 =-2Re integral chi bar v_h grad chi.grad v_h
   +r_p² integral chi²|v_h|²
   +Re<scaled moment forcing,chi² bar v_h>.            (P6.1)
At the outlet the last term is zero. At the inlet its norm tends to
zero by the actual moment equation; in physical variables its
coefficients are Z=O(h³), and locally phi_i=O(r_p). Local strong L²,
weak H¹, and the identical limiting equation make every term on the
right converge. Thus the gradient norms converge, and weak convergence
plus norm convergence gives strong H¹ on the smaller patch. The
zero-extended mode background also converges strongly locally, so this
holds for the inlet correction E_j/r_p. No uniform H² estimate at a
rounded edge is being asserted.

The limits also hold at the ACTUAL small root. For inlet corrections,
the bounded complementary u derivative and |u|<=C h³ show an H¹
difference O(h³), hence o(h^(3/2)). For receiver fields, native428's
value weighted estimate holds on the complex control polydisc
|u|<=c h², with receiver H¹ norm <=C h^(3/2)exp(-mu/h).
The receiver is independent of u. Its Banach-valued Cauchy estimate
therefore bounds D_u w in that SAME H¹ norm by its bound times C/h².
Multiplication by the actual |u|<=C h³ gives an O(h) normalized
energy difference. This is a value transfer through the control ball,
not a derivative with respect to the new a and not an inference about
u'. Those derivatives were established independently in P2.

Local convergence alone would not exclude energy escaping to large
scaled distances. We now use the COMPLETE energy identities.

For the inlet, E_j/h^(3/2) is bounded in the ambient energy space.
It converges weakly to zero. To check this, test its saddle equation
against a recovered smooth limiting complementary test. The cap
functional divided by h^(3/2) is O(h^(1/2)) on such a test; the root
control residual divided by h^(3/2) is O(h^(3/2)). Limit moments are
zero. Native428's recovered-test argument and limiting complementary
injectivity force the weak limit to be zero. Density extends this to
all limiting tests. The positive reference form
 Q_ref(v)=integral |grad v|²-<Lambda_Lap Tr v,bar Tr v>
controls ambient H¹. The Helmholtz mass and the difference of outgoing
and Laplace spherical DtN are compact, as established in native428 P1.
Their values on E_j/h^(3/2) tend to zero.

Test the actual complementary equation with bar E_j. Its moments
vanish. The root control residual paired with E_j is O(h^(9/2)),
hence negligible after division by h³. It follows that
 h^-3 Q_ref(E_j)
 =-h^-3 Re sum_p integral_inlet cap p q_j bar E_j dS+o(1).             (P6.2)
The local strong convergence and full-cap trace convergence identify
the right side. For each limiting inlet correction e_pj^0, the
finite-energy cell equation, tested with that correction and cutoffs,
gives its total energy as the corresponding negative cap-flux pairing.
The cutoff errors tend to zero because e_pj^0 has finite gradient
energy and is in L⁶. Therefore the limit of (P6.2) is EXACTLY the sum
of all limiting inlet-cell energies, with factors (r_p/h)³. There is
no remaining nonnegative energy available outside those cells.
This proves that the normalized outside-core energy has limiting
upper bound equal to the sum of cell energy tails outside radius L.
Those tails tend to zero as L->infinity. The ambient L² part also
tends to zero after normalization by compactness.

For the outlet use the exact full-mode identity (P5.1). Divide its
real energy identity by h³ exp(-2mu/h). The normalized receiver
extension converges weakly to zero by the native receiver argument:
the limiting field solves the sealed homogeneous outgoing problem,
and isolated mouth points are removable using the O(epsilon) cutoff
energy of radius-epsilon balls in dimension three. The compact mass
and spherical corrections consequently vanish. The remaining positive
energy identity is

 [Q_ref,R(w_j)+sum_p r_p <D_p f_p,bar f_p>]/[h³ exp(-2mu/h)]
 =[2Re sum_p r_p <D_p I_p,bar f_p>]/[h³ exp(-2mu/h)]+o(1).            (P6.3)

At fixed scaled cuts, local elliptic estimates on a smaller straight
strip upgrade the local convergence to strong trace/conormal energy
convergence. This controls the entire disk sequences, not just finitely
many coefficients. The higher incoming tail tends to zero by native428
or (P4.4) at order zero. The local limits of (P6.3) are exactly the
energy identities for the full outlet cells restricted at x=-M,
including their positive port energy and specified incoming ground
term. Thus total normalized receiver energy is the sum of those cell
energies. The nonlocal exterior contributes no unaccounted remainder;
its interactions were in the same B_R throughout. The outside-core
energy is bounded in the limit by the corresponding finite-energy
half-space tails.

We spell out the variable-radius and annulus point. For any fixed K,
cut off the limiting cell profiles outside radius 2K, embed them in
their actual tangent frames at scale r_p, and extend by zero through
their sharp material. They are ambient H¹ functions; they need not
be admissible tests on the rounded material. Local strong convergence,
(P6.2)--(P6.3), and then K->infinity show that these finitely many
profiles approximate the normalized base fields in complete gradient
energy. Receiver extensions across the straight cuts are chosen by
the same reflection operator; its error is bounded by the local
straight-strip error. Sobolev then gives complete L⁶ approximation.
If L_h>=2K, the profiles are zero on A_p(L_h); hence
 (L_h r_p)^-1||field||L2(A_p(L_h))
 is bounded by the L⁶ approximation error, with the appropriate
h^(3/2) or h^(3/2)exp(-mu/h) factor restored. Taking first h small,
then K large proves these annular terms tend to zero. This justifies
the increasing L_h rule without an invalid exchange of limits.

Finally the scaled rounding bands have thickness O(h). On any fixed
scaled neighborhood, (P6.1) gives strong gradient convergence. Hence
the normalized rim energy is at most twice the local strong-energy
defect squared plus twice the limiting cell energy in a shrinking
rim neighborhood. Absolute continuity of that fixed L² energy makes
the latter tend to zero. There is no rate asserted for either term.
The same argument includes actual slopes and the complete fringe.
This proves (6), nu_cell(h)->0, and all claimed base-energy dependence.

At h=h_* this proof supplies a well-defined independent energy test
and a bounded fallback. An eventual limit, even a newly proved one,
does not evaluate that test at the already selected old scale.

## P7. Complete physical kernel, passive matrix and source consequence

The full complementary background is treated separately. Put
Berr=v_h^phys-V, V=U_Ca. The zero extension of V has zero cavity moments.
Its residual on the drilled complementary problem is the complete
outer-cap functional of the actual q_Ca. On a smooth sealed-housing
neighborhood, the fixed-domain inverse equation gives bounded q_Ca,
q_Ca' and q_Ca'', including its moving normal and area. The cap dual
norms are O(h^(3/2)) by the same L⁴ trace argument as (P2.2).
Differentiate its complete saddle, with both moment densities and root
composition. Equation (P2.5) includes all u',u'' terms. We obtain
 ||partial_a^j pullback(Berr)||H1<=C_j h^(3/2), j=0,1,2.
Taking the whole cap trace gives mass O(h³) with both area jets.
Its exact separated Poisson formula then yields
 ||partial_a^j Berr||Yplus<=B_j h³, j=0,1,2.           (P7.1)
The usually order-one derivative V' has been subtracted, not omitted.
The complementary moment forcing in the cavity remains in the saddle.

For the physical lifts use the exact Poisson representation, valid
outside the complete housing. At a=0 let e_base be S3's actual complete
mass defect, M0 its full TV bound and M1 the differentiated bound from
(P2.11). For the transported kernel P_tilde(a,y), subtract its value
at the center of each carried cap before differentiating. The rows
have zero a derivative. Source-gradient estimates and the cap diameter
give exactly the two bounds in (11). In particular the term
Ka0 e_base comes from differentiating the whole housing/source kernel,
K0 omega_base from the actual mass derivative, and the two diameter
terms retain the distributed trace and its derivative. No derivative
of a point measure in total variation is used. Kernels include every
angle of the complete FF4 and all observation derivatives in Yplus.

The passive derivatives are explicit. Write N=-Im(c0* b), E=||F c0||².
Then
 b'=4pi F'(-d), G'=F'^*F+F*F',
 E'=2Re<Fc0,F'c0>, rho'=(N'-k rho E')/(kE),
 E''=2||F'c0||²+2Re<Fc0,F''c0>,
 rho''=(N''-k rho E''-2k rho' E')/(kE).               (P7.2)
Set x=Re c=rho e1, y=Im c=rho e2, Q=[e1,e2],
 R_c=[Re b-kG y, Im b+kG x]/rho.
The old interpolation prescription is
 A=R_c Q^t+Q R_c^t-Q(Q^t R_c)Q^t.                     (P7.3)
This retains the literal prescribed A33=0; there is no new free matrix
entry. The passive scalar identity N=k rho E is exactly the symmetry
of Q^t R_c. Multiplication by [x,y]=rho Q proves (A-ikG)c=b,
INCLUDING its third equation. Differentiating (P7.2)--(P7.3) prices
A',A'',c',c'' with the actual positive denominators. All six root
equations in (2) are still occupied.

Native428's original-load identities are
 Z-Z*=-2ik F_w*F_w, b_h=4pi F_w(-d),
 Z=theta_h² Mhat, b_h=theta_h bhat.
The pushed moment-density forcing in U_D is proportional to
Z alpha-b_h=0. Differentiating it gives
(Z'alpha+Z alpha'-b_h')sigma+(Zalpha-b_h)sigma'=0.
Thus the original plane coefficient remains one after differentiating
EVERY density; there is no independent complex port load.

All physical coefficient derivatives are retained:
 Ghat'=Fhat'^*Fhat+Fhat*Fhat',
 Ghat''=Fhat''^*Fhat+2Fhat'^*Fhat'+Fhat*Fhat'',
 chat'=Mhat^-1(bhat'-Mhat' chat),
 chat''=Mhat^-1(bhat''-2Mhat' chat'-Mhat'' chat).       (P7.4)
The imaginary energy pairing gives ||Mhat^-1||<=1/(k g_h) when
Ghat>=g_h I. The actual third component of chat need not vanish.
Subtracting the source solve yields (12) without approximation.

Here are explicit sufficient assembly constants for (13). Let
H0=||H||, H1=||H'||, Cc0=|c|, Cc1=|c'|, A1=||A'||,
D=H0+1, Gamma=(k g_h)^-1, cF=1/(4pi). Let Cb be the fixed
H²(S²) point-evaluation constant for the load, including vector size.
All observer norms are Yplus and matrix norms are Euclidean operator
norms. If delta0<=1, set
 g0=cF²(2H0+1), g1=2cF² D, g2=2cF² H1,
 z0=Gamma(Cb+k g0 Cc0),
 m0=A1+2k cF² D H1, m1=2k cF² D,
 z1=Gamma(Cb+k g1 Cc0+m1 z0),
 z2=Gamma(k g2 Cc0+k g0 Cc1+m0 z0),
 C1=Cc0+z0+D z1, C0=Cc1+H1 z0+D z2.                 (P7.5)
Indeed ||delta_G||<=g0 delta0,
||delta_G'||<=g1 delta1+g2 delta0, and
||Mhat'||<=m0+m1 delta1. From (12),
|z|<=z0 delta0, |z'|<=z1 delta1+z2 delta0.
Substitute in Xi, and bound delta0 delta1 by delta1. This proves
||Xi(0)||<=B1h³+C1D1+C0D0. If delta0>1, the same argument uses the
actual finite upper bound for delta0 in D and the product estimates;
no false smallness conclusion follows from this convenient restriction.

The actual outer wall is the literal B_a, including its nonaffine
ordinary base. For its full chart Psi, write F_B=D Psi, J_B=det F_B,
alpha_B=|F_B^-t nu_0|. Its normal and area are
 nu_B composed with Psi=F_B^-t nu_0/alpha_B,
 dS_B composed with Psi=J_B alpha_B dS_0,
 q_B composed with Psi=alpha_B partial_nu0(U_B composed with Psi).
For the actual velocity V_B=f_B nu_B+V_T,
 qdot_B=-Lambda_B(q_B f_B)-H_B q_B f_B+V_T.grad_Gamma q_B,
 nudot_B=-(I-nu_B nu_B^t)(D V_B)^t nu_B,
 (dS_B)dot=(div_Gamma V_B)dS_B.                       (P7.6)
The first formula follows from the full Eulerian boundary value
-q_B f_B and partial_nunu U_B=-H_B q_B on its zero wall. This retains
the current outer solver, q_B, normal and area. The full residual
derivative is E_D(q_D f_D)-E_B(q_B f_B) for the actual two-wall normal
velocities, equivalently -E_B(q_B f_B)-U_D'. No old conormal is used
at the new outer wall, and no deep continuation is needed.

## P8. Pointwise versus finite-step prices, geometry, and the old audit

All estimates up to (13) are at a=0. Smooth differentiability is
obtained on a local real neighborhood |a|<=b preserving these strict
OLD margins: housing/route/control/outer-gap separation; h|beta|<1;
the circular/rounded gradient angles and straight cuts; the full
complementary saddle inverse; the six-root uniqueness/Jacobian margin;
the zero-cut receiver inverse, homogeneous solution-space margin and
weighted deficit; and the positive full source/physical Gram and
passive denominators. A sufficient saddle test is
M_T ||T(a,u)-T(0,u(0))||<=1/2. Apply the corresponding Neumann tests
to the zero-cut receiver and root Jacobian. Require the root travel
bound from (P2.5) to fit its OLD ball. These tests restrict b, not h.
No old selected step is assumed to fit b and no cell value tolerance
is imposed throughout this neighborhood.

The price for extending a POINTWISE estimate to a proposed finite
step can be made explicit without borrowing N60's normalized C2
claim. On the paid fixed-h neighborhood bound the root-composed saddle
by M_T, its first two coefficient jets by K1,K2, and the right-hand
side jets by F0,F1,F2. For each complete solve, the bounds
 X0=M_T F0,
 X1=M_T(F1+K1 X0),
 X2=M_T(F2+2K1 X1+K2 X0)                             (P8.1)
follow by differentiating the equation. The moment and all control
terms are in these coefficients; (P2.5) supplies the first two root
jets. Equivalently the general inverse recurrence is
 ||(T^-1)^(r)||<=M_T sum_(i=1)^r binom(r,i)
                                  ||T^(i)|| ||(T^-1)^(r-i)||.
Its multivariable version gives all mixed root/saddle costs. For example
 u_(tau,a)=J_root^-1{theta_h² A_(tau,a)
 -Re[Z_(tau,a)+Z_(tau,u)u_a+Z_(a,u)u_tau+Z_uu[u_tau,u_a]]}.
No small normalized mixed derivative is inferred.

Using physical chart factors and the fixed outgoing observation map,
(P8.1) gives finite Hhat, Hhat', Hhat'' bounds with the explicit
theta_h^-1 normalization retained. Their generic second bound may
be exponentially large. The whole outgoing observation map is
bounded from the complete weak solution on the 45/k sphere to the
fixed larger annulus/FF4 H² norm; the complete spherical multipliers
or the separated kernels give this bound, without angular truncation.
Compute Ghat jets by (P7.4), bhat jets by point evaluation, and put
M1hat=||Mhat'||, M2hat=||Mhat''|| on this neighborhood. Then valid
finite coefficient bounds are
 Chat0=Gamma ||bhat||,
 Chat1=Gamma(||bhat'||+M1hat Chat0),
 Chat2=Gamma(||bhat''||+2M1hat Chat1+M2hat Chat0).
The sealed source jets are paid separately by (P7.2)--(P7.3). Hence
one explicit sufficient Lambda_Xi is the sum of bounds in

 Xi'=Berr''+Hhat''chat+2Hhat'chat'+Hhat chat''
                    -H''c-2H'c'-Hc''.               (P8.2)

This is a complete finite bound, not a small normalized C2 assertion.
Integrate Xi(a)=Xi(0)+integral_0^a Xi'(t)dt in
 R_h(a)-R_pred(a)=-integral_0^a Xi(t)dt.
It gives (14) for both signs of a. Alternatively applying the direct
P3--P5 estimate at every point requires the corresponding BASE energy
quantity at every one of those points. Neither method replaces a
pointwise bound by an unproved uniform strip estimate. The actual
current-target predictor inequality remains a separate unproved test.

The complete full inverse is separately obtained from the moment
split: the saddle/complement is bounded, and
 Z^-1=theta_h^-2 Mhat^-1.
Including the full lift/right-inverse maps gives
 M_full<=C_data[1+2/(k g_h theta_h²)].                 (P8.3)
It is not substituted for the normalized transmission estimates.
If the physical inverse is pulled to a reference with map and inverse
C¹ bounds B1>=1, the H¹ pullback bounds are <=B1³ in each direction.
The dual map has the same norm, so the reference inverse costs
B1^6 M_full, not merely one factor of B1³. This is the physical/dual
conversion required by the literal 4137 ordinary interface.

For each fixed spatial j, differentiate the actual active defining
functions, the inverse two-gradient matrices and the fixed mollifier.
An rth derivative of the mollifier costs at most C_r epsilon^(1-r).
This generates a finite majorant v_j(h) for the complete velocity,
including every tube, both mouths, the housing and the six-root
control term. The physical velocity is
(partial_u T_u[u']+D T_u V) composed with T_u^-1.
For travel length A, a map bound is B1(A)<=exp(A v1). For j>=2 use
 exp(A v1) integral_0^A
   sum_(partitions pi of {1,...,j}, |pi|>=2)
          v_|pi| product_(E in pi) B_|E|(t) dt.       (P8.4)
Reverse time gives the inverse bounds. The actual normal velocity
and area derivatives follow by products with the current normal and
div_Gamma V. All high spatial powers of h^-1 remain in v_j.

The complete boundary is transported by a smooth ambient isotopy.
Thus connected material, connected full boundary and connected own
exterior persist. Old local and nonlocal separation gives reach
>=c_geo h²/k and channel radii >=ell_min h/(4k) after a sufficiently
small neighborhood restriction; the positive outer gap persists.
At regraph radius r_re=c_geo h²/(8k), subdivide a finite path at
steps below min{log(5/4)/(1+v1),r_re/[8(1+v0)]}. The paid normal
projection is then invertible and its differentiated inverse gives
every fixed regraph cost. Full physical fields and conormals use
(P8.3), the actual atlas and differentiated local elliptic equations.
The new outer field has its own sealed inverse and (P7.6). No shell
nonresonance, lost fluid branch or inward continuation is introduced.

Finally compare with the actual old qualifications, rather than a
new existential selection.

* Native428 P8 and Appendix A require the complementary/root/receiver
  thresholds, Delta_G<=g_*/2, E_plus<=tau_plus, and any declared
  exposed-conormal error tests. Its value error is bounded by
  C[eta_in+eta_out+h+h^-N exp(-c/h)]. These eta quantities are value
  amplitude/cap-mass defects, not the energy integrals in (5).
* Nativeac6 P8.2, equation (8.5), uses Eplus bounded by its three
  fixed tolerances, E_q,1/E_q,2 chart tests, Gram, geometry and root
  thresholds. It explicitly uses C0 transfer only. It is also a
  separately selected initial instance, not an identity with 4137.
* Native4137 SP6 and HP3 freeze its one positive h using all original
  affc/428 conditions, the exposed top-patch condition, and
  E_plus(h_*)<=S0 eta/2048. HP4 then defines finite ordinary caps
  using the full inverse and geometry. HP5 holds the inner body and
  its roots literally fixed along the appended ordinary output.
  None of those lines imposes a small bound for (5) relative to the
  actual new residual or to the profile derivatives in C_data.

Native428's base energy estimates therefore PAY bounded nu_I,nu_O.
Its value proof, strengthened here by (P6.1)--(P6.3), explains their
qualitative localization. It does NOT supply an evaluated or explicitly
selected small bound for them at this h_*. There is no quantitative
reverse inequality from finitely many cap masses to these complete
energy norms in the cited qualifications. A smooth compactly supported
test function away from caps has all cap masses zero and positive
energy; this only illustrates the missing functional implication,
not a physical counterexample to the uniquely solved family.

Thus the N62 direct certificate replaces the unqualified new-strip
value defect by a precisely defined OLD-STATE energy test. It does not
claim that test has already been paid to the current residual scale.
Nor does the fixed-row law automatically track the post-ordinary outer
target. Those two actual comparisons and the finite-step remainder
are the outstanding consumer obligations. A large sufficient upper
bound proves neither a lower derivative bound nor unaffordability.
This ends the single bounded AUTHOR candidate; there is no gate,
renewal, trajectory, infinite budget, or original exact-pair claim.
