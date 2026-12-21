Run_id: 20261221T134154Z_2df1aaa5574d. Statement: Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Write $\gamma$ for trace on $\Sigma$. For real bounded symmetric $R,H$ on $L^2(\Sigma;\mathbb R)$ acting by complex linearity, $C=R+iH$, $H\ge c\,\mathrm{Id}$ with $c>0$, define
$$
 (\Delta+1)v_j=0\text{ in }Q,\quad v_j|_I=0,\quad
 (\partial_\nu+C\gamma)v_j=g_j\text{ on }\Sigma,\qquad
 V_{ij}=\int_\Sigma g_i\gamma v_j,\quad \Phi=-\Im\mathrm{tr}\,V .
$$

Use the fixed-envelope station and above real loads with their actual physical meaning. In DC, $u$ denotes a real Dirichlet basis independent of the two Robin solutions. Prove Theorem DC, including the full Hilbert-space relative accuracy, simultaneous exact finite observations, preservation of the entire resonant cluster and the claims for the optimal full-face pressure objective. Verify the required local asymptotics in HW and the change of inverse at resonance. Check the curvature cancellation and signed distributional charges before pressure observation, the nonlinear lifts, spectral restoration and costs. No uniformity for all unit target rows, exact trajectory to zero or general CB answer asserted.
# Full two-phase pressure steering on an exact resonant room

## DC1. The conclusion and the phases used for control

Work in the actual right-angle one-room mirror model at one, with fixed envelope $O$, actual incident wave $e^{iz}$ and its pressure pair $g$. All physical control takes place on a compact subset of the open buried side $I$ at positive distance from the edge. Suppose the **complete** Dirichlet eigenvalue one on $Q$ is double. Let $u=(u_1,u_2)$ be a real orthonormal basis, and let
$$
               P=\partial_\nu u|_I,\qquad B=\partial_\nu u|_\Sigma.
$$
These are actual Dirichlet mode pressures, not Robin pressures or exterior loads. Both normals are out of the room. On a patch in $I$ use a regular phase
$$
            P=p(\cos\theta,\sin\theta),\quad p>0,\quad
                        |\nabla_I\theta|>0 .
$$
The phase $\theta$ is local to this chapter. It is not a rim coordinate. Require one of the following, on a relatively compact smooth patch.

* A regular level has an embedded subarc on which some real $y$ of compact support satisfies
$$
           \int\big(|\partial_l y|^2-(1+\kappa_c^2/4)y^2\big)\,dl<0 .
                                                               \tag{DC.1}
$$
Here $l$ denotes arclength and $\kappa_c$ the ordinary space curvature. Length greater than $\pi$ suffices by the interval sine test and smoothing.
* There is a regular embedded **closed** level in the patch, with no length condition.

Use an open coordinate rectangle around the chosen arc, or a thin annulus foliated by the closed levels. Call this region $\mathcal P$. Shrink across levels to retain the strict condition. The regular phase of any other independent frame is a reparametrization on a small phase range, so the same level geometry works. Fix $0<\sigma<1/2$.

**Theorem DC.** Take any fixed target $Z_0\in L^2(\Sigma;\mathbb R^2)$ and any $\epsilon>0$. For every sufficiently small $\delta>0$ there is a physical room obtained by a real smooth graph motion supported in $\mathcal P$, with the **same** complete doublet at one and a real basis on it of pressure $B_\delta$ on $\Sigma$ such that
$$
     \|B_\delta-B-\delta Z_0\|_{L^2(\Sigma)}\le\epsilon\delta ,
     \qquad
     \|\mathrm{motion}\|_{C^m}\le C_m\delta^{1/2-\sigma}
                          \quad(m=0,1,\ldots).                    \tag{DC.2}
$$
Here the smallness threshold may depend on $Z_0,\epsilon,\sigma$ and the starting geometry. The same construction works with the indicated fixed loss of exponent for any prescribed finite list of norms, or with constants $C_m$ for all fixed orders as proved below. The basis need not remain orthonormal; its change relative to a smooth orthonormal frame is small. One can prescribe **exactly** the projected increment $\delta\Pi Z_0$ on any given finite-dimensional subspace, $\Pi$ its real orthogonal projection, still satisfying (DC.2). The statements hold from any initial real independent basis. No visibility or nondegeneracy of the first derivative of those observations is assumed.

In particular for the true full pressure experiment define
$$
             \Psi=\min_{D\in\mathbb R^{2\times2}}
                              \|BD-g\|_{L^2(\Sigma)}^2
$$
with pairs regarded as rows for the right matrix action. For $B$ with invertible $\int_\Sigma B^t g$ and positive $\Psi$, there are strict decrements of $\Psi$ by arbitrarily small motions preserving the **exact** full resonance. More precisely $\Psi_{\rm new}\le (1-\delta)\Psi$ for all sufficiently small $\delta>0$. This applies also after the update as long as $\Psi$ is positive and the update is small. No lower bound on a common allowed fraction over a trajectory is asserted. In particular the theorem is not obtained by imposing a small residual bound as an input.

The key additional steps relative to a negative second variation of one loss are cancellation of an entire unwanted distributed charge **before** observation, realization of a positive cone dense in the full trace space and a finite-dimensional restoration. A growing frequency parameter below makes the first-order response at the remote face negligible. Smoothness allows a slower-than-any-power choice by a diagonal argument. We will specify the parameters explicitly.

. Proof:
# theorem thm:resonant_full_pressure_control

## statement
Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Write $\gamma$ for trace on $\Sigma$. For real bounded symmetric $R,H$ on $L^2(\Sigma;\mathbb R)$ acting by complex linearity, $C=R+iH$, $H\ge c\,\mathrm{Id}$ with $c>0$, define
$$
 (\Delta+1)v_j=0\text{ in }Q,\quad v_j|_I=0,\quad
 (\partial_\nu+C\gamma)v_j=g_j\text{ on }\Sigma,\qquad
 V_{ij}=\int_\Sigma g_i\gamma v_j,\quad \Phi=-\Im\mathrm{tr}\,V .
$$

Use the fixed-envelope station and above real loads with their actual physical meaning. In DC, $u$ denotes a real Dirichlet basis independent of the two Robin solutions. Prove Theorem DC, including the full Hilbert-space relative accuracy, simultaneous exact finite observations, preservation of the entire resonant cluster and the claims for the optimal full-face pressure objective. Verify the required local asymptotics in HW and the change of inverse at resonance. Check the curvature cancellation and signed distributional charges before pressure observation, the nonlinear lifts, spectral restoration and costs. No uniformity for all unit target rows, exact trajectory to zero or general CB answer asserted.
# Full two-phase pressure steering on an exact resonant room

## DC1. The conclusion and the phases used for control

Work in the actual right-angle one-room mirror model at one, with fixed envelope $O$, actual incident wave $e^{iz}$ and its pressure pair $g$. All physical control takes place on a compact subset of the open buried side $I$ at positive distance from the edge. Suppose the **complete** Dirichlet eigenvalue one on $Q$ is double. Let $u=(u_1,u_2)$ be a real orthonormal basis, and let
$$
               P=\partial_\nu u|_I,\qquad B=\partial_\nu u|_\Sigma.
$$
These are actual Dirichlet mode pressures, not Robin pressures or exterior loads. Both normals are out of the room. On a patch in $I$ use a regular phase
$$
            P=p(\cos\theta,\sin\theta),\quad p>0,\quad
                        |\nabla_I\theta|>0 .
$$
The phase $\theta$ is local to this chapter. It is not a rim coordinate. Require one of the following, on a relatively compact smooth patch.

* A regular level has an embedded subarc on which some real $y$ of compact support satisfies
$$
           \int\big(|\partial_l y|^2-(1+\kappa_c^2/4)y^2\big)\,dl<0 .
                                                               \tag{DC.1}
$$
Here $l$ denotes arclength and $\kappa_c$ the ordinary space curvature. Length greater than $\pi$ suffices by the interval sine test and smoothing.
* There is a regular embedded **closed** level in the patch, with no length condition.

Use an open coordinate rectangle around the chosen arc, or a thin annulus foliated by the closed levels. Call this region $\mathcal P$. Shrink across levels to retain the strict condition. The regular phase of any other independent frame is a reparametrization on a small phase range, so the same level geometry works. Fix $0<\sigma<1/2$.

**Theorem DC.** Take any fixed target $Z_0\in L^2(\Sigma;\mathbb R^2)$ and any $\epsilon>0$. For every sufficiently small $\delta>0$ there is a physical room obtained by a real smooth graph motion supported in $\mathcal P$, with the **same** complete doublet at one and a real basis on it of pressure $B_\delta$ on $\Sigma$ such that
$$
     \|B_\delta-B-\delta Z_0\|_{L^2(\Sigma)}\le\epsilon\delta ,
     \qquad
     \|\mathrm{motion}\|_{C^m}\le C_m\delta^{1/2-\sigma}
                          \quad(m=0,1,\ldots).                    \tag{DC.2}
$$
Here the smallness threshold may depend on $Z_0,\epsilon,\sigma$ and the starting geometry. The same construction works with the indicated fixed loss of exponent for any prescribed finite list of norms, or with constants $C_m$ for all fixed orders as proved below. The basis need not remain orthonormal; its change relative to a smooth orthonormal frame is small. One can prescribe **exactly** the projected increment $\delta\Pi Z_0$ on any given finite-dimensional subspace, $\Pi$ its real orthogonal projection, still satisfying (DC.2). The statements hold from any initial real independent basis. No visibility or nondegeneracy of the first derivative of those observations is assumed.

In particular for the true full pressure experiment define
$$
             \Psi=\min_{D\in\mathbb R^{2\times2}}
                              \|BD-g\|_{L^2(\Sigma)}^2
$$
with pairs regarded as rows for the right matrix action. For $B$ with invertible $\int_\Sigma B^t g$ and positive $\Psi$, there are strict decrements of $\Psi$ by arbitrarily small motions preserving the **exact** full resonance. More precisely $\Psi_{\rm new}\le (1-\delta)\Psi$ for all sufficiently small $\delta>0$. This applies also after the update as long as $\Psi$ is positive and the update is small. No lower bound on a common allowed fraction over a trajectory is asserted. In particular the theorem is not obtained by imposing a small residual bound as an input.

The key additional steps relative to a negative second variation of one loss are cancellation of an entire unwanted distributed charge **before** observation, realization of a positive cone dense in the full trace space and a finite-dimensional restoration. A growing frequency parameter below makes the first-order response at the remote face negligible. Smoothness allows a slower-than-any-power choice by a diagonal argument. We will specify the parameters explicitly.

## proof
### Three domains and the two quadratic forms

We use the standard elementary background of Helmholtz theory. On a bounded obstacle with Lipschitz boundary and connected exterior the zero Dirichlet scattering problem for an entire plane wave has a unique locally finite $H^1$ total (including up to the wall) with outgoing scattered part. Two outgoing solutions of the Helmholtz equation beyond a ball with the same full far field agree there by Rellich's lemma. One can obtain these facts by expansion in spherical harmonics outside a larger sphere. The outgoing components are multiples of $h_\ell^{(1)}(r)$ with nonzero leading coefficients. For the variational construction on the truncated exterior the exact outer Dirichlet-to-Neumann map at radius $L$ has multipliers $(h_\ell^{(1)})'(L)/h_\ell^{(1)}(L)$ with strictly positive imaginary part by the Wronskian and leading real part $-(\ell+1)/L+O(1)$ by the fixed-argument large-order Bessel formula. Thus its negative contributes a positive principal form on $H^{1/2}$ up to compact terms. The truncated form is Fredholm by adding a mass and using the compact embeddings, and the imaginary part and continuation give uniqueness. One imposes the inhomogeneous outer condition by applying $\partial_r-\mathrm{DtN}$ to the plane. The limiting amplitude convention follows from the same expansion or Green's formula. Throughout we use the usual Sobolev trace, compactness, local smooth-boundary elliptic estimates and interior analyticity for Helmholtz. The edge estimates needed in addition are proved below.

The two transverse one-sided walls give the exposed and buried faces in the statement, including
$$G_A=E\ \dot\cup\ \Sigma\ \dot\cup\ Q.$$
The second exterior is its mirror. In particular the chamber and the mirror chamber supply positive symmetric difference. The envelope is Lipschitz, $Z=Z\circ M$ by uniqueness, and off the seam it is smooth up to the faces. Here is the regularity of the actual pressure needed in this argument. Near the seam use the two smooth signed distances and nearest seam arclength, at a right angle. The symmetric positive weak gradient matrix is identity along the seam. Near each coordinate plane $x_i=0$, $i=1,2$, with $j=3-i$, add to the other coordinates $x_k$ the correction
$$
       -x_i\zeta(x_i/x_j)
             A_{ik}(x|_{x_i=0})/A_{ii}(x|_{x_i=0}),
$$
where $A$ denotes that matrix, and the smooth cutoff is one about zero, supported in $(-1/3,1/3)$. The quotient is $O(x_j)$ with bounded derivatives. Thus the corrections have disjoint collars and extend by zero at the edge as $C^{1,1}$ with vanishing first derivatives there: differentiating twice on the support only gives bounded terms. They fix the two sides and give a locally invertible near-identity change. On the plane the derivative in the $k$th row for $k\ne i$ is $e_k^t-(A_{ik}/A_{ii})e_i^t$. Conjugation by that derivative and division by the Jacobian eliminate mixed normal entries. Now reflect $Z$ oddly across both planes, the density evenly and the matrix by reflecting its two indices. Mixed entries vanish at their reflection planes, so the result is Lipschitz and elliptic. The weak equation holds throughout by restricting the doubly odd part of each test, a zero-Dirichlet test on the planes. Interior difference quotients yield $H^2$, preserved back in the original coordinates. In particular the complete face normal derivatives are in $L^2$ and give Green's formula by the divergence theorem in Lipschitz charts for $H^1$ fluxes, with outward derivative of $E$ on $\Sigma$ equal to $-q$. Any fixed real combination annihilating $g$ would give a real combination of the two totals zero along with its normal derivative on an open face. Zero extension through a subpatch is weak Helmholtz and hence analytic, so the combination vanishes throughout $E$. At infinity the same combination of $\cos z,\sin z$ would be $O(r^{-1})$. Taking fixed $z=0,\pi/2$ and going to infinity in a transverse direction gives both coefficients zero.

Use $X=\{v\in H^1(Q):v|_I=0\}$ with its full $H^1$ norm. The weak operator is represented bilinearly by
$$
 a(u,w)=\int_Q(\nabla u\cdot\nabla w-uw)+
 \int_\Sigma (C\gamma u)\gamma w .
$$
The load is $\ell_j(w)=\int_\Sigma g_j\gamma w$. Conjugation of the test is allowed. Relative to the coercive form with positive mass the two differences are compact by compact volume and $L^2$ trace maps. A null solution tested against its conjugate has zero trace on $\Sigma$ by the positive imaginary part. It has zero conormal there as well, hence vanishes by local continuation and connectedness. This gives the unique bounded inverse even at full Dirichlet resonances. Symmetry gives $V_{ij}=a(v_i,v_j)$. For real $\xi$ test the combination $\sum\xi_jv_j$ against its conjugate. With $K=-\Im V$ (entrywise imaginary part),
$$
 \xi^t K\xi=\|H^{1/2}\textstyle\sum_j\xi_j\gamma v_j\|_2^2,\qquad
 \Phi=\sum_j\|H^{1/2}\gamma v_j\|_2^2 .
 \tag{R1}
$$
Also $\|V\|_2\le \left(\sum\|g_i\|_2^2/c\right)^{1/2}\sqrt\Phi$, using the operator norm for matrices.

If $\Phi=0$ both traces vanish, the nonlocal terms are zero and both solutions are real by conjugation and uniqueness (the conjugate again has zero trace and the same real conormal). Glue $v_1+iv_2$ on $Q$ to $Z$ on $E$. This gives an $H^1_{\rm loc}$ field, also $H^1$ on bounded truncations of the fluid, by equality of the two traces on $\Sigma$. In the distributional equation the two outward fluxes $q$ and $-q$ cancel on the open face. The edge lies on the physical boundary and is avoided by compactly supported tests in the fluid. There is no interior edge source. On $I$ and $M\Sigma$ the trace is zero and the remainder of the wall has area zero. The scattered part is exactly the outgoing one at infinity. Thus it is $U_A$, and reflection gives $U_B$ with the same incident coefficient and the same field on $E$. Conversely equality of far fields gives equality on $E$ by Rellich and continuation, hence zero on both exposed faces and equality with $Z$ by exterior uniqueness. The restriction of $U_A$ to $Q$ has zero Dirichlet trace on both faces. Its real parts in the sense of the two quadratures have conormals $g_j$ on the open $\Sigma$ by interior smoothness there. To pass to weak tests up to the seam, one can first truncate boundedly the real and imaginary parts of an $X$ test and then cut out the edge by a logarithmic cutoff between radii $\delta^2,\delta$. The squared $L^2$ gradient cost is $O(1/|\log\delta|)$ and the cutoffs converge in this use in $H^1$. Integration away from the edge and density prove the mixed identities. Thus the two components are $v_j$, giving $\Phi=0$. At zero the chamber necessarily contains two independent real Dirichlet modes by independence of $g$. For any original $k,d$, the transformation $X=k^{-1}P X_{\rm mod}$, $P$ orthogonal with $P e_z=d$, preserves all the material conditions and sends the far field to $k^{-1}F(P^t\omega)$ by direct substitution.



# A phase-level term beyond the rank test in the buried shape Hessian

## HW1. Local wall and notation

This calculation is for the actual mirror room $Q$ at wave number one. Use the fixed local impedance $i\,\mathrm{Id}$ on $\Sigma$ and a compactly supported Dirichlet datum $f$ in a smooth open patch of $I$ at positive distance from $\bar\Sigma$. Write $w_f$ for the Helmholtz solution with that datum on $I$, zero elsewhere on $I$ and homogeneous Robin condition on $\Sigma$. The inverse with zero data on $I$ is bounded by the variational proof of (R1), irrespective of the whole Dirichlet spectrum. Set $\Lambda f=\partial_\nu w_f|_I$ with $\nu$ out of the room. Write $L=(\Lambda+\overline\Lambda)/2$ where $\overline\Lambda f=\overline{\Lambda\bar f}$. Green's identity gives transpose symmetry of $\Lambda$. Hence $L$ is real symmetric and
$$
   \mathcal E(f)=\Re\int_I \bar f\Lambda f
       =\int_I\bar f Lf=\int_Q(|\nabla w_f|^2-|w_f|^2).          \tag{HW.1}
$$
Complex conjugation of the datum leaves this energy unchanged. In estimates only the output on fixed compact patches is needed. The usual local Dirichlet estimates give $\|Lf\|_{L^2(\text{patch})}\le C\|f\|_{C^2}$ for the supported inputs. Indeed extend $f$ smoothly along a short normal collar, cut off and use the bounded variational inverse and local $H^2$ estimate away from the edge.

Use real smooth amplitude $\chi$ compactly supported in the patch and a real smooth phase $\phi$ with $g=|\nabla_I\phi|>0$ there. Use the following orthonormal frame on $I$,
$$
         e_1=\nabla_I\phi/g,\qquad e_2\ \text{tangent to the level}.
$$
Write $\mathbf n=-\nu$ for the inward normal and $S=D\mathbf n$ on tangent vectors, with matrix entries
$$
                     \begin{pmatrix}s&w\\w&v\end{pmatrix}
$$
in this frame. Let $\kappa_c$ be the ordinary space curvature of a level curve of $\phi$ and $l$ its arclength. We prove
$$
 \begin{split}
 \mathcal E(\chi e^{iN\phi})&=
             N E_{-1}(\phi)+E_0(\phi)+N^{-1}E_1(\phi)
                  +N^{-2}E_2(\phi)+N^{-3}E_3(\phi)+O(N^{-4}),\\
 E_{-1}(\phi)&=\int_I g\chi^2,\qquad
 E_0(\phi)=\frac12\int_I v\chi^2,\\
 E_1(\phi)&=\frac12\int d\phi\int_{\{\phi=\mathrm{const}\}}
       \left(\left|\partial_l(\chi/g)\right|^2+
               \left(w^2-\kappa_c^2/4-1\right)(\chi/g)^2\right)\,dl .
                                                                    \tag{HW.2}
 \end{split}
$$
The outer integral in $E_1$ is over level values. The higher coefficients need only be smooth local expressions with bounded fixed derivatives under the bounds given below. The mixed normal curvature $w$ and the last negative unit term will both matter.

All finite expansion and error estimates below hold uniformly under fixed sufficiently high **finite** derivative bounds on the wall charts and data, a positive gradient margin, fixed patch and collar margins and a uniform bound on the Robin inverse. The estimates hold as the phase and amplitudes vary under those bounds. They can also be differentiated once in a uniformly smooth finite parameter on taking a few extra expansion orders first. No assumption on uniform analytic geometry is needed.

## HW2. Boundary layer expansion

Use coordinates $(y,r)$ with $y\in I$ and $r\ge0$ inward normal distance. Put $t=Nr$. The Jacobian $J(r)=\det(1+rS)$ and tangential density matrix $G(r)=J(r)(1+rS)^{-2}$ have expansions
$$
 \begin{split}
   J&=1+Hr+Kr^2,\qquad H=s+v,\quad K=sv-w^2,\\
   G&=1+r(H\,1-2S)+r^2(K\,1-2HS+3S^2)+O(r^3).
 \end{split}                                                       \tag{HW.3}
$$
The tangential gradients and area below are for the base surface. We justify using a cutoff expansion
$$
        w_f\simeq e^{iN\phi(y)}
          \sum_{j=0}^{J_0} N^{-j} U_j(y,t),\qquad
        U_0=\chi e^{-gt},\qquad U_j(y,0)=0\quad(j\ge1),            \tag{HW.4}
$$
where every coefficient is $e^{-gt}$ times a polynomial in $t$ supported over the same patch. Indeed the equation in these coordinates is
$$
      -\partial_r(J\partial_r w_f)
                 -\operatorname{div}_I(G\nabla_I w_f)-Jw_f=0.
$$
After removing the exponential and dividing by $N^2$, the leading operator is $D=-\partial_t^2+g^2$. Taylor expand the coefficients in $r=t/N$. Each next equation has $D U_j$ equal to a known polynomial times $e^{-gt}$. It is solved uniquely with zero value at $t=0$ in this class by the polynomial equation $-P''+2gP'=F$. Thus all calculated terms depend smoothly on finitely many derivatives of the data and metric.

Multiplying by a fixed normal cutoff equal to one near zero costs exponentially small errors on its derivative support. Away from the cutoff derivatives the strong residual before division by $N^2$ is bounded by $C N^{1-J_0}(1+t)^A e^{-c t}$ for some finite $A$, using Taylor's formula in (HW.3) to the needed further orders. These estimates hold also with fixed spatial derivatives at the cost of fixed powers of $N$, and one finite parameter derivative of the original unmodulated expressions costs at most one extra power of $N$ if the phase varies. Taking $J_0$ sufficiently large makes the error between the approximate and true fields smaller than any requested fixed inverse power in $H^1$ by the homogeneous Robin inverse. Local $H^2$ and higher fixed estimates give the same conclusion on the compact patch and for the conormal there, using additional orders. The proof also applies to the conjugate operator with impedance $-i\,\mathrm{Id}$, with exactly the same local expansion. The finite estimates follow directly from this construction. In particular a differentiated expansion for a phase $\phi+\eta/N$ with a parameter-dependent $\eta$ has the same remainder after retaining one or more extra terms and then discarding the unnecessary ones.

For the energy, after removing the exponential use in the collar the integral in $dt\,dS_y$ of
$$
 N J |U_t|^2
  +N\,G\big(i\nabla\phi\, U+N^{-1}\nabla U,
                        \overline{i\nabla\phi\, U+N^{-1}\nabla U}\big)
  -N^{-1}J|U|^2,\qquad U=\sum_j N^{-j} U_j .
$$
All coefficient integrals may be extended to $0\le t<\infty$ by exponential decay. The justified energy expansion follows by substitution. We next compute its first three coefficients.

## HW3. Calculation through inverse first order

With the overall $N$ removed the first quadratic form is
$$
       F_0(U)=\int (|U_t|^2+g^2|U|^2).
$$
Its derivative at $U_0$ on zero-trace variations is zero. The coefficient of $N^{-1}$ in the form is
$$
 F_1(U)=\int\big( t H |U_t|^2+t g^2(v-s)|U|^2
                 +2\Im(\bar U\,\nabla\phi\cdot\nabla U)\big).
$$
Thus $F_0(U_0)=E_{-1}$ and $F_1(U_0)=E_0$ in (HW.2). For the next coefficient write $D=-\partial_t^2+g^2$ with zero boundary value. The real and imaginary linearized sources of $F_1$ at $U_0$, using the convention of dividing the first derivative by two, are
$$
 \begin{split}
   L_R&= (H g-2s g^2 t)\chi e^{-gt},\\
   L_I&= -\left(2\nabla\phi\cdot\nabla\chi+
             \Delta_I\phi\,\chi-2t\nabla\phi\cdot\nabla g\,\chi\right)e^{-gt}.
 \end{split}
$$
The first is obtained by integrating the $t$ derivative in $F_1$ by parts. For an imaginary perturbation $iV$ the cross term gives $2\int(U_0\nabla\phi\cdot\nabla V-V\nabla\phi\cdot\nabla U_0)$, giving the second source. The equation for $U_1$ is $D U_1=-L_R-iL_I$ by the same local expansion of the real Helmholtz equation. The net contribution involving $U_1$ to $E_1$ is therefore
$$
                  -\int\left(L_R D^{-1}L_R+L_I D^{-1}L_I\right).
$$
No $U_2$ term survives since its trace is zero. For $L=(B+Ct)e^{-gt}$ one obtains
$$
 \begin{split}
 D^{-1}L&=e^{-gt}\left[
        \left(\frac{B}{2g}+\frac{C}{4g^2}\right)t+\frac{C}{4g}t^2\right],\\
 \int_0^\infty L D^{-1}L\,dt
     &=\frac{B^2}{8g^3}+\frac{BC}{4g^4}+\frac{5C^2}{32g^5}.
 \end{split}                                                       \tag{HW.5}
$$
The direct term at the next order, from (HW.3) evaluated at $U_0$, is
$$
 \int\left[ t^2g^2(s^2+w^2)\chi^2 e^{-2gt}
                            +|\nabla U_0|^2-|U_0|^2\right] .
$$
In fact the $11$ entry of the quadratic tangential coefficient is $s^2-sv+2w^2$, and adding the normal $K$ gives the displayed coefficient. The curvature contribution after subtracting the $L_R$ cost in (HW.5) is $(2sv-v^2+2w^2)\chi^2/(8g)$ under $dS_y$.

For the rest write $\chi_j=e_j\chi$, $b_j=e_j\log g$ and $c=\operatorname{div}_I e_1$. The direct tangential term, after multiplying its density by $2g$, is
$$
      \chi_1^2+\chi_2^2-(b_1\chi_1+b_2\chi_2)\chi
                               +(b_1^2+b_2^2)\chi^2/2 .
$$
The $L_I$ cost in the same normalization is
$$
         \frac14\left[(2\chi_1+(c-b_1)\chi)^2+b_1^2\chi^2\right].
$$
Subtracting and integrating the term $-c\chi_1\chi$ by parts in measure $dS_y/g$ gives the full expression
$$
 E_1=\frac12\int_I\frac{dS_y}{g}
 \left[\chi_2^2-b_2\chi_2\chi+
   \left(\frac{b_2^2}{2}+\frac{e_1 c}{2}+\frac{c^2}{4}
         +\frac{2sv-v^2+2w^2}{4}-1\right)\chi^2\right].           \tag{HW.6}
$$
For this integration the divergence of $e_1$ in the indicated measure is $c-b_1$.

Use the tangential Levi-Civita connection. Symmetry of the Hessian of $\phi$ gives $\nabla_{e_1} e_1=b_2 e_2$ and by the definition of $c$, $\nabla_{e_2}e_1=c e_2$. The Gauss equation reads
$$
                      e_1 c-e_2 b_2+b_2^2+c^2=-K .
$$
This follows also by computing the $e_2$ component of $R(e_1,e_2)e_1$ from these connection coefficients. In measure $dS_y/g$ the divergence of $e_2$ is $-2b_2$. Substitute the Gauss equation into (HW.6) and integrate $e_2 b_2$ by parts. The result is
$$
       E_1=\frac12\int_I \frac{dS_y}{g}
                \left[(\chi_2-b_2\chi)^2
                     +(w^2-(c^2+v^2)/4-1)\chi^2\right].
$$
Since $\kappa_c^2=c^2+v^2$ and $\chi_2-b_2\chi=g\partial_l(\chi/g)$, the coarea formula gives exactly (HW.2).

## HW4. The cross term and its two possible negative orders

Suppose on the patch $P=p(\cos\theta,\sin\theta)$ is a real two-vector with $p>0$ and $\theta$ a smooth real phase. Write $J$ for the positive quarter turn of pairs in this part and let $a$ be a real smooth scalar. For the real carrier
$$
              h_N=\chi\cos(N\phi)/p
$$
consider the cross term
$$
         \mathcal B(h_N)=\int_I (a J P h_N)\cdot L(P h_N).
$$
Here $L$ acts on each component. For $D^j E_l$ denoting variation in the scalar phase $\phi$ in (HW.2), with $\chi$ kept fixed, one has
$$
 \begin{split}
     4\mathcal B(h_N)
       ={}&N^{-1}D^2 E_{-1}[\theta,a]+N^{-2}D^2 E_0[\theta,a]\\
          &+N^{-3}\left(D^2 E_1[\theta,a]
                     +\tfrac16 D^4 E_{-1}[\theta,\theta,\theta,a]\right)
                                    +O(N^{-4}).                    \tag{HW.7}
 \end{split}
$$
Indeed twice $\mathcal B$ is the derivative at $\delta=0$ of the sum of energies for the two real inputs
$$
              \chi\cos(N\phi)
             \big(\cos(\theta+\delta a),\,\sin(\theta+\delta a)\big).
$$
This sum equals the energy of $\chi\cos(N\phi)e^{i(\theta+\delta a)}$ because $L$ is real symmetric. Expand the cosine. The cross terms between opposite oscillations are smaller than any prescribed fixed inverse power by (HW.4) and integration by parts against $2N\phi$, also after one $\delta$ derivative. Hence the sum is one fourth the sum of the energies in (HW.2) for the two phases $\phi\pm(\theta+\delta a)/N$ up to these errors, using conjugation invariance. Taylor expansion in the phase shifts now proves (HW.7). This derivation retains the subprincipal term even where the leading test degenerates.

The first derivative test from the cross term is
$$
            D^2 E_{-1}[\theta,a]
                 =\int_I\frac{\chi^2}{g}(e_2\theta)(e_2 a).         \tag{HW.8}
$$


# Full two-phase pressure steering on an exact resonant room

## DC1. The conclusion and the phases used for control

Work in the actual right-angle one-room mirror model at one, with fixed envelope $O$, actual incident wave $e^{iz}$ and its pressure pair $g$. All physical control takes place on a compact subset of the open buried side $I$ at positive distance from the edge. Suppose the **complete** Dirichlet eigenvalue one on $Q$ is double. Let $u=(u_1,u_2)$ be a real orthonormal basis, and let
$$
               P=\partial_\nu u|_I,\qquad B=\partial_\nu u|_\Sigma.
$$
These are actual Dirichlet mode pressures, not Robin pressures or exterior loads. Both normals are out of the room. On a patch in $I$ use a regular phase
$$
            P=p(\cos\theta,\sin\theta),\quad p>0,\quad
                        |\nabla_I\theta|>0 .
$$
The phase $\theta$ is local to this chapter. It is not a rim coordinate. Require one of the following, on a relatively compact smooth patch.

* A regular level has an embedded subarc on which some real $y$ of compact support satisfies
$$
           \int\big(|\partial_l y|^2-(1+\kappa_c^2/4)y^2\big)\,dl<0 .
                                                               \tag{DC.1}
$$
Here $l$ denotes arclength and $\kappa_c$ the ordinary space curvature. Length greater than $\pi$ suffices by the interval sine test and smoothing.
* There is a regular embedded **closed** level in the patch, with no length condition.

Use an open coordinate rectangle around the chosen arc, or a thin annulus foliated by the closed levels. Call this region $\mathcal P$. Shrink across levels to retain the strict condition. The regular phase of any other independent frame is a reparametrization on a small phase range, so the same level geometry works. Fix $0<\sigma<1/2$.

**Theorem DC.** Take any fixed target $Z_0\in L^2(\Sigma;\mathbb R^2)$ and any $\epsilon>0$. For every sufficiently small $\delta>0$ there is a physical room obtained by a real smooth graph motion supported in $\mathcal P$, with the **same** complete doublet at one and a real basis on it of pressure $B_\delta$ on $\Sigma$ such that
$$
     \|B_\delta-B-\delta Z_0\|_{L^2(\Sigma)}\le\epsilon\delta ,
     \qquad
     \|\mathrm{motion}\|_{C^m}\le C_m\delta^{1/2-\sigma}
                          \quad(m=0,1,\ldots).                    \tag{DC.2}
$$
Here the smallness threshold may depend on $Z_0,\epsilon,\sigma$ and the starting geometry. The same construction works with the indicated fixed loss of exponent for any prescribed finite list of norms, or with constants $C_m$ for all fixed orders as proved below. The basis need not remain orthonormal; its change relative to a smooth orthonormal frame is small. One can prescribe **exactly** the projected increment $\delta\Pi Z_0$ on any given finite-dimensional subspace, $\Pi$ its real orthogonal projection, still satisfying (DC.2). The statements hold from any initial real independent basis. No visibility or nondegeneracy of the first derivative of those observations is assumed.

In particular for the true full pressure experiment define
$$
             \Psi=\min_{D\in\mathbb R^{2\times2}}
                              \|BD-g\|_{L^2(\Sigma)}^2
$$
with pairs regarded as rows for the right matrix action. For $B$ with invertible $\int_\Sigma B^t g$ and positive $\Psi$, there are strict decrements of $\Psi$ by arbitrarily small motions preserving the **exact** full resonance. More precisely $\Psi_{\rm new}\le (1-\delta)\Psi$ for all sufficiently small $\delta>0$. This applies also after the update as long as $\Psi$ is positive and the update is small. No lower bound on a common allowed fraction over a trajectory is asserted. In particular the theorem is not obtained by imposing a small residual bound as an input.

The key additional steps relative to a negative second variation of one loss are cancellation of an entire unwanted distributed charge **before** observation, realization of a positive cone dense in the full trace space and a finite-dimensional restoration. A growing frequency parameter below makes the first-order response at the remote face negligible. Smoothness allows a slower-than-any-power choice by a diagonal argument. We will specify the parameters explicitly.

## DC2. A real linear transfer of boundary pairs

Use column notation for vectors in the quarter turn $J(x_1,x_2)=(-x_2,x_1)$. For a smooth pair $f$ supported in $\mathcal P$ let $w=w(f)$ be the two real solutions, orthogonal in volume to the two modes, with boundary values $f$ on $I$ and zero on $\Sigma$, and
$$
          (-\Delta-1)w_j=\sum_i u_i A_{ij}(f),\qquad
                      A_{ij}(f)=\int_I P_i f_j .                  \tag{DC.3}
$$
Indeed a lifting supported near this patch exists; Green's identity gives precisely these coefficients and the remaining zero-Dirichlet equation is inverted on the orthogonal complement. Write
$$
  \mathcal T(f)=\big(\mathrm{sym}\,A(f),\partial_\nu w(f)|_\Sigma\big)
         \in\mathcal Y=\mathrm{Sym}_2(\mathbb R)
                               \oplus L^2(\Sigma;\mathbb R^2),
              \qquad \Lambda f=\partial_\nu w(f)|_I .
$$
Here $\mathrm{sym}\,A=(A+A^t)/2$. The scalar map acts separately on each coordinate. The comparison energy (HW.1) and symmetry hold with $\Lambda$ real and $L=\Lambda$, by Green's identity and orthogonality. The projected real inverse replaces the dissipative inverse in HW.

We give some regularity details for the transfers below. For the Dirichlet zero-boundary resolvent of $-\Delta-1$ on the orthogonal complement, $L^2$ volume inputs projected to this complement give $H^2$ outputs with a uniform bound at the fixed domain. Interior and smooth-face estimates apply. Near the edge take signed distance coordinates to the two sides and arclength of the nearest edge point. The symmetric weak gradient matrix $A_*$ is identity at the edge. Add to each coordinate $x_k$, $k\ne i$, near side $x_i=0$ the correction
$$
       -x_i\zeta(x_i/x_{3-i})\,
       (A_*)_{ik}(x|_{x_i=0})/(A_*)_{ii}(x|_{x_i=0}),\quad i=1,2,
$$
where $\zeta$ is one near zero and supported on $(-1/3,1/3)$. The collars do not overlap. The quotient is smooth and $O(x_{3-i})$, so first derivatives of the correction are $O(x_{3-i})$ on the collar and second derivatives bounded. The extension by zero is $C^{1,1}$ at the edge. This near-identity change preserves the sides, eliminating the mixed normal terms by conjugation with its derivative on that side. Reflect the solution and right side oddly across both planes, the density evenly and the matrix by reflecting both indices. It remains Lipschitz because of the zero mixed terms. Testing with the doubly odd part gives the equation across the planes. Interior difference quotients yield $H^2$, preserved back in the original coordinates. This also applies to the modes and locally to the exterior $Z$; all normal derivatives measured on $\Sigma$ are in $L^2$. We will use the same estimates after smooth variations supported far from the edge. On the patch smooth estimates hold to any fixed order for homogeneous solutions, and for (DC.3) with smooth lifted data. In particular $\mathcal T$ is continuous in the $C^2$ norm on that fixed compact support.

## DC3. Spectral chart and its true quadratic transfer

For real outward normal height $h$ supported in $\mathcal P$ use a smooth tubular extension with fixed transverse cutoff, moving by identity plus that extension. For small $C^1$ norm this is a diffeomorphism supported off $\Sigma$ and the edge, inside the original opposite material, with the reflected motion on the second obstacle. The envelope, incident field, wall joins and all topology are preserved. On pullback the Dirichlet forms and mass depend analytically on $h$ in a $C^1$ ball, using the Jacobian and inverse metric. Integrate the resolvent on a small circle enclosing just one double eigenvalue. The initial resolvent is bounded from $H^{-1}$ to $H^1_0$ there by spectral expansion, hence the projection after pullback is analytic by the inverse series. Project $u$ and mass-orthonormalize by the positive inverse square root, then rotate analytically so the Eulerian basis derivative is orthogonal in volume to both initial modes. Indeed its initial matrix of inner products is skew by normalization and zero boundary values, so the exponential of the negative of this linear matrix implements the choice. Use $S$ for the energy matrix in this frame minus identity. Thus $S=0$ preserves the whole doublet and excludes any added modes at one for small changes.

Write $\mathcal F(h,D)$ for $(S,B(h)(1+D))$ where $B(h)$ is the $\Sigma$ conormal in this frame and $D$ is a real two by two matrix near zero. The output is analytic into $\mathcal Y$. For example one may work with $C^3$ norm on the heights: the pulled strong equation is bounded from the zero-Dirichlet $H^2$ space to $L^2$ and the circle inverse acts in these spaces by DC2, so the resolvent series also gives $H^2$ analyticity. The fixed charts at $\Sigma$ give the trace. All fixed-order Taylor remainders are controlled by the corresponding powers of the parameter norm. For differentiations at smooth supported heights, local smooth regularity on the moving patch also follows by the same form inversion and the usual nested local estimates.

For a straight normal variation with scalar velocity $h$, the Eulerian derivative has trace $-hP$ on $I$, zero on $\Sigma$, and equation with source $u S'$. Differentiating at fixed points gives this equation from $(-\Delta-1)u(h)=u(h)S(h)$. The wall value follows by differentiating the moving zero and the derivative is orthogonal as above. Thus $u'=w(-hP)$, $S'=A(-hP)$ and
$$
       \mathcal F'(0)[h,D]=\mathcal T(-hP)+(0,BD).              \tag{DC.4}
$$
Here $P$ denotes the **pair** and $h$ is scalar. The first matrix component is onto $\mathrm{Sym}_2$: if a quadratic form vanishes on $P$ everywhere in the patch, it vanishes on an interval of directions. Fix three restoring speeds with invertible matrix derivative. Their use by the implicit function theorem exactly restores $S=0$ at cost $O(\|S\|)$ in each fixed order for nearby parameters.

At second order the Dirichlet value of $u''$ on $I$ is
$$
       -2h\partial_\nu u'-h^2\partial_{\nu\nu}u
                =2h\Lambda(hP)+H h^2 P,\qquad H=\mathrm{div}_I\nu,
$$
by the equation on the zero face. Its source is $u S''+2u'S'$. Orthogonality of $u'$ gives $S''=A(2h\Lambda(hP)+Hh^2P)$ by (DC.3). Consequently for $D=0$
$$
 \tfrac12\mathcal F''[h,h]
  =\mathcal T(G(h))+(0,B D_2(h))+\mathcal R(h),
 \quad G(h)= h\Lambda(hP)+\tfrac H2 h^2P,
 \quad \|\mathcal R(h)\|\le C\|u'\|_2\|S'\|.                    \tag{DC.5}
$$
Here $D_2(h)_{ij}=\frac12\int_Q u_i u_j''$ and its size is bounded by $C\|h\|_{C^3}^2$. The error bound uses the zero-Dirichlet reduced inverse on the orthogonal source $u'S'$ and its conormal estimate from DC2. The formulas do not require a smooth continuation of the eigenfunctions to the interior of the moving material. The Eulerian equations hold by differentiation on interior subsets, with derivatives given by subtracting transport from the fixed-domain pullbacks, smooth on the support and $H^2$ near the fixed corner.

## DC4. Oscillatory transfer and its two types of charges

The calculations of HW1–HW4 up to (HW.8) apply to the real reduced operator of DC2. We include those calculations below. To justify the change of inverse, take a wave packet with boundary value $\chi e^{iN\phi}$ supported on a regular phase patch. The coefficients $A$ in (DC.3) are smaller than every fixed inverse power by integration by parts tangentially. The approximate solution (HW.4) with the normal cutoff has the same property for its mass pairings against the two fixed smooth modes. Indeed tangential differentiation of the amplitudes produces fixed polynomials in $Nr$ times exponential decay in $Nr$, uniformly integrable. The remainder has zero boundary and its forcing has the bounds of HW2 plus the superalgebraically small terms of (DC.3). Its component in the kernel is the negative projection of the approximate solution. The reduced global estimates of DC2 and higher local estimates give the asserted expansion and remainders to arbitrary fixed order, including the conormal on the patch. On $\Sigma$ the approximate wave is zero near the entire face. Hence $\mathcal T$ on such boundary data, as well as $\Lambda$ on a separated patch, is smaller than **every fixed inverse power** in its indicated norm. The conclusions allow an additional fixed smooth phase of modulus one in the amplitude and differentiation in a fixed smooth phase parameter, by using additional orders. A finite cover and partition give the same expansion on an annulus with single-valued complex exponential and local lifts of the phase. The local construction of the coefficients commutes with patching by uniqueness of the polynomial transport problems, or can be used directly with the globally defined phase differential.

For a real carrier
$$
              h_N=\chi\cos(N\phi+\psi)/p
$$
with smooth compactly supported real $\chi$ and nonstationary $\phi$, $\mathcal T(-h_N P)$ is therefore superalgebraically small. The boundary expression $G(h_N)$ has an expansion on the patch in integer powers from $N^1$ down, with a smooth nonoscillatory part $m_N$ and oscillatory terms at twice the frequency. At any prescribed finite order this means a finite sum of smooth amplitudes times powers of $N$, with or without the exponential and its conjugate, and remainder $O(N^{-k})$ in $C^2$ for any prescribed $k$ by going far enough. This follows directly by taking the normal derivative in (HW.4) and multiplying by $h_N$. Thus in $\mathcal T(G(h_N))$ the oscillatory part is negligible to arbitrary order.

Decompose $m_N$ along $P$ and $JP$. Its component parallel to $P$ is removed by a **real first-order increment** via (DC.4). The remaining component is $(JP/p^2)\,m_N\cdot JP$. Its scalar charge is determined in each order by testing against any smooth $a$:
$$
  \int_I a\, JP\cdot m_N
             \ \sim\int_I h_N\,a JP\cdot\Lambda(h_N P).          \tag{DC.6}
$$
Here $\sim$ denotes agreement of the expansions; the curvature term is parallel and the twice-frequency terms integrate to negligible errors. The cancellation is made before pressure observation, so does not require any estimate on the cost of approximating a prescribed first-order output.

Take $\Phi_N=\phi+\psi/N$ in the calculation (HW.7), denoting a carrier phase here, not the Robin loss. It gives the following two types.

1. With $\psi=0$ all transverse coefficients in (DC.6) above order $N^{-1}$ vanish and the $N^{-1}$ charge $q_1$ has
$$
     4\int_I a q_1
       =\int_I\frac{\chi^2}{|\nabla\phi|}\,(e_2\theta)(e_2 a),
                       \qquad e_2\perp\nabla\phi,\ |e_2|=1 .      \tag{DC.7}
$$
2. Let $\phi=\theta$, write $e_1=\nabla\theta/g_0$, $g_0=|\nabla\theta|$, let $T$ be the unit tangent to the levels and $w$ the mixed curvature of HW in this frame. On an open rectangle take a smooth $\psi$ solving
$$
                              T\psi=w .                         \tag{DC.8}
$$
This is just integration along the arcs. On a closed-level annulus write $L(\theta)$ for level length, choose an integer $m$ and put
$$
     b(\theta)=\left(2\pi m-\int_{\{\theta\}}w\,dl\right)/L(\theta),
                      \qquad T\psi=w+b(\theta).
$$
Then $e^{i\psi}$ is smooth single-valued by integration starting at a smooth transverse section. For the following cancellation on the annulus take $\chi=g_0\,\xi(\theta)$, where $\xi$ is a smooth interval cutoff. On the open rectangle $\chi$ is arbitrary.

We compute (DC.6) through order $N^{-3}$ in case 2. In particular we must eliminate the whole order $N^{-2}$ charge for **arbitrary** $a$. The principal second variation from (HW.8) starts at zero. At $\Phi_N$ the perpendicular unit vector is
$$
       T_N=T-N^{-1} (T\psi)e_1/g_0+O(N^{-2}).
$$
Thus the first variation of (HW.8) in that small phase change contributes $-\chi^2(T\psi)(T a)/g_0$ to the integrand at order $N^{-2}$ in four times (DC.6). For $E_0=\frac12\int v\chi^2$ the first variation in direction $a$ is $-\int\chi^2 w(T a)/g_0$ by the variation of the unit tangent. The derivative of this in direction $\theta$ gives $+\int\chi^2 w(T a)/g_0$ since the gradient scales and the frame is unchanged. Their sum vanishes by (DC.8), or in the annular case by integration of
$$
                    -b(\theta)\xi(\theta)^2 (T a)\,d\theta\,dl
$$
over the closed curves. Thus the scalar charge begins at order $N^{-3}$. This cancellation for every $a$ is stronger than testing only functions of $\theta$. Denote the coefficient at that order by $q_3$.

To identify its pairing when $a=A(\theta)$, the first term in (HW.7) gives at order $N^{-3}$ the integral of $\chi^2 A'(T\psi)^2/g_0$. The second gives the integral of $-2\chi^2 A'w(T\psi)/g_0$: the Hessian on two directions parallel to $\nabla\theta$ stays zero at $\phi=\theta$, and at $\Phi_N$ each direction has perpendicular component $-(T\psi)/N$ times its scalar derivative in $\theta$. Explicitly for a gradient phase with length $g$, Hessian directions $v_1,v_2$ denoting variations of that phase, the cross entries multiplying $(e_1v_1)(e_2v_2)+(e_2v_1)(e_1v_2)$ in $D^2 E_0$ are $\chi^2 w/g^2$, and the parallel-parallel entry is zero by homogeneity. The fourth-variation term of $E_{-1}$ vanishes since it is affine under these parallel variations. From (HW.2), with $y=\chi/g_0$, the remaining term $D^2 E_1[\theta,a]$ is
$$
       \int A'(\theta)d\theta\int_{\{\theta\}}
         \big(|\partial_l y|^2+(w^2-\kappa_c^2/4-1)y^2\big)\,dl .
$$
Indeed replacing the central phase by $B_0(\theta)$ with $B_0'>0$ leaves its levels and frame unchanged and multiplies the integrand in the $\theta$ integral for $E_1$ by $1/B_0'$; take the two derivatives at identity. Combining and using $dS=d\theta\,dl/g_0$ gives
$$
  4\int_I a q_3
     =\int A'(\theta)d\theta\int_{\{\theta\}}\!
       \left(|\partial_l y|^2+
               ((T\psi-w)^2-\kappa_c^2/4-1)y^2\right)\,dl .       \tag{DC.9}
$$
The mixed curvature has been canceled on the arc, with a controlled winding error on a loop. On a closed level of length $L$ choose $m$ nearest to $\int w\,dl/(2\pi)$ on that level. Then $|b|\le\pi/L$. The unit tangent of a closed space curve has mean zero in arclength, so by periodic Fourier expansion $\int\kappa_c^2\,dl\ge 4\pi^2/L$. For $y$ constant along the level this leaves a strictly negative bracket for nonzero $y$, due to the last unit term. The same $m$ works with a strict negative integral on nearby levels by continuity. On arcs (DC.1) supplies the analogous sign for $y$ supported in the arc. Consequently if $A'>0$ on a subinterval, support the cutoff there to achieve strict negativity in (DC.9).

## DC5. Density of the cone of distributed second-order responses

Consider in $\mathcal Y$ the sum of the entire linear range (DC.4) with the finite nonnegative combinations of vectors
$$
           \mathcal T\big((JP/p^2)\,q_k\big),\qquad k=1,3          \tag{DC.10}
$$
for the respective types. Its closure is the entire Hilbert space. We give the separation proof, including the issue of merely $L^2$ pressure tests on the **whole** open face.

Suppose $(M,\ell)$ pairs nonnegatively with this cone, using the Frobenius pairing with a real symmetric $M$ and the real Hilbert pairing on pairs. It annihilates the linear range. The matrix directions imply $\int_\Sigma B_i\ell_j=0$ for every $i,j$. Let $Y_j$ denote the transposed Dirichlet solution with trace $\ell_j$ on $\Sigma$, zero on $I$, orthogonal to the modes. More precisely, with $R$ the zero-boundary reduced inverse on volume sources, defined to be zero on the eigenspace, define by Riesz
$$
                 (Y_j,f)=-\int_\Sigma \ell_j\,\partial_\nu R f .
$$
It belongs to $L^2(Q)$ by DC2. Consequently for every $\psi\in H^2\cap H^1_0(Q)$
$$
                  (Y_j,(-\Delta-1)\psi)
                         =-\int_\Sigma \ell_j\,\partial_\nu\psi  \tag{DC.11}
$$
since removal of the modal projection does not change the pairing. These solutions are homogeneous in the interior and smooth up to the control patch, with zero trace there. Indeed approximate $\ell_j$ in $L^2$ by smooth compactly supported data orthogonal to $B_i$, maintaining the constraints with two fixed tests. The two $B_i$ are independent on every open piece by Cauchy uniqueness. Solve with smooth lifted data and the reduced inverse, giving exactly (DC.11). The solutions converge in volume by the transposed estimate and in any fixed smooth order on smaller buried patches by local homogeneous estimates. In particular Green's identity, first for these smooth data and then by this convergence, gives
$$
             \int_\Sigma\ell\cdot\partial_\nu w(f)
                            =\int_I f\cdot\partial_\nu Y .
$$
In fact $\int Y_j(-\Delta-1)w_j=0$ by volume orthogonality and the only boundary terms are the two displayed pairings with opposite signs.

The dual pair therefore acts on $\mathcal T(f)$ by pairing $f$ with
$$
                        Q_*=P M+\partial_\nu Y
$$
on the patch. It vanishes on $-hP$, so $Q_*=a JP$ there for a real smooth $a$. By (DC.7) we must have $(v\theta)(v a)\ge0$ for every unit tangent $v$ on this patch: choose a phase whose gradient is perpendicular to $v$ at the point and use a localized $\chi$. Thus $da$ is a nonnegative multiple of $d\theta$, by allowing the component tangent to the level to vary with transverse component fixed. The connected levels imply $a=A(\theta)$ with $A'\ge0$. Equation (DC.9) excludes strict positivity anywhere by the choice of the patch. It follows $a$ is constant. This means that $Y+u M$ agrees in Cauchy data with $a Ju$ on an open patch, where $Ju$ means the quarter turn of the two entries. By zero extension and continuation these two solutions agree throughout $Q$. Orthogonality to the modes gives $Y=0$, then (DC.11) gives $\ell=0$ by arbitrary normal tests supported in the open face. Also $M$ is symmetric whereas a quarter turn is skew, so $M=0$ by independence. This proves the cone assertion by real separation.

## DC6. Physical realization of the cone

Here we keep the entire response in the strong $L^2$ norm. Fix a finite sum from the cone. It can also range over the convex hull of finitely many such sums. Write its linear part as $\mathcal T(-h_0 P)+(0,B D_0)$ and its other terms with nonnegative coefficients $\lambda_i$, types $k_i=1$ or $3$, and carriers from DC4. The choice can be made continuously in the convex weights by just taking the union of lists and combining the linear parts. Take
$$
           H_N=\sum_i \sqrt{\lambda_i}\,N_i^{k_i/2} h_{N_i}^{(i)},
                 \qquad N_i=c_i N .
$$
Choose distinct positive integers $c_i$ successively so large that the phases $c_i\phi_i\pm c_j\phi_j$ have gradient bounded away from zero on overlapping supports, by the individual lower and upper bounds. Thus the off-diagonal products in (DC.5) are all negligible after $\mathcal T$: expand the normal derivatives to sufficiently high order and use the transfer estimate of DC4 for the resulting nonstationary amplitudes, including remainders controlled in $C^2$. The same argument applies to twice-frequency terms. It follows that
$$
  \mathcal T(G(H_N))=
    \mathcal T(k_N P)+
       \sum_i\lambda_i\,\mathcal T((JP/p^2)q_{k_i}^{(i)})+O(1/N). \tag{DC.12}
$$
Here $k_N$ is the scalar projection coefficient of the retained nonoscillatory part on $P$. Retain through order zero after the powers $N_i^{k_i}$ are included. By DC4 no higher transverse terms survive. This is a finite polynomial expression in powers of $N$ with smooth compactly supported coefficients. The errors in (DC.12) and the arbitrary inverse-power smallness of $\mathcal T(-H_N P)$ are uniform on the convex hull. The first frame derivatives have volume norms bounded by a fixed polynomial in $N$, by the lifting estimate. Consequently $\mathcal R(H_N)$ in (DC.5) is negligible to arbitrary order.

Use the actual parameters
$$
   h=\sqrt\delta H_N+\delta(h_0+k_N),
                \qquad D=\delta\big(D_0-D_2(H_N)\big).
$$
Thus (DC.4) removes exactly the parallel part in (DC.12), and the frame part of (DC.5) is canceled. In the expansion of $\mathcal F(h,D)-\mathcal F(0,0)$ all higher remainders and mixed terms not yet counted are bounded by $C\delta^{3/2} (1+N)^C$ for parameters inside the fixed chart, by the analytic Taylor estimates of DC3. All parameter norms of each fixed order are bounded by $C_r\sqrt\delta (1+N)^{C_r}$, since the list is fixed.

Choose integers $N=N(\delta)$ tending to infinity with $\log N=o(|\log\delta|)$ and $\|\mathcal T(-H_N P)\|=o(\sqrt\delta)$ uniformly in the weights. For example for each integer $m\ge2$ the latter norm is $\le C_m N^{-2m}$, so using $N=\lceil\delta^{-1/m}\rceil$ makes it at most $\delta$ for sufficiently small $\delta$ depending on $m$. Pass successively through $m=2,3,\ldots$ at strictly decreasing positive thresholds tending to zero. Thus the output increment divided by $\delta$ converges in norm, with error tending to zero uniformly, to the prescribed sum in the sense of approximation by that sum for each choice of weights. Every fixed motion norm is $O_r(\delta^{1/2-\sigma})$ for the same choice, with a single sufficiently small chart threshold and order-dependent constants. For each fixed $\delta$ all the parameter choices are continuous in the weights, including at zero weights.

For the exact projection addendum, let $L$ be the given finite-dimensional observation space and take a small nondegenerate simplex about $\Pi Z_0$ in $L$. Use targets $(0,Z_i)$ in $\mathcal Y$ with $Z_i=Z_0-\Pi Z_0+$ the respective vertex. Take the size sufficiently small compared with $\epsilon$. Approximate the targets by cone sums within $\eta$ by DC5, where $\eta>0$ can be arbitrarily small for this fixed simplex. Apply the preceding construction to their convex hull. Its matrix component is $O(\eta\delta)+o(\delta)$, so DC3 restores it **exactly** with a change in the pressure of at most $C\eta\delta+o(\delta)$ by the fixed restoring map. The constant here is local to the base derivative and restoring speeds, independent of how the cone sums were chosen. The restoration depends continuously on the weights. At sufficiently small $\delta$ the projected increment divided by $\delta$ therefore differs from the point of the simplex with those weights by at most $(1+C)\eta+o(1)$. Taking this less than the inradius about $\Pi Z_0$, the image contains $\Pi Z_0$. Indeed on a closed ball about that point in the simplex the map sending $x$ to $\Pi Z_0+x-$ the projected output is a self-map and has a fixed point by Brouwer. The resulting full error is below $\epsilon$ after division by $\delta$. When $L=0$ use the single center and just restore the matrix. This proves (DC.2) with all levels of the Dirichlet operator accounted for. For a different initial basis postmultiply by its fixed invertible matrix; the proof works with the transformed observations, or one applies the simplex argument after postmultiplication in the full pressure space.

## DC7. The full physical objective and the missing uniformity

The least-squares matrix for $\Psi$ is unique since the two conormals are independent. It is invertible under the stated projection test. Use the corresponding initial basis, so its pressure is $B_*$ and $\|B_*-g\|=\sqrt\Psi$. Apply (DC.2) with $Z_0=g-B_*$ and error allowance $\sqrt\Psi/4$. The residual norm using this updated basis is at most $(1-3\delta/4)\sqrt\Psi$; reoptimizing cannot increase it. Squaring gives the claimed decrease for small $\delta$. The chosen regularity, level test and invertibility persist under sufficiently small motions in fixed finite orders by strictness and smooth dependence on the patch. For a closed regular level use a small tubular annulus and the implicit function theorem for the nearby loop. Thus the argument applies again when the new residual is nonzero. Neither full pressure fit nor the spectrum uses a second incident wave.

Zero of $\Psi$ gives two real Dirichlet modes with the exact same-direction real conormals of the actual exterior total $Z$. Glue their complex combination on $Q$ to $Z$ on $E$. Both value traces are zero; Green's formula on the open interface has no residual by the same-direction conormals. The result is locally finite energy up to the complete wall by trace gluing on the Lipschitz pieces, with zero physical trace there. Interior tests avoid the boundary seam. The scattered part remains outgoing and the incident coefficient remains one, giving $U_A$ by uniqueness. Reflection preserves the prescribed incidence and $Z$ is even by the symmetric exterior, so the two full complex far fields agree. Conversely at equal far fields Rellich and continuation in $E$ identify both actual totals there with $Z$ by the two zero faces and uniqueness. Restriction on the room then supplies the two modes and $\Psi=0$. For any fixed impedance of the model the imaginary part estimate after subtracting the chosen modes also gives $\sqrt\Phi\le C\sqrt\Psi$, without any monotonicity assertion about $\Phi$ along these pressure steps.

The estimate is infinitesimal in the target size on the **same** resonant member. It controls the full complement of the prescribed finite observations to arbitrary relative precision for that target. It does not promise a uniform threshold on the unit sphere of this infinite-dimensional space. In particular the cone approximation constants can grow without bound with changing targets. It has not been shown that consecutive choices pay enough total decrease to reach zero with a smooth limiting wall.


Use AGENTS.md to verify the above proof for the statement.