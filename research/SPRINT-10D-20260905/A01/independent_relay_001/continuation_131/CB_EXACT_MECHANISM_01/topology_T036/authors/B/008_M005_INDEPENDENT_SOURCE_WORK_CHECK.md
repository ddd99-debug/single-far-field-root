# B008 — independent M005 source-work and radiation check

AUTHOR bounded followthrough, actual J036 hidden component; no free density, new radius, scattering solve or assumed bad sign. M005 was read in full. Its signs, full-source scope and FF4 factor are correct under its printed face regularity hypotheses.

## 1. Domain, signs and actual moments

Let H be a reflection-invariant bounded common-fluid component with exclusive faces P0 on Gamma_D and P1=S P0 on Gamma_SD, up to the stated regular lower-dimensional edges. Suppose the ACTUAL fields obey U_S=aU in H. Then a=+1 or−1 by applying S twice and own-field nontriviality. On P0 the actual normal q=partial_nuD U points INTO H. On P1, partial_nuSD U=a^(-1)q_S. The outward normal of H is the negative of these material normals.

For any entire Helmholtz v, Green's identity with U=0 on all boundary(H) gives

    A_v+a^(-1)B_v=0,
    A_v=int_P0 conjugate(v)q, B_v=int_P1 conjugate(v)q_S.

Both minus outward-H signs cancel. Since the actual reflected density satisfies q_S(Sx)=q(x), v(Sx)=epsilon v(x) gives B_v=epsilon A_v, hence (1+epsilon/a)A_v=0. In plane coordinates x1=0, p is even and x1 p is an entire odd Helmholtz solution because d1=0. Thus A_p=0 for a=+1 and A_(x1 p)=0 for a=−1, as stated by M005.

For odd a=−1 this does NOT give A_p=0. The odd weighted moment is a forward tangential derivative of the inner-face amplitude; it is not an extinction identity or a second physical incidence.

## 2. Independent FF4 normalization check

Let Phi=exp(ik|x−y|)/(4pi|x−y|), with L Phi=−delta, and let S_Gamma be its outgoing single layer on the ENTIRE own wall. Mathematical zero extension gives LW=q delta_Gamma, hence actual s=−S_Gamma q on the own exterior. Its wall trace gives S_Gamma q=p. Define the unsigned source transform

    A_q(theta)=int_Gamma exp(−ik theta.y) q(y)dS_y,

so the physical FF4 F=−A_q. The exact identity

    Im Phi(x,y)=c_k int_S² exp(ik theta.(x−y))dtheta,
    c_k=k/(16pi²),

follows from the angular integral4pi sin(k|x−y|)/(k|x−y|). For <f,g>=int conjugate(f)g,

    Im<q,S_Gamma q>=c_k ||A_q||²=c_k ||F||².

The real-kernel self form is real, but this holds only for the COMPLETE same-density quadratic form. Since S_Gamma q=p,

    −Im int_Gamma conjugate(p)q=c_k||F||².

For a nonempty actual sound-soft obstacle the right side is strictly positive: zero F gives zero actual s by the full outgoing expansion and connected own-exterior continuation, contradicting p+s=0 on the wall with |p|=1. The nondecaying total U is never treated as outgoing.

## 3. Mixed real-kernel term: exact sign, no deletion

Assume now a=+1. Split the SAME smooth actual q into q0=1_P0 q and qe=q−q0, as L2 densities on the whole smooth Gamma. Their piecewise-smooth face restriction is permitted here; no arbitrary H^(-1/2) distribution is multiplied by a sharp indicator. Put A0=A_(q0), Ae=A_(qe), R=Re_kernel(S_Gamma), I=Im_kernel(S_Gamma).

The COMPLEX identity A_p=0 implies

    <q0,S_Gamma(q0+qe)>=0.

Taking its imaginary part gives exactly

    0=c_k||A0||² + Im<q0,R qe> + c_k Re<A0,Ae>_S².       (8.1)

The signs are unchanged if physical partial far fields −A0,−Ae are used instead. A real symmetric kernel makes <q0,Rq0> real and <qe,Rq0>=conjugate(<q0,Rqe>); it does NOT make <q0,Rqe> real. Only the reversed mixed terms in the FULL same-density quadratic form cancel their imaginary parts. M005's undeleted term is therefore mandatory.

In particular, the only immediate Cauchy-Schwarz bound is

    |Im<q0,Rqe>+c_k||A0||²| <= c_k||A0|| ||Ae||.

It contains the unbounded/unknown actual complementary response and gives no contradiction or correction estimate by itself.

## 4. Stronger paid consequence: complete inner radiation parity

The pocket assumption gives more than the single incident moment. Define w_H=U on H and0 elsewhere. In the printed finite piecewise-smooth zero-wall setting it is H1 with compact support; the regular edge argument has no extra line source. Its complete distributional equation is

    Lw_H=q0 delta_P0+a^(-1)q_S delta_P1.

Taking the full spherical Fourier restriction of this compact source yields, for EVERY theta,

    A0(theta)+a^(-1) A0(S theta)=0                    (8.2)

for the plane through the coordinate origin. An affine reflection carries the exact translation phase; using the centered plane coordinate removes it. Thus A0 is ODD if a=+1 and EVEN if a=−1: radiation parity is opposite to the field parity in the pocket. The earlier p and x1p moments are just the corresponding forward-value/derivative consequences.

Equation(8.2) is source-specific and uses the whole compact pocket source with both actual face normals. It does not assert a parity for qe or the ENTIRE obstacle. For a=+1 the radiation mixed term in(8.1) sees only the odd part of Ae, but the real-kernel near-field term remains. Replacing qe by a reflected face would change the source decomposition.

## 5. The inner-face radiation is nonzero under the actual CB hypotheses

Assume P0 is nonempty open, as required for a genuine handoff. Actual-source non-silence gives q0 nonzero. There is also a nonempty open complementary wall patch: distinct congruent CB donors have an exposed patch of Gamma_D adjoining the common unbounded exterior, by the equal-volume/connected-exterior argument in B005 section2. Such a patch cannot belong to the bounded pocket face P0. The exclusive-face hypothesis excludes D=SD.

If A0 were identically zero, the mathematical single layer S_Gamma q0 would be zero on the connected actual exterior G_D by outgoing uniqueness. On a smaller open complementary wall patch its density is zero, so the layer is analytic through that patch and zero in an open part of the material D. Connectedness of the MATERIAL D propagates this zero through D. The layer is H1_loc and zero on both sides almost everywhere, hence zero globally. Its distributional source −q0 delta_Gamma would then be zero, contradicting q0 nonzero. Thus

    ||A0||>0.

This does not rely on a nonresonant interior problem; continuation from an actual density-free patch removes possible interior eigenfunctions. It is a strict qualitative fact, not a uniform lower bound.

Combining it with the actual inner work gives a PAID exact coupling relation:

    Im<q0,S_Gamma qe>=−c_k||A0||²<0.                 (8.3)

This is the total mixed outgoing-layer form. It does NOT determine the sign of Im<q0,Rqe> alone. No unfavorable actual sign has been fabricated or inferred from a matrix example.

## 6. Why the paid relations do not close the source attack

The complementary-wall identity is

    −Im A_p,ext=c_k||A0+Ae||²>0.

Its expansion is exactly consistent with(8.1): the reversed real-kernel mixed term supplies the missing cancellation. The parity relation(8.2) only projects the radiation cross term onto the matching parity of Ae. There is no derived parity of qe on the same material, nor a signed bound on its real-kernel pairing with q0. Strict nonzero inner radiation therefore requires actual complementary coupling; it does not forbid it.

The first unproved step for this route is a NONCIRCULAR bound or signed relation for the ACTUAL quantity Im<q0,Rqe> (together with the actual radiation cross term) strong enough to contradict or solve(8.1). The currently supplied geometry/source assumptions give no such estimate. Substituting(8.1) back into itself, discarding the complementary wall, using only radiation positivity, or treating x1p as a new incident experiment does not pay it.

Comparison with B007: the specified cups have an executable actual continuation obstruction that rejects their handoffs. M005/B008 supplies exact source-work/parity/coupling identities for a general invariant hidden pocket, but no independent sign estimate or realizable correction. Both are old-method/application-level results; neither creates a physical matching state or an original CB/SC terminal proof.
