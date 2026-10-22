# Finite analytic closed-zero-surface catalog and exact pair consequences

Fix \(k>0\), \(d\in S^2\), and a bounded open obstacle
\(D\subset\mathbb R^3\) with compact one-sided \(C^\infty\)
boundary and connected exterior \(G_D=\mathbb R^3\setminus\overline D\).
Its physical total field is
\[
 U_D(x)=e^{ikd\cdot x}+u_D^s(x),\qquad
 (\Delta+k^2)U_D=0\text{ in }G_D,\qquad
 U_D|_{\partial D}=0,
\]
with outgoing \(u_D^s\). The incident coefficient is exactly one.
Neither \(D\) nor its boundary is assumed connected.

Let \(\mathscr Z_D\) consist of all connected compact embedded
\(C^\infty\) surfaces without boundary \(\Sigma\subset G_D\)
such that \(U_D=0\) identically on \(\Sigma\).
Choose \(R>0\) with \(\overline D\subset B_R\) and
\(|u_D^s(x)|<1/2\) for \(|x|\ge R\). Let \(J\) count the
connected components of \(\{\Re U_D\ne0\}\) in \(G_D\)
which are contained in \(B_R\). For any \(L>R\), put
\[
 M=\#\left\{n\in\mathbb N_+^3:
                    \frac{\pi^2|n|^2}{4L^2}\le k^2\right\}.
\]

Then:

1. Every \(\Sigma\in\mathscr Z_D\) is real analytic everywhere,
   including points where \(\nabla\Re U_D=\nabla\Im U_D=0\).
2. If \(B_\Sigma\) is its bounded side, the enlargement
   \(H_\Sigma=D\cup B_\Sigma\) is a bounded one-sided
   \(C^\infty\) obstacle with connected exterior,
   strictly contains \(D\), and has the same full complex
   far field under the same \(k,d\) and coefficient-one
   incident plane. Its physical total field is
   \(U_D|_{G_{H_\Sigma}}\). The map
   \(\Sigma\mapsto H_\Sigma\) is injective.
3. One has \(J\le M\) and
   \[
                     |\mathscr Z_D|\le2^J-1\le2^M-1.
   \]
   Here \(J\) counts real nodal domains; no halving
   or complex-mode count is asserted.
4. If \(\mathscr Z_D\) is nonempty, there is \(\eta_D>0\)
   such that every surface in it has distance at least
   \(2\eta_D\) from \(\overline D\), and its individual
   outward normal map
   \((q,t)\mapsto q+t\nu_\Sigma(q)\), \(|t|<\eta_D\),
   is a diffeomorphism onto an image contained in \(G_D\).
   Tubes of different surfaces need not be disjoint.

The following consequences hold for every other bounded
one-sided \(C^\infty\) obstacle \(H\), with connected
individual exterior and the same full complex far field
under these unchanged physical assumptions. Let \(E(D,H)\)
be the unbounded component of \(G_D\cap G_H\).

5. If \(\overline D\subset H\), every connected component
   of \(\partial H\) belongs to \(\mathscr Z_D\); hence
   the whole boundary is real analytic and its components
   belong to the finite catalog. Under the weaker
   inclusion \(D\subsetneq H\), this conclusion applies
   to each connected component of \(\partial H\)
   disjoint from \(\partial D\). No classification
   of boundary components meeting \(\partial D\)
   is included in this assertion.
6. For any
   \(q\in\partial H\cap G_D\cap\partial E(D,H)\),
   the full local boundary patch of \(H\) at \(q\)
   is real analytic, including critical points.
   If an entire connected component
   \(\Sigma\subset\partial H\) lies in \(G_D\)
   and meets \(\partial E(D,H)\), it belongs
   to \(\mathscr Z_D\). Thus at most \(2^J-1\)
   different complete components of this type
   occur as \(H\) varies.
7. Suppose
   \(q\in\partial H\cap\partial D\cap\partial E(D,H)\).
   If, as an additional explicit condition,
   \(U_D\) has a Helmholtz extension to a full
   neighborhood of \(q\), agreeing with the
   original field on its exterior side, then
   the full boundary patch of \(H\) through \(q\)
   is real analytic. The existence of that
   extension is not asserted.

No equality of fields on bounded common-exterior components
is assumed or concluded. The catalog and its uniform collar
do not control arbitrary hidden boundaries which have not
been shown to be zero surfaces of \(U_D\) in \(G_D\).
Neither uniqueness of the original far-field fiber nor
a distinct admissible physical pair is asserted.

The full proof is CLOSED_ZERO_SURFACE_CATALOG.md. It uses
the explicitly stated Malgrange--Lebl analytic-set regularity
theorem with its primary locator in SOURCE_ACCESS.md, and
includes the Sobolev nodal-domain estimate, promotion,
and reconstruction arguments in full. No old verifier
verdict is a mathematical premise.
