# NSC22-02. A count without ordinary marks, by the highest memory coefficients

Keep the finite diagram (1) and regular evaluation legs of
NSC22-forest, but impose an ordinary mark at only \(m\) of its \(n\)
vertices, allowing \(m=0\). On unmarked vertices the vector \(F_i\)
is an independent current state variable. Use the algebraic germ
calculus of N161 §2, including the actual velocity, identities and
their differentiated identities. No assertion of existence of limits
for an uncontrolled free input is needed here.

Write \(e\) for the number of internal edges, with distinct opposite
arguments at each vertex (including the ordinary mark when present).
Assume the first-coordinate rows \(dx_i\) on the remaining admissible
velocity space are nonzero and pairwise nonproportional. We prove the
following criterion.

* If every edge has at least one endpoint with the full two-dimensional
  leading memory space defined in §1 below, then
\[
                         2e\le 3n-m .                                \tag{1}
\]
  In particular \(e+m\le2n-1\) whenever \(m<n\). This includes a
  graph **without any ordinary marks**.
* A sufficient test for that full space is that the formal directions
  fixing \(x_i\) vary \(F_i\) in two independent vector directions,
  or that one such direction \(L\) has \(LF_i,L^2F_i\) independent
  over the germ field. This last test is automatic at a marked
  vertex with independent \(dx_i,dd_i\) and nonconstant projective
  ordinary derivative.

These are hypotheses on the actual admitted directions, not genericity
assumptions licensed by the physical problem. The unrestricted
two-sided problem still includes rank-one leading spaces and coincident
first-coordinate rows. The proof explains why a moving opposite
singular input need not be frozen in this count.

## 1. Leading memory spaces and support

As in N161 work over the field of meromorphic expressions along an
ordinary germ, using the countable pivot convention and generic rank
where needed. Take a finite basis of admissible control fields by
minors. Use their brackets, iterates and linear spans over that field;
write \(\mathscr L\) for the resulting space of tangent variations.
Fields have representatives in the holomorphic state charts. Any
identity of the calculus vanishes on all these variations, because it
vanishes on the admissible controls along with all its successive
control derivatives. Brackets can equivalently be formed before
taking linear combinations at a generic state. All assertions below
about membership, zero coefficients and rank are germ assertions.

For a variation \(Z\) set
\[
 R_i(Z)=ZM_i-K_{i0}F_i\,Zx_i,\qquad
 K_{ih}(X,t)=\partial_s^h K_i(X,t;s)|_{s=x_i}.
\]
Every such defect is a finite vector polynomial in the list of kernels
\(K_{ih}\), in the sense of a finite linear combination with constant
two-vector coefficients at each state. Indeed \(R_i(U)=0\) for any
control, and for a bracket with a control,
\[
 R_i([U,Z])=U R_i(Z)+K_{i0}\big((UF_i)Zx_i-(ZF_i)Ux_i\big).           \tag{2}
\]
It suffices to use iterated brackets with controls by the Jacobi
identity and the product rule. The coefficients of this expansion
are unique: evaluate at \(X=x_i\) and use the increasing pole orders
of the Laurent polynomials in N161 (7).

Let \(V_h\subset(\mathbb C^2)^n\), over the indicated germ field, be
the space of simultaneous coefficients at order \(h\) among variations
whose defects at all vertices have order at most \(h\). Write
\(A_U=\operatorname{diag}(Ux_i)\), acting by scalar on each two-space.
By (2),
\[
                             A_U V_h\subset V_{h+1}.
\]
A generic choice \(D\) moves every \(x_i\), so the dimensions are
nondecreasing and eventually constant. In that range
\(V_{h+1}=A_D V_h\), and \(V_h\) is invariant under all
\(A_D^{-1}A_U\). Choose \(U\) so that the ratios \(Ux_i/Dx_i\) are
pairwise distinct, using the nonproportionality. Polynomial spectral
projections give a direct sum of individual vertex spaces.
Consequently \(V_h\) is itself constant for all sufficiently large
\(h\). Denote the summands by \(W_i\). This is the leading memory
space of the statement.

If \(Lx_i=0\), then \(W_i\) is preserved by differentiating its
sections along \(L\). To see this use a high-order symbol supported
only at \(i\) and bracket with \(L\). No higher order occurs anywhere;
the \(i\) coefficient at the original order is the derivative of
that coefficient, because \(Lx_i=0\). Lower-order terms at other
vertices are immaterial. The derivative of the highest coefficient
itself is well defined here by the admissible calculus. Likewise
\(W_i\) contains all \(LF_i\) with \(Lx_i=0\). Take \(Dx_i=1\)
and the bracket of \(D,L\) in (2); the order-zero coefficient is
\(-LF_i\), and repeated outer brackets with a generic all-moving
direction put a nonzero scalar multiple in the stable range.
This proves the sufficient tests, using \(LF_i=-p_i Ld_i\) and
\(Lp_i=p_{i,2} Ld_i\) at a marked vertex.

If \(W_i=\mathbb C^2\), arbitrary finitely supported coefficients in
that vertex's memory, modulo a finite-codimensional restriction,
can be realized with **all other memories and all initial coordinate
and input variations zero**. In proving this it is important to
control lower orders at other vertices even if their leading
spaces are proper. Here is the projection argument. At any sufficiently
large order \(h\), suppose all vertices other than \(i\) have degree
at most \(h\), while \(i\) may have degree \(l>h\). Choose a control
\(L\) fixing \(x_i\) and moving every other coordinate, possible by
the row assumption. In \(l-h\) brackets on the left with \(L\), the
order at \(i\) never increases beyond \(l\), and every other vertex's
coefficient at order \(h\) is multiplied by \((Lx_j)^{l-h}\) in
its resulting order \(l\). Hence the projected coefficients at
\(h\) already belong to the individual \(W_j\). They can be
removed by a variation of degree at most \(h\) with zero symbol at
\(i\), by the stabilized direct sum. Iterate downward to the fixed
bounded range. Thus any high coefficient at \(i\) can be assigned
with the other memories of uniformly bounded order. Eliminate
unwanted lower high coefficients at \(i\) in descending order,
using its full space. The remaining errors have bounded dimension,
including every current state variation. Restricting the input by
finitely many linear conditions removes them all, as in NSC22-01 §2.
This proves the support assertion. The construction for different
full vertices may be added since the variations are linear.

## 2. The simultaneous time derivative count

Take an admissible control \(D\) moving every \(x_i\) and each
ordinary \(d_i\), and its local flow, with parameter \(r=0\) at the
chosen generic state. Such a choice is possible because the actual
velocity moves these coordinates. Along it the root identities hold,
and the transported variations still annihilate those identities,
by N161 §4. The flow is used as a differential test; the higher
derivatives of its coefficients are not assumed to be free data.

Assign each internal edge to one full vertex incident to it.
Use the supported variations of §1 at those full vertices, with
initial memories denoted \(B_i(X,t)\) as in (3) of NSC22-01. At other
vertices take \(B_i=0\). The current variations to be counted at
time \(r\) are
\[
 (\delta x_i,\delta d_i)\ \text{at a marked vertex},\qquad
 (\delta x_i,\delta F_i)\ \text{at an unmarked vertex}.
\]
There are \(3n-m\) scalar entries. They begin at zero. At a marked
vertex, the ordinary root gives
\[
      \delta F_i=-Q_i^0\delta x_i-p_i\delta d_i-U_i(x_i,d_i)
\]
with \(Q_i^0\) a fixed evaluation coefficient and
\(U_i=\delta M_i-K_{i0}F_i\,\delta x_i\). At all vertices
\[
  U_i(0)=B_i,\qquad
  U_i'=K_{i0}\{\delta F_i\,x_i'-F_i'\delta x_i\}.                     \tag{3}
\]
The prime is derivative on the base flow and \(X,t\) are fixed
inside the memory. Equation (3) is from differentiating the
actual memory equation, so no derivative of a free input is
required as an additional variation.

For each edge the variation of its root gives linear terms in the
current variables just listed, with the additional memory terms
\[
    \sum_{i\in e}\sigma_{ie}
       \left[U_i(x_i,x_{j(i,e)})
              -{\bf1}_{i\ {\rm marked}}\,U_i(x_i,d_i)\right],         \tag{4}
\]
where \(j(i,e)\) is the opposite end. Differentiate all these
relations through time order \(N\) at zero. By (3), treating the
\((3n-m)(N+1)\) scalar current jets as arbitrary unknowns, the
remaining prescribed terms at time order \(h\) come from the
\(B_i\) evaluated on the moving arguments of (4) through order
\(h\). The \(U_i-B_i\) contribution uses only lower time orders of
those prescribed values: (3) has a time integral, and any
evaluation derivatives on the resulting kernels introduce no extra
derivatives of the prescribed values inside \(\delta F_i\).
This is also immediate by iterating (3) as a Volterra equation
in time. No truncation of the field equation is made.

On the unrestricted finite kernel sequences of the full vertices,
the map to the \(2e(N+1)\) scalar prescribed terms has full row rank.
Indeed on a leg at \(i\) the source variable \(s\) for a test at
its opposite coordinate \(t\) is that in \(K_i(X,t;s)\).
Evaluating against every high and low coefficient at \(r=0\)
amounts to taking all \(s\)-Taylor coefficients at \(x_i\).
A highest time derivative \(h\) of the evaluation
\(K_i(x_i(r),t(r);s)\) has a nonzero leading pole of order \(h+1\)
at \(s=t(0)\), with factor \((Dt)^h\), as in NSC22-01 §3.
The evaluation derivative in \(X\) cannot raise this pole order
because the singular position \(s=t\) is independent of \(X\).
Equivalently for mixed derivatives use the mixed equation.
The regular-to-log continuation and the distinctness of the other
arguments are exactly those used for (6) there. Terms in (3)
coming from a prescribed value only at the ordinary argument
have their singularity at that ordinary argument, not at the
opposite internal endpoint.

Take a nonzero linear relation on the output rows, of largest
time order \(h\) with nonzero coefficient, and choose an edge
with such a coefficient. Its assigned full vertex gives a source
test at the opposite endpoint of that edge, with no other
contribution of this pole order at that point. Choosing the
appropriate vector component gives a contradiction. This proves
the full row rank. In this argument one tests derivatives of
\(B_i(X,t)\) with the initial kernel coefficients held fixed:
the source point \(s=x_i(0)\) is not moving in this calculation.

Restricting to the supported variations costs only a fixed
codimension \(C\), independent of \(N\). Thus the prescribed terms
have rank at least \(2e(N+1)-C\), but they must all be canceled by
the \((3n-m)(N+1)\) scalar current jets. Dividing and letting
\(N\) grow proves (1). For \(m<n\),
\(e+m\le(3n+m)/2<2n\); use integrality. For the fully marked
case, NSC22-01 instead gives the strict forest bound under its
hypotheses.

## What is not proved

When a leading space has dimension one, its lower kernel
coefficients need not have a prescribed common vector direction.
The full source Taylor test in §2 is then unavailable at that
vertex. Also the ratio projection of §1 needs distinct velocity
rows. This estimate does not by itself supply any unmarked
continuing component or a pure-only global contradiction.
