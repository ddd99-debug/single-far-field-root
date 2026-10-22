# Coefficient-one margin continuity

## One fixed boundary Hilbert space

Put \(p(t)=(t,a(t))\). Let
\(\Phi_t=\Phi_{p(t)}:\Omega_0\to\Omega_t\) be the global collar
diffeomorphism from (H.1a), and use the same symbol for its restriction
\(\Gamma_+^0\to\Gamma_+(t)\). Let \(J_\partial(t)\) be its surface
Jacobian, and write \(\nu_0=\nu_+\) for the reference outer-wall normal.
The map

\[
 {\cal B}_t f
 =J_\partial(t)^{1/2}(f\circ\Phi_t)
\tag{C.1}
\]

is unitary from \(L^2(\Gamma_+(t))\) to
\(L^2(\Gamma_+^0)\).  It removes any ambiguity caused by comparing
subspaces on different boundaries.

Along the IFT curve write \(\Phi_t=\Phi_{p(t)}\),
\(J_t=\det D\Phi_t\), and
\({\sf G}_t=D\Phi_t^{-1}D\Phi_t^{-T}\). The fixed-domain frame from (H.3) is
\(e_j(t)\in H^2(\Omega_0)\cap H_0^1(\Omega_0)\), and its physical
representative \(u_j(t)=U_{p(t)}e_j(t)\) obeys

\[
 u_j(t)(\Phi_t(x))=J_t(x)^{-1/2}e_j(t)(x).
\tag{C.1a}
\]

The moving normal and surface Jacobian are

\[
 \nu_t(\Phi_t(x))=
 \frac{D\Phi_t(x)^{-T}\nu_0(x)}
      {|D\Phi_t(x)^{-T}\nu_0(x)|},
 \qquad
 J_\partial(t)=J_t|D\Phi_t^{-T}\nu_0|.
\tag{C.1b}
\]

Thus the complete pulled normal-trace operator, including both the
inverse-transpose and surface-unitary factors, is

\[
 {\cal N}_tv
 =J_\partial(t)^{1/2}
 \left[
  \frac{D\Phi_t^{-T}\nu_0}{|D\Phi_t^{-T}\nu_0|}
  \mathbin{\cdot}D\Phi_t^{-T}
  \nabla(J_t^{-1/2}v)
 \right]_{\Gamma_+^0}.
\tag{C.1c}
\]

The normal-trace theorem
\(H^2(\Omega_0)\to H^{1/2}(\Gamma_+^0)\), multiplication in Sobolev
spaces by the smooth coefficient fields in (C.1c), and their analytic
dependence show

\[
 t\longmapsto{\cal N}_t
 \quad\hbox{real analytic in }
 {\cal B}(H^2\cap H_0^1,H^{1/2}(\Gamma_+^0)).
\tag{C.1d}
\]

Define

\[
 w_j(t)={\cal B}_t
 \bigl(\partial_{\nu_t}u_j(t)|_{\Gamma_+(t)}\bigr),
 \qquad
 {\cal Q}_t z=z_cw_c(t)+z_sw_s(t).
\tag{C.2}
\]

By (C.1a)--(C.1c), \(w_j(t)={\cal N}_te_j(t)\). The
\({\cal B}(L^2,H^2)\) resolvent analyticity proved in (H.1g) makes the
normalized Riesz frame analytic in \(H^2\); (C.1d) therefore gives

\[
 t\longmapsto w_j(t)
 \quad\text{analytic in }H^{1/2}(\Gamma_+^0),
\tag{C.3}
\]

and in particular in \(L^2(\Gamma_+^0)\).

The two columns in (C.2) are linearly independent. Indeed, if
\(z_cw_c(t)+z_sw_s(t)=0\), the corresponding physical eigenfunction has
both zero Dirichlet and zero Neumann trace on the same outer wall. Extend it
by zero across that wall. Equality of both traces eliminates every
distributional interface term, so the extension solves
\((-\Delta-k^2)u=0\) in a two-sided collar. The imported
\(\mathrm{UCP\text{-}SELF\text{-}001}\) continuation theorem makes it zero
in the connected shell, contradicting linear independence of the Riesz
frame unless \(z_c=z_s=0\). Thus

\[
 G_t={\cal Q}_t^*{\cal Q}_t
\tag{C.4}
\]

is invertible, and the orthogonal projector onto the pulled-back trace
plane is

\[
 \Pi_t={\cal Q}_tG_t^{-1}{\cal Q}_t^*.
\tag{C.5}
\]

Equations (C.3)--(C.5) prove norm-continuity, in fact real analyticity, of
\(\Pi_t\) as an operator on the fixed \(L^2\) space.

## Fixed-domain proof for the physical scattering trace

Here the datum is always the corrected outer-obstacle trace

\[
 q^+_{+,d}(t)
 =\partial_{\nu_t}U_{D_+(t),d}|_{\Gamma_+(t)},
\qquad
 U_{D_+(t),d}=e^{ikd\cdot x}+u^s_t,
\tag{C.6}
\]

where \(u^s_t\) is outgoing and \(U_{D_+(t),d}=0\) on
\(\Gamma_+(t)\).  We now prove the needed continuity rather than posit it.

Choose a sphere \(S_R\) with
\(\overline{D_+(t)}\Subset B_R\) for all small \(t\). Put
\(G_0=B_R\setminus\overline{D_+^0}\) and
\(\Gamma_0=\partial D_+^0\). The normal \(\nu_0\) points from the obstacle
into \(G_0\); the outward normal of \(G_0\) is therefore \(-\nu_0\) on
\(\Gamma_0\) and \(+e_r\) on \(S_R\).

Let \(Y_{\ell m}^R\) be an \(L^2(S_R)\)-orthonormal spherical-harmonic
basis. For \(\varphi=\sum\varphi_{\ell m}Y_{\ell m}^R\), define

\[
 W_\varphi(r,\omega)=
 \sum_{\ell,m}\varphi_{\ell m}
 \frac{h_\ell^{(1)}(kr)}{h_\ell^{(1)}(kR)}
 Y_{\ell m}^R(R\omega),
 \qquad
 \Lambda_R\varphi=
 \sum_{\ell,m}\lambda_\ell\varphi_{\ell m}Y_{\ell m}^R,
\tag{C.6a}
\]

where

\[
 \lambda_\ell=k\frac{(h_\ell^{(1)})'(kR)}{h_\ell^{(1)}(kR)}.
\tag{C.6b}
\]

This definition has no excluded real frequency. Indeed, for \(z=kR>0\),
the exact half-integer Bessel square identity in DLMF 10.49.17--10.49.18
has the form

\[
 |h_\ell^{(1)}(z)|^2=j_\ell(z)^2+y_\ell(z)^2
 =\sum_{q=0}^{\ell}c_{\ell q}z^{-2q-2},
 \qquad c_{\ell q}>0.
\tag{C.6c}
\]

Thus no denominator in (C.6a)--(C.6b) vanishes and

\[
 \operatorname{Re}\lambda_\ell
 =\frac{k}{2}\frac{d}{dz}\log|h_\ell^{(1)}(z)|^2<0.
\tag{C.6d}
\]

The Wronskian identity DLMF 10.50.1 gives

\[
 \operatorname{Im}\lambda_\ell
 =\frac{k}{z^2|h_\ell^{(1)}(z)|^2},
 \qquad 0<\operatorname{Im}\lambda_\ell\le k.
\tag{C.6e}
\]

Finally the fixed-argument large-order formula DLMF 10.19.2 and derivative
recurrence DLMF 10.51.2 give
\[
 \frac{\lambda_\ell}{-(\ell+1)/R}\longrightarrow1 .
\]
After absorbing finitely many initial modes,
\(|\lambda_\ell|\le C_{k,R}(1+\ell)\). In the spectral Sobolev norms this
proves

\[
 \Lambda_R:H^s(S_R)\longrightarrow H^{s-1}(S_R)
 \quad\hbox{bounded for }s=\tfrac12,\tfrac32,
 \qquad
 \operatorname{Re}\langle\Lambda_R\varphi,\varphi\rangle\le0.
\tag{C.6f}
\]

The same mode estimates show that \(W_\varphi\) is an outgoing exterior
solution with trace \(\varphi\), locally in \(H^1\) for
\(\varphi\in H^{1/2}(S_R)\). It is unique: an outgoing zero-trace solution
has in every spherical mode a multiple of \(h_\ell^{(1)}(kr)\), and its
coefficient vanishes at \(r=R\) because (C.6c) makes
\(h_\ell^{(1)}(kR)\ne0\). Thus (C.6a) is the exact outgoing sphere
Dirichlet-to-Neumann map, not an absorbing approximation.

On
\(G_t=B_R\setminus\overline{D_+(t)}\), the total field is equivalently the
unique solution of

\[
\begin{cases}
(\Delta+k^2)U_t=0&\text{in }G_t,\\
U_t=0&\text{on }\Gamma_+(t),\\
(\partial_r-\Lambda_R)U_t
 =(\partial_r-\Lambda_R)e^{ikd\cdot x}&\text{on }S_R.
\end{cases}
\tag{C.7}
\]

We first prove the strong fixed-domain isomorphism at \(t=0\). Set

\[
 V=\{u\in H^1(G_0):\gamma_{\Gamma_0}u=0\}
\]

and, with boundary duality linear in its first entry, define

\[
 a(u,v)=\int_{G_0}
 (\nabla u\mathbin{\cdot}\nabla\bar v-k^2u\bar v)\,dx
 -\langle\Lambda_R\gamma_Ru,\gamma_Rv\rangle.
\tag{C.7a}
\]

The trace theorem and (C.6f) make this form bounded. Moreover

\[
 \operatorname{Re}a(u,u)\ge
 \|\nabla u\|_2^2-k^2\|u\|_2^2,
\tag{C.7b}
\]

so
\(b(u,v)=a(u,v)+(k^2+1)(u,v)_{L^2(G_0)}\) is coercive with
\(\operatorname{Re}b(u,u)\ge\|u\|_{H^1(G_0)}^2\). Lax--Milgram makes
the operator \(B:V\to V^*\) of \(b\) an isomorphism. Rellich compactness
makes \(J:V\to V^*\),
\(\langle Ju,v\rangle=(u,v)_{L^2}\), compact. Therefore the operator
\(A=B-(k^2+1)J\) of \(a\) is Fredholm of index zero.

Its kernel is trivial. If \(Au=0\), interior tests give
\((\Delta+k^2)u=0\), and Green's identity gives
\(\partial_ru=\Lambda_R\gamma_Ru\) on \(S_R\). Put
\(\varphi=\gamma_Ru\) and glue \(u\) in \(G_0\) to \(W_\varphi\) outside
\(S_R\). Equality of the trace and of \(+\partial_r\) removes the
interface distribution, so the glued field is a radiating homogeneous
Helmholtz solution on the connected physical exterior. Moreover,
\[
 0=\operatorname{Im}a(u,u)
   =-\operatorname{Im}
     \langle\Lambda_R\varphi,\varphi\rangle .
\tag{C.7c}
\]
Equations (C.6a), (C.6e), and the outgoing asymptotic DLMF 10.52.4 identify
\[
 \operatorname{Im}\langle\Lambda_R\varphi,\varphi\rangle
 =k\|W_\varphi^\infty\|_{L^2(\mathbb S^2)}^2=0.
\tag{C.7d}
\]
For completeness, this identity is first termwise for finite spherical
sums. Positivity of every coefficient in (C.6c) also gives, for \(r\ge R\),
\[
 r^2\left|
 \frac{h_\ell^{(1)}(kr)}{h_\ell^{(1)}(kR)}
 \right|^2\le R^2
\tag{C.7e}
\]
uniformly in \(\ell\). Equivalently,
\((r/R)|h_\ell^{(1)}(kr)/h_\ell^{(1)}(kR)|\le1\).
The \(q=0\) term gives
\(z^2|h_\ell^{(1)}(z)|^2\ge1\), hence
\(0<\operatorname{Im}\lambda_\ell\le k\). Thus finite truncations converge
from \(H^{1/2}(S_R)\), (C.7e) supplies an \(\ell^2\) dominator for the
fixed-order outgoing limit, and DLMF 10.52.4 gives
\[
 r e^{-ikr}W_\varphi(r,\cdot)
 \longrightarrow W_\varphi^\infty
 \quad\hbox{in }L^2(\mathbb S^2).
\tag{C.7f}
\]
Parseval then proves the far-field identity (C.7d) for the present
\(\varphi\).
Colton--Kress Theorem 2.13 therefore makes the whole glued field zero,
hence \(u=0\). Thus \(A:V\to V^*\) is an isomorphism.

Now put

\[
 X=\{v\in H^2(G_0):\gamma_{\Gamma_0}v=0\},
 \qquad Y=L^2(G_0)\times H^{1/2}(S_R),
\]

and define

\[
 {\mathscr L}_0v=
 \bigl((\Delta+k^2)v,\,
       \partial_rv-\Lambda_R\gamma_Rv\bigr):X\longrightarrow Y.
\tag{C.8}
\]

Boundedness follows from (C.6f) with \(s=3/2\) and the
\(H^2\) trace theorem. Given \((f,g)\in Y\), the isomorphism
\(A:V\to V^*\) supplies a unique \(u\in V\) satisfying

\[
 a(u,v)=-(f,v)_{L^2}+\langle g,\gamma_Rv\rangle
 \quad(v\in V).
\tag{C.8a}
\]

To prove the required \(H^2\) regularity rather than assume it, use the
surjectivity of the full smooth-boundary trace map
\((\gamma,\partial_{n_G}):H^2(G_0)\to
H^{3/2}(\partial G_0)\times H^{1/2}(\partial G_0)\). It supplies
\(E_g\in H^2(G_0)\) with zero Dirichlet trace on both boundary components,
\(\partial_rE_g=g\) on \(S_R\), and
\(\partial_{n_G}E_g=0\) on \(\Gamma_0\). Then \(u_0=u-E_g\) has an
\(L^2\) Helmholtz right side and homogeneous transparent condition. Glue
\(u_0\) to \(W_{\gamma_Ru_0}\) outside \(S_R\). The matching traces and
normal derivatives make the glued function an \(H^1\) distributional
solution with \(L^2\) right side. McLean Theorem 4.16 with \(r=0\) gives
\(H^2\) across \(S_R\). McLean Theorem 4.18(i) with \(r=0\), applied in
inner-wall patches where \(\gamma u_0=0\in H^{3/2}\), gives \(H^2\) up to
\(\Gamma_0\). Interior regularity and a finite cover yield \(u\in X\).
Thus \({\mathscr L}_0:X\to Y\) is onto; its kernel was already shown zero,
and the bounded inverse theorem gives

\[
 {\mathscr L}_0^{-1}\in{\cal B}(Y,X).
\tag{C.8b}
\]

This is the full Fredholm/isomorphism proof at every \(k>0\), not a
principal-symbol or index-homotopy slogan.

In an exterior collar \(x=y+s\nu_0(y)\), set
\[
 \Psi_t(y+s\nu_0(y))
 =y+s\nu_0(y)+\chi(s)H_{p(t)}(y)\nu_0(y),
\tag{C.8c}
\]
where \(\chi(0)=1\) and the cutoff support is disjoint from a neighborhood
of \(S_R\); set \(\Psi_t=\mathrm{id}\) elsewhere. For small \(t\) this is
a smooth diffeomorphism \(G_0\to G_t\), exactly the identity near \(S_R\),
and is real analytic in the finite parameter. Pulling (C.7) back gives
an operator

\[
 {\mathscr L}_t:
 X\longrightarrow
 Y.
\tag{C.8e}
\]

Writing \(K_t=\det D\Psi_t\) and
\({\sf H}_t=D\Psi_t^{-1}D\Psi_t^{-T}\), its interior component is

\[
 {\cal P}_tv=K_t^{-1}\operatorname{div}
 (K_t{\sf H}_t\nabla v)+k^2v,
\tag{C.8f}
\]

while the outer component remains
\(\partial_rv-\Lambda_R\gamma_Rv\), because \(\Psi_t\) is the identity
near \(S_R\). Thus
\(t\mapsto{\mathscr L}_t\) is real analytic in
\({\cal B}(X,Y)\). From (C.8b),
\({\mathscr L}_t={\mathscr L}_0
[I+{\mathscr L}_0^{-1}({\mathscr L}_t-{\mathscr L}_0)]\); after
shrinking the interval, the bracket has a norm-convergent Neumann series.
This proves analytic inversion. With
\[
 v_t={\mathscr L}_t^{-1}(0,g_d),
 \qquad
 g_d=(\partial_r-\Lambda_R)e^{ikd\cdot x}|_{S_R},
\]
the pullback equivalence gives
\(v_t=U_{D_+(t),d}\circ\Psi_t\), and hence

\[
 t\longmapsto v_t
 \quad\text{analytic in }H^2(G_0).
\tag{C.9}
\]

For clarity, the right side of (C.7) is the fixed element
\((0,g_d)\in Y\). Hence (C.9) is
analytic dependence of the coefficient-one total field, not of an
arbitrary surrogate datum. Indeed, if
\(\varphi_s=\gamma_R(U_t-e^{ikd\cdot x})\), the outer condition says
\(\partial_r(U_t-e^{ikd\cdot x})=\Lambda_R\varphi_s\). Gluing \(U_t\)
inside the sphere to \(e^{ikd\cdot x}+W_{\varphi_s}\) outside proves that
it is exactly the physical total field. Conversely, restriction of that
physical field satisfies (C.7).

The pulled physical obstacle trace has the explicit formula

\[
 \widehat q_t
 =J_{\partial,\Psi}(t)^{1/2}
 \left[
  \frac{D\Psi_t^{-T}\nu_0}{|D\Psi_t^{-T}\nu_0|}
  \mathbin{\cdot}D\Psi_t^{-T}\nabla v_t
 \right]_{\Gamma_0}.
\tag{C.9a}
\]

\(J_{\partial,\Psi}(t)=J_\partial(t)\), because
\(\Psi_t|_{\Gamma_0}=\Phi_t|_{\Gamma_+^0}\). Applying the
\(H^2\to H^{1/2}\) normal-trace map to (C.9), and the
analytic multipliers in (C.9a), proves

\[
 \widehat q_t:={\cal B}_t q^+_{+,d}(t)
 \longrightarrow\widehat q_0
 \quad\text{in }H^{1/2}(\Gamma_+^0)
 \hookrightarrow L^2(\Gamma_+^0).
\tag{C.10}
\]

This supplies the shape-continuity step that was not justified in the
historical sketch.  It uses the coefficient-one plane wave throughout;
no arbitrary boundary datum or Herglotz replacement enters.

## Uniform positive distance

In the fixed Hilbert space define

\[
 \delta(t)
 =\operatorname{dist}_{L^2(\Gamma_+(t))}
   \bigl(q^+_{+,d}(t),T_+E_k(\Omega_t)\bigr)
 =\|(I-\Pi_t)\widehat q_t\|_{L^2(\Gamma_+^0)}.
\tag{C.11}
\]

The first equality is preserved by the unitary (C.1).  From (C.5) and
(C.10),

\[
 |\delta(t)-\delta(0)|
 \le
 \|\widehat q_t-\widehat q_0\|_2
 +\|\Pi_t-\Pi_0\|\,\|\widehat q_0\|_2
 +\|\Pi_t-\Pi_0\|\,\|\widehat q_t-\widehat q_0\|_2
 \longrightarrow0.
\tag{C.12}
\]

The exact seed calculation (B.15) gives
\(\delta(0)=\delta_0>0\).  After one final reduction of \(\epsilon\),

\[
 \boxed{\delta(t)\ge c:=\delta_0/2>0
 \quad\text{for every }|t|<\epsilon.}
\tag{C.13}
\]

By the already-established corrected trace-space/collision bridge, (C.13)
places every member strictly outside the collision membership condition.
That bridge is used here as an imported dependency and is not re-proved.
