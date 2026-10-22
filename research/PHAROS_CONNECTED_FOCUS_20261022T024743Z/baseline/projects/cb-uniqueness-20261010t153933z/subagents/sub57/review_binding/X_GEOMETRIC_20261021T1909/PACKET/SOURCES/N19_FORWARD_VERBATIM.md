### 6.1 The full fixed outgoing problem

On the prescribed ball let
\[
 H=H^1(B_L;\mathbb C),\qquad
 V_0=\{v\in H:v=0\text{ a.e. in }A_0\}.                   \tag{29}
\]
This is a closed subspace. For this smooth volume obstacle it is
exactly the space of zero extensions of exterior \(H^1\) functions
with zero trace on the complete inner wall. To check the correspondence,
the two traces of a whole-ball \(H^1\) function agree across a smooth
wall, so a material-side zero value gives the exterior zero trace.
Conversely a zero exterior trace allows zero extension across the
wall in local smooth charts, with the weak gradient extended by zero.
The outer trace \(\gamma:H\to H^{1/2}(S_L)\) is free; (29) is not
\(H^1_0(B_L\setminus\overline{A_0})\).

Let \(T_{k,L}:H^{1/2}(S_L)\to H^{-1/2}(S_L)\) be the exact outgoing
Dirichlet-to-Neumann map for the exterior of the ball, with normal
pointing out of the ball. The fixed form and original load are
\[
 \begin{split}
 a_{\rm id}(v,w)
 &=\int_{B_L}\left(\nabla v\cdot\nabla\overline w
                              -k^2v\overline w\right)
          -\langle T_{k,L}\gamma v,\gamma w\rangle,\\
 f_p(w)&=\langle\partial_r p-T_{k,L}(p|_{S_L}),\gamma w\rangle.
 \end{split}                                               \tag{30}
\]
The boundary pairing is linear in its first argument and antilinear
in its second. Thus \(f_p\) belongs to the continuous antidual \(V_0'\).

We recall the complete fixed-sphere facts used to prove invertibility,
also supplied in 788781237016f43a, proof Section 1.2, independently of
its capacity argument. In all spherical harmonic degrees
\(\ell=0,1,\ldots\) and all their orders, the DtN multiplier is
\[
 t_\ell=k\frac{(h_\ell^{(1)})'(kL)}{h_\ell^{(1)}(kL)}.
\]
Writing \(h_\ell^{(1)}=j_\ell+i y_\ell\), the real Wronskian
\(j_\ell y_\ell'-j_\ell' y_\ell=(kL)^{-2}\) at the argument \(kL\)
shows that no denominator vanishes and
\(\operatorname{Im}t_\ell=1/(kL^2|h_\ell^{(1)}(kL)|^2)>0\).
The fixed-argument large-degree expansion is
\(t_\ell=-(\ell+1)/L+O((\ell+1)^{-1})\).
It implies boundedness on the stated trace spaces. With \(T_{0,L}\)
having multipliers \(-(\ell+1)/L\), it also implies compactness of
\(T_{k,L}-T_{0,L}:H^{1/2}\to H^{-1/2}\), by truncating its diagonal
in the weighted harmonic norms. Every low mode is retained.

The form
\[
 b(v,w)=\int_{B_L}(\nabla v\cdot\nabla\overline w+v\overline w)
                    -\langle T_{0,L}\gamma v,\gamma w\rangle
\]
is bounded and coercive on \(H\), hence on \(V_0\), because the
boundary term has nonnegative real quadratic form. The difference
\(a_{\rm id}-b\) is compact: its volume term uses the compact
embedding into \(L^2(B_L)\), and its boundary term uses the compact
operator just described. Thus the operator
\(\mathcal A_{\rm id}:V_0\to V_0'\) of \(a_{\rm id}\) is Fredholm of
index zero.

If \(a_{\rm id}(v,w)=0\) for every \(w\in V_0\), taking \(w=v\) and
imaginary parts shows \(\operatorname{Im}\langle
T_{k,L}\gamma v,\gamma v\rangle=0\). The convergent harmonic sum has
strictly positive coefficients in each degree, so \(\gamma v=0\).
Its exact outgoing exterior extension is zero. The variational
identity gives the matching conormal on \(S_L\); extending by that
outgoing solution gives a weak homogeneous Helmholtz solution on
all connected \(G_0\). Unique continuation from the exterior of
the ball makes it zero on \(G_0\). Membership in \(V_0\) makes it
zero in \(A_0\), too. Hence the kernel is zero, and
\[
 \mathcal A_{\rm id}\text{ is invertible},\qquad
 M_0:=\|\mathcal A_{\rm id}^{-1}\|_{V_0'\to V_0}<\infty.    \tag{31}
\]
No interior or shell nonresonance enters this exterior argument.
There is no asserted positive lower bound uniform in \(\ell\) for
the imaginary DtN coefficients.

Green's identity for the actual reference field gives
\[
 a_{\rm id}(u_0,w)=f_p(w)\quad(w\in V_0).                  \tag{32}
\]
The same identity holds on the corresponding inner-zero space for
each admissible obstacle in \(B_R\). Its outer boundary relation is
\(\partial_r U-T_{k,L}\gamma U=\partial_r p-T_{k,L}\gamma p\).
It is \(U-p\) that extends outgoing. This exact relation identifies
the variational field with the actual total field for the unchanged
coefficient-one incident wave.

### 6.2 Pullback and uniform coefficient perturbation

Let \(\Phi\) be as in the statement, write \(\Psi=\Phi^{-1}\), and
temporarily suppose \(t=t(\Phi)<1/2\). Define, on the fixed ball,
\[
 J(x)=D\Phi(x),\qquad j(x)=\det J(x),\qquad
 A(x)=j(x)J(x)^{-1}J(x)^{-T}.                             \tag{33}
\]
The derivative closeness makes \(j>0\). Invertibility and identity
outside \(B_S\) imply \(\Phi(B_L)=B_L\): an interior point could not
map outside the ball, where its image is already its own preimage.
The map is the identity on an entire neighborhood of \(S_L\).

For small enough \(t\), the displacement bound and the positive
distance from \(\overline{A_0}\) to \(\mathbb R^3\setminus B_R\)
give \(\overline{\Phi(A_0)}\subset B_R\). The image \(D=\Phi(A_0)\)
is admissible. Smooth one-sided embedded walls and connected full
exteriors are preserved by a global diffeomorphism.

Set \(v_\Phi=u_D\circ\Phi\) on \(B_L\). This composition includes
the material zero extension, so \(v_\Phi\in V_0\).
Changing variables \(y=\Phi(x)\) in the full physical variational
identity gives
\[
 a_\Phi(v_\Phi,w)=f_p(w)\quad(w\in V_0),                   \tag{34}
\]
where
\[
 a_\Phi(v,w)
 =\int_{B_L}\bigl(A\nabla v\cdot\nabla\overline w
                         -k^2jv\overline w\bigr)
       -\langle T_{k,L}\gamma v,\gamma w\rangle.           \tag{35}
\]
Indeed \(\nabla_y u_D(\Phi x)=J^{-T}\nabla_x v_\Phi\).
The transformed test is \(w\circ\Psi\); on the outer collar it equals
\(w\). Thus neither the complete outer DtN operator, the surface
measure, nor \(f_p\) changes. There is no replacement by a load for
a freely chosen or rescaled incident field.

The finite-dimensional matrix inverse and determinant on
\(\|J-I\|_{\rm op}<1/2\) satisfy
\[
 \|A-I\|_\infty+\|j-1\|_\infty\le C t.
\]
For example, \(\|J^{-1}\|\le(1-t)^{-1}\) and
\(\|J^{-1}-I\|\le t/(1-t)\); the determinant polynomial and the
product in (33) give the displayed bound. Therefore
\[
 \|\mathcal A_\Phi-\mathcal A_{\rm id}\|_{V_0\to V_0'}
                  \le C_a t,                            \tag{36}
\]
with \(C_a\) fixed by \(k\) and the chosen norms. Only first
derivatives of \(\Phi\) occur. No coefficient is differentiated.

For \(M_0C_at<1\), the Neumann inverse on this one fixed space gives
\[
 \|\mathcal A_\Phi^{-1}\|
       \le \frac{M_0}{1-M_0C_at}.
\]
Subtracting (32) from (34) gives the exact equation
\(\mathcal A_\Phi(v_\Phi-u_0)
       =(\mathcal A_{\rm id}-\mathcal A_\Phi)u_0\), hence
\[
 \|v_\Phi-u_0\|_{H^1(B_L)}
 \le \frac{M_0C_a t}{1-M_0C_at}\|u_0\|_{H^1(B_L)}.        \tag{37}
\]
The right side is fixed-reference data times a prescribed map norm.
It is independent of any matching hypothesis or competitor.
This proves response continuity on the fixed reference domain, with
the actual physical outer condition retained.


### 6.3 Return to the physical coordinates, including the zero extension

Estimate (37) is not yet the Eulerian norm required in (1).
We provide that step explicitly. The inverse map obeys
\[
 \|\Psi-\mathrm{id}\|_\infty\le t,\qquad
 \|D\Psi-I\|_\infty\le t/(1-t).                            \tag{38}
\]
For the first inequality write \(x=\Phi(y)\), so
\(\Psi(x)-x=y-\Phi(y)\); the second follows from the inverse
matrix bound at \(y=\Psi(x)\).

Composition by \(\Psi\) is uniformly bounded on \(H^1(B_L)\) for
\(t<1/2\). In fact, change of variables and the Sobolev chain rule give
\[
 \begin{split}
 \|f\circ\Psi\|_2^2
    &=\int_{B_L}|f(y)|^2j(y)\,dy
       \le(1+t)^3\|f\|_2^2,\\
 \|\nabla(f\circ\Psi)\|_2^2
    &\le (1-t)^{-2}(1+t)^3\|\nabla f\|_2^2.
 \end{split}
\]
Thus one fixed \(C_{\rm comp}\) bounds the composition norms for all
these maps. The chain rule follows first for smooth functions and
then by approximation and these same estimates.

For each fixed \(f\in H^1(B_L)\), the compositions also converge
strongly to \(f\), uniformly over maps with \(t(\Phi)\to0\).
Here is the needed uniform argument. Take any smooth \(g\) on a
neighborhood of \(\overline{B_L}\). Such functions are dense in
\(H^1(B_L)\). For this fixed \(g\), the mean value theorem applied
to \(g\) and \(\nabla g\), followed by (38) and the chain rule, gives
\[
 \|g\circ\Psi-g\|_{H^1(B_L)}\le C_g t.
\]
The constant uses only this fixed smooth approximant and the ball;
it puts no bound on a second derivative of the map. Consequently
\[
 \|f\circ\Psi-f\|_{H^1(B_L)}
 \le(C_{\rm comp}+1)\|f-g\|_{H^1(B_L)}+C_g t.              \tag{39}
\]
First choose \(g\) so that the first term is small, then choose \(t\)
so that the second is small. This is fixed-vector strong continuity,
not convergence in operator norm of composition to the identity.

Apply (39) to the fixed zero-extended reference \(f=u_0\). Since
\(u_D=v_\Phi\circ\Psi\) on the entire ball, including \(D\),
\[
 \begin{split}
 \|u_D-u_0\|_{H^1(B_L)}
 &\le C_{\rm comp}\|v_\Phi-u_0\|_{H^1(B_L)}
                    +\|u_0\circ\Psi-u_0\|_{H^1(B_L)}\\
 &\le
 C_{\rm comp}\frac{M_0C_a t}{1-M_0C_at}\|u_0\|_{H^1(B_L)}
 +(C_{\rm comp}+1)\|u_0-g\|_{H^1(B_L)}+C_g t.             \tag{40}
 \end{split}
\]
All quantities on the last line are fixed-reference objects or
prescribed map bounds. For every \(\eta_H>0\), choose \(g\) and then
a positive \(t\)-threshold making this bound less than \(\eta_H\).
This proves exactly the field assertion in (4), uniformly over all
smooth maps satisfying that C1 threshold. Smoothness of the zero
extension across the reference wall was never assumed. The proof
does not claim an Eulerian Lipschitz rate from (37).

