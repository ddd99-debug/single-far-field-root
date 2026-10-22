# Sphere exterior zero topology and exclusion of compact weak nodal fragments

Execution backend: PHAROS. Author: stage11b, round 7.
Status: **AUTHOR_UNVERIFIED**. This is one conditional bridge using the exact
reviewed C139 P1/P2 input. No native fact submission is authorized or made.

Fix arbitrary \(k>0\), \(a>0\), \(d\in\mathbb S^2\), and \(c\in\mathbb R^3\).
Put
\[
 B=B_a(c)=\{x:|x-c|<a\},\qquad
 G_0=\mathbb R^3\setminus\overline B,\qquad p(x)=e^{ikd\cdot x}.
\]
The coefficient of this single incident plane is one. Let \(U_0=p+s_0\)
be the actual sound-soft total field of \(B\):
\((\Delta+k^2)U_0=0\) in the full exterior \(G_0\), \(U_0=0\) on the
whole sphere, and \(s_0\) satisfies the outgoing Sommerfeld condition.
If the far field is mentioned, its convention is
\(s_0(R\theta)=e^{ikR}F_0(\theta)/(4\pi R)+O(R^{-2})\).

Set \(A=ka\). For \(x\ne c\) define
\[
 t(x)=k|x-c|,\qquad \mu(x)=\frac{(x-c)\cdot d}{|x-c|},\qquad
 Q_A=(A,\infty)\times[-1,1].
\]
Let \(j_\ell,y_\ell\) be the spherical Bessel functions of the first and
second kinds, \(h_\ell^{(1)}=j_\ell+i y_\ell\), and \(P_\ell\) the
Legendre polynomial with \(P_\ell(1)=1\). The complete sphere function is
\[
 W_A(t,\mu)=\sum_{\ell=0}^{\infty}(2\ell+1)i^\ell
 \left[j_\ell(t)-\frac{j_\ell(A)}{h_\ell^{(1)}(A)}
                         h_\ell^{(1)}(t)\right]P_\ell(\mu).
 \tag{1}
\]
No angular degree or complex coefficient is discarded. The following
are the precise external analytic inputs to this proposition.

**P1, reviewed complete sphere response.** For every \(A>0\), (1) has the
holomorphic realization on \(\mathbb C^*\times\mathbb C\), where
\(\mathbb C^*=\mathbb C\setminus\{0\}\), supplied in C139 P1.
The full series and every finite derivative converge on compact
punctured real sets. The function
\[
 \widetilde U_0(x)=e^{ikd\cdot c}W_A(t(x),\mu(x)),\qquad x\ne c,
 \tag{2}
\]
is real analytic, solves Helmholtz on \(\mathbb R^3\setminus\{c\}\),
is invariant under rotations about \(c+\mathbb R d\), and restricts to
the actual \(U_0\) on \(G_0\). It has the uniform real far-region
behavior \(\widetilde U_0=p+O(|x-c|^{-1})\), so is not identically zero.
Define the holomorphic function
\[
 W_A^\sharp(t,\mu)
       =\overline{W_A(\overline t,\overline\mu)}.
 \tag{3}
\]
At real arguments it is the complex conjugate of \(W_A\).

**P2, reviewed positive-radius common-germ law.** For every \(A>0\),
if a nonconstant holomorphic germ
\(\gamma:(\Delta,0)\longrightarrow\mathbb C^*\times\mathbb C\),
where \(\Delta\) is a disk about zero, satisfies
\[
 W_A\circ\gamma=W_A^\sharp\circ\gamma=0,
 \qquad t(\gamma(0))=b\in(0,\infty),
 \tag{4}
\]
then \(b=A\). There is no upper restriction on \(b\), competitor-wall
assumption, or center-location assumption. “Nonconstant” concerns the
germ; its derivative at zero is allowed to vanish.

These are C139 `PROOF.md`, lines 26–36, with its complete carrying
reconstruction in lines 40–166, fixed commit
`7cc51ec9ce79bf19e49b0514fa8bfce5756096df` and the exact source path and
original review bindings recorded in `SOURCE_SCOPE.md`. They are used
as explicit hypotheses here. Neither the old final smooth-competitor
theorem nor an unverified capacity result is a substitute for them.

**Proposition.** Under P1 and P2, define the real meridional zero set and
the physical complex zero and nonzero sets by
\[
 S_A=\{(t,\mu)\in Q_A:W_A(t,\mu)=0\},\quad
 Z_0=\{x\in G_0:U_0(x)=0\},\quad O_0=G_0\setminus Z_0.
\]
Here \(U_0(x)\ne0\) means that its complex value is nonzero, rather than
a sign or nonvanishing condition on either real phase projection.

1. \(S_A\) is relatively closed and discrete in \(Q_A\), including at
   \(\mu=\pm1\). It meets every compact subset of \(Q_A\) in a finite
   set. For \((t,\mu)\in S_A\), let
   \[
   C_{t,\mu}=\left\{c+\frac{t}{k}
       \big(\mu d+\sqrt{1-\mu^2}\,e\big):
       e\in d^\perp,\ |e|=1\right\}.
   \tag{5}
   \]
   Then \(Z_0\) is exactly the disjoint union of these sets. Each is a
   circle when \(|\mu|<1\), and a single point on the symmetry axis
   when \(\mu=\pm1\). There are at most countably many such sets, and
   only finitely many meet any fixed compact subset of \(G_0\). This
   describes the zero set as a set, without requiring nonzero field
   derivatives there.

2. \(O_0\) is open, path connected, and unbounded. It contains the whole
   exterior of a sufficiently large ball about \(c\). In particular,
   it has no bounded connected component.

3. Let \(M\subset O_0\) be any union of complete connected components
   of \(O_0\). Let \(w\in H^1(\mathbb R^3;\mathbb C)\) have compact
   essential support, vanish almost everywhere in \(B\), and satisfy
   on the **full** \(G_0\)
   \[
      w=\mathbf1_M U_0,\qquad
      \nabla w=\mathbf1_M\nabla U_0\quad\text{a.e.}
      \tag{6}
   \]
   Then \(w=0\) as an \(H^1\) element. Thus no such fragment can be
   nonzero in \(G_0\), meaning \(\|w\|_{L^2(G_0)}>0\).
   Equivalently, this excludes the same object supplied as an element
   of \(H_0^1\) of a fixed enclosing ball and extended by zero.

Part 3 is the complete weak-fragment consumer at the specified reference
field. Applying it to an actual sequence remains conditional on that
sequence producing (6), complete component selection, nonzero exterior
mass, material-side vanishing, and compact support. This proposition
does not construct such a sequence or supply its capacity convergence.
It makes no assertion of general CB uniqueness or of a uniform capacity
neighborhood, and does not address the smaller-competitor direction.
