# Fixed-contact Q families: exact directions and the unpaid source component

AUTHOR_RESEARCH. This is a screened source-removal route on the SAME
actual contact construction, not a new local continuation theorem or a
proof of T_QN. No review of001-004 is repeated. The original clock and
the original two full phases are unchanged.

## 1. The proposed actual input, and the exact direction map

Fix one real contact A of the actual transverse empty disk, and put
nu=nu_D(A). For a candidate unit imaginary direction e with
c=|nu-(nu.e)e|>0, set d=nu.e and

    n=(nu-d e)/c,     t=(e-d nu)/c.

Then t is a real unit vector tangent to Gamma_D at A, c^2+d^2=1,
and, with c+i d=exp(i theta),

    n=c nu-d t,   e=d nu+c t,
    n+i e=exp(i theta)(nu+i t),   -pi/2<theta<pi/2.       (1)

Thus the proposed vertices are EXACTLY

    Y=A+zeta(nu+i t),  Re zeta>0,
    zeta=B exp(i theta),  B>0,  P(Y)=0.                  (2)

Equation(2) imposes the correct radial contact normal. It does not imply
that the disk has empty interior, that every other source contact is
paid, or that Y is reached by the old source-field branch. These remain
separate requirements of the actual reverse-cone construction.

Write a=nu+i t in the ORIGINAL coordinates of P. The complete polynomial is

    F_t(zeta)=P(A)+c1 zeta+c2 zeta^2+c3 zeta^3+c4 zeta^4,
    c1=sum_j(4 A_j^3+2 A_j)a_j,
    c2=6 sum_j A_j^2 a_j^2,
    c3=4 sum_j A_j a_j^3,
    c4=sum_j a_j^4.                                    (3)

Here sum a_j^2=0 removed only the quadratic contribution of sum y_j^2.
No kernel sheet, source multiplicity, or physical Green term was removed.
An orthogonal change to adapted coordinates requires transforming P too.

If N=grad P(Y) and N.a is nonzero, a differentiable tangent-circle
parameter t(tau) has the locally continued algebraic root

    zeta'=-i zeta (N.t')/(N.a).                         (4)

This is an implicit polynomial-root calculation. The actual holomorphic
field is available on this root arc only while its full neighborhood lies
in the already paid field domain. At N.a=0 formula(4) is not used.

## 2. What the neighboring FULL Q germ actually covers

Let Y0=A+B0(n0+i e0) be the actual transverse vertex, with
c0=|e0-(nu.e0)nu|=nu.n0>0, and t0=(e0-(nu.e0)nu)/c0.
For any candidate Y in(2) with Hermitian |Y-Y0|<r<B0, normalize its
imaginary part I to e=I/|I|. The elementary normalization inequality gives

    |e-e0| <= 2r/B0,
    |t-t0| <= 4r/(B0 c0).                              (5)

Indeed projection to nu-perpendicular is a contraction, followed by
normalization of a vector whose reference length is c0. These inequalities
apply to every root and do not rely on a parameter count or simple roots.
For r<B0 c0/8 the image lies in |t-t0|<1/2. In particular the two unit
directions perpendicular to t0 in T_A Gamma_D are not covered by this
neighboring family. Their distances from each of t0 and -t0 are sqrt(2).

The actual full sharp is used as follows, NOT by conjugating U+(Y).
If U- is continued along gamma from its initial full sharp germ, then
overline(U-(bar z)) along the conjugate path bar(gamma) supplies a germ
of U+ near bar Y. The real coefficients of P preserve its Q zero trace.
In(2) this takes (zeta,t) to (bar zeta,-t). Therefore this legitimate
extra input supplies the ANTIPODAL direction arc. The two fields at Y
itself have the same characteristic geometry; having both does not rotate
that geometry into the perpendicular directions.

The exact remaining characteristic components in this proposed inference
are nu+i t_perp and nu-i t_perp, with t_perp perpendicular to t0. Even
granting removal of all components represented by the two arcs in(5)
would not pay a full ambient source germ at A. No uniform continuation
radius or extension of the root arc around the entire tangent circle is
contained in the neighboring-germ hypothesis. This is the failure of
the proposed inference, not a new counterexample to the original pair.

## 3. Coordinator005 checked; the actual-contact distinction

COORDINATOR_005_NULL_DIRECTION_COVERAGE_TEST.md is used only as an exact
geometric pressure test. At A=0, nu=sqrt(2/3)(1,-1/2,-1/2) and
t=(0,1/sqrt(2),-1/sqrt(2)), a=sqrt(2/3)(1,omega,omega^2), omega^3=1,
omega!=1. Both sum a_j^2 and sum a_j^4 vanish, hence F_t=-1. The same
holds at -t. The ball centered at -epsilon nu of radius epsilon is a
legal strictly interior geometric example for epsilon<1/4, since
|y|<1/2 implies sum y_j^4+sum y_j^2<1. It is NOT a same-data example and
is not asserted to furnish the selected C144 contact.

For an unperturbed canonical contact, that last distinction is decisive:
A lies on the circle centered at R=(z,b,0), radius b, so

    |A| >= sqrt(z^2+b^2)-b
         >= rho/[sqrt(1+Lmax^2)+Lmax] >0,
    Lmax=(5/8)^(1/4).                                  (6)

The bound b/z<=Lmax follows from
(b/z)^4=(1+1/z^2-1/z^4)/2<=5/8. Thus A=0 is not an actual canonical
first contact. A sufficiently close NEW tilted selection also avoids0;
no unquantified old tilted vertex is retrospectively assigned a numerical
neighborhood. Formula(5) does not need(6).

There is a further exact algebraic distinction. For every real A!=0 and
real orthonormal nu,t, F_t is nonconstant, hence has at least one finite
complex root. Here is a full proof. If c4=0, put b_j=a_j^2. The equations
sum b_j=sum b_j^2=0 show that, after a permutation,

    a_j=alpha epsilon_j (1,omega,omega^2)_j,
    alpha!=0, epsilon_j in {1,-1}.

This follows because the elementary symmetric functions of the b_j
have s1=s2=0: their cubic is X^3-s3, and s3 cannot be0 unless all a_j=0.
If also c2=0, reality of A implies A_1^2=A_2^2=A_3^2=r^2. For A!=0,
r>0. If c1=0 as well, the real linear relation among 1,omega,omega^2
forces A_j=r eta epsilon_j with a single eta in {1,-1}. But then

    c3=12 alpha^3 r eta !=0.

Thus c1,c2,c3,c4 cannot all vanish. This proves finite-root existence,
NOT Re zeta>0, empty-disk admissibility, a same-branch Q connection,
or a source germ at that root. In particular it does not fill the two
missing directional components identified in section2. A large or an
unreached root cannot be used as a finite paid source chart.

## 4. Why the full Q zero restriction has not paid those components

The actual neighboring Q zeros were used to restrict the vertex family
by(2)-(4); they were not replaced by freely chosen apex values. However,
an algebraic Q point supplies only a target location. Continuing the
scalar zero along the algebraic curve does not continue the transverse
normal trace of U. That trace is exactly needed in the full Green form.
Likewise a change of e may make the new disk meet other portions of D;
the old empty-disk proof does not apply merely because A remains tangent.

Consequently this route does NOT supply a new full germ at A, an allowed
source-face crossing through A, or an additional incoming constraint.
The unsupported step would be: the two reached direction arcs plus a
finite root in each other algebraic direction give its actual full source
germ. We discard that step. No new unconditional removability example is
developed, and no generic local-cone strengthening is substituted for it.

Correctness status: author calculation only. Novelty: a route-specific
direction/root audit, not a new pair exclusion. T_QN contribution: none
yet. The main first open arrow remains a useful same-branch Q continuation
beyond the paid source envelope with its actual new source contributions.

Reproduction: substitute(1) into Y, expand the specified P to obtain(3),
differentiate F_t=0 only when its derivative is nonzero, apply the two
normalization bounds in(5), and check the roots-of-unity argument above.
Dependencies are the already read actual C144002 contact/germ statement,
the full sharp definition, elementary polynomial algebra, and the exact
coordinator005 diagnostic in its stated scope. No external theorem,
numerical computation, review call, model role or service change is used.
