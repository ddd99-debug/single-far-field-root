In $\mathbb R^3$ let $A$ be a bounded connected material, a nonempty open set with compact connected embedded one-sided $C^\infty$ wall and connected own exterior $G_A$. Let $M(x,y,z)=(-x,y,z)$, $B=MA$ and assume that $G_A$ splits exactly into the open connected room $Q=B\setminus\bar A$ in $x<0$, the connected exterior $E$ of the envelope $\mathrm{int}\,\overline{A\cup B}$, and their open interface $\Sigma$. The other face of $Q$ is $I=\partial A\cap B$. The two faces on $E$ are $\Sigma,M\Sigma$, the two on $\partial A$ are $I,M\Sigma$. The indicated faces are smooth up to the one common circular right-angle rim. Use only $p=e^{iz}$, coefficient one, with $(\Delta+1)U=0$, full zero Dirichlet trace and Sommerfeld outgoing scattered part on each exterior, writing $Z$ for the actual exterior total on $E$. On $\Sigma$ let $q=\partial_\nu Z$ from $E$ in the direction out of $Q$, and $g=(\Re q,\Im q)$. 
Use the incident direction $e_z$ as above. Include the stated scaling to arbitrary frequency and direction. 
Use the same one-room model for two actual chambers of one fixed envelope. Prove Theorem RR below. In addition check PD included here for its notation and actual pressure continuation argument. RR uses PD2–4 locally only, with its own local positive graph assumption. Check the inhomogeneous frequency lemma, the restriction to retained scales and the comparison of two deformed inverses on shrinking boxes. No existence of a matching geometry asserted.
# Relative price at one point of the fixed rim

## RR1. A restriction on where a paid descent must act

Use PD1 with the following localized analytic assumption. The open face $\Sigma$ is connected and analytic. Use the circular chart and $y=b(\theta-\theta_0)$ about a single point of the rim. Write the graph on the positive arm as $H(z,y)$. We need
$$
  0<|z|<d,\quad \Re z>D|z|^2,\quad
  |\Re y|<d,\quad |\Im y|<c\Re z,
 \qquad H(z,y)=a_2(y)z^2+O(|z|^3) .                         \tag{RR.1}
$$
Use joint holomorphy there, with $a_2$ analytic near zero. The cubic bound in PD is an instance. We use no bounds on complex arguments of the buried arms. Consider two rooms of this **same** envelope, with buried graphs $u=H_i(-Y,y)$, $Y\ge0$, $i=1,2$ in the reflected coordinates of PD, so $a=-Y$ on the parameter line of this graph. Let $v_i$ be any real Dirichlet solution of $(\Delta+1)v_i=0$ on its room, smooth up to the respective quadrant near this point. Write $B_i$ for its conormal on $\Sigma$, normal into the exterior. Suppose
$$
                   j^\infty_{(0,0)}(B_1-B_2)=0.                \tag{RR.2}
$$
The notation means all mixed derivatives in $u,y$ on that closed face. For the **difference only**, put
$$
  h(Y,y)=H_1(-Y,y)-H_2(-Y,y),\qquad
  m(s)=\sup_{Y\ge0,\ Y+|y|\le s}|h(Y,y)|.
$$
For every integer $N\ge 1$ and a small fixed $d_0>0$ define
$$
  R_N=\sup\{0<R\le d_0:\ 
        m(s)\le e^{-N}(s/R)^N\text{ for every }0<s\le R\}.    \tag{RR.3}
$$
The smooth signed joins give infinite flatness of $h$, so $R_N>0$ and the condition holds at the supremum. These radii are nonincreasing.

**Theorem RR.** If
$$
                    \sum_{j\ge1}2^j R_{2^j}=\infty,              \tag{RR.4}
$$
then $B_1=B_2$ on the whole open face. In particular this holds when $h$ vanishes on a neighborhood of the point or when
$$
            m(s)\le C\exp[-c/(s\log(1/s))] .                    \tag{RR.5}
$$
There is no growth requirement on the two individual Taylor series of the signed walls. No angular invariance, eigenvalue multiplicity, or relation between the two spectra beyond the stipulated solutions is imposed.

Take as probe one room with two Dirichlet solutions smooth there and giving **both** actual pressure jets at the point but at least one nonzero discrepancy somewhere on the open face. Every legal matching replacement of this envelope must satisfy
$$
                    \sum_{j\ge1}2^j R_{2^j}<\infty               \tag{RR.6}
$$
relative to this probe. In particular an arbitrary sequence of physical changes confined away from that point cannot give a matching smooth limit if its total change satisfies (RR.4). Even moving arbitrarily close can fail this test. For example, in common signed height coordinates let successive increments be bounded by $C e^{-a n}$ in supremum norm, $a>0$. If for all large $n$ their supports avoid
$$
                    Y+|y|<\frac{c_0}{n\log(e+n)}                \tag{RR.7}
$$
and each earlier change is supported away from the point, a matching smooth limit is impossible. The support distances may be measured in any uniformly comparable smooth coordinates centered there. These are conditions on the endpoints and the actual heights, independent of the particular auxiliary impedance used on the way. The test applies, in particular, to a nonmatching smooth full-jet anchor. One must still prove nonmatching when using this implication.


FF4 means the scattered field is $e^{ikr} F(\omega)/(4\pi r)+O(r^{-2})$ at infinity. The all-orders equality of jets in (RR.2) and individual smoothness up to the quadrant at the point are hypotheses in RR1. In its probe consequence assume both probe jets already match the actual exterior data at that point, together with the stated regularity of the probe modes. No such condition is presumed of a general pair of rooms. Prove the conclusion about the relative price of every agreeing replacement, with its regularity and jets deduced from actual scattering.
