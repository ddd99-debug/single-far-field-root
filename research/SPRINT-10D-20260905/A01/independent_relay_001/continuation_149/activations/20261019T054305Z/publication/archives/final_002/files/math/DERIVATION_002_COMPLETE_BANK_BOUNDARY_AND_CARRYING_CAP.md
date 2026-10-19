# Complete truncated-bank boundary and the actual retained carrying cap

SCOPED NATIVE CORRECT exactly as embedded in review_002 A-C. This was
after freezing review_001 and is not part of that earlier packet. This is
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
unchanged; the exact E1-E10 mechanism is now covered by review_002.
Subsequent full-range applications remain unreviewed.
