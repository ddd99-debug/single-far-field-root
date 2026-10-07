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
