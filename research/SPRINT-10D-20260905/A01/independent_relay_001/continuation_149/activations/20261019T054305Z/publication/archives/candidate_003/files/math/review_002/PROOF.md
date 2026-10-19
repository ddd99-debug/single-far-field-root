# C149 review_002 complete proof and actual dependencies

Scope is exactly STATEMENT A-D. This packet includes every consumed source
proof in full. Review_001's correct return is provenance only; reconstruct
its included proof instead of using the return as a premise. The current
main C149 target remains unproved. No native verifier is invoked by this
author, and this packet is for the coordinator alone to submit.

Notation: in the following E1-E10, seam e is fixed and nonzero. It is
independent of epsilon_cap in the endpoint graph (called e in that earlier
proof) and of every old leaf epsilon_j. Root R is independent of phase
sigma. In the translated proof zeta=Re x(B)-r, w=Im x(B), and mu_src is
the actual fixed gauge (24) in the included endpoint proof.

The complete primitive needed for open edge accounting is as follows.
At Y*, q=b_N(a-2b)+s^2, J0=1/(2i),
E(q,b_N,s)=U_sigma(2b+(q-s^2)/b_N,b_N,s), alpha=(s/b_N)db_N-ds.
Then eta=d beta+H, where
beta=-J0 E exp(sigma i kappa R)alpha/(2pi R) and
H=J0 exp(sigma i kappa R)/(2pi)
 {dR wedge[(E_s/b_N)db_N+4E_q alpha]
             +(2R E_q-sigma i kappa E)/b_N db_N wedge ds}.
All derivatives hold the other displayed coordinates fixed. H is
holomorphic through R=0 and closed; beta is used only off R=0. The full
coordinate derivation and the actual fields are in appended E146 section 4,
not inferred from a residue theorem. On the two real negative banks,
R=+iL and R=-iL, its difference is
U_sigma(Z)cosh(kappa L)/(2pi L)((s/h)dh-ds).
This actual value and every H contribution remain on open faces.

# Complete truncated-bank boundary and the actual retained carrying cap

AUTHOR_RESEARCH, after freezing review_001. Not part of that packet. This is
the same source history and the same one compact-leaf repair. It resolves
the local endpoint attachment previously left open in working PROOF 6 and
exhibits the remaining non-T compensation as an actual closed chain.

In sections 1–2, e is a seam truncation parameter, independent of the cap
parameter epsilon_cap and of every fixed epsilon_j in the old leaf charts.
Section 3 uses the original graph with its admitted small epsilon_cap.

## 1. Every local wall attachment is paid, including multiple real roots

The complete COORDINATOR_WALL_EDGE_RETRACTION_004 was read and checked.
For a real incidence on either Gamma_mu at Y*, write Z=A+h nu+xi t+s l.
Then xi=0 and 2bh=|Z-A|^2, hence h>0 because A lies strictly inside both
level bodies. The rational circle polynomial in PROOF (17) is nonzero and
has degree at most eight. Thus the incidence sets are finite, with every
multiple root retained, and have a uniform strictly positive T clearance.

The covectors dq and dP are complex independent there. Dependence would
give Y*-Z=c grad P(Z); the gradient is real nonzero, so q=0 implies c=0,
contrary to Im Y*=b t!=0. Choose one coordinate linear form L=v_j with
det D(q,P,L)!=0. This is possible since the two gradients are independent.
It gives a holomorphic inverse Psi_mu(q,p,L), p=P+mu, on a sufficiently
small polydisk whose image closure lies in the already paid T chart.
For completeness, the local inverse follows by normalizing the invertible
Jacobian to the identity and solving v=w-(F(v)-v) on a small closed complex
ball where the derivative of F-identity has norm <1/2. The contraction
iterates converge uniformly for w in a smaller ball, giving a holomorphic
inverse. All maps here are the actual polynomial q,P and linear L; no
unproved source field is inserted in this coordinate construction.

Choose a small fixed e>0 so the seam q=-e^2 on the real plane section is
regular. This is possible without deleting any original q=0 degeneracy.
The plane section is a smooth compact real-analytic strictly convex oval:
its plane contains the interior point A, so a normal parallel to the plane
normal cannot occur on the zero-height section. q restricted to this oval
is nonconstant. If constant, the oval would be a whole circle centered at
X*, and the circular-section coefficient calculation in coordinator 001
would force X*=0, whereas its first coordinate r+b>0. A nonzero real-analytic
derivative on a compact oval has finitely many zeros. Avoid their finitely
many q values when choosing e. As e tends to zero, every new seam endpoint
approaches an original incidence, so finitely many of the above charts
cover ALL endpoints for sufficiently small e. Original tangencies and
multiple roots have not been replaced by a generic-input assumption.

At each real seam endpoint v_e, fix its real b_N=h_e>0 and s=s_e and use
the existing half-turn curve

 r=e exp(i phi), a=2b+(r^2-s_e^2)/h_e,
                  pi/2<=phi<=3pi/2.                       (E1)

At both ends its projection is v_e, but the roots are opposite. Write
this curve in its actual coordinates as (q_phi,p_phi,L_phi). The full
two-patch

 E_mu(phi,tau)=Psi_mu(q_phi,(1-tau)p_phi,L_phi), 0<=tau<=1,  (E2)

preserves q=r^2 EXACTLY. Its tau=1 edge lies on the actual complexified
wall P=-mu; its phi-end edges are constant because p_phi=0 there. Hence
its oriented boundary is exactly the connector minus the true wall curve,
up to the chosen overall orientation. It closes that connector-to-wall
attachment on the ROOT cover, not just in projection. All actual U_sigma
values and derivatives are those of T. On each compact patch |q|=e^2;
freezing the source patch, a target ball of radius less than
min(1,e^2/[16(M+1)]) gives a strict nonzero root margin by the near-one
ratio construction, where M=max|Y*-v| on that patch. Take the minimum
over the finite collection. This pays whole open target windows.

The integral of an OPEN E_mu is not set to zero. Its actual contribution is
integral_boundary E_mu beta+integral_E_mu H using PROOF (14). On the outer
wall curve U_sigma=0 on its original complex Q germ, so its beta value term
vanishes there; H and full normal data remain. On the inner wall beta is
generally nonzero. These terms must be attached with their real orientations.
Closed negative-cut components have no such endpoint attachments and remain
in their entirety. No tube on an unexamined component is silently discarded.

## 2. A global half-turn three-chain pays the WHOLE truncated bank boundary

Here the candidate half-turn can be written over the entire real planar
shell, rather than just at individual endpoints. Let

 R_e={A+h nu+s l in W: L(h,s)^2=2bh-h^2-s^2>=e^2}.

It is a compact oriented planar two-chain with all its actual boundary
components, including closed wall components. All its points have h>0,
uniformly by compactness. Define the explicit three-chain on the root cover

 K_e(phi,h,s):
   r=L(h,s) exp(i phi), b_N=h, s=s,
   a=2b+(r^2-s^2)/h,       pi/2<=phi<=3pi/2.                 (E3)

At phi=pi/2 and 3pi/2 its projections are the original real R_e, on the
two different banks. At every intermediate phi,

 Re a=h+L^2(1+cos(2phi))/h>=h>0,
 Re b_N=h>0, Im s=0.                                      (E4)

Thus the ENTIRE K_e stays in the ACTUAL T; this is stronger than a small
endpoint displacement argument. Its root never vanishes: |q|=L^2>=e^2.
All sources, including those far from the small collar, have the SAME
previously proved physical T field. The image is compact and smooth on
each face, with finite mass; the positive h and L lower bounds control
every denominator and derivative. Corners use their ordinary chain
orientations. No new geometric source field is assumed.

Let T_e(C) denote the induced half-turn tube over an oriented boundary curve
C of R_e, with the SAME formula (E3). With product orientation dphi wedge
orientation(R_e), the exact lifted boundary is

 partial K_e=R_e^- -R_e^+ -T_e(partial R_e).

Consequently the actually CLOSED lifted two-cycle

 Z_e=R_e^+-R_e^-+T_e(partial R_e)=-partial K_e              (E5)

has exactly zero complete Green period, by Stokes OFF q=0. Its tube term
includes EVERY inner-wall arc, outer-wall arc, q=-e^2 seam curve, and closed
boundary component. At a corner the two tube endpoint curves cancel because
they are the same (E3) with opposite induced orientations and the same root.
The bank/wall primitive charge (16) is compensated by these actual tubes,
not removed. In particular an individual bank or tube need not have zero
period. Formula (E5) proves the complete finite truncated relation.

If a complex-wall endpoint attachment is needed, insert all patches (E2)
with their paired orientations and retain their beta/H integrals. This is
an explicit change of the boundary presentation, not a claim that those
open patches vanish. For fixed e, compactness and the displayed q margin
give one positive full target ball for (E3)-(E5). No limit e->0, no crossing
of the meromorphic primitive pole, and no finite target-history theorem
through B_dagger follows from this truncated identity.

This actual global bank-cycle closure is consistent with the old C146
zero-period theorem for closed T cycles. It is not the original p-U class.

## 3. Identify the non-T carrying compensation as an ACTUAL chain

Use the inner wall first. Let d_A=dist(A,Gamma_lambda)>0 and choose
0<h_c<d_A^2/(4b). Choose a real sphere S_R centered at A enclosing K,
with R>2b and h_c below its top. Split Gamma_lambda and S_R by h=h_c;
write Gamma^-,Gamma^+,S_R^-,S_R^+ and let A_h be the real planar annulus
between Gamma_lambda and S_R at h_c, oriented by +nu. Every point outside
the inner level with h<=h_c has

 Re q(Y*,v)=|v-A|^2-2bh>=d_A^2-2bh_c>d_A^2/2.             (E6)

The real exterior region below that plane has boundary
S_R^- -Gamma^- +A_h. Its full Green identity and the original real
plane/radiation calibration give the actual cap

 C_out=S_R^+-A_h, Z_out=Gamma^-+C_out,
                         I_sigma(Z_out)=p_sigma.         (E7)

All cap sources lie in T. The whole real sphere period p follows directly
from the complete physical formula U=p-Sq_D: on the real fluid between D
and S_R, Green gives I(S_R)-S q_D=U. The initial real-open identity and
the positive sphere gap R^2-2bR carry it to Y*. Thus this use of (E7) does
not substitute an unread verdict for a radiation proof.

Now take the ACTUAL graph Gamma_g=F_1(Gamma_lambda) of PROOF 1-3. On the
left part h<=h_c, (E6) also implies d>b by a uniform gap. Hence theta0=0
there and theta_epsilon_cap tends uniformly to zero. For a sufficiently small
admitted epsilon_cap, the fixed-target sweep J^- of Gamma^- from identity to F_1 stays in the
paid A0 real collar and retains a positive kernel margin. Let S_side be its
complete rim sweep over partial Gamma^-, with the product orientation, so

 partial J^-=F_1(Gamma^-)-Gamma^- -S_side.

S_side lies in T for sufficiently small epsilon_cap, since h=h_c>0 and theta_epsilon_cap<h_c.
Define the ACTUAL new cap and closed compensation

 C_g=F_1(Gamma^+)+S_side,
 Xi=C_g-C_out,
 Gamma_g=Z_out+Xi+partial J^-.                            (E8)

All sources and roots on C_g come from the completed graph or this explicit
rim sweep. Its non-T portion is the precisely retained old-leaf patch
h<=theta_e; all other parts are paid T. Its lifted boundary equals that
of C_out, because both are minus partial Gamma^-. Therefore Xi is a
genuinely closed lifted cycle, with matching field labels on the boundary.
On a common strictly positive ambient target ball, (E8) gives

 I_sigma(Xi)=-U_sigma^G.                                  (E9)

The sign and nontrivial full-germ charge are now explicit. U_sigma^G is not
identically zero as an AMBIENT germ: through T and the connected physical
exterior that would contradict the coefficient-one plane plus its outgoing
(or sharp incoming) decaying scattered part. Its Q restriction is zero,
which does not eliminate this ambient Cauchy charge.

In TASK notation one may take Gamma_new=Z_out, Delta=-Xi and H=-J^-.
Then partial H=Gamma_new-Gamma_g-Delta and

 p_sigma-I_sigma(Gamma_new)+I_sigma(Delta)=U_sigma^G.       (E10)

Delta is an actual finite chain with all source values, roots and orientations,
not a difference defined by the desired identity. Equations (E8)-(E9)
calculate its period. The same construction applies to the outer wall using
the common sufficiently small h_c, and the completed graph shell gives the
actual two-wall relation. All complete Green terms remain.

## 4. First physical arrow after these payments

The local attachment of PROOF 6 is PAID by (E2). The full truncated two-bank
boundary is PAID by (E3)-(E5), with all components and beta/H charges retained.
Neither step supplies the required non-T carrying face at the useful target.
The original class has the actual representative Xi in (E8), carrying -U
as a full germ. Moving this representative, or the equivalent entire graph,
through the ORIGINAL gamma to B_dagger requires its full paid source cover
and target-window history. It cannot be replaced by Z_e or another pure-T
closed period, whose zero has just been computed with all compensation.

The live first arrow is therefore the full source-cover/finite-transport
problem for this non-T carrying class, with the unchanged compact-leaf
widths and the other complete old charts. It is not the now-resolved local
wall edge. No universal obstruction, new target novelty, or original-pair
contradiction is inferred. The review_001 bytes and theorem scope are
unchanged; this calculation is unreviewed follow-on work.

# Additional quantitative details for the compensated carrying object

These details supplement E1-E10 and the included full translated-graph proof.
They do not enlarge their conclusions or the original source atlas.

First, all chosen seam parameters are independent of the cap smoothing
epsilon. For either wall the real incidence circle at Y* is
h=2b/(1+z^2), s=2bz/(1+z^2), xi=0. Multiplication of P+mu by (1+z^2)^4
has leading coefficient P(A)+mu<0. Hence it is nonzero, and there are
finitely many original endpoints, with all multiplicities retained. The
point omitted by this rational chart is A and is not on either wall.
The supplied circular-section proof is used only to rule out a constant
q on a whole plane-section oval, which allows a regular small NEW seam.
No genericity of the original roots is assumed.

For C, let d_A=min_mu dist(A,Gamma_mu)>0, and use 0<h_c<d_A^2/(4b).
On the whole left shell W^-={Z in W:h<=h_c},
d(Z)^2=b^2+|Z-A|^2-2bh>=b^2+d_A^2-2bh_c>b^2+d_A^2/2.
Put g_d=sqrt(b^2+d_A^2/2)-b>0. There theta0=0 and
theta_epsilon<=epsilon^2/(4g_d), by rationalizing the softplus.
Thus choose the already admitted cap epsilon additionally small enough
that epsilon^2/(4g_d)<min(rho_lambda/4,h_c/4). This pays the entire left
sweep and its derivatives in the old physical collar, and pays its rim
in T. Throughout the fixed-target left sweep,
Re q(Y*,F_tau Z)=d(Z)^2-(b-tau theta_epsilon)^2
>=d_A^2/2, since 0<=tau theta_epsilon<b.
It pays both left wall sweeps AND the entire swept left shell. These
restrictions merely select the same permitted small cap parameter; they
do not alter r,alpha,beta,t,b,R_g,F,d1,A0,A1,015 or any old leaf width.

The non-T part of C_g has prior compact-leaf payment, not an assumed cap
field. Here h>=h_c>0. If h<=theta_epsilon, then h-theta0<=epsilon/2.
For a sequence epsilon tending to zero such sources can accumulate only
at the compact equality segment h=theta0, xi=s=0, h_lambda<=h<=h_0.
That entire segment has a fixed open leaf-chart neighborhood. Its compact
complement in the right shell has a positive minimum of h-theta0.
Consequently, for all sufficiently small admitted epsilon every such
source lies in that same fixed neighborhood. No transverse leaf radius
has been enlarged. All other right-face sources have h>theta_epsilon
and are in T. These labels agree with the full graph proof on their
actual open overlaps. This proves the stated non-T face attribution.

Give the real lower exterior region the ordinary volume orientation.
Its boundary is S_R^- -Gamma_mu^- +A_h. The sphere has its outward
orientation. Product orientation on the left sweep gives
partial J_mu^-=F_1(Gamma_mu^-)-Gamma_mu^- -S_side. As the boundaries of
Gamma_mu^+ and Gamma_mu^- are opposite, both C_g and C_out have boundary
-partial Gamma_mu^-. Their source field and root agree on that rim.
This verifies the closedness of Xi_mu on the COVER, not only in projection.
The displayed identity Gamma_g=Z_out+Xi_mu+partial J_mu^- is then an
identity of oriented parametrized chains. Its signs imply E9 and E10.

The two-wall relation also retains its actual compensation. Subtracting
the two wall identities and using partial F_1(W)=Gamma_g,0-Gamma_g,lambda
gives

 Z_out,0+Xi_0-Z_out,lambda-Xi_lambda
       =partial(F_1(W)-J_0^-+J_lambda^-).

All three-chains on the right have already paid source charts. Every
real-wall, graph-wall and left rim edge occurs with its induced sign;
there is no independent assignment of data to the inner cap.

For a common target ball, take the union of the finite compact chains
actually used in E1-E10, including K_e, all retractions, both graph shells,
left sweeps, both annuli, and the sphere. At Y* each listed face has its
explicit nonzero kernel root. Let k_* be the minimum of their positive
|q| bounds and M_*=max|Y*-v| over that finite union. Choose
0<rho_*<min(R_g/4,1,k_*/[16(M_*+1)]). Then
|q(Y,v)-q(Y*,v)|<=2M_*|Y-Y*|+|Y-Y*|^2<k_*/2.
The root at each lifted point extends by the unique square root near 1
of q(Y,v)/q(Y*,v), with identical roots on every identified boundary.
The finite compact source atlas has positive domain clearance; fields and
all needed derivatives are bounded on a smaller compact neighborhood.
All chains are piecewise smooth with finite mass (e,h and the inverse-chart
Jacobians have strictly positive fixed margins). Compact integration thus
defines holomorphic full ambient Helmholtz germs. Stokes applies at each
Y in the whole ball, since d_v eta=0 off q=0. The supplied physical
calibration pays the sphere period p; the supplied endpoint graph proof
pays p-U^G. This proves the identities as full germs, not only on Q.

If U_sigma^G were the identically zero ambient germ, its proved open
match to T would make U_sigma zero there by analytic uniqueness. T meets
the connected real exterior. The actual physical source formula extends
holomorphically near every real exterior point, so overlapping balls along
real exterior paths imply U_sigma=0 on that whole connected exterior.
The original outgoing expansion, or its sharp incoming reflection, is
U_sigma=p_sigma+O(1/|y|) on real rays. Since |p_sigma|=1 there, this is
impossible. Hence each I_sigma(Xi_mu)=-U_sigma^G is a nonzero ambient germ.
No pointwise nonzero claim on the Q-zero set is made.

Finally D is a transport of the effective graph, whose relation to the
cap/compensation presentation is exact. At the endpoint
Gamma_g-(Z_out-(-Xi_mu))=partial J_mu^-.
One may therefore either keep this known boundary relation while using
the graph, or explicitly return from the cap presentation to Gamma_g
using H=J_mu^- and new Delta=0. In the latter description the change
of Delta is accounted for by that displayed chain identity; it is not
discarded. Subsequent graph steps have their own actual swept boundaries
and Delta_j=0 as proved in 5B. All those steps are finite. The source
buffer proof gives only s_tr>0, not s_tr>=2R_g. Neither compactness at
each currently paid point nor a new root choice extends that range.

# Complete short translated effective-cycle history (working 5B)
A completely explicit local contour history pays the incidence (26) without
having to claim such a global theorem. Keep the whole endpoint graph F_1
and translate it by the actual target displacement:

 D(B)=Y(B)-Y*,
 V^tr_B(Z)=F_1(Z)+D(B),   Z in W.                          (29)

This is a continuation of the same graph/compact-leaf repair. It introduces
no new density, no new target path, and no independent source assumption.
Choose s0 in (0,2R_g] so that the original x branch is defined on
[b,b+s0], and let M=1+max_[b,b+s0]|Y'(B)|. Set

 s_tr=min(s0,mu_src/(4M))>0.

Then the ENTIRE image V^tr_B(W), including every off-axis face, stays within
mu_src/4 of the already paid endpoint graph for b<=B<=b+s_tr. It has the
same original field labels with positive margin. At every center there is
the EXACT cancellation

 q(Y(B),V^tr_B(Z))=q(Y*,F_1(Z)),                            (30)

so its initial root is retained exactly, including its value at these
centers. Take the same small positive ball radius as section 3, and a finite
mesh with target displacement on each mesh interval <rho/4. On adjacent
fixed-target overlaps, translation of the entire wall and shell has the
same k0/2 kernel margin as before. Its boundary is again (6)-(7), all sides
cancel on the cover, and accumulated Delta remains the actual zero chain.
The compact two-term integrals therefore give matching full Helmholtz germs
on the WHOLE balls. These centers lie on the original gamma, so their Q
overlaps propagate the original zero label from G, with the original x root.

Because s_tr is independent of sufficiently small e and (26) is O(e^2),
e can be chosen within the already allowed cap bound so that B_mu(e^2)
is below b+s_tr/2 for both walls. Thus (29) actually passes the frozen-graph
incidences with a complete source history and no omitted compensation.
This is a positive local repair of a concrete kernel event, not a no-go.

The useful-target question remains separate. Extending (29) to ALL of
[b,b+2R_g] requires its exact full source image to remain paid; the small
uniform-clearance argument does not establish that. Its exact coordinates
for the unchanged leaf tests are

 a_src=h+theta_e+zeta+B-2b+i(w-xi),
 b_src=h-theta_e+zeta-B+i(w+xi),  s_src=eta.                  (31)

In the active hard-threshold region, write D_b=B-zeta(B), delta=theta_e-theta0.
For h<b the possible non-T patch is exactly bounded by

 xi^2+eta^2<=2(b-h)(D_b+delta)+(D_b+delta)^2,                 (32)

provided b-h+D_b+delta>=0; otherwise that patch is empty. Thus the same
FULL transverse patch, rather than an axial contour alone, must be checked
against the original leaf radii, original base domains and the other old
charts. The explicit paid interval s_tr is not claimed to reach 2R_g, nor
to leave the complete old zero atlas. Its newly constructed field is not
used as a source for itself. The exact full-interval source-cover test
(31)-(32) is a concrete remaining continuation calculation.


# Complete dependency: results/c149/review_001/PROOF.md
SHA256: e227d46144db54e1dc97d6fa03ca81dd18d0f2fb0fb8b2189aea5a74ebb494ad
Consumed scope: Complete endpoint graph proof and all seven fully inline native dependency proofs: physical two-phase Green calibration, original support path, endpoint regularity, original compact-leaf widths and matches, fixed-t original root, and exact fixed-graph incidence. Reconstructed proof, not prior acceptance.

# Frozen review_001 proof, with complete consumed native dependencies

Only A–C in STATEMENT.md are submitted. This proof does not inherit an old
verdict. All historical texts appended below are supplied for reconstruction,
with their consumed clauses identified; unrelated claims in them are not
submitted as new C149 outcomes.

## 0. Actual field, orientation and physical two-phase calibration

Use the full signature in STATEMENT.md. Set l=nu cross t and use the oriented
Cartesian complex volume. The exact form is
eta_sigma=Phi_sigma i_(grad U_sigma)vol-U_sigma i_(grad Phi_sigma)vol,
Phi_sigma=exp(sigma i kappa R)/(4pi R), R^2=(Y-v)^2.
Away from R=0, the radial equation Phi''+2Phi'/R+kappa^2 Phi=0 and
(Delta+kappa^2)U_sigma=0 imply d_v eta_sigma=0. The same radial equation
in Y proves the target Helmholtz equation for compact source integrals.
All pairings are bilinear. Surface norms and kernel perturbation estimates
use the Hermitian norm. Root R and phase sigma are separate labels.

For real Y outside Gamma0 near X*, the included C143 source derivation,
using the included C048 fixed-obstacle outgoing foundation, gives
U_+=p_+-S_+q_D^+; reflection gives U_-=p_--S_-q_D^- with q_D^- conjugate
to the actual real q_D^+. This is the original sharp, not new illumination.
On the real fluid region between Gamma_D and either Gamma_mu, d eta=0;
there is no target pole because Y is outside Gamma0. Its oriented boundary
is Gamma_mu-Gamma_D. On Gamma_D the actual U_sigma=0, so the full form
integrates to S_sigma q_D^sigma. Consequently
I_sigma(Gamma_mu)=S_sigma q_D^sigma=p_sigma-U_sigma.
On Gamma_lambda the value term is generally nonzero and is retained.
On Gamma0 its zero trace follows from equality of far fields and Rellich
on the common exterior, and smoothness of U_D through this real wall.
No extension of a physical U_K into K is used. This proof uses only actual
U_D in the real shell, and its already proved holomorphic continuations.

The whole A0 source prescription follows directly from the same integral:
if the entire real closed disk centered at X, normal I, radius |I| avoids
Dbar, a real source in Dbar cannot have (X+iI-v)^2 on the nonpositive real
axis. Its principal distance root is fixed by the imaginary contraction
X+i tau I, whose smaller disks also avoid Dbar. The compact integral is
holomorphic on these open charts and equals the physical field. The full
support tube T is a subset by the elementary support inequality in 009.
The original Q approach, full endpoint seed and compact-leaf chart matches
are reconstructed from the complete 009, 011, 012 and 007 texts below.
The source-clearance gauges in section 1 refer to those fixed chart witnesses.

For the local postcontact calculation let m2=alpha^2 t2^2+beta^2 t3^2,
c4=t2^4+t3^4 and D_x=4(r+b)^3+2(r+b). The fixed terminal direction obeys
L=2b^2 C0, where L=alpha(1+2alpha^2)t2+beta(1+2beta^2)t3.
Differentiating x^4+x^2=S gives x'(b)=S'(b)/D_x. Since
Re S'(b)=2b(1+6m2)-4b^3 c4 and Im S'(b)=8b^2 C0,
k=1-Re x'(b)=H'(b)/D_x>0 and Im x'(b)=8b^2 C0/D_x.
Write zeta(B)=Re x(B)-r and w(B)=Im x(B). These definitions supply every
symbol used in the frozen incidence calculation. Its implicit-function
argument concerns the actual original root in a neighborhood of b.

## 1. The entire real shell and its threshold graph

Write W={Z real:-lambda<=P(Z)<=0}, with boundary Gamma0-Gamma_lambda, and
X*=A+b nu. Put h=(Z-A).nu, xi=(Z-A).t, eta=(Z-A).l, l=nu cross t.
The real levels are smooth compact strictly convex surfaces: Hessian P has
diagonal entries 12Z_j^2+2>0, and its only real critical point is the origin.
Both levels surround A, since P(A)<=-m<-lambda. No convexity of D is used.

The original endpoint polynomial is

 H(B)=P(A)+(4r^3+2r)B+6(r^2-m2)B^2+4rB^3+(1+c4)B^4,
 m2=alpha^2 t2^2+beta^2 t3^2, c4=t2^4+t3^4.

Here r^2>=m2, 1/2<=c4<=1, and -1<P(A)<0. Thus H(1)>0 and its
unique positive zero b satisfies b<1. Taking the real part of P(Y*)=0 gives

 P(X*)=b^2(1+6m2)-c4 b^4>0.                         (1)

Consequently X* is outside W and d_*=min_W |X*-Z|>0. The axial intersections
Z_mu=A+h_mu nu, mu=lambda,0, are defined by

 f(r+h_mu)=1-mu-f(alpha)-f(beta),
             0<h_lambda<h_0<b.                     (2)

For ALL Z in W put d=|X*-Z| and theta0=(b-d)_+. If theta0>0, then d<b,
h>0, and d>=|b-h| implies theta0<=h. Equality holds exactly on the axis
xi=eta=0, 0<h<b. On W this equality set is the whole compact segment
h_lambda<=h<=h_0. Thus the complete threshold source set

 K0={Z+i tau theta0(Z)t: Z in W, 0<=tau<=1}          (3)

is paid as follows. Its theta0=0 part consists of real exterior-D points.
Its tau theta0<h part lies in the original support tube T, hence in A0.
The remaining part is exactly A+h(nu+i t), h_lambda<=h<=h_0, on the
original positive-a null leaf. In null coordinates it is (a,b_N,s)=(2h,0,0).
The actual compact-leaf theorem supplies a neighborhood of this compact
segment, with its original widths and its proved T overlap. It is not an
axial value used as an ambient germ. Fix one actual finite compatible old
chart cover of (3), retaining those widths. Denote a strictly positive buffer
of a smaller compact neighborhood inside that cover by mu_src. Its existence
uses compactness and the full ambient leaf charts. Its numerical value is
not supplied by the input and is not invented here.

The labels in (3) match: T has the physical A0 label; every used leaf chart
has the proved T label; the real compact remainder has the physical label.
Choose their neighborhoods small enough that these are those matching
overlaps. The arbitrary choice of small subcharts does not shrink the old
atlas for novelty comparisons. In particular, this argument pays the FULL
off-axis source patch, rather than only (2).

Here is a formula for that source clearance in the ORIGINAL chart witnesses,
so mu_src need not be an unnamed existence constant. Use a finite collection
of the actual old leaf charts L_j covering the axial segment. Write their
open a-bases O_j, transverse centers epsilon_j and radii r'_j exactly as
in the old leaf proof. For a source v, define

 c_R(v)=(rho_lambda-dist(v,W))_+,
 c_T(v)=(Re v_n-sqrt((Im v_t)^2+(Im v_l)^2))_+/sqrt(2),
 c_j(v)=min(dist(a(v),C\O_j),
                 (r'_j-||(b_N(v)-epsilon_j,s(v))||)_+)/sqrt(2),
 c(v)=max(c_R(v),c_T(v),c_1(v),...,c_J(v)),
 mu_src=(1/8) min_{Z in W,0<=tau<=1} c(Z+i tau theta0(Z)t).   (24)

Distance to the complement of an open base is zero outside that base. The
norm of the null-coordinate map is at most sqrt(2), which explains its
clearance factor. The entire rho_lambda tube of W is in A0: the same
real gradient bound as for Gamma_lambda gives dist(W,Dbar)>=d_lambda,
and a complex perturbation of norm <rho_lambda moves every point of its
real characteristic disk by less than 2rho_lambda<d_lambda. Its real
center remains exterior. Thus c_R is a genuine physical-chart clearance.
The tube inequality has Lipschitz constant sqrt(2), giving c_T. The leaf
inequalities give c_j. At every point of (3) at least one displayed gauge
is positive, by the exhaustive cases above. Their maximum is continuous,
so the displayed finite compact minimum is strictly positive. Equivalently
one can extract finitely many balls of radius c(v)/4, use their half-radius
cover of K0, and take one quarter of the least radius. All values in (24)
are fixed original chart or source-geometry quantities. No new leaf radius
is selected to cover a postcontact patch. Every later source-clearance claim
in sections 2–3 may use this particular mu_src.

## 2. An explicit smoothing, source clearance, and kernel clearance

Choose 0<e=epsilon_cap<min(b,d_*,mu_src)/4 and set

 a_Z=b-d,
 theta(Z)=(a_Z+sqrt(a_Z^2+e^2))/2=theta0(Z)+delta(Z),
 F_tau(Z)=Z+i tau theta(Z)t,
 Y_tau=X*+i tau b t,  0<=tau<=1.                    (4)

The square root in (4) is a positive real scalar. It is unrelated to the
kernel root. We have 0<delta<=e/2 and 0<theta<b; the latter follows from
e^2<4bd. The full source homotopy stays within e/2 of (3), so every face,
side, and the entire transformed shell has actual known U_sigma and all its
derivatives, with source-domain buffer at least mu_src-e/2.

Let M_a=max_W|b-d| and

 delta_min=e^2/[2(sqrt(M_a^2+e^2)+M_a)],
 k0=min(d_*,b) delta_min>0.

For d<b, d^2-(b-theta)^2=delta(2d-delta)>=d_*delta_min.
For d>=b, the same difference=(d-b+theta)(d+b-theta)>=b delta_min.
Therefore on the WHOLE shell, not merely its axial points,

 Re q(Y_tau,F_tau(Z))
   =d^2-tau^2(b-theta)^2 >= k0.                    (5)

This is a sufficient root construction for (4), not a necessary condition
on TASK-admissible chains. Negative and complex q remain permissible for
other constructions. The root in (5) is continued from the positive real
root at tau=0. It is the right-half-plane square root throughout (4).
The phase sigma has not changed when specifying this root.

F_tau is an embedding because its real part is Z. Since |grad theta|<=1,
its differential has norm <=sqrt(2). Surface masses are at most twice the
original areas, and transformed shell volumes at most 2sqrt(2) times the
original volume. Swept walls have finite mass by smoothness on the compact
parameter domain. No normal square root or unknown density is introduced.

## 3. Actual sides, two walls, finite windows, and accumulated compensation

Orient every wall outward from its enclosed real sublevel body, and transport
that orientation with F_tau. Let C_mu,tau=F_tau(Gamma_mu). On each fixed
target window below, the lifted F_tau(W) has boundary C_0,tau-C_lambda,tau.
All fields and roots on this three-chain are the same as on its boundary.
Stokes for the full two-term eta therefore gives I(C_0,tau)=I(C_lambda,tau).

For a finite surface patch decomposition Gamma_mu=sum P_k, the swept patch
[tau_j,tau_{j+1}] x P_k has boundary

 F_{tau_{j+1}}P_k-F_{tau_j}P_k
                   - F_*([tau_j,tau_{j+1}] x partial P_k). (6)

Every last term in (6) occurs twice with opposite orientations on neighboring
patches. The actual source maps, U labels and lifted roots coincide on that
side. Thus these sides cancel on the cover, not merely in projection. There
is no discarded endpoint disk: the entire closed wall is moved at once.
This includes closed negative-cut components as well as all endpoint pairs;
the construction never enumerates only transverse endpoints.

Put Dmax=max_W d+b and choose

 0<rho<min(1,k0/[32(Dmax+1)]).

For fixed tau, changing the target by <=4rho changes q by at most
8Dmax rho+16rho^2<k0/2. Take N integer with b/N<rho/4 and tau_j=j/N.
Each target-independent source C_mu,tau_j serves the full ball
B_j=B_C3(Y_tau_j,rho). For Y in an adjacent overlap, the entire swept wall
between tau_j and tau_{j+1}, as well as the transformed shell when used,
has |q|>=k0/2, by comparison with Y_tau at each intermediate tau.
The roots on these balls are the actual continuation of (5); equivalently
use sqrt(q(Y,v)/q(Y_tau_j,v)) near 1, multiplying the already fixed root.

Set Gamma_j=C_lambda,tau_j and Delta_j=0 as actual chains. This zero is a
CONCLUSION of the complete boundary cancellation (6), not an uncomputed
counterterm or a resetting rule. With H_j the swept whole wall,

 Gamma_j-Delta_j-Gamma_{j-1}+Delta_{j-1}=partial H_j. (7)

The accumulated compensation is sum_j 0=0, and (7) accounts for every side.
The outer wall can replace the inner wall by the displayed shell three-chain
without changing (7) or its period. Both walls use U_D, including the inner
value term. Neither the vanishing outer Dirichlet trace nor a root sign is
used to delete a Green term.

On the real open entrance near X*, the given original physical calibration
is I(Gamma_lambda)=p_sigma-U_sigma. Compact integration with the positive
kernel margins gives holomorphic Helmholtz functions on every B_j,

 U_sigma,j=p_sigma-I_sigma(Gamma_j)+I_sigma(Delta_j). (8)

Stokes with (7) proves equality on the entire ambient open overlaps.
This establishes an actual finite source history from the real entrance to
Y*. Before tau=1 the target itself is in T. Hence (8) agrees there with
the old physical T field, by continuation from its real entrance. At tau=1
it agrees with U^G on a nonempty ambient open subset of G intersect T,
and then on the connected common neighborhood of Y*. The same argument
holds for both original phases. It is a full-field match, not just Q values.

The radial target path in (4) is a calibration path, not the required
postcontact same-Q path gamma. The terminal ball supplies the same-Q zero
label only by the actual match with G: on the connected Q component through
Y* in that ball, the holomorphic restriction vanishes. Q is smooth because
critical coordinates of P are 0 or +/-i/sqrt(2), whose f values are 0 or
-1/4 and cannot sum to 1. This endpoint mechanism does NOT prove that its
terminal ball or its Q component escapes the COMPLETE old zero atlas.


## 5A. Frozen endpoint graph: an actual off-axis kernel incidence

The coordinator's COMOVING_GRAPH_002 has been read and checked against
sections 1–3. Its suggested fixed-graph test is useful because it avoids
assuming that the updated source family (9) is already paid. Freeze
C_mu=F_1(Gamma_mu), so theta_e depends only on the original real Z. On the
ORIGINAL gamma, its exact kernel is

 q=(zeta-h)^2-w^2+xi^2+eta^2-(B-theta_e)^2
                       +2i[(zeta-h)w-xi(B-theta_e)].          (25)

An actual zero occurs on this fixed surface for sufficiently small e. This
is a mechanism-specific calculation, not an obstruction to moving sources.
Let h_mu(w) be the positive solution near h_mu of

 P(A+h_mu(w)nu+w t)=-mu,

which exists since partial_h P=4(r+h_mu)^3+2(r+h_mu)>0 at w=0. Put
Z_mu(B)=A+h_mu(w(B))nu+w(B)t. This is a REAL point of the entire actual
Gamma_mu, not a freely chosen density point. Define E=e^2 and

 F_mu(B,E)=B-zeta(B)+h_mu(w(B))-theta_sqrt(E)(Z_mu(B)).

Near (b,0), b-|X*-Z_mu(b)|=h_mu>0, so the softplus is real analytic in
(B,E), including E=0. Direct differentiation gives

 F_mu(b,0)=0,
 partial_B F_mu(b,0)=k=1-Re x'(b)>0,
 partial_E F_mu(b,0)=-1/(4h_mu).

The positive derivative proves a unique real local zero B_mu(E) and

 B_mu(E)=b+E/(4h_mu k)+O(E^2)>b.                 (26)

For a sufficiently small admitted e, this is inside (b,b+2R_g). At that
point xi=w, eta=0 and B-theta_e=zeta-h_mu(w), so BOTH the real and the
imaginary parts in (25) vanish exactly. Equivalently source b_N equals
target b_N, while their a coordinates differ. For C!=0, w'(b)=8b^2 C/D_x
is nonzero; hence this is an off-axis real source for small e>0.

Thus the frozen endpoint graph cannot supply a uniform nonzero-|q| margin
all the way to Y_dagger. Formula (26) constructs an incidence; it does not
claim to locate the first one among all off-axis sources. Define the actual
first incidence by the minimum of B over the compact full-wall zero set
up to this witnessed event. It exists and is >b, since (5) pays the start.
All earlier or simultaneous roots remain part of that set. Moving-source repairs are outside this frozen theorem scope. No root
sign reset is allowed at (26), and no C!=0 conclusion is assigned to C=0.


# Complete native dependency texts (read in full)

## Dependency 1: data/c149.refs/inherited_refs/C147_inherited/C146_review004_full_dependencies/C048_P.md
SHA256: 869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd
Consumed scope: Appendix F fixed-obstacle existence, smooth traces, outgoing expansion and Rellich only; the unrelated confocal theorem and external formula references are NOT used.

# Full carrying proof for the exact selected statement

# Appendix F: actual outgoing foundation (complete frozen text)

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.




# Complete independent argument for the confocal design

## 1. Geometry and the exact fixed-frequency operator

We use the symbols and fixed original k,d,c of the final statement. Write q=kc>0 and P(xi)=xi^2-1. The map

 X(xi,omega)=(c sqrt(P) omega_1,c sqrt(P) omega_2,c xi omega_3)

is a smooth diffeomorphism from (1,infinity) times S^2 onto R^3 minus the focal segment. Its inverse is the displayed distance formula in the statement. Indeed squaring the two focal distances gives the usual sums and differences 2c xi and 2c eta, and the defining ellipsoid identity gives |omega|=1. Conversely substitution recovers both distances. This also proves one-to-one coverage. All formulas are smooth off the focal segment: the distances to the two foci are smooth away from them, xi>1, and division by sqrt(P) is harmless. This product description includes BOTH physical axes through ordinary sphere charts; the longitude chart alone is not the definition at a pole.

Away from the poles, in (xi,eta,phi) with omega=(sqrt(1-eta^2)cos(phi),sqrt(1-eta^2)sin(phi),eta), direct differentiation of X gives the diagonal metric

 h_xi^2=c^2(xi^2-eta^2)/P,
 h_eta^2=c^2(xi^2-eta^2)/(1-eta^2),
 h_phi^2=c^2 P(1-eta^2),
 dx=c^3(xi^2-eta^2)d xi d eta d phi.

The orthogonal-coordinate divergence formula follows by the change of variables in integral grad u dot grad test. Multiplying (Delta+k^2)u by c^2(xi^2-eta^2) gives

 [partial_xi(P partial_xi)+Delta_(S^2)+(1/P)partial_phi^2+q^2 xi^2-q^2 eta^2]u=0.       (1)

Here the coefficient splitting is the EXACT identity

 (xi^2-eta^2)/(P(1-eta^2))=1/P+1/(1-eta^2).

The operator in (1) is smooth on each (1,infinity) times S^2: partial_phi is the smooth infinitesimal axial rotation field, including its zeros at the poles. Thus the calculation on the dense longitude chart extends across both axes by continuity for smooth functions, and distributionally by the product-coordinate change of variables. No singular axis boundary condition has been omitted.

## 2. Complete angular eigenbasis, including every azimuthal mode

On L2(S^2) define the nonnegative form

 b(Y,Z)=integral_(S^2)(grad Y dot grad conjugate(Z)+q^2 eta^2 Y conjugate(Z)), domain H1(S^2).

It defines A_q=-Delta_(S^2)+q^2 eta^2. Here are the compactness and spectral details needed below. The usual harmonic homogeneous polynomials restricted to the sphere give an orthonormal basis with eigenvalues l(l+1). Completeness follows because every polynomial restricts to a sum of spherical harmonics (successively subtract multiples of |x|^2 to remove its Laplacian), while polynomials are dense in continuous functions on the sphere and hence in L2. Polynomial density can be obtained by extending a continuous sphere function to a cube and using the multivariable Bernstein polynomial approximation. The squared L2 tail above angular order N of an H1-bounded set is at most [N(N+1)]^-1 times its gradient energy. Finite head compactness therefore proves H1(S^2)->L2(S^2) compact. The integration-by-parts identity for the harmonic polynomials extends by density to H1.

The form b+the L2 inner product is coercive and bounded on H1. Its Riesz solution operator from L2 to H1, followed by the compact inclusion into L2, is compact, positive, selfadjoint and injective with dense range. The compact selfadjoint spectral construction is obtained by successively maximizing its quadratic form on orthogonal complements; a remaining nonzero operator would have a positive maximum and another eigenvector, while compactness forces the eigenvalues to tend to zero. This yields a complete orthonormal eigenbasis of A_q, with real eigenvalues Lambda_j>=0, finite multiplicity and only finitely many Lambda_j below any fixed bound. Each eigenfunction is smooth. For this last assertion, in a smooth sphere chart the equation is uniformly elliptic with smooth coefficients. Tangential difference quotients of a localized weak equation give H2, and successive differentiated equations give H^(r+2) from H^r; finite charts and Sobolev embedding give smoothness. This is the same fixed-chart elliptic estimate mechanism proved for the actual physical fields in the appended foundation, with no varying geometry estimate.

A_q commutes with the unitary axial rotation group. Each of its finite-dimensional eigenspaces is therefore a unitary representation of the circle. A commuting family of unitary finite matrices has a simultaneous orthonormal diagonalization; each resulting continuous character of the circle is exp(i m phi) for an integer m. Consequently the basis can be chosen so that

 A_q Y_j=Lambda_j Y_j, partial_phi^2 Y_j=-m_j^2 Y_j, m_j in Z.                (2)

This includes both signs of m and every multiplicity. Completeness is in the WHOLE sphere space, not just in the zonal subspace. Individual Y_j and all their angular derivatives are bounded on the compact sphere, including its poles.

There is also a nonzero smooth REAL ZONAL eigenfunction Y_0. To obtain one without assuming a special-function expansion, restrict b to the nonzero closed zonal subspace. The same compact selfadjoint construction supplies a real eigenfunction there. The circle average of any test function is zonal, and both b and the L2 pairing against a zonal function equal their pairings against that average. The restricted weak eigen-equation therefore holds against all tests. The same elliptic regularity proves smoothness on the whole sphere. Its eigenvalue will be denoted Lambda_0; no positivity or simplicity of this angular eigenvalue is needed.

Normalization check against the retrieved primary formulas: DLMF 30.13.E9 and Dunster arXiv:1601.00699, equation(1.20), write their angular equation using lambda_D+q^2(1-eta^2). Our eigenvalue is Lambda=lambda_D+q^2, NOT lambda_D. All estimates below use our nonnegative Lambda. These references check the formulas; their special-function asymptotic theorems are not proof premises here.

## 3. Whole-shell energy eliminates the full high tail exactly

Suppose a smooth Helmholtz field U on a neighborhood of the closed shell a<=xi<=b has zero trace on xi=a,b. Smooth up-to-boundary traces from either side suffice. Pull it back by X and define its COMPLETE angular coefficients

 r_j(xi)=integral_(S^2) U(X(xi,omega)) conjugate(Y_j(omega)) d omega.

They are smooth in xi, including one-sided derivatives at the endpoints. Testing (1) against Y_j and using (2) yields

 (P r_j')'+[q^2 xi^2-Lambda_j-m_j^2/P]r_j=0,
 r_j(a)=r_j(b)=0.                                                       (3)

Integration of (3) times conjugate(r_j), with its exact zero endpoint values, gives

 integral_a^b P|r_j'|^2 + integral_a^b(Lambda_j+m_j^2/P)|r_j|^2
       =q^2 integral_a^b xi^2|r_j|^2 <=q^2 b^2 integral_a^b |r_j|^2.       (4)

Every coefficient with Lambda_j>q^2 b^2 is therefore identically zero. Since there are only finitely many remaining indices, completeness of the full angular basis gives the EXACT finite identity U=sum_j r_j Y_j on the shell. Equality first holds in L2 on each sphere; both sides are smooth, so it is pointwise and hence an identity on the open shell. There is no cutoff error, finite-data approximation, omitted azimuthal mode or inference from a small numerical residual.

## 4. The finite field continues on the ACTUAL exterior and decays

For each remaining index, equation(3) has smooth real coefficients and P>0 on (1,infinity). Initial data at any interior point continue uniquely over every compact subinterval of that interval; the first-order linear system estimate precludes finite-interval blowup. Thus r_j extends to all xi>1. The resulting finite V=sum r_j(xi)Y_j(omega) is a smooth Helmholtz field on the complement of the focal segment, by (1) and the smooth product coordinates. No continuation through the focal segment is asserted or needed.

For completeness ALL solutions of each fixed radial equation have the decay needed here, irrespective of incoming/outgoing phase. Put v=sqrt(P)r_j. Removing the first derivative gives

 v''+[q^2+W_j(xi)]v=0,
 W_j=(q^2-Lambda_j)/P+(1-m_j^2)/P^2.                                  (5)

For example, if B=2xi/P, then B'/2+B^2/4=-1/P^2, which verifies the last sign and the m term directly. W_j is real and integrable on every [xi_0,infinity), xi_0>1. For complex v the positive energy E=|v'|^2+q^2|v|^2 obeys

 |E'|=| -2 W_j Re(v conjugate(v')) | <= (|W_j|/q)E.

Integrating this scalar inequality gives a finite bound on E. Hence r_j=O(1/xi). Since only finitely many j remain and |x|^2=c^2(xi^2-1+eta^2), V=O(1/|x|) uniformly in physical direction at infinity. This proof is at the original fixed q, not a large-frequency approximation or an exchange of a mode cutoff with infinity.

Now take the ACTUAL U_a for D_a in statement(A), and suppose it has zero WHOLE trace on partial E_b. The free shell E_b minus closure(E_a) contains no C, so section3 applies; the actual zero trace at partial E_a and fixed boundary regularity are supplied by the physical Dirichlet problem. The focal segment is strictly inside E_a. Therefore V is defined on the entire connected G_a=R^3 minus closure(D_a). U_a-V solves Helmholtz there and is zero on the open shell. Unique continuation gives U_a=V throughout G_a. For clarity, the constant-coefficient continuation fact follows by lifting w(x) to exp(ks)w(x), which is harmonic in four real variables; harmonic mean-value derivative estimates imply local analyticity, and overlapping balls propagate zero on a connected domain.

The actual field also obeys U_a=p+s_a with s_a outgoing and s_a=O(1/|x|) uniformly at infinity, by the full outgoing foundation appended below. Since |p|=1, this contradicts V=O(1/|x|). C has not been deleted: it is still part of G_a's excluded boundary, and the continuation took place only in this actual connected exterior, never inside C or in an inaccessible cavity. No normal-derivative source was set equal to zero from a moment identity.

If D_a,D_b had equal full complex far fields, the difference of their scattered fields would be outgoing with zero far field in G_b. The Rellich expansion and connected-exterior continuation in the complete foundation make the fields equal in G_b. Since closure(C) is separated from E_b, U_a is smooth through partial E_b. U_b has zero whole exterior trace there, so equality implies U_a=0 on all of that surface. The preceding contradiction proves the far-field assertion. Smoothness also implies that its L2 residual cannot be zero. This proves(A), with the same coefficient-one p throughout.

## 5. An exact excited cavity with a WHOLE internal zero wall

Choose any a>1 and the real smooth zonal eigenfunction Y_0 from section2. Let R be the real solution on xi>1 of

 (P R')'+[q^2 xi^2-Lambda_0]R=0, R(a)=0, R'(a)=1.                       (6)

Its nontriviality is fixed by these exact initial data. Every zero in xi>1 is simple, because value and first derivative both zero would force the linear ODE solution to vanish identically. There are infinitely many zeros tending to infinity, as the following elementary oscillation argument shows. For v=sqrt(P)R, equation(5) has Q=q^2+W>=q^2/2 for all sufficiently large xi. Set q_0=q/sqrt(2). The vector (v,v'/q_0) is never zero, so it has a continuous lifted polar angle with v=rho sin(theta), v'=q_0 rho cos(theta). Differentiating these two identities and using v''=-Qv gives

 theta'=q_0 cos^2(theta)+(Q/q_0)sin^2(theta)>=q_0.

Thus theta crosses all sufficiently large multiples of pi, yielding infinitely many simple zeros. At a, R'(a)=1 gives a right interval with R positive and no zeros; zeros have no finite accumulation by uniqueness and continuity of R'. Accordingly the first zero b>a and the next h>b exist and satisfy 1<a<b<h exactly. No decimal root or precision assumption is needed.

The field v_0(X(xi,omega))=R(xi)Y_0(omega) is smooth and nonzero in the bounded connected cavity Omega=E_h minus closure(E_a), including the axes, and has zero whole traces at xi=a,b,h. It lies in H_0^1(Omega) and solves -Delta v_0=k^2 v_0. Therefore it is in the COMPLETE Dirichlet eigenspace E and in Z. The compactness/spectral argument for this bounded smooth domain is the usual form construction spelled out here: extend H_0^1 functions by zero into a containing cube; Fourier tail bounds make the inclusion in L2 compact, and the shifted gradient form is coercive. Its compact positive selfadjoint inverse has a complete eigenbasis with finite multiplicities, by the maximizing argument from section2. Hence the complete E and its trace kernel Z are well defined and finite dimensional even if other modes share k^2.

Since R changes sign across its simple zero b and Y_0 is a real nonzero function somewhere, v_0 changes sign on two open subsets of the connected cavity. A lowest Dirichlet eigenfunction has no such sign change. Here is the needed positivity argument, rather than an assumed spectral simplicity. A real Rayleigh minimizer may be replaced by its absolute value preserving the norm and energy. The nonnegative minimizer obeys -Delta w=lambda_1 w and is smooth; lambda_1>0 follows from the cube Poincare inequality. On any interior ball the Laplace Green representation expresses w as the nonnegative harmonic extension of its boundary values plus the positive Green potential of lambda_1 w. If w has an interior zero, both nonnegative terms there vanish, so w vanishes on that ball; unique continuation makes it zero everywhere, a contradiction. Thus |w| is strictly positive inside. Every real lowest eigenfunction has constant sign. The sign-changing v_0 therefore cannot have eigenvalue lambda_1. This proves the excited assertion in(B). It asserts neither a physical incident wave for v_0 nor excitation of this auxiliary cavity field by p.

## 6. Actual analytic apertured obstacles for this excited design

Let Delta=ell-h and g(xi)=(xi-h)(ell-xi). The inequality defining C_epsilon is supported strictly in h<xi<ell, where the focal segment is absent. On this region g(1-eta) is a real analytic physical function. At its positive level epsilon^2, g>=epsilon^2/2; thus the level is separated from both xi=h and xi=ell, so there are no boundary pieces on these end surfaces. Its only possible angular critical points are the poles eta=+1,-1. The north pole has value zero and is excluded. At the south pole the radial derivative is 2g'(xi), which vanishes only at xi=(h+ell)/2; its value is Delta^2/2, larger than epsilon^2 under the stated bound. At all other points the angular gradient is nonzero. Thus the positive level is regular everywhere, including both axes in physical coordinates. It is compact and its defining gradient does not vanish. The implicit function theorem proves a smooth real analytic two-sided hypersurface bounding the strictly positive side, hence a bounded one-sided analytic obstacle.

Its interior is connected: at fixed xi rotate toward eta=-1, increasing 1-eta and remaining in the strict superlevel. The allowed xi at eta=-1 are exactly the one interval 2g(xi)>epsilon^2, so the south-axis path connects these points. Its complement admits a free aperture around the north axis eta=1. More explicitly, a point with h<xi<ell outside closure(C_epsilon) can be moved at fixed xi toward eta=1, monotonically decreasing g(1-eta), and then moved along the north axis to arbitrarily large xi. A point outside E_a with xi<h can first move on its constant-xi ellipsoid toward the north axis, without encountering either E_a or C_epsilon, and then move outward there. Points with xi>ell are already in the obstacle-free outer region. Boundary-level cases are not exterior points; the same paths for every actual exterior point have strict margin from the obstacle. This proves connectedness of the open exterior of E_a union C_epsilon. The identical argument with b in place of a proves it for E_b union C_epsilon. Standard sphere charts cover the axis endpoints of these paths. No limiting disconnected region has been used as an original exterior.

The components are separated, and closure(E_b) lies strictly inside E_h. Both unions are therefore bounded one-sided analytic original obstacles. For xi<ell the coordinate norm identity gives |x|<c ell, proving fixed bounded support. Their volume difference is precisely E_b minus closure(E_a), since the same C_epsilon is disjoint from both. Its volume is positive: |E_t|=(4pi/3)c^3 t(t^2-1), strictly increasing for t>1. The complete actual scattering solutions for each positive epsilon exist and are outgoing by the appended foundation, with exactly the prescribed p. Apply(A) to this C_epsilon to obtain the strict positive residual and unequal full data at every positive aperture. This proves(C). No conclusion about epsilon->0 amplitudes, resonance detuning or a uniform residual lower bound is extracted from this argument.

## 7. Dependency, literature and reproduction boundary

All new spectral, geometric, oscillation, continuation and radial-decay arguments are supplied in sections1--6. The complete fixed-obstacle outgoing foundation F is included byte-exact before this argument. Only its actual existence/uniqueness, fixed-boundary regularity, O(1/r) outgoing behavior and full Rellich implication are used. Its parameter-analyticity clauses are unused. The alternative forward-reference to an amplitude identity is unnecessary: F includes its full Wronskian proof. No assertion is imported from a historical correct verdict or a missing parent.

Primary formula records: NIST Digital Library of Mathematical Functions, chapter30, sections30.13(i)--(v), equations30.13.E6,E9,E10 (https://dlmf.nist.gov/30.13); paper_id DLMF30.13, theorem_id not applicable, arXiv not applicable. The specific checked formulas are exactly the metric/Laplacian/separated equations displayed in sections1--2, with Lambda=lambda_D+q^2. T. M. Dunster, Asymptotics of Prolate Spheroidal Wave Functions, paper_id arXiv:1601.00699v3, equations(1.1),(1.20),(2.1), theorem_id not applicable, was downloaded and its local definitions and first-derivative-removal computation read. Its gamma->infinity, bounded-m asymptotic theorems are NOT used for our fixed-q/all-m argument. Equation(2.1), after the eigenvalue shift, matches(5). Our integrable-potential energy proof establishes the needed statement for ALL radial solutions independently, without its Floquet/Bessel-series or other uninspected parent results.

Reproduction is analytic: check the coordinate differentiation and eigenvalue shift; reconstruct the compact angular spectral basis; integrate every radial equation with BOTH exact wall values; apply the finite radial energy estimate on the actual connected exterior; construct the consecutive zeros by the displayed Prüfer equation; and check the explicit positive-level gradient and exterior paths. There is no numerical certificate, chosen finite cutoff, claimed interval computation or package dependency. build.py materializes the exact statement/proof/request using UTF-8 write_bytes and copies only F from the frozen source. Checksums locate the artifacts but are not mathematical premises.

First unsupported extension: nonconfocal whole-wall conditions do not give the separate endpoint equations r_j(b)=0 for a single common b. Thus(4), and the finite angular conclusion, cannot simply be applied to arbitrary original pairs. A nonzero element of the constructed Z is an auxiliary cavity eigenfield, not an ACTUAL forced-plane amplitude. The actual endpoint has been excluded for this confocal design only. No terminal original success follows.


# Main selected theorem

## statement

# Exact selected statement: a nonround excited nodal design and its original-plane endpoint exclusion

Fix the ORIGINAL k>0, d in S^2 and p(x)=exp(ik x dot d) with coefficient one. Choose an orthonormal coordinate frame with third axis d and a number c>0; this is a coordinate convention, not a change of k or of the incident wave. For t>1 let

 E_t={ (x_1^2+x_2^2)/(c^2(t^2-1))+x_3^2/(c^2 t^2)<1 }.

These are nonround confocal prolate ellipsoids. On the complement of the focal segment [-cd,cd] set

 xi=(|x-cd|+|x+cd|)/(2c), eta=x_3/(c xi),
 omega=(x_1/(c sqrt(xi^2-1)),x_2/(c sqrt(xi^2-1)),eta) in S^2.

(A) For any 1<a<b and any bounded open one-sided C-infinity common obstacle C (empty is permitted) with closure(C) disjoint from closure(E_b), assume D_a=E_a union C and D_b=E_b union C have connected exteriors. Their ACTUAL outgoing sound-soft scattering solutions for the SAME p have different complete complex far fields. More precisely, the total field U_a for D_a cannot vanish on the WHOLE surface partial E_b, and integral_(partial E_b)|U_a|^2 dS>0. C may have arbitrary allowed components and geometry. No uniform lower bound over C is asserted.

(B) There exist exact 1<a<b<h, at this SAME fixed k,c, for which the complete Dirichlet k^2 eigenspace E of the connected cavity Omega=E_h minus closure(E_a) has

 Z={v in E: v=0 on the WHOLE partial E_b} nonzero.

In fact a may be any number >1. The numbers b,h can be defined as the first two successive zeros after a of a specific real separated radial solution, with simple zeros proved below. An explicit nonzero v in Z changes sign in Omega, so k^2 is an excited, not the lowest, cavity eigenvalue. The finite-dimensional space E here is the FULL cavity eigenspace, not a selected-mode replacement; exhibiting one member proves Z nonzero without assuming the other modes absent.

(C) For the a,b,h from (B), fix ell>h, put Delta=ell-h, and for 0<epsilon<Delta/4 define the ACTUAL common obstacle

 C_epsilon={h<xi<ell, (xi-h)(ell-xi)(1-eta)>epsilon^2}.

It is bounded, one-sided real analytic, has smooth whole boundary and is separated from closure(E_b). Both E_a union C_epsilon and E_b union C_epsilon are original admissible obstacles, with connected exteriors, lying in the fixed ball of radius c ell. Their volume difference is the fixed positive volume of E_b minus closure(E_a). For EVERY such positive epsilon their actual original-plane whole-target residual is positive and their full far fields are unequal, by (A). Thus the explicit excited nodal kernel in the corresponding CLOSED cavity does not provide an attained original-plane endpoint for these positive-aperture designs.

Scope: this is an exact physical nonattainment test of a specified nonround excited-nodal design. It does not classify its actual resonant limit, prove a positive uniform residual lower bound, construct a second zero wall, exclude nonconfocal designs, prove full original uniqueness, or produce an original counterpair. No general physical implication is inferred from an auxiliary eigenfield alone.

## proof

Part(A) is established in sections1--4, part(B) in section5 and part(C) in section6, using the complete included foundation F. Section7 records exact dependencies and limitations. No other assertion is included.


## Dependency 2: data/c149.refs/inherited_refs/C147_inherited/C146_review004_full_dependencies/C143_PROOF_PACKET_002.md
SHA256: fef49650571b0e462a53905991f0f433543d6f8089882503c7ce9dfdf0fff6f8
Consumed scope: Section 1 complete original two-layer reduction, sharp convention and actual-field identity; other exclusions and tail bounds are NOT used.

# Actual competitor sources: original-branch exclusion and first contact

Author proof for STATEMENT_PACKET_002.md. No independent acceptance.
All pairings below are bilinear; complex dots are bilinear and ||.|| is
Hermitian. Norms of actual real data are not complex continuation inputs.

## 1. Fixed physical foundation and both sources

The sole imported local physical theorem is local-C048, Appendix F section
2, in data/c143.refs/C048_P.md, lines 1-46, read in full. Its used statement:
for a fixed smooth bounded obstacle with connected exterior and fixed real
kappa>0, the outgoing exterior Dirichlet problem has a unique solution for
each H^(1/2) boundary datum, bounded in H1 on a fixed enclosing annulus,
with bounded H^(-1/2) normal trace. Smooth data have smooth traces; the
actual differentiated far-field expansion and the Rellich implication hold.
No interior nonresonance or uniform inverse over changing obstacles is
required. The complete fixed source and exact binding are in the dependency
packet. Its proof uses the entire outgoing spherical DtN and positive
imaginary flux in every mode, not a frequency exclusion.

Normalize the physical field by

    y=O^T(x-c)/a, kappa=ka, delta=O^T d,
    u_D(y)=exp(-ik d.c)U_D(c+aOy), p(y)=exp(i kappa delta.y).

Let Gamma_D=partial D in these coordinates, nu point into its own connected
exterior G_D, gamma=partial_nu u_D, s=u_D-p and t=gamma-partial_nu p.
For real exterior points define Phi_+=exp(i kappa r)/(4pi r),
S_+g=<g,Phi_+> and D_+f=integral f partial_nu_v Phi_+. The convention is
(Delta+kappa^2)Phi_+=-delta. Exterior Green identity with the actual outgoing
asymptotics gives the COMPLETE formula

    s=D_+(-p)-S_+t=-D_+p-S_+gamma+S_+(partial_nu p).       (1.1)

The entire plane solves Helmholtz on all of D, whatever its shape. Bounded
domain Green identity therefore gives

    D_+p-S_+(partial_nu p)=0 outside closure(D),
    D_+p-S_+(partial_nu p)=-p inside D.                  (1.2)

The exterior line alone yields

    u_D=p-S_+gamma on G_D.                              (1.3)

It is an identity of physical exterior germs. Its piecewise interior
evaluation is not used as continuation. On any continuation chain common
to the two full source terms, (1.2)'s exterior zero identity continues as
zero. Thus using (1.3) on such a chain retains the compensation in (1.1).

Define the FULL reflected initial germ u_D^sharp(y)=conjugate(u_D(conjugate y))
near a real exterior point. Since sources are real and the initial distance
is positive,

    u_D^sharp=p^- - S_- bar(gamma),  p^-=exp(-i kappa delta.y),
    Phi_-=exp(-i kappa r)/(4pi r).                       (1.4)

This is a reflection of the actual germ, not a second illumination. The
incoming bounded-plane identity has the same signs as (1.2).

For the fixed D let N_D=||gamma||H^(-1/2)(Gamma_D). With compatible surface
Sobolev norms, the actual outgoing DtN gives

    N_D<=sqrt(area(Gamma_D))[kappa+C_nu,D sqrt(1+kappa^2)]. (1.5)

Here C_nu,D is paid by the fixed positive real problem in C048: an annular
form bound C_b, fixed collar lift C_E and its inverse bound 1/beta give
C_nu,D<=C_b C_E^2(1+C_b/beta). These are fixed real-problem inputs. The
existence of a finite bound, not a numerical value or uniform class bound,
is all that the contradiction uses. Radii below are paid separately by
explicit source geometry.

## 2. Two actual wall parameters and the escape germ

The real quartic has Hessian diag(2+12y_i^2)>0. Each ray crosses it once,
rho<=|y|<1 on its boundary, and rho^2+rho^4=1. In particular rho>3/4.
For the central theorem closure(D) is strictly inside K, hence G_K is a
connected subset of G_D. Equal far fields and Rellich identify the actual
fields on G_K. Since u_D is defined in a full real neighborhood of Gamma_K,
its trace is zero on that entire wall. For the broader theorem the stipulated
visible collar gives precisely the same conclusion on V, with no assertion
in a hidden common-fluid component.

Constant-coefficient interior Helmholtz solutions are real analytic: the
function exp(kappa t)u(y) is harmonic in one extra real variable, and the
harmonic mean-value derivative estimates yield factorial derivative bounds.
Thus u_D has a full holomorphic germ near the real fluid point b. This is
INTERIOR regularity of D's actual field. No analytic boundary regularity of
D or of the reference's normal quotient is being used.

First take Q=I, b=rho e1. Since P_1(b)>0, the implicit theorem writes the
complex quartic as y1=g(s,t) for independent complex s=y2,t=y3 near zero.
Both u_D(g(s,t),s,t) and u_D^sharp(g(s,t),s,t) vanish for all small real s,t.
The one-variable identity theorem in s, and then in t, gives vanishing on
the FULL two-variable complex wall germ. A scalar curve identity alone
would not justify this step.

For

    f(z)=(1-z^2-z^4)/(2z^4), Lambda^4=f(z),
    Y(z)=z(1,Lambda(z),i Lambda(z)),                     (2.1)

direct substitution gives P(Y)=0 and Y.Y=z^2. At (z,lambda)=(rho,0), the
equation z^2+z^4(1+2lambda^4)=1 has nonzero z derivative. Hence it gives
z=zeta(lambda); the resulting curve lies in the full wall germ. This pays
the attachment at the apparent fourth-root endpoint.

The only zeros of f are +/-rho and +/-i eta, eta^2=(1+sqrt(5))/2; its only
pole is zero. A logarithm on Re z>rho defines Lambda there, chosen on the
positive ray as Lambda=exp(i pi/4)L, L=(-f)^(1/4)>0. It attaches to the
preceding wall germ. On this ray

    L^4=1/2+1/(2z^2)-1/(2z^4)<=5/8,
    omega=Y/z,
    ||omega||^2=1+2L^2<(13/8)^2,
    ||Re omega||^2=1+L^2<(27/20)^2.                     (2.2)

The maximum 5/8 follows by differentiation, at z=sqrt(2). The last two
strict rational bounds follow by squaring positive quantities. Also
Y=R+iI has R.I=0, R=z(1,L/sqrt(2),-L/sqrt(2)) and
I=z(0,L/sqrt(2),L/sqrt(2)). A signed coordinate permutation preserves all
these norms, P, and the argument with b=Q rho e1. The original incident
phase is retained; no restriction on delta is used.

## 3. Central competitors: a full principal-root tube

Assume closure(D) is contained in B_(3/10)(0). Put r0=3/10. Every real source
v in Gamma_D satisfies |v|<=r0. For the target center Y(z), |R|>=z>rho>r0.
Minimizing |v-R|^2 over the closed real source ball gives exactly

    Re q_v(Y)=z^2-2R.v+|v|^2
       >=z^2-2r0|R|+r0^2,
    q_v(y)=(y-v).(y-v).                               (3.1)

This is not an invalid replacement of |v|^2 by r0^2; it is the minimum of
the WHOLE quadratic over the ball, attained in the direction of R.
Write t=r0/z<2/5. By (2.2),

    Re q_v(Y)/z^2>=1-(27/10)t+t^2>=2/25.              (3.2)

The quadratic decreases on [0,2/5]. For every full complex displacement
||h||<z/100,

    |q_v(Y+h)-q_v(Y)|
       <=2||Y-v||||h||+||h||^2
       <[2(13/8+2/5)/100+1/10000]z^2
       =(203/5000)z^2.

It follows that, on every THREE-dimensional complex ball B(Y(z),z/100),

    Re q_v> (197/5000)z^2,
    m z<|sqrt(q_v)|<M z,
    m=sqrt(197/5000), M=407/200.                       (3.3)

The upper bound uses ||Y+h-v||<(13/8+1/100+2/5)z=M z.
The principal square root is holomorphic for Re q>0, jointly smooth in the
actual real source, and compatible on ALL overlaps. In this particular
tube it is a single-valued function on the geometric union, because one
global principal-root choice is available. This is a proved additional
feature of (3.3), not the convention for an arbitrary chain or packet 001's
nontrivial loop. The conjugate tube obeys the same bound. The union contains
b for centers sufficiently near rho and the root there is the positive
physical distance for every source.

For clarity, the tube has an actual transverse norm bound as well. On a
compact segment rho<z<=Z, set r_*=m rho, R_*=M Z and

    C0=exp(kappa R_*)/(4pi r_*),
    C1=C0(kappa+1/r_*)R_*/r_*.

Then |Phi_+/-|<=C0 and ||grad_v Phi_+/-||<=C1. The source H^(1/2) norm is
at most sqrt(area(Gamma_D))sqrt(C0^2+C1^2). By (1.5) this pays the norm of
the actual source integral, and

    |u_D|, |u_D^sharp|
      <=exp(327 kappa Z/200)+N_D sqrt(area(Gamma_D))sqrt(C0^2+C1^2). (3.4)

The plane bound uses ||Im(Y+h)||<327z/200. At each center, a polydisk of
radius z/(200sqrt(3)) lies in its ball, so Cauchy bounds give all transverse
derivatives, with factor alpha!(200sqrt(3)/z)^|alpha|. Uniform source C1
bounds justify holomorphy and differentiation under the actual dual pairing.
No continuation of a density, no analytic source cutoff, and no uniform
inverse over D are postulated.

Equations (1.3)-(1.4) now define the continuation of the INITIAL physical
germs on the tube. Their restrictions to Y vanish near the start by section
2. Holomorphic identity on overlapping neighborhoods of each real z>rho
propagates both zero identities along the entire positive ray. An all-Q
angular product domain is neither defined nor used.

## 4. The paid tail and the central contradiction

Here and for the broader theorem choose R_D=max(1,sup_(Gamma_D)|v|).
For z>48R_D and ||omega||<=2, omega.omega=1, put

    h0^2=1-2omega.v/z+|v|^2/z^2,  h0 near 1,
    psi=z(h0-1)=(-2omega.v+|v|^2/z)/(h0+1).

Then |h0^2-1|<=193/2304, |h0|>1/2, |h0+1|>=1 and |psi|<5R_D.
For each sign,

    z exp(-/+i kappa z)Phi_+/-=exp(+/-i kappa psi)/(4pi h0).

The source derivatives satisfy ||grad_v psi||<5 and ||grad_v h0||<5/z.
Thus the normalized kernels have C1 source bounds

    C_tail=exp(5kappa R_D)/(2pi),
    ||grad_v K_+/-||<=C_tail(5kappa+1).

With

    B_D=N_D sqrt(area(Gamma_D)) C_tail sqrt(1+(5kappa+1)^2),

we obtain

    |S_+/-gamma(z omega)|, |S_+/-bar(gamma)(z omega)|<=B_D/z. (4.1)

The equal norm of gamma and its conjugate is used; z is real, so the
removed phases have modulus one. These are complete source integrals.
For the central tube its principal root equals z h0 on the tail, since
both are the principal root with positive real part. The two zero equations
are consequently p=S_+gamma and p^-=S_-bar(gamma). Multiplication yields

    1=|p(Y)p^-(Y)|<=B_D^2/z^2,

impossible for z>max(48R_D,B_D). This proves T_central_Q1 at every positive
kappa, including every interior resonance. Scaling back gives exactly the
physical ball stated in the theorem and the original coefficient-one plane.

## 5. Absence of source incidence would suffice for a visible competitor

Now drop the central-ball hypothesis. Retain the visible real patch at b,
and suppose for contradiction that q_v(QY(z))!=0 for every z>rho and every
actual source v in Gamma_D. At z=rho the positive real distances are also
nonzero, since b lies in the open fluid G_D. Compactness and continuity give
a positive initial gap and a physical holomorphic source germ at b.

For any compact parameter interval I contained in (rho,infinity), define
the CONCRETE geometric quantities

    eta_I=min_(z in I,v in Gamma_D)|q_v(QY(z))|>0,
    M_I=max_(z in I,v in Gamma_D)||QY(z)-v||,
    r_I=min(1,eta_I/[4(M_I+1)]).

On each ball of radius r_I about this segment, variation of q is bounded
by (2M_I+1)r_I<=eta_I/2. Thus |q|>=eta_I/2 and |sqrt(q)|>=sqrt(eta_I/2).
A finite chain of overlapping such balls transports the initially positive
root, smoothly in v, and both full field germs. Local square roots on each
ball exist because it is simply connected and q has no zero. Their signs
on overlaps are fixed by the preceding germ and vary continuously in v.
The initial global source root trivializes this choice along the interval.

These are explicit conditional geometric radii, not hidden analytic norms.
Putting r_*=sqrt(eta_I/2), R_*=M_I+1 in the kernel bounds of section 3,
and using (1.5), gives a finite actual full-germ norm on every compact
segment. The statement is about compatible germs along the path. If a
projected ball is revisited, its continued germ need not equal its earlier
germ. No geometric-union single-valuedness is inferred.

The two-variable initial zero identities from section 2 therefore propagate
along this chain. On the large positive tail compare the transported root
r(z,v) with the standard root z h0 of section 4. The quotient is in {+1,-1}
and is continuous in (z,v). Because the CB wall Gamma_D is connected and
the tail interval is connected, it is one constant sigma. It follows that

    u_D^path=p-sigma S_sigma gamma,
    (u_D^sharp)^path=p^- -sigma S_(-sigma)bar(gamma).    (5.1)

This accounts for the denominator sign as well as the exponential sign.
For sigma=-1 the outgoing kernel returns as -Phi_-, exactly as in packet
001; it is not an outgoing physical germ on the tail, but (4.1) bounds it.
Both expressions in (5.1) are zero. Their product and (4.1) again imply
1<=B_D^2/z^2. This is a contradiction for either sigma. Thus a finite real
source incidence is NECESSARY under the stated visibility hypothesis.

The proof does not identify incidence with a singularity. It proves that
a hypothetical absence of all incidence would be strong enough to force
an impossible original-branch zero continuation with its actual sources.

## 6. The first contact is a real-cycle tangency

There is a source-free interval immediately after rho, since b is a real
fluid point at positive distance from Gamma_D. There are no incidences
for z>48R_D by the estimate for h0 in section 4. The nonempty incidence
parameter set is closed in the remaining compact interval, so its minimum
z_*>rho is attained at a source v_*.

Write QY(z_*)=R+iI. Then I!=0, R.I=0 and incidence says

    |v_*-R|^2=|I|^2, (v_*-R).I=0.                    (6.1)

Use a smooth real chart on Gamma_D and define F=(Re q,Im q). If its source
derivative were invertible at (z_*,v_*), the real implicit function theorem
would give a source zero for nearby z BOTH before and after z_*, contradicting
minimality. Thus its rank is less than two. Rank zero is impossible: the
two ambient source gradients 2(v_*-R) and -2I are nonzero orthogonal vectors
and cannot both be normal to the same real two-dimensional tangent plane.
The rank is exactly one. A nonzero real linear combination of v_*-R and I
is normal to the source wall. Equivalently,

    nu_D(v_*).[(v_*-R) cross I]=0.                    (6.2)

This is only real-cycle tangency. The complex-linear differential of q on
the complexified REAL tangent plane is nonzero: otherwise both real and
imaginary parts of Y-v would be parallel to the same real normal, contrary
to (6.1). This linear-algebra statement makes no claim that smooth D has
been holomorphically complexified. It certainly does not identify chi(Y)
with a source characteristic condition.

For Q=I the incidence equations reduce explicitly to

    v2+v3=0, v=(x,t,-t),
    (x-z)^2+2(t-zL/sqrt(2))^2=z^2 L^2.

There is no quartic equation on v here: these are the ACTUAL competitor's
sources, which lie on Gamma_D. Imposing P(v)=0 would change the object.

## 7. Hostile tests, dependency boundary and first open arrow

The central result does not assume D contains the origin. The quadratic
minimum in (3.1) uses the whole real ball, so cavities of that source set,
arbitrary smooth shape, and all directions delta are covered. The field
is continued using D's actual density and full plane-source compensation.
Analyticity at the starting wall is interior analyticity of u_D, fully
paid by b in G_D; it is not an analytic-boundary theorem for u_K or D.

The contact necessity is not, by itself, the missing specifically sound-soft
argument. A compact representation surface with BOTH actual trace terms
also has a bounded-angle O(1/z) tail whenever a full nonincident source
chain is paid. A hypothetical absence theorem for every smaller interior
representation surface would therefore contradict the analytic-collar
hostile test once its regularity premise is paid. We assert no such absence
theorem. The actual zero trace on D justifies (1.3), but the remaining
source-period problem must use more than this geometric contact necessity.

For an arbitrary equal-data pair the required visible patch may fail.
In particular the theorem cannot be applied to D=K: b is then on the actual
source wall, not in G_D, and diagonal incidence is present at the start.
For closure(D) contained in K, visibility is paid, but source incidences
can occur. No deformation within an arbitrarily small collar is asserted
to remove them. Rank-one first contact is not a nondegenerate fold theorem,
and no actual branch singularity follows from it. Additional period data
or cancellation may matter.

Only C048 Appendix F is imported as a physical theorem. The coordinator's
central note supplied the proposed estimate, which sections 2-4 derive and
check independently. The source-incidence and primary-source-screen notes
are diagnostic context, not imported analytic-continuation theorems. All
new carrying reasoning is displayed here; no unarchived regularity source,
Fredholm determinant expansion, geometry scan or symbolic computation is
required. No global literature novelty is asserted.

The first open arrow for arbitrary CB is now concrete: continue or otherwise
control the ACTUAL physical germ through its required real-source incidences
while also paying visibility when the reference wall is hidden. Neither
step is supplied here. T_Q1 and general CB remain UNRESOLVED.

# theorem T_central_Q1 and T_visible_source_contact

## statement

The two intermediate statements are exactly STATEMENT_PACKET_002.md.
They restrict the scope of these results explicitly and do not alter T_Q1.

## proof

Sections 1-4 prove the central exclusion. Sections 1-2 and 4-6 prove the
necessary source contact and its first-contact condition. Section 7 records
the limitations. Independent review is a coordinator-owned later gate.


## Dependency 3: data/c149.refs/inherited_refs/C147_inherited/C146_review004_full_dependencies/DERIVATION_009_ACTUAL_SUPPORT_Q_APPROACH.md
SHA256: 439d7e9cb8e694f2f6f67971fe498f1fd3c217aa9e5342560435f01810460a26
Consumed scope: Full original support selection, Q approach, endpoint geometry and principal physical labels.

# An actual Q approach to a single global support contact

AUTHOR_RESEARCH. This is a new actual open Q path, with a specified
physical field and root lift. Its contact endpoint is NOT yet a paid full
germ. It is not an exclusion of an original pair and does not inherit
review_001. No extra condition on D is imposed.

## Statement and hypotheses

Keep the fixed P, K, kappa, original unit plane and hypothetical equal-data
pair of the TASK. Let r=max{|v_j|: v in closure(D), j=1,2,3}. Then r>0.
Choose an attaining point A and a signed coordinate permutation so that

    A=(r,alpha,beta),     r>=alpha>=beta>=0,
    closure(D) subset {v_1<=r}.

This coordinate change preserves P exactly. The incident direction and
both full phases are transformed covariantly; they are not replaced.
Smoothness gives nu_D(A)=e1. Other points can attain v_1=r; no uniqueness
of the support point, strict convexity, or curvature condition is assumed.

There is an explicit continuous path Y in Q, starting at a real point of
Gamma_K, with the following properties up to a finite endpoint:

    Y=(x,alpha+i B t2,beta+i B t3),
    t2^2+t3^2=1, B>=0, x>r+B.

At the endpoint x=r+B, B>0. Throughout the open path all actual real
sources have their physical principal roots and full U+ and U- germs.
Both continued fields vanish on the local Q germ. At the endpoint the
only real source incidence, even for the whole material closure, is A.
The endpoint quartic is noncharacteristic and its restriction to the
support null leaf has nonzero derivative with positive real part.

The endpoint field germ itself is not included in this statement.

## 1. A source gap for the full supporting tube

In real orthonormal coordinates based at any global support point, write
z_n=nu.(Y-A), z_t for the two tangential coordinates. The open convex set

    T_A={Re z_n > |Im z_t|}

has no restrictions on Im z_n or Re z_t. For any real source v in the
supporting halfspace, set d=Re Y-v and I=Im Y. Then
d_n>=Re z_n>|I_t|. If q_v=(Y-v)^2 were nonpositive real, we would have
d.I=0 and |d|<=|I|. Orthogonality gives

    d_n^2 <= |d|^2 |I_t|^2/|I|^2 <= |I_t|^2,

when I!=0, a contradiction. For I=0, q_v=|d|^2>0 directly.
This inequality is also valid when I_t=0: orthogonality then forces
d_n=0 if I_n!=0. Thus q_v avoids the entire nonpositive real axis.
On every compact subset of T_A the compact actual source wall has a
uniform positive distance from that cut. The principal square root is
therefore holomorphic, with its real positive normalization unchanged.

The original full Green representation, or its already justified exterior
reduction U_sigma=p_sigma-S_sigma q_D^sigma, consequently defines the
actual holomorphic physical fields throughout T_A. This follows by
imaginary contraction to real fluid points and differentiation under the
compact source integral. It includes all source components and densities.
The same argument applies to the full two-layer representation if it is
retained. No replacement of the actual source field is made.

## 2. Explicit imaginary curve

If beta=0, take t=(0,1) in the (2,3) plane and let B increase from0 to
infinity. If alpha=beta>0, take t=(1,-1)/sqrt(2) and again increase B.
In both cases Im P(x,alpha+i B t2,beta+i B t3)=0 identically for real x.

For alpha>beta>0 define

    L(t)=alpha(1+2alpha^2)t2+beta(1+2beta^2)t3,
    C(t)=alpha t2^3+beta t3^3,
    theta0=-atan[alpha(1+2alpha^2)/(beta(1+2beta^2))],
    thetaInf=-atan[(alpha/beta)^(1/3)].

Then -pi/2<theta0<thetaInf<0. Let theta decrease continuously from
theta0 towards thetaInf-pi, set t=(cos theta,sin theta), and put

    B(theta)^2=L(t)/(2 C(t)),   B(theta)>=0.             (1)

On this open angular interval L and C are both negative. Indeed each
has exactly one zero modulo pi: the displayed theta0 and thetaInf,
respectively. Their signs immediately below theta0 are negative.
At theta0, L=0 and C<0; at thetaInf-pi, C tends to0 from below and
L has a negative nonzero limit. Thus B is continuous, starts at0, and
tends to infinity. Monotonicity of B is neither claimed nor needed.
The full exact imaginary part is

    Im P(x,alpha+i B t2,beta+i B t3)
      =2 B [L(t)-2 B^2 C(t)]=0.                        (2)

All three cases give a specified continuous unbounded imaginary curve.
The special cases are essential, not limits with divided zero coefficients.

## 3. The first support contact on Q

At the prospective support boundary x=r+B define

    H(B,t)=Re P(r+B,alpha+i B t2,beta+i B t3)
      =P(A)+(4r^3+2r)B
       +6[r^2-alpha^2 t2^2-beta^2 t3^2]B^2
       +4r B^3+(1+t2^4+t3^4)B^4.                     (3)

Here P(A)<0, r>0, and every coefficient after the constant is
nonnegative, with the linear coefficient strictly positive. Along the
continuous curve of section2, H begins negative and is positive for
large B. Stop at its first zero along that parameter curve. This is a
finite parameter before its unbounded end; B_*>0 there. Before that
first zero H<0. This definition does not assume differentiability of
a contact front or a monotone imaginary radius.

For each preceding parameter put

    S=1-alpha^4-alpha^2-beta^4-beta^2
       +B^2[1+6(alpha^2 t2^2+beta^2 t3^2)]
       -B^4(t2^4+t3^4),
    x=sqrt[(sqrt(1+4S)-1)/2].                          (4)

Equation(3) with H<=0 says
S>=(r+B)^4+(r+B)^2>0. Thus (4) is well defined and continuous, and
x>=r+B, with strict inequality before the endpoint. Equations(2),(4)
give P(Y)=0 exactly. At B=0, x>r and Y is a real Gamma_K point in the
physical fluid. The entire preceding path is in T_A by x-r>B.

The actual fields and both normal traces in full neighborhoods therefore
continue by the original fixed-source formula. The initial physical
Q zero propagates along this path by holomorphic identity on Q. To
justify the use of smooth Q charts everywhere, note the following bound.
Let I_j=B t_j, j=2,3, and N=grad P(Y). Then

    N1=2x+4x^3,
    |Im(N2,N3)| <= B(2+12r^2+4B^2),
    N1 >= 2(r+B)+4(r+B)^3
        > B(2+12r^2+4B^2).                            (5)

Hence Re(N.N)=|Re N|^2-|Im N|^2>0, in particular Q is smooth and
noncharacteristic throughout, including the endpoint. The same path
can be joined to the previous physical starting germ through the real
Gamma_K collar; no new illumination or independent branch is selected.

## 4. The exact endpoint and the unpaid step

At Y_*=(r+B_*,alpha+i B_*t2,beta+i B_*t3), any real v in closure(D)
has d1=r+B_*-v1>=B_*. If q_v is nonpositive real, then d.I=0 and
|d|<=B_*. Equality forces d=(B_*,0,0), so v=A and q_A=0.
Thus A is the ONLY incidence and all other sources avoid the root cut.
The complete incidence disk lies in {v1>=r}, touching that plane only
at A. Its radial normal is exactly nu_D(A)=e1.

For the fixed terminal t, write a=e1+i(0,t2,t3). The restriction
F(zeta)=P(A+zeta a) has the coefficients of (3) as its real coefficients,
while its imaginary part at real B is 2B[L-2B^2 C]. Consequently

    Re F'(B_*)=(4r^3+2r)
       +12[r^2-alpha^2t2^2-beta^2t3^2]B_*
       +12rB_*^2+4(1+t2^4+t3^4)B_*^3 >0.             (6)

This pays transversality of Q with the support null leaf, as well as
noncharacteristicity(5). It does NOT pay a full germ at the incident
endpoint. The source gap is not uniform as v approaches A and the
target approaches Y_*. There has been no evaluation of the singular
source integral there, removal of a density component, or assignment
of a new root sign.

The C143005 real Wick timelike mixed construction cannot simply be
invoked here: at general alpha,beta the fixed Wick slice of P is
complex-valued, rather than its proved real timelike wall. Inequality(5)
does not by itself supply that missing mixed problem or all its traces.
The first remaining step for this specific path is a full actual germ
at this single support contact, or another justified transport past it.

## Scope, dependencies, reproducibility

The path is a real new arrival construction up to its contact endpoint,
not a full contact crossing and not a new incident-period constraint.
It uses the actual original density and unit plane from the complete
C143002/C048 physical foundations, the fixed polynomial, compactness
and elementary algebra. It does not use C144008 or an external theorem.
Check (2) by expanding the two tangential quartics, (3) by substituting
x=r+B, (4) by solving x^4+x^2=S, and (5) componentwise from
Im(2(A_j+iI_j)+4(A_j+iI_j)^3)=I_j(2+12A_j^2-4I_j^2).

The coordinator's inner-representation countercheck remains decisive:
T_A and this source-gap path do not themselves exploit the full zero
wall of D. The same method can approach a support point of an inner
analytic representation surface for U_K. No contradiction follows
without an additional step that uses the actual D zero wall.

Correctness: author derivation only. Novelty: a specified physical Q
approach with one globally supported contact, replacing the earlier
arbitrary-contact direction-count inference. Actual state increment:
the open path, its full phase/root lift and its single-contact geometry
are paid. T_QN contribution: an entry construction, no pair exclusion.


## Dependency 4: data/c149.refs/inherited_refs/C147_inherited/C146_review004_full_dependencies/DERIVATION_011_SUPPORT_ENDPOINT_ELLIPTIC_REAL_FORM.md
SHA256: d0bb6893b2b3704c8c19a5092a32c084c7aac9dd1cb75048bea155aa50d339be
Consumed scope: Sections 1-5 full endpoint germ proof, including its displayed local analytic boundary estimate; its optional old-double-disk return identification is NOT needed.

# Candidate full endpoint germ through an elliptic real form

AUTHOR_RESEARCH. This is a complete author proof candidate for the specific
endpoint of009. It has not been independently reviewed. It does not prove
T_QN, a nonzero incoming-period obstruction, or arbitrary Q-root connectivity.
The actual full original fields and the original unit planes are retained.

## 1. Exact candidate statement and inputs

Use the endpoint Y_* of DERIVATION_009, its real unique support contact A,
the support tube T_A, and its two physical holomorphic fields U_sigma.
009 pays their Q zero on the actual open approach, proves that A is the
only endpoint incidence, and proves N.N!=0 and N.(nu+i t)!=0.
Here nu=e1, t is the terminal tangential imaginary direction and l is a
real unit vector perpendicular to nu,t. Coordinates centered at A are

    a=z_n-i z_t, b=z_n+i z_t, s=z_l,
    T_A={Re a>0, Re b>0, Re a Re b>(Im s)^2},
    Y_*=(a0,0,0), a0=2B_*>0,
    L=4 partial_a partial_b+partial_s^2+kappa^2.

Write P in THESE coordinates, with all translations and original
coefficients pulled back. Put p_a=P_a(Y_*), p_b=P_b(Y_*), p_s=P_s(Y_*),
chi=4p_a p_b+p_s^2. Both p_a and chi are nonzero by009. The letter p_a
here is a derivative of P, not the incident field p_sigma.

Candidate conclusion: both actual U_sigma have compatible full
holomorphic Helmholtz germs at Y_*, zero on the full local Q. This pays
a local Q segment across the support-tube boundary. The now paid seed
also meets the exact initial-germ hypothesis of coordinator007, so the
same full fields extend near every compact part of the support leaf
{(a,0,0):Re a>0}. No zero trace is inferred at unrelated Q roots on that
leaf. Sections2-5 prove the endpoint claim; section6 records the actual
new Q segment and the still open period/terminal step.

## 2. Smooth boundary values from the ACTUAL source representation

On T_A the actual Dirichlet-D field is

    U_sigma(Y)=p_sigma(Y)-int_GammaD Phi_sigma(q_v(Y)) q_D^sigma(v) dS(v),
    Phi_sigma(q)=exp(sigma i kappa sqrt(q))/(4pi sqrt(q)),

with the principal root fixed by009. The actual q_D^sigma is smooth on
the smooth real wall. This formula uses the full zero D trace, not a
freely chosen representation surface. No density analyticity is assumed.

At the sole endpoint source A, a smooth real surface chart v(xi,eta)
can be chosen so that eta points in t. Then

    partial_eta q_v(Y_*) at v=A = -2i B_* !=0.

Shrink a real source patch and a complex target neighborhood so this
complex derivative never vanishes and its imaginary part is bounded
away from zero. Outside that patch all original sources have a uniform
root-cut gap by009 and compactness. Use a smooth partition of unity in
the actual source wall; the patch density includes its surface Jacobian.

The patch kernel is uniformly locally integrable up to closure(T_A):
on compact target sets |Phi_sigma(q)|<=C|q|^(-1/2). With xi fixed, change
the real eta variable to Im q, using the uniformly nonzero derivative.
The estimate int_J |u|^(-1/2)du<=4 sqrt(length(J)) gives a uniform bound
on small source patches. It also gives uniform integrability by first
excluding |Im q|<epsilon and then letting epsilon decrease to0.
For closure(T_A), q_v cannot be negative real; at possible zeroes its
zero set has surface measure zero, since the same eta derivative is
nonzero. Dominated truncation therefore gives a continuous boundary
value of the integral.

In fact ALL holomorphic target derivatives have continuous finite
boundary values. If A_0(v,Y) is a smooth compactly supported patch
amplitude, differentiation under the integral in T_A and integration
by parts in eta give exactly

    partial_Yj int A_0 Phi(q) dxi deta
      =int [partial_Yj A_0
             -partial_eta(A_0 partial_Yj q/partial_eta q)] Phi(q) dxi deta.
                                                               (7)

There is no boundary term. Iterating(7) leaves the same integrable
kernel, with a smooth compact source amplitude and denominators bounded
away from zero. For each finite derivative order this supplies a finite
bound and a continuous limit on the target closure. No factorial bound
on the source density was claimed. Along smooth real target submanifolds
these derivative limits give smooth one-sided restrictions by the chain
rule and the fundamental theorem of calculus in the tube.

Since p_a!=0, Q is a=phi(b,s) near Y_*. Its intersection with T_A is a
connected local epigraph after shrinking: the defining function
Re phi(b,s) Re b-(Im s)^2 has derivative a0>0 in Re b at the endpoint.
The actual Q approach of009 enters this local component, so U_sigma=0
on it by holomorphic identity. The continuous boundary values just
proved are consequently zero on Q intersect partial T_A nearby.

## 3. A real analytic boundary and an elliptic ambient slice

The complex Euclidean bilinear metric in (a,b,s) coordinates is

    g(V,W)=(V_a W_b+V_b W_a)/2+V_s W_s.

Choose a local square root sqrt(chi), and set

    lambda=sqrt(chi)/(2p_a),  mu=lambda^2,
    V0=(p_b/p_a, 1, p_s/(2p_a)),
    V1=(-i p_b/p_a-i p_s^2/(2p_a^2), i, i p_s/(2p_a)),
    V2=(-p_s lambda/p_a, 0, lambda).                    (8)

Direct substitution gives g(Vj,Vk)=mu delta_jk. V1,V2 are complex
tangent to Q, V0 is normal to Q, and their b components are i,0,1,
respectively. Thus V1,V2 are also real tangent to partial T_A, while
V0 points into it. The three vectors are complex linearly independent.

Here is an actual real analytic two-dimensional surface Sigma in
Q intersect partial T_A with tangent vectors V1,V2. For real u,v put

    s(u,v)=i p_s u/(2p_a)+lambda v,
    b(u,v)=h(u,v)+i u,
    a(u,v)=phi(b(u,v),s(u,v)),                          (9)

where the REAL function h solves

    Re phi(h+i u,s(u,v))*h=(Im s(u,v))^2.

The real analytic implicit theorem applies at0 because the h derivative
is a0>0. It gives h(0)=0 and dh(0)=0, hence precisely the vectors in(8).
After shrinking, Re a>0, h>=0, and Sigma is in the actual tube boundary.

Complexify the real analytic parametrization(9) in u,v. On this
complexification Sigma lies in Q by analytic identity. The complex unit
normal is n=grad_g P/sqrt(grad_g P.grad_g P), with the branch fixed at
Y_*. Define the full analytic Gaussian normal map

    Psi(r,u,v)=Sigma(u,v)+r lambda n(Sigma(u,v)),         (10)

where lambda is the CONSTANT value in(8). At0 its columns are V0,V1,V2,
so it is a local holomorphic coordinate map. For real r>0 and real u,v
sufficiently small, Psi lies in T_A: the derivative of its defining
function in r is positive at0, hence uniformly positive near Sigma.

The normal metric coefficient in(10) is the constant mu, and all
normal-tangential metric coefficients vanish identically. This follows
from n.n=1, n.dSigma=0 and n.dn=0, with the bilinear metric retained.
At0 the tangential metric is mu times the identity. The pulled-back
operator, multiplied by mu, therefore has the form

    L0=partial_r^2+sum_(j,k=1,2) a_jk partial_j partial_k
         +b_r partial_r+sum_(j=1,2)b_j partial_j+c,     (11)

with analytic complex coefficients, a_jk(0)=delta_jk, no mixed second
normal terms, and constant second normal coefficient1. On a small real
half box it is uniformly strongly elliptic: the real part of its
principal quadratic form is bounded below by a positive multiple of
the real Euclidean form. All analytic coefficient derivative bounds
come from the actual P, implicit map(9) and normal map(10) on a larger
complex polydisk, not from a desired solution germ.

By section2, u_sigma=U_sigma composed with Psi is smooth on this closed
half box, solves L0 u_sigma=0 inside, and has u_sigma=0 at r=0.

## 4. Analytic boundary estimate, including its proof boundary

We give the local estimate used here to avoid importing an unread
reflection theorem. For an analytic complex operator of the form(11),
uniformly strongly elliptic on a real half box, every smooth solution
with zero trace on its flat face has factorial bounds on a smaller
closed half box. The proof uses only the following elementary local
Dirichlet estimate, whose constants depend on coefficient bounds and
the ellipticity margin:

    ||v||_(H2(Omega_r))
      <=C[||L0 v||_(L2(Omega_R))+(R-r)^(-2)||v||_(L2(Omega_R))]. (12)

Here 0<R-r<=1 and v vanishes on the flat face; the remaining faces are
handled by cutoffs. To obtain(12), integrate the divergence principal
form against a real cutoff squared times bar(v), take its real part,
and absorb the first-order terms with Cauchy's inequality. This gives
the H1 estimate with cost (R-r)^(-1). Apply the same energy estimate to
tangential difference quotients; their flat-face traces remain zero.
Integrate the difference quotient on L0 v onto the test function, so
only its L2 norm is needed. Bounded first coefficient derivatives give
the mixed and tangential H2 bounds. Equation(11), with constant normal
coefficient1, then gives partial_r^2 v and completes(12). Shrinking the
cutoff twice yields the displayed squared cost. The argument works for
complex coefficients because its only coercivity step uses their real
principal part. Smooth v suffices; no existence theorem is being used.

Here are the factorial details. On a fixed larger half box, coefficient
derivatives obey |D^gamma a|+|D^gamma b|+|D^gamma c|<=C0 A^|gamma| |gamma|!.
Fix a desired tangential order m and write M=m+2. Use M+2 nested half
boxes between two fixed positive sizes, with consecutive separation
comparable to1/M. Apply(12) to D_tan^alpha u, |alpha|=j. Its commutator
is a sum over 0<beta<=alpha of coefficient derivatives times derivatives
of D_tan^(alpha-beta)u of order at most2. No second normal coefficient
is differentiated. The lower derivative in the cutoff term is bounded
by the H2 norm at tangential order j-2 for j>=2. At j=0 use(12) itself;
at j=1 first use the H1 estimate and then(12).

Inductively these estimates give, with K independent of M and j,

    max_(|alpha|=j) ||D_tan^alpha u||_(H2(Omega_(j+2)))
       <= C (K M)^(j+2) ||u||_(L2(Omega_outer)), 0<=j<=m.       (13)

For clarity, the relevant absorption is finite and uniform: a
commutator term of derivative order h has
binom(j,h) h!<=M^h, while the inductive factor is
K^(j-h+2) M^(j-h+2). Relative to the desired right side it costs at
most C(C1 A/K)^h, including the two-dimensional multi-index count.
Choose K so the geometric sum is less than1/2. The cutoff term costs
C/K^2 because its M^2 is paid by the j-2 bound. Base constants are
absorbed by enlarging K once. There is no unaccounted M-dependent
constant. Since M^M<=e^M M!, (13) gives factorial bounds for every
tangential derivative with up to two additional derivatives on a fixed
smaller half box.

Higher normal derivatives follow directly from(11). Differentiate it
l times normally and alpha times tangentially and solve for
partial_r^(l+2) D_tan^alpha u. Every term on the right has normal order
at most l+1. The terms with two tangential derivatives have the same
total order but two fewer normal derivatives. Induction in normal order,
using the already obtained tangential factorial estimates and Leibniz's
formula, gives constants H>K1>A and C such that

    ||partial_r^l D_tan^alpha u||_L2
      <= C H^l K1^|alpha| (l+|alpha|)!.                 (14)

To check the induction, divide each Leibniz term by the right side:
undifferentiated second-tangential terms cost C K1^2/H^2; each normal
coefficient derivative contributes a factor at most A/H, and each
tangential coefficient derivative at most A/K1. Binomial coefficients
times the split factorials are bounded by the total factorial. The
remaining sums are convergent geometric sums. Choose K1 first larger
than the tangential bound and A, then H sufficiently larger than K1.
First-order and zeroth-order terms are smaller. This proves(14) with
constants independent of derivative order.

On a further fixed half box, the elementary H2-to-continuous Sobolev
bound, applied to each derivative using its next two orders, converts
(14) to pointwise C B^n n! bounds after increasing B. Taylor's formula
then supplies a convergent real analytic extension across the flat
face. Its holomorphic complexification solves(11) by analytic identity.
This proves the asserted local analytic boundary estimate and pays a
full germ; it is not merely a smooth boundary assertion.

## 5. Same-branch identification and the actual two phases

Apply section4 to the two u_sigma from section3. Inverting the local
holomorphic coordinate map(10) gives full holomorphic Helmholtz germs
at Y_*. On the totally real open part Psi(r>0,u,v) these agree with
the actual physical U_sigma. Holomorphic identity identifies them on
the connected tube overlap, so there is no new field-label choice.
Their zero trace on Q follows from the already matched local Q part
inside T_A and the identity theorem on the smooth Q germ.

All target derivatives, including both complete Green traces on any
chosen small smooth source surface in this full neighborhood, are now
paid. The original p_sigma keeps coefficient one. U- is treated as its
independently supplied full sharp holomorphic field; no pointwise
complex-target conjugation of U+ is used. The same-germ identification
also fixes the appropriate conjugate-path sharp relation.

## 6. New local Q crossing and exact remaining scope

The graph

    b=-epsilon, s=0, a=phi(-epsilon,0),  0<epsilon sufficiently small

is a concrete new Q segment inside the full endpoint ball and outside
the support tube. Both actual continued phases are zero on it. This is
a same-branch crossing paid by the full endpoint germ, not a scalar
algebraic continuation of zero. A separate check is needed before
calling any target outside ALL previously paid source neighborhoods;
being outside T_A alone is the domain fact proved here.

The supplied seed also makes coordinator007's explicit Taylor/two-
constants propagation applicable on the same support leaf. That
propagation pays full ambient germs and both traces along compact leaf
paths, while preserving the original plane. It does not make U zero
at other Q roots on the leaf and does not identify a new far return.

To relate the construction to the old complete double-disk system, use
the already constructed004 physical return, with its full spherical
collar, both traces, whole K exterior, radiation identity and complete
K wall. Continue that same physical source label through the real K
collar to the start of009, then along009 and the above endpoint germ.
Thus the common new Q targets of the two phases have a specified
branch path from the original actual system. No radiative coefficient
is assigned to an unconstructed later return.

The inner two-layer representation of U_K remains a hostile check:
none of the foregoing claims excludes such a representation or proves
T_QN. Although section2 uses the actual zero-D reduction, the local
extension mechanism is not itself a new two-wall obstruction. The next
required step is a nonautomatic two-wall/incident-period consequence of
this new crossing, or a further actual same-Q connection that yields
a direct incompatibility. No residual R has been set to zero, and no
unknown correction has been assigned to the bounded-entire class.

Dependencies: the exact actual path009 and its original physical source
foundations; the explicit elementary local analytic estimate proved in
section4; the complete coordinator007 proof only for the final leaf
corollary; and the scoped accepted004 return only for the final old-cycle
identification. No external paper theorem is imported. This entire new
candidate remains AUTHOR_RESEARCH pending an independent reconstruction.


## Dependency 5: data/c149.refs/inherited_refs/C147_inherited/C146_review004_full_dependencies/DERIVATION_012_ENDPOINT_REGULARITY_AND_SOURCE_CROSSING.md
SHA256: 8fa49529404da64e6628d9a45bb4d54f435692f7dda3e328fe52cacf35d9a4c4
Consumed scope: Sections 1-2 full moving-source regularity and analytic boundary proof details. Its later incidence/sphere outcomes are NOT new premises.

# Actual endpoint regularity and the first source-crossing Q segment

AUTHOR_RESEARCH. This supplements, and sharpens the proof boundaries of,
DERIVATION_011. No independent acceptance is claimed. The target remains
T_QN with its unchanged hypotheses and original unit incident field.

## 1. Moving source zeros: the exact uniform-integrability argument

Use the endpoint and source chart of009/011. Write the two real source
coordinates as (xi,eta), with eta tangent to t at A. On a slightly larger
chart and target neighborhood, after possibly reversing eta,

    d_eta Im q_v(Y) <= -c < 0,  |d_eta Im q_v(Y)| <= C.

The surface density, Jacobian, cutoffs and all fixed finite derivatives
are bounded. For each fixed (xi,Y), eta -> w=Im q_v(Y) is therefore a
one-to-one real change of variables with uniformly bounded inverse
Jacobian. Its zero eta0(xi,Y), if present, MOVES with both variables.
On the chart |q|^(-1/2)<=|Im q|^(-1/2); the right side may be infinite
on the measure-zero level set. In particular, uniformly in the target,

    int_(|Im q|<epsilon) |Phi_sigma(q)| dxi deta <= C sqrt(epsilon).
                                                               (R1)

For arbitrary measurable source sets E, splitting at |Im q|=epsilon
gives

    int_E |Phi_sigma(q)| dS
        <= C sqrt(epsilon)+C epsilon^(-1/2) area(E).             (R2)

This is uniform integrability, not a fixed pointwise dominator. The
same estimates hold for any of the bounded amplitudes obtained by a
fixed finite number of the integration-by-parts operations (7) in011.

For targets in closure(T_A), q_v is never strictly negative real. To
check the equality case omitted from the strict-tube proof, suppose
d.I=0 and |d|<=|I| with d_n>=|I_t|. The orthogonal-projection inequality
d_n^2<=|d|^2 |I_t|^2/|I|^2 forces equality at every step unless I_t=0;
the latter case follows directly as well. Thus |d|=|I| and q_v=0.
On the small source patch the zero set has measure zero by the displayed
eta derivative. Outside the patch there is a compact uniform cut gap.

If Y_j tends to Y in the closed tube, the principal-root kernels converge
at every source except that measure-zero set. (R2), with bounded moving
amplitudes, gives L1 convergence by truncation/Vitali. This proves joint
continuity, including moving source zeros. Iterating011(7) proves the
same for every finite holomorphic target derivative. One-sided chain
rules on the real analytic slice give C-infinity up to its flat boundary.
In particular the starting regularity for the Dirichlet estimate is
H2 locally, and indeed smooth; no analytic regularity of q_D is assumed.

The exact use of the true D zero wall occurs BEFORE (R1): the full Green
formula reduces to U_sigma=p_sigma-S_sigma q_D^sigma. A general inner
representation surface has the additional double layer involving its
nonzero field trace. Its kernel has a q^(-3/2) contribution; (R1)-(R2)
cannot be asserted for that layer as written. This does not prove that
no other extension argument could handle it. It identifies precisely
the premise used by this proof, without excluding U_K by its inner
two-layer representation.

## 2. What analytic boundary theorem is actually proved in011

The theorem used is local, for a scalar complex operator

    L0=d_r^2+sum a_jk(r,u,v)d_j d_k+sum b_j d_j+c,

on a real half box r>0, with analytic complex coefficients on a full
complex neighborhood, symmetric tangential principal matrix, constant
normal coefficient1, no second-order mixed normal terms, and

    Re[eta_r^2+sum a_jk eta_j eta_k]>=c0 |eta|^2

for every REAL covector eta on a sufficiently small real closed half
box. A smooth solution of L0 u=0 with zero trace on r=0 has a real
analytic extension to a smaller full box, hence a holomorphic extension.
Only this special theorem is consumed. It is proved by011(12)-(14),
not cited to an unread theorem for a different domain or boundary data.

Some details of the estimates are made explicit here for reconstruction.
For fixed tangential order m choose nested boxes with spacing d/M,
M=m+2, including enough fixed extra outer boxes for the base estimates.
If E_j is the H2 norm of the order-j tangential derivatives, applying
the local H2 estimate on successive boxes gives, for j>=2,

    E_j <= C sum_(h=1)^j (C1 A M)^h E_(j-h) + C M^2 E_(j-2).

The norms on the right are on larger boxes: the h=1 term uses exactly
the preceding box. The combinatorial inequality is
binom(j,h)h!<=M^h after summing the multi-indices (a factor C1^h
absorbs the two tangential directions). The j=0 base costs M^2;
the j=1 base uses the energy H1 bound costing M before the H2 bound,
and costs M^3. Thus E_j<=C(KM)^(j+2) follows with K independent of M.
In particular no second power of j is paid at EACH derivative step.

For higher normal derivatives, let n be the desired total order and
use bounds C H^ell K1^(n-ell) n!. Solve the differentiated equation
for the term with ell>=2 normal derivatives. The undifferentiated
second-tangential terms have relative cost C K1^2/H^2; first-normal
terms have cost C/H. Terms with h normal and k tangential derivatives
on an analytic coefficient have additional weights (A/H)^h(A/K1)^k.
Grouping multi-indices of the same orders uses Vandermonde's identity;
the binomial coefficient times the split factorials divided by n! is
at most1. Increasing A by a dimension-dependent constant absorbs all
index counts. Choosing K1 first and H afterwards makes the resulting
geometric sum bounded by a fixed constant less than1. This induction
is in normal order for ALL tangential orders simultaneously; it is not
a circular induction in total order. These are the claimed011(14)
bounds. Local Sobolev embedding then gives the Taylor remainder bound
and the extension across r=0.

The local H2 estimate in011 follows from the real part of the complex
energy identity. For a real symmetric principal matrix its usual
coercivity proof applies separately to real and imaginary gradients;
here the real part of the complex symmetric matrix is positive definite,
so the same sesquilinear estimate holds. Tangential difference quotients
preserve the zero boundary trace. Finally the equation recovers the
second normal derivative because its coefficient is identically1.
No analyticity of an unproved solution extension enters the coefficients
or their Cauchy bounds: they come from the explicit analytic map Psi.

Thus011's explicit Sigma and Psi pay the ACTUAL analytic 2-surface,
maximally real 3-slice, and uniform ellipticity after multiplication by
mu. Section1 above pays the required starting regularity. The index -1
calculation of coordinator008 is not used as a removability premise.

## 3. The new Q segment has genuine original-source incidences

We now prove more than being outside the tube. Let

    Y_epsilon=(a_epsilon,-epsilon,0),
    a_epsilon=phi(-epsilon,0)=a0+O(epsilon),  epsilon>0.

This is the same local Q branch as the actual approach, via the full
germ in011. Both actual continued U_sigma vanish there. Use a real
surface chart of Gamma_D at its supporting point A in the frame
(nu,t,l):

    v(eta,xi)=A-f(eta,xi) nu+eta t+xi l,
    f>=0, f(0)=0, df(0)=0, f smooth.

The inequality f>=0 follows from GLOBAL support; no curvature lower
bound or analytic wall is assumed. In null coordinates the exact
original-source quadratic is

    q_v(Y_epsilon)
       =(a_epsilon+f+i eta)(-epsilon+f-i eta)+xi^2.       (S1)

At epsilon=eta=xi=0 its imaginary eta derivative is -a0. The real
implicit theorem therefore gives a unique smooth eta=h(epsilon,xi)
near0 on which Im q=0. It gives

    h(epsilon,xi)=O(epsilon^2+epsilon xi^2),
    Re q(Y_epsilon,v(h(epsilon,0),0))=-a0 epsilon+O(epsilon^2)<0.
                                                               (S2)

For completeness, write a_epsilon=a_R+i a_I, where a_R=a0+O(epsilon)
and a_I=O(epsilon). The EXACT imaginary equation from(S1) is

    a_I(f-epsilon)-(a_R+epsilon) eta=0.

Since f=O(eta^2+xi^2), it proves the asserted bound on h. Its real part
on that graph is

    (a_R+f)(f-epsilon)+a_I eta+eta^2+xi^2.

At xi=+C sqrt(epsilon) and xi=-C sqrt(epsilon), for any fixed C with
C^2>2a0 and sufficiently small epsilon, this real part is positive:
the nonnegative a_R f and xi^2 dominate -a_R epsilon; the term
-epsilon f is O(epsilon^2), and all remaining errors are smaller.
The intermediate value theorem on each side of xi=0 gives two distinct
nearby REAL sources v_epsilon^+ and v_epsilon^- on Gamma_D with

    q_(v_epsilon^+)(Y_epsilon)=q_(v_epsilon^-)(Y_epsilon)=0.       (S3)

There is also an interval of real sources on the Im q=0 graph for
which Re q<0. Thus the actual original-source root gap has truly failed,
not merely the sufficient tube inequality. These targets are outside
the old fixed-real-source incidence-free class A0. No assertion that
they lie outside EVERY earlier A1 chart is needed or made.

This is a concrete new zero-branch consequence of the endpoint proof:
the actual full U+ and U- cross to Q targets where their unchanged real
source wall has actual kernel incidences. A fixed-root formula cannot
be silently substituted for this continued germ. The values are fixed
by009 ->011, retaining the original plane, all densities and the sharp
field separately. No arbitrary choice of new square-root signs at(S3)
defines that continued field.

## 4. Complete local Green successor and its exact scope

Choose epsilon small enough that the segment and its endpoint lie in
the full holomorphic ball supplied by011. Around Y_epsilon choose a
smaller complex Euclidean ball, and inside it the real 3-ball
v=Y_epsilon+x, |x|<rho, x real, with its outward-oriented sphere S_rho.
Both complete traces of the continued U_sigma on this sphere are paid.
The root on the radial fundamental kernel is +|x|, continuously fixed
from the local full ball. For the convention

    I_S[f](Y)=int_S(f partial_nu Phi-Phi partial_nu f),

the full local Green formula gives I_(S_rho)[U_sigma](Y)=-U_sigma(Y)
for every Y in the smaller local ball. Hence the inward-oriented source
sphere is an actual successor representing U_sigma, and its value at
the specified new Q target is0. This includes both traces and the whole
sphere, not a single value or a punctured cap.

For every regular entire Helmholtz test jcal_lm (all l,m retained),

    int_(S_rho)(U_sigma partial_nu jcal_lm
                    -jcal_lm partial_nu U_sigma)=0.             (S4)

This follows on the complete real ball from the two PDEs. It is a
LOCAL closed-source period, with no incoming-radiation coefficient
assigned to an unconstructed far return. With the original plane kept,
the same formula for U_sigma-p_sigma is also zero. In particular(S4)
does NOT imply a new condition on the old two-wall moments mu_lm.

The branch path from the original full double disk/annulus is004's
complete physical return, then the physical real K collar, the actual
Q path009, and the compatible full endpoint germ011. Each source label
on the new sphere is the continuation on this path. Its radial positive
root is distinct from assigning roots to the original Gamma_D sources
at(S3). The latter representation has failed its gap and requires a
separate correction calculation; it is not declared unchanged.

## 5. First open arrow and reproducibility

The new local zero branch and its complete local Green successor are
author-derived actual objects. They do not supply a full K-wall return,
a new far radiation identity, or a nonautomatic incoming constraint.
The first open arrow is: connect this ACTUAL source-crossing Q branch
to a complete return or another target relation that yields a new
two-wall/incident-period constraint, with the newly encountered source
contributions retained. No R=0 or bounded-entire correction is assumed.

Reproduce by differentiating(S1), using global support f>=0 in(S2)-(S3),
checking011's explicit metric vectors and Gaussian map, and reconstructing
the estimates in sections1-2. Dependencies are009,011 and the previously
scoped004 physical return for identification with the original cycle.
The conditional leaf corollary additionally uses the full coordinator007
proof. No external theorem or floating computation is imported here.


## Dependency 6: data/c149.refs/inherited_refs/C147_inherited/C146_review004_full_dependencies/COORDINATOR_007_SUPPORT_LEAF_PROPAGATION_CANDIDATE.md
SHA256: ede919a0ec0bde616d52bb73a8502872e5599fdc6ab5a403939e72faa3d05d4f
Consumed scope: Complete compact-leaf proof, actual transverse widths and same-T gluing.

# An explicit support-tube leaf propagation candidate

AUTHOR_RESEARCH; unreviewed. This is a conditional transfer tool for the
current support-contact attempt, not T_QN or a claim of first arrival.
It is proved here by homogeneous Taylor series and a two-constants bound;
no unread CR propagation theorem is a premise.

## 1. The actual source tube

Let A be a real supporting point and nu its real unit support normal, so
(v-A).nu<=0 for every original real source v. Choose an orthonormal frame
(nu,t,l), and write target coordinates z_n,z_t,z_l relative to A.
The physical source root has one holomorphic choice throughout

    T={Re z_n > sqrt((Im z_t)^2+(Im z_l)^2)}.

Indeed put x=Re(y-v), beta=Im(y)_tangent, eta=Im z_n. Then
x_n>=Re z_n>|beta|. If Im((y-v)^2)=0, x_tangent.beta=-x_n eta.
For beta!=0, Cauchy--Schwarz yields

    Re((y-v)^2) >= (x_n^2-|beta|^2)*(1+eta^2/|beta|^2)>0.

For beta=0, the zero-imaginary-part condition forces eta=0 and the
real part is positive. Thus every q_v avoids the nonpositive real axis.
On each compact target/source set there is a uniform strict gap.
The principal square root, both actual Green layers if present, their
source/target derivatives, and the original plane therefore give the
same holomorphic physical field in T. This statement alone does not use
the zero D wall and cannot prove T_QN.

Put a=z_n-i z_t, b=z_n+i z_t, s=z_l. Then exactly

    T={Re a>0, Re b>0, Re a Re b>(Im s)^2}.

The proposed boundary leaf is L={(a,0,0):Re a>0}; its original points are
A+(a/2)(nu+i t). No Q-zero trace along this leaf is asserted.

## 2. Precise conditional conclusion

If the SAME holomorphic field f in T has an actual compatible full
three-variable extension near one (a0,0,0), Re a0>0, then it extends
compatibly near every compact portion of L. The conclusion is full
ambient holomorphy, including all derivatives and any PDE already true
on T. It is NOT a statement that any of those points is reached with a
Q-zero branch. In particular it does not supply the initial extension.

## 3. Finite propagation proof and actual bounds

Fix a desired compact path of a values in the right half-plane, including
a0. Choose a bounded smooth simply connected plane domain G containing
that path with closure(G) in Re a>0. Put m=min_closure(G) Re a>0.
The given initial full germ supplies a small closed disk G0 around a0
strictly inside G and a radius r0>0 on which f extends jointly for
a near closure(G0), |(b,s)|<r0. Choose

    0<epsilon<min(m/4,r0/4),    R=2 epsilon.

Use transverse variables w=(b-epsilon,s) in C2. For every a in G,
the entire open transverse ball |w|<epsilon lies in T. In fact Re b>0,
and writing q=Re b, the ball inequality implies

    |s|^2 < epsilon^2-|b-epsilon|^2 <= 2 epsilon q,

so (Im s)^2<m Re b<=Re a Re b. Over G0 the already given extension
contains |w|<R, since |(b,s)|<3epsilon<r0.

Expand the SAME f about w=0 in homogeneous polynomials:

    f(a,epsilon+w1,w2)=sum_(n>=0) H_n(a,w).

Each H_n has holomorphic coefficients on G and is homogeneous of degree n.
Let h_n(a)=sup_(|v|=1)|H_n(a,v)|. Its logarithm is subharmonic (with
the usual -infinity value at zero): it is a locally bounded supremum
of logarithms of moduli of holomorphic functions, and is continuous
where h_n>0 because the unit sphere is compact. Alternatively one can
apply the submean inequality to a maximizing unit vector at each point.

For every 0<r<epsilon there is an ACTUAL finite M_r from the supremum
of f on a neighborhood of closure(G) times |w|=r. There is also an
ACTUAL finite M_R from the given extension near closure(G0) times |w|=R.
Homogeneous Cauchy estimates give

    h_n<=M_r*r^(-n) on boundary G,
    h_n<=M_R*R^(-n) on boundary G0.

Let omega be harmonic on G minus closure(G0), zero on boundary G and
one on boundary G0. It satisfies 0<omega<1 inside. The two-constants
principle, applied to log h_n, gives the FINITE-n estimate

    h_n(a) <= M_r^(1-omega(a))*M_R^omega(a)
                  *[r^(1-omega(a))*R^omega(a)]^(-n).       (L1)

On every fixed compact subset C of G minus closure(G0), omega has a
positive minimum. As r increases to epsilon, the radius

    rho(a)=r^(1-omega(a))*R^omega(a)

has limit epsilon*(R/epsilon)^omega(a)>epsilon uniformly on C.
Choose one r<epsilon sufficiently close that rho_C=min_C rho>epsilon.
With M=max(M_r,M_R), (L1) proves normal convergence for |w|<rho_C.
For any r'<rho_C the sum has the actual bound

    |f| <= M/(1-r'/rho_C),   |w|<=r'.                       (L2)

Take epsilon<r'<rho_C. The new domain includes a full neighborhood of
(b,s)=(0,0), since that point has |w|=epsilon. Cauchy estimates on any
strictly smaller polydisk pay every derivative. A small enlargement of
C gives holomorphy also in a, rather than only pointwise convergence.
Near G0 use the original extension. Repeating for compact a paths proves
the stated conclusion; no uniform neighborhood on the noncompact leaf
is claimed.

Every new germ agrees with the original f on a nonempty open part of T,
as it was constructed from its Taylor coefficients there. Overlapping
constructions agree on those open parts and then by analytic uniqueness.
Thus no arbitrary branch has replaced the actual field. Differential
identities such as (Delta+kappa^2)f=0 extend by the same uniqueness.
The full sharp is handled as its separately supplied holomorphic field;
complex target values are not pointwise conjugated.

## 4. Unpaid physical conditions and hostile test

The quantities M_r,M_R in (L1)-(L2) belong to a specified actual compact
tube and a specified paid initial germ. This proof cannot turn an
unreached Q root into that initial germ. Nor does it prove a uniform
competitor bound, a path inside Q, or the trace U=0 at another Q root.
Those remain exactly the central tasks. The ability to continue off Q
does not identify its endpoint with a separately continued Q-zero branch.

The actual reference field U_K has a complete two-layer representation
on a real inner analytic collar of K. Its compact source support is
strictly inside K, although its Dirichlet data on that representation
surface are generally nonzero. Therefore any putative exclusion using
only compact inner sources, this tube, and the original Q-zero patch
would wrongly exclude U_K itself. The actual zero D wall must enter an
additional proved arrow. This candidate is preparation for that arrow,
not a replacement for it or a new excluded class of original pairs.


## Dependency 7: data/c149.refs/inherited_refs/C147_inherited/C146_inherited/C145_017.md
SHA256: 6855640c5fc7e67af61a636238af12672046bcf4cb4fd3bfef12cf969bfe686b
Consumed scope: Actual original fixed-t algebraic branch and root conventions. No far-tail correction conclusion is imported.

# A definite nonlocal Q path after the proved support crossing

AUTHOR_RESEARCH, outside reviews002/003. This fixes a geometric route,
its far target and the exact remaining field/source arrow. It does not
promote an algebraic path or noncharacteristicity to actual continuation.

## 1. Fix the actual terminal direction; do not restart the old cone

Take the actual support endpoint of009, A=(r,alpha,beta), terminal real
t=(t2,t3), t2^2+t3^2=1, and B_*>0. Keep THIS t fixed. Define

    S(B)=1-[(alpha+iBt2)^4+(alpha+iBt2)^2]
           -[(beta+iBt3)^4+(beta+iBt3)^2],
    x(B)^4+x(B)^2=S(B),
    Y(B)=(x(B),alpha+iBt2,beta+iBt3).                 (N1)

The starting root is x(B_*)=r+B_*>0. The complex implicit theorem
gives its unique local branch, and P(Y(B))=0 identically. This path
starts in the paid endpoint ball and uses the original full Q-zero
germs of review002. It is not a proposed forward ray in the old past
cone, which was already excluded by the coordinator's cone tests.

For B real just beyond B_*, write x=u+iw. At the endpoint N1=2x+4x^3
is positive real, and the exact fixed-t polynomial H(B)=Re P(r+B,
alpha+iBt2,beta+iBt3) has H'(B_*)>0 by009. Differentiating(N1) gives

    Re x'(B_*)-1=-H'(B_*)/(2x_*+4x_*^3)<0.           (N2)

Consequently u-r<B for B>B_* sufficiently close: the path actually
crosses OUT of the support tube in the newly paid Q germ. In endpoint
null coordinates it has s=0, b(B)=x(B)-r-B, with Re b'(B_*)<0.
Thus the new candidate route is attached to the real source-crossing
segment, not merely to an unrelated algebraic Q branch.

## 2. A specified algebraic path to infinity

The only finite branch values of the projection (x,B)->B on the curve
in(N1) occur among the zeros of S(B) or S(B)+1/4: the critical x values
are0 and +/-i/sqrt(2). These are finite sets, and B_* is not one.
Follow the positive real B ray, replacing any encounter with those
finite values by small upper semicircles with disjoint closures and
no other branch value inside. This explicitly chooses the continuation
of x; it is not a new choice of a root at the far end. Equivalently use
the normalization of the algebraic component containing the initial
branch. No bounded component of that finite algebraic covering can
trap the projection: its continuation reaches a point over infinity.

If desired, avoid also the finitely many zeros of grad P.grad P on
that component. This meromorphic function on its compact normalization
is not identically zero because it is nonzero at the endpoint. Avoiding
its zero values merely keeps Q noncharacteristic; it does NOT pay the
missing field germ. No branch or numerical parameter search is used.

Put c4=t2^4+t3^4 in[1/2,1]. On the final positive real B tail,

    x(B)=c B+O(1),  c^4=-c4,
    Y(B).Y(B)=(c^2-1)B^2+O(B),
    c^2=+i sqrt(c4) or -i sqrt(c4).                  (N3)

In particular c^2-1 is nonzero and has a nonzero imaginary part. All
four possible asymptotic roots selected by the actual algebraic lift
have this property; no favorable root is silently chosen.

## 3. Exact compactness of the original-source incidence cloud

For a fixed real source v=(v1,v2,v3), put

    T_v(B)=v1^2+(alpha-v2+iBt2)^2+(beta-v3+iBt3)^2.

The kernel incidence equation is x^2-2v1 x+T_v=0. Reducing
x^4+x^2-S modulo this quadratic gives

    A_v x+B_v=0,
    A_v=2v1(4v1^2+1-2T_v),
    B_v=T_v^2-(4v1^2+1)T_v-S.

Thus every source incidence satisfies the EXACT polynomial

    F_v(B)=B_v^2+2v1 A_v B_v+T_v A_v^2=0.             (N4)

This implication includes A_v=0; no division by v1 or A_v is made.
Its degree-eight leading coefficient is (1+c4)^2>0, independent of v.
All lower coefficients are continuous in the compact real source wall.
The elementary polynomial root bound therefore gives one finite R_inc
such that no original-source incidence occurs for |B|>R_inc on ANY
branch of(N1). This is a bound on the exact original-source quadratic,
not on a fictitious Q-constrained source or a numerical sample.

The union of incidence values over the real two-dimensional source
wall need not be discrete. Near the new crossing it has actual seams
and rank-two source incidences, as012/014 show. A finite bound on that
cloud does not make its complement connected and does not supply a
path through it. It is specifically this compact middle region that
requires a full source-field continuation, not another far norm bound.

## 4. The far endpoint is physically accessible; matching its Q branch is open

For the positive real tail, (N3) implies uniformly for all real sources

    q_v(Y(B))=(c^2-1)B^2+O(B).

Its imaginary part has one strict sign for large B. Hence every source
quadratic avoids the nonpositive real axis and the incidence disk misses
closure(D); the far targets are in the ACTUAL A0 physical source domain.
Their real centers are also in fluid: |Re x| grows linearly in B.
The principal-root physical fields and both full traces at those far
targets are therefore already paid. What is NOT paid is their equality
to the zero branch continued along the compact middle part of(N1).

This route thus has both ends in an identified physical envelope and a
newly crossed initial interval, but not yet a Q-contained bridge across
the remaining source cloud.015's off-Q physical return cannot fill that
bridge, nor can014's pointwise root allocation be substituted for it.

## 5. A concrete terminal consequence if this SAME-Q bridge is paid

This section is a conditional consumer, with its missing premise kept.
It explains why the selected far target is useful despite its complex
bilinear norm. Let r0(B) be the principal root of Y(B).Y(B), chosen on
the far tail. It has |r0| comparable to B and Y/r0 uniformly bounded.
For every original compact real source, uniformly with one source
derivative (and all fixed finite orders if needed),

    r_v=r0-Y.v/r0+O(B^-1).

Therefore the two ORIGINAL single layers have the factorizations

    S_+q_D^+(Y(B))=exp(i kappa r0) O(B^-1),
    S_-q_D^-(Y(B))=exp(-i kappa r0) O(B^-1),           (N5)

with actual constants depending only on the fixed source data and this
tail. The factors from -(Y/r0).v and their derivatives are uniformly
bounded. The potentially large exp(+/-kappa Im r0) factors cancel in
the PRODUCT; bounding them separately and then forgetting cancellation
would be incorrect. Thus the product of the two layers is O(B^-2).

If the actual continued Q-zero branch reaches these PHYSICAL full germs,
both equalities p_sigma=S_sigma q_D^sigma hold there. The original unit
planes obey p_+p_-=1 exactly. Equation(N5) would then give1=O(B^-2),
a contradiction. This is a useful concrete terminal target, not a new
illumination, bounded-entire shortcut, or smallness condition on D.

If instead the actual arrival has source corrections R_sigma, the exact
Q-zero equations are p_sigma=S_sigma q_D^sigma-R_sigma. One must retain

    1=(S_+q_D^+-R_+)(S_-q_D^--R_-).                  (N6)

No decay of that expression follows from(N5) without paying the full
corrections.014 supplies a specific warning: a genuine local zero loop
can have a nonzero C-type contact correction, not an entire J remainder.

## First open arrow

Continue the ACTUAL full two-phase Q-zero germ along the compact middle
portion of the specific curve(N1), and identify its arrival with the
physical A0 far germ or compute and independently constrain its complete
source corrections. The initial segment is paid by review002; the
geometry to infinity and the far physical germs are explicit above.
The middle field/source connection is not proved. This is the current
definite nonlocal test; no new review or accepted premise is requested
for an incomplete route. T_QN remains unresolved.



# Complete dependency: data/c149.refs/E146-04_PROOF_PACKET_004.md
SHA256: 72d26cf5798ecb956fae8a3d2d955e26b570c74cba26adfd0e5d0003b9cc5c99
Consumed scope: Section 4 full coordinate derivation N10-N14 of the two-term primitive and retained bank charge; section 5 actual exterior cap orientations/calibration is reconstructed in E6-E10. No far transport or maximal-envelope conclusion imported.

# Complete frozen proof for C146 packet004

Submitted scope is precisely STATEMENT_PACKET_004 A-D. The complete author original follows. Its AUTHOR_RESEARCH status records provenance; no old verdict is inherited for these new claims. Ancillary atlas/route statements outside A-D are not silently certified.

# Actual paid-tube surgery and its missing Cauchy class

AUTHOR_RESEARCH, outside all three frozen C146 reviews. This is the same activation and main problem. It checks the concrete divisor-arc alternative rather than extrapolating the thin analytic-surface collar obstruction. It gives no new middle-useful Q germ, arriving correction budget, or original-pair exclusion.

The full review003 response and acceptance have now been read. Its actual correct return is restricted to frozen A-D: the Abel limit/noncancellation, completed slit/rim/D-cap reset, and specified outer-enclosure Cauchy-face failure. Run20261018T153600Z_65dc579df07c returned2026-10-18T15:42:36.731286Z. Request SHA256=e4e456b4f1a98c5b75b2b282b8b1bacbaa8deede9c89689a65c27480715c810b; native-return SHA256=b3be6985ee8f28bb60db4f9d6d0064ba0aa0150be08377ad3efd3a3aeeabe683. Nothing in this file inherits that verdict.

## 1. Full old domain comparison, before proposing a new point

Use the actual original source/field labels, not just projected sets. The ambient atlas contains A0, the ORIGINAL A1 of C145003, the endpoint ball G, the contraction pieces of015, and the actual compact-leaf neighborhoods of the carrying support-leaf proof. A0 is the empty-real-disk principal domain. The zero atlas Z_old consists only of Q patches connected to an original zero patch by actual Q overlaps with matching full fields. An ambient leaf germ at another algebraic Q root has no automatic zero label.

For clarity, C145003's older apex is denoted R+i B_c e, and its parameter is T_c, 0<T_c<t_c. These are not the later support point A and endpoint Y_*. Its actual compact set is

\[
 F=\{R+X+iTe:0\le T\le B_c,\ X\cdot e=0,
 |X|\le c(T)\},\qquad c(T)=\min(B_c-T,B_c-T_c).
\]

The original witness d1 gives A1={dist(Y,F)<d1}. For Y=X_Y+iI_Y, put

\[
 u=(X_Y-R)\cdot e,\quad r_\perp=|(X_Y-R)_\perp|,
 v=I_Y\cdot e,\quad I_\perp=I_Y-ve.
\]

Then the exact membership test, without shrinking the old domain, is

\[
 \operatorname{dist}(Y,F)^2=u^2+|I_\perp|^2+
 \min_{0\le T\le B_c}\bigl[(v-T)^2+
              (\max(0,r_\perp-c(T)))^2\bigr].                 \tag{N1}
\]

Indeed, for fixed T the nearest real tangential point is the orthogonal projection onto the closed disk of radius c(T); the other three orthogonal contributions are as displayed. Minimization over the compact T interval is exact. Membership in A1 is an ambient assertion; its Q-zero label still requires the stated matching component.

The015 contraction pieces are contained in A0 union G, with the full overlap proof already supplied there. The leaf theorem supplies neighborhoods of each chosen compact part of {(a,0,0):Re a>0}, with the actual local radii and labels in its proof; it does not supply arbitrary transverse widths or zero on every leaf root. These pieces must be retained even when an attempted smaller tube/ball corner omits them.

The source-frontier, source-circle, Abel-contact, and small post-contact targets used so far lie in G. The conditional Hartogs shear still lacks an actual full entrance outside this COMPLETE zero atlas. A0's strictly pseudoconvex local boundary says nothing by itself about the envelope of this union. No claim about that envelope, or about a maximal continuation domain, is made here. Formula(N1) is an exact old-domain check, not a new arrival.

## 2. Actual divisor connections outside the thin level collar

Take the oriented real frame (n,t,l), n=e1 and l=n cross t, centered at A. Write

\[
 a=z_n-iz_t,\quad b=z_n+iz_t,\quad s=z_l,
 \quad T=\{\Re b>0,\ \Re a\Re b>(\Im s)^2\}.
\]

The second inequality already implies Re a>0. In ACTUAL_Q_TRANSPORT the transverse chart coordinate is the negative of this oriented s; the sign change has no effect on the tube inequality or on the fixed-s=0 target. It is recorded here to fix the Green orientation. The Cartesian volume is J0 da wedge db wedge ds, J0=1/(2i).

At the actual endpoint Y_*=(a0,0,0), a0=2B_*>0,

\[
 q=(v-Y_*)^2=b(a-a0)+s^2.
\]

On its divisor inside T put z=1/b and h=s/b. Then

\[
 b=1/z,\quad s=h/z,\quad a=a0-h^2/z,
\quad \Re a\Re b-(\Im s)^2
       ={a0\Re z-(\Re h)^2\over |z|^2}.                    \tag{N2}
\]

Thus this divisor is the convex domain a0 Re z>(Re h)^2 in these global coordinates. The actual real null-circle point

\[
 v(\theta)=A+B_*n+B_*(\cos\theta\,n+\sin\theta\,l)
\]

has, for theta!=pi,

\[
 h_\theta=\tan(\theta/2),\qquad
 z_\theta={1+h_\theta^2\over 2B_*},\qquad
 a0z_\theta-h_\theta^2=1.
\]

All the actual Gamma_epsilon intersections are away from theta=pi, since that point is A strictly inside the level. Join any two by affine interpolation in (z,h). On the entire connecting segment,

\[
 a0z_\tau-h_\tau^2
 =1+\tau(1-\tau)(h_j-h_k)^2\ge1.                            \tag{N3}
\]

Its inverse in(N2) is a compact, explicit null-divisor arc entirely in T. The SAME actual two-phase full source fields and every derivative are holomorphic on a neighborhood of the entire arc. This genuinely leaves the restricted M_epsilon collar; its separated divisor pieces need not stay separated in the larger paid source domain. The thin-collar obstruction therefore cannot be used against these arcs.

This assertion is source connectivity, not target continuation or a root-lifted closed cycle. For example, along such an arc a normal meridian q=r exp(i theta), 0<=theta<=2pi, winds once. Its square root changes sign. A doubled meridian lifts closed but has projection multiplicity two. A one-turn lifted strip retains opposite-root edges along the arc. Opposite intersection signs do not erase those edges or the winding of new handles.

## 3. Global root cover at the endpoint and on an ambient post-contact wedge

First at Y_* the q-preserving homotopy

\[
 (a,b,s)\longmapsto
 \left(a+(1-\lambda^2){s^2\over b},b,\lambda s\right),
 \qquad0\le\lambda\le1                                    \tag{N4}
\]

stays in T. To verify this write b=x+iy, s=u+iv, x>0. The exact identity

\[
 \Re(s^2/b)+v^2/x={(xu+yv)^2\over x|b|^2}\ge0
\]

shows, in coordinates (q,b,s), that the tube condition is

\[
 a0+\Re(q/b)>\Re(s^2/b)+(\Im s)^2/x.
\]

The right side is multiplied by lambda squared. On the ramified cover w^2=q the homotopy fixes w. At s=0 choose the holomorphic square root of b on Re b>0 and set Z=w/sqrt(b). The remaining domain is

\[
 \Re(Z^2)>-a0,\qquad \Re b>0.                              \tag{N5}
\]

The Z domain is star shaped about zero: scaling Z by mu in[0,1] preserves the strict inequality. Contract it to zero and then b within its right half-plane. This gives an explicit contraction of the COMPLETE ramified root cover, including w=0. The cover is smooth because partial_a q=b never vanishes. On deleting w=0, the same retraction gives the punctured Z domain times a half-plane, with its meridian winding retained. Contractibility of the completed cover alone is not yet a statement about a meromorphic period.

Now let an actual target be Y=(A_t,B_t,S_t), with

\[
                    \Re A_t>0,\qquad t_0=\Re B_t<0.          \tag{N6}
\]

These are OPEN ambient conditions; S_t is arbitrary. Set

\[
 B=b-B_t,\quad x=\Re b>0,\quad X=\Re B=x-t_0>0,
 \quad u=s-S_t,\quad v_0=\Im S_t,
 \quad q=(a-A_t)B+u^2.
\]

The source tube condition becomes

\[
 \Re A_t+\Re(q/B)>Q(u),\qquad
 Q(u)=\Re(u^2/B)+{(\Im u+v_0)^2\over x}.                  \tag{N7}
\]

For B=X+iY0 the real matrix of the quadratic part of Q is

\[
 \begin{pmatrix}X/|B|^2&Y0/|B|^2\\
 Y0/|B|^2&1/x-X/|B|^2\end{pmatrix},\qquad
 \det={-t_0\over x|B|^2}>0.
\]

It is positive definite. Direct differentiation gives its unique affine minimizer and value,

\[
 u_*(b)=i v_0 B/t_0,\qquad Q(u_*)=v_0^2/t_0,
 \quad Q(u)=Q_{quad}(u-u_*)+v_0^2/t_0.                     \tag{N8}
\]

Set s_lambda=S_t+u_*+lambda(u-u_*), keep b and q fixed, and set
a_lambda=A_t+[q-(s_lambda-S_t)^2]/B. Equations(N7)-(N8) prove that this entire homotopy remains in the ACTUAL T. At lambda=0, Z=w/sqrt(B) gives

\[
 \Re(Z^2)>-A_{eff},\qquad
 A_{eff}=\Re A_t-v_0^2/t_0>0,
 \quad\Re b>0.                                             \tag{N9}
\]

The same explicit contraction works. This proves completed-root-cover contractibility for every target in the ambient wedge(N6), using actual source data everywhere. It is not a target-field domain assertion.

For S_t=0 the same proof extends to Re B_t=0 by the positive-semidefinite quadratic in(N7), including the endpoint. No claim for arbitrary S_t on that limiting boundary is needed.

The actual fixed-t Q branch is also checked, rather than inferred from the proposed strip. In the notation of ACTUAL_Q_TRANSPORT set B_Q=B_*+tau, x=x(B_Q,0), and

\[
 A_t=x-r+B_Q,\qquad B_t=x-r-B_Q,\qquad S_t=0.
\]

At tau=0, Re(x'-1)=-H'(B_*)/P_x(Y_*)<0. Hence Re A_t>0 and Re B_t<0 for all sufficiently small positive tau. These targets still lie in the OLD G. Their membership in(N6) does not make them new arrivals or give any farther interval automatically.

## 4. Complete global Green primitive, with all root sides

Fix a target in(N6), or the endpoint. On the whole source tube use (q,b,u), B=b-B_t, and the actual field

\[
 E(q,b,u)=e_\sigma\left(A_t+{q-u^2\over B},b,S_t+u\right),
 \qquad \alpha={u\over B}db-du,
 \quad c=\sigma i\kappa,\quad \Phi={e^{cw}\over4\pi w}.
\]

Every derivative of E below holds q and the other displayed source coordinates fixed. All these functions are holomorphic on the lifted source domain; they are not free complex densities. The two-term form, with the same orientation as FULL_GREEN_PERIODS, is

\[
 \eta=\Phi\,\iota_{\nabla e}\mathrm{vol}
              -e\,\iota_{\nabla\Phi}\mathrm{vol}.
\]

A direct coordinate calculation, using vol=J0 da wedge db wedge du, gives

\[
 \iota_{\nabla q}\mathrm{vol}
 =J0\left[{4q\over B}db\wedge du+2dq\wedge\alpha\right],
\]
\[
 \iota_{\nabla e}\mathrm{vol}
 =J0\left[\left(2E_b+{2uE_u\over B}+{4qE_q\over B}\right)
 db\wedge du+dq\wedge\left({E_u\over B}db+2E_q\alpha\right)\right].
                                                               \tag{N10}
\]

Substitution of dq=2w dw gives the GLOBAL identity

\[
 \boxed{\eta=d\beta+\mathcal H},\qquad
 \beta=-{J0\,E e^{cw}\over2\pi w}\alpha,                     \tag{N11}
\]
\[
 \mathcal H={J0 e^{cw}\over2\pi}
 \left\{dw\wedge\left({E_u\over B}db+4E_q\alpha\right)
       +{2wE_q-cE\over B}db\wedge du\right\}.                \tag{N12}
\]

This includes both actual Green terms. One way to check every factor is to use h=u/B: vol=J0 dq wedge db wedge dh. If F(q,b,h)=E(q,b,Bh), then beta=-i B F exp(cw)dh/(4pi w) and

\[
 \mathcal H={e^{cw}\over4\pi}
 [4iB F_q\,dw\wedge dh-i(2wF_q-cF)db\wedge dh
                    -iF_h B^{-2}dw\wedge db].               \tag{N13}
\]

Differentiating this beta and comparing the three ordered wedge coefficients reproduces eta exactly. In particular the possible 1/w tangential term cancels; omitting the value term in Green would destroy that cancellation.

The form H is holomorphic even at w=0. Off the divisor d eta=0 by (Delta+kappa squared)e=0 and the same kernel equation; hence d H=0 there and everywhere by its holomorphic extension. Beta is GLOBAL on w!=0 because B never vanishes and E has the single actual source label. There are no unpaid coordinate seams in this particular chart. Root sides have NOT disappeared: with deck map tau(w)=-w,

\[
 \beta-\tau^*\beta=-{J0 E\cos(\kappa w)\over\pi w}\alpha.
                                                               \tag{N14}
\]

This term must remain on any cut chain whose two edges are not identified on the same lifted sheet.

For a compact genuinely CLOSED lifted two-cycle Z in T with w!=0, Stokes on its triangulation gives integral_Z d beta=0. Contract Z in the completed root cover using section3. The contraction is compact and H is smooth and closed throughout, so Stokes on that homotopy gives integral_Z H=0. Consequently

\[
                         \int_Z\eta_\sigma=0.               \tag{N15}
\]

No meromorphic form was integrated through its pole in this proof. Only H crosses w=0, after the exact beta contribution was paid on the closed lift. For an open chain C the formula is instead integral_C eta=integral_boundaryC beta+integral_C H. A chain crossing the branch set requires its actual punctures, limits and primitive boundary terms; it is not covered by declaring its projection closed. A D cap outside T is not covered either. Thus(N15) cannot erase the old nonzero -C_E q_D compensation.

## 5. Apply the result to the ACTUAL source surgery

This step fixes the relative Cauchy class, rather than merely supplying a static null arc. Let Omega_epsilon be the real convex body bounded by the actual Gamma_epsilon. Convexity here belongs to the fixed polynomial level, not to D. A is strictly inside Omega_epsilon. Put

\[
 d_A=\operatorname{dist}(A,\Gamma_\epsilon)>0,
 \qquad0<h<d_A^2/(4B_*),
\]

and also choose h smaller than the maximum n coordinate on that body. Write v_n=(v-A) dot n. For every real v outside Omega_epsilon with v_n<=h,

\[
 \Re q(Y_*,v)=|v-A|^2-2B_*v_n
                    \ge d_A^2-2B_*h>d_A^2/2.                \tag{N16}
\]

Thus the entire left source piece Gamma^-={v in Gamma_epsilon:v_n<=h} has its original principal roots, and ALL divisor intersections on Gamma_epsilon lie in the strict paid tube v_n>h. Its boundary is the actual smooth level section C_h; strict convexity and the interior height ensure transversality. No source in solid has been used.

Choose a fixed real sphere S_R centered at A, enclosing K and hence Omega_epsilon, with R>2B_* and with a strict kernel gap on S_R. Increase R if necessary. Split it into S_R^- and S_R^+ by v_n=h, and let A_h be the planar annulus at that height between Gamma_epsilon and S_R. All of A_h and S_R^+ lie in T. Define the real exterior-fluid region

\[
 W=(B_R(A)\setminus\overline{\Omega_\epsilon})\cap\{v_n<h\}.
\]

Its oriented boundary is S_R^- - Gamma^- + A_h, with A_h oriented by +n. By(N16) the whole closed W has a positive real q gap. On the sphere use R>|Re(Y-A)|+|Im(Y-A)|. More explicitly, put c0=min(d_A squared-2B_*h,R squared-2B_*R)>0 and M=R+sqrt(2)B_*. The Hermitian bound |q(Y,v)-q(Y_*,v)|<=2M|Y-Y_*|+|Y-Y_*| squared on these real compact pieces shows that

\[
 V=B_{\mathbb C^3}(Y_*,\eta_0),\qquad
 0<\eta_0<\min(R_g/4,1,c0/[8(M+1)])
\]

is an ACTUAL full target ball on which the gaps persist. It is deliberately inside the old G. All fields and both traces on every face are the original ones in real exterior fluid, with their paid complex neighborhoods.

The finite chain

\[
 C_{out}=S_R^+-A_h,\qquad Z_{out}=\Gamma^-+C_{out}           \tag{N17}
\]

has a CLOSED original root lift for every Y in V. Each face and every rim is included. Green on W gives

\[
 \int_{\Gamma^-}\eta=\int_{S_R^-}\eta+\int_{A_h}\eta,
 \qquad\int_{Z_{out}}\eta=\int_{S_R}\eta=p_\sigma(Y).       \tag{N18}
\]

The last equality uses the already proved full plane/radiation calibration(G19), with the same sharp sign. It can also be checked on a real exterior-D open set inside S_R and extended by the positive kernel gap. This is a concrete source construction with complete traces, finite support, a closed root lift, and an open target domain.

Now let C be ANY compact finite lifted two-chain, avoiding q=0, supported entirely in the paid T, whose lifted boundary is exactly that of C_out. This requires the ORIGINAL root label on C_h, not merely equality of projected boundaries. No assumption that C is a graph, disk, or handle-free surface is made. For each Y in V satisfying(N6),

\[
 C-C_{out}\text{ is a genuinely closed lifted tube cycle},
 \qquad\int_{\Gamma^-+C}\eta_\sigma=p_\sigma(Y).             \tag{N19}
\]

The first assertion is the COMPLETE boundary test; the second is(N15)+(N18). Thus every arc surgery which actually closes in this relative class has an exactly computed period, not a guessed small period. If its root seams do not close, (N14) and the remaining faces stay outside(N19). Pairwise cancellation of projected intersection numbers alone does not satisfy its premise.

This also settles a static endpoint surgery as a possible initial FULL germ. Given any such compact C at Y_*, let m_C be the positive minimum of |q(Y_*,v)| on its projection together with Gamma^-, and let M_C be the maximum of |Y_*-v| there. Take a positive radius smaller than eta0, 1 and m_C/[8(M_C+1)]. On the resulting full target ball V_C, |q(Y,v)/q(Y_*,v)-1|<1/2. Thus the ORIGINAL root at each lifted source point extends by the unique square root of this ratio near one. This pays every source overlap and boundary root, without a fresh branch selection. The compact two-term integral is holomorphic on V_C. Along the fixed boundary C_h these roots match the principal roots. Equation(N19) holds on the nonempty ambient open wedge V_C intersect{Re A_t>0,Re B_t<0}. The ordinary holomorphic identity theorem then gives

\[
             \int_{\Gamma^-+C}\eta_\sigma=p_\sigma
             \quad\hbox{as a FULL germ at }Y_*.              \tag{N20}
\]

Accordingly the exterior expression p_sigma minus this period is the identically zero ambient germ. The actual original U_sigma is not the identically zero germ: its match into T and then the physical exterior would contradict the original nonzero unit plane and matching radiation. Therefore NO complete compact tube cap in this specific relative class represents the original full germ, although its value on the old Q patch is zero. This is a full-germ exclusion on an open ambient target set, not a slice-only or pointwise test.

This conclusion is broader than checking one outer sphere, because it compares EVERY compact properly root-lifted cap with this prescribed actual boundary and tube support. It is narrower than excluding arbitrary transported source systems. It uses the new global root-cover/Green calculation; the outer sphere value itself is explicitly reused, not claimed new.

## 6. Target transport and the precise omitted Cauchy face

The difference has an exact calibration on the known G. At any Y there, choose a sufficiently small complex-translated real sphere Sigma_{Y,r}={Y+r omega:omega in S^2} whose neighborhood is inside G, with the original positive radial root. Its complete outward Green pairing is

\[
                   \int_{\Sigma_{Y,r}}\eta[U_\sigma]
                         =U_\sigma(Y).                     \tag{N21}
\]

Consequently Z_out - Sigma_{Y,r} has period p_sigma-U_sigma, the one required by the original exterior representation. The source face in(N21) carries the actual full U and its normal trace, including its normal germ on Q. It cannot be replaced by a zero Dirichlet value. For post-contact targets Re B_t<0, that entire small sphere cannot lie in T: at least its source b coordinates have nonpositive real part. It is a concrete component outside the zero-period class(N15), paid locally by G.

The initial imaginary-contraction path Y_lambda=A+B_*n+i lambda B_*t illustrates the class change precisely. For lambda<1 the target is itself in T, with a_target=B_*(1+lambda), b_target=B_*(1-lambda)>0. Its critical source v=Y_lambda is then in T, and the denominator b-b_target used in(N10)-(N12) vanishes at an actual interior source coordinate. Thus the global regularization and contraction proved for(N6) cannot be carried through that pre-contact family by the same chart. The Cauchy sphere about Y_lambda has the ordinary nonzero field pairing. At lambda=1 the critical source reaches the tube boundary; a family of spheres kept inside T must lose its uniform radius/clearance. This explains how a static post-contact cap can lose the initial Cauchy class. It does not assert a singularity of the actual field: G already supplies its regular continuation across the event.

Using G restores the old germ, exactly as(N21) shows. It does not give actual traces on an analogous face at an unpaid middle target. A1 and the paid leaf neighborhoods remain available if an actual full face fits inside them and their labels match; they have not been ruled out. However no chain with the necessary retained Cauchy class has been placed there along an interval outside ALL the old zero domains. Formula(N1), the full A0 condition, and actual component labels remain the required tests. A surrounding new source face with known traces could itself be a useful Hartogs/Cauchy entrance, but no such full face outside the old atlas has been exhibited here.

## 7. New information, first failed implications, and one open arrow

New calculations in this convergence are: the actual paid divisor arcs(N2)-(N3); the full ramified tube contractions at the endpoint and ambient post-contact wedge(N4)-(N9); the global two-term primitive including all root sides(N10)-(N15); and their use in the actual relative cap comparison(N16)-(N20). They pay exact zero for a specified COMPLETE closed-tube-period class and prove that the tested static tube surgeries cannot carry the original full initial germ. They do not put an arriving correction into that class.

Reused inputs are: the original A0/A1/G/leaf data and their overlap labels; the original plane and full sharp Green/radiation foundation; the actual analytic level and its finite intersections; the full outer-sphere value; the Cauchy-face identity; and the mandatory nonzero -C_E q_D contact calibration. The new A1 distance formula merely makes the old membership test explicit.

The first false inference in this branch would have been: opposite intersection signs plus paid divisor connectivity give a matched original source-cycle transport. Its repair first retains meridian/handle root winding, then computes the COMPLETE closed periods. Even after closed lifting is paid, (N20) shows that the resulting tested cap class has lost the required Cauchy germ. A second false inference would extend the global beta through the pre-contact critical source where B=b-B_t=0; section6 explicitly rejects it. The earlier material-penetration-as-unknown-solid-data claim remains withdrawn, and no thin-collar obstruction is promoted to a field singularity or a larger-domain obstruction.

Exactly one first MAIN unpaid arrow remains: construct a matched continuation of the original same-Q FULL germ through a specified useful middle portion outside the complete old zero atlas, retaining its Cauchy class with actual traces and every root/side contribution on all required source pieces. The arcs and complete tube-cap comparison have been tested; they do not supply that missing class. No different executable complete source history is specified by the present inputs. This is a route assessment, not a theorem that no alternative source history or envelope extension exists.

No target in a genuinely new middle interval, no actual arriving R estimate, and no original-pair exclusion is claimed. In particular(N15) does not set R=0, nor erase a D cap, an unpaired side, or a G Cauchy face. The strict balanced-target budget remains unpaid downstream. All original CB quantifiers, phases, walls, hidden fluid, modes, resonance kernels and the two distinct kinds of labels remain unchanged.

## Dependencies and reproduction

Read completely for this convergence: coordinator inputs010-014; the review003 ACTUAL_RESPONSE and ACCEPTANCE; C145003 and015; the previously supplied full physical foundation and the actual endpoint/leaf carrying texts at the uses recorded in DEPENDENCIES.md. Coordinator inputs are author proposals, not acceptance. The ordinary workspace direct-proving and identify-key-failures procedures were used without calling any refused memory/search service or spawning a role.

Reproduce(N1) by orthogonal projection, (N2)-(N3) by the displayed inverse coordinates, and (N8) by differentiating the positive quadratic. Check(N10)-(N13) by the two-term Green identity in the oriented frame. In(N15) apply Stokes to beta only off its pole and to H across the completed cover. For(N18)-(N20), check the three oriented faces of W and the exact lifted boundary equality before using(N15). This last equality, not a projected intersection count, is the indispensable cycle membership test. All arguments are analytic; there are no floating scattering computations, optimization or parameter scans.


# Complete dependency: data/c149.refs/COORDINATOR_CUT_FINITE_001.md
SHA256: 7aaf0c081a5ce86ff1ef445a8182f585ffe0eafd63ebaa43ed426360a4f0abb0
Consumed scope: Full elementary circular-section coefficient argument, used only to ensure q is not constant on a plane-section oval and a regular new seam can be selected. Its standalone bound is not the outcome.

# Coordinator actual cut calculation 001

AUTHOR_RESEARCH / intermediate input only. Not independently accepted; not a finite source history or arrival theorem. No generic transversality assumption.

## Exact statement
For any Y=X+iI in the SAME quartic Q, and 0<lambda<1, the real source incidence set on Gamma_lambda is finite, with at most eight distinct points if I!=0. For I=0 it is empty. Multiplicities, coalescing endpoints, closed negative-cut components and all source/root labels must still be retained.

## Complete direct argument
Real incidence q=(Y-Z)^2=0 is equivalent to Z lying on the real circle
Z=X+R(e cos(theta)+g sin(theta)), R=|I|>0,
where e,g are any real orthonormal basis of I-perp. Substitution into P(Z)+lambda is a real trigonometric polynomial of degree at most four. Unless it is identically zero, multiplication by exp(4i theta) gives a nonzero polynomial of degree at most eight, proving the root count including multiplicity.

Here identical zero is impossible, as follows. Put w=e-i g; then sum w_j^2=0 and |w_j|^2=1-n_j^2 for n=I/R. Its fourth Fourier coefficient is R^4 sum w_j^4/16. If zero, the three values u_j=w_j^2 satisfy sum u_j=sum u_j^2=0, hence are a nonzero common multiple of the three cube roots of unity. They have equal modulus. Since sum |w_j|^2=2, each |w_j|^2=2/3, and n_j^2=1/3. A signed coordinate permutation preserving P reduces n to (1,1,1)/sqrt(3). A harmless rotation of the in-plane basis changes only the Fourier phase, so w can be taken as sqrt(2/3)*(1,omega,omega^2), omega=exp(2pi i/3).

The third Fourier coefficient is (R^3/2) sum X_j w_j^3. Since w_j^3 are equal nonzero numbers, its vanishing forces X1+X2+X3=0. In the second Fourier coefficient the quadratic term is zero because sum w_j^2=0; the pure quartic term is zero because |w_j|^2=2/3 is constant and sum w_j^2=0. Its remaining value is (3R^2/2) sum X_j^2 w_j^2. For real X its vanishing forces X1^2=X2^2=X3^2. Three real numbers of equal absolute value with zero sum must all vanish. Thus X=0.

For u in the plane u1+u2+u3=0, the identity sum u_j^4=(sum u_j^2)^2/2 gives the circle value P=R^4/2+R^2-1. However Y=iRn in Q requires R^4/3-R^2-1=0, so R^2=(3+sqrt(21))/2>3 and the circle value is strictly positive. It cannot equal -lambda<0. This contradicts the supposed identically-zero restriction. Signed permutations did not change Q or Gamma_lambda and did not replace the original target direction.

For I=0, q=0 implies Z=Y real; P(Y)=0 and P(Z)=-lambda cannot both hold.

## Exact limits
This argument supplies a finite contact bound for every actual Q target, not a complete cut/surgery. The negative cut on the real plane slice can include a CLOSED component with no endpoints. For example purely imaginary diagonal targets have a large characteristic circle and the whole interior slice can have negative q. Tangencies and repeated roots are retained. No uniform minimum distance, target window radius, source cap, root-cover filling, physical-density nonzero constraint, or new old-atlas exit follows. The actual family may change contact type; its finite parameter stratification would need proof for the chosen original gamma.

Use this only to make the concrete complete cut calculation less generic. It is not an appropriate stand-alone main outcome for C149.


# Complete dependency: data/c149.refs/COORDINATOR_WALL_EDGE_RETRACTION_004.md
SHA256: bd065e6bfe33beaca7f579f8eade65dbd29ef2a3ed44f22d9abe1d734bf0110f
Consumed scope: Complete local inverse coordinate and q-preserving wall retraction, independently reconstructed in E1-E2 for all endpoints including real multiple roots.

# Concrete endpoint-edge retraction within the same source-history attempt

AUTHOR_RESEARCH, unreviewed. This addresses the specific open inner-wall edge of live section 6, not a global-cycle or period theorem. Complete Green beta/H terms and any remaining cycle charge stay present.

At Y*=X*+i b t, any REAL q=0 source Z on Gamma_mu (mu=0,lambda) has xi=0 and
2b h=|Z-A|^2. Since A is strictly inside the enclosed sublevel body, its distance to either real wall is positive; hence every such source has h>0 and is in old T with actual full source fields. The entire finite incidence set has a uniform positive T clearance. Its finiteness here follows directly from the rational circle substitution (degree <=8, nonzero leading coefficient P(A)+mu<0); all multiple real roots remain included.

The holomorphic covectors dq and dP are COMPLEX-linearly independent at EVERY such real incidence, regardless of real cut tangency. If dependent, Y*-Z=c gradP(Z); gradP(Z) is real nonzero and q=c^2 |gradP(Z)|^2=0 forces c=0, impossible since Im Y* !=0. Choose a linear coordinate L so v -> (q(v),P(v)+mu,L(v)) has nonzero Jacobian. The holomorphic inverse supplies actual local coordinates in the previously paid complex T collar. A finite cover of all incidences gives uniform small source charts. No finite Taylor approximation or independent source data is involved.

For a sufficiently small FIXED positive seam parameter e, every real wall endpoint v_e at q=-e^2 is in one of those charts. One may choose e avoiding the finitely many critical values of q along the compact real plane-section oval, without deleting any original q=0 degeneracy. Here the plane passes through the interior point A, so the section is a smooth real-analytic strictly convex oval. q is nonconstant on it: a whole q-level circle centered at X* could not lie in the real quartic level (the Fourier circular-section argument forces its center to be 0, while X* !=0). Its derivative therefore has finitely many zeros. This regularizes only the NEW already-nonzero seam. If avoiding this choice, retain the corresponding finite corner chains explicitly instead.

Take the candidate half-turn connector v_conn(phi) from live section 6, r=e exp(i phi), pi/2<=phi<=3pi/2, q=r^2, at fixed (b_N,s). It differs from v_e by O(e^2/h), has the real v_e at both ends, and lies in the paid T chart for small e. Express it in the above actual coordinates as (q_phi,p_phi,L_phi). Define
 v(phi,tau)=coordinate_inverse(q_phi,(1-tau)*p_phi,L_phi), 0<=tau<=1.
Its tau=0 side is the connector; its tau=1 side lies on the COMPLEXIFIED actual wall P=-mu; at phi endpoints p_phi=0, so those sides are fixed and degenerate. q remains r^2 EXACTLY throughout, with |q|=e^2; r=e exp(i phi) is the same actual lift, not a phase switch. Thus this is a finite root-preserving two-patch replacing the unanchored connector endpoint curve by a true wall curve. The boundary identity is exact. Every U_sigma and derivative comes from the pre-existing T chart. On an ambient target ball of radius <=e^2/[16(M+1)] (further restricted by source neighborhoods), the frozen patches inherit roots by the near-one ratio, so this is a full-window edge operation, not just a center-point manipulation.

Apply the operation at every inner and outer seam endpoint, with orientations carried from the actual bank boundary. For closed cut components there are no vertical endpoints to patch; keep the full closed component and its half-turn tube. This closes the particular connector-to-wall mismatch locally even when original real incidence roots were multiple. It does NOT assert that the resulting wall-bank loops bound desired global caps, that their Green periods vanish, or that the effective p-U class is preserved automatically.

On the complexified OUTER wall within its original zero collar, U_sigma=0 so the beta value term vanishes, but the full H integral/normal data are retained. On the INNER wall U_sigma generally does not vanish and its actual beta difference is retained. Any remaining compact pure-T cap comparison must obey the exact old C146/C147 period obstruction; no q=-e^2 edge is renamed zero. The remaining genuinely global cycle charge or non-T source face must be explicit before this becomes a complete history. Passing a local edge operation alone is not new middle arrival.

