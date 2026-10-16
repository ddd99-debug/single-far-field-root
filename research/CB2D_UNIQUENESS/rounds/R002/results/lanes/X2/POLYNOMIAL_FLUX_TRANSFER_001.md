# X2: complete-cell transfer for the entire polynomial radiation family

RH_MODE=RETHLAS_ONLY. R002 author X2. This is an exact method obstruction, not exclusion of the nonnested branch.

## Statement and hypotheses

Use the full original same-data hypotheses and the R001 complete-cell/envelope reduction. Let P,Q be arbitrary complex constant-coefficient differential polynomials, with symbols p(theta)=P(ik theta), q(theta)=Q(ik theta). The only incident field remains the coefficient-one plane wave in direction d. Applying these operators to a field is a mathematical test, not a new measured illumination.

For a field U on the fluid side of a closed wall Gamma with material-to-fluid normal nu, define the Hermitian boundary flux

B_Gamma(P,Q;U)=(1/(2i)) integral_Gamma
 [partial_nu(PU) conjugate(QU)-PU conjugate(partial_nu(QU))] ds.           (1)

On the envelope this is the sum of actual arc traces. At the finite switches use their limiting actual jets. All derivatives are bounded near each switch because they are derivatives of an original smooth-wall field; the common E jets agree.

Then for each original wall and for the envelope,

B_Gamma(P,Q;U)
 =(1/(8 pi)) integral_S1
 [p(theta) conjugate(q(theta))-p(d) conjugate(q(d))] |F(theta)|^2 dtheta. (2)

Moreover, the equalities of (2) between the two original walls and the envelope are already consequences of the homogeneous Green identity on every complete Q_j component. They contribute no independent signed defect at any switching vertex or hidden interface.

## Proof of the radiation formula

First take P=Q. The incident part of PU is p(d) times the original p, and its outgoing part has far field p(theta)F(theta). The outgoing/outgoing contribution to the radial flux is ||p F||_2^2/(8 pi). The incident/incident net flux is zero. The incident/outgoing interference, computed by the full J/H Wronskian or by its leading stationary phase at theta=d, is
-|p(d)|^2 Im F(d).
The optical theorem for the original coefficient-one field is Im F(d)=||F||_2^2/(8 pi). Thus the quadratic formula is (2). Complex polarization gives (2) for P,Q.

This uses the actual normalization and keeps the complete angular source. When P(ikd)=0, PU is outgoing, and (2) is the usual positive outgoing norm or Gram form. For general P, the subtracted incident contribution in (2) must not be omitted.

## Proof of full-graph transfer

On any complete component V of Q_j, both P U_j and Q U_j solve the homogeneous Helmholtz equation. Their mixed Green flux across the whole boundary of V is zero. Delete small disks about the finitely many exposed switches if using classical Green; bounded actual jets make the additional arc contributions tend to zero. Alternatively use weak traces.

On original-wall portions, the outward normal of V is -nu_j. On envelope portions, it is nu_*, and all the derivatives appearing in (1) equal the common E derivatives. Summing all complete cells gives

B_boundaryOmega(P,Q;U_*)-B_Gammaj(P,Q;U_j)=0.                           (3)

No hidden fluid was excised: each is inside the relevant Q_j, with its own U_j. Its boundary is not an additional boundary in this calculation. Equation (3) includes all original-wall hidden arcs with their actual jets. Thus the radiation equality does not impose a further relation on the complete system.

## Explicit source-direction member

Take A=partial_d-ik and choose on an original wall the counterclockwise tangent tau=J nu, signed curvature defined by partial_s tau=-curvature nu, and q_D=partial_nu U. Put a=d dot nu and b=d dot tau. Since U=0,

AU=a q_D,
partial_nu(AU)=-a curvature q_D+b partial_s q_D-ik q_D.

Therefore the source-specific formula is

integral_Gamma [a b Im((partial_s q_D) conjugate(q_D))
                 -k a |q_D|^2] ds
  =(k^2/(8 pi)) integral_S1 (1-d dot theta)^2 |F(theta)|^2 dtheta.        (4)

On a complete cell the same boundary expression is zero. Reversing the normal and tangent reverses its sign, as required by (3). The positive far-field side is therefore transferred exactly from the envelope to either original wall. No strict positive switching defect remains.

Also, for phi=U_j|_V one has integral_V Im(conjugate(phi) partial_d phi)=0 because its current is divergence-free and phi=0 on the whole boundary. Hence
||A phi||_2^2=||partial_d phi||_2^2+k^2||phi||_2^2>0.
This positive bulk norm is not the boundary radiation flux in (4); confusing them would be the first false line.

## Scope and first unpaid implication

The result does not claim that polynomial differential tests are useless in every possible argument. It proves only that their ordinary radiation flux/Gram identities, even for the entire untruncated polynomial family, are accounted for by complete-cell Green transfer. Positivity by itself yields no X2 contradiction. The amplitude anchor is retained in the derivation of (2), while pure annihilator tests alone remove it.

The first unpaid implication would be an additional estimate linking those transferred boundary forms to a strictly positive quantity that vanishes for a realized whole graph. No such estimate is established here.

Reproduction: use the exact circular Wronskians from FREQUENCY_DEFECT_001.md, polarize the quadratic flux, sum Green on the complete Q_j, and check the explicit wall Hessian calculation in (4). No numerical, physical-counterexample, or whole-problem verifier claim is made.

Terminal verdict: CHECKPOINT.

