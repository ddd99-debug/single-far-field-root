# The remaining regular-source column, fully specified

AUTHOR_UNVERIFIED continuation note. This is not part of the frozen
formal theorem and not an additional native submission object.

Keep exactly the original pair and hypotheses of CONTINUING_PHYSICAL.md.
Let F_j(theta;omega) be the mathematically defined FF4 kernel of the
outgoing sound-soft problem for the given obstacle D_j at the fixed k,
and let mathcal F_j g(theta)=integral_S2 F_j(theta;omega)g(omega)domega.
This is a comparison operator defined by the walls, not newly measured
data. Its column at d is the given physical F_j(.;d). Under the assumed
matching plane write this common column as F, and put
K=mathcal F_1-mathcal F_2. The equality K delta_d=0 is the given data.

There is an exact identity, with no commutativity assumption:

    K F=(mathcal F_1 mathcal F_2-mathcal F_2 mathcal F_1)delta_d. (C1)

Both inner columns on the right are the SAME original F. If the source
classification in CONTINUING_PHYSICAL.md is proved, its zero regular
kernel implies K F!=0, since F is smooth and nonzero. Thus automatic
commutation on this particular column would contradict the remaining
pair. Formula (C1) does not show such commutation. It agrees with the
main's exposed MAIN08 advice; the displayed identity is reconstructed
here directly from K delta_d=0 rather than used as an accepted premise.

The entire input corresponding to this particular column has a complete
original-source expression. For either j let

    S_(j,I)q(x)=integral_Gamma_j sin(k|x-y|)q(y)/(4pi|x-y|)dS_y.

The kernel is entire in real x, including its removable diagonal value.
The source convention F(omega)=-integral exp(-ik omega.y)q_j(y)dS_y
and the elementary sphere integral give

    H_F(x)=integral_S2 F(omega)exp(ik omega.x)domega
                       =-(16pi^2/k)S_(j,I)q_j(x),        (C2)

on the whole R^3, with the same H_F for j=1,2. The density q_j here is
the complete original normal source, not an arbitrarily chosen layer
function. This uses only the given full original F and does not identify
the physical U_j through material.

Let Lambda_j be the outgoing Dirichlet-to-Neumann map on the whole
Gamma_j with material-outward normal. The complete sources for the
mathematical input H_F are

    q_j[F]=(partial_nu_j-Lambda_j)H_F|Gamma_j
           =-(16pi^2/k)(partial_nu_j-Lambda_j)S_(j,I)q_j,  (C3)
    (K F)(theta)=
      -integral_Gamma_1 exp(-ik theta.y)q_1[F](y)dS_y
      +integral_Gamma_2 exp(-ik theta.y)q_2[F](y)dS_y.     (C4)

The normal derivative in (C3) is that of the entire sine-kernel field;
there is no jump or deleted resonant component. Lambda_j is the actual
complete own-exterior outgoing map, with no interior layer inverse.
Equations (C2)--(C4) retain every original source and full complementary
response. They do not permit replacing q_j[F] by q_j or conjugate(q_j).

Paid implication in the proposed two-root classification:

    original matching unit plane -> complete formulas (C2)--(C4)
       and K F!=0.

The missing original-source arrow is K F=0, or any other contradiction
to the explicitly retained response in (C3). Equality of the original
one column does not supply it. Individual normality/unitarity of the
two scattering operators does not itself assert that two different
operators commute. No such assertion is used or promoted to a fact.

The common-symmetry consumer in CONTINUING_PHYSICAL.md supplies a
different exact extra common input and already closes that scoped
case. For a pair with no symmetry moving d, (C3)--(C4) is a concrete
remaining quantity for a future Green/Calderon calculation. This note
does not turn its definition into a new exclusion.
