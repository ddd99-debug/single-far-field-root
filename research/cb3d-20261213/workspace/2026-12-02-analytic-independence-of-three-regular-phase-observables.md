# Three globally regular phase observables admit no global analytic closure, even at axial incidence

## Statement

For any original \(D,k,d,p=e^{ikd\cdot x}\), take its genuine total \(U\) and the real functions
\[
\begin{split}
 \rho&=|U|^2,\qquad J=\operatorname{Im}(\bar U\nabla U),\\
 X_c&=\tfrac12\operatorname{Im}\!\left(e^{-2ic\cdot x}U^2\right),\\
 A&=|J|^2-k^2\rho^2,\qquad B=-J\cdot\nabla\rho ,
                    \qquad c\in\mathbb R^3 .
\end{split}
\]
They are regular real-analytic expressions on the whole own exterior, including every vortex and every complete fluid zero wall. Where \(\psi=\arg U\) is defined, \(X_c=\frac12\rho\sin(2(\psi-c\cdot x))\), \(A=\rho^2(|\nabla\psi|^2-k^2)\), and \(B=\rho^2\Delta\psi\).

If a real-analytic function \(P:\mathbb R^3\to\mathbb R\) obeys \(P(X_c,A,B)=0\) on any nonempty physical fluid open set, then \(P\) vanishes identically. In particular the three observables are algebraically independent on every open subset, even for a body of revolution under axial incidence and for \(c=kd\). No semialgebraic set of dimension at most two can contain that local image. For an axial experiment with \(c\parallel d\) all three can depend locally on only two real spatial coordinates, while their image on each open subset still has this analytic independence.

In fact the far-exterior image of \((X_{kd},A,B)\) accumulates at zero with a tangent cone containing a three-dimensional open cone. For \(c\ne kd\) it accumulates at each \((w,0,0)\), \(-1/2<w<1/2\), with tangent cone equal to \(\mathbb R^3\). The tangent cones here allow arbitrary sequences of physical points tending to spatial infinity and arbitrary positive rescaling of their output displacements. They are already present in the closure of the image outside any chosen large real ball.

This tests exact free-boundary proposals that impose a single globally analytic algebraic or transcendental closure on these three physical quantities throughout a shell neighborhood. A general two-wall solution would only imply their simultaneous zero on the walls; that condition does not impose such a closure on an open set.

## Proof

The current identity \(\operatorname{div}J=0\) follows immediately from the real Helmholtz coefficient. The regular formulas for \(A,B\) follow by using \(\nabla\psi=J/\rho\). All spatial inputs of \(P\) are real analytic, so a local identity continues to the far exterior through the entire connected true fluid, without dividing by either \(\rho\) or \(\nabla\psi\).

Write \(x=r\omega,\ \mu=d\cdot\omega,\ \tau=k(r-d\cdot x)\). The compact physical boundary representation of the outgoing field gives
\[
         U=e^{ikd\cdot x}\left[1+\frac{e^{i\tau}}r
                           (a_0(\omega)+O(r^{-1}))\right],\qquad
                        a_0=F/(4\pi).
\]
In the exact representation the amplitude is smooth in \(\omega,r^{-1}\) through \(r^{-1}=0\), by expanding \(|x-y|-r\) in the compact-source kernel. The nonzero unit plane and Rellich imply \(a_0\not\equiv0\). Direct differentiation gives for \(H(\mu)=2k^2(\mu-1)\)
\[
       A+iB=\frac1r H(\mu)a_0(\omega)e^{i\tau}+O(r^{-2}).            \tag{1}
\]
In detail the phase gradient is \(kd+k(\omega-d)\Re(a_0e^{i\tau})/r+O(r^{-2})\), and \(\Delta\psi=-k^2|\omega-d|^2\Im(a_0e^{i\tau})/r+O(r^{-2})\). Multiplication by \(\rho^2=1+O(r^{-1})\) leaves these first correction terms unchanged. Uniformity, including derivatives of any fixed orders at fixed slow and fast variables, follows from the compact-source representation. These are the same far expansions as in [the local differential rank theorem](./2026-12-02-local-phase-rank-rigidity-of-free-boundary-constructions.md).

At \(c=kd\), \(rX_{kd}=\Im(a_0e^{i\tau})+O(r^{-1})\). Use a small angular chart where \(a_0\ne0,\ -1<\mu<1\). At each fixed direction all desired values of \(t=\tau+\arg a_0\) modulo \(2\pi\) occur along radial sequences tending to infinity. The possible limiting directions include the rays through
\[
       |a_0|(\sin t,\ H(\mu)\cos t,\ H(\mu)\sin t).
\]
Near \(0<t<\pi\), their two projective ratios relative to the first coordinate are \(H(\mu)\cot t\) and \(H(\mu)\). They range over a planar open set because \(H'\ne0\) and \(H\ne0\). Positive rescaling gives the open three-dimensional cone claimed.

Now put \(v=kd-c\ne0\). Pick a fixed real \(\omega_0\) with \(a_0(\omega_0)\ne0,\ \mu_0\ne1\) and \(\omega_0-d\) not parallel to \(v\); every excluded set has empty interior. Fix \(w\in(-1/2,1/2)\), \(s\in\mathbb R\), and a desired outgoing phase \(\tau_*\). Choose \(\chi_0\) so \(\frac12\sin(2\chi_0)=w\) and \(\cos(2\chi_0)\ne0\). For every sufficiently large \(R\) there is \(x_R=R\omega_0+O(1)\) with
\[
                     X_c(x_R)=w+s/R,\qquad
                     k(|x_R|-d\cdot x_R)=\tau_*\pmod {2\pi}.          \tag{2}
\]
Here are details that permit the first coordinate to be fixed to the necessary \(R^{-1}\) accuracy. In an affine two-dimensional plane through \(R\omega_0\), choose fixed tangent directions on which \(v\) and \(k(\omega_0-d)\) have an invertible \(2\times2\) restriction. In its displacement coordinates \(z\), the map \((v\cdot x,\tau(x))\) is an affine map with this fixed derivative up to \(O(R^{-1})\) in \(C^1\) on every fixed displacement ball. Choose the closest lattice representatives of \((\chi_0+\pi n,\tau_*+2\pi m)\) to the values at \(R\omega_0\). The linear preimage displacements are uniformly bounded. On a larger fixed ball the inverse function estimate, or contraction using the fixed inverse derivative, therefore solves for these two actual coordinates and a uniform small interval of changes of the first. At fixed second coordinate in these charts, \(X_c=\frac12\sin(2v\cdot x)+O(R^{-1})\) and its derivative in the first coordinate is \(\cos(2v\cdot x)+O(R^{-1})\). This follows by applying the exact far expansion in the same uniformly bounded displacement chart. The intermediate value theorem near \(\chi_0+\pi n\) gives the first equality of (2) by an \(O_s(R^{-1})\) adjustment.

From (1), (2) it follows that after multiplication by \(R\) the limiting displacements at \((w,0,0)\) include
\[
       (s,\ H(\mu_0)|a_0(\omega_0)|\cos t,\
                         H(\mu_0)|a_0(\omega_0)|\sin t)
                  \qquad(s\in\mathbb R,\ t\in\mathbb R).
\]
Here \(\tau_*\) is free. Positive rescaling gives every vector with nonzero last-two-component norm. The tangent cone as defined above is closed by choosing diagonal sequences, with spatial radii tending to infinity, hence includes the remaining axis as well.

Finally let \(P\) be real analytic near one of the indicated target accumulation points. If it vanishes on the far image and is not the zero germ there, let \(P_m\) be its nonzero lowest-degree homogeneous Taylor part about that point. Along any defining sequence for a nonzero tangent vector, divide by the \(m\)-th power of the displacement norm and take the limit. The polynomial \(P_m\) must vanish on all directions of the attainable open cone, which is impossible. Thus \(P\) is the zero germ. For a function analytic on the whole connected target \(\mathbb R^3\), unique continuation makes it identically zero there. For the semialgebraic assertion, any semialgebraic subset of \(\mathbb R^3\) of dimension below three is contained in the zero set of a nonzero polynomial: partition its defining Boolean combination into finitely many sign conditions on its input polynomials. A nonempty condition with no nontrivial equality is open and would have dimension three. Taking the product of the nonzero defining polynomials handles all other conditions. If a body and incident direction have the stated rotation symmetry, \(X_c,A,B\) are indeed independent of the azimuth about the same axis for \(c\parallel d\), irrespective of this absence of a global analytic relation.
