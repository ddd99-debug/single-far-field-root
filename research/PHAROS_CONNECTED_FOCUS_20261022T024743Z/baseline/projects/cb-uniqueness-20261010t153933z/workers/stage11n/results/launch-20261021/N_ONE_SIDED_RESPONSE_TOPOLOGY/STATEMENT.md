# One known body's response neighborhood and its C1 geometric consumer

Worker stage11n, continuation round19. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED.** This is one complete author proposition, not a
fact-graph result. The current assignment authorizes no fact_submit.

## Fixed definitions

Fix a real number \(k>0\) and a unit vector \(d\in\mathbb S^2\) before
choosing obstacles. Keep \(p(x)=e^{ikd\cdot x}\), with coefficient one.
Write \(B_r=\{x\in\mathbb R^3:|x|<r\}\),
\(C\triangle A=(C\setminus A)\cup(A\setminus C)\), and \(|H|\) for
three-dimensional Lebesgue measure. The notation \(K\Subset V\) means
that \(K\) is a compact subset of the open set \(V\).

An admissible obstacle \(C\) is a nonempty bounded open set in
\(\mathbb R^3\), with complete compact embedded one-sided
\(C^\infty\) boundary and connected complete exterior
\(G_C=\mathbb R^3\setminus\overline C\). A legal CB obstacle is an
admissible obstacle whose material is path connected and whose complete
boundary is connected. There is no genus restriction.

For every admissible \(C\), let \(U_C=p+s_C\) be its actual sound-soft
total field on \(G_C\):
\[
 (\Delta+k^2)U_C=0,\qquad U_C|_{\partial C}=0,
 \qquad (\partial_r-ik)s_C(r\omega)=o(r^{-1})
\]
uniformly in \(\omega\in\mathbb S^2\). The complete complex FF4 data are
\[
 s_C(r\omega)=\frac{e^{ikr}}{4\pi r}F_C(\omega;d,k)+O(r^{-2}).
\]
Write \(u_C\in H^1_{\rm loc}(\mathbb R^3;\mathbb C)\) for extension of
\(U_C\) by zero in \(C\). This extension does not satisfy a homogeneous
Helmholtz equation through the wall. All Sobolev norms below include
the full function and all three first derivatives on the entire named
ball, including material. For bounded open \(O\), \(H^1_0(O)\) is the
\(H^1\)-closure of \(C_c^\infty(O)\).

Fix an admissible reference \(A_0\), radii \(0<R<L<\infty\), and
\(\overline{A_0}\subset B_R\). Put \(G_0=G_{A_0}\),
\(U_0=U_{A_0}\), and \(u_0=u_{A_0}\). Assume
\[
 \text{every connected component of }
 \mathcal O_0:=\{x\in G_0:U_0(x)\ne0\}
 \text{ is unbounded}.                                      \tag{W}
\]
This is an independent hypothesis on the actual reference response.
It is not inferred from connectedness of \(G_0\).

For a matched pair \((D,B)\), let \(E(D,B)\) be the unbounded component
of \(G_D\cap G_B\), and set
\[
 O_D=G_D\setminus\overline{E(D,B)}.
\]
This is the complete known-side filled open region, including all
hidden common fluid. It is not replaced by \(B\setminus\overline D\).

A point of a smooth embedded wall is **genuinely nonanalytic** if no
neighborhood of that point in the wall is a real analytic embedded
hypersurface. This concerns the wall as a subset of Euclidean space,
not the analyticity of a chosen smooth parametrization.

## The proposed theorem

**1. Response and measure criterion, with an arbitrary competitor.**
There are positive numbers
\[
 \varepsilon_H=\varepsilon_H(A_0,k,d,R,L),\qquad
 \varepsilon_V=\varepsilon_V(A_0,k,d,R,L)
\]
such that for every legal CB obstacle \(D\) satisfying
\[
 \overline D\subset B_R,\qquad
 \|u_D-u_0\|_{H^1(B_L)}<\varepsilon_H,\qquad
 |D\triangle A_0|<\varepsilon_V,                            \tag{1}
\]
and every legal CB obstacle \(B\),
\[
 \bigl[F_D(\omega;d,k)=F_B(\omega;d,k)
          \text{ for all }\omega\in\mathbb S^2,\quad B\ne D\bigr]
 \quad\Longrightarrow\quad \overline B\Subset D.            \tag{2}
\]
In fact every matched pair under (1) has \(O_D=\varnothing\).
The competitor has no initial size, norm, proximity, curvature,
topology, or nesting budget. The ball \(B_L\) in (1) is any fixed
ball with \(L>R\); it need not initially enclose the competitor.
The thresholds are qualitative, chosen before either \(D\) or \(B\).

**2. The nonanalytic-wall exit.**
With the same thresholds, if \(\partial D\) has at least one genuinely
nonanalytic point, then
\[
 F_D=F_B\text{ on }\mathbb S^2
 \quad\Longrightarrow\quad B=D
 \quad\text{for every legal CB }B.                         \tag{3}
\]
This uses the first conclusion of accepted fact
**9777c4cd61c4e2fd**: the entire outer wall of any original strictly
nested equal-data CB pair is real analytic, including its critical
zeros. No second Dirichlet eigenvalue hypothesis and no norm of the
unknown inner response enter (3).

**3. An independent ambient C1 consumer of both inputs.**
Fix also \(S\) with \(R<S<L\). For a smooth ambient diffeomorphism
\(\Phi:\mathbb R^3\to\mathbb R^3\) equal to the identity outside
\(B_S\), define
\[
 t(\Phi)=\sup_{\mathbb R^3}|\Phi(x)-x|
           +\sup_{\mathbb R^3}\|D\Phi(x)-I\|_{\rm op}.
\]
Here \(D\Phi\) is its Jacobian matrix, and \(I\) the identity matrix.
For every \(\eta_H,\eta_V>0\) there is
\[
 \delta=\delta(A_0,k,d,R,L,S,\eta_H,\eta_V)>0
\]
such that every such smooth diffeomorphism with \(t(\Phi)<\delta\)
has \(D=\Phi(A_0)\) admissible, \(\overline D\subset B_R\), and
\[
 \|u_D-u_0\|_{H^1(B_L)}<\eta_H,\qquad
 |D\triangle A_0|<\eta_V.                                 \tag{4}
\]
The fields in (4) are the actual responses to the same original
coefficient-one \(p\). The proof retains the exact outgoing outer
condition and the zero extension on both materials. It uses no
smallness of the capacity of \(\overline{D\triangle A_0}\).
No bound on any derivative of \(\Phi\) of order at least two is imposed.

Consequently, if \(A_0\) is itself legal CB, there is a single positive
\(\delta_*\), depending only on \(A_0,k,d,R,L,S\), for which every
such \(D=\Phi(A_0)\) with \(t(\Phi)<\delta_*\) satisfies (2).
Every one of these \(D\) having a genuinely nonanalytic wall point
satisfies (3). The map preserves the reference topology; the theorem
does not require the arbitrary competitor to share that topology.
For references merely admissible, (4) still holds; a diffeomorphism
does not turn a non-CB reference into CB.

For a spherical reference \(A_0=B_a(c)\), with \(a>0\) and
\(\overline{B_a(c)}\subset B_R\), hypothesis (W) may be supplied by
**788781237016f43a, part 3**, under exactly its stated complete-series
P1 and positive-radius common-germ P2 analytic premises. Those premises
are retained at their accepted scope; no new sphere-series, C142,
or general-reference zero-set theorem is asserted here.

All conclusions are at fixed \(k,d\) and fixed reference. No uniform
frequency radius, density or genericity statement, or general CB/SC
uniqueness theorem is claimed. C1 is a sufficient geometric topology
proved here, not a claim of optimality among every possible topology.
