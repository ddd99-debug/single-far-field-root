# Actual-density continuation after the first contact

AUTHOR_RESEARCH. The complete regional candidate_001 is separate and unchanged.
This records a local repair, a finite-displacement test, and a conditional
global implication. It does not assert that the physical field is singular
at a source-kernel contact.

Inputs: coordinator note `POST_CONTACT_ACTUAL_DENSITY_003.md`, the
reconstructed quartic path in candidate_001, and the actual Green formula.
No analytic-boundary paper has been imported as a carrying theorem:
two retrieval approvals were declined by the activation client.
Local holomorphy of the actual density is explicitly provisional below.

## 1. No critical real source point: complete computation

Write
\[
 P_\rho(\xi)=\sum\xi_j^4+\rho^2\sum\xi_j^2-\rho^4,\quad
 Z=a(e_1+e_2)+ib(e_1-e_2),\quad b>0,\ a>0.
\]
The complex surface \(P_\rho=0\) is smooth, by the scaled version of the
proof for \(P=0\). A critical point of
\(Q_Z(\xi)=(Z-\xi)^2\) restricted to it must satisfy
\[
 Z-\xi=\lambda\nabla P_\rho(\xi).
\]
For a REAL source, the gradient is a nonzero real vector.
The imaginary part forces it to be parallel to \(h=e_1-e_2\).
The function \(f(t)=4t^3+2\rho^2t\) is odd and strictly increasing.
Thus \(\xi_3=0\) and \(\xi_2=-\xi_1\), so \(\xi=t h\).
The real part \(a(e_1+e_2)-t h\) has nonzero component along
\(g=e_1+e_2\) and cannot be parallel to \(h\). Contradiction.
This proves absence of critical real sources even without imposing \(Q=0\).
It says nothing about critical complex sources on a transported cycle.

If the actual density two-form \(\omega=\gamma\,dS\) is holomorphic
near such a source, take local holomorphic coordinates \((q,\zeta)\)
with \(q=Q_Z\). Write \(\omega=A(q,\zeta)dq\wedge d\zeta\).
On the ramified cover \(w^2=q\),
\[
 {e^{ik\sqrt q}\over4\pi\sqrt q}\omega
 ={e^{ikw}\over2\pi}A(w^2,\zeta)\,dw\wedge d\zeta.                 \tag{C1}
\]
This form is regular at \(w=0\). This useful local fact uses the
single-layer representation with the ACTUAL normal density; the zero
Dirichlet data removed the double-layer term on this particular wall.
It neither specifies the global lift of the source cycle nor deletes
periods accumulated in transporting it.

## 2. Exact first-contact coordinates

Let \(\tau=\rho q\) and parametrize a source patch about \(\tau g\) by
\[
 \xi(u,v)=(t(u,v)+u/2,t(u,v)-u/2,v).
\]
Here \(t(0,0)=\tau\), and the exact source equation is
\[
 2t^4+3t^2u^2+u^4/8+2\rho^2t^2+\rho^2u^2/2
       +v^4+\rho^2v^2-\rho^4=0.                                  \tag{C2}
\]
Its \(t\)-derivative at the origin is \(4\tau(2\tau^2+\rho^2)>0\).
The analytic implicit function theorem therefore gives the needed local
complex source chart, without any theorem about the field density.
Its quadratic part is
\[
 t=\tau-
 { (3\tau^2+\rho^2/2)u^2+\rho^2v^2
     \over4\tau(2\tau^2+\rho^2)}
 +O((|u|+|v|)^4).
\]
In these coordinates the exact radicand is
\[
 Q=2(a-t)^2+u^2/2+v^2-2b^2-2ibu.                                 \tag{C3}
\]
At a first contact \(a-b=\tau\), its leading terms are
\[
 Q=A_\rho(b)-2ibu+C_u u^2+C_v v^2+\cdots,\quad
 A_\rho(b)=2[(a-\tau)^2-b^2],
\]
\[
 C_v=1+{(a-\tau)\rho^2\over\tau(2\tau^2+\rho^2)}>0,\quad
 C_u=\tfrac12+
 {(a-\tau)(3\tau^2+\rho^2/2)\over\tau(2\tau^2+\rho^2)}>0.           \tag{C4}
\]
In particular the holomorphic \(u\)-derivative is \(-2ib\), not zero.
For \(\rho>\rho_*\) the first real crossing has
\(A_\rho'=4b(a'-1)<0\). At \(\rho=\rho_*\) it is a tangency at
the unique minimum \(b=b_*\).

## 3. A conditional local bridge at the threshold, with a closed cycle

This is a proved implication with a provisional density premise:

**Local premise L.** The actual two-form \(\gamma\,dS\) has a holomorphic
extension to some complex neighborhood of the single real source
\(\xi_*=\rho_* qg=c_*g\) in \(P_{\rho_*}=0\).
No size for that neighborhood is assumed.

Under L, the regional plane-growth argument extends to \(\rho=\rho_*\).
Here is why an arbitrarily small neighborhood really suffices at this
particular ratio.

For any real source, convexity of \(t^4+\rho^2t^2\) implies
\(t=(\xi_1+\xi_2)/2\le\rho q\). Hence at \(\rho=\rho_*\), C3 gives
\[
 \Re Q_Z(\xi)
 \ge 2(a-c_*)^2-2b^2+u^2/2+v^2\ge0.
\]
Equality holds only when \(b=b_*,\,u=v=0,\,t=c_*\).
It is thus a single target/source contact.

Choose a small real coordinate patch in C2 and a nonnegative smooth
function \(\chi(u,v)\) compactly supported there and equal to one near zero.
Replace that part of the closed source surface by
\[
 \xi_\varepsilon(u,v)=\xi(u+i\varepsilon\chi(u,v),v).               \tag{C5}
\]
It equals the original patch near its boundary, so this is a deformation
of the entire closed cycle, including its transition region, not an
integral over a discarded cap. For a sufficiently small \(\varepsilon>0\)
the deformation and its homotopy lie in the neighborhood from L.

Near \(b_*\), differentiation of C3 at real \(u,v\) gives
\[
 \Re\{i\partial_u Q\}=2b,\qquad
 \Re Q(\xi_\varepsilon)
 =\Re Q(\xi)+2b\varepsilon\chi+O(\varepsilon^2\chi^2).
\]
The remainder is uniform on a compact target interval and the patch.
Where \(\chi>0\), choose \(\varepsilon\) so that the last two terms
are positive; where \(\chi=0\), the undeformed radicand is positive
except at the contact, where \(\chi=1\). Away from a small target/source
neighborhood of the contact, compactness supplies a positive margin.
On the large-\(b\) tail the positive \(b^2 V\cdot V\) term supplies
the margin uniformly for the fixed compact deformed source cycle.
Thus one fixed sufficiently small C5 has \(\Re Q>0\) for the whole path.
At \(b=0\), the homotopy from the real cycle to C5 also has \(\Re Q>0\),
by the initially positive real source distances.

On this homotopy the principal-root kernel times the holomorphic
two-form is closed. Stokes' theorem proves equality of the original
and deformed integrals near \(Z(0)\); no period has been discarded.
The deformation does not move outside that density neighborhood.
It provides one compact source cycle for every later \(b\).
The deformed integral is holomorphic in target neighborhoods along
the path. Its branch is fixed by the initial homotopy and remains
the principal branch, because \(\Re Q>0\).
It has the same \(O(1/b)\) tail as in candidate_001, now integrated
over this fixed complex cycle. The plane still grows exponentially.
The real-wall zero germ propagates along the target path and gives
the same contradiction.

For other signed-permutation paths use the corresponding source patch.
Only the patch selected by the original \(d\) is needed. The obstacle
symmetry supplies the chart; it does not require symmetry of the density.

**Status.** The contour construction and its conditional implication
are complete. L has not been promoted to a carrying theorem in this
round. Standard analytic boundary regularity is expected to supply L,
but the declined source retrievals are not evidence that it has been
checked here. Candidate_001's open ratio endpoint remains unchanged.

## 4. Why this is not yet a bridge for arbitrary larger ratios

The same one-patch construction requires a definite displacement when
\(\rho>\rho_*\); it cannot be justified by an unspecified arbitrarily
small analytic collar. This can be quantified without a scan.

At the target \(b=b_*\), put \(v_0(t)=a(t)-t\) and \(u_0(t)=a(t)+t\).
For \(0\le t\le b_*\), the only stationary point is the terminal minimum,
so \(v_0\) decreases strictly from \(q\) to \(c_*\).
The source-center displacement \(u=i\eta,\ v=0\) in C2 is exactly
\[
 \xi=\rho Z(t),\qquad t={\eta\over2\rho},
\]
as long as the local branch is continued along that particular curve.
Its target radicand factors as
\[
 Q_{Z(b_*)}(\rho Z(t))
 =2[c_*-\rho v_0(t)]
       [u_0(b_*)-\rho u_0(t)].                                   \tag{C6}
\]
For \(0\le t\le b_*\), the second factor is positive:
\(a'(t)\ge0\) follows directly from its explicit formula, so \(u_0\)
is increasing, and \(0<\rho<1\).

For each \(\rho\in(\rho_*,1)\) there is a unique \(t_\rho\in(0,b_*)\)
such that
\[
 v_0(t_\rho)=c_*/\rho.
\]
Equation C6 is negative for every \(0\le\eta<2\rho t_\rho\), zero at
that endpoint, and positive just afterwards. Thus this particular
cut-clearing displacement must pass the strictly positive distance
\[
 \eta_{\rm req}=2\rho t_\rho.                                     \tag{C7}
\]
It tends to zero as \(\rho\downarrow\rho_*\), but tends to \(2b_*\)
as \(\rho\uparrow1\). The first missing source fact for this proposed
finite deformation is continuation of the ACTUAL density form along
this source curve and a neighborhood of the patch deformation at least
through C7, with its original germ and all periods retained.
Neither the real-source noncritical calculation nor L establishes that.
This is a quantified limitation of C5, not a proof that another complex
cycle, another path, or the actual field is obstructed.

One attempted way to pay L from the already available INTERIOR analyticity
also fails at an exact geometric line. Choose a real representation surface
just outside the inner wall, and try to move its face source to
\(\zeta=A g+iB h\), near \(c_*g\), using only the cut-free source domain
of the original inner-wall representation. Write
\(v_s=A-B,\ u_s=A+B\). At the threshold target,
\[
 Q_{Z(b_*)}(\zeta)=2(c_*-v_s)(u_0(b_*)-u_s).
\]
Near this source, its second factor is positive, so clearing the target
cut requires \(v_s<c_*\). But the original real source \(\xi_*=c_*g\)
then has
\[
 Q_{\xi_*}(\zeta)=2(v_s-c_*)(u_s-c_*)<0.
\]
Thus that moved source has already left the previously paid cut-free
domain of the actual field. Replacing boundary analyticity by merely
reusing this known interior source representation is circular at exactly
the proposed crossing. This does not prove a singularity of the field:
it identifies where a new continuation theorem, rather than the old
integral formula alone, is necessary.

There is also an exact obstruction to a simpler REAL-source repair.
If \(a-b<\rho q\), the real circle
\[
 \xi_1=\xi_2=t,\qquad 2(a-t)^2+\xi_3^2=2b^2                       \tag{C8}
\]
consists entirely of source zeros of \(Q_Z\).
Its leftmost point \((a-b)g\) lies inside \(D\); its rightmost point
\((a+b)g\) lies outside \(K\), because \(a+b>q\).
Any closed real representation surface bounding a region containing
\(\overline D\) and contained in \(K\) must meet the arc joining those
two points, hence meets C8. Moving to another real enclosing surface
in the shell therefore does not remove all kernel contacts of this
particular path. This statement does not forbid a well-defined integral
through such a contact, and does not turn it into a field singularity.

## 5. Conditional finite-history theorem and its limits

Suppose one actually constructs a finite continuation history of the
source integral from its physical initial germ to the final large-\(b\)
region. Include every lifted source cycle, both sheets when present,
all side chains and all accumulated periods. Suppose that after a finite
target value their sum is represented by a finite collection of fixed
compact cycles on which the continued actual density forms are defined
and have finite integral norms. Then every sheet has
\[
 w=\pm[b s_{\rm lead}-(V\cdot\xi)/s_{\rm lead}+O(1/b)].
\]
Both choices have bounded imaginary part and modulus comparable to \(b\).
Their kernel integrals, with their original orientations and phases,
are \(O(1/b)\). A finite sum remains \(O(1/b)\), giving the original
plane-growth contradiction if the full wall zero germ has been
continued along that history.

This implication includes the periods; it does not prove existence of
the finite compact history. In particular compactness of a real
parameter interval does not imply properness of its lifted cycles or
holomorphic continuability of the density on their union.

A simple exact diagnostic shows the logical defect in that inference:
for a fixed real \(a>1\),
\[
 C(z)={1\over2\pi i}\int_{|\zeta|=1}
       {d\zeta\over(\zeta-a)(\zeta-z)}
       ={1\over z-a}\quad (|z|<1).
\]
The density is analytic near the original contour, and the divisor
\(\zeta-z\) has nonzero source derivative everywhere. Nevertheless the
continued function has a pole at \(z=a\).
Replacing the transported contour by a contour enclosing both \(a\)
and \(z\) gives zero by cancellation of residues; it loses the original
continuation class. This is a counterexample to a general
local-to-global inference, not to any claim about the physical quartic.

The exact two-wall equations still have to control the finite history.
They have not supplied that control here. The independent multipole
attempt records the more concrete actual weighted-response estimate W
in `ACTUAL_MULTIPOLE_ATTACK.md`; its derivation does not assume this
conditional continuation theorem.
