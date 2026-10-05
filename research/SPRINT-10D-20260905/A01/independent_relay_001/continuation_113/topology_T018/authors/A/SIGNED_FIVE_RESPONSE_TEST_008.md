# Signed same-source feedback after the lawful original-t row repair

AUTHOR_RESEARCH. Same U002 and actual positive S*=S(t0), t0=tau/4.
This is the final directed follow-through after file007. No new state,
new inverse, numerical head or acceptance is assumed. All boundary
functions below are complete actual outgoing responses. Real-linear
projections never commute past a complex scalar without calculation.

## 1. Repair first, and retain the original nonlinear object

The nonlinear object remains G=(F,c/t), F=exp(-i chi) Tr_B U.
At each FIXED original t use the invertible output identification

    R_t=diag(I,t/t0),   R_t DG|_(dt=0)=(DF,dc/t0).       (71)

All anchor comparisons below use (71), not the unrescaled operator
of the failed test in file006. The actual lower residual is identified
as c/t0, so its fixed-t correction is still dc=-c. If t is varied,

    R_t D(c/t)=dc/t0-c dt/(t0 t),
    D(R_t G)_lower=dc/t0.                              (72)

The difference is exactly (DR_t)G, not a deleted physical term.
The signed test below is a family of FIXED-t correction operators;
it does not claim a joint t-Newton solve. Every finite coordinate
dc1,dc2,du,dchi, both low rows and the constant/flux obligation remain.

## 2. The five responses have constrained, not arbitrary coefficients

First fix the actual anchor geometry and source center. Let W[f] be
its whole soft-inner-wall total field for incident f. Set W*=U*,
W_p=W[p], W_m=W[m], W_j=W[r_j], with exactly the sources in U002.
The supplied source identity follows directly by eliminating h:

 I=kappa I*+C_p p+C_m m+exp(i chi) zeta sum c_j r_j,
 kappa=(1-t)exp(i(chi-chi*))zeta/[(1-t0)zeta*],
 C_p=t-kappa t0,
 C_m=-(1-t)exp(i chi)(u-u*)/zeta*.                   (73)

Actual forward linearity gives the SAME identity for the five fields.
The trace of kappa U* is zero, but its inner and outer normals are
not zero. Omitting either normal would corrupt the leading operator.

It is useful to display the exact diagnostic gauge V=exp(-i chi)U/zeta.
Put V*=exp(-i chi*)U*/zeta*, beta=(1-t)/(1-t0)>0 and

 d_p=t exp(-i chi)/zeta-beta t0 exp(-i chi*)/zeta*,
 d_m=(1-t)(1/zeta-1/zeta*)
     =-(1-t)(u-u*)/(zeta zeta*).

Then, as a WHOLE field, including both normal traces,

    V=beta V*+d_p W_p+d_m W_m+sum c_j W_j.          (74)

These coefficients range on the stated real source parameter set.
There is no replacement by independent complex d_p,d_m,c_j. In
particular beta is real, c_j are real, and d_m,d_p are linked to the
same t,u,chi. For any current geometry the source identity still
holds after its actual W is substituted; its anchor-incident trace
W[I*]|B is then generally NONZERO. Only at the fixed anchor walls
may the first trace in (74) be erased. Geometry variation is not
covered by pretending this trace stays zero.

Write a0,b0 for normals of V*, a_l,b_l,f_l for the corresponding
normals and B trace of W_l. At fixed anchor walls (74) says

 abar=beta a0+delta a, bbar=beta b0+delta b,
 Fbar=delta f,
 (delta a,delta b,delta f)
     =d_p(a_p,b_p,f_p)+d_m(a_m,b_m,f_m)
                                  +sum c_j(a_j,b_j,f_j). (75)

Thus the paired normal and residual-gradient changes arise from
the SAME four coefficients, as required.

## 3. Exact real projection and the signed paired-normal term

Let b=exp(-i chi)partial_n U=zeta bbar. Direct substitution into
the actual R,S,J of the task gives

 b_R=-(|zeta|^2/v) Im bbar,
 J_b(zeta w)=T_bbar w,
 T_bbar w=Re w-[Re bbar/Im bbar] Im w.              (76)

Here and below Re and Im mean their coefficient-reflected analytic
extensions on complex ellipses. They agree with the real-wall
operations, not pointwise conjugation of a complex coordinate.
Consequently every reciprocal is still the actual b_R reciprocal.

Normalize the normals in (75) by beta. Put ea=delta a/beta,
eb=delta b/beta, B=Im b0, n0=Re b0/B, T0=Re-n0 Im and

    r=Im eb/B, q=T0 eb/B, nu=q/(1+r).

On an actual reciprocal chart, exactly

 T_bbar=T0-nu Im,
 beta^-1 T_bbar E(abar h)-T0 E(a0 h)
    =T0 E(ea h)-nu Im E((a0+ea)h).                (77)

For example the SIGNED first-order operator is

    V_e h=T0 E(ea h)-q Im E(a0 h),

and the exact remainder to it is

    [q r/(1+r)] Im E(a0 h)-[q/(1+r)] Im E(ea h).  (78)

The first term V_e is a paired-response operator, not the sum of
independent normal norms. A sufficient complete bound if ||r||_#<1
is

 ||difference in (77)|| <= ||V_e||
   +||q||_#/(1-||r||_#)
       [||r||_# ||Im E M_a0||+||Im E M_ea||].     (79)

Use the specified actual multiplier and critical transfer spaces
of file007, at both p and p+1 for a one-order remainder. Formula
(79) preserves a possible cancellation inside V_e. No available
source identity makes V_e vanish for arbitrary real h. Its two
terms involve inner-to-outer propagation and multiplication by
outer normal data in different orders.

## 4. Do not confuse a frozen physical row with a differentiated gauge

For fixed geometry, after dividing the phase-diagnostic derivative
DF by zeta as a FROZEN row operation, its explicit source columns are

 L_u^fr=[(1-t)M h+sum c_j M r_j]/zeta,
 L_chi^fr=-i t exp(-i chi)M p/zeta,
 L_cj^fr=M r_j.                                    (80)

The c_j DQ_j and -i dchi F terms have been included before deriving
these equalities. In particular L_u^fr is NOT obtained by discarding
the normal contribution beta a0 or beta b0 in (75).

If instead the NONLINEAR map Fbar=F/zeta is differentiated, its u
column is L_u^fr-Fbar/zeta, exactly the lead's J3; its other columns
are as in (80). For that alternative residual, (77)--(79) still
apply to the geometry part but this additional finite column must
be retained. The two off-zero linear equations are not identified.
The following test uses the lawful frozen physical row (80).

## 5. A stronger exact t-family test, beyond the phase slice

Now specialize only u=u*, chi=chi*, c=0, leaving the WHOLE specified
t interval [t0/2,(1+t0)/2]. This is an actual slice of U002, not a
zero-state assertion. For this section only, absorb the fixed factor
exp(-i chi*)/zeta* into the plane response and call its triple
(aP,bP,fP). Then

 abar=beta(a0+lambda aP), bbar=beta(b0+lambda bP),
 Fbar=beta lambda fP,
 lambda=(t-t0)/(1-t),
 -t0/(2-t0)<=lambda<=1.                            (81)

The anchor normal has therefore been retained exactly. In this
slice the SIGNED source columns of the frozen physical row obey

    L_u,t^fr=beta L_u,*,
    L_chi,t^fr=(t/t0)L_chi,*,
    L_cj,t^fr=L_cj,*.                              (82)

For the differentiated Fbar alternative the first of (82) would
instead contain -beta lambda fP/zeta*. Formula (82) is an actual
cancellation, not a smallness assumption or independent choice of
parameter loads.

Let J_t be the full frozen physical joint correction in these
coordinates, including the conformal transport of file007. Its
upper normalization calN and c0 are unchanged on this slice. Use
the exact REAL domain identification

 D_t=diag(beta I_h,I_dc,beta I_du,(t/t0) I_dchi),
 Jhat_t=R_t J_t D_t^-1.                            (83)

On the complete stated t interval, ||D_t^-1||<=2 in the product
Hilbert norms, since beta>=1/2 and t/t0>=1/2. Thus undoing this
identification has a paid bound; it is not an assumed input-tail
gain. At t0 both identifications are the identity. The lower rows
of Jhat_t are EXACTLY dc/t0, and the explicit source load before
the real projection is now the entire ANCHOR load

 C_* z=sum L_cj,* dc_j+L_u,* du+L_chi,* dchi.       (84)

This pays a source-column comparison across this t slice rather
than bounding four independently varying columns by absolute norms.
It does not pay the changed normals or their signed feedback.

## 6. Full signed defect, including inner/outer transport and all finite rows

Set rP=Im bP/B, qP=T0 bP/B,

 nu_lambda=lambda qP/(1+lambda rP),
 T_lambda=T0-nu_lambda Im, B_lambda=B+lambda Im bP,
 a_lambda=a0+lambda aP,
 W_P=T0 E M_aP-M_qP Im E M_a0,
 V_P=M_rP T0 E M_aP-M_qP Im E M_aP.               (85)

The exact normal-only defect of Jhat_t against J_* has upper part

 calN c0 {lambda M_(1/(1+lambda rP))(W_P+lambda V_P)h
                                      +nu_lambda Im(C_* z)}. (86)

This follows by clearing 1+lambda rP in (77). W_P and V_P are
actual signed ALL-MODE operators. In particular V_P is not zero
because E(aP h) need not equal bP times a real function for an
arbitrary real inner velocity h.

Use EXACTLY D_B,D_A from file007(58)--(61): their outer coth(nD)
Hilbert term, inner csch(nD) term including Q^n, both means and
the low-coordinate multiplier mixing are unchanged. With

 O_lambda=I-D_B M_(lambda Im(fP_mu)/B_lambda),
 Z_lambda(h,z)=[D_B M_(1/B_lambda) Im E M_a_lambda-D_A]h
                              -D_B M_(1/B_lambda) Im(C_* z),

the COMPLETE additional transport in Jhat_t is

 calN c0 lambda (T_lambda fP_mu) O_lambda^-1 Z_lambda(h,z). (87)

To derive (87), write the actual outer recovery equation and set
w_hat=beta(D_B H_B-D_A H_A), with H_A=h/beta from (83).
Then O_lambda w_hat=Z_lambda. The factor beta in Fbar_mu cancels
the factor beta^-1 in the actual tangential speed, giving precisely
(87). No derivative of the moving projector is being substituted.

The actual outer velocity is recovered as

 beta H_B=B_lambda^-1[Im E(a_lambda h)-Im(C_* z)]
              +(lambda Im fP_mu/B_lambda) w_hat.     (88)

Equations (86)--(88), plus dc/t0, retain every finite return and
physical low row. The mean/modulus equations remain Qdot=Q(A0-B0),
f0=B0 on the recovered actual velocities. They are not absorbed
into a high principal or dropped by a Hilbert transform. The
nonlinear constant still needs the physical flux/beta estimate.

One checkable SIGNED sufficient test is the following. Require the
actual complex reciprocal and O_lambda inverse; for example

 ||lambda rP||_#<1,
 k_lambda=||D_B M_(lambda Im fP_mu/B_lambda)||<1.    (89)

Put

 S_lambda=||M_(1/(1+lambda rP))(W_P+lambda V_P)||,
 Q_lambda=||M_nu_lambda Im C_*||,
 Tcost_lambda=||M_(lambda T_lambda fP_mu)
                                      O_lambda^-1 Z_lambda||.

These are norms of the DISPLAYED SIGNED complete operators, not
unspecified Lipschitz constants. Bounds for Tcost can use the paid
file007 dA,dB and 1/(1-k_lambda), preserving the exact finite load
C_*. If a legitimate full anchor inverse bound is M_*, then

 M_* ||calN|| |c0|
       [|lambda| S_lambda+Q_lambda+Tcost_lambda] <1 (90)

proves a complete anchor correction inverse on this slice after
(83), with physical input recovery cost at most two. Instead one
may compute the norm of the combined operator (86)+(87) before
majorizing its summands, preserving still further signed cancellation.
Every finite column and low row is in that combined operator.

There is no assertion that (89) or (90) holds on the whole interval.
At its included upper endpoint lambda=1. Shrinking the geometric,
u,chi,c radii does not shrink that coefficient or evaluate W_P,V_P,
O_1^-1 or their joint signed norm. On that endpoint Fbar=fP/2.
The formulas neither prove singularity nor reduce this question
to fixed-wall source rigidity.

For right-normalized finite feedback, (86)+(87) must be included in
the ACTUAL ordered principal and remainder of file007(70), using
the original-t finite completion of file006 or its identified one.
The exact E=K P^-1 then still has Pi_N E Q_N and all FOUR finite
coordinates. Finite rank source identities do not eliminate the
infinite h-to-h term W_P or transport in (87).

## 7. What this pays, what it does not pay, and nearest scope

The explicit coefficients (73)--(75), signed paired-normal identity
(77), and t-family normalization (82)--(88) are positive algebraic
advances over the phase-only estimate. In particular (82)--(83)
pay the source-coordinate scaling and its inverse on the WHOLE
prescribed t slice, without an artificial t/t0 lower-row defect.
They do not establish a favorable full-joint norm or finite head.

For general u,chi,c on U002 the coefficients remain constrained by
(74); complex factors in (80) are not arbitrary real changes of
parameter variables. For varying geometry the extra W[I*] trace
and normal/transfer variations return. Lead004 V2--V10 supplies a
symbolic old-anchor rotated conormal estimate with explicit matrix,
rotation and lifting factors. It does not supply favorable values
for (89)--(90), the modulus resampling, or the full joint feedback.

Nearest directed source precedents: C112 B001(B3)--(B11) and
B004(U6)--(U9) give the actual source cancellation and phase gain,
with the unresolved real monopole/t column; all those derivations
were read in full. Their zero-state Schur identities are not used
off zero. C104 p005_STATEMENT and p001_DEPENDENCY_SCOPE give a
real-rate LOWER wall/core cost only on the complete small O(t) C3
double-zero class. That is neither an analytic inverse upper bound
nor a signed bound for the off-zero operator here. C104 is used
only for this scope comparison; no C104 theorem is a premise.

The first open arrow is now sharply exposed even on a fixed actual
geometry: the constrained actual five-response data -> a favorable
uniform signed transport-inclusive joint bound such as (89)--(90),
or a fully paid right-normalized finite head, with geometry/modulus
variation added for the whole U002. The known identities and old
fixed-wall restrictions do not establish that inequality. No new
zero-control state, protected interval, old-coverage enlargement
or removal of the auxiliary incident has been obtained.

Reproduce by source substitution, actual forward linearity, the
real quotient calculation (76), and the full Laurent formulas in
file007. No numerical operation, public search, verifier, model
request or descendant is part of this derivation. If differentiating
along t rather than taking the fixed-t family, retain (72),
beta'=-1/(1-t0), lambda'=(1-t0)/(1-t)^2 and the derivative 1/t0
of the chi entry of D_t; none is silently zero.
