# C081 actual outward-return diagnostic — scope fixed before computation

Worker stage11n, continuation round26. Execution backend PHAROS.
AUTHOR / UNVERIFIED. No fact_submit is authorized or performed.

The object is the exact C081 C4 inner solid torus, at normalized k=1,
R=3, a=(4/5){1+(3/20)[sin(phi)+(37/100)sin(2phi+theta)
+(23/100)cos(3phi-2theta)]}, and the coefficient-one incident plane
p_0(x)=exp(i d_0.x), d_0=(sin(7/10),0,cos(7/10)). All three
nonaxisymmetric modes are retained. No wall shape is varied in this run.
For originally prescribed k,d, choose a proper rotation Q with Qd_0=d
and use QA/k, with field U_0(k Q^T x). This retains the original unit
plane, complete outgoing field and whole complex FF4 convention.

The tested phase reference is fixed BEFORE solving:
zeta(phi,theta)=p_0(X_a(phi,theta)). It is analytic, periodic and never
zero, has modulus one, and needs no inferred phase lift of U or q.
Its explicit real exponent is not an assertion about the phase of q.

The complete geometric band is
K={X_r(phi,theta): (phi,theta) in T^2, a(phi,theta)+1/5 <= r <=14/5}.
Thus g=eta=1/5 and b<=3-eta. Any proposed analytic graph b in this
band is a legal strictly enclosing solid torus. Its material and full
boundary and exterior are connected. The physical gap is proved in
PROOF.md; a radial gap is not silently identified with Euclidean gap.
Candidate graphs with 2 max b < pi are screened out independently.

Question: does W=Re(conj(zeta) U_0(X_r)) have a credible nontrivial
zero graph covering all angles in this band, preferably a complete
negative-to-positive strip with strictly positive radial derivative?
If so, the ENTIRE remaining imaginary trace must also be examined.
If some whole radial fibers have no scalar return, this defeats this
specified reference/band entrance, without excluding other references,
larger allowed geometries, critical walls or different inner obstacles.

ONE fresh bounded default-tier computation is authorized. No historical
program or floating certificate is replayed; both source systems are
solved afresh from the exact geometry. Historical C4 supplies only the
interior source placement rule and the two resolution choices.
All numerical files live in the project computation/ directory.

No output is a certified actual-field estimate without the complete
Dirichlet inverse, full-wall residual and all coverage/roundoff bounds.
No numerical zero is a physical zero or an original counterexample.
No shape optimization follows unless an actual credible entrance appears.

The prior C050 genus-five connected screen remains a successful legal
CB geometry, with its original Schur/load/two-phase construction and
the scoped even-trace obstruction preserved. It is not rerun here.
R019's actual disconnected original-plane construction and its local
illumination/control degree remain successful at their original scope.
Nothing here transfers those results to connected physical matching.
