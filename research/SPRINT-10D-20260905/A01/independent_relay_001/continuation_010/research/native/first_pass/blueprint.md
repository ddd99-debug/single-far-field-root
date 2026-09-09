# Working blueprint: continuation 010

Terminal verdict: CHECKPOINT. This document contains complete scoped author
proof packets and an explicitly unresolved original target. No original
verified proof is claimed. Separate controller verification of the scoped
packets is pending. See RESULT.md and VERIFICATION_HANDOFF.md.

The original mathematical statement is reproduced verbatim at the end.
The administrative current input is preserved in ORIGINAL_INPUT_FROZEN.md.


---

<!-- Complete current packet: analytic_gauge.md -->

# Analytic realization of the entire canonical shell jet

Author worker: analytic_gauge, configured GPT-6 Astra / ultra.
RH_MODE=RETHLAS_ONLY. Allowed history: the continuation_010 input and its supplied references, together with fresh work and public primary literature. This is a complete scoped candidate for controller verification; no verifier call is asserted here. The original fixed-plane inverse problem is not claimed solved.

All parameter series use coefficients of \(t^n\), not unscaled derivatives. The wavenumber in this auxiliary theorem is exactly one. Write \(z=\theta_z\), \(\Psi=\theta_x+i\theta_y\), and \(h_l=j_l+i y_l\). The symbols used for graph corrections are separate from \(h_l\).

# Definition: the exact supplied canonical data

## statement

Let \(a<b\) be the first two positive zeros of \(j_1\), let \(\kappa_R=j_1'(R)\), and put

\[
\Omega_0=\{a<|x|<b\},\qquad U_0=j_1(r)\Psi,\qquad p=e^{ix_z},
\qquad \tau={y_1(b)\over y_1(a)}={a^2\kappa_a\over b^2\kappa_b}.
\]

The five real controls are

\[
q_1=1,\quad q_2=\theta_x^2-\theta_y^2,\quad q_3=2\theta_x\theta_y,
\quad q_4=2\theta_x\theta_z,\quad q_5=2\theta_y\theta_z;
\qquad \mathcal Q=\operatorname{span}_{\mathbb R}\{q_1,\ldots,q_5\}.
\]

The following definitions specify the actual seed; in particular the outer cubic graph coefficient is not set to zero.

The supplied canonical first-order field is

\[
 W_p=p+V_p,\qquad U_1=W_p-U_0,
\]

where, in the unnormalized associated-Legendre notation of the supplied construction,

\[
 V_p=\sum_{l\ge0}{X_l h_l(r)\over h_l(a)}P_l(z)
       +\Psi^2\sum_{l\ge2}{Y_l h_l(r)\over h_l(a)}P_l''(z),
\]
\[
 K_R(z)=\sum_{l\ge2}{Y_l h_l(R)\over h_l(a)}P_l''(z),
 \qquad f_R=-{2\operatorname{Re}(\Psi K_R)\over\kappa_R}.
\]

Here \(Y_l=S_l-S_{l+2}\), with \(S=H^{-1}q\in\ell^\infty\) for the exact infinite operator in Sections 4--7 of the full first-order carrying proof; \(X_l=\overline{(BY)_l}-(2l+1)i^l j_l(a)\). The symbols \(H,B,q\) in that sentence are the explicitly defined seed sequence operators, not the spectral matrix used later. The exact whole-sphere identities are

\[
 W_p(R\theta)=-\kappa_R\Psi f_R,
 \qquad U_1(R\theta)=-\kappa_R\Psi f_R.                    \tag{D1}
\]

For a compatible trace pair \(F_a,F_b\), define the canonical interpolation operator \(\mathcal I(F_a,F_b)\) by its total \(j/y\) coefficients

\[
 A_{lm}={F_{a,lm}y_l(b)-F_{b,lm}y_l(a)\over\Delta_l},\qquad
 B_{lm}={j_l(a)F_{b,lm}-j_l(b)F_{a,lm}\over\Delta_l}\quad(l\ne1),
 \qquad \Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a),
\]
\[
 A_{1m}=0,\qquad B_{1m}=F_{a,1m}/y_1(a).                \tag{D2}
\]

Compatibility means \(P_1F_b=\tau P_1F_a\); \(P_1\) is the complex orthogonal degree-one spherical projection. The field is \(\sum(A_{lm}j_l+B_{lm}y_l)Y_{lm}\). Its entire incident and outgoing parts are respectively \(\sum(A_{lm}+iB_{lm})j_lY_{lm}\) and \(\sum(-iB_{lm})h_lY_{lm}\). This explicitly distinguishes total regular coefficients \(A_{lm}\) from incident coefficients \(A_{lm}+iB_{lm}\).

For order two set \(Q_R^{(2)}=f_R\partial_r W_p(R)\) and write

\[
 P_1(Q_b^{(2)}-\tau Q_a^{(2)})=\delta_+^{(2)}\Psi+\delta_-^{(2)}\bar\Psi.
\]

The coefficient \(\delta_+^{(2)}\) is real. Define

\[
 e_b^{(2)}=0,\qquad e_a^{(2)}={1\over\tau\kappa_a}
 \left\{\delta_+^{(2)}+{5\over4}
 [\delta_-^{(2)}\bar\Psi^2+\overline{\delta_-^{(2)}}\Psi^2]\right\},
\]
\[
 F_R^{(2)}=-Q_R^{(2)}-\kappa_R\Psi e_R^{(2)},\qquad
 U_2=\mathcal I(F_a^{(2)},F_b^{(2)}),\qquad
 g_R=e_R^{(2)}+f_R+f_R^2/R.                              \tag{D3}
\]

For order three define

\[
 Q_R^{(3)}=f_R U_2'(R)+g_R U_1'(R)+\tfrac12 f_R^2U_1''(R),
 \qquad c_R=(8/R^2-1)/6,
\]
\[
 P_1(Q_b^{(3)}-\tau Q_a^{(3)})
 =\delta_+^{(3)}\Psi+\delta_-^{(3)}\bar\Psi+\delta_0^{(3)}z.
\]

Again \(\delta_+^{(3)}\in\mathbb R\). Put

\[
 \eta_b=0,\quad \eta_a={1\over\tau\kappa_a}\left\{
 \delta_+^{(3)}+{5\over4}[\delta_-^{(3)}\bar\Psi^2+
 \overline{\delta_-^{(3)}}\Psi^2]
 +{5\over2}[\delta_0^{(3)}z\bar\Psi+
 \overline{\delta_0^{(3)}}z\Psi]\right\},
\]
\[
 F_R^{(3)}=-Q_R^{(3)}-\kappa_R\Psi\eta_R,\quad
 U_3=\mathcal I(F_a^{(3)},F_b^{(3)}),\quad
 h_R=\eta_R+2f_Rg_R/R-c_R f_R^3.                         \tag{D4}
\]

In particular \(h_b=2f_bg_b/b-c_bf_b^3\), generally nonzero. These are the actual frozen cubic coefficients, not the different endpoint-preserving choice of incident coefficient \(-v_2\).

For \(n\ge4\), let \(\rho_{R,1}=f_R,\rho_{R,2}=g_R,\rho_{R,3}=h_R\). If lower terms have been defined, set

\[
 L_{R,n}=\sum_{j=0}^{n-1}\sum_{s=1}^{n-j}{\partial_r^sU_j(R)\over s!}
 \sum_{\substack{k_1+\cdots+k_s=n-j\\1\le k_i\le n-1}}
 \rho_{R,k_1}\cdots\rho_{R,k_s},                         \tag{D5}
\]
\[
 P_1(L_{b,n}-\tau L_{a,n})=\delta_+\Psi+\delta_-\bar\Psi+\delta_0z,
\]
\[
 \rho_{b,n}=0,\quad
 \rho_{a,n}={1\over\tau\kappa_a}\left\{\delta_+
 +{5\over4}(\delta_-\bar\Psi^2+\bar\delta_-\Psi^2)
 +{5\over2}(\delta_0z\bar\Psi+\bar\delta_0z\Psi)\right\}\in\mathcal Q,
\]
\[
 U_n=\mathcal I(-L_{a,n}-\kappa_a\Psi\rho_{a,n},
                       -L_{b,n}).                       \tag{D6}
\]

These definitions uniquely specify the canonical sequence used below.

## dependencies and justification

The full supplied `CANONICAL_ALL_FINITE_ORDERS_FULL_PROOF.md` is the carrying reference, specifically its first 511 lines, its direct third-order proof at lines 514--932, quadratic proof at lines 1246--1615, and full first-order construction at lines 1620--2091, with executable certificate beginning at line 2094. No verdict in that file is used as a mathematical premise. The independent analytic-first-jet reference supplies the model for the spectral construction; the new gauge and the all-order argument below are derived here.

The needed seed facts are the identities (D1)--(D6), reality and analyticity of the graph coefficients, and smooth Helmholtz extensions of every fixed \(U_n\) to \(r>0\). To make this dependency explicit: the seed finite blocks have two 64-by-64 complex ball inverses of infinity norm below 1000 on the complete root boxes. The all-tail estimates in the supplied proof give 
\(\|H-H_0\|<10^{-200}\), hence \(\|H^{-1}\|<2000\), and
\[
 |S_l|\le C16^l/(2l-3)!!+30l\,{8^{2l-3}\over(2l-5)!!(2l-3)!!}\|S\|_\infty.
\]
They imply \(|X_l|+|Y_l|\le CA^l/l!\). The first-order series and all its derivatives therefore converge on every compact annulus in \(r>0\), and (D1) holds also at the two zeros of \(\Psi\), without division by \(\Psi\).

The exact supplied Arb code was extracted without algorithmic changes into `analytic_gauge_seed_replay.py` and rerun with the installed authorized interpreter, at 768 bits. Its fresh JSON and stdout are `logs/relay001/continuation_010/analytic_gauge_seed_replay.json` and `.log`. It passed both finite-block inverses, both root isolations, and the displayed tail constants. This rerun does not replace the written infinite-tail argument.

For higher orders the elementary finite-azimuth angular algebra of functions \(\Psi^mF(z)\) or \(\bar\Psi^{-m}F(z)\), with entire amplitudes of finite exponential type, is closed under finite products and conjugation. Its spherical coefficients have bounds \(CA^l/l!\). The radial estimates
\[
 |h_l(r)|\le (2l-1)!!r^{-l-1}e^{r^2/(l+1)},\quad
 |j_l(r)|\le {r^l\over(2l+1)!!}e^{r^2/(2(2l+3))}
\]
and the determinant lower bound \(\Delta_l\ge (b/a)^l/[8a(2l+1)]\) for sufficiently large \(l\) yield \(|A_{lm}|\le CA^l\) and \(|B_{lm}|\le CA^l/(l!)^2\) in (D2). Thus every fixed interpolated coefficient is a genuine smooth field throughout \(r>0\), with an entire regular incident part and an outgoing remainder. The finite exceptional degrees are covered by the nonvanishing proof below. The constants here may depend on the order \(n\); no convergence in \(n\) is imported.

The second-order identity following from (D3) is exactly
\[
 U_2(R)+f_RU_1'(R)+\kappa_R\Psi(g_R-f_R^2/R)=0.          \tag{D7}
\]
The Bessel equation gives \(j_1''(R)=-2\kappa_R/R\) and \(j_1'''(R)=(8/R^2-1)\kappa_R\). Thus the third-order identity from (D4) is exactly
\[
 U_3+f_RU_2'+g_RU_1'+\tfrac12f_R^2U_1''
 -2\kappa_R\Psi f_Rg_R/R+c_R\kappa_R\Psi f_R^3
 +\kappa_R\Psi h_R=0                                  \tag{D8}
\]
on \(r=R\). This checks every nonlinear cubic term.

For completeness, the real compatibility in (D6) is not a sixth equation left unsolved. For the finite genuine Helmholtz polynomial \(P=\sum_{j<n}t^jU_j\), its trace on the lower graph begins with \(t^nL_{R,n}\). Conservation of \(\operatorname{Im}(\bar P\nabla P)\) on the actual moving annulus, with each graph given its outward-from-the-ball normal, gives at that first nonzero order
\[
 b^2\kappa_b\operatorname{Im}\int\bar\Psi L_{b,n}
 =a^2\kappa_a\operatorname{Im}\int\bar\Psi L_{a,n}.
\]
Normal, area, and normal-derivative corrections start at the next order, since the trace already vanishes through \(n-1\). Therefore \(\operatorname{Im}\delta_+=0\). The same argument at degree three gives (D4); for degree two one can use the exact current of \(W_p\). The projection identities in the next lemma prove (D6) corrects precisely all three complex degree-one trace equations. Adding \(t^nU_n,t^n\rho_{R,n}\) then makes the full degree-\(n\) boundary Taylor coefficient zero. This establishes the formal sequence with no convergence assertion yet.

# Lemma 1: base cluster, exact gauge, and the five real controls

## statement

Set
\[
 s=\sqrt{3/(4\pi)},\quad Y_i=s\theta_i\ (i=x,y,z),\quad
 N=\int_a^b j_1(r)^2r^2\,dr>0,\quad \phi_i=j_1(r)Y_i/\sqrt N.
\]
The real Dirichlet eigenspace at eigenvalue one in \(\Omega_0\) is exactly the span of the three orthonormal functions \(\phi_i\). For any fixed \(R_*\in(a,b)\), define on fields smooth near that sphere
\[
 \mathcal L_i(W)=R_*^2\int_{S^2}
 [W(R_*\theta)y_1'(R_*)Y_i
       -y_1(R_*)Y_i\partial_rW(R_*\theta)]\,d\theta.    \tag{1.1}
\]
For a Helmholtz solution \(W\), this is exactly its total \(j_1Y_i\) coefficient, so \(\mathcal L_i(\phi_j)=N^{-1/2}\delta_{ij}\). The map \(v\mapsto P_1(\Psi v)\) from \(\mathcal Q\) is injective and has real rank five, with image precisely the degree-one complex fields whose \(\Psi\) coefficient is real.

## proof

Separation into all spherical harmonics reduces the base kernel to the determinants \(\Delta_l\). The spherical Wronskian is
\[
 j_l(r)y_l'(r)-j_l'(r)y_l(r)=1/r^2.                    \tag{1.2}
\]
It follows directly from the radial ODE (the left side times \(r^2\) is constant), with its constant equal to one from \(j_l\sim r^l/(2l+1)!!\), \(y_l\sim-(2l-1)!!r^{-l-1}\) at positive \(r\downarrow0\). In particular \(y_1(R)=-1/(R^2\kappa_R)\), verifying the sign and formula for \(\tau\).

The positive finite identity
\[
 r^2|h_l(r)|^2=Q_l(r)=\sum_{m=0}^l
 {(l+m)!\over(l-m)!}{\binom{2m}{m}\over4^m r^{2m}}
\]
follows by the spherical recurrence, or from the third-order ODE for a squared radial solution and the coefficient ratio
\(c_{m+1}/c_m=(2m+1)(l(l+1)-m(m+1))/(2m+2)\), starting with \(c_0=1\).
For \(l\ge2\), \(Q_l>Q_1\). The continuous phase of \(h_l\) has derivative \(1/Q_l\) by (1.2). Between consecutive \(j_1\) zeros, the \(l=1\) phase increases by exactly \(\pi\); it is strictly increasing and the real part has no intervening zero. Every \(l\ge2\) increment is strictly between zero and \(\pi\), so \(\Delta_l>0\). For \(l=0\), \(\Delta_0=\sin(b-a)/(ab)\ne0\), since
\(a=\pi+\arctan a\), \(b=2\pi+\arctan b\), and \(\pi<b-a<3\pi/2\).
At \(l=1\), the radial Dirichlet kernel is exactly the multiples of \(j_1\). This proves the kernel statement. The bounded smooth Dirichlet Laplacian has compact resolvent, so this three-dimensional cluster is isolated.

Orthogonal projection of \(W\) onto \(Y_i\) satisfies the degree-one radial ODE, hence is \(A_i j_1+B_i y_1\). Inserting this into (1.1) and using (1.2) gives \(A_i\), with no further normalization or sign. The pairing is complex linear on complex fields; its restriction to real fields is real linear. On genuine Helmholtz fields it is independent of the chosen homologous sphere by Green's identity, but this independence will never be applied to off-constraint frame functions.

Finally
\[
 P_1(\Psi)=\Psi,\quad P_1(\Psi\bar\Psi^2)=\tfrac45\bar\Psi,
 \quad P_1(\Psi^3)=0,
\]
\[
 P_1(\Psi z\bar\Psi)=\tfrac25z,\quad P_1(\Psi z\Psi)=0. \tag{1.3}
\]
The nonzero ratios are \(\int(1-z^2)^2/\int(1-z^2)=4/5\) and \(\int z^2(1-z^2)/\int z^2=2/5\); the zero terms have incompatible azimuthal orders. Every real \(v\in\mathcal Q\) can be written uniquely as \(a_0+\xi\bar\Psi^2+\bar\xi\Psi^2+\eta z\bar\Psi+\bar\eta z\Psi\), for \(a_0\in\mathbb R\), \(\xi,\eta\in\mathbb C\). Formula (1.3) proves injectivity and surjectivity onto the stated hyperplane. Necessity of the real \(\Psi\) coefficient also follows from \(\int\bar\Psi\Psi v\in\mathbb R\). This is the full real-five versus complex-three calculation. ∎

# Lemma 2: an analytic cluster frame with a fixed-sphere trace gauge

## statement

For \(\lambda=(t,\beta)\in\mathbb R\times\mathbb R^5\) near zero, let
\[
 d_a=t f_a+t^2g_a+t^3h_a+\sum_j\beta_jq_j,\qquad
 d_b=t f_b+t^2g_b+t^3h_b,
\]
and let \(\Omega_\lambda\) be the annulus between \(r=a+d_a\) and \(r=b+d_b\). There is a smooth radial pullback \(T_\lambda\), equal to the identity on a fixed middle annulus, and a real analytic orthonormal rank-three frame \(E_\lambda\) of the pulled-back Dirichlet spectral cluster near one. There is a real analytic symmetric three-by-three matrix \(\mathscr B(\lambda)\), with \(\mathscr B(0)=0\), such that
\[
 (A_\lambda-1)E_\lambda=E_\lambda\mathscr B(\lambda),    \tag{2.1}
\]
where \(A_\lambda\) is the unitarily pulled-back Dirichlet Laplacian. The real matrix
\[
 G_{ij}(\lambda)=\mathcal L_i(Q_\lambda^{-1}E_\lambda e_j)
                                                               \tag{2.2}
\]
is real analytic on the full parameter neighborhood, and \(G(0)=N^{-1/2}I\). The pairing in (2.2) is always taken on the same fixed sphere.

## proof

Choose \(a<a_1<R_*<b_1<b\), and smooth radial cutoffs \(\chi_a,\chi_b\) which equal one near their respective endpoints and vanish on a neighborhood of \([a_1,b_1]\), with disjoint supports. Define
\[
 T_\lambda(r,\theta)=[r+\chi_a(r)d_a(\theta)+\chi_b(r)d_b(\theta)]\theta.
                                                               \tag{2.3}
\]
The radial derivative stays positive for small parameters; the radius stays positive. This is a diffeomorphism onto the graph annulus, smooth up to the boundary, analytic in the six parameters in every spatial \(C^m\) norm. It is the identity with all derivatives on the fixed middle annulus. Put \(J_\lambda=\det DT_\lambda>0\), and
\[
 Q_\lambda u=J_\lambda^{1/2}(u\circ T_\lambda).
\]
This is unitary from the moving \(L^2\) space to \(L^2(\Omega_0)\).

The fixed form domain is \(V=H_0^1(\Omega_0)\). The exact pulled-back form is
\[
 a_\lambda(v,w)=\int_{\Omega_0}J_\lambda
 DT_\lambda^{-T}\nabla(J_\lambda^{-1/2}v)\cdot
 DT_\lambda^{-T}\nabla(J_\lambda^{-1/2}w).
                                                               \tag{2.4}
\]
Use the sesquilinear version for real parameters on a complex Hilbert space, and complexify the real coefficient power series to discuss holomorphy. The coefficients and their derivatives are analytic in parameters. Adding the \(L^2\) inner product yields a coercive form uniformly near zero. Lax--Milgram and the operator Neumann formula give an analytic compact inverse \(C_\lambda=(A_\lambda+1)^{-1}\) on the fixed \(L^2\) space. Compactness follows from the bounded \(H_0^1\) image and Rellich compact embedding.

Take a small fixed contour around (1/2), containing no other spectrum of \(C_0\) and not containing zero. The Neumann formula for the contour resolvent gives an analytic Riesz projection
\[
 P_\lambda={1\over2\pi i}\oint(z-C_\lambda)^{-1}\,dz.
\]
It has rank three by \(\|P_\lambda-P_0\|<1\). For real parameters it is real and orthogonal. Write \(\Phi e_i=\phi_i\), and set
\[
 M_\lambda=\Phi^*P_\lambda\Phi,\qquad
 E_\lambda=P_\lambda\Phi M_\lambda^{-1/2}.              \tag{2.5}
\]
The inverse square root has a convergent power series near \(I\), so this is a real analytic orthonormal frame, with \(E_0=\Phi\). No analytic diagonalization of individual eigenvectors in several parameters is used.

The frame is analytic in every Sobolev norm up to the fixed boundary. Here are the regularity details needed for the trace claim. On a fixed small complex parameter neighborhood, the complexified form remains invertible \(H_0^1\to H^{-1}\) and uniformly strongly elliptic. Smooth Dirichlet elliptic regularity gives the same inverse \(C_\lambda:H^s\to H^{s+2}\cap H_0^1\) for every integer \(s\ge0\). Its holomorphy in those spaces follows locally from the inverse identity on the fixed strong domain and that regularity, at every point of the same neighborhood. Each finite \(s\) has its own bound on compact parameter subsets. On the cluster, \(C_\lambda\) is invertible; inserting \(z^{-m}\) into the Riesz integral gives bounded analytic \(R_{m,\lambda}\) with \(P_\lambda=C_\lambda^mR_{m,\lambda}\). Hence \(P_\lambda:L^2\to H^{2m}\) is analytic. Sobolev embedding yields the required \(C^m\) assertions.

Set \(D_\lambda=E_\lambda^*C_\lambda E_\lambda\), and define
\[
 \mathscr B(\lambda)=D_\lambda^{-1}-2I.
\]
This is real symmetric and analytic and gives (2.1). The physical columns \(v_{j,\lambda}=Q_\lambda^{-1}E_\lambda e_j\) are smooth on the graph annulus. On the fixed middle annulus, \(T_\lambda=\mathrm{id}\) and \(J_\lambda=1\), so they equal \(E_\lambda e_j\) there. Fixed-sphere value and normal derivative traces are continuous on, for example, \(H^3\) in a collar, so (2.2) is real analytic. Lemma 1 gives its base value and therefore invertibility near zero.

Off the spectral zero constraint the physical columns can satisfy \((-\Delta-1)v_j=\sum_kv_k\mathscr B_{kj}\ne0\). No deformation invariance of their pairings has been assumed. A nonanalytic spatial cutoff causes no difficulty: only smooth spatial regularity and analytic parameter dependence were used in (2.3)--(2.5). ∎

# Lemma 3: the exact Hadamard derivative has five independent control directions

## statement

For radial boundary velocities \(v_a,v_b\), the derivative of the matrix in Lemma 2 at zero is
\[
 \dot{\mathscr B}_{ij}={a^2\kappa_a^2\over N}\int v_aY_iY_j
              -{b^2\kappa_b^2\over N}\int v_bY_iY_j.    \tag{3.1}
\]
With \(v_a=\sum\dot\beta_jq_j\), \(v_b=0\), the derivative of the entries ((11,22,12,13,23)) is invertible.

## proof

Let \(V=\dot T_0\) and let \(w_i\) be the Eulerian derivative of the physical frame column. Differentiation of (2.1) and of the actual boundary zero trace gives
\[
 (-\Delta-1)w_i=\sum_j\phi_j\dot{\mathscr B}_{ji},\qquad
 w_i|_{\partial\Omega_0}=-(V\cdot\nu)\partial_\nu\phi_i.
\]
Green's identity with \(\phi_k\) gives
\[
 \dot{\mathscr B}_{ki}=-\int_{\partial\Omega_0}
 (V\cdot\nu)\partial_\nu\phi_i\partial_\nu\phi_k.
\]
The inner shell normal is \(-\theta\), whereas the outer normal is \(\theta\). This proves (3.1), including its inner positive sign. The Jacobian derivative is accounted for by the unitary pullback: explicitly \(w_i=\dot E_0e_i-V\cdot\nabla\phi_i-\tfrac12(\operatorname{div}V)\phi_i\).

Since \(Y_i=s\theta_i\), put \(\gamma=a^2\kappa_a^2s^2/N>0\). The five-coordinate derivative is \(\gamma\) times
\[
 \begin{pmatrix}
 4\pi/3&8\pi/15&0&0&0\\
 4\pi/3&-8\pi/15&0&0&0\\
 0&0&8\pi/15&0&0\\
 0&0&0&8\pi/15&0\\
 0&0&0&0&8\pi/15
 \end{pmatrix}.                                      \tag{3.2}
\]
Its determinant is \(-2(4\pi/3)(8\pi/15)^4\gamma^5\ne0\). These are exact spherical moments: \(\int\theta_i^2=4\pi/3\), \(\int\theta_i^4=4\pi/5\), \(\int\theta_i^2\theta_j^2=4\pi/15\), and odd moments vanish. ∎

# Lemma 4: the gauge determines an analytic spectral branch

## statement

Let \(\mathcal A_n=(\mathcal L_i(U_n))_{i=x,y,z}\) and let \(\mathcal A(t)=\sum_{n=0}^3t^n\mathcal A_n\). There are unique small real analytic control functions \(\beta(t)\), with \(\beta(0)=0\), and a specific analytic field \(\mathcal U_t\) obtained below, such that it is zero on both graph boundaries, solves \((\Delta+1)\mathcal U_t=0\) there, and has \(\mathcal L(\mathcal U_t)=\mathcal A(t)\). Its real and imaginary parts are independent.

## proof

The exact gauge polynomial in fact has degree one. With the \(X_1\) from the full seed definition,
\[
 \mathcal A(t)=s^{-1}\left[(1-t)(1,i,0)^T
             +t\left(3i+{X_1\over h_1(a)}\right)(0,0,1)^T\right]. \tag{4.1}
\]
Indeed the plane's degree-one regular term is \(3ij_1z\); the only degree-one term in \(V_p\) is \(X_1h_1z/h_1(a)\); subtracting \(U_0\) gives the remaining term. For \(n=2,3\), and for every \(n\ge4\), (D2) sets the total regular degree-one coefficients to zero. In the tail-sum notation, \(X_1=6\overline{S_3}\), since \(j_1(a)=0\). In particular (4.1) does not prescribe the degree-one incident coefficients at orders two and higher.

For all small \(\lambda=(t,\beta)\), not just on a solution set, define
\[
 c(\lambda)=G(\lambda)^{-1}\mathcal A(t).
\]
This is a complex vector real analytic in real parameters. At zero it equals \(\sqrt N\,s^{-1}(1,i,0)^T\). Thus \(\operatorname{Re}c\) and \(\operatorname{Im}c\) remain linearly independent. Apply real Gram--Schmidt to these two vectors and take the oriented cross product for the third vector. This gives a real analytic \(O(\lambda)\in SO(3)\), \(O(0)=I\), whose first two columns span those vectors. Positivity of the two normalization denominators near their nonzero base values proves analyticity directly.

Let \(F(t,\beta)\in\mathbb R^5\) be the entries ((11,22,12,13,23)) of
\[
 O(t,\beta)^T\mathscr B(t,\beta)O(t,\beta).
\]
It is analytic and zero at zero. Since \(\mathscr B(0)=0\), every term involving a derivative of \(O\) vanishes in the linearization. Consequently \(D_\beta F(0,0)\) is precisely (3.2), and is invertible. The finite-dimensional real analytic implicit function theorem gives a unique analytic \(\beta(t)\) near zero with \(F(t,\beta(t))=0\).

For this branch the symmetric rotated matrix has the form \(\operatorname{diag}(0,0,\mu(t))\). The last entry may vanish. Thus the kernel has dimension at least two; no claim of exact multiplicity two is made, and the base multiplicity is three. In particular \(\mathscr B(t,\beta(t))c(t,\beta(t))=0\). Define
\[
 \mathcal U_t=Q_{t,\beta(t)}^{-1}E_{t,\beta(t)}c(t,\beta(t)). \tag{4.2}
\]
Equation (2.1) proves its exact Helmholtz equation and both exact zero boundary conditions. Its Cauchy gauge is \(Gc=\mathcal A(t)\) by construction. The real and imaginary parts are independent because the physical frame is an isometry and the coefficient vectors are independent. Pulling back (4.2) gives \(\mathcal U_t\circ T_{t,\beta(t)}=J_{t,\beta(t)}^{-1/2}E_{t,\beta(t)}c(t,\beta(t))\), analytic in every \(C^m\) norm. At zero it is exactly \(U_0\). ∎

# Lemma 5: all-order formal uniqueness, including orders one through three

## statement

The branch of Lemma 4 has \(\beta(t)=O(t^4)\). Its graph Taylor coefficients equal all the frozen canonical \(\rho_{R,n}\), and its Eulerian field Taylor coefficients equal all the canonical \(U_n\). In particular the outer graph is exactly the cubic graph in (D4).

## proof

All the needed derivatives exist on the fixed closure after pullback by Lemma 2. Define Eulerian coefficient functions \(\widetilde U_n\in C^\infty(\overline\Omega_0)\) recursively by formally undoing the finite Taylor composition with \(T_{t,\beta(t)}\). At every given order this uses only finitely many parameter and spatial derivatives; it never assumes convergence of a series composed with an arbitrary smooth function. On each compact subset of the open base annulus these are the ordinary physical derivatives, divided by (n!): the actual inverse diffeomorphism is smooth in parameters and space there. Consequently \((\Delta+1)\widetilde U_n=0\) on \(\Omega_0\), and the exact pulled-back zero trace gives their full boundary Taylor identities. On the fixed middle annulus \(T\) is the identity, so \(\mathcal L(\widetilde U_n)=[t^n]\mathcal A(t)\).

At \(n=0\) the field and graphs agree. Suppose they agree below some \(n\ge1\). The outer graph coefficient at order \(n\) is the same in both constructions: it is the prescribed \(f_b,g_b,h_b\) for \(n=1,2,3\), and zero thereafter. Let \(v_n\) be the actual inner graph coefficient minus the canonical one. For \(n=1,2,3\), \(v_n=\sum_j[t^n]\beta_jq_j\); for \(n\ge4\), it is this same sum minus \(\rho_{a,n}\). Thus always \(v_n\in\mathcal Q\).

Subtract the two order-\(n\) boundary identities. Every lower-order term cancels. The new order-\(n\) graph coefficient appears only multiplied by \(\partial_rU_0(R)=\kappa_R\Psi\). Therefore the difference field \(D_n=\widetilde U_n-U_n\) satisfies
\[
 (\Delta+1)D_n=0\ \hbox{in }\Omega_0,\qquad
 D_n(a\theta)=-\kappa_a\Psi v_n,\quad D_n(b\theta)=0.   \tag{5.1}
\]
Apply Green's identity to \(D_n\) and each \(j_1(r)Y_i\), which vanishes on both boundary spheres. Its inner normal derivative is \(-\kappa_aY_i\). Since \(a^2\kappa_a^2\ne0\), (5.1) gives
\[
 \int_{S^2}\Psi v_nY_i=0\quad(i=x,y,z),\qquad
             P_1(\Psi v_n)=0.
\]
The real-five injectivity in Lemma 1 forces \(v_n=0\). Thus \(D_n\) has zero trace at both boundaries and belongs to the complexification of the base kernel, by Lemma 1. It has zero regular degree-one gauge: for \(n\le3\) both gauges are the prescribed seed coefficients, and for \(n\ge4\) both are zero. The pairing on a pure base kernel element \(\sum d_i j_1Y_i\) equals its coefficient vector \(d\). Therefore \(D_n=0\).

This is an induction starting at \(n=1\), not only at \(n=4\). At its first step it forces \([t]\beta=0\) and matches \(U_1=W_p-U_0\). At its second it forces \([t^2]\beta=0\) and matches the actual \(g_R=e_R^{(2)}+f_R+f_R^2/R\) and \(U_2\). At its third it forces \([t^3]\beta=0\), matching the whole \(h_R=\eta_R+2f_Rg_R/R-c_Rf_R^3\) and \(U_3\). All further steps match (D5)--(D6). No re-selection of any seed coefficient occurs. ∎

# Countertests, standard dependencies, and reproduction boundary

The off-constraint surface-invariance assertion has a concrete counterexample. Take \(w=j_1(\lambda r)Y_i\), \(v=y_1(r)Y_i\), with \(\lambda\ne1\). Their radial flux obeys
\[
 {d\over dr}\{r^2(wv'-vw')\}=(\lambda^2-1)r^2wv,
\]
which is not identically zero. Therefore one must not move the gauge surface while treating arbitrary spectral columns as wavenumber-one Helmholtz fields. The fixed middle-annulus construction in Lemma 2 is the repair.

If the gauge were removed, adding any base \(j_1Y_i\) would preserve the zero-boundary difference at its first free order; full field formal uniqueness would be false. If the allowed graph space were enlarged to include \(5\theta_z^2-1\), its image under \(v\mapsto P_1(\Psi v)\) is zero, since \(P_1(\Psi z^2)=\Psi/5\). Thus the exact five-dimensional control boundary is essential. Also \(\operatorname{diag}(0,0,0)\) is admitted by the five spectral equations; they cannot imply exact multiplicity two. These tests constrain the claims rather than being evidence from a numerical truncation.

The standard functional-analytic tools used above have the following exact scopes. Lax--Milgram: a bounded coercive sesquilinear form on a Hilbert space gives a unique bounded inverse from its antidual. Applied here to \(H_0^1(\Omega_0)\) after a positive mass shift, and to sufficiently small complex coefficient perturbations. Rellich: \(H_0^1(\Omega_0)\) embeds compactly into \(L^2(\Omega_0)\) for this bounded smooth domain. Smooth Dirichlet elliptic regularity: a uniformly strongly elliptic second-order operator with smooth coefficients, homogeneous Dirichlet condition on this smooth fixed boundary, and \(H^s\) forcing has its weak solution in \(H^{s+2}\), with locally uniform estimates for the smooth coefficient family. The compact self-adjoint spectral theorem and the resolvent identity give the isolated finite-rank Riesz projection; the particular parameter frame was constructed above. The finite-dimensional analytic IFT states that an analytic \(F:\mathbb R\times\mathbb R^5\to\mathbb R^5\) with \(F(0,0)=0\) and invertible \(D_\beta F(0,0)\) has one unique small analytic zero branch. All these assumptions were checked at their use. None is an imported specialized paper claim or a hidden global extension theorem.

Native theorem search was run for the analytic multiple-eigenvalue reduction and for the rank-five/formal-uniqueness claim, followed by early web background search. The returned splitting theorem in arXiv:1505.02453 assumes a simple slope; the returned Neumann and Steklov statements have different boundary problems. Web results concerning multiplicity-constant eigenspaces do not cover a triple-to-double kernel. None was adopted as a proof premise, so no unread paper theorem is imported. The argument instead supplies its cluster, Hadamard, and gauge derivations directly. Native memory records preserve the queries, applicability failures, countertests, and proof steps.

To reproduce the finite seed check, execute only the installed authorized interpreter:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/relay001/continuation_010/analytic_gauge_seed_replay.py' --output 'logs/relay001/continuation_010/analytic_gauge_seed_replay.json'
```

Use a new output name for any later replay to preserve the current JSON. The rest of the proof is the exact operator and finite-moment calculation above. No finite numerical computation proves analyticity, the all-order induction, or the original inverse theorem. Source code and raw finite logs are retained; no package was installed, no external workspace read, and no native verifier, Git, control, or Goal operation was performed by this worker.

# Theorem: the entire canonical formal jet has an actual analytic annular realization

## statement

For the exact normalized canonical data (D1)--(D6), there is \(\varepsilon_0>0\), a real analytic function \(\beta:(-\varepsilon_0,\varepsilon_0)\to\mathbb R^5\) with \(\beta(t)=O(t^4)\), and a complex field \(\mathcal U_t\) on the bounded annulus between
\[
 r_a(t,\theta)=a+t f_a+t^2g_a+t^3h_a+\sum_{j=1}^5\beta_j(t)q_j,
 \qquad
 r_b(t,\theta)=b+t f_b+t^2g_b+t^3h_b,
\]
such that the graphs are positive, strictly nested, real analytic embedded spheres, \((\Delta+1)\mathcal U_t=0\) on the annulus, and \(\mathcal U_t=0\) on both whole graph boundaries. The real and imaginary parts are independent Dirichlet eigenfunctions at the exact eigenvalue one. The kernel dimension is at least two, and is three at \(t=0\).

Under the explicit identity-middle-annulus pullback (2.3), the field is real analytic in \(t\) in every fixed \(C^m\) norm on the closed reference annulus. Every Eulerian Taylor coefficient is exactly \(U_n\), and every graph Taylor coefficient is exactly \(\rho_{R,n}\). In particular the complete canonical graph series converges for one positive parameter radius. On the fixed closed middle annulus \(a_1\le r\le b_1\), the series \(\sum_{n\ge0}t^nU_n\) converges to the actual field in every fixed \(C^m\) norm, with a positive radius obtainable from the analytic parameter neighborhood. This is convergence of the actual prescribed all-order jet on a bounded annulus, not merely finite-order realization or a smooth Borel interpolation.

## proof

Lemmas 1--4 construct the analytic branch and exact field with their full regularity and rank constraints. Lemma 5 proves equality of every canonical coefficient, including the first three, and \(\beta=O(t^4)\). Analyticity of \(\beta\) proves convergence of its vector series. Since the graph is the fixed cubic plus this finite linear combination of the \(q_j\), this is convergence of the complete graph series in every sphere \(C^m\) norm. On the fixed middle annulus the pullback and Jacobian are identities; the analytic pulled-back field is therefore the physical field itself there, and its Taylor coefficients are \(U_n\). Its analytic power series converges there as asserted. Positivity and strict nesting follow from compactness of the sphere, the positive base radii, and the fixed gap \(b-a\). Each graph bounds a smooth radial ball with connected exterior. These geometric facts do not change the field's proved annular domain. ∎

## scope limitations and first open arrow

This theorem does not assert a single global entire incident field, outgoing continuation of this field outside the outer graph, full far-field equality, or a coefficient-one plane wave. Every fixed Taylor coefficient separately has an entire-plus-outgoing representative, but the common analytic radius just proved is for a bounded annulus. No estimate here exchanges that parameter radius with arbitrarily large spatial radii or imposes the exact plane's entire incoming coefficient sequence. The first open arrow for this packet is: **the resulting analytic annular field has the required global entire-plus-outgoing Cauchy realization**. The root's separate original-target attack must in addition address the fixed coefficient-one plane. This local theorem alone resolves neither original alternative A nor original alternative B.

Terminal lane verdict: CHECKPOINT.


---

<!-- Complete current packet: global_cauchy_attack.md -->

# Global Cauchy realization and an exact plane obstruction for the canonical analytic shell

RH_MODE = RETHLAS_ONLY. This is a fresh author-side mathematical packet for
`relay001/continuation_010`. It is not a proof of either original alternative.
The analytic-shell theorem used below is stated and proved in
`analytic_gauge.md`; its verification is a separate controller task.

## Definitions and dependency boundary

Work first at frequency one. Write
\(h_l=j_l+i y_l\), \(D_l=(2l-1)!!\), and \(E_l=(2l+1)!!\), with
\((-1)!!=1\). Use a real orthonormal spherical-harmonic basis. In degree
zero take \(Y_{00}=1/\sqrt{4\pi}\); in degree one take
\(Y_i=s\theta_i\), \(s=\sqrt{3/(4\pi)}\), \(i=x,y,z\).
Complex fields have complex coefficients in this real basis.

Let \(D_a\Subset D_b\) be positive radial balls with smooth boundaries,
and let \(\Omega=D_b\setminus\overline{D_a}\) be their connected shell.
Choose a fixed sphere \(S_\rho\) and a spherical collar about it contained
in \(\Omega\). Let \(U\in C^\infty(\overline\Omega;\mathbb C)\) solve
\((\Delta+1)U=0\) and vanish on both boundaries. No global continuation of
\(U\) is assumed.

For \(r\) in the collar define
\(u_{lm}(r)=\int_{S^2}U(r\theta)Y_{lm}(\theta)\,d\theta\). Define
\[
 A_{lm}=\rho^2\{y_l'(\rho)u_{lm}(\rho)-y_l(\rho)u'_{lm}(\rho)\},
\quad
 B_{lm}=\rho^2\{j_l(\rho)u'_{lm}(\rho)-j_l'(\rho)u_{lm}(\rho)\},
\tag{1}
\]
and the **incoming regular coefficient**
\[
 Z_{lm}=A_{lm}+iB_{lm}
       ={\rho^2\over i}\{h_l'(\rho)u_{lm}(\rho)-h_l(\rho)u'_{lm}(\rho)\}.
\tag{2}
\]
The adjective incoming here refers to the coefficient of the entire
regular field in an incident-plus-outgoing split; the coefficient of
\(h_l^{(2)}\) in the total field is \(Z_{lm}/2\).
In particular \(A\), the TOTAL-field regular coefficient fixed by the
analytic gauge, is different from \(Z\).

Only elementary spherical harmonic facts, the radial ODE, and the
analytic frame established in the companion packet enter the proofs
below. For primary-source context we downloaded and read Stefanov,
*Scattering and Inverse Scattering in Rn*, updated 29 March 2023,
Chapter V, Section 1 and the complete proof of its Theorem 1.1,
and Chapter II, Section 1.6--1.7. Our conventions use \(j_l,y_l,h_l\)
directly, without relying on the extra normalization symbol in the notes.
The exact imported radial identity, also checked in NIST DLMF, is
\[
 j_l(r)y_l'(r)-j_l'(r)y_l(r)=r^{-2},\qquad l\geq0,
\quad r>0.\tag{3}
\]
Its `paper_id` is `NIST_DLMF`, `theorem_id` is `10.50.1`, and no arXiv
identifier applies. It follows directly by differentiating the
Wronskian with the radial ODE and evaluating the leading sine/cosine
terms. Source: https://dlmf.nist.gov/10.50.E1 . No global-extension theorem
is imported from a search result.

# lemma lem:exact_cauchy_coefficients

## statement

In the collar the harmonic coefficients of \(U\) are
\(A_{lm}j_l(r)+B_{lm}y_l(r)\), with (1); (1)--(2) are independent of
the choice of sphere within that collar. The same coefficient is obtained
along any connected spherical subannulus where the solution exists.
If \(U=I+S\), where \(I\) is globally smooth Helmholtz and \(S\) is
outgoing in the exterior of \(D_a\), the coefficients of \(I\) are
exactly \(Z_{lm}\).

## proof

Projection of the PDE gives
\(u''+2u'/r+(1-l(l+1)/r^2)u=0\). The Wronskian (3) makes its two
fundamental solutions \(j_l,y_l\) independent, and the inverse of its
two-by-two Cauchy matrix is (1). This proves independence of \(r\).
If an entire \(I\) exists, smoothness at zero removes its \(y_l\) term;
the outgoing condition removes the incoming Hankel term of \(S\), one
harmonic at a time. Write those coefficients as \(zj_l\) and \(dh_l\).
Then \(A=z+d\), \(B=id\), so \(z=A+iB\) and \(d=-iB\).
Equation (2) follows by substituting \(h_l=j_l+iy_l\). The harmonic
expansions converge in smooth norms on compact subannuli, by the smooth
angular spectral expansion and interior regularity. This proves the
claim with the indicated normalization and sign.

# lemma lem:whole_space_coefficient_criterion

## statement

A coefficient sequence \(z_{lm}\) gives a globally smooth Helmholtz
field \(I=\sum z_{lm}j_l(r)Y_{lm}(\theta)\) on \(\mathbb R^3\) if and
only if
\[
 \forall L>0:\quad
 \sup_{l,m} L^l {|z_{lm}|\over E_l}<\infty.
 \tag{4}
\]
Such a field also extends holomorphically to all of \(\mathbb C^3\).
Equivalently, for \(l\to\infty\),
\[
 \limsup_l\left(\max_m {|z_{lm}|\over E_l}\right)^{1/l}=0.
 \tag{5}
\]
All degrees and their full multiplicities are included.

## proof

The power series obtained by substituting in the radial equation is
\[
 j_l(r)={r^l\over E_l}
 \sum_{q\geq0}{(-r^2/4)^q\over q!(l+3/2)_q}.
 \tag{6}
\]
The absolute value of the sum is at most
\(\exp(|r|^2/[4(l+3/2)])\). For a fixed real positive radius it tends
to one as \(l\to\infty\), uniformly on bounded sets of radii, since
the same exponential estimate bounds its difference from one. Thus
\(j_l(r)\geq r^l/(2E_l)\) for all sufficiently large \(l\).
If \(I\) is global, orthogonal projection at any fixed radius gives
\(|z_{lm}j_l(r)|\leq\|I(r\cdot)\|_{L^2(S^2)}\), uniformly over \(m\).
Choose \(r> L\) and absorb the finitely many remaining degrees; this
proves (4).

Conversely, let \(H_{lm}(x)=r^lY_{lm}(\theta)\) be the homogeneous
harmonic polynomial. The solid-wave formula is
\[
 j_l(r)Y_{lm}(\theta)=H_{lm}(x)
 \sum_{q\geq0}{(-1)^q(x\cdot x)^q\over
          2^q q!(2l+2q+1)!!}.\tag{7}
\]
It has no singularity at the origin or on the complex null cone.
The addition identity bounds \(\|Y_{lm}\|_\infty\) on the real sphere
by \(\sqrt{(2l+1)/(4\pi)}\), uniformly over \(m\). On every complex
ball \(|x|\leq R\), the polynomial bound
\[
 |H_{lm}(x)|\leq C_R^l(1+l)^C
 \tag{8}
\]
holds uniformly over \(m\). For an elementary justification, bound the
homogeneous polynomial first on a real cube inside the unit ball, expand
it in the three tensor Chebyshev bases on that cube, and use their
coefficient integrals. Each coefficient is at most eight times its real
supremum. There are at most \((l+1)^3\) terms, total degree at most \(l\),
and the Chebyshev recurrence bounds their values on a fixed complex cube
by a fixed constant to that total degree. This proves (8).
The remaining series in (7) is at most
\(E_l^{-1}\exp(C_R/(2(2l+3)))\). Condition (4), with an arbitrarily
large \(L\), now gives normal convergence on every complex compact,
including the \(2l+1\) harmonics at each degree. Cauchy estimates on a
slightly larger compact give convergence of every derivative. The
series solves the PDE termwise. The equivalence of (4) and (5) follows
from the root test, with finitely many degrees absorbed in a constant.

# theorem thm:specific_global_cauchy_reduction

## statement

For the shell and field in the definitions, the following are equivalent:

1. There exist a globally smooth Helmholtz incident field \(I\) and an
   outgoing field \(S\) on \(G_{D_a}\), smooth to the inner boundary,
   such that \(U=I+S\) in the shell.
2. The particular coefficients \(Z_{lm}\) computed from \(U\) by (2)
   satisfy (4), or equivalently (5).

If these conditions hold, the split is unique and the two radial balls
have exactly the same scattered far field for that entire incident field.
This conclusion is an auxiliary-illumination conclusion: it is an
original-target solution only when \(I\) is the exact prescribed plane.

## proof

Necessity follows from the two preceding lemmas. For sufficiency use
(4) to construct \(I=\sum Z_{lm}j_lY_{lm}\) globally. For \(r>\rho\)
set \(S=\sum(-iB_{lm})h_l(r)Y_{lm}\). We verify its convergence and
radiation, rather than assume that a formal Hankel sum is outgoing.

The smooth traces \(u(\rho),u'(\rho)\) have harmonic coefficients bounded
by \(C_N(1+l)^{-N}\) for every \(N\). Formula (6) and its derivative
give
\[
 |B_{lm}|\leq C_N{\rho^{l+1}\over E_l}(1+l)^{-N}.
 \tag{9}
\]
Powers of \(l\) from differentiation have been absorbed by changing
\(N\). The finite Hankel formula is
\[
 h_l(r)={(-i)^{l+1}e^{ir}\over r}
 \sum_{q=0}^l {i^q(l+q)!\over q!(l-q)!(2r)^q}.
 \tag{10}
\]
It follows inductively from \(h_0=-ie^{ir}/r\),
\(h_1=-e^{ir}(1+i/r)/r\) and the three-term recurrence. Reversing the
sum gives
\[
 {ir^{l+1}h_l(r)\over D_l}
  =e^{ir}\sum_{q=0}^l{(-ir)^q\over q!}
     \prod_{j=0}^{q-1}{2(l-j)\over2l-j}.\tag{11}
\]
Every product in (11) lies in \((0,1]\). Thus on fixed real compact
annuli \(|h_l(r)|\leq e^{r}D_lr^{-l-1}\); fixed derivatives cost only
polynomial factors and fixed radial constants. Equations (9)--(11),
with \(D_l/E_l=(2l+1)^{-1}\), give smooth convergence on \(r>\rho\).

For a uniform radiation estimate, fix \(R>\rho\). The sum of the
absolute values of the finite polynomial in (10), evaluated at \(r=R\),
is at most \(e^R D_l R^{-l}\), by the same reversal. For every \(r\geq R\)
its positive terms only decrease. Differentiating each
\(e^{ir}r^{-q-1}\) term therefore gives
\[
 |h_l(r)|\leq e^R D_lR^{-l}/r,\qquad
 |r(\partial_r-i)h_l(r)|\leq (l+1)e^R D_lR^{-l}/r.
 \tag{12}
\]
After multiplication by \(B_{lm}\), the series in (12) is summable,
including multiplicity and angular suprema, because \(\rho/R<1\).
It proves the uniform Sommerfeld condition. It also proves a smooth
far-field expansion with coefficient \((-iB_{lm})(-i)^{l+1}\), by
dominated convergence. No nonuniform interchange of high degree with
large radius has been made.

In the spherical collar, \(I+S=U\) coefficient by coefficient. Define
\(S=U-I\) throughout the shell. It agrees with the previous definition
on their connected overlap by unique continuation. The overlap is
connected for positive radial balls. The union of the shell and
\(\{r>\rho\}\) is \(G_{D_a}\), because the entire sphere \(S_\rho\)
lies between the two radial boundaries. This constructs the required
global outgoing field and its smooth inner trace. On both boundaries,
\(I+S=0\). Restriction to the exterior of \(D_b\) is therefore the
same outgoing scattered solution as restriction to the exterior of
\(D_a\), by exterior Dirichlet uniqueness.

For completeness, that uniqueness follows by integrating the imaginary
part of Green's identity on the truncated exterior, using zero inner
Dirichlet data, and then the outgoing expansion (12). The far-field
norm must vanish, so all outgoing spherical coefficients vanish.
Unique continuation in the connected exterior proves the solution is
zero. For uniqueness of the split itself, its incoming coefficients
must equal (2); hence the entire fields agree by (7), and so do the
outgoing fields. This finishes the construction and all geometry checks.

## Application to the actual canonical analytic family

Let \(U_t\) be the family in `analytic_gauge.md`, with the actual fixed
seed, cubic outer graph, five inner quadratic corrections, and every
canonical Taylor coefficient retained. Choose one sphere and collar
within the fixed middle annulus used there. Its Cauchy data, and hence
each \(Z_{lm}(t)\), are real analytic in \(t\). They have the exact
Taylor coefficients of the canonical incidences:
\[
 I_0=j_1(r)(\theta_x+i\theta_y),\quad I_1=p-I_0,
 \qquad I_n=v_n\ (n\geq2).\tag{13}
\]
This follows because coefficient extraction is a continuous functional
on the fixed-sphere Cauchy data and the canonical coefficientwise split
is \((\alpha+i\beta)j-i\beta h\). It does not follow from the regular
degree-one gauge alone.

The construction supplies uniform smooth Cauchy bounds for \(t\) in
any sufficiently small compact parameter interval. From (1), (6),
(10)--(11), and the derivative recurrences, those give
\[
 \max_m {|Z_{lm}(t)|\over E_l}
       \leq C_N\rho^{-l}(1+l)^{-N}\quad\hbox{for every }N.
 \tag{14}
\]
For example \(|y_l'|\leq C(l+1)D_l\rho^{-l-2}\), while
\(|y_l|\leq CD_l\rho^{-l-1}\); substitution in (1) and
\(D_l/E_l=(2l+1)^{-1}\) proves the asserted powers.

Complexifying \(t\) on a smaller analytic disk also bounds the Taylor
remainder on that same sphere. If its radius is \(\tau\), then, after
shrinking the disk, for each fixed smooth norm the remainder after order
\(n-1\) is bounded by \(C(|t|/\tau)^n\). Consequently
\[
 \max_m {|Z_{lm}(t)-\sum_{j<n}t^j Z_{j,lm}|\over E_l}
 \leq C_N(|t|/\tau)^n\rho^{-l}(1+l)^{-N}.
 \tag{15}
\]
This is a genuine estimate for this family. Each finite prefix in (15)
satisfies (4), because each canonical incident coefficient is entire.
For any fixed \(n\), however, taking \(l\)-th roots of the remainder
bound only gives \(\rho^{-1}\). The factor \((|t|/\tau)^n\) does not
improve that limit. Taking \(n=n(l)\) instead requires new estimates on
the growing prefix. The finite-order bounds
\(|Z_{j,lm}|\leq C_j A_j^l\) in the seed recursion contain no such
control on \(C_j,A_j\).

Thus the exact remaining whole-space test is
\[
 \boxed{\text{For the actual }U_t\text{ and a fixed }t\ne0,
 \quad\limsup_l\left(\max_m {|Z_{lm}(t)|\over E_l}\right)^{1/l}=0.}
 \tag{16}
\]
Neither (16) nor its negation is proved here. No generic bad Cauchy data,
moving-source example, or different flat family is offered as a
counterexample to (16). The outgoing part is already controlled by
(9)--(12); the unresolved growth belongs to the particular incoming part.

# lemma lem:plane_low_modes

## statement

For any \(A\in\mathbb C\) and any real unit vector \(d\), the entire
plane \(A e^{ix\cdot d}\) has coefficients
\[
 Z_{00}=\sqrt{4\pi}A,\qquad
 \mathbf Z_1={3iA\over s}d=i\sqrt{12\pi}A d.\tag{17}
\]
If \(A\ne0\), then
\[
 \operatorname{Re}\mathbf Z_1\times\operatorname{Im}\mathbf Z_1=0,
 \qquad {|Z_{00}|\over\|\mathbf Z_1\|}=1/\sqrt3.\tag{18}
\]

## proof

At the origin \(j_0(0)=1\), while the positive-degree terms vanish,
so evaluation there yields the first coefficient. Near zero
\(j_1(r)=r/3+O(r^3)\); all degrees at least two vanish to order at
least two, and the degree-zero mode has zero gradient. Thus
\(\nabla I(0)=s\mathbf Z_1/3=iAd\), which gives the second coefficient.
Its real and imaginary parts are real multiples of the same real vector.
The ratio follows directly from the displayed normalizations.

# theorem thm:no_plane_for_this_analytic_field

## statement

There is a neighborhood of \(t=0\) such that the exact canonical
analytic shell field \(U_t\) is not the restriction of
\(A e^{ix\cdot d}+S\) for any \(A\in\mathbb C\), any real unit
\(d\), and any outgoing \(S\) in the inner exterior. This includes
the fixed coefficient-one plane in the original problem. This theorem
does not assume (16).

## proof

At zero the field is the standing dipole, so (1)--(2) give
\(\mathbf Z_1(0)=s^{-1}(1,i,0)\). Hence
\[
 \operatorname{Re}\mathbf Z_1(0)\times
 \operatorname{Im}\mathbf Z_1(0)=s^{-2}e_z\ne0.\tag{19}
\]
The three coefficients are continuous functions of the actual shell
Cauchy data. The cross product therefore stays nonzero on a neighborhood
of zero. Every alleged plane-plus-outgoing split would have to share
those coefficients by `lem:exact_cauchy_coefficients`, contradicting
(18). The case \(A=0\) would have \(\mathbf Z_1=0\) and is excluded too.
This proves the obstruction for this specific field, rather than for
unrelated data. Indeed (13) even gives
\(\mathbf Z_1(t)=s^{-1}[(1-t)(1,i,0)+3it e_z]+O(t^2)\).

# theorem thm:no_plane_in_nearby_shell_kernel

## statement

In a sufficiently small parameter neighborhood of the finite-dimensional
graph family in `analytic_gauge.md`, no nonzero Dirichlet eigenfield at
eigenvalue one can be the restriction of a single plane of any complex
amplitude and real direction plus an outgoing field. Thus replacing the
chosen complex field by another vector in its shell eigenspace cannot
remove the local plane obstruction.

## proof

Let \(E(\lambda)\) be the real analytic physical frame of the isolated
rank-three cluster, restricted to the fixed middle sphere. Define a
complex \(3\times3\) matrix \(K_1(\lambda)\) by applying (2) in the
three degree-one directions to its columns. Define similarly the
\(1\times3\) row \(K_0(\lambda)\) from degree zero. These are analytic
fixed-surface trace functionals even off the spectral constraint.
No claim that off-constraint columns solve frequency-one Helmholtz
is needed to define these matrices.

Let \(N=\int_a^b j_1(r)^2r^2dr\). At the base the frame is
\(j_1(r)Y_i/\sqrt N\), so
\(K_1(0)=N^{-1/2}I_3\), \(K_0(0)=0\). On a small neighborhood
\(K_1\) is invertible and
\[
 \|K_0(\lambda)K_1(\lambda)^{-1}\|<1/\sqrt3.\tag{20}
\]
Every actual eigenfield at one belongs to this cluster, by its spectral
isolation, and has the form \(E(\lambda)c\). For nonzero \(c\), its
degree-one incoming vector is \(K_1c\ne0\), and
\[
 |Z_{00}|=|K_0c|<\|K_1c\|/\sqrt3.
\]
This contradicts (18) for every nonzero plane. Zero-amplitude incidence
would again require \(K_1c=0\). This proof allows the third eigenvalue
to remain one; it never assumes multiplicity exactly two.

# corollary cor:actual_plane_far_fields_separate_locally

## statement

For every sufficiently small real graph parameter in the companion's
finite-dimensional family, its two nested radial obstacles have different
full complex far fields for every nonzero scalar single plane with real
direction. In particular they do not furnish alternative B at a small
parameter, even if one discards the prescribed field and recomputes the
actual physical scattering solutions.

## proof

If the two far fields were equal, the difference of the scattered fields
would be outgoing with zero far field in the outer exterior. Its outgoing
spherical expansion has zero coefficients; unique continuation therefore
makes the physical total fields equal throughout that connected exterior.
The inner obstacle's total field is smooth across the outer boundary, so
it is zero there by continuity from the common exterior. It is also zero
on its own boundary. Its restriction is consequently a shell Dirichlet
eigenfield at eigenvalue one. It is nonzero: if it vanished on the open
shell, unique continuation in the inner connected exterior would make
the whole field zero, contradicting a nonzero plane plus an outgoing
field decaying as \(O(1/r)\). The preceding theorem excludes exactly this
nonzero physical shell eigenfield. This proves the corollary for the
specified local graph family only.

## Normalization back to the fixed original target

Take any \(Q\in SO(3)\) with \(Qe_z=d\). If a frequency-one pair for
the coefficient-one plane existed, set
\(D_{R,k}=x_0+k^{-1}QD_R\) and
\(U_k(x)=e^{ikd\cdot x_0}U_1(kQ^T(x-x_0))\). The incident term becomes
exactly \(e^{ikx\cdot d}\), with coefficient one. The PDE and zero
boundaries follow by the chain rule. Diffeomorphisms preserve boundedness,
smoothness, distinctness, and connected exteriors. With convention
\(u^s(r\hat x)=e^{ikr}u^\infty(\hat x)/r+O(r^{-2})\),
\[
 u_k^\infty(\hat x)
 ={e^{ik(d-\hat x)\cdot x_0}\over k}
        u_1^\infty(Q^T\hat x).\tag{21}
\]
This follows from \(|kQ^T(x-x_0)|=k|x|-k\hat x\cdot x_0+O(|x|^{-1})\).
It preserves equality of full complex far fields. Conversely any
translation, rotation or scaling of the present field into a prescribed
plane solution would pull back to a scalar plane with real direction,
already excluded by the preceding theorem. No normalization supplies a
missing plane incidence.

## Scope and first unsupported implication

The positive results here are the exact Cauchy criterion, its constructive
sufficiency, and a local obstruction to plane incidence for the actual
canonical field and its whole nearby kernel. They do not prove uniqueness
for arbitrary admissible obstacles. They also do not disprove (16).
The first unresolved implication on the selected global-realization
route is **the exact canonical analytic shell data imply (16) for a
nonzero fixed parameter**. A separate plane endpoint outside the small
neighborhood would still be required even if (16) were established.

## Reproducibility

All formulas use coefficients of \(t^n\), without factorials. Recover
the canonical data from the exact references in `analytic_gauge.md`;
apply the fixed-sphere formula (2) to the resulting physical frame.
The finite rational moment and normalization checks are implemented in
`check_exact_identities.py`, using only Python's standard library. Their
actual output is `logs/relay001/continuation_010/exact_identities.json`.
The first run's erroneous hand-entered determinant expectation and its
real failed output are preserved as `*_rejected_v1.*`. Those finite
checks do not establish an infinite coefficient estimate or verifier
acceptance. No native proof verifier was called on this scoped packet;
the current input assigns that task to the separate controller.


---

<!-- Complete current packet: original_target_attack.md -->

# Original-target attack: phase periods of bounded field components

Terminal verdict: **CHECKPOINT**.

RH_MODE=RETHLAS_ONLY. Mathematical role: configured gpt-6-astra / ultra.
Visibility: the current problem, this lane's instructions, native skills, public
primary sources, and fresh work. No optional old proof or another lane's
mathematical output was read. Preliminary judgment was saved before retrieval.
This is a scoped packet, not alternative A or an exact counterpair for B.

## Exact outcome and first open arrow

A hypothetical distinct pair with the prescribed equal far fields forces a
bounded component of a physical total field's nonzero set. Every such component
carries a closed curve with nonzero phase winding. The proof below allows
nonnested obstacles, disconnected obstacles, pockets of the common exterior,
and nonsmooth discrepancy boundaries.

The one first open arrow for this route is:

> The fixed coefficient-one physical sound-soft scattering conditions, together
> with a second admissible nodal obstacle, imply that at least one bounded
> nonzero component produced below has zero phase period on every closed curve.

That implication is neither proved nor refuted here. It would contradict the
proved phase-period lemma. Imposing zero-freeness, simple connectivity,
smallness, or simple spectrum would give only a restricted theorem.

No full original candidate was assembled. No verifier was invoked by this
worker; the controller may independently verify the complete scoped packet.
No original verified blueprint, formal proof, or numerical certificate is claimed.

## Three mechanisms considered

1. Spectral phase independence: real and imaginary parts give independent
   Dirichlet eigenfunctions in a discrepancy region, forcing multiplicity two.
2. Phase current and topology: a bounded test of a lifted phase gives a positive
   integral whose cutoff error vanishes. This is the selected substantive route.
3. Radiation as an escape principle: test whether the exact plane wave plus
   outgoing condition prohibits that circulation. An exact monopole example
   below disproves this without sound-soft boundary realizability.

## Definitions and dependencies

For a complex field u write
\[
 Z_u=\{u=0\},\qquad J_u=\operatorname{Im}(\bar u\nabla u),\qquad
 \alpha_u=\operatorname{Im}(du/u)\quad\text{where }u\ne0.
\]
On a closed piecewise C1 curve gamma in the nonzero set,
\[
 \operatorname{wind}_\gamma(u)=\frac1{2\pi}\int_\gamma\alpha_u\in\mathbb Z.
\]
It is the winding of u composed with gamma around zero. All periods on a
connected open set vanish exactly when u/|u|=exp(i theta) for a smooth
single-valued real theta. Indeed, local arguments have differential alpha_u,
and integration from a base point is path independent when all periods vanish.

Standard facts used with their exact scope:

- Helmholtz solutions for constant real k on connected open sets are real
  analytic. A real or complex solution vanishing on a nonempty open subset
  vanishes everywhere there. The zero set of a nonzero real analytic function
  has Lebesgue measure zero.
- Smooth exterior Dirichlet solutions with smooth boundary data are smooth up
  to a smooth boundary locally. Their first derivatives are bounded on compact
  portions of the closed exterior.
- The Dirichlet Laplacian defined by the form integral |grad f|^2 on H1_0(Omega)
  has compact resolvent when Omega is bounded and open. On a connected open
  Omega, its first eigenvalue is simple with a strictly positive eigenfunction.
  These form statements do not assume a smooth boundary.

The scattering dependencies are the following complete statements at real k>0
in dimension three.

**Outgoing asymptotics:** If v solves (Delta+k^2)v=0 outside a compact set and
satisfies the outgoing Sommerfeld condition, then
\[
 v(r\omega)=e^{ikr}r^{-1}v^\infty(\omega)+O(r^{-2}),
\]
uniformly in omega, with smooth far field. In particular v=O(1/r).

**Rellich uniqueness:** Such an outgoing solution with zero far field vanishes
for all sufficiently large r. If it solves Helmholtz on a connected exterior
open set, unique continuation gives zero throughout that set.

Source: Plamen Stefanov, *Scattering and Inverse Scattering in R^n*, updated
2023-03-29; paper_id=Stefanov-SCATTERING-2023-03-29;
theorem_id=Chapter II Corollary 1.10 and Theorem 1.11; arXiv id=none listed.
[Author's primary notes](https://www.math.purdue.edu/~stefanop/publications/SCATTERING.pdf).
The downloaded PDF and extracted text are under
data/relay001/continuation_010.refs/original_target_sources/Stefanov_SCATTERING.*.
Definition 1.6 and Theorem 1.7 equate the author's outgoing resolvent condition
to Sommerfeld. Lemma 1.9 and Theorem 1.11 proofs were read: spherical harmonic
and Hankel expansions force every outgoing coefficient to vanish. We apply this
to differences of scattered fields, never to the total field as if it radiated.

The many-data Schiffer theorem in Chapter IV section 3 is diagnostic only:
its finite-eigenspace contradiction uses many independent incidences or
frequencies. Our single complex wave gives the independence below, which does
not prohibit a multiple eigenvalue.

# Lemma 1: no constant phase on a physical open set

## statement

For every admissible D at the prescribed k,d, the real and imaginary parts of
its physical field U=exp(ik x dot d)+u^s are independent over R on every
nonempty open subset of G_D.

## proof

If A Re U+B Im U=0 there for real A,B, unique continuation and connectedness
give this real relation throughout G_D. For sufficiently large t, td lies in
G_D. The outgoing asymptotics give
\[
 A\cos(kt)+B\sin(kt)=O(t^{-1}).
\]
At t_n=2 pi n/k this yields A=0. At s_n=(2 pi n+pi/2)/k it yields B=0.
The coefficient-one plane wave is unchanged. Consequently U cannot be a
constant complex multiple of a real function on any open subset. QED.

# Lemma 2: continuous zero boundary data give H1_0 here

## statement

Let Omega be bounded, connected, and open. Let
u in H1(Omega;C) intersect C(closure Omega;C) be a nonzero analytic Helmholtz
solution with u=0 on boundary Omega. Then u belongs to H1_0(Omega;C).

## proof

Choose a smooth eta:[0,infinity)->[0,1], zero on [0,1], one on [2,infinity),
with |eta'|<=M. Set u_epsilon=eta(|u|/epsilon)u. Continuity and zero boundary
values imply {|u|>=epsilon} is compact in Omega. Thus u_epsilon has compact
support there and lies in H1_0 by interior mollification. It converges to u
in L2. Almost everywhere,
\[
 |\nabla(u-u_\epsilon)|
 \le (1+2M)|\nabla u|\,{\bf1}_{\{|u|<2\epsilon\}}.
\]
A nonzero real or imaginary analytic part shows Z_u has measure zero.
Dominated convergence gives H1 convergence. No regularity of boundary Omega
was used. QED.

# Lemma 3: every nonzero component has nontrivial phase period

## statement

Let Omega and u satisfy Lemma 2, and suppose u is not a constant complex
multiple of a real-valued function. Every connected component C of
Omega minus Z_u contains a closed piecewise C1 curve gamma with
\[
 \int_\gamma\operatorname{Im}(du/u)=2\pi m,\qquad m\in\mathbb Z\setminus\{0\}.
\]
In particular, a zero-free u on a simply connected Omega cannot satisfy these
hypotheses.

## proof

Suppose all periods vanish on some C. Construct a smooth real phase theta there,
u=|u|exp(i theta). No bound on theta is assumed. Direct calculation gives
\[
 \operatorname{div}J_u
 =\operatorname{Im}(|\nabla u|^2+\bar u\Delta u)=0,\qquad
 J_u=|u|^2\nabla\theta.
\]
Use the eta above and chi_epsilon=eta(|u|/epsilon) on C. It has compact support
in C. Indeed boundary points of C in Omega are zeros, and boundary points of
Omega are zeros. More precisely, C intersect {|u|>=epsilon} is closed in the
compact set {|u|>=epsilon} compactly contained in Omega: C is closed in the
nonzero set. Thus it is compact in C.

Testing div J_u=0 with chi_epsilon arctan(theta) gives
\[
 \int_C\chi_\epsilon\frac{|u|^2|\nabla\theta|^2}{1+\theta^2}
 =-\int_C\arctan(\theta)J_u\cdot\nabla\chi_\epsilon.                 \tag{1}
\]
On the derivative's support, epsilon<|u|<2epsilon. Since
|J_u|<=|u||grad u|, |grad |u||<=|grad u|, and |arctan theta|<=pi/2,
\[
 \left|\int_C\arctan(\theta)J_u\cdot\nabla\chi_\epsilon\right|
 \le \pi M\int_{C\cap\{0<|u|<2\epsilon\}}|\nabla u|^2\longrightarrow0. \tag{2}
\]
This is dominated convergence; within C the indicated sets shrink to empty.
Fatou's lemma on the nonnegative left side of (1), with chi_epsilon->1 on C,
implies
\[
 \int_C\frac{|u|^2|\nabla\theta|^2}{1+\theta^2}=0.
\]
Thus theta is constant on C. The real Helmholtz solution
Im(exp(-i theta_0)u) vanishes on the open set C, hence on all Omega by unique
continuation. This contradicts the hypothesis. Some period is therefore
nonzero, and its value is 2 pi times an integer by the winding definition. QED.

## Source audit motivating, but not replacing, Lemma 3

Native theorem search returned Mukherjee and Saha,
*On the effects of small perturbation on low energy Laplace eigenfunctions*,
paper_id=Mukherjee-Saha-2022, arXiv id=2108.13874v3, Appendix Propositions
5.1--5.3. [Primary paper](https://arxiv.org/abs/2108.13874).
The latest PDF was downloaded and extracted; the Appendix statements and
proofs were read. No Appendix proposition is imported as a black box.

Two separate issues were retained:

1. Proposition 5.1's proof asserts that a nodal-domain boundary is connected in
   a simply connected domain. This intermediate assertion fails in dimension
   three: a spherical annulus is simply connected, has two boundary components,
   and is the only nodal domain of its positive radial ground state. This
   identifies a false proof line; it does not itself refute Proposition 5.1.
2. Proposition 5.3, read literally with interior nodal sets, neither excludes
   the first eigenvalue nor requires independent eigenfunctions. Proportional
   positive ground states on a ball have empty interior zero sets and trivial
   first cohomology. That refutes this literal overbroad formulation, not the
   intended independent-pair assertion. Its Dirichlet proof is delegated to
   another paper. Lemma 3 provides the needed argument directly.

H^1 in that Appendix's topological conclusion denotes first cohomology, not the
Sobolev H1 energy space in our proof.

## Exact countermodels for tempting stronger implications

### Local nodal shells permit phase circulation

Let t_1,t_2 be the first two positive roots of
j_1(t)=sin(t)/t^2-cos(t)/t. They are simple, with one root of tan(t)=t in
each (n pi,n pi+pi/2), n>=1. Put a=t_1/k,b=t_2/k. On the spherical annulus
Omega={a<r<b}, set
\[
 u(x)=j_1(kr)\frac{x_1+ix_2}{r}.
\]
The angular factor has spherical eigenvalue 2; the radial equation is
f''+2f'/r+(k^2-2/r^2)f=0. Hence u solves Helmholtz and vanishes on both
boundary spheres, with independent real and imaginary parts. Writing
u=g(r)(x_1+ix_2), with real g, gives
\[
 J_u=g(r)^2(-x_2,x_1,0).
\]
Flux through both spheres is zero. A circle around the x_3 axis between the
spheres has winding one. The shell is simply connected, but its nonzero set
has axial zeros deleted.

Thus two closed smooth nodal surfaces, homogeneous Helmholtz, simple
connectivity of the shell, and zero flux do not force constant phase.
This is auxiliary: u=O(1/r) at infinity and cannot be a coefficient-one plane
wave plus outgoing O(1/r). The two balls are not a physical counterpair.

### Exact coefficient-one plane-plus-outgoing form permits a vortex ring

Use the prescribed k,d directly, and set a=1/k,z=x dot d,r=|x|:
\[
 V(x)=e^{ikz}-\frac a r e^{ik(r-a)},\qquad r>0.                     \tag{3}
\]
The second term is an outgoing monopole solving Helmholtz away from zero.
If V=0, moduli give r=a, and then exp(ikz)=1. Since |kz|<=ka=1<2pi,
the entire zero set is the circle r=a,z=0. Transverse coordinates (r,z)
are independent along it, and
\[
 V_r=1/a-ik,\qquad V_z=ik,\qquad
 \det D_{(r,z)}(\operatorname{Re}V,\operatorname{Im}V)=k/a>0.
\]
The inverse function theorem yields winding +1 on small positively oriented
transverse circles. Radiation alone therefore does not prohibit circulation.

This is not a sound-soft obstacle field: an obstacle containing the singularity
would require its smooth two-dimensional boundary to lie in this one-dimensional
zero set. Leaving the singularity in the exterior fails the PDE, and placing it
on the boundary fails smooth Dirichlet regularity. No admissible boundary is
realized. Its nonzero exterior is connected; the example does not establish a
bounded nodal component or refute the full physical bridge.

### Zero-free eigenfields need a topology or phase-lift hypothesis

Rotate a disk B compactly contained in the half-plane rho>0 about the z-axis,
forming a smooth solid torus. Minimize the Rayleigh quotient
\[
 \frac{\int_B(|\nabla f|^2+\rho^{-2}|f|^2)\rho\,d\rho\,dz}
      {\int_B|f|^2\rho\,d\rho\,dz},\qquad 0\ne f\in H^1_0(B).
\]
Compactness gives a minimizer; taking absolute value preserves the quotient.
The strong maximum principle gives a positive smooth principal eigenfunction,
satisfying
\[
 -f_{\rho\rho}-\rho^{-1}f_\rho-f_{zz}+\rho^{-2}f=\lambda f,\quad\lambda>0.
\]
All coefficients are smooth and uniformly elliptic because rho stays positive.
Then u=f(rho,z)exp(i vartheta) is a Dirichlet eigenfield on the torus with no
interior zeros and phase period one around its central circle. Scaling the
torus by s=sqrt(lambda)/k and setting u_s(x)=u(x/s) fixes the eigenvalue at
k^2. This is an auxiliary eigenfield, not a physical counterpair.

## Computation and reproducibility

An attempted exploratory sphere script required NumPy, which is absent in the
permitted interpreter. SciPy, SymPy, and mpmath are also absent. No package or
runtime was installed. The failed source and actual failure log are preserved.

The replacement exploratory script uses Python's standard library and the
truncated sphere formula at k=1:
\[
 U(r,\mu)=e^{ir\mu}-\sum_{\ell=0}^{L}(2\ell+1)i^\ell
 \frac{j_\ell(a)}{h_\ell^{(1)}(a)}h_\ell^{(1)}(r)P_\ell(\mu).
\]
For L=70, a=1,3,5,10,20, and Newton starts on a 15 by 23 grid with
r in [a+0.1,a+12], mu in [-0.97,0.97], no exterior zeros were found.
A convergence-test ordering improvement, preserved as version 2, likewise
found none. Boundary residual checks were about 10^-16.
These are floating-point observations only: no interval check, rigorous
series-tail bound, exhaustive search, or nonvanishing certificate was obtained.
Non-detection proves nothing about the open arrow.

Files under logs/relay001/continuation_010:
- original_target_sphere_probe.py (failed NumPy-dependent attempt)
- original_target_sphere_probe_failure.txt (actual stderr reproduction)
- original_target_sphere_stdlib.v1.py and original_target_sphere_stdlib.py
- original_target_sphere_stdlib.json and original_target_sphere_stdlib.v2.json
- original_target_search_phase.json, original_target_web_phase.json,
  original_target_search_sphere.json, original_target_search_periods.json

Reproduce the standard-library probe from the workspace:
~~~powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'logs/relay001/continuation_010/original_target_sphere_stdlib.py'
~~~
The analytical arguments do not depend on this computation. Source PDFs were
extracted with installed pdftotext -layout. Native append-only memory records
carry agent=original_target and branch_id=original_target_phase.

# Scoped theorem: every physical ambiguity has bounded phase circulation

## statement

Fix exactly the prescribed k>0,d in S^2. Suppose distinct admissible D_1,D_2
have identical full complex far fields for the same coefficient-one plane
wave exp(ik x dot d). After interchanging indices if necessary, there is a
bounded connected open Omega contained in G_D2 such that:

1. U_2 belongs to H1_0(Omega) intersect C(closure Omega), solves Helmholtz,
   and vanishes on boundary Omega contained in boundary D_1 union boundary D_2.
2. Re U_2 and Im U_2 are independent real Dirichlet eigenfunctions at k^2.
   Its real multiplicity is at least two, k^2 is not the first eigenvalue,
   and lambda_3(Omega)<=k^2, counting eigenvalues with multiplicity.
3. Every component C of Omega minus Z_U2 is a bounded component of the full
   nonzero set G_D2 minus Z_U2. Every such C contains a closed piecewise C1
   curve gamma with wind_gamma(U_2) nonzero.

No regularity of the discrepancy boundary is assumed. This is a necessary
condition on hypothetical ambiguity, not a proof of A or an assertion of B.

## proof

Let G be the unbounded component of
R^3 minus (closure D_1 union closure D_2). The difference u_1^s-u_2^s is
outgoing there with zero far field. Rellich and unique continuation give
U_1=U_2 on G. Set F=R^3 minus closure G. It is bounded and open, contains
D_1 union D_2, and includes any complementary pockets disconnected from infinity.

Smooth domains are regular open, D_j=int(closure D_j). If both
D_1 minus closure D_2 and D_2 minus closure D_1 were empty, taking interiors
in the two inclusions would give equality. Relabel so a small open ball lies in
D_1 minus closure D_2. It lies in F minus closure D_2. Let Omega be its
connected component. It is nonempty, bounded, open, and contained in G_D2.

Components of open Euclidean sets are open and have boundaries in the
boundary of the open set. Hence
\[
 \partial\Omega\subset\partial F\cup\partial D_2
 \subset\partial G\cup\partial D_2
 \subset\partial D_1\cup\partial D_2.                             \tag{4}
\]
For the last inclusion: a point outside both obstacle boundaries has a
neighborhood either in the union's interior or in its open complement. In the
latter case a sufficiently small connected ball lies in a single component of
that complement and cannot be a boundary point of G. Also partial F is
contained in partial G because F is the complement of closure G.

At points in partial Omega intersect partial D_2, the own Dirichlet condition
gives U_2=0. Let x be any other boundary point. Since
closure Omega is contained in R^3 minus D_2, exclusion of partial D_2 means
x is outside closure D_2. By (4), x belongs to partial G intersect partial D_1.
Choose x_n in G tending to x. Exterior continuity of U_1 and its boundary
condition imply U_1(x_n)->0. U_2 is continuous in an open neighborhood of x.
Equality on G yields U_2(x)=0. Shared-boundary points were already covered by
U_2's own condition. Thus U_2 vanishes on every point of partial Omega.

The compact closure Omega lies in the closed exterior of D_2. Interior and
smooth-boundary regularity give bounded U_2 and bounded first derivatives on
that compact set, from the exterior where necessary. Thus U_2 is H1(Omega)
and continuous on its closure. Lemma 1 makes it nonzero; Lemma 2 gives H1_0.
This proves part 1 with no smoothness assumption on partial Omega.

The real and imaginary parts solve the weak real Dirichlet eigenproblem.
Their independence follows from Lemma 1. The first eigenvalue is simple because
Omega is connected. Hence there is at least one lower eigenvalue and two
eigenvalues at k^2 counted with multiplicity, proving part 2.

For part 3, put E=G_D2 minus Z_U2. It is open. Let C be a component of
Omega minus Z_U2 and let C' be the component of E containing C. If C' had
a point outside Omega, path connectivity of C' would give a path inside E
from C to outside Omega. Its first-exit point belongs to partial Omega and
still to E, since the entire path lies in E. This contradicts the zero
boundary values of U_2 proved above. Therefore C' lies in Omega minus Z_U2;
maximal connectedness gives C'=C. It is bounded. Lemmas 1 and 3 give the
nonzero phase period. This proves the scoped theorem. QED.



---

# Original target: unresolved

## statement

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## proof status

No complete proof of alternative A or construction for alternative B has
been obtained. The preceding local and conditional results do not discharge
this statement. The selected route's first unresolved implication is the
supergeometric incoming-coefficient condition for the particular analytic
shell at a fixed nonzero parameter. Its small-parameter plane endpoint is
excluded, so a further original-target mechanism would still be needed.

The current input assigns separate scoped verification to the controller.
No native proof-service call on a partial original proof was made, and no
blueprint_verified.md is published for this unresolved statement.
