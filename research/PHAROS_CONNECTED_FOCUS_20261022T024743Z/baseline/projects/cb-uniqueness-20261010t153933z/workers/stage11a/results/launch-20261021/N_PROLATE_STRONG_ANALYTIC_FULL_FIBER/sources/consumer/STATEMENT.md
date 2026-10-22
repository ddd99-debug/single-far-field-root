# A finite-domain prolate consumer with a prechosen small-capacity core

Worker stage11r2b, continuation round24. Execution backend: PHAROS.
Status: AUTHOR_UNVERIFIED. This is one complete conditional proof attempt.
No fact_submit is authorized or made. The actual forward extension below
is an independent premise, not a conclusion of this packet.

## Physical definitions

Fix arbitrary \(k>0\), \(d\in S^2\), and the coefficient-one incident wave
\(p(x)=\exp(ikd\cdot x)\). A legal CB obstacle is a nonempty bounded open
material \(A\subset\mathbb R^3\), path connected, with complete compact
embedded one-sided \(C^\infty\) connected boundary and connected own exterior
\(G_A=\mathbb R^3\setminus\overline A\). There is no genus restriction.
Its actual total field \(U_A=p+s_A\) solves
\[
 (\Delta+k^2)U_A=0\text{ in }G_A,\qquad U_A|_{\partial A}=0,
\]
and \(s_A\) is outgoing. The full complex far field uses FF4:
\[
 s_A(r\theta)=\frac{e^{ikr}}{4\pi r}F_A(\theta;d,k)+O(r^{-2}).
\]
Set
\[
 \mathcal F_{k,d}(A)=\{B:\ B\text{ is legal CB and }F_B=F_A
                         \text{ on the whole }S^2\}.
\]
For a compact real set \(C\), use the energy normalization
\[
 \operatorname{cap}_N(C)=
 \inf_{\substack{\varphi\in C_c^\infty(\mathbb R^3;\mathbb R)\\
                  \varphi\geq1\ {\rm near}\ C}}
                  \int_{\mathbb R^3}|\nabla\varphi|^2 .
 \tag{1}
\]
Let \(\varepsilon_{043}(k,R)>0\) denote any threshold from the exact
reviewed C043 phase031(B): every smooth admissible reference with
connected own exterior, closure in \(B_R(c)\), and capacity below this
threshold is uniquely determined among all admissible competitors by
the same coefficient-one plane and full complex far field. That
competitor has no size, location, topology, or response-norm bound.
The threshold is uniform in \(c,d\). Only this historical clause is used.

## Fixed prolate geometry and supplied domains

Fix any \(c\in\mathbb R^3\), focal length \(f>0\), and level \(\xi_0>1\).
For \(\omega\in S^2\) put \(\eta=d\cdot\omega\),
\(\omega_\perp=\omega-\eta d\), and
\[
 X(\xi,\omega)=c+f\bigl(\sqrt{\xi^2-1}\,\omega_\perp+\xi\eta d\bigr),
 \qquad \xi>1.
 \tag{2}
\]
Define
\[
 \Sigma=\{c+sd:|s|\leq f\},\quad
 \xi(x)=\frac{|x-c-fd|+|x-c+fd|}{2f},\quad
 N_b=\{x:\xi(x)<b\},\quad K_b=\overline{N_b},\quad E=N_{\xi_0}.
 \tag{3}
\]
The inverse angular coordinate off \(\Sigma\) is denoted \(\omega(x)\).
Thus \(E\) has semiaxes \(f\xi_0,f\sqrt{\xi_0^2-1},
f\sqrt{\xi_0^2-1}\), with its long axis parallel to the original \(d\).

Choose a fixed \(R_c>f\). Choose \(b_c\), before any perturbation or
competitor, with
\[
 1<b_c<\min(\xi_0,R_c/f),\qquad
 \frac{8\pi f}{\log((b_c+1)/(b_c-1))}
                         <\varepsilon_{043}(k,R_c).
 \tag{4}
\]
Such a choice always exists, with \(f\) held fixed. The proof establishes
the exact formula
\[
 \operatorname{cap}_N(K_b)=
                  \frac{8\pi f}{\log((b+1)/(b-1))}.
 \tag{5}
\]
In particular \(K_{b_c}\Subset E\cap B_{R_c}(c)\).

Fix any \(1<\xi_*<b_c<\xi_0<L<\infty\), and the whole real shell
\[
 K=X([\xi_*,L]\times S^2).
\]
For \(\tau>0\) let
\[
 T_\tau(K)=\{z\in\mathbb C^3:\operatorname{dist}_{\mathbb C^3}(z,K)<\tau\}.
 \tag{6}
\]
The norm and distance here are Hermitian Euclidean ones. The dot product
in complex algebraic formulas is bilinear. For any finite \(S>0\), write
\[
 Q=\{\omega\in\mathbb C^3:\omega\cdot\omega=1\},\qquad
 Q_S=\{\omega\in Q:|\operatorname{Im}\omega|<S\},\qquad
 \|g\|_S=\sup_{Q_S}|g|.
 \tag{7}
\]
Holomorphy near \(\overline{Q_S}\) means holomorphy on a neighborhood
of that compact set in the complex manifold \(Q\).

Let \(\widetilde U_E\) be the exact original-plane C140 continuation
on \(\mathbb R^3\setminus\Sigma\). Its full, jointly holomorphic
representation is
\[
 \widetilde U_E(X(\xi,\omega))
      =e^{ikd\cdot c}W_0(\xi,d\cdot\omega),
 \qquad (\xi,\eta)\in(\mathbb C\setminus[-1,1])\times\mathbb C.
 \tag{8}
\]
This is the actual all-mode field of C140, not a formal separated
solution or a freely chosen illumination. There is a fixed
\(\tau_{\rm geom}>0\), depending only on the reference and \(K\),
such that it has a single-valued holomorphic Helmholtz realization
\(H_0\) on \(T_{2\tau_{\rm geom}}(K)\), described by focal-distance
branches in the proof.

## Conditional full-fiber theorem

For every fixed finite \(S>0\), and every fixed
\(0<\tau_+\leq\tau_{\rm geom}\), there are
\[
 \epsilon>0,\qquad \delta>0
 \tag{9}
\]
depending only on the data already fixed, such that the following holds.
Let \(g\) be holomorphic near \(\overline{Q_S}\), real on the real
sphere, with \(\|g\|_S<\epsilon\). Define
\[
 D_g=\Sigma\ \cup\
 \{x\notin\Sigma:\ 1<\xi(x)<\xi_0+g(\omega(x))\}.
 \tag{10}
\]
It is a legal CB obstacle with its entire boundary
\(\{X(\xi_0+g(\omega),\omega):\omega\in S^2\}\).

Suppose, independently of every hypothetical matching competitor, a
single-valued function \(H_g\) is supplied such that
\[
 \begin{split}
 &H_g\text{ is holomorphic on the entire }T_{\tau_+}(K),\\
 &(\partial_{z_1}^2+\partial_{z_2}^2+\partial_{z_3}^2+k^2)H_g=0,\\
 &H_g(x)=U_{D_g}(x)\quad
       \text{for every real }x\in G_{D_g}\cap T_{\tau_+}(K),\\
 &\sup_{T_{\tau_+}(K)}|H_g-H_0|<\delta.
 \end{split}
 \tag{11}
\]
Then
\[
                         \mathcal F_{k,d}(D_g)=\{D_g\}.
 \tag{12}
\]
The proof first excludes every strict-inner matching legal \(B\),
\(\overline B\Subset D_g\), by the finite-domain/core argument.
It then certifies the exact C142 C0–C4 conditions for this reference,
uses accepted fact \(f0504a2b98a31670\), part 4, to obtain the reference
condition (W), and constructs a global ambient \(C^1\)-small smooth
diffeomorphism to apply that fact's part 2. Thus strict containment
is derived for every distinct member of the full fiber; it is not
an extra hypothesis of (12).

No assumption on \(B\)'s proximity, analyticity, size, position, genus,
focal-segment containment, source norm, spectral gap, or resonance is
made. All its material, its complete wall, and the full hidden-fluid
scope of the native reduction remain included. No uniformity over
\(k,f,\xi_0\) or as \(\xi_*\downarrow1\) is asserted.

The tube width has no lower bound depending on \(B\), the core depth,
or a working chart. Smaller fixed real shells and smaller complex
products are chosen inside the supplied tube after \(S,\tau_+\) are
fixed. A forward theorem supplying a larger tube can simply restrict
to \(\min(\tau_+,\tau_{\rm geom})\). If an independent forward theorem
proves (11) with error at most \(C\|g\|_S\), the two error thresholds
are met by further reducing \(\epsilon\) below \(\delta/(1+C)\).
This implication does not supply that forward theorem.

The direct native predecessor is \(f0504a2b98a31670\) at the displayed
scopes. Exact historical C043, C140, and C142 inputs, actual reviews,
and source identities are retained in SOURCE_SCOPE.md and sources/.
The completed spherical consumer and its acceptance inside
\(c9b870abbc056ca4\) are method history, not newly proved claims here.
The result is conditional on (11); it is not an unconditional
perturbed-prolate theorem or the general CB/SC uniqueness theorem.
