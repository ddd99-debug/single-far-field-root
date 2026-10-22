# Local scalar character versus a hidden simultaneous-fluid component

Main mathematical synthesis, 2026-10-11 10:47UTC.
STATUS: UNVERIFIED exposed derivation. Not a fact, not a fresh independent
review, not an instruction to interrupt the human-priority residual task.
General X/CB/SC and the residue-production question remain OPEN.

## 1. Why the precise scope matters

The complete max2 round12 cyclic consumer has an actual local projection
identity, obtained from finite boundary order without analytic Taylor
convergence. Its general missing-character consumer needs access to the
unbounded intersection of all rotated exteriors. The topology-only audit
shows that CB and exposure alone do not supply this access.

Here I test a stronger actual field relation, not the topology alone:
on a locally rotation-invariant own-fluid collar,

                       U(Rx)=c U(x), c != 0.                 (1)

For this scalar relation the comparison is between TWO actual fields on
their own complete exteriors. The C033/C076 common-patch proof appears to
propagate from ANY connected common-fluid component, not only the
unbounded one. I spell out that extension and its source consumer.

Read basis: C076 carrying proof sections1--7 and Appendix I boundary
finite-order argument and Lemmas A--E (especially A--C), actual source
35219379611d7b9d278a77239e939e99072511fc, continuation_076/phase070/
SUBMITTED_PROOF.md; max2 round12 CYCLIC_ACTUAL_FIELD_CONSUMER.md fully read.
These historical/unverified proofs are not current graph facts. A worker
would have to reproduce the finite boundary-order input or obtain an
accepted prerequisite before submitting the complete extension.
Native fact/gm searches precede this note. Accepted b94bf5a4f5a56f58 is
about an already globally symmetric nested shell, not this local-to-global
claim; e134fee5ad2d6fa8 concerns orthogonal loops, not a substitute here.

## 2. Common patch propagation uses a component, not its unboundedness

Let D_1,D_2 be bounded smooth one-sided obstacles, each with connected
complete boundary and connected own exterior G_i. Let u_i be nonzero
complex smooth Helmholtz solutions on G_i, zero on their complete walls.
Assume every nonzero real phase projection has finite order at every
own-wall point, as in the explicitly read C076 boundary lemma.
Let K be ANY connected component of G_1 intersect G_2 and suppose

                         u_1=u_2 on K.                     (2)

Suppose a nonempty common boundary patch has the same material sides and
its local exterior half-chart lies in K. Define C as the points of Gamma_1
where such a common patch with half-chart in K exists. This is relatively
open in Gamma_1 and Gamma_2. I claim it is closed in both as well.

Take x_n in C tending to x in Gamma_1. Compactness/closedness of Gamma_2
and of boundary(K) gives x in Gamma_2 intersect boundary(K). Normals agree
at x_n and hence at x. Put both walls in a common graph cylinder,
z=f_i(s), with material below and equal tangent plane at x=0. The local
common exterior z>max(f_1,f_2) is connected, and meets K because x is in
boundary(K); it is therefore wholly in K. This argument uses the
definition of a connected component, not whether K reaches infinity.

If A={s:f_2(s)>f_1(s)} accumulates at0, equality (2) and the complete zero
trace of u_2 imply u_1(s,f_2(s))=0 for s in A. Choose a constant phase
whose real projection v=Re(e^{i beta}u_1) is nonzero. By interior
analyticity this projection is not zero on any open subset of G_1.
The finite boundary-order lemma applies at0. Extend v smoothly across
its own graph for naming jets, and form

 F(s)=integral_0^1 partial_z v_tilde(s,f_1(s)+t(f_2(s)-f_1(s))) dt.

F vanishes on the OPEN set A, since its product with the positive graph
gap is v(s,f_2(s))-v(s,f_1(s))=0. Every derivative of F vanishes at0 by
continuity from A, even if A has no uniform cone or gap. If P_m is the
first nonzero Taylor polynomial of v at0, it is harmonic and vanishes
on z=0. The degree m-1 term of F is partial_z P_m(s,0), because both
graphs are O(|s|^2). Hence P_m has zero Cauchy polynomials on z=0.
Writing P_m=sum_a z^a p_a(s), p_0=p_1=0 and
(a+2)(a+1)p_(a+2)=-Delta_s p_a force P_m=0, contradiction.
Interchange indices to exclude accumulating f_1>f_2. Thus the walls and
sides agree near0 and the local half-chart is in K: x belongs to C.

Connectedness of Gamma_1 and Gamma_2 now gives C=Gamma_1=Gamma_2.
Same sides imply D_1=D_2. One direct final topological justification is
that a connected complete compact embedded boundary separates the
bounded material from its connected unbounded exterior; alternatively,
membership in either obstacle cannot change along a path avoiding the
common boundary, and their local material sides agree at every crossing.
Consequently G_1=G_2 is connected, so K was their entire exterior.

All of this retains the actual component K. It does not propagate
through material or assume equality in a different hidden component.
It requires a scalar two-field equality AND an actual common own-wall
patch. It says nothing similar for an arbitrary sum of several rotated
fields whose separate global walls differ.

## 3. Apply to an actual local rotational eigenrelation

Let D be one original CB obstacle with total field U=p+s, p=exp(ik d.x).
Let R be rotation about an affine axis o+R a by a nonzero angle modulo
2pi. Suppose an open own-wall patch and its one-sided collar are carried
to the corresponding own-wall patch/collar by R, and (1) holds on that
collar. Consider D'=R^{-1}D and the ACTUAL field

                     u_2(x)=c^{-1}U(Rx) on R^{-1}G.

Its zero boundary is exactly Gamma_{D'}; it is a Helmholtz field on its
own connected exterior, smooth to its own full wall. There is no new
measurement. Its incident field is the mathematical expression
c^{-1}exp(ik d.(o+Q(x-o))), where Q is the rotation's linear part.
It has a nonzero real phase projection on every open set: at infinity
that projection contains a nonzero sinusoidal plane plus an O(1/|x|)
term. The same is true for U, so the boundary finite-order input is valid.

Equation (1) extends by interior analyticity throughout the connected
component K containing the given collar. Section2 forces D'=D and
then U(Rx)=cU(x) on the entire connected G. Thus the access to infinity
is CONSEQUENT on the scalar relation plus CB wall connectedness; it is
not inferred from local geometry alone.

At infinity,

 exp(ik d.o-ik(Q^T d).o) exp(ik(Q^T d).x)-c exp(ik d.x)
                                                        =O(1/|x|).

If Q^T d != d, the spherical mean square of the left side tends to
1+|c|^2, since the cross term is a constant times
sin(kR|Q^T d-d|)/(kR|Q^T d-d|). It cannot be O(R^-2).
If Q^T d=d, rotation fixes the direction, the affine phase factor is1,
and the expression is (1-c)exp(ik d.x); hence c=1.

Therefore the local scalar eigenrelation is impossible for NONAXIAL
incidence. For axial incidence it is impossible unless c=1. This is an
actual-source conditional exclusion, not a proof that such a relation
has been produced in general X.

## 4. Which cyclic supports really provide this scalar relation?

Use the exact original circular model and the actual W_(i,j) of max2
round12. Its local conclusion says W_(i,j)=0 for every j outside the
FULL residue set C_n, which includes all later resonances and both signs.
Finite Fourier inversion on the actual r-fold invariant collar gives

 U_i(R_a x)=sum_{j in C_n} exp(2pi i ja/r) W_(i,j)(x).

If there exists 1<=a<r for which all exp(2pi i ja/r), j in C_n, are the
same scalar c, this is exactly (1), with R=R_a. No Taylor-series
convergence or extra simultaneous-access hypothesis enters this step.
Equivalently, pick j0 in nonempty C_n and let

              g0=gcd(r,{j-j0:j in C_n}).

If g0>1, take a=r/g0. The character is c=exp(2pi i j0/g0), and R_a has
order g0. Since C_n includes both signs, 2j0=0 modulo g0, so c is +1 or
-1. For nonaxial incidence either is impossible by section3. For axial
incidence the c=-1 case is impossible; c=+1 supplies no contradiction.

In particular a singleton C_n for r>=2 meets this condition. For r=2,
any nonempty proper C_n is a singleton. A general proper residue set
need not have g0>1: omitted characters alone still need the old access
condition or some other propagation theorem. No residue/arithmetic/root
instance search is proposed, and no universal concentration of C_n is
asserted. Actual relations from coefficient growth have not been paid.

## 5. What changed, and what did not

This identifies a potential way to remove the access arrow in the
specific scalar-character subcase by using a mechanism actually present
in C076's carrying boundary proof. It is stronger than topology alone
and weaker than an arbitrary omitted-character propagation theorem.
It does not weaken the required full residue set or original actual
zero-wall fields. The author cyclic theorem and this extension remain
UNVERIFIED. Current max2 round13 continues the user's two-block task;
this note is saved for later synthesis, not sent as a replacement.
