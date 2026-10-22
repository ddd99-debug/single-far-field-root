# Complete stored local proofs

This document reproduces the complete proofs of the six local statements; it is not a proof of general CB or SC. Each body is the exact stored string from the frozen mathematics packet. The packet preserves per-fact content.json, standalone exact proof files and source inputs; integrity records preserve original submissions, storage normalization and full verifier traces. Earlier drafting labels inside accepted strings are historical bytes. Both independent reconstructions are complete at the scoped level, with the first fact's detector-sequence reading note and the disclosed administrative-state-exposure qualification recorded in reviews/RESOLUTION.md and STATE_DELTA.json.


---

## Fact 4438cebb4584682f — complete proof

We use the following standard form of the joint spectral theorem for bounded commuting selfadjoint operators: if T_1,T_2,T_3 are commuting bounded selfadjoint operators on a complex Hilbert space, there is a projection-valued Borel measure E on their joint spectrum in R^3 with T_j=integral omega_j dE, and h(T)=integral h(omega)dE for polynomials h. A polynomial relation among the T_j holds on the support of E. We also use the Radon--Nikodym theorem for finite measures and the uniform density of sphere polynomials in C(S^2). These foundational functional-analysis results are the only representation results used below. No a priori distribution or measure representation for L is used.

1. A bounded multiplication representation on the vanishing ideal.

On I_d define <R,S>=L(conjugate(R)S), with the first slot conjugate linear. Hermitian symmetry follows from the assumption on L. Nonnegativity on the diagonal implies the Cauchy--Schwarz inequality, by applying nonnegativity to R+zS for z in C. Quotient by the null space and complete to a Hilbert space H. For each coordinate omega_j and R in I_d,
  0 <= L(omega_j^2 |R|^2) <= L(|R|^2).
Indeed omega_j R belongs to I_d, and
  |R|^2-omega_j^2|R|^2=sum_{l!=j}|omega_l R|^2
as functions on S^2. Thus multiplication by omega_j preserves the null space and defines a contraction T_j on H. On the dense quotient of I_d,
  <R,T_j S>=<T_j R,S>.
Its bounded extension is selfadjoint. The three operators commute and satisfy sum_j T_j^2=I_H. Their joint spectral measure E is therefore supported on S^2.

Set u_j(omega)=omega_j-d_j and xi_j=[u_j] in H. Define finite matrix-valued measures
  tau_ij(B)=<xi_i,E(B)xi_j>
for Borel B in S^2. For every polynomial h,
  integral h d tau_ij=L(u_i u_j h).                         (1)
The right side is symmetric in i,j and is real when h is real. Polynomial density and uniqueness for finite measures imply that each tau_ij is real and tau_ij=tau_ji. For every complex vector z, the measure sum_ij conjugate(z_i)z_j tau_ij is positive, since its value on B is the squared norm of E(B)sum_j z_j xi_j. Let eta=sum_j tau_jj, a finite positive measure.

2. The matrix measure has rank one away from d.

The polynomial identities u_l u_i=u_i u_l give
  (T_l-d_l)xi_i=(T_i-d_i)xi_l.
After pairing against E(B)xi_j and using the spectral theorem, this says
  u_l tau_ij=u_i tau_lj                                   (2)
as measures. Every tau_ij is absolutely continuous with respect to eta: for an eta-null B, all E(B)xi_j are zero, so every tau_ij(B) is zero. Write tau_ij=M_ij eta. The matrix M is real symmetric positive semidefinite with trace 1 at eta-almost every point. The finitely many identities (2) hold pointwise outside a common eta-null set.

For omega!=d, write u=omega-d and g=|u|^2>0. Choose an index s with u_s!=0. Equation (2) gives M_ij=(u_i/u_s)M_sj. Symmetry then gives M_sj=(u_j/u_s)M_ss. Consequently M=alpha u u^T, and trace M=1 gives alpha=1/g. It follows that, off d,
  tau_ij=u_i u_j nu,   where dnu=(1/g)deta.                (3)
This defines a positive Borel measure, finite on each set a positive distance from d, and
  integral g dnu=eta(S^2\{d})<infinity.                   (4)

Let Q_ij=tau_ij({d}). This is a real symmetric positive semidefinite matrix. The identity
  sum_j (omega_j+d_j)u_j=|omega|^2-|d|^2=0
gives sum_j(T_j+d_j)xi_j=0 in H. Apply E({d}); this gives sum_j d_j E({d})xi_j=0. Pairing with E({d})xi_i proves Qd=0. Combining (3) and this definition,
  tau_ij=u_i u_j nu+Q_ij delta_d.                         (5)

3. Reconstruction of the functional.

Let F be an ambient polynomial representing f in A. Taylor's formula with integral remainder is an exact polynomial identity
 F(d+u)=F(d)+sum_j partial_j F(d)u_j+sum_ij u_i u_j H_ij(u),
where
 H_ij(u)=integral_0^1(1-s)partial_i partial_j F(d+su)ds
is a polynomial and H_ij(0)=(1/2)partial_i partial_j F(d).
Put a_j=L(u_j), a real vector. Apply L and then (1),(5):
 L(f)=a.grad F(d)+(1/2)Q:D^2 F(d)
  +integral [F(omega)-F(d)-grad F(d).u] dnu.              (6)
The last integral is absolutely convergent: its integrand is bounded by a constant depending on F times g on the compact sphere, and (4) applies.

Apply (6) to F(x)=|x|^2-1, whose restriction to S^2 is zero. This yields
  2d.a+tr Q+integral g dnu=0.                            (7)
Let b=Pi a and r=d.grad F(d). The intrinsic gradient equals Pi grad F(d). On tangent vectors the intrinsic Hessian is the restriction of D^2F(d)-r I_3. Since Qd=0,
  Q:D^2F(d)=Q:Hess_S f(d)+r tr Q.
Also d.u=-g/2 on S^2. Substitution in (6) shows that all terms proportional to r have coefficient
  d.a+(1/2)tr Q+(1/2)integral g dnu,
which is zero by (7). The remaining terms are exactly the representation in the statement, written solely using f on the sphere.

For f in C^2(S^2), the compensated difference
 f(omega)-f(d)-grad_S f(d).(omega-d)
is bounded in absolute value by C_0 ||f||_{C^2} g, with a universal C_0. Near d this follows by a geodesic Taylor expansion; the tangent part of omega-d differs from the geodesic initial tangent displacement by O(dist(omega,d)^3). Away from d, g is bounded below and the estimate follows from the C^1 bound. Thus the same formula defines a C^2-bounded extension.

4. Uniqueness and converse.

For a triple in the representation, apply the formula to u_i u_j h, for a polynomial h. This function has value and gradient zero at d. Its tangent Hessian there equals the symmetrized tensor of Pi e_i and Pi e_j times h(d), so the result is
  L(u_i u_j h)=Q_ij h(d)+integral u_i u_j h dnu.           (8)
Each measure on the right is finite, by |u_i u_j|<=g and the weighted integrability of nu. Polynomial density determines these measures uniquely from L. Summing i=j recovers g nu off d and tr Q at d, and the individual atoms recover every Q_ij. Division by g>0 off d recovers nu. Finally b=Pi(L(u_1),L(u_2),L(u_3)), as follows either from (6)--(7) or by testing the intrinsic formula on the coordinate functions. This proves uniqueness.

Conversely let b,Q,nu satisfy the stated hypotheses. The formula is linear, Hermitian, vanishes on 1, and is well defined on sphere functions by absolute convergence. If R(d)=0, then |R|^2 has zero value and gradient at d, and
  (1/2)Q:Hess_S |R|^2(d)
     =sum_ij Q_ij conjugate((grad_S R)_i)(grad_S R)_j>=0.
Its jump integral is integral |R|^2 dnu>=0. This proves conditional positivity. No continuity in the uniform norm is needed.

5. The exact detector and its boundedness criterion.

Write t=(1+d.omega)/2. At d, t=1, grad_S t=0 and Hess_S t=-(1/2)Pi. Hence for N>=0,
 grad_S P_N(d)=0,  Hess_S P_N(d)=-(N/2)Pi.
The formula for L(P_N) follows. The integral is finite for fixed N because
  0<=1-t^N<=N(1-t)=Ng/4.
Both terms of -L(P_N) are nonnegative and nondecreasing in N. If tr Q>0, the first grows linearly. A positive semidefinite Q with trace zero is zero. On S^2\{d}, 0<=t<1, so monotone convergence gives
  limit_N integral(1-t^N)dnu=nu(S^2\{d}),
allowing infinity. This proves the stated boundedness criterion and finite limit, and also shows that b is not detected.

For completeness, the increments b_n=-L(P_{n+1})+L(P_n) have the Hausdorff moment representation
 b_n=(tr Q/4)+integral t^n(1-t)dnu.
Thus their representing finite positive measure on [0,1] is
 (tr Q/4)delta_1+t_*((1-t)nu).
In particular (-1)^r Delta^r b_n>=0 for all integers n,r>=0. This is the classical completely-alternating-sequence structure, here obtained directly from the full representation rather than assumed.

6. Uniform norm boundedness is stronger than bounded detectors.

Suppose |L(f)|<=C||f||_infinity for all sphere polynomials. Since ||P_N||_infinity=1, step 5 gives Q=0 and finite nu. The representation then becomes
 L(f)=integral [f-f(d)]dnu+beta.grad_S f(d),              (9)
where beta=b-integral Pi(omega-d)dnu. The measure term is bounded by 2 nu(S^2\{d})||f||_infinity.

If beta!=0, put e=beta/|beta|, a real unit tangent vector, and let T_n be the nth Chebyshev polynomial, defined by T_n(cos theta)=cos(n theta). For every odd n let f_n(omega)=T_n(e.omega). It has uniform norm at most one and
 grad_S f_n(d)=T_n'(0)e,
with |T_n'(0)|=n. Hence the drift term in (9) has absolute value n|beta|, whereas the integral term has absolute value at most 2nu(S^2\{d}). This contradicts the uniform bound as odd n tends to infinity. Therefore beta=0.

Conversely Q=0, finite nu, and beta=0 give the signed measure asserted in the statement. Its positive part is nu off d and its negative part is nu(S^2\{d})delta_d; the two are mutually singular. Polynomial density gives uniqueness of this representing signed measure. If L is nonzero then nu is nonzero, so its mass is positive and the atom at d is strictly negative.

7. The explicit undetected drift.

For the stated L_beta use Q=0, nu=sigma restricted off d, and b=beta, because integral Pi(omega-d)dsigma=0. This proves its algebraic properties. If a sphere polynomial R is nonzero and R(d)=0, continuity makes |R|^2 positive on a nonempty sphere open set, and therefore integral |R|^2 dsigma>0. The drift gives zero on |R|^2.

Rotational coordinates about d give dsigma=2pi d(d.omega), or 4pi dt for functions of t. Therefore
 integral P_N dsigma=4pi integral_0^1 t^Ndt=4pi/(N+1).
The drift vanishes on P_N, which gives L_beta(P_N)=-4pi N/(N+1). Formula (9) and the Chebyshev test show that L_beta has no uniform norm bound, hence no finite signed measure representation. This verifies the logical limitation using an abstract polynomial functional only; it constructs no Helmholtz shell or scattering pair.

---

## Fact b94bf5a4f5a56f58 — complete proof

1. Finite dimensionality, smoothness and connectedness.

The shell Omega is a bounded smooth domain with two separated whole boundary components. It is connected: an arbitrary point in Omega can be joined to infinity by a path in the connected exterior of D_-. Until its first exit from D_+, the path lies in Omega. Its terminal segment reaches the connected inner collar of Gamma_+, which is disjoint from closure(D_-) by strict compact nesting. Thus all components of Omega meet the same connected collar.

For v in E, integration by parts gives ||grad v||_2^2=k^2||v||_2^2. If E were infinite dimensional, an L^2-orthonormal sequence in it would be bounded in H_0^1(Omega), contrary to compactness of the embedding into L^2. Thus E is finite dimensional. Dirichlet elliptic regularity on the smooth shell gives v in C^infinity(closure(Omega)). None of this restricts its dimension or discards an eigenfunction.

2. The whole-interior layer map is injective.

Write q=partial_{nu_+}v and H=S_+q for the outgoing single layer in all of R^3. It satisfies (Delta+k^2)H=-q delta_{Gamma_+}, is H^1 locally and continuous across Gamma_+, and is outgoing in the complete exterior of D_+. These are the usual single-layer properties for a smooth closed surface and smooth density; they also follow by distributional convolution with Phi_k, whose Helmholtz source is -delta.

If Av=0 throughout D_+, the interior trace of H is zero. Continuity gives zero exterior trace; exterior Dirichlet uniqueness makes H=0 in the connected exterior. Hence H is zero almost everywhere globally and its distributional equation gives q=0. The shell field v thus has both zero value and zero normal derivative on Gamma_+. Extension by zero across this wall is a weak Helmholtz solution, because both interface terms in Green's formula vanish. Interior elliptic regularity and unique continuation imply v=0 near the wall and then on connected Omega. Therefore A is injective.

3. Covariance retains phase.

The stated symmetries preserve Omega and its Dirichlet boundary condition, and commute with the Laplacian. Thus T_R preserves E. The material-outward normal is carried to R nu_+ by x->a+R(x-a), and surface measure is unchanged, also for orientation-reversing R. Since |Rx-Ry|=|x-y|, a change of variables in the entire outer-wall layer integral gives
  A T_R v=T_R A v.                                      (1)
This uses the full phase of the integral, not its modulus.

For e in S^2 put h_e(x)=exp(ik e.(x-a)). One has
  T_R h_e=h_{Re},  p=exp(ik d.a)h_d.                    (2)
The scalar in (2) is known and has modulus one. It is not a change to the prescribed physical illumination: it only normalizes the mathematical cyclic vectors below.

Assume Av=p and set v_0=exp(-ik d.a)v. Then Av_0=h_d. For any e in O_d choose R with Rd=e and set w_e=T_R v_0. Equations (1)--(2) imply Aw_e=h_e. If another R gives the same e, both resulting fields have the same A image and are equal by injectivity. Hence w_e is well defined. Moreover T_R w_e=w_{Re} for every R in G.

4. Independence of every finite collection of source directions.

Let e_1,...,e_M be distinct unit vectors and suppose sum_j z_j h_{e_j}=0 on the nonempty open set D_+. Choose x_0 in D_+ and a vector b in R^3 for which the M numbers e_j.b are distinct. Such a b exists because the excluded set is the finite union of proper planes {(e_i-e_j).b=0}. For t in a sufficiently small real interval, x_0+tb lies in D_+. Differentiating the asserted identity there at t=0 to orders n=0,...,M-1 gives
 sum_j z_j exp(ik e_j.(x_0-a))(ik e_j.b)^n=0.
The coefficient matrix is a Vandermonde matrix with distinct nodes ik e_j.b, so all z_j are zero.

If sum_j z_j w_{e_j}=0, applying A and this independence result gives all z_j=0. Thus epsilon_e->w_e defines an injective linear map from the finite-support permutation module into E, and it intertwines G by step 3. Choosing dim E+1 different directions rules out an infinite orbit. A finite orbit gives the dimension bound.

For a finite G, O_d is identified with G/H by RH->Rd. Finite complex group representations are completely reducible, and the multiplicity of an irreducible V in the permutation representation C[G/H] is dim V^H. To recall the finite-dimensional algebra behind the latter equality: an equivariant map from C[G/H] to V is determined by the image of epsilon_H, which must be H-fixed, and each H-fixed vector defines such a map by epsilon_{RH}->R v. Its dimension is therefore dim V^H; complete reducibility identifies this dimension with the irreducible multiplicity. An injection into E forces at least these multiplicities in E.

5. Equal single-plane far fields imply the source condition.

Let U_±=p+s_± denote the actual exterior solutions for the fixed prescribed source. If F_-=F_+, Rellich's lemma and unique continuation give U_-=U_+ in G_+. The shell restriction w=U_-|Omega belongs to E and satisfies partial_{nu_+}w=q_+[p], the complete outer obstacle normal derivative.

For clarity, the whole-interior layer representation has the sign used in A. Extend U_+ by zero in its material and call the extension W_+. The zero Dirichlet trace and material-outward orientation give
  (Delta+k^2)W_+=q_+[p] delta_{Gamma_+}.
Thus W_+-p and -S_+q_+[p] have the same distributional source and are outgoing at infinity. Their difference is an entire outgoing homogeneous Helmholtz field and is zero. This last uniqueness follows by Green's identity on a ball (zero imaginary flux), its outgoing far-field expansion (nonnegative far-field norm), Rellich's lemma and unique continuation. Hence
  W_+-p=-S_+q_+[p].
Inside D_+, W_+=0, so S_+q_+[p]=p throughout D_+. It follows that Aw=p. Steps 3--4 therefore apply to any proposed equal-far-field pair.

The classical exterior uniqueness, Rellich lemma, unique continuation and smooth-layer mapping used here have their usual real k>0, smooth bounded complete-boundary hypotheses. No inverse theorem or symmetry-based uniqueness result is being imported as a black box.

6. The two explicit consequences and the separating functional.

For rotations about the line {a+t e:t in R}, write d=(d.e)e+d_perp. If d is not parallel to e then d_perp!=0 and its rotations give infinitely many distinct directions. Step 4 contradicts finite-dimensionality of E. This proves (i) at every fixed k>0.

For inversion R=-I, the orbit is {d,-d}. The two independent vectors w_d,w_{-d} obey T_{-I}w_d=w_{-d}. Their sum and difference are nonzero even and odd eigenfunctions, respectively. This proves (ii) without imposing simplicity on either parity sector.

Finally, if C annihilates E, (1) gives CAv=ACv=0 for every v in E. If Cp is nonzero somewhere in D_+, choose x_0 there and set lambda(f)=(Cf)(x_0). Then lambda(Av)=0 for all v in E and lambda(p)!=0, proving the separation claim. This is a test of the complete interior source; no far-field intensity has replaced it.

The method is a source-covariant adaptation of the classical finite-multiplicity/Schiffer mechanism. No worldwide novelty is claimed. Its exact first missing hypothesis for general nesting is the existence of nontrivial common symmetries with a sufficiently rich orbit or a deficient shell symmetry sector. Such symmetries cannot be inferred from CB. For trivial G, the criterion reduces to dim E>=1 and leaves the original source-nonmembership problem open.

---

## Fact e134fee5ad2d6fa8 — complete proof

# Orthogonal exposed-loop transport: candidate v2

Author: max2. Execution backend: PHAROS. Status: AUTHOR_PROOF_ATTEMPT,
NOT_SUBMITTED, NOT_FORMALIZED. This is not a fact and cannot yet be cited as a
predecessor. Current TASK assigns the only initial submission turn to max.

## Exact scope and proposed result

Fix \(k>0\) and \(d\in\mathbb S^2\), and put \(p(x)=e^{ikd\cdot x}\).
For \(j=1,2\), let \(D_j\subset\mathbb R^3\) be nonempty bounded open obstacles
with one-sided embedded \(C^\infty\) boundaries \(\Gamma_j\), and connected
complete exteriors \(G_j=\mathbb R^3\setminus\overline{D_j}\). Let
\(U_j=p+s_j\) be their sound-soft total fields, with \(s_j\) outgoing, and
suppose their complete complex far fields agree. All original walls and all
true-fluid components are retained. Write \(E\) for the unbounded component of
\(G_1\cap G_2\), and let \(\nu_j\) point from material into its own fluid.

Assume \(\Gamma_1\cap\Gamma_2\cap\partial E\) contains a smooth embedded
closed curve \(C\) along which \(\nu_1\cdot\nu_2=0\). Parametrize it by
arclength \(s\in\mathbb R/L\mathbb Z\), choosing
\(t=\gamma'=\nu_1\times\nu_2\). Set
\[
 \kappa_j=t'\cdot\nu_j,\qquad \tau=\nu_1'\cdot\nu_2,
 \qquad X(s,x,y)=\gamma(s)+x\nu_1(s)+y\nu_2(s).
\]
The compact tubular chart exists for sufficiently small \(x,y\). In this
particular chart the two original walls have unique graph descriptions
\[
 x=f(s,y)=\tfrac12\alpha_1(s)y^2+\tfrac16\beta_1(s)y^3+O(y^4),
 \qquad
 y=g(s,x)=\tfrac12\alpha_2(s)x^2+\tfrac16\beta_2(s)x^3+O(x^4).
\tag{1}
\]
Thus \(\beta_1=\partial_y^3 f(s,0)\) and
\(\beta_2=\partial_x^3 g(s,0)\), not unspecified curvature conventions.

**Proposed proposition.** If \(\tau\) is nowhere zero on \(C\), then
\[
 \boxed{\int_0^L\frac{\beta_1(s)-\beta_2(s)}{\tau(s)}\,ds=0.}
\tag{2}
\]
More precisely, the common one-sided normal Taylor jet has a least nonzero
degree \(m\), which is even and at least two. Its term of that degree is
\[
 P_m(s,x,y)=a(s)\operatorname{Im}(x+iy)^m,
\]
where \(a\) is nowhere zero and satisfies the exact real-coefficient transport
equation
\[
 \boxed{2\tau a'+\tau'a=\frac{m+1}{3}(\beta_1-\beta_2)a.}
\tag{3}
\]
In particular its complex phase is constant along the loop. There is a single
constant phase rotation of \(U_j\) for which the real and imaginary parts
have two different constant even transverse orders \(m<n\) along \(C\).
Each leading coefficient satisfies (3), with its own order in place of \(m\).

Two further necessary conditions do not require nowhere-zero twist:

1. At any simple zero \(s_0\) of \(\tau\),
   \[
    \boxed{\frac{\beta_1(s_0)-\beta_2(s_0)}{3\tau'(s_0)}
        \in\mathbb Q_{\mathrm{odd},+},}
    \qquad
    \mathbb Q_{\mathrm{odd},+}
       =\{a/b:a,b\text{ are positive odd integers}\}.
    \tag{13}
   \]
   More exactly, there is an even \(m\ge2\) and an integer \(\ell\ge0\)
   for which this ratio is \((2\ell+1)/(m+1)\).
2. On any open arc on which \(\tau\) is identically zero, one must have
   \(\beta_1=\beta_2\) throughout that arc.

These assertions are local to an exposed orthogonal arc, so they also apply
when other parts of the loop have arbitrary zeros of \(\tau\).

Consequently, original pairs possessing such a loop with the integral in (2)
nonzero cannot have equal far fields. This is an exclusion only for the stated
subclass. Orthogonality already passes the old rational-angle condition; (2)
uses third wall jets and variation of the normal frame. There is no simple
eigenvalue or nonresonance assumption. General X and the original CB/SC target
remain OPEN.

Failure of either condition (13) or condition 2 also excludes equality.

CB connected material and connected whole boundary are not used in this local
exclusion. They are part of the original class, but the proposition, if accepted,
also applies to the larger class printed above. No assertion of world novelty
is made.

## 1. Lawful jets, without a reflected physical field

Smooth Dirichlet regularity makes each \(U_j\) smooth up to its own wall.
Equal full far fields imply \(U_1=U_2\) on \(E\): outside a sphere the outgoing
difference has a spherical-harmonic expansion, each coefficient of which is
zero by its zero far field; analytic continuation propagates this equality
through connected \(E\).

At a transverse point, local defining functions for the two fluid sides give
a connected positive quadrant. Since the point is exposed, this local common
fluid quadrant meets \(E\), and therefore lies in \(E\). All interior
derivatives of the two fields agree there. Their continuous limits to \(C\)
give the same full jet. Its coefficients depend smoothly on \(s\).

One can name these jets using smooth extensions through the individual walls.
Such extensions are only devices for Taylor's formula and need not solve an
equation on the material side. The one-sided PDE and its differentiated
boundary limits give the formal equation for the common jet. The zero traces
on the two actual walls give both formal substitutions in (1). In particular,
the second wall is not being declared a zero sheet of a physical continuation
through the first material.

For each nonnegative integer \(r\), let \(P_r(s,x,y)\) be the homogeneous
degree \(r\) Taylor polynomial in \((x,y)\) of this common jet. The finite
boundary-order argument in Section 5 ensures that the sequence is not zero
for every \(r\) on the entire loop. Let \(m\) be its smallest nonzero degree
as a section over the loop. All \(P_r\), \(r<m\), are identically zero, so
all their \(s\)-derivatives also vanish. No convergent Taylor series is used.

## 2. Exact tube Laplacian and the leading two terms

The orthonormal frame satisfies
\[
 t'=\kappa_1\nu_1+\kappa_2\nu_2,\quad
 \nu_1'=-\kappa_1t+\tau\nu_2,\quad
 \nu_2'=-\kappa_2t-\tau\nu_1.
\]
Put \(h=1-\kappa_1x-\kappa_2y\), \(r^2=x^2+y^2\), and
\(A=x\partial_y-y\partial_x\). Then
\(X_s=ht+\tau(x\nu_2-y\nu_1)\), \(X_x=\nu_1\),
\(X_y=\nu_2\), and the volume density is \(h\). Directly using
\(h^{-1}\partial_i(hg^{ij}\partial_j)\) gives
\[
 \Delta=\Delta_{x,y}-\frac{\kappa_1\partial_x+\kappa_2\partial_y}{h}
       +\frac1h(\partial_s-\tau A)\frac1h(\partial_s-\tau A).
\tag{4}
\]
For example, the inverse metric has
\(g^{ss}=h^{-2}\), \(g^{sx}=\tau y h^{-2}\),
\(g^{sy}=-\tau xh^{-2}\); its normal block is the identity plus the
corresponding rank-one block. This verifies both the sign and placement of
the two factors in (4).

For \(j\geq0\), write
\(H_j=\operatorname{Im}(x+iy)^j\) and
\(C_j=\operatorname{Re}(x+iy)^j\).
The lowest equation is \(\Delta_{x,y}P_m=0\). Its two boundary values on
the coordinate axes vanish. A homogeneous harmonic polynomial is a linear
combination of \(C_m,H_m\); the value at \(y=0\) kills \(C_m\), and the
value at \(x=0\) requires \(m\) even. Degrees zero and one cannot survive.
Thus \(m\geq2\) is even and \(P_m=aH_m\), with a smooth periodic complex
coefficient \(a\) not identically zero. This conclusion holds even at zeros
of \(a\).

At normal degree \(m-1\), (4) gives
\[
 \Delta_{x,y}P_{m+1}
 =am(\kappa_1H_{m-1}+\kappa_2C_{m-1}).
\]
Since \(\Delta(r^2H_{m-1})=4mH_{m-1}\), and likewise for \(C_{m-1}\),
the two wall substitutions determine the harmonic correction uniquely:
\[
 \begin{split}
 P_{m+1}=a\big[&\tfrac14r^2(\kappa_1H_{m-1}+\kappa_2C_{m-1})\\
 &-(m\alpha_2/2+\kappa_2/4)C_{m+1}
 +(m\alpha_1/2+\kappa_1/4)H_{m+1}\big].
 \end{split}
\tag{5}
\]
To check the values, set \(\epsilon=(-1)^{m/2}\). Substitution in the first
wall requires \(P_{m+1}(0,1)=am\epsilon\alpha_1/2\); the second requires
\(P_{m+1}(1,0)=-am\alpha_2/2\). Equation (5) has exactly those values.
Because \(m+1\) is odd, these two values fix both harmonic coefficients.

## 3. The first resonant compatibility equation

The equation at degree \(m\) is
\[
 \begin{split}
 \Delta_{x,y}P_{m+2}={}&
 (\kappa_1\partial_x+\kappa_2\partial_y)P_{m+1}
 +(\kappa_1x+\kappa_2y)(\kappa_1\partial_x+\kappa_2\partial_y)P_m\\
 &-(\partial_s-\tau A)^2P_m-k^2P_m.
 \end{split}
\tag{6}
\]
Terms containing \(h-1\) in the longitudinal part have degree at least
\(m+1\), hence do not enter (6). The longitudinal contribution is
\[
 -(a''-m^2\tau^2a+k^2a)H_m
       +m(2\tau a'+\tau'a)C_m.
\tag{7}
\]
The right side of (6) is a linear combination of
\(H_m,C_m,r^2H_{m-2},r^2C_{m-2}\). Its \(C_m\) coefficient is
\[
 c_m=\frac{am(m+1)}2(\alpha_1\kappa_2-\alpha_2\kappa_1)
       +m(2\tau a'+\tau'a).
\tag{8}
\]
Here are the cancellations in (8). The \(r^2\) term in (5) contributes zero
to \(C_m\), because
\(\partial_y(r^2H_{m-1})=-C_m+mr^2C_{m-2}\) and
\(\partial_x(r^2C_{m-1})=C_m+mr^2C_{m-2}\). The harmonic terms in (5)
give the first term of (8). The two cross terms in
\((\kappa_1x+\kappa_2y)(\kappa_1\partial_x+\kappa_2\partial_y)P_m\)
cancel in \(C_m\), using
\(xC_{m-1}=(C_m+r^2C_{m-2})/2\) and
\(yH_{m-1}=(-C_m+r^2C_{m-2})/2\).

Write \(b_x=P_{m+2}(1,0)\), \(b_y=P_{m+2}(0,1)\). The degree
\(m+2\) wall substitutions give
\[
 \begin{split}
 b_x&=-am\beta_2/6-am\alpha_2[\kappa_1+(m+1)\alpha_1]/4,\\
 b_y&=am\epsilon\beta_1/6
       +am\epsilon\alpha_1[\kappa_2+(m+1)\alpha_2]/4.
 \end{split}
\tag{9}
\]
For instance, differentiation of (5) gives
\(\partial_yP_{m+1}(1,0)=am[\kappa_1+(m+1)\alpha_1]/2\) and
\(\partial_xP_{m+1}(0,1)=-am\epsilon[\kappa_2+(m+1)\alpha_2]/2\).
The second normal derivative of \(H_m\) on the relevant axis is zero,
so no quadratic graph-substitution term has been omitted at this degree.
Consequently
\[
 b_x+\epsilon b_y
 =am\left[\frac{\beta_1-\beta_2}{6}
             +\frac{\alpha_1\kappa_2-\alpha_2\kappa_1}{4}\right].
\tag{10}
\]

Set \(n=m+2\), and restrict (6) to the unit normal circle. If \(P(\theta)\)
is that restriction of \(P_{m+2}\), its angular equation is
\(P''+n^2P=F(\theta)\). Multiplication by \(\sin(n\theta)\) and integration
over \([0,\pi/2]\) yields
\[
 \int_0^{\pi/2}\sin(n\theta)F(\theta)\,d\theta
       =n(b_x+\epsilon b_y).
\]
The integrals against \(\sin(m\theta)\), \(\sin((m-2)\theta)\), and
\(\cos((m-2)\theta)\) vanish. The latter statement also holds for \(m=2\).
The one remaining integral is
\[
 \int_0^{\pi/2}\sin((m+2)\theta)\cos(m\theta)\,d\theta
       =\frac{m+2}{2(m+1)}.
\]
Thus \(b_x+\epsilon b_y=c_m/[2(m+1)]\). Comparing (8) and (10) cancels
the curvature term and gives (3). This is a necessary condition for each
actual smooth jet, not a sufficient criterion for realizing prescribed jets.

## 4. Closed-loop, torsion-zero, and phase consequences

When \(\tau\ne0\), equation (3) is an ordinary scalar equation with smooth
real coefficients. Its complete solution is
\[
 a(s)=a(0)\sqrt{\frac{|\tau(0)|}{|\tau(s)|}}
       \exp\left(\frac{m+1}{6}\int_0^s
                     \frac{\beta_1-\beta_2}{\tau}\,dt\right).
\tag{11}
\]
The choice of initial point can be made where \(a\ne0\). This formula
then proves nonvanishing everywhere, hence constant transverse order, without
assuming it in advance. Periodicity gives (2), since the exponent in (11) is
real. The positive real multiplier gives constant complex phase.

Choose a constant phase \(\vartheta\) so that
\(e^{-i\vartheta}a(s)>0\) for every \(s\). The common jets of
\(\operatorname{Im}(e^{-i\vartheta}U_j)\) vanish through degree \(m\).
This real solution cannot vanish on an open subset of its connected own
exterior: unique continuation would make it zero everywhere, whereas at
\(x=rd\) it equals \(\sin(kr-\vartheta)+O(1/r)\). The same statement holds
for every nontrivial real combination of the two components. Section 5
therefore gives a finite normal order \(n>m\). Repeating Sections 2--3 for
this real solution makes \(n\) even and its leading amplitude a real nonzero
solution of (3), with \(n\) in place of \(m\). Equation (11) again makes
that order constant on the loop. No extra physical illumination was used;
these are components of the one given field.

The original complete normal sources also record the condition. In the wall
coordinates (1), their first nonzero coefficients are
\[
 q_1(s,y)=-m(-1)^{m/2}a(s)y^{m-1}+O(y^m),\qquad
 q_2(s,x)=ma(s)x^{m-1}+O(x^m).
\tag{12}
\]
The unit normal differs from the relevant frame normal by \(O(|x|+|y|)\),
which only changes higher terms. Thus (3) is a restriction on the actual
source coefficients, including their complex phase.

The derivation of (3) itself did not divide by \(\tau\). It also applies on
any open interval of the curve: choose the least normal Taylor degree which
is not identically zero on that interval, and repeat Sections 2--3 verbatim.
This justifies the next two cases without assuming a constant order near a
zero of \(\tau\).

Suppose \(\tau(s_0)=0\) and \(\tau'(s_0)\ne0\). Choose a sufficiently small
interval around \(s_0\) with no other twist zero, and choose its least
nonzero normal degree \(m\). Write \(t=s-s_0\) and
\(\delta=\beta_1-\beta_2\). On the two punctured halves, equation (3) is
\[
 a'=\left[\frac{\lambda}{t}+c(t)\right]a,
 \qquad
 \lambda=\frac{(m+1)\delta(s_0)}{6\tau'(s_0)}-\frac12,
\tag{14}
\]
where \(c\) is smooth across zero. To see this smoothness, write
\(\tau=tb(t)\) with smooth nonzero \(b\); subtract the residue \(\lambda\)
from the smooth numerator before dividing by \(t\).
The solutions on the punctured halves are
\(a(t)=C_\pm |t|^\lambda e^{\int_0^t c(r)dr}\).
At least one \(C_\pm\) is nonzero. Smoothness at zero then requires
\(\lambda=\ell\) to be a nonnegative integer: negative exponents are
unbounded and nonintegral nonnegative exponents fail smoothness at a finite
derivative. The \(\ell\)-th derivative also forces the constants on both
sides to match with the sign of \(t^\ell\); in particular no nonzero smooth
solution can be flat on one half and nonzero on the other. Solving (14) for
\(\delta(s_0)/(3\tau'(s_0))\) gives (13).

If \(\tau\equiv0\) on an open arc and \(\delta\ne0\) at one point, shrink
to an interval on which \(\delta\ne0\). Its least nonzero coefficient
would satisfy \((m+1)\delta a=0\), which is impossible. Thus \(\delta=0\)
on that arc. Existence of a least nonzero normal degree on every interval
again follows from Section 5.

## 5. Finite boundary order needed by the application

This section reproduces the substance of R007/R033's finite-order argument,
as an internal proof obligation rather than a citation to an unverified fact.
It proves: a nonzero real Helmholtz solution, smooth to and zero on a smooth
one-sided boundary, has some nonzero finite jet at every boundary point.

First let \(v\) be harmonic in \(\Omega=\{z_n>f(z')\}\), smooth to and zero
on the graph, near the origin, with \(f(0)=Df(0)=0\),
\(\|D^2f\|\le M\). Suppose \(v\) is nonzero in every interior open set.
For a fixed interior center \(y\), radius \(s\), \(Z=z-y\), and
\(w=s^2-|Z|^2\), integrate over \(\Omega\cap B_s(y)\) and set
\[
 H_y=\int v^2w,\quad I_y=\int|\nabla v|^2w^2,\quad
 J_y=\int(Z\cdot\nabla v)^2w.
\]
Integration of \(\operatorname{div}(v\nabla v\,w^2)\) gives
\(I_y=4\int v(Z\cdot\nabla v)w\). Integration of
\(\operatorname{div}(Zv^2w)\), followed by differentiating \(H_y\), gives
\[
 H_y'=(n+2)H_y/s+I_y/(2s).
\]
The Rellich identity
\(\operatorname{div}(|\nabla v|^2Z-2(Z\cdot\nabla v)\nabla v)
=(n-2)|\nabla v|^2\), integrated with \(w^2\), gives
\[
 sI_y'=(n+2)I_y+8J_y+B_y,\qquad
 B_y=\int_{\partial\Omega\cap B_s(y)}
             (Z\cdot\nu)|\nabla v|^2w^2.
\]
Here \(\nu\) is the outward fluid normal. Its sign is essential: the
unweighted Rellich vector has normal value
\(-(Z\cdot\nu)|\nabla v|^2\) at the zero boundary. Cauchy--Schwarz gives
\(I_y^2\le16H_yJ_y\), so \(N_y=I_y/H_y\) obeys \(N_y'\ge0\) wherever
\(Z\cdot\nu\ge0\). Thus \(\log H_y\) is convex as a function of
\(\log s\) in that range. The weighted integrals justify the calculations
first for regular radii and then in integrated form by absolute continuity.

Choose \(A>M+1\), \(a=Ar^2\), \(y=ae_n\). For small \(r\), every graph
point \(z\in B_r(0)\) satisfies
\[
 (z-y)\cdot\nu
 =\frac{z'\cdot Df(z')-f(z')+a}{\sqrt{1+|Df(z')|^2}}\ge0,
\]
because \(|z'\cdot Df-f|\le M|z'|^2/2\). Hence the convexity applies for
\(s\le r-a\). Let
\(G(r)=\int_{\Omega\cap B_r(0)}v^2(r^2-|z|^2)\).
The pointwise weight comparison
\((s^2-|z-y|^2)_+\le((s+a)^2-|z|^2)_+\), and its reverse-center version,
give, with \(s_1=r/4-a\), \(s_2=r/2+a\), \(s_3=r-a\),
\[
 H_y(s_1)\le G(r/4),\quad H_y(s_2)\ge G(r/2),\quad H_y(s_3)\le G(r).
\]
Log convexity yields
\[
 \log\frac{G(r/2)}{G(r/4)}
 \le L(Ar)\log\frac{G(r)}{G(r/2)},\qquad
 L(e)=\frac{\log[(1/2+e)/(1/4-e)]}{\log[(1-e)/(1/2+e)]}
       \le1+Ce
\]
for sufficiently small \(e\ge0\). On dyadic radii \(r_j=2^{-j}r_0\),
the successive log ratios are bounded by their initial value times
\(\prod_j(1+CAr_j)<\infty\). Consequently \(G(r)\ge cr^\lambda\) for
some finite \(\lambda\) and all small \(r\). An infinite jet zero would
give \(G(r)\le C_Nr^{2N+n+2}\) for every \(N\), a contradiction.

For a real Helmholtz solution \(u(x)\), the local function
\(v(x,t)=e^{kt}u(x)\) is harmonic in four dimensions on the product of the
same graph domain with a \(t\)-interval. The graph is independent of \(t\)
and has the same Hessian bound. The argument just given applies and proves
finite order for \(u\). Interior nonvanishing follows from analytic unique
continuation. For each real projection of an actual \(U_j\), it follows
also from the nonzero oscillatory plane at infinity, as in Section 4.

Finally, if every normal Taylor section \(P_r(s,\cdot)\) were identically
zero, all its tangential derivatives would be zero too. The tube coordinate
map would then make the full jet zero at each point of \(C\), contrary to
this lemma. This pays for the initial choice of \(m\).

## 6. Transfer interpretation and limitations

An arbitrary zero Dirichlet trace is not admissible Cauchy data. A precise
local data space is the space of actual smooth one-sided Helmholtz germs
with zero wall trace, or its injective image under the full Cauchy trace on
an open wall patch. Injectivity follows by zero-Cauchy extension, elliptic
regularity, and unique continuation. Continuation from one patch to another
is only a partial map on germs which really extend through a specified
connected true-fluid domain. Existence is not provided for arbitrary data.

For a cover of the exposed loop, patch restrictions of a pre-existing
physical field satisfy every overlap and closed-loop consistency condition
by construction. That assertion alone adds no new restriction. There is no
claimed continuation through material, no bounded operator on all Sobolev
Cauchy data, and no finite-dimensional monodromy of all germs.

Equation (3) has a different status: it is derived from the next resonant
degree of the full admissible jets and supplies the independently testable
condition (2). It is valid for every possible even leading degree, not a
cutoff calculation. It is only a necessary projection of the complete
Cauchy problem. It does not make (2) sufficient, reconstruct a field from
\(a\), or determine subsequent Taylor coefficients.

Every hidden fluid component remains part of each original forward field.
No continuation into a hidden component, no finite hidden-cell geometry,
no spectrum truncation, and no positivity of a Helmholtz energy is used.
Other exposed loops and all other wall patches remain unchanged. The
constant-phase conclusion concerns a leading coefficient, not the total
field. Indeed the independent imaginary projection has a larger finite
order and cannot be discarded.

The plane wave is used only to supply the lawful same-data equality and
nontriviality of every real phase projection. Its precise direction and
unit amplitude do not create a new separation estimate in this proof. The
first OPEN arrow after this candidate is a restriction excluding the actual
complete field when the displayed geometric conditions hold, or covering
nonorthogonal loops and the remaining degenerate zeros of \(\tau\). Neither
CB topology nor (3) presently supplies that arrow.

## 7. Why the geometric conditions are not angle identities

The two graph functions in (1) are independent smooth surface data. In the
fixed tube, a small ambient diffeomorphism changing only the first obstacle
can replace \(f(s,y)\) by \(f(s,y)+\varepsilon b(s)y^3\) near the curve,
with a smooth cutoff away from it. The defining vector field in tube
coordinates points in the \(x\) direction and vanishes to third normal
order on the curve. Therefore the curve, both wall normals along it, the
orthogonal angle, \(\tau\), and the lower graph coefficients are unchanged,
whereas \(\beta_1\) changes by \(6\varepsilon b\).

This is a geometric variation of an assumed legal comparison geometry, not
a construction of a matched pair. A sufficiently small compactly supported
ambient diffeomorphism preserves the first obstacle's smoothness, material
connectivity, and connected own exterior. The second obstacle is left intact.
Transversality preserves the local crossing curve. Exposure persists after
shrinking the tube and the variation: a fixed point in the common-fluid
quadrant has a compact path to a far point, with positive clearance from the
original walls except in the chosen small starting chart; that chart still
contains the corresponding perturbed quadrant. Compactness covers the loop
by finitely many such charts. This retains the original class of comparison
geometries, but makes no assertion about equality of their data.

If \(\tau\) is nowhere zero, choose \(b=\tau\). The integral in (2) changes
by exactly \(6\varepsilon L\). Thus it is not a consequence of a fixed
rational angle, a closed loop, or unchanged normal framing alone. At a
simple zero, choosing \(b(s_0)\ne0\) varies the ratio in (13) continuously
without changing that zero or its derivative. This also separates (13) from
the old rational-angle test. This argument is conditional on a legal
geometry in the printed subclass; it is not a global nonemptiness claim
for every possible normal framing.

## Dependencies and source audit

- Verified fact predecessors: none currently available; none fabricated.
- The finite-order proof in Section 5 is supplied in full from the mechanism
  in R007/R033. Before submission, either keep it internal for review or
  replace it by a real accepted fact_id with exactly the same scope.
- Basic smooth boundary regularity, constant-coefficient interior analytic
  continuation, and the all-mode Rellich argument are used in their printed
  scopes. No exterior field is asserted analytic across a smooth wall.
- Literature mechanism read: A. Fernandez-Bertolin, K. Grochenig, P. Jaming,
  *From Heisenberg uniqueness pairs to properties of the Helmholtz and
  Laplace equations*, arXiv:1711.05520v2 (2019), Theorem 4.1 and its proof.
  Its statement excludes irrational-angle zeros for a solution on a full
  ambient neighborhood. It is not invoked as a theorem here; the present
  calculation treats the rational orthogonal case with actual one-sided
  jets. Current v2 was checked on the arXiv record. Targeted theorem search
  for this torsion equation returned no relevant hit; novelty is UNKNOWN.

No computation, verifier invocation, independent review, external contact,
or publication was performed for this draft.


# Standard PDE inputs consulted for the X candidates

Author reading: max2, 2026-10-10 UTC. This is dependency evidence, not
verifier acceptance. The actual theorems below were read, rather than
adopted from the sibling source-audit report. Mathematical calculations
of tube operators, harmonic polynomials, the boundary-frequency argument,
the interval inequality, and the Wronskian comparison are written in the
candidate proofs and are not imported results.

**CWGLS2012, outgoing uniqueness.** S. N. Chandler-Wilde, I. G. Graham,
S. Langdon, E. A. Spence, *Numerical-asymptotic boundary integral methods
in high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037. Lemma 2.5, printed p.105, gives the
uniform outgoing far-field expansion. Lemma 2.7, printed p.106, says:
for a connected Lipschitz exterior, a C^2 Helmholtz solution satisfying
Sommerfeld radiation and lim_(r->infinity) integral_(|x|=r)|u|^2=0
vanishes identically. Consulted local primary text:
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt, lines
700–845; corresponding PDF pp.17–19 (one-based).
Original: https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf.
In the X proof apply this only outside a large ball containing both
original obstacles. Equal FF4 far fields make the difference O(r^-2),
so the sphere integral tends to zero. The source far-field normalization
differs by 4pi, which does not affect vanishing. Continuation into E is
separate; no regularity or connectivity of hidden components is assumed.

**HunterPDE2, interior continuation.** John K. Hunter, *Notes on Partial
Differential Equations*, Chapter 2, Theorem 2.10 and Corollary 2.11,
printed pp.24–25, chapter PDF pp.7–8 (one-based), author-hosted version
read at https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf.
The theorem says a C^2 harmonic function on an open subset of R^n is
real analytic. The corollary says two harmonic functions on a connected
open set with equal derivatives of every order at one point are equal
throughout that set. The proofs, based on interior derivative estimates
and the open-and-closed set of equal jets, were read. The lift
v(x,t)=exp(kt)u(x) is harmonic when (Delta+k^2)u=0, so the statements
apply separately to real and imaginary parts on the connected product
of E, or an original G_j, with an open interval. No boundary analyticity
or physical extension through material follows or is used.

**HunterPDE4, boundary regularity.** Same author and notes, Chapter 4,
Theorems 4.28 and 4.31, printed pp.114 and 116, chapter PDF pp.26 and 28
(one-based), read at https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf.
The needed specialization is: on a bounded C^(r+2) domain, a weak
u in H_0^1 solving -Delta u=f with f in H^r belongs to H^(r+2),
for every integer r>=0; its estimate includes ||u||_L2. The interior
version holds on compactly contained subdomains for H^1 weak solutions.
For the original exterior field, truncate outside a large sphere and
subtract a smooth lift of its artificial outer trace. Bootstrap with
f=k^2u plus the smooth lift terms; Sobolev embedding yields all boundary
derivatives. These are regularity estimates for an existing solution,
not an invertibility assumption at k^2. The chapter's preceding
boundary argument and definitions were read; its higher-order statement
refers to a textbook for a complete general proof, which is not claimed
as separately inspected.

The source definitions use a uniformly elliptic divergence-form operator;
the candidate uses the identity matrix, hence satisfies ellipticity and
every coefficient regularity requirement. The original boundaries are
C-infinity. Real-valued statements are applied to each component.

The full CWGLS PDF/text is already archived in the shared project. The
Hunter chapter statements were personally inspected using the web PDF
reader; no successful local PDF download is asserted. Two targeted
search_arxiv_theorems regularity queries were attempted; neither supplied
these exact primary standard sources. The source locations above, not an
unrelated arXiv hit, are the grounding used in the structured metadata.
No additional paper is being inferred from a search snippet.

---

## Fact 9f9202935386ed39 — complete proof

# Planar third-angle phase obstruction: candidate v3

Author: max2. Execution backend: PHAROS. Status: AUTHOR_PROOF_ATTEMPT,
NOT_SUBMITTED, NOT_FORMALIZED. There is no accepted fact_id for this result.
The current TASK reserves submissions to a main-assigned turn; this file
does not itself request or confer a turn.

The complete statement is in planar_third_angle_statement_v3.md. All
notations below are those of that statement. This proof does not use the
unverified orthogonal-loop candidate or rational-recurrence draft as a
predecessor. Its local polynomial calculation and its phase-rank argument
are written independently here.

## 1. The actual common jets and their finite order

The external source keys CWGLS2012, HunterPDE2 and HunterPDE4 refer to
the complete standard statements and checked hypotheses in the appended
PDE source addendum. They supply outgoing uniqueness, harmonic
analyticity/continuation, and own-wall elliptic regularity, respectively.
All new compatibility and finite-order calculations are written here.

Suppose, toward contradiction, that F_1=F_2. The outgoing difference of
the two scattered fields has zero far field. In the exterior of a ball,
expand it in spherical harmonics. Its radial coefficients are multiples
of the outgoing spherical Hankel functions. Their leading outgoing
coefficients are precisely the spherical-harmonic coefficients of the far
field, so they all vanish. Thus U_1=U_2 outside that ball. Interior unique
continuation propagates equality through the connected open set E. One
way to see the latter property here is to lift a Helmholtz solution u to
the harmonic function exp(kt)u in one higher dimension; harmonic functions
are real analytic and an analytic solution vanishing on an open set
vanishes throughout a connected domain.

Local smooth Dirichlet regularity gives C-infinity regularity of U_j up
to its own smooth boundary. In its exact local form used here, a weak
H^1 solution of a uniformly elliptic smooth-coefficient equation with
smooth forcing and smooth Dirichlet trace is smooth up to the interior
of a smooth boundary patch. Flattening the patch preserves ellipticity;
tangential difference quotients with localized zero-trace tests give
successive tangential Sobolev derivatives, and the equation, whose pure
normal coefficient is nonzero, solves for successive second normal
derivatives. Applying these estimates on successively smaller charts
and using Sobolev embedding gives every continuous derivative. For the
Helmholtz equation the forcing can be written as -k^2 U_j, so the same
estimates bootstrap its Sobolev order. Only own-wall regularity is used.
At a transverse point of C, two local
defining functions straighten the two walls simultaneously. The local
common-fluid quadrant is connected. Exposure means it meets E, hence the
entire sufficiently small common-fluid quadrant is in E. All derivatives
of U_1 and U_2 agree in that quadrant and have continuous one-sided limits
on C. The resulting full jets therefore agree along C. Both original
zero-wall identities hold for these jets. Smooth extensions through a
wall may be used to name Taylor coefficients, but no such extension is
being required to solve a PDE through material.

We will use the following boundary finite-order statement, proved in
Section 5: a nonzero real solution of the Helmholtz equation in a smooth
one-sided domain, smooth to and zero on its boundary, cannot have its
whole Taylor jet zero at a boundary point. The statement is used for real
projections of U_j. Every nontrivial real phase projection of U_j is
nonzero on its connected own exterior. Indeed, for every constant real
theta,

    Im(exp(-i theta)U_j(rd))=sin(kr-theta)+O(r^-1),

which cannot vanish identically for large r. Interior continuation then
prevents its vanishing on any nonempty interior open subset. A general
nontrivial real linear combination of Re U_j and Im U_j is a nonzero
constant multiple of such a projection. This is the one place where the
actual incident plane and its coefficient-one normalization are used to
obtain phase independence; no extra illumination is introduced.

Consequently, for the common jet or for any such nonzero real projection,
there is a least normal Taylor degree that is not identically zero as a
section on C. Otherwise every normal Taylor section and all its
s-derivatives would vanish, making the full jet zero at every point of C,
contrary to the finite-order statement. This conclusion does not assume
that the initial pointwise normal order is constant.

## 2. An exact conjugated tube equation

Put t=gamma'. Since the curve is planar and K>0, the orthonormal frame
satisfies t'=-K e, e'=K t, b'=0. Hence

    X_s=h t, X_x=e, X_y=b, h=1+K(s)x.

The compact curve has an embedded tube of sufficiently small radius,
and we restrict it so h>0. Its metric is diag(h^2,1,1). The metric
divergence formula gives

    Delta u=u_xx+u_yy+(K/h)u_x+h^-1 partial_s(h^-1 u_s).

Set w=h^(1/2)u, so u=h^(-1/2)w. Differentiating the normal terms and
then the longitudinal term gives the exact conjugated equation

    Delta_xy w+h^-2 w_ss-2 h_s h^-3 w_s
       +[k^2+K^2/(4h^2)+(5/4)h_s^2 h^-4
                             -(1/2)h_ss h^-3]w=0.     (1)

For example, the normal terms give
u_xx+(K/h)u_x=h^(-1/2)[w_xx+K^2w/(4h^2)].
For the longitudinal term, differentiating
h^-1 partial_s(h^-1/2 w)=h^-3/2 w_s-(1/2)h^-5/2 h_s w
gives the coefficients in (1) after multiplication by h^-1/2.

This equation is used on the actual one-sided domains and, by taking
boundary derivative limits, on their common formal jets. Multiplication
by h^(1/2) preserves zero-wall traces and preserves whether the entire
jet is zero. No Taylor series convergence is needed.

Let W_n(s,x,y) be the degree-n homogeneous normal Taylor section of w.
If m is the least n for which W_n is not identically zero, the lowest
equation is Delta_xy W_m=0. Its traces on the tangent rays with angles
0 and alpha vanish. Write

    H_n(x,y)=Im(x+iy)^n, C_n(x,y)=Re(x+iy)^n.

A homogeneous harmonic polynomial of positive degree m is a linear
combination of C_m,H_m. The first trace kills C_m, while the second gives
sin(m alpha)=0 for every s where the remaining coefficient is nonzero.
Because alpha is pi/3 or 2pi/3, m is a positive multiple of 3. Degree
zero also vanishes. Hence

    W_m=a(s)H_m,

where a is smooth, periodic, and not identically zero. Write
zeta=sin alpha=sqrt(3)/2 and eta=cos(3 alpha), so cos alpha=-eta/2.
Put

    l_1=(1,0), l_2=(cos alpha,sin alpha),
    n_1=(0,1), n_2=(-sin alpha,cos alpha),
    sigma=cos(m alpha) in {1,-1}.

The wall expansions are

    f_1=c rho^2/2+beta_1 rho^3/6+lambda_1 rho^4/24+O(rho^5),
    f_2=eta c rho^2/2+beta_2 rho^3/6+lambda_2 rho^4/24+O(rho^5).

All coefficients may depend smoothly and periodically on s.

The next equation is Delta_xy W_(m+1)=0. The degree m+1 boundary
values are -mc a/2 and -m sigma eta c a/2. Since
sin((m+1)alpha) is nonzero, they determine the harmonic polynomial

    W_(m+1)=a S,
    S=(mc/2)[-C_(m+1)-eta sqrt(3) H_(m+1)].           (2)

In particular S(l_2)=eta sigma S(l_1). This exact identity, also
valid after every s-derivative, is the relevant consequence of the
matched second-wall-jet condition.

At degree m, (1) gives

    Delta_xy W_(m+2)=-J H_m,
    J=a''+(K^2/4+k^2)a.

The general solution compatible with the walls at degree m+2 is

    W_(m+2)=-J r^2 H_m/[4(m+1)]+a T,                 (3)

where r^2=x^2+y^2 and T is the unique harmonic homogeneous polynomial
of degree m+2 with

    T(l_1)=t_1, T(l_2)=sigma t_2,
    t_1=-m beta_1/6+eta sqrt(3)m(m+1)c^2/4,
    t_2=-m beta_2/6-eta sqrt(3)m(m+1)c^2/4.           (4)

Here is the boundary calculation for (4). The normal derivatives
of S at the two rays are

    partial_(n_1) S(l_1)=-eta sqrt(3)m(m+1)c/2,
    partial_(n_2) S(l_2)=sigma sqrt(3)m(m+1)c/2.

The degree m+2 wall equation subtracts m beta_j a/6, with the
factor sigma at the second ray, and also subtracts half the second
wall coefficient times a partial_(n_j)S(l_j).
The second normal derivative of H_m is zero on either zero ray,
so no quadratic substitution of W_m contributes. The particular
term r^2 H_m vanishes at both rays. Since sin((m+2)alpha) is nonzero,
these data uniquely determine T. Explicitly,

    T=t_1 C_(m+2)+J_1 H_(m+2),
    J_1=(t_2-t_1 cos(2alpha))/sin(2alpha).
    
We will also use

    J_2=(t_2 cos(2alpha)-t_1)/sin(2alpha),
    partial_(n_1) T(l_1)=(m+2)J_1,
    partial_(n_2) T(l_2)=(m+2)sigma J_2,
    J_2-J_1=eta sqrt(3)(t_1+t_2),
    t_1+t_2=-m(beta_1+beta_2)/6.                     (5)

These identities follow by substituting cos(2alpha)=-1/2 and
sin(2alpha)=-eta sqrt(3)/2 in the two displayed definitions.

## 3. The first resonant equation at degree m+3

Put

    B=K a''+K'a'+(K^3+K'')a/4, V=K^2/4+k^2.

Expanding h^-2=1-2Kx+O(r^2), h_s=K'x, h_ss=K''x in (1), the
degree m+1 equation is exactly

    Delta_xy W_(m+3)=2B xH_m-(a S)''-V a S.          (6)

The degree-one correction to the longitudinal second derivative
is -2Kx a''H_m, to the first derivative is -2K'x a'H_m, and to
the multiplication coefficient is -(K^3+K'')x aH_m/2.
Their negatives give 2B xH_m. The h_s^2 term has normal degree
two and cannot contribute. No term involving W_(m+2) contributes
to the right side at degree m+1, since all terms other than
Delta_xy preserve or raise normal degree.

A particular solution of (6) is

    P=B[r^2 H_(m+1)/(4(m+2))+r^4 H_(m-1)/(8(m+1))]
           -r^2[(a S)''+V a S]/[4(m+2)].            (7)

To check it, use
2xH_m=H_(m+1)+r^2H_(m-1),
Delta_xy(r^2H_(m+1))=4(m+2)H_(m+1), and
Delta_xy(r^4H_(m-1))=8(m+1)r^2H_(m-1).
The polynomial (aS)''+VaS is harmonic and homogeneous of degree
m+1, so the last term also has the required Laplacian.

The last term in (7) has zero ray-value difference
P(l_2)-eta sigma P(l_1), because S(l_2)=eta sigma S(l_1)
and this identity survives the s-derivatives. The remaining terms
therefore give

    P(l_2)-eta sigma P(l_1)
        =B sigma zeta m/[8(m+1)(m+2)].               (8)

Indeed H_(m+1)(l_2)=sigma zeta, H_(m-1)(l_2)=-sigma zeta,
and both are zero at l_1.

We now compute the same ray-value difference forced by the walls.
Write c_1=c and c_2=eta c, and put sigma_1=1, sigma_2=sigma.
The full degree m+3 zero-wall substitution gives the required
values b_j=W_(m+3)(l_j):

    b_j= -lambda_j a m sigma_j/24
         -(beta_j/6)a partial_(n_j)S(l_j)
         -(c_j/2)partial_(n_j)W_(m+2)(l_j)
         -(c_j^2/8)a partial_(n_j)^2 S(l_j)
         -(c_j^3/48)a partial_(n_j)^3 H_m(l_j).       (9)

This list includes every possible term at this degree. A first
shift of W_m uses the fourth wall coefficient. Its second shift
could use c_j beta_j, but partial_(n_j)^2 H_m(l_j)=0.
Its third shift uses c_j^3. A first shift of W_(m+1) uses beta_j
and its second uses c_j^2; a first shift of W_(m+2) uses c_j.
All further shifts have larger normal degree. Taylor coefficients
1/2!, 1/3! give precisely the denominators in (9).

Divide b_2-eta sigma b_1 by sigma. The radial term in (3) contributes
zero to this difference, since its normal derivative at l_j equals
-J m sigma_j/[4(m+1)] and c_2=eta c_1. The sum of the two last
terms of (9) contributes zero as well: harmonicity gives

    partial_(n_j)^2 S(l_j)=m^2(m+1)sigma_j c_j/2,
    partial_(n_j)^3 H_m(l_j)=-m(m-1)(m-2)sigma_j,

so their normalized coefficients are a common factor times c_j^3,
and c_2^3-eta c_1^3=0.

The first term of (9) contributes
-m(lambda_2-eta lambda_1)a/24. The term with beta_j contributes

    -sqrt(3)m(m+1)c(beta_1+beta_2)a/12.

By (5), the harmonic T part of the c_j term contributes

    -(m+2)eta c(J_2-J_1)a/2
       =sqrt(3)m(m+2)c(beta_1+beta_2)a/12.

Combining all contributions proves

    b_2-eta sigma b_1=-m sigma Lambda a/24,
    Lambda=lambda_2-eta lambda_1
                         -2sqrt(3)c(beta_1+beta_2). (10)

At degree m+3, harmonic corrections have the form
B_1(s)C_(m+3)+B_2(s)H_(m+3). Since
sin((m+3)alpha)=0 and cos((m+3)alpha)=eta sigma,
they can attain both required values only if
b_2-eta sigma b_1=P(l_2)-eta sigma P(l_1).
Equating (8) and (10), and using m>0 and zeta>0, yields

    (K a')'+(K^3+K'')a/4+c_m Lambda a=0,
    c_m=(m+1)(m+2)/(3 sin alpha).                    (11)

Thus the k^2 terms and the variable second-jet derivatives cancel
from this necessary resonance through a specific ray-value identity;
they were not omitted from the PDE or from the wall expansions.

Finally put A=K^(1/2)a. Expanding (K a')' for a=K^-1/2 A and
dividing by K^1/2 changes (11) into

    A''+[Q+c_m Lambda/K]A=0,
    Q=[K^2-(log K)'']/4.                            (12)

The term from (K a')' is
A''-[K''/(2K)-K'^2/(4K^2)]A; adding (K^3+K'')a/4 gives
exactly Q. The transformation is real, smooth and periodic because
K>0.

This calculation holds for every possible m=3,6,9,... and for
every nonzero real phase projection with its own least degree.
It is only a necessary condition for actual one-sided jets, not
a sufficiency or reconstruction theorem for arbitrary amplitudes.

## 4. Periodicity, ordering, and the physical phase contradiction

Assume Lambda<=0 and Q<(2 pi/L)^2. Put mu=(2 pi/L)^2. For a fixed m,
consider any nonzero real L-periodic solution A of (12). Its potential
V_m=Q+c_m Lambda/K obeys V_m<=Q<mu. We first show that A has no zero.

If A and A' vanished together, uniqueness for the scalar ODE would give
A=0. Thus every zero is simple. The zeros cannot accumulate on the
compact parameter circle, since an accumulation would force both A
and A' to vanish. Because each simple zero changes sign, a nonzero
periodic solution having any zeros has at least two. Among its
consecutive nodal intervals choose one of length ell<=L/2. Integration
of (12) on this interval, whose endpoint values are zero, gives

    integral |A'|^2=integral V_m A^2<mu integral A^2.  (13)

The strict inequality follows also from compactness: max Q<mu. The
interval Dirichlet inequality instead gives

    integral |A'|^2 >= (pi^2/ell^2) integral A^2
                     >=mu integral A^2,

a contradiction. To prove the interval inequality here, write
A(t)=sin(pi t/ell)v(t) on (0,ell) and integrate the identity

    integral [A'^2-(pi/ell)^2 A^2]
       =integral sin^2(pi t/ell)v'^2 >=0.

For a smooth A with zero endpoint values the quotient v has finite
smooth endpoint extensions, and the boundary term vanishes. The
solution under discussion is smooth, so no limiting issue arises.
It follows that A is everywhere of one sign.

The real periodic kernel at any fixed m has dimension at most one.
Otherwise, a nonzero real linear combination of two independent
periodic solutions could be chosen to vanish at one specified point,
contradicting nonvanishing. A nonzero complex periodic solution is
therefore a complex constant times a positive real generator.

There is at most one m with a nonzero periodic kernel. If Lambda is
identically zero, a hypothetical nonzero periodic solution would have
a positive real generator A. Dividing A''+QA=0 by A and integrating
over the period gives

    integral Q=-integral ((log A)')^2<=0.

But periodicity of K gives integral Q=(1/4)integral K^2>0, a
contradiction. Thus in this case there is no permitted m.

If Lambda is not identically zero, suppose two different positive
multiples m<n of three admit nonzero periodic solutions, and normalize
their real generators A_m,A_n to be positive. Their Wronskian satisfies

    (A_m' A_n-A_m A_n')'
        =(c_n-c_m)(Lambda/K)A_m A_n.

Integrating over the full period yields

    0=(c_n-c_m) integral_0^L (Lambda/K)A_m A_n ds.

The right side is strictly negative: c_n>c_m, K>0, both generators
are positive, and the continuous nonpositive Lambda is negative on a
nonempty open interval. This contradiction proves the claim.

Return to the common jet of the physical field. If Lambda is
identically zero, its nonzero leading coefficient is already
impossible. Otherwise its only possible leading order is the unique
permitted m. Its coefficient a=K^-1/2 A is a complex constant times
a positive real function. Choose a constant real theta so
exp(-i theta)a is real and nonzero. Then
v_j=Im(exp(-i theta)U_j) has all normal Taylor sections through degree
m equal to zero. Multiplication by the real positive h^1/2 does not
change that assertion. Section 1 proves that v_j is a nonzero real
Helmholtz solution in its connected own exterior. By the boundary
finite-order statement it has a least nonzero normal degree n>m as a
section on C. Repeating (1)--(12) for its common jet gives a nonzero
periodic solution at n, contrary to the uniqueness of the permitted
degree. This proves F_1 and F_2 cannot be identical.

No material or hidden-fluid eigenspace was assumed simple. The real
dimension bound was proved for the necessary periodic jet equation
and its leading-order filtration. Every possible leading degree was
included. A single real local field is not asserted to be impossible
whenever Lambda is strictly negative; the contradiction uses the
actual two independent phase components.

For a circle of radius R, K=1/R, Q=1/(4R^2), and L=2 pi R. The bound
Q<(2 pi/L)^2 becomes 1/(4R^2)<1/R^2 and is automatic. Dividing (11) by
K gives the circular equation printed in the statement.

## 5. Self-contained finite boundary-order module

This section proves the boundary fact needed in Section 1. It reproduces
the substance of the historical R007/R033 mechanism as an internal proof
obligation; those source identifiers are not cited as accepted facts.

Start with a real harmonic function v in the smooth graph domain
Omega={z_n>f(z')} near zero, smooth up to and zero on its graph, with
f(0)=Df(0)=0 and |D^2 f|<=M. Assume v is nonzero on every interior open
set. For an interior center y and radius t put Z=z-y and w=t^2-|Z|^2,
and integrate over Omega intersect B_t(y). Set

    H_y(t)=integral v^2 w,
    I_y(t)=integral |grad v|^2 w^2,
    J_y(t)=integral (Z dot grad v)^2 w.

Integration of div(v grad(v)w^2), with the zero trace on the graph and
zero weight on the sphere, gives I_y=4 integral v(Z dot grad v)w.
Integration of div(Z v^2 w), followed by differentiating H_y, gives

    H_y'=(n+2)H_y/t+I_y/(2t).

The identity
div(|grad v|^2 Z-2(Z dot grad v)grad v)=(n-2)|grad v|^2,
integrated against w^2, gives

    t I_y'=(n+2)I_y+8J_y+B_y,
    B_y=integral_(boundary Omega intersect B_t(y))
                         (Z dot nu)|grad v|^2w^2,

where nu is the outward normal of Omega. To check the boundary sign,
the unweighted vector on the left has normal value
-(Z dot nu)|grad v|^2 at the graph. Cauchy--Schwarz gives
I_y^2<=16H_y J_y. Therefore N_y=I_y/H_y has nonnegative derivative
whenever Z dot nu>=0, and log H_y is convex as a function of log t.
The calculations hold first for regular radii and then in integrated
form by absolute continuity of the weighted integrals.

Choose A>M+1. Given small r>0, put a=Ar^2 and y=a e_n. For graph points
z in B_r(0),

    (z-y) dot nu
      =[z' dot Df(z')-f(z')+a]/sqrt(1+|Df(z')|^2)>=0,

using |z' dot Df-f|<=M|z'|^2/2. Thus the stated log convexity holds for
all radii t<=r-a. Define

    G(r)=integral_(Omega intersect B_r(0)) v^2(r^2-|z|^2).

The pointwise comparison of positive weights
(t^2-|z-y|^2)_+ <= ((t+a)^2-|z|^2)_+
and its reverse-center version give, at
t_1=r/4-a, t_2=r/2+a, t_3=r-a,

    H_y(t_1)<=G(r/4), H_y(t_2)>=G(r/2), H_y(t_3)<=G(r).

Consequently log convexity implies

    log[G(r/2)/G(r/4)]
      <= L(Ar) log[G(r)/G(r/2)],
    L(e)=log[(1/2+e)/(1/4-e)] / log[(1-e)/(1/2+e)]
      <=1+C e

for all sufficiently small e>=0 and a fixed finite C. On the dyadic
sequence r_j=2^-j r_0, the successive log ratios are bounded by their
initial value times product_j(1+C A r_j), which is finite. It follows
that G(r)>=c r^M_0 for some c>0 and finite M_0 at all small r.
The extension from dyadic radii uses monotonicity of G. An infinite
Taylor-order zero would instead give G(r)<=C_N r^(2N+n+2) for every
positive integer N, a contradiction.

For a real Helmholtz solution u in dimension three, v(z,t)=exp(kt)u(z)
is harmonic on the product graph domain in dimension four. The boundary
graph is independent of the extra coordinate and retains its Hessian
bound. The argument just proved applies in a small product neighborhood.
A zero full jet of u would give a zero full jet of v. Interior
nonvanishing follows from analytic continuation, so a nonzero u cannot
have an infinite-order boundary zero. This completes the needed module.

## 6. Coverage and first open arrow

The conclusion concerns original obstacles possessing the exact local
planar-curve and wall-jet geometry in the statement. The explicit
curvature bound is automatic for a circle and persists under sufficiently
small smooth perturbations of a circle. No global rotational
symmetry is required. The matched second coefficients and the third and
fourth coefficients may vary with s, and all
fifth and higher wall coefficients are unrestricted. The walls need not
be planar or analytic; nonzero fourth jets already permit curved wall
patches. Their full actual continuation away from this tube, all other
intersection loops, all hidden fluid components, and all resonant
multiplicities are retained.

The connected-material and whole-boundary-connected parts of CB are
not used to infer the local hypotheses. The statement applies to the
larger class explicitly printed, and hence to the qualifying original
CB subclass. The angle assumption is rational, in precisely a case
not excluded by leading harmonic-angle compatibility. The additional
planar-curvature and matched-wall-jet hypotheses are not a simple-spectrum or
nonresonance condition.

The result is source-sensitive in a specific limited sense: a single
real local Helmholtz field might survive the necessary equation for
one m; the prescribed plane requires two real independent phase
components and is thereby excluded. No general Cauchy transport
operator or finite-dimensional space of all germs has been assumed.
The finite phase restriction was proved from the scalar equation and
finite-order uniqueness, not posited.

The first open arrow is removal of these special local geometric and
sign hypotheses, or an alternative source-sensitive restriction that
handles arbitrary rational-angle exposed loops while preserving the
whole original pair. Neither general X nor the CB/SC target follows
from this candidate. World novelty is UNKNOWN.

# Standard PDE inputs consulted for the X candidates

Author reading: max2, 2026-10-10 UTC. This is dependency evidence, not
verifier acceptance. The actual theorems below were read, rather than
adopted from the sibling source-audit report. Mathematical calculations
of tube operators, harmonic polynomials, the boundary-frequency argument,
the interval inequality, and the Wronskian comparison are written in the
candidate proofs and are not imported results.

**CWGLS2012, outgoing uniqueness.** S. N. Chandler-Wilde, I. G. Graham,
S. Langdon, E. A. Spence, *Numerical-asymptotic boundary integral methods
in high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037. Lemma 2.5, printed p.105, gives the
uniform outgoing far-field expansion. Lemma 2.7, printed p.106, says:
for a connected Lipschitz exterior, a C^2 Helmholtz solution satisfying
Sommerfeld radiation and lim_(r->infinity) integral_(|x|=r)|u|^2=0
vanishes identically. Consulted local primary text:
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt, lines
700–845; corresponding PDF pp.17–19 (one-based).
Original: https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf.
In the X proof apply this only outside a large ball containing both
original obstacles. Equal FF4 far fields make the difference O(r^-2),
so the sphere integral tends to zero. The source far-field normalization
differs by 4pi, which does not affect vanishing. Continuation into E is
separate; no regularity or connectivity of hidden components is assumed.

**HunterPDE2, interior continuation.** John K. Hunter, *Notes on Partial
Differential Equations*, Chapter 2, Theorem 2.10 and Corollary 2.11,
printed pp.24–25, chapter PDF pp.7–8 (one-based), author-hosted version
read at https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf.
The theorem says a C^2 harmonic function on an open subset of R^n is
real analytic. The corollary says two harmonic functions on a connected
open set with equal derivatives of every order at one point are equal
throughout that set. The proofs, based on interior derivative estimates
and the open-and-closed set of equal jets, were read. The lift
v(x,t)=exp(kt)u(x) is harmonic when (Delta+k^2)u=0, so the statements
apply separately to real and imaginary parts on the connected product
of E, or an original G_j, with an open interval. No boundary analyticity
or physical extension through material follows or is used.

**HunterPDE4, boundary regularity.** Same author and notes, Chapter 4,
Theorems 4.28 and 4.31, printed pp.114 and 116, chapter PDF pp.26 and 28
(one-based), read at https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf.
The needed specialization is: on a bounded C^(r+2) domain, a weak
u in H_0^1 solving -Delta u=f with f in H^r belongs to H^(r+2),
for every integer r>=0; its estimate includes ||u||_L2. The interior
version holds on compactly contained subdomains for H^1 weak solutions.
For the original exterior field, truncate outside a large sphere and
subtract a smooth lift of its artificial outer trace. Bootstrap with
f=k^2u plus the smooth lift terms; Sobolev embedding yields all boundary
derivatives. These are regularity estimates for an existing solution,
not an invertibility assumption at k^2. The chapter's preceding
boundary argument and definitions were read; its higher-order statement
refers to a textbook for a complete general proof, which is not claimed
as separately inspected.

The source definitions use a uniformly elliptic divergence-form operator;
the candidate uses the identity matrix, hence satisfies ellipticity and
every coefficient regularity requirement. The original boundaries are
C-infinity. Real-valued statements are applied to each component.

The full CWGLS PDF/text is already archived in the shared project. The
Hunter chapter statements were personally inspected using the web PDF
reader; no successful local PDF download is asserted. Two targeted
search_arxiv_theorems regularity queries were attempted; neither supplied
these exact primary standard sources. The source locations above, not an
unrelated arXiv hit, are the grounding used in the structured metadata.
No additional paper is being inferred from a search snippet.

---

## Fact 2abf707933a28273 — complete proof

### 1. Precise exterior-scattering inputs and their applicability

The following inputs are the sound-soft specialization of Annalena Albicker
and Roland Griesmaier, *Monotonicity in inverse obstacle scattering on
unbounded domains*, Inverse Problems 36 (2020), 085014, DOI
10.1088/1361-6420/ab98a3, published version (not the March preprint).
They apply to bounded Lipschitz obstacles with connected complete exterior
in dimensions two and three. Our complete smooth obstacles satisfy these
hypotheses. No internal Dirichlet nonresonance is imposed in the parts used.

* Lemma 2.1, pp.3–4, and the exterior solution framework: each f∈H^{1/2}(Γ)
  has a unique radiating exterior Helmholtz solution. Bounded dependence
  in H¹ on bounded exterior subdomains follows from the exterior
  representation and bounded DtN map detailed below; it is not presented here as a separate verbatim clause
  of Lemma 2.1. Interior elliptic regularity gives higher norms away from
  the wall. The paper uses this solution framework and regularity in the
  proof of Theorem 5.3(a), p.13, for separated-boundary compactness.
* Equation (2.4), p.4, uses 1/(4π) in dimension three, exactly FF4.
  Equation (2.5) and the paragraph following it state unitarity of
  I+2ik|C₃|²F=I+ikF/(8π²), with no interior nonresonance restriction.
* Theorem 3.2(a),(b),(d),(e), p.5, gives
  F_j=-G_jΛ_j^†G_j^†; compactness and injectivity of G_j with dense range;
  self-adjoint positivity and coercivity of Λ_{j,i}; and compactness of
  Λ_j-Λ_{j,i}:X_j→Y_j. Theorem 3.2(c), the part concerning a real layer
  inverse, is not used.
* Equation (3.5), pp.6–7, gives H_j=Λ_j^†G_j^†. To check the constant
  directly, the far field of the single-layer potential is
  ∫Γ_j exp(-ikθ·y)q(y)dS_y in FF4. Thus H_j^†=G_jΛ_j by exterior
  uniqueness, and taking dual adjoints gives the stated identity.

The same operators occur in Xiaoxu Xu, Bo Zhang, and Haiwen Zhang,
*Uniqueness in inverse scattering problems with phaseless far-field data
at a fixed frequency*, arXiv:1709.07878v1, §§3.1–3.2. Their Lemma 3.3(a),
Lemma 3.4(1),(2), and Lemma 3.5 preserve the interior kernels. Their far
field has coefficient 1/r, so F_here=4πF_there and G_here=4πG_there;
their -4πGΛ^†G^† factorization becomes exactly the factorization above.
Their scattering coefficient ik/(2π) becomes ik/(8π²). Their Theorem 3.7,
Lemma 3.8, and Theorem 3.9 control the spectral tail, not a prescribed
angular point evaluation. They are contextual checks, not additional
black-box steps in this proof.

For clarity about the standard norm identifications: choose any original
Hilbert Riesz map J₀:X₊→Y₊ satisfying ⟨q,J₀r⟩=(q,r)_{X₊}. Then
J₀^{-1}J is bounded positive self-adjoint and bounded below. Its range is
closed; the orthogonal complement of its range is its zero kernel, so
the range is also dense. It is onto. This proves the asserted isomorphism
property of J and equivalence of the J norm, without making a claim about
Λ₊ or Λ₋ at the real wave number.

For later use of exterior continuity, Chandler-Wilde, Graham, Langdon,
and Spence, Acta Numerica 21 (2012), Theorems 2.15, 2.21 and 2.31
supply the bounded exterior DtN map N_ext:H^{1/2}→H^{-1/2}, the
representation w_f=D_k f−S_k N_ext f by volume layer potentials,
and boundedness of these potentials into local H¹. Hence
||w_f||_{H¹(K)}≤C_K||f||_{H^{1/2}} for every fixed bounded exterior
truncation K. The complete definitions, source locations, and applicability
checks, including the absence of an interior eigenvalue restriction, are
in Source Addendum A below. Differentiated kernels away from the wall
or the interior estimates in Addendum B give every fixed higher norm
on separated annuli. This supplies exterior continuity without an
unspecified radiation-condition graph.

### 2. The two-obstacle factorization is a direct identity

Because Γ₊ is a positive distance outside closure(D₋), local regularity
makes P bounded into H^s(Γ₊) for every fixed s. The embedding into
H^{1/2}(Γ₊) is compact. The solution outside D₋ and the solution outside
D₊ with datum Pf coincide outside D₊ by exterior uniqueness. Therefore

    G₋=G₊P,                 G₋^†=P^†G₊^†.

Substitution into the two exact factorizations gives

    Δ=G₊(Λ₊^†-PΛ₋^†P^†)G₊^†.                                   (9)

In particular this is not subtraction of two one-sided inequalities.
From the adjoint definitions,

    (G₊^†g,q)_J=⟨G₊^†g,Jq⟩=(g,G₊Jq)=(g,Tq),

so T*=G₊^† exactly. Equation (9) is Δ=TBT*. The operator
A₊=I+J^{-1}(Λ₊^†-J) is identity plus compact. The term
J^{-1}PΛ₋^†P^† is compact, and hence B=I+compact and Q_b=I+K_b.
T is compact and injective because J is an isomorphism and G₊ has those
properties. None of these arguments divides by Λ₊, Λ₋, or a shell operator.

### 3. Unitarity repairs the adjoint column, with an explicit correction

Both S₊ and S₋ are unitary. As a useful check on normalization, a smooth
Herglotz wave has outgoing and incoming radial coefficients
2πg(θ)/(ik) and -2πg(-θ)/(ik), respectively. Its outgoing coefficient
after scattering is (2π/(ik))(I+ikF/(8π²))g. Conservation of flux gives
the stated unitary normalization.

Since F₊=-T A₊T*,

    C=(I-iαF₊*)Δ
      =(I+iαT A₊*T*)TBT*=T(B+iαA₊*T*T B)T*=TB_cT*.               (10)

T*T is compact, so B_c=I+compact and Q_c=I+K_c. In particular the
exceptional middle operators of the bare and corrected comparisons have
been defined separately; their spectral spaces are not identified.

Set U=S₊*S₋, which is unitary. Then

    C=(U-I)/(iα),
    C*=S₋*Δ=Δ*S₊,                  C=Δ*S₋.                         (11)

Thus C is normal and has the usual optical identity C-C*=iαC*C.
All far-field kernels are smooth in both angular arguments. Identity plus
such an operator acts continuously on angular distributions. Identities
(9)–(11) extend to δ_d by distributional continuity (or by smooth cap
approximations). If Δδ_d=0, (11) gives Cδ_d=C*δ_d=0 without any claim
about another measured incidence.

More explicitly, with f=F₋δ_d=F₊δ_d, the lawful adjoint relation is

    Δ*(δ_d+iαf)=0,
    Δ*δ_d=-iαΔ*f,                (Re Δ)δ_d=-(iα/2)Δ*f.             (12)

The bare adjoint column Δ*δ_d=0 does not follow from this calculation.
Neither equality of other columns nor equality of Green kernels was used.

For completeness, actual sound-soft reciprocity adds a different adjoint
column. The identity F_j(θ;η,k)=F_j(-η;-θ,k) is stated and applied in
Xu–Zhang–Zhang, arXiv:1709.07878v1, p.14, immediately before (4.8).
It is unchanged by the common FF4 rescaling. Under Δδ_d=0 it gives

    (Δ*δ_{-d})(θ)=conjugate(Δ(-d;θ))
                 =conjugate(Δ(-θ;d))=0.                           (12a)

This is an adjoint row consequence, not Δδ_{-d}=0. It is not needed for
the proposition. In particular it does not replace either of the distinct
middle operators Q_b,Q_c by the other.

### 4. An actual finite-dimensional exception, with the correct projection

We record the small spectral argument used here. If Q=I+K with K compact
self-adjoint on a Hilbert space and 0<c<1, the eigenspaces of Q below c
have finite total dimension. Otherwise choose infinitely many orthonormal
eigenvectors; their K eigenvalues have absolute value greater than 1-c,
contradicting compactness. On the orthogonal complement of their span,
(Qx,x)≥c||x||². To see that no negative direction below c is omitted,
compress K to that complement. If its Rayleigh infimum is below c-1<0,
a minimizing unit sequence has a weak limit x and K converges strongly
along the sequence. The infimum is (Kx,x); its negativity forces ||x||=1,
since normalization of a shorter x would give a smaller quotient. Varying
x gives an eigenvector below c-1, a contradiction. This also covers a
negative eigenvalue of infinite multiplicity, which compactness excludes.

Apply this argument to Q_b and Q_c. Splitting q=T*g orthogonally into
E_a and E_a^⊥ yields

    (Q_aq,q)_J
      ≥ c||q||_J²-Σ_l(c-λ_{a,l})|(q,e_{a,l})_J|².

But (q,e_{a,l})_J=(g,T e_{a,l})=(g,v_{a,l}), which proves (1).
In particular g⊥T E_a means exactly T*g⊥E_a in the J inner product.
The correct angular exception is the image T E_a. Taking arbitrary
preimages of middle eigenvectors under G₊^† would not prove this implication.

### 5. A bounded volume-source representation of T

Choose radii r₀<r₁<R with closure(D₊)⊂B_{r₀}. Let η be a smooth radial
cutoff equal to zero on B_{r₀} and one outside B_{r₁}. For e∈X, let w_e
be the radiating exterior solution with datum Je on Γ₊. The function
ηw_e extends by zero to all of R³. Define

    W e=-(Δ_x+k²)(ηw_e)
        =-2∇η·∇w_e-(Δ_xη)w_e.                                    (13)

It is supported in r₀<|x|<r₁. Exterior continuous dependence and local
regularity show ||We||_{L²}≤C||e||_J; W is linear and bounded.
Since (Δ_x+k²)Φ_k=-δ, both ηw_e and Φ_k*(We) solve the same global
inhomogeneous equation and are outgoing. Their difference is an entire
outgoing homogeneous solution and is zero by the exterior uniqueness
and continuation underlying the cited scattering framework. Thus

    T e(θ)=G₊Je(θ)=∫_{B_R} exp(-ikθ·x)We(x)dx.

This is (2). It also proves smoothness of T e and boundedness of every
fixed angular derivative. If I:H¹(B_R)→L²(B_R) is the bounded embedding,
H_{R,0}=I H_R and T=H_R* I* W. Thus range(T)⊂range(H_R*), with the
Sobolev/Riesz identification I* explicitly accounted for. I* is determined
by (h,I*f)_{H¹}=(Ih,f)_{L²} for all h∈H¹; equivalently it is the weak
Neumann solution operator for 1-Δ_x on B_R.

The same cutoff construction for G₊ alone shows that G₊^†δ_d is defined
as an element of X, and (2) identifies this element as W*p. Passing to
the limit in H₊=Λ₊^†G₊^† gives

    Λ₊^†q_d=p|Γ₊.

Since the smooth function p has modulus one, this trace is not zero and
q_d≠0. No injectivity of Λ₊^† has been asserted or needed.

### 6. The exact source-approximation criterion and the mass normalization

For z∈H¹(B_R), the angular function H_R*z has the smooth representative

    (H_R*z)(θ)=(z,exp(ikx·θ))_{H¹(B_R)}.

Differentiating this expression in θ is legitimate because the domain is
bounded and all derivatives of the plane are bounded there. In particular

    (p,z)_{H¹}=conjugate((H_R*z)(d)).                               (14)

The orthogonal complement of closure H_R(V^⊥) consists exactly of the
z for which H_R*z∈V: this follows by writing
(H_Rg,z)=(g,H_R*z) for every g∈V^⊥. Orthogonal projection onto a closed
Hilbert subspace then proves (3) from (14). This criterion retains the
entire dual nullspace; if H_R*z=0, (14) already gives (p,z)=0.

For an arbitrary finite V satisfying (3), take any sequence h_n∈V^⊥
whose Herglotz fields converge to p in H¹. The difference of those fields
and p solves Helmholtz on B_R. The interior point estimate at the center
therefore gives ∫h_n=H_Rh_n(0)→p(0)=1. Dividing h_n by its nonzero
mass for sufficiently large n preserves V^⊥ and the H¹ limit and gives
mass exactly one. This also proves the mass assertion for a finite V
whose members themselves need not have smooth representatives.

For the constructive sufficiency used in this candidate, assume V is
finite dimensional, smooth, and each v∈V vanishes at d. Let ρ_ε be
smooth, nonnegative densities of mass one supported in shrinking spherical
caps about d. Then H_Rρ_ε→p uniformly with each fixed spatial derivative,
and hence in H¹(B_R). For an angular orthonormal basis u₁,...,u_m of V,

    (ρ_ε,u_l)→conjugate(u_l(d))=0.

It follows that h_ε=(I-projection_V)ρ_ε still has H_Rh_ε→p, and its
mass m_ε=∫h_ε tends to one. For all sufficiently small ε put
g_ε=h_ε/m_ε. These densities belong to V^⊥, have mass exactly one,
and give H_Rg_ε→p. The normalization is by mass, never by L² norm.
The cap L² norms diverge; subtraction of terms tending to zero and
division by m_ε→1 do not change that fact.

Conversely, for e∈X with v=Te∈V, (2) implies

    (H_Rg,We)_{L²}=(g,v)=0              for g∈V^⊥,
    (p,We)_{L²}=(q_d,e)_J=conjugate(v(d)).                          (15)

Thus a nonzero v(d) is an obstruction to every possible sequence in
V^⊥, not merely to the naive projection of one chosen cap sequence.

### 7. Matching forces the strict-coercivity obstruction

Suppose Δδ_d=0. Equation (9), or cap limits and (2), gives T Bq_d=0;
injectivity of T implies Bq_d=0. Equations (10)–(11) similarly give
B_cq_d=B_c*q_d=0, so Q_cq_d=0. Since c>0, q_d∈E_c. Taking e=q_d in
(15) proves (5). For g∈V_c^⊥, the Cauchy–Schwarz inequality gives

    ||p-H_Rg||_{H¹} ||Wq_d||_{L²}
       ≥ |(p-H_Rg,Wq_d)_{L²}|=||q_d||_J².

The denominator is positive: Wq_d=0 would give Tq_d=0 by (2), then
q_d=0. This proves (6).

For the bare comparison, (Q_bq_d,q_d)_J=Re(Bq_d,q_d)_J=0. If
projection_{E_b}q_d were zero, the coercive estimate on E_b^⊥ would
give 0≥c||q_d||_J², impossible. Thus e_b≠0 and
(q_d,e_b)_J=||e_b||_J². Equations (15) and Cauchy–Schwarz prove the
claimed bare obstruction and lower bound.

The finite correction terms can also be seen without a closure argument.
At the prescribed point the limit of (1) is

    Re C(d,d) ≥ c||q_d||_J²
                     -Σ_l(c-λ_{c,l})|v_{c,l}(d)|².                (16)

Under matching, q_d is entirely in the zero eigenspace of Q_c. For every
eigenbasis above, v_{c,l}(d)=0 when λ_{c,l}≠0, and

    Σ_{λ_{c,l}=0}|v_{c,l}(d)|²=||q_d||_J².

Thus the retained zero-mode correction in (16) cancels the coercive term
exactly. It cannot be dropped as a harmless finite-dimensional error.

For the assertion about any other strict-coercivity exception V, suppose
H_Rg_n→p with g_n∈V^⊥. Equation (2) gives T*g_n→q_d≠0. For a=b the
limiting quadratic form is Re(Bq_d,q_d)_J=0; for a=c it is
(Q_cq_d,q_d)_J=0. The presumed lower bound would give
0≥c₀||q_d||_J², a contradiction. This comparison does not require
identifying V with T E_a or assuming that its members are smooth.

### 8. The nonnegative angular space permits approximation but keeps the kernel

By (1), A is positive on V_c^⊥. Its negative eigenspace is therefore
finite dimensional: more than dim(V_c) mutually orthogonal negative
eigenvectors would have a nonzero linear combination in V_c^⊥, where
their strictly negative form contradicts (1). Compact self-adjointness
and the negative-Rayleigh-quotient minimization argument of Section 4
show that A is nonnegative on V_ang^⊥.

If Aψ=λψ with λ<0, then

    ψ=λ^{-1}T Q_cT*ψ ∈ range(T).

This proves V_ang⊂range(T), including its smoothness and the range
condition in (3). Under matching Aδ_d=0 by (11), and self-adjointness
gives λ conjugate(ψ(d))=(δ_d,Aψ)=(Aδ_d,ψ)=0. Hence ψ(d)=0.
Section 6 supplies mass-one g_n∈V_ang^⊥ with H_Rg_n→p.

Equation (2) gives T*g_n→W*p=q_d in X. The exact middle factorization
gives, even though ||g_n||_{L²} is unbounded,

    (A g_n,g_n)=(Q_cT*g_n,T*g_n)_J→(Q_cq_d,q_d)_J=0.

This proves (7) and rules out a positive coercive lower bound on
V_ang^⊥ in the matching case. Since every function in V_ang vanishes
at d but Tq_d does not, V_c is not contained in V_ang. No assertion
that either angular space is the full shell eigenspace has been made.

### 9. Continuity of the quantities actually used; scoped source consequence

If H_Rg_n→p in H¹(B_R), the incident trace on either original wall
converges in H^{1/2}. Since the difference of incident fields solves the
homogeneous Helmholtz equation on B_R, interior estimates improve this
to convergence in every fixed higher norm on a neighborhood of the walls.
The corresponding exterior scattered fields converge in local H¹ by
the exterior solution estimate; their far fields converge because
F_jg_n=-G_j H_jg_n. Normal traces converge in H^{-1/2} by the weak
Green formula for Helmholtz solutions, and in higher norms when the
higher incident trace regularity is used. P and all bounded layer maps
in (9) are continuous in their stated spaces.

Most importantly, T*g_n converges by the bounded map W* in (2).
Consequently both diagonal quadratic forms in (1) converge via their
middle factorizations. Convergence of Δg_n alone would not justify a
diagonal pairing with unbounded g_n, so it has not been used that way.

Apply (1) for the bare comparison to smooth caps about d and use the
middle factorization to pass to the limit. The left side tends to
Re Δ(d,d). If all v_{b,l}(d) vanish, the finite correction terms vanish,
giving (8). The corrected version uses C(d,d) in the same calculation.
These conclusions require the stated evaluations of the actual spaces;
finite dimensionality alone does not establish those evaluations.

This completes the proof of the proposition.

## Coverage and the remaining N arrow

The operators above use both complete original obstacles and only the
known zero column as data. They keep all real-frequency kernels. The
conditional obstruction is specific to these physical boundary and
scattering maps; it is not an abstract Hilbert-space example offered as
a realization of a shell. In particular (5), (6), and the exact
zero-mode payment in (16) are additional mathematical content beyond
rewriting a source as a member of a finite-dimensional range.

The remaining uniqueness issue is still to exclude Bq_d=0 for the actual
fixed unit source by further geometric or source information. In the
matching case this is exactly the original zero-column condition because
T is injective. The present construction supplies no new reason that a
general nonsymmetric CB pair cannot have that condition. Requiring the
strict-coercivity exception to vanish at d would exclude it, but that is
a new hypothesis, and the matching hypothesis instead produces the
explicit nonvanishing vector (5). Removing only negative angular modes
does not remove q_d. The probe therefore identifies a concrete limitation
of the proposed transfer and leaves general N/CB/SC open.


## Inspected scattering-source register and scope audit

## Load-bearing source register

**AG2020-published.** Annalena Albicker and Roland Griesmaier,
*Monotonicity in inverse obstacle scattering on unbounded domains*,
Inverse Problems 36 (2020), 085014 (27 pages),
DOI 10.1088/1361-6420/ab98a3.

The original inspected files are
../../literature/papers/Albicker_Griesmaier_2020_published.pdf and the
already extracted sibling .txt. Read directly the 17:08Z author round: setup §2;
Lemma 2.1 and its proof; (2.4)–(2.5) and the scattering-operator paragraph;
Theorem 3.2(a–e) and its proof reference; (3.5); Theorem 4.1 and its full
proof with Lemmas 4.2–4.3; Lemma 5.2; Theorem 5.3 and its full proof;
Theorem 5.5, Remark 5.6, and the opening proof showing the extra spectral
hypotheses. The paper header records received 11 March, revised 17 May,
accepted 2 June, and published 20 August 2020.

The complete relevant imports and applicability checks are:

1. Lemma 2.1, printed pp.3–4: on the exterior of the indicated bounded
   Lipschitz obstacle with connected complement, H^{1/2} Dirichlet data
   (and H^{-1/2} Neumann data for the paper's other component) have a
   unique radiating weak Helmholtz solution. Only the pure Dirichlet case
   is used. Our full smooth obstacles satisfy these hypotheses. Bounded
   dependence and separated-boundary regularity are derived/used as
   explained in candidate proof §§1–2, not misquoted as verbatim extra
   clauses in Lemma 2.1.
2. Equation (2.4) and the paragraph after (2.5), p.4: in dimension three
   the coefficient is 1/(4π), and I+2ik|1/(4π)|²F is unitary. Hence the
   exact coefficient in this project's angular L² normalization is
   α=k/(8π²). All angular measures here are ordinary surface measure.
   Neither unitarity nor exterior solvability imposes interior
   Dirichlet nonresonance.
3. Theorem 3.2(a),(b),(d),(e), p.5: F=-GΛ^†G^†; G is compact, injective,
   and has dense range; Λ_i is self-adjoint and coercive as a map
   H^{-1/2}→H^{1/2}; Λ-Λ_i is compact in those spaces. Candidate §1
   expands the operators and all adjoints. The proof in the original
   paper points to its reference [31], Lemmas 1.13–1.14 and Theorem 1.15.
   That reference is recorded as the paper's proof source, not falsely
   reported as a book independently read the 17:08Z author round. The real-frequency
   inverse in 3.2(c) is deliberately not an import.
4. Equation (3.5), pp.6–7: H^†=GΛ, equivalently H=Λ^†G^†, with the
   sesquilinear Sobolev duality used by the paper. The candidate also
   derives this identity directly from the single-layer far field and
   exterior uniqueness. It is not inverted at the real wave number.
5. Theorem 5.3(a) proof, p.13: the separated-boundary trace of an exterior
   solution is compact and intertwines the two boundary-to-far-field
   maps. The candidate uses this mechanism for the actual strict nesting
   and derives the nested difference directly. It does not subtract
   same-direction inequalities for two obstacles.

The source's Theorem 4.1 concerns localized sequences avoiding an arbitrary
finite angular space; it does not prescribe their Herglotz limit as p.
Theorem 5.3 concerns the form Re F+H_B*H_B for an interior test domain,
not the bare two-obstacle difference. Both were inspected for their
mechanism, and neither is silently substituted for the candidate's
two-obstacle calculation. Theorem 5.5 has explicit internal nonresonance
assumptions even in its pure Dirichlet specialization; it is not used.

The p.13 preimage description of the finite angular exception does not
by itself prove the needed orthogonality implication. Candidate §4 fixes
the issue with the actual image V=T E and the exact equality
(T*g,e)_J=(g,Te), after using J=Λ_{+,i} as the trace-space Riesz map.
This is an audit of that proof interface, not a claim that the published
shape characterization is false.

**AG2020-preprint (comparison only).** The inspected local files are
../../literature/papers/Albicker_Griesmaier_2020_CRC2020-6.pdf and .txt.
The cover says March 2020 and the mathematical title page says
11 March 2020. Theorem 3.2 and the complete relevant Theorem 5.3(a)
argument were compared the 17:08Z author round. The finite-preimage wording is also
present there. No preprint statement replaces the published version.

**XXZ2017v1.** Xiaoxu Xu, Bo Zhang, and Haiwen Zhang,
*Uniqueness in inverse scattering problems with phaseless far-field data
at a fixed frequency*, arXiv:1709.07878v1 (22 September 2017).
Original files: ../../literature/papers/1709.07878v1.pdf and .txt.
Read directly the 17:08Z author round: §3 including Lemma 3.1, Remark 3.2, Lemmas
3.3–3.5 and proofs, Theorem 3.7 and full proof, Lemma 3.8, Theorem 3.9
and proof; also the reciprocity formula on p.14 immediately before (4.8).

Its sound-soft setting is a bounded C² obstacle with connected complete
exterior, covered by the original smooth pair. The data-to-pattern G maps
H^{1/2} boundary data to the coefficient of exp(ikr)/r. Lemma 3.3(a)
states F_old=-4πG_old Λ^†G_old^†; Lemma 3.4(1),(2) states imaginary-layer
coercivity and compact real-minus-imaginary difference; Lemma 3.5 keeps a
finite far-field kernel. Since F=4πF_old and G=4πG_old,

    4π(-4πG_oldΛ^†G_old^†)=-GΛ^†G^†.

The old scattering coefficient ik/(2π) likewise becomes ik/(8π²).
Theorem 3.7 assumes a compact normal operator with a coercive-plus-compact
middle factor and finite kernel of the exterior adjoint; it obtains only
a finite number of bad-sign eigenvalues. Lemma 3.8 and Theorem 3.9 give
the sound-soft real-part and normalized spectral-tail consequences.
None of those results controls evaluation at the fixed d, so they are
comparison/context, not black boxes for source separation.

The exact reciprocity statement used only in candidate (12a) is
F(θ;η,k)=F(-η;-θ,k) for all θ,η∈S². Multiplying both sides by 4π leaves
it unchanged. This gives Δ*δ_{-d}=0 from the one zero incidence column;
it does not give an additional zero incident column.

The arXiv theorem search was run with the complete sound-soft
factorization/coercivity statement. It returned 1709.07878 with a
theorem labelled 'Theorem 9' by the search index, about the complete
eigensystem, plus irrelevant results. That index label is not substituted
for the paper's own numbering. The exact factorization, definitions, and
proofs were taken from the inspected local text. A fresh primary-page
read at https://arxiv.org/abs/1709.07878 showed only v1 in the submission
history. The DOI web-open for AG2020 returned an access error; the local
published text was available and used. The access error says nothing
about correctness or the existence of later literature. The helper's
earlier no-corrigendum search remains advice, not a new exhaustive audit
by this author.

## Standard analytic steps and what is actually derived

The candidate states the trace spaces and the adjoint conventions before
using them. Its imaginary-layer Riesz isomorphism is justified by a
bounded-below positive operator with closed dense range. The required
finite spectral cutoff is proved with compactness and a negative
Rayleigh-quotient minimization; no unnamed full spectral theorem is
needed as an extra carrying import. The general dual closure criterion
uses the equality between the annihilator of a range and the kernel of
the adjoint, which is derived from the defining inner product, followed
by projection onto a closed Hilbert subspace. The constructive direction
for the actual smooth finite spaces is proved separately with cap
densities and an exact mass-one correction.

The cutoff identity T=H_{R,0}*W is derived in candidate §5, with
W e=-(Δ_x+k²)(ηw_e). Its sign uses (Δ_x+k²)Φ_k=-δ. The outgoing
homogeneous uniqueness step is the same standard Green/Rellich step
explicitly used in AG2020 Lemma 4.2, p.8: an entire outgoing homogeneous
solution is zero. This is distinct from interior Dirichlet uniqueness,
which can fail at the retained real-frequency resonances.

The H¹→boundary and normal-trace continuity in candidate §9 uses the
usual Sobolev trace H¹→H^{1/2} on a smooth hypersurface, and the weak
normal trace estimate H¹ plus Δu∈L²→H^{-1/2}. For a Helmholtz solution,
Δu=-k²u; the normal estimate follows directly by testing Green's formula
against a bounded H¹ lift of each H^{1/2} trace. Local smoothness of
incident-field limits near an interior wall follows from interior
elliptic estimates. These hypotheses hold on collars of the full
original walls because B_R contains closure(D₊) with a positive gap.

## Narrow logical test of the bare adjoint inference

This is a two-dimensional matrix test of an algebraic lemma, not an
obstacle, a shell, or a counterexample to the uniqueness target.
For any α>0 let

    S₊ = [[0,1],[1,0]],       S₋ = [[0,-1],[1,0]],
    F_j=(S_j-I)/(iα),         Δ=F₋-F₊.

Both S_j are unitary, and therefore each F_j is normal with the required
unitary-scattering circle normalization. Explicitly,

    Δ = [[0,2i/α],[0,0]],
    Δ e₁=0,                  Δ*e₁=(0,-2i/α)≠0,
    C=S₊*Δ=diag(0,2i/α),    C e₁=C*e₁=0.

If the two directions are exchanged by R=S₊, the reciprocal algebra
S_j^T=R S_j R also holds. The allowed opposite-row identity is
Δ*e₂=0. Thus unitarity (even with this reciprocal matrix symmetry) does
not imply the bare same-direction adjoint column vanishes. This test is
used solely to reject that inference. The candidate's finite-codimension
limitation is independently derived from the actual physical maps.



# Analytic and functional-analytic source addendum

This addendum forms part of the submitted proof. Its notation agrees with
the statement, except that the auxiliary volume domains and layer potentials
introduced here are explicitly local to this addendum. No internal project
fact is used. References to other audit reports are source-discovery records,
not mathematical dependencies.

## A. Exact additional primary source and exterior continuity

Source CWGLS2012: Simon N. Chandler-Wilde, Ivan G. Graham, Stephen Langdon,
and Euan A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037. The inspected original is the full published
author/repository PDF archived as
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf, with its
existing text extraction. The author-hosted original is
https://people.bath.ac.uk/eas25/acta_numerica_final.pdf.
The archived copy includes a repository cover: printed page p is its
one-based PDF page p−87.

Here are the precise imported specializations, with their definitions and
locations. In this paragraph only, let O be a bounded Lipschitz open set
with connected exterior, Γ=∂O, and let n point out of O. Let
S_k q(x)=∫Γ Φ_k(x−y)q(y)dS_y and
D_k f(x)=∫Γ ∂_{n(y)}Φ_k(x−y)f(y)dS_y be the volume single- and
double-layer potentials. They are distinct from the scattering operators
S_j in the proposition. Their kernel is Φ_k=e^{ik|x−y|}/(4π|x−y|).

1. Theorem 2.10, printed p.106, together with the exterior problem (2.12)
   on p.105: for every k>0 and f∈H^{1/2}(Γ), there is a unique radiating
   Helmholtz solution w_f∈H¹ locally up to the full exterior boundary,
   smooth in the open exterior, with trace f. Its normal trace is defined
   by the weak Green formula described below. The existence proof refers
   forward to Corollary 2.28; that corollary and the proof of Theorem 2.27
   were inspected on pp.126–127. They use a combined-potential argument,
   with no exclusion of interior Dirichlet eigenvalues.
2. Theorem 2.31, printed p.129, gives a bounded exterior Dirichlet-to-Neumann
   map N_ext:H^{1/2}(Γ)→H^{-1/2}(Γ), N_ext f=∂_n w_f. Its definition and
   derivation are on pp.128–129, equations (2.84)–(2.85). The proof uses
   combined-potential invertibility from Theorem 2.27, not invertibility
   of the real single-layer boundary operator. The boundedness assertion
   holds for every real k>0.
3. Theorem 2.21 and equation (2.48), printed p.117, give
   w_f=D_k f−S_k N_ext f in the exterior. The surrounding proof derives
   it from Green representation on a truncated exterior and the radiation
   condition. Theorem 2.15, printed p.110, at s=0 states the bounded maps
   χS_k:H^{-1/2}(Γ)→H¹(R³) and
   χD_k:H^{1/2}(Γ)→H¹(O) and H¹(R³\closure(O)), for a smooth compact
   cutoff χ equal to one near closure(O). Consequently for every bounded
   truncation K of the exterior, with its boundary collar included,

       ||w_f||_{H¹(K)} ≤ C_K ||f||_{H^{1/2}(Γ)}.

   This last inequality is a consequence of the displayed representation
   and the two bounded potential maps, not a quotation of an unstated
   clause of AG2020 Lemma 2.1. It supplies all exterior continuous dependence
   used in proof §§1,2,5,9 and avoids needing to assert closure of a
   radiation-condition graph without specifying its topology.
4. On sets a positive distance from Γ the differentiated potential kernels
   are smooth, with uniformly bounded Sobolev norms as functions of y.
   Differentiation of the duality integrals therefore gives bounded maps
   f↦w_f into every fixed C^m norm on such sets. In particular P is
   bounded into H^s(Γ₊) for every fixed s. Compactness into H^{1/2}(Γ₊)
   follows from the Sobolev compact embedding explicitly recalled in CWGLS Theorem 2.27's proof, p.126,
   for H^t(Γ)→H^r(Γ), −1≤r<t≤1; taking t=1,r=1/2 is sufficient.
5. Lemmas 2.5–2.8, printed pp.105–106, state the radiating far-field
   expansion and Rellich's zero-flux/zero-far-field uniqueness on the
   connected exterior. An entire radiating homogeneous Helmholtz solution
   is zero: its interior Green identity on a ball makes the imaginary
   outgoing flux zero, Lemma 2.8 makes it zero outside the ball, and
   interior continuation makes it zero everywhere. Interior analyticity
   and continuation are explicitly used in the proof of Theorem 2.4,
   p.104. Only the connected-domain conclusion is used here. The far-field
   normalization in CWGLS is e^{ikr}/r; thus its far field equals our
   FF4 far field divided by 4π. Vanishing is invariant under that factor.

Every geometry used here is a full original smooth bounded obstacle with
connected exterior. The exterior estimates do not require a nontrapping,
star-shaped, simply connected, or nonresonant interior. They are estimates
at the fixed k, with constants allowed to depend on that k and the domain.
The source refers to McLean, Costabel, and Colton–Kress for some foundational
potential and trace theorems. Their uninspected book/paper proofs are not
claimed as directly read; the exact published statements actually used
above were read in CWGLS itself.

## B. Trace, duality, weak normal traces, and local regularity

CWGLS Appendix A.4, printed p.279, equation (A.24) and the paragraphs
following it: on a Lipschitz boundary Γ, H^{-s}(Γ) realizes the continuous
sesquilinear dual of H^s(Γ), |s|≤1, via the extension of
∫Γ q conjugate(f). The map γ:H¹(O)→H^{1/2}(Γ) is bounded and has a
bounded linear right inverse L:H^{1/2}(Γ)→H¹(O). These are exactly the
spaces and the linear-first pairing used in the statement. Norms from
different local charts are equivalent; equality of such auxiliary norms
is never used. The H¹(B_R) norm for the numerical lower bound (6) is
the specified usual norm, so ||h||_{L²}≤||h||_{H¹} has constant one.

CWGLS Appendix A.4, printed pp.280–281, (A.27)–(A.29): if u∈H¹(O)
and Δu∈L²(O), the weak normal trace is in H^{-1/2}(Γ) and is defined by

    ⟨∂_n u,φ⟩ = ∫_O [∇u·∇conjugate(Lφ)+(Δu)conjugate(Lφ)] dx.

The value is independent of L because two lifts differ by an H¹_0
function, which may be approximated by compactly supported smooth tests.
Cauchy–Schwarz gives

    ||∂_n u||_{H^{-1/2}} ≤ C (||u||_{H¹}+||Δu||_{L²}).

For Δu=−k²u this proves the normal-trace continuity in §9. The same
trace and lift statements apply to bounded collars of either side of
each smooth original wall. No cross-wall H² extension is inferred.

For interior regularity the needed constant-coefficient conclusion can
be derived directly. If z∈H¹(O) and (Δ+k²)z=0, choose χ∈C_c^∞(O).
As an identity on R³ after extension by zero,

    (1−Δ)(χz)=(1+k²)χz−2∇χ·∇z−(Δχ)z.

The right side is in L² and has norm at most C||z||_{H¹(O)}. The Fourier
multiplier (1+|ξ|²)^{-1} shows χz∈H². Repeating on successively smaller
cutoff supports proves ||z||_{H^m(K)}≤C_{m,K,O}||z||_{H¹(O)} for every
integer m and compactly contained smooth subdomain K. The elementary
Fourier Cauchy–Schwarz estimate

    ||∂^β h||_∞ ≤ C ||h||_{H^s(R³)},    s>|β|+3/2,

follows since ∫ |ξ|^{2|β|}(1+|ξ|²)^{-s}dξ<∞. Thus each fixed derivative
and, in particular, the value z(0) are continuously controlled on inner
subdomains. This proves the mass normalization step of §6 and incident
field convergence of §9 without assuming H¹ embeds into pointwise
continuous functions for arbitrary fields.

For the ancillary assertion about higher boundary norms in §9, the
consulted author source is John K. Hunter, *Notes on Partial Differential
Equations*, Chapter 4, §4.12, Theorems 4.30–4.31, printed pp.114–116,
https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf. The required
specialization is: on a bounded C^{m+2} domain, a zero-Dirichlet weak
solution of −Δz=f∈H^m is in H^{m+2}, with norm bounded by
C(||f||_{H^m}+||z||_{L²}). All m are nonnegative integers. Localize an
exterior difference on a bounded smooth truncation, subtract its smooth
incident lift near the obstacle and a smooth lift near the artificial
sphere, and apply this estimate successively to f=k²z plus the smooth
lift/cutoff terms. Interior estimates control the artificial-sphere data.
No inverse of −Δ−k² is invoked. The source's lower-order estimate and
proof and its higher-order statement were inspected online; its deeper
textbook proof reference was not independently read. No local full-PDF
archive of this Hunter chapter is claimed. The quantitative conclusion
needed for (1)–(8) already follows from the preceding explicit interior
and weak-trace arguments.

## C. Hilbert-space foundations actually used

Here the basic Hilbert tools can be derived within the proof instead of
being unexamined spectral or duality imports. A closed subspace M of a
Hilbert space has an orthogonal projection: for a point x, a sequence
whose distances to x tend to the infimum is Cauchy by the parallelogram
identity. Its limit m∈M minimizes the distance. Varying by real and
imaginary multiples of each vector of M gives x−m⊥M. This proves the
projection and the equality (M^⊥)^⊥=M used in §6.

The same argument proves Riesz representation. For a nonzero bounded
linear functional ℓ, its kernel M is closed. If a∉M, the nonzero vector
u=a−projection_M a spans M^⊥, because
x−ℓ(x)u/ℓ(u) belongs to M. Hence
ℓ(x)=(x,conjugate(ℓ(u))u/||u||²), with inner products linear first.
The zero functional has representing vector zero. This proves existence
and uniqueness of all Hilbert adjoints used here; in combination with
the preceding Sobolev dual identification it supplies the map J₀ used
in proof §1. It also gives ||L*||=||L|| for bounded Hilbert operators.

A compact operator between Hilbert spaces is a norm limit of finite-rank
operators: cover the image of its unit ball by finitely many ε-balls,
project onto the span of their centers, and obtain approximation error
at most ε. Taking adjoints preserves that estimate, so adjoints of
compact operators are compact. This justifies, in particular, compactness
of Λ₊^†−J after the Sobolev Riesz identifications, and of every compact
adjoint occurring in the middle operators. Products with bounded maps
are compact by direct images of convergent subsequences.

The weakly convergent subsequence used in §4 requires only the following
elementary Hilbert argument. The closed span of a given bounded sequence
is separable and has a countable orthonormal basis, obtained from a
countable dense set by Gram–Schmidt. Diagonal extraction makes every
coordinate converge. Bessel's inequality bounds the squared sum of
the limits, defining a Hilbert vector, and approximation by finite basis
sums proves weak convergence. A compact operator sends that subsequence
to a strongly convergent subsequence with limit equal to its value at
the weak limit. This gives the minimizing-sequence step written in §4.
Stationarity of the minimum under real and imaginary variations gives
the eigenvector equation. Compactness rules out infinitely many mutually
orthogonal eigenvectors whose eigenvalues have magnitude bounded below.
Thus the finite cutoff and nonnegative complement arguments in §§4,8
need no separate full spectral theorem. Diagonalization of the finite
dimensional self-adjoint restriction gives the displayed finite bases.

## D. Smooth distributions and scope of the imports

The incident map θ↦e^{ikx·θ}|Γ is smooth into H^{1/2}(Γ) with every
fixed angular derivative. The exterior estimates above and the cutoff
construction show smoothness in both variables of the far-field kernels.
The formula T=H_{R,0}*W makes evaluation of Te a bounded functional of
e, uniformly together with every fixed angular derivative. Its adjoint
extension at δ_d is therefore exactly W*p. Every distributional identity
used in §3 can alternatively be obtained by the mass-one smooth cap
sequence and these bounded maps; no delta is an L² vector and no bound
on the caps' L² norm is required.

The AG2020 source register and the XXZ2017v1 normalization/reciprocity
check accompany this addendum in the submitted proof. The latter's
reciprocity identity is supplementary only. Its single-wave uniqueness
claim for other data models is not imported. The arXiv theorem search
was repeated using complete sound-soft factorization/coercivity and
exterior-DtN statements: the former returned 1709.07878 with an index
number different from the printed numbering; the latter returned unrelated
theorems. Exact theorem numbers used here come from the inspected texts.
The arXiv primary page still lists only v1 for 1709.07878. An AG2020 DOI
open failed; its archived published original remains the mathematical
source. A targeted corrigendum search returned a correction to the distinct
2018 Griesmaier–Harrach *medium* paper, not a correction identified for
the AG2020 obstacle result. This is a targeted check, not an exhaustive
claim about the literature.

No import supplies source separation at the prescribed d. In particular,
no trace theorem, spectral tail result, or auxiliary mathematical Herglotz
test changes the single measured column or discards a real-frequency zero
mode. The proposition remains conditional on a hypothetical matching pair
where it says so, and contains no realization or general uniqueness claim.

---

## Fact f240adcc527d81d1 — complete proof

# Full proof: unmatched jets at the same planar third angles

The statement and definitions are in unmatched_third_angle_statement_v2.md.
The proof is self-contained relative to the three standard PDE inputs
recorded below. The accepted fact 9f9202935386ed39 is a scope and technique
comparison; its matched-jet hypotheses are not assumed in the new argument.
No stronger statement is imported from an unprinted part of that fact.

## 1. Standard inputs and finite boundary order

The three external results actually used have the following exact
specializations. Full bibliographic identifiers, original locations and
reading evidence are in unmatched_third_angle_source_register_v1.md.

1. CWGLS2012, Lemmas 2.5 and 2.7: an outgoing Helmholtz solution outside
   a ball has uniform far-field asymptotics; if its squared absolute
   value has integral tending to zero on expanding spheres, it vanishes
   in that exterior. We use this only outside a ball containing both
   obstacles. Equal FF4 fields make their outgoing difference \(O(r^{-2})\).
2. HunterPDE2, Theorem 2.10 and Corollary 2.11: harmonic functions are
   real analytic in their open domain, and equality of all derivatives
   at one point of a connected domain forces equality throughout.
   For a real Helmholtz solution \(u\), \(e^{kt}u(z)\) is harmonic in
   one more variable; this yields interior continuation.
3. HunterPDE4, Theorems 4.28 and 4.31: for every integer \(r\geq0\),
   a weak zero-Dirichlet \(H^1_0\) solution of \(-\Delta u=f\) on a
   bounded \(C^{r+2}\) domain, with \(f\in H^r\), belongs to \(H^{r+2}\);
   the estimate includes \(\|u\|_{L^2}\). The interior version holds
   on compact subdomains. Truncate an actual exterior field beyond
   a containing ball, subtract a smooth lift of the artificial
   outer trace, and bootstrap \(f=k^2u\) plus the smooth lift terms.
   This gives smoothness at each original smooth wall for an already
   existing field. No invertibility at an interior eigenvalue is used.

We now prove, inside this draft, the required boundary finite-order
claim. Let \(v\) be a real harmonic function in a smooth one-sided graph
domain \(\Omega=\{z_n>f(z')\}\) near zero, smooth to and zero on the graph,
and nonzero on every interior open set. Normalize \(f(0)=Df(0)=0\) and
choose a bound \(|D^2f|\leq M\). For an interior center \(y\), radius \(t\),
and \(Z=z-y\), put \(w=t^2-|Z|^2\), and integrate on
\(\Omega\cap B_t(y)\):
\[
H_y(t)=\int v^2w,\qquad I_y(t)=\int|\nabla v|^2w^2,\qquad
J_y(t)=\int(Z\cdot\nabla v)^2w.
\]
The divergence theorem, using the zero graph trace and zero spherical
weight, gives
\[
 I_y=4\int v(Z\cdot\nabla v)w,\qquad
 H_y'=\frac{n+2}{t}H_y+\frac{I_y}{2t}.
\]
For the first identity integrate \(\operatorname{div}(v\nabla v\,w^2)\).
For the second integrate \(\operatorname{div}(Zv^2w)\) and differentiate
the weight defining \(H_y\). The weighted Rellich identity is
\[
 tI_y'=(n+2)I_y+8J_y+B_y,\qquad
 B_y=\int_{\partial\Omega\cap B_t(y)}
                   (Z\cdot\nu)|\nabla v|^2w^2.
\]
Indeed
\(\operatorname{div}(|\nabla v|^2Z-2(Z\cdot\nabla v)\nabla v)
=(n-2)|\nabla v|^2\). Its vector field has outward graph trace
\(-(Z\cdot\nu)|\nabla v|^2\), because the boundary gradient is normal.
Integrating against \(w^2\) yields the stated sign and coefficient.
Cauchy--Schwarz gives \(I_y^2\leq16H_yJ_y\). Thus, where
\(Z\cdot\nu\geq0\), the quotient \(I_y/H_y\) is nondecreasing,
and \(\log H_y(t)\) is convex as a function of \(\log t\).
These identities hold for regular radii and then in integrated form
by absolute continuity.

Choose \(A>M+1\). For small \(r>0\), set \(a_0=Ar^2\) and
\(y=a_0e_n\). At graph points in \(B_r(0)\),
\[
(z-y)\cdot\nu
=\frac{z'\cdot Df(z')-f(z')+a_0}{\sqrt{1+|Df(z')|^2}}\geq0,
\]
since \(|z'\cdot Df-f|\leq M|z'|^2/2\). Define
\[
G(r)=\int_{\Omega\cap B_r(0)}v^2(r^2-|z|^2).
\]
Comparing the positive parts of the two spherical weights gives, at
\(t_1=r/4-a_0,\ t_2=r/2+a_0,\ t_3=r-a_0\),
\[
H_y(t_1)\leq G(r/4),\quad H_y(t_2)\geq G(r/2),\quad
H_y(t_3)\leq G(r).
\]
For example
\((t^2-|z-y|^2)_+\leq((t+a_0)^2-|z|^2)_+\);
interchanging centers gives the other comparison. Convexity implies
\[
\log\frac{G(r/2)}{G(r/4)}
\leq\frac{\log[(1/2+Ar)/(1/4-Ar)]}
          {\log[(1-Ar)/(1/2+Ar)]}
       \log\frac{G(r)}{G(r/2)}.
\]
The displayed factor is at most \(1+CAr\) for all sufficiently small
\(r\), since its value at zero is one and it is smooth there. On
\(r_j=2^{-j}r_0\) its multiplicative accumulation is bounded:
\(\prod_j(1+CAr_j)\leq\exp(CA\sum_jr_j)<\infty\).
The successive logarithmic ratios of \(G\) are therefore bounded,
so \(G(r)\geq c r^N\) for some finite \(N\) and \(c>0\);
monotonicity of \(G\) extends this from dyadic radii to all small radii.
An infinite Taylor-order zero would instead imply
\(G(r)=O(r^{2q+n+2})\) for every integer \(q\), a contradiction.
The harmonic lift \(e^{kt}u(z)\) proves the corresponding assertion for
real Helmholtz solutions at a smooth zero-Dirichlet wall in dimension
three. A zero full jet of \(u\) gives a zero full jet of its lift.

## 2. The physical common jets

Assume \(F_1=F_2\). The first standard input gives \(U_1=U_2\) outside
a containing ball, and the second gives equality on the connected set
\(E\). Near a transverse point of \(C\), the two local defining
functions straighten the walls, and the intersection of their two
exterior sides is a connected quadrant. Since the point is exposed,
that sufficiently small quadrant lies in \(E\). Own-wall regularity
then gives equality of the complete one-sided derivative limits on
\(C\). Both original zero-wall identities apply to that common jet.
We never continue equality into a hidden common-fluid component.

For every real constant \(\theta\),
\[
\operatorname{Im}(e^{-i\theta}U_j(rd))
             =\sin(kr-\theta)+O(r^{-1}).
\]
Choosing a sequence on which the sine is one proves that this real
solution is nonzero. Interior continuation makes it nonzero on every
interior open subset of the connected \(G_j\). Every nontrivial real
linear combination of the two physical phase components is a nonzero
multiple of such a solution. The finite-order claim consequently
applies to all of them.

For the complex jet, or any of these real jets, there is a least normal
Taylor section not identically zero on \(C\). Otherwise all its normal
derivatives, and hence all their \(s\)-derivatives, vanish on the loop,
contradicting finite boundary order. This argument permits pointwise
normal order to vary. Smooth extensions merely name the Taylor
coefficients; no extension is asserted to solve the PDE in material.

## 3. Tube operator and the two nonresonant sections

Put \(t=\gamma'\). The planar frame satisfies
\(t'=-Ke,\ e'=Kt,\ b'=0\), so \(X_s=(1+Kx)t\).
For a sufficiently small tube \(h=1+Kx>0\), the metric is
\(\operatorname{diag}(h^2,1,1)\), and
\[
\Delta u=u_{xx}+u_{yy}+(K/h)u_x+h^{-1}\partial_s(h^{-1}u_s).
\]
The substitution \(w=h^{1/2}u\) gives exactly
\[
\Delta_{xy}w+h^{-2}w_{ss}-2h_sh^{-3}w_s
+\left[k^2+\frac{K^2}{4h^2}
       +\frac{5h_s^2}{4h^4}-\frac{h_{ss}}{2h^3}\right]w=0.       \tag{1}
\]
For verification, the normal derivatives contribute
\(h^{-1/2}(w_{xx}+K^2w/(4h^2))\); the two longitudinal differentiations
give the other displayed terms. Equation (1) holds for the actual
one-sided jets by derivative limits. Multiplication by \(h^{1/2}\)
preserves zero-wall identities and whether the full jet is zero.

Define \(H_r=\operatorname{Im}(x+iy)^r\) and
\(C_r=\operatorname{Re}(x+iy)^r\). Let \(m\) be the least nonzero
normal degree. The lowest equation is \(\Delta_{xy}W_m=0\);
the tangent-ray traces vanish. Degree zero vanishes, the first ray
kills the \(C_m\) coefficient, and the other ray requires
\(\sin(m\alpha)=0\). Thus \(m\in3\mathbb N\) and \(W_m=aH_m\).
Set
\[
\ell_1=(1,0),\ \ell_2=(\cos\alpha,\sin\alpha),\quad
n_1=(0,1),\ n_2=(-\sin\alpha,\cos\alpha),\quad
\sigma=\cos(m\alpha),\quad \sigma_1=1,\ \sigma_2=\sigma .
\]
The algebra below uses
\(\cos\alpha=-\eta/2,\ \cos(2\alpha)=-1/2,\
\sin(2\alpha)=-\eta\zeta\).
Write
\[
f_j=\tfrac12c_j\rho^2+\tfrac16\beta_j\rho^3
                         +\tfrac1{24}\lambda_j\rho^4+O(\rho^5).
\]

There is no degree-raising-one term in (1). Consequently
\(\Delta_{xy}W_{m+1}=0\). The required ray values are
\(-mc_ja\sigma_j/2\); the two-ray trace map is nonsingular at
degree \(m+1\). Therefore
\[
W_{m+1}=aS,\qquad
S=-\frac m2(c_1C_{m+1}+R_1H_{m+1}).                           \tag{2}
\]
In particular
\[
S(\ell_j)=-\frac m2c_j\sigma_j,\quad
\partial_{n_j}S(\ell_j)=-\frac{m(m+1)}2R_j\sigma_j,\quad
S(\ell_2)-\eta\sigma S(\ell_1)=-\frac{m\sigma\zeta}2\delta.    \tag{3}
\]
The last term is not set to zero.

Put \(V=K^2/4+k^2\) and \(J=a''+Va\). At the next degree,
\(\Delta_{xy}W_{m+2}=-JH_m\). Since
\(\Delta_{xy}(r^2H_m)=4(m+1)H_m\), with \(r^2=x^2+y^2\),
\[
W_{m+2}=-\frac{Jr^2H_m}{4(m+1)}+aT.                          \tag{4}
\]
Here \(T\) is the harmonic polynomial of degree \(m+2\) with ray values
\(t_1,\sigma t_2\), where
\[
t_j=-\frac m6\beta_j+\frac{m(m+1)}4c_jR_j.
\]
The second normal derivative of \(H_m\) is zero at either ray;
the radial particular solution in (4) also has zero ray values.
These facts and the first shift of (2) give the displayed \(t_j\).
Since \(\sin((m+2)\alpha)\ne0\), no homogeneous freedom is omitted.
More explicitly,
\[
\begin{gathered}
T=t_1C_{m+2}+T_1H_{m+2},\\
T_1=-\eta(t_2+t_1/2)/\zeta,\qquad
T_2=\eta(t_1+t_2/2)/\zeta,\\
\partial_{n_1}T(\ell_1)=(m+2)T_1,\qquad
\partial_{n_2}T(\ell_2)=(m+2)\sigma T_2.                      \tag{5}
\end{gathered}
\]
The \(s\)-dependence of all wall coefficients is retained in (2)--(5).

## 4. Full first resonant residual

Define
\[
B=Ka''+K'a'+(K^3+K'')a/4.
\]
The degree-\((m+1)\) part of (1) gives
\[
\Delta_{xy}W_{m+3}=2BxH_m-(aS)''-VaS.                       \tag{6}
\]
Specifically, the normal-degree-one corrections of \(h^{-2}\),
\(-2h_sh^{-3}\), and the potential in (1) are respectively
\(-2Kx\), \(-2K'x\), and \(-(K^3+K'')x/2\).
The \(h_s^2\) term has degree two; the equation at this degree cannot
involve \(W_{m+2}\), since the other terms preserve or raise degree.
Thus there are no omitted longitudinal derivatives of \(T\).

A particular solution is
\[
\mathcal P=B\left[\frac{r^2H_{m+1}}{4(m+2)}
                  +\frac{r^4H_{m-1}}{8(m+1)}\right]
            -\frac{r^2((aS)''+VaS)}{4(m+2)}.                \tag{7}
\]
Its Laplacian is (6), using
\(2xH_m=H_{m+1}+r^2H_{m-1}\),
\(\Delta(r^2H_{m+1})=4(m+2)H_{m+1}\), and
\(\Delta(r^4H_{m-1})=8(m+1)r^2H_{m-1}\).
Taking the resonant difference of its ray values, (3) gives
\[
\frac{\mathcal P(\ell_2)-\eta\sigma\mathcal P(\ell_1)}{\sigma}
=\frac{m\zeta B}{8(m+1)(m+2)}
 +\frac{m\zeta}{8(m+2)}
                         [(\delta a)''+V\delta a].          \tag{8}
\]
The second summand contains all derivatives of the unmatched second
jets from the longitudinal term. In particular it includes
\(\delta a'',2\delta'a',\delta''a\), and \(V\delta a\).

Let \(b_j\) be the value required of \(W_{m+3}(\ell_j)\) by the original
wall. The entire degree-\((m+3)\) graph substitution is
\[
\begin{aligned}
b_j={}&-\frac{\lambda_j}{24}am\sigma_j
       -\frac{\beta_j}{6}a\partial_{n_j}S(\ell_j)
       -\frac{c_j}{2}\partial_{n_j}W_{m+2}(\ell_j)\\
     &-\frac{c_j^2}{8}a\partial_{n_j}^2S(\ell_j)
       -\frac{c_j^3}{48}a\partial_{n_j}^3H_m(\ell_j).         \tag{9}
\end{aligned}
\]
The possible \(c_j\beta_j\) term from the second shift of \(W_m\)
vanishes because \(\partial_{n_j}^2H_m(\ell_j)=0\).
The other possibilities are: a fourth-jet first shift of \(W_m\);
a cubic first shift and quadratic second shift of \(W_{m+1}\);
a quadratic first shift of \(W_{m+2}\); and a quadratic-cubed third
shift of \(W_m\). Further shifts have higher degree. Thus (9) exhausts
the graph terms.

Harmonicity and homogeneity give
\[
\partial_{n_j}^2S(\ell_j)
       =\frac{m^2(m+1)}2c_j\sigma_j,\qquad
\partial_{n_j}^3H_m(\ell_j)
       =-m(m-1)(m-2)\sigma_j.
\]
Using (4)--(5) in (9) yields the explicit individual values
\[
\frac{b_j}{\sigma_j}
=-\frac{m\lambda_j}{24}a
 +\frac{m(m+1)}{12}\beta_jR_j a
 +\frac{mc_j}{8(m+1)}J
 -\frac{m+2}{2}c_jT_j a
 -\frac{m(m^2+3m-1)}{24}c_j^3a.                             \tag{10}
\]
The third summand, which comes from the radial particular solution,
does not cancel under unmatched jets.

For a transparent simplification define, in this calculation only,
\[
E_\beta=\beta_2R_2-\eta\beta_1R_1,\quad
E_3=c_2^3-\eta c_1^3,\quad
F=\eta c_1R_1^2-c_2R_2^2,\quad
\Delta\lambda=\lambda_2-\eta\lambda_1.
\]
Equation (5) and the definitions of \(R_j\) give
\[
c_2T_2-\eta c_1T_1
=\eta R_1t_1-R_2t_2
=\frac m6E_\beta+\frac{m(m+1)}4F,\qquad 3F=-E_3.            \tag{11}
\]
For the last equality, multiply \(F\) by \(\zeta^2=3/4\) and expand:
\[
\eta c_1(c_2+\eta c_1/2)^2
 -c_2(\eta c_2/2+c_1)^2=(\eta c_1^3-c_2^3)/4.
\]
Subtracting \(\eta\) times the first value in (10) from the second,
and then inserting (11), gives
\[
\frac{b_2-\eta\sigma b_1}{\sigma}
 =\frac{m\zeta\delta}{8(m+1)}J-\frac m{24}\Lambda a.         \tag{12}
\]
For completeness, the \(E_\beta\) coefficient is
\(m(m+1)/12-m(m+2)/12=-m/12\).
The \(E_3\) coefficient is
\[
\frac{m(m+1)(m+2)}{24}
 -\frac{m(m^2+3m-1)}{24}=\frac m8 .
\]
Thus the apparent higher powers of \(m\) in the geometric substitution
cancel for arbitrary \(c_1,c_2\), not only for matched jets.

A harmonic correction to (7) has the form
\(b_C(s)C_{m+3}+b_H(s)H_{m+3}\). Since
\(\cos((m+3)\alpha)=\eta\sigma\) and its sine is zero,
both required ray values can be attained if and only if (8) equals
(12). The cosine coefficient is then fixed by the first ray; \(b_H\)
is arbitrary at this degree. Multiplication by
\(8(m+1)(m+2)/(m\zeta)\) gives
\[
B+(m+1)[(\delta a)''+V\delta a]
       -(m+2)\delta(a''+Va)+g_m\Lambda a=0.
\]
Expansion is exactly (S2). This proves the arbitrary-jet residual,
including the restored \(-k^2\delta\) term, both derivatives of
\(\delta\), all cubic and fourth-jet graph terms, and the remaining
resonant freedom.

## 5. Degeneracy and the precise common-weight issue

The residual (S2) is scalar and of order at most two for every
\(m\in3\mathbb N\). It is a regular second-order equation on each open
set where \(P\ne0\); no coupled amplitude is missing at this first
resonance. The free coefficient of \(H_{m+3}\) does not enter (S2).
Subsequent resonances may couple it to \(a\); this proof makes no claim
that the full space of germs is finite dimensional.

At a zero of \(P\), the undivided identity remains valid, but a
regular scalar Sturm equation cannot be inferred. Its pointwise
constraint is
\[
[K'+2(m+1)\delta']a'
 +\left[K''/4-k^2\delta+(m+1)\delta''+g_m\Lambda\right]a=0 .
\]
If the first displayed coefficient also vanishes, this becomes
algebraic; if the zeroth coefficient vanishes as well, it imposes no
pointwise condition at that point. In particular, on an open arc
where \(P\equiv0\), one has \(\delta=K\) and the complete residual is
\[
(2m+3)K'a'
 +[(m+5/4)K''-k^2K+g_m\Lambda]a=0.                         \tag{13}
\]
On a constant-curvature part of such an arc it is algebraic. For a
fixed degree its scalar coefficient can also vanish, for example
at the algebraic values \(\Lambda=k^2K/g_m\). This last observation
is a minimal operator test; it does not assert realizability of an
equal-data obstacle or an arbitrary amplitude by a physical field.
It shows exactly why retaining only the old positive curvature \(K\)
does not guarantee an order-two amplitude equation after matching is
removed.

Even if \(P>0\), a common scalar multiplier on the original amplitudes
is not automatic. To turn (S2) into divergence form by multiplying it
by a positive smooth function \(\mu\), one needs
\[
(\mu P)'=\mu[K'+2(m+1)\delta'],
\quad\text{or}\quad \frac{\mu'}{\mu}=(2m+3)\frac{\delta'}P.    \tag{14}
\]
The same \(\mu\) can satisfy this for two distinct degrees only if
\(\delta'\equiv0\); conversely constant \(\delta\) makes (S2) directly
self-adjoint, with \(\mu=1\). Thus the first failed implication in a
literal reuse of the old common multiplier is structural, and its
precise repair permits any constant mismatch, not only zero mismatch.

There is also a broader periodic conjugation. Suppose \(P>0\) and
\(I=0\). Put
\[
\phi'=\delta'/P,\qquad \phi(0)=0,\qquad \nu_m=m+3/2,\qquad
b_m=e^{\nu_m\phi}a .
\]
The zero-period condition makes the positive change of amplitude
periodic for every \(m\). Since
\(K'+2(m+1)\delta'=P'+2\nu_m\delta'\), substitution into (S2) gives
\[
(P b_m')'
 +\left[\frac{PK^2+P''-\delta''}{4}-k^2\delta
          -\frac{(\delta')^2}{4P}
          +g_m\left(\Lambda-\frac{3\zeta(\delta')^2}{P}\right)
   \right]b_m=0.                                         \tag{15}
\]
To check every degree-dependent term: the conjugation subtracts
\(\nu_m\delta''+\nu_m^2(\delta')^2/P\) from the zeroth coefficient.
Use \(K''=P''+\delta''\) and
\(\nu_m^2=(m+1)(m+2)+1/4=3\zeta g_m+1/4\).
These identities give (15) with no degree-dependent remainder.
The further, degree-independent substitution \(A_m=\sqrt P\,b_m\)
gives exactly (S5). Expanding \((P b_m')'\) introduces
\(-(\log P)''/2-(\log P)'^2/4\); its combination with \(P''/(4P)\)
is \(-(\log P)''/4\), giving the stated \(Q_*\).

There is consequently a common positive leading coefficient \(P\)
and a common periodic domain for all \(b_m\), and a common unit
Sturm weight for all \(A_m\). The preliminary change from \(a\) to
\(b_m\) is degree dependent in general. We do not call it a common
multiplier on the original amplitudes. In the constant-mismatch
subclass it is the identity and \(\sqrt P\) is common in the literal
sense as well.

The drift-period condition is explicit and not equivalent to matching:
constant \(\delta\ne0\) satisfies it. Another geometric family is
\(\delta=\varepsilon K\) for a real constant \(\varepsilon<1\);
then \(\phi=\varepsilon(1-\varepsilon)^{-1}\log(K/K(0))\).
The sign and upper bounds in (S4) must still be checked.
If \(I\ne0\), the same local algebra produces
\[
(A_m(L),A_m'(L))=e^{\nu_m I}(A_m(0),A_m'(0)),
\]
not periodic boundary values. A Wronskian between degrees \(m,n\)
then has multiplier \(e^{(m+n+3)I}\), so its full-period integral
cannot be set to zero in the argument below. This is a specific
failure of that comparison, not a proof that no other method can
handle nonzero drift period. For \(P<0\) of constant sign, the
local conjugation uses \(\sqrt{|P|}\) and \(\log|P|\); our positive
class is not asserted for this sign without new potential bounds.

## 6. Comparison for all leading degrees and the actual-source contradiction

Assume (S4), and put \(\mu_0=(2\pi/L)^2\). Each potential
\[
V_m=Q_*+g_m\Lambda_*/P
\]
is strictly below \(\mu_0\), with an upper gap independent of \(m\).
Let \(A\) be a nonzero real periodic solution at one degree.
If \(A=A'=0\) at a point, the first-order integral formulation
implies that the solution is zero; hence all zeros are simple.
To prove this uniqueness assertion, write
\((A,A')(s)=\int_{s_0}^s(A',-V_mA)\,dt\) with zero initial value,
taking the supremum on an interval with length times the coefficient
bound less than one, and then covering the period by such intervals.
Zeros cannot accumulate, since an accumulation would give a double
zero. A periodic function with simple zeros has at least two, so
one consecutive nodal interval has length \(\ell\leq L/2\).
On that interval,
\[
\int |A'|^2=\int V_m A^2<\mu_0\int A^2.
\]
The opposite inequality follows from
\[
\int_0^\ell\left[A'^2-(\pi/\ell)^2A^2\right]
=\int_0^\ell\sin^2(\pi t/\ell)
       \left[\left(\frac{A}{\sin(\pi t/\ell)}\right)'\right]^2
\geq0.
\]
The quotient extends smoothly at each endpoint because \(A\)
vanishes there; the boundary term in this identity is zero.
Since \((\pi/\ell)^2\geq\mu_0\), there is a contradiction.
Every nonzero real periodic solution is therefore of one sign.

Two independent real periodic solutions would admit a nonzero
linear combination vanishing at a fixed point. Thus every real
periodic kernel has dimension at most one. A nonzero complex
periodic solution is a complex constant times a positive real
generator, since its real and imaginary parts lie in that kernel.
All amplitude changes used here are real, positive and periodic;
the same constant-phase conclusion holds for the original \(a\).

If \(\Lambda_*\equiv0\), any hypothetical nonzero kernel has a positive
real generator \(A\). Divide \(A''+Q_*A=0\) by \(A\) and integrate:
\[
\int_0^LQ_*\,ds=-\int_0^L[(\log A)']^2\,ds\leq0,
\]
contrary to (S4). Hence no degree is allowed in this case.
If \(\Lambda_*\leq0\) is not identically zero, and two distinct
degrees \(m<n\) have positive generators \(A_m,A_n\), then
\[
(A_m'A_n-A_mA_n')'
=(g_n-g_m)(\Lambda_*/P)A_mA_n.
\]
The integral on the left over the circle is zero. The right integral
is strictly negative: \(g_n>g_m\), both generators and \(P\) are
positive, and a continuous nonzero nonpositive \(\Lambda_*\) is
negative on a nonempty open interval. This contradiction proves
that at most one degree has a nonzero periodic kernel.

Under hypothetical equality of the physical far fields, the least
section has \(a\ne0\) and thus constant phase. Choose a real constant
\(\theta\) making \(e^{-i\theta}a\) real. The actual solution
\(v_j=\operatorname{Im}(e^{-i\theta}U_j)\) has all normal sections
through degree \(m\) zero. It is nevertheless nonzero by the plane
asymptotics in Section 2. Finite boundary order gives it a least
nonzero section at some \(n>m\) on the loop. Applying Sections 3--5
to this actual common real jet yields a nonzero periodic kernel at
\(n\). This contradicts the all-degree comparison just proved.
Consequently the complete complex far fields cannot agree.

This is the actual-source use, rather than a hypothesis about an
arbitrary local real solution. If \(\nu_j\) is the normal from \(D_j\)
to \(G_j\), write \(\nu_j|_C=\epsilon_jn_j\), with
\(\epsilon_j\in\{1,-1\}\), and regard \(n_j\) here as the corresponding
Euclidean normal-frame vector. The actual source
\(q_j=\partial_{\nu_j}U_j\) has, on the wall fiber, leading coefficient
\[
q_j(s,\rho)=\epsilon_jm\sigma_j a(s)\rho^{m-1}+O(\rho^m).
\]
Indeed \(h^{-1/2}=1+O(\rho)\), the normal differs from
\(\epsilon_jn_j\) by \(O(\rho)\), and the remaining derivatives
produce only higher orders. These sources are never freely assigned,
truncated, or replaced by independent illuminations.

## 7. Constant mismatch, actual geometric perturbations, and uniformity

For constant \(\delta=\varepsilon\), the transformation is
\(A_m=\sqrt{K-\varepsilon}\,a\), independent of degree, and
\[
Q_\varepsilon=\frac14[K^2-(\log(K-\varepsilon))'']
                         -\frac{k^2\varepsilon}{K-\varepsilon}.
\]
If \(\varepsilon\leq0\), its integral is strictly positive, because
the logarithmic second derivative integrates to zero and
\(K^2/4-k^2\varepsilon/(K-\varepsilon)>0\).
The other conditions are precisely \(Q_\varepsilon<\mu_0\) and
\(\Lambda\leq0\). At \(\varepsilon=0\), \(R_1=\eta\sqrt3c_1\),
\(R_2=-\sqrt3c_1\), and \(c_2^3-\eta c_1^3=0\), so both the
statement and the full equation reduce to the matched-jet fact.

Now fix any original pair satisfying that matched geometry and
the strict bound \(\Lambda_0<0\) everywhere. We construct an actual
family of original domains with constant nonzero mismatch. In the
tube put
\[
\rho_2=\ell_2\cdot(x,y),\qquad d_1(s,x,y)=y-f_1(s,x).
\]
Choose a smooth cutoff \(\chi\) supported inside the tube and equal
to one near the compact loop. Extend by zero outside the tube the
Euclidean vector field
\[
\mathcal V(X(s,x,y))
=\tfrac12\chi(s,x,y)\rho_2d_1(s,x,y)
                    [-\sin\alpha\,e(s)+\cos\alpha\,b].
\]
Set \(\Phi_\varepsilon(z)=z+\varepsilon\mathcal V(z)\).
The vector field is smooth and compactly supported, with bounded
derivative. For sufficiently small \(|\varepsilon|\),
\(\|\varepsilon D\mathcal V\|_\infty<1\); hence
\[
|\Phi_\varepsilon(z)-\Phi_\varepsilon(w)|
\geq(1-\|\varepsilon D\mathcal V\|_\infty)|z-w|.
\]
For any target \(y\), the iteration
\(z_{r+1}=y-\varepsilon\mathcal V(z_r)\) converges geometrically
to the unique preimage. The derivative is invertible everywhere,
and local differentiation of its inverse gives a smooth inverse.
Thus \(\Phi_\varepsilon\) is a global smooth diffeomorphism, equal
to the identity outside a compact set. The same holds for the
entire path \(\Phi_{t\varepsilon}\), \(0\leq t\leq1\).

The field vanishes pointwise on \(\Gamma_1\), and is of normal order
two on \(C\); hence it fixes \(\Gamma_1\), \(C\), and the full first
derivative at \(C\). It also maps \(D_1\) to itself: an interior
point cannot cross the fixed boundary during the path of injective
maps, since a fixed boundary point already has itself as its unique
preimage. The new pair is consequently
\((D_1,\Phi_\varepsilon(D_2))=\Phi_\varepsilon(D_1,D_2)\).
All material and exterior connectivity, complete-boundary
connectivity, common-fluid components, and exposure are carried by
this homeomorphism; it fixes infinity and the loop.

In tube coordinates the map keeps \(s\) and \(\rho_2\) fixed and
adds a multiple of \(n_2\). On \(\Gamma_2\), near the loop,
\[
\begin{split}
f_{2,\varepsilon}(s,\rho)=f_2(s,\rho)
 +\frac{\varepsilon}{2}\rho\{
 \zeta\rho+\cos\alpha\,f_2(s,\rho)
 -f_1(s,\cos\alpha\,\rho-\zeta f_2(s,\rho))\}.
\end{split}                                                   \tag{16}
\]
The braces equal \(\zeta\rho+O(\rho^2)\). Thus
\[
c_{2,\varepsilon}=c_2+\zeta\varepsilon,\qquad
c_{1,\varepsilon}=c_1,\qquad \delta_\varepsilon=\varepsilon
\]
exactly. The third and fourth jets vary smoothly with
\(\varepsilon\). The curve and \(K\) do not change. Therefore
\(\Lambda_\varepsilon\to\Lambda_0\) and
\(Q_\varepsilon\to Q_0\) uniformly as \(\varepsilon\to0\).

Let \(\kappa_0=\min K>0\),
\(q_0=\mu_0-\max Q_0>0\), and
\(\lambda_0=-\max\Lambda_0>0\).
Choose one sufficiently small \(\varepsilon_0>0\) such that, for
every \(|\varepsilon|<\varepsilon_0\),
\[
K-\varepsilon\geq\kappa_0/2,\quad
Q_\varepsilon\leq\mu_0-q_0/2,\quad
\Lambda_\varepsilon\leq-\lambda_0/2,\quad
\int Q_\varepsilon>0,
\]
and the diffeomorphism condition holds. The positive integral at
zero is \(\frac14\int K^2\), so continuity supplies its margin.
This single choice is independent of the resonant degree. In fact
for every \(m\in3\mathbb N\),
\[
Q_\varepsilon+g_m\Lambda_\varepsilon/(K-\varepsilon)
                         \leq\mu_0-q_0/2,
\]
and the difference of potentials at \(n>m\) is strictly negative
everywhere. These exact signs, rather than a finite-degree
perturbation estimate, prove the uniform all-order comparison.
For every nonzero \(\varepsilon\) in this interval the new pair
violates second-jet matching and is excluded by the new theorem.

This is a geometric stability proof for actual original obstacles.
No Helmholtz solution is transported through the nonisometric
diffeomorphism; the theorem is applied to the actual scattering
fields of each resulting pair, with the same fixed \(k,d,p\).

### Circular loops: arbitrary variable mismatch and an open function class

If \(K=K_0\) is constant and \(P=K_0-\delta>0\), then
\(\delta'/P=-(\log P)'\), so \(I=0\) for every smooth periodic
\(\delta\). Moreover
\[
(\log P)''=-\delta''/P-(\delta'/P)^2.
\]
Consequently the derivative terms in \(Q_*\) cancel exactly, and
\[
Q_*=\frac{K_0^2}{4}-\frac{k^2\delta}{P},\qquad
\phi=-\log(P/P(0)),\qquad
A_m=P^{-(m+1)}a
\]
up to a positive degree-dependent constant. The sign coefficient is
still \(\Lambda_*=\Lambda-3\zeta(\delta')^2/P\). Thus the sufficient
circle conditions printed in the statement follow from (S4), because
\((2\pi/L)^2=K_0^2\) and a positive \(Q_*\) has positive integral.
As a direct algebra check, substitute \(a=P^{m+1}A_m\) into (S2)
with constant \(K_0\). Its \(A_m'\) and \(P''\) terms cancel;
the remaining derivative potential is
\(-(m+1)(m+2)(P'/P)^2\), which is precisely
\(-3\zeta g_m(\delta'/P)^2\).

The geometric map (16) also works with any smooth periodic function
\(\varepsilon(s)\) in place of the constant \(\varepsilon\):
define the displacement itself with the factor \(\varepsilon(s)/2\).
Its derivative is bounded by a fixed constant times
\(\|\varepsilon\|_{C^1}\), so the same injectivity, surjectivity,
fixed-wall, and topological arguments hold throughout a sufficiently
small \(C^1\)-ball. The exact mismatch is
\(\delta_\varepsilon(s)=\varepsilon(s)\); the changes in the third
and fourth fiber derivatives depend on the values of \(\varepsilon\),
not its longitudinal derivatives, as follows directly from (16).
Thus \(\Lambda_\varepsilon\to\Lambda_0\) uniformly when
\(\|\varepsilon\|_\infty\to0\).

For a matched circular seed with
\(\Lambda_0\leq-\lambda_0<0\), choose the \(C^1\)-ball small enough
that the diffeomorphism conditions hold,
\(|\varepsilon|<K_0/2\),
\(|k^2\varepsilon/(K_0-\varepsilon)|<K_0^2/8\), and
\(\Lambda_\varepsilon\leq-\lambda_0/2\).
Then, simultaneously for every smooth function in that ball,
\[
K_0^2/8<Q_{*,\varepsilon}<3K_0^2/8<K_0^2,\qquad
\Lambda_{*,\varepsilon}
=\Lambda_\varepsilon-\frac{3\zeta(\varepsilon')^2}
                               {K_0-\varepsilon}
\leq-\lambda_0/2 .
\]
This controls the entire family \(Q_{*,\varepsilon}
+g_m\Lambda_{*,\varepsilon}/P\) by the same upper gap for every
\(m\), and its potentials are strictly ordered for any two degrees.
No derivative estimate with a constant growing in \(m\) is used.
Arbitrarily large higher longitudinal derivatives of a fixed smooth
\(\varepsilon\) cause no additional condition in these exact formulas.
This gives an open function class of unmatched original geometries
inside the fixed-circle, fixed-angle setting, rather than replacing
matching by another equality constraint.

## 8. Nonempty original CB coverage

Here is an explicit smooth geometric seed construction, to avoid
asserting that arbitrary formal jets are physically realizable.
It constructs legal obstacle shapes, not a same-data pair.

Choose any \(R>0\) and \(a_4>0\). In cylindrical coordinates
\((r,\vartheta,z)\), let \(h_B(r)=\sqrt{4R^2-r^2}\) for \(r<2R\).
Choose a smooth radial function \(\chi_1\) equal to one for
\(r\leq3R/2\) and zero for \(r\geq7R/4\), with values in \([0,1]\).
Put \(t_1=(1-\chi_1)h_B\) and
\[
D_1=\{r<2R,\ -h_B(r)<z<t_1(r)\}.
\]
Its upper wall is the flat disk \(z=0\) for \(r<3R/2\).

Start the second domain from the ball of radius \(2R/\sqrt3\)
centered at height \(-R/\sqrt3\). Its upper and lower graphs are
\[
h_{2,\pm}(r)=-R/\sqrt3\ \pm\sqrt{4R^2/3-r^2}.
\]
This entire ball lies in the ball of radius \(\sqrt3R<2R\),
and \(h_{2,+}\) has its unique zero at \(r=R\), with derivative
\(-\sqrt3\) there. Take \(\alpha=2\pi/3\). Near \(\rho=0\)
put \(f_2(\rho)=-a_4\rho^4/24\). The parametric curve
\[
x(\rho)=\cos\alpha\,\rho-\zeta f_2(\rho),\qquad
y(\rho)=\zeta\rho+\cos\alpha\,f_2(\rho)
\]
has \(x'(0)=\cos\alpha=-1/2\ne0\). By reducing its interval,
\(x'\) has constant sign and is bounded away from zero; integration
therefore gives a smooth inverse \(\rho(x)\).
It defines a smooth graph \(g(r)=y(\rho(r-R))\) on a small annulus
about \(r=R\), with \(g(R)=0\) and \(g'(R)=-\sqrt3\).
Both \(g\) and \(h_{2,+}\) are positive to the left of \(R\)
and negative to the right, after reducing the annulus. Choose a
smooth cutoff \(\chi_2\) supported there, equal to one near \(R\),
and with values in \([0,1]\). Define
\[
t_2=(1-\chi_2)h_{2,+}+\chi_2g,\qquad
D_2=\{r<2R/\sqrt3,\ h_{2,-}(r)<z<t_2(r)\}.
\]
Take the annulus sufficiently narrow that \(t_2>h_{2,-}\)
and the altered upper graph remains strictly inside the ball of
radius \(2R\). These conditions follow from the positive initial
gap, the initial margin \(2R-\sqrt3R\), and
\(g-h_{2,+}=O((r-R)^2)\).
The upper graph retains its unique zero at \(R\), since the two
functions interpolated have the same strict signs on either side.

The complete boundaries are smooth embedded one-sided surfaces.
The second agrees with its original sphere off the small annulus;
the first agrees with its original sphere near its equator, and
has a smooth flat disk at its top axis. The map from the ball of
radius \(2R\) which fixes \(r,\vartheta\) and sends
\[
z\longmapsto-h_B(r)
   +(z+h_B(r))\frac{t_1(r)+h_B(r)}{2h_B(r)}
\]
is a smooth diffeomorphism onto \(D_1\). It has positive vertical
derivative, is smooth in \(r^2\) at the axis, and is the identity
near the equator. For \(D_2\), the corresponding affine map on each
vertical interval keeps \(h_{2,-}\) fixed and sends \(h_{2,+}\)
to \(t_2\); it has positive derivative and is the identity away
from its annulus. Thus both materials are path connected and their
complete boundaries are connected; each is ball-like.

Both own exteriors are connected: points above their upper graphs
escape vertically upward, points below the lower graphs escape
downward, and those regions connect beyond the outer radius.
The entire second boundary has \(r<3R/2\), and lies strictly inside
the ball of radius \(2R\). Its lower wall is below zero; all its
nonpositive-height parts are inside \(D_1\) except for the circle
at height zero. Hence the two boundaries intersect only in
\(r=R,z=0\), with no coincident patch or additional contact.
The vertical columns of their union overlap and have lower end
\(-h_B\) and upper end \(\max(t_1,t_2)\) where both domains are
present. Vertical escape and connection outside \(r>2R\) prove
that their common exterior is connected.

The circle \(r=R,z=0\) is an exposed intersection curve of length
\(2\pi R\) and curvature \(1/R\). Its tube coordinates are exactly
the radial displacement \(x\) and height \(y=z\). Near it the
walls have the chosen graphs, with
\[
c_1=c_2=\beta_1=\beta_2=\lambda_1=0,\qquad \lambda_2=-a_4.
\]
Thus \(Q_0=1/(4R^2)<1/R^2=(2\pi/L)^2\) and
\(\Lambda_0=-a_4<0\). These are actual original CB seeds to
which Section 7 applies. They are not symmetric source surrogates;
the exclusion theorem uses their complete physical plane response.
Reflection across \(z=0\), followed by reversal of the second
fiber parameter, gives the angle \(\pi/3\) seed with the same
fourth fiber coefficient. The first wall remains a zero graph.
These are geometric choices made independently of any scattering
matching condition; \(k,d\) stay fixed. Away from the specified
collar the completion can be varied while preserving the strict
separations, smoothness and connectivity.
Section 7 supplies an interval of genuinely unmatched original
pairs and the all-degree estimate for that entire interval.

## 9. Exact scope and the remaining universal arrow

The proof allows arbitrary smooth second and third fiber jets in
the necessary residual, and arbitrary fifth and higher jets
throughout. The positive theorem permits unmatched second jets
under explicit conditions (S4). Its constant-mismatch subclass has
one common weight in the original amplitudes and contains stable
families of legal original CB pairs beyond the matched class.
The more general zero-period case uses a stated degree-dependent
positive change of amplitude before comparison.
For circular loops the drift condition is automatic for arbitrary
smooth mismatch with \(P>0\); the \(C^1\) perturbation class just proved
therefore has no residual equality constraint on its mismatch function.

CB topology is used in the geometric stability and coverage
statements to preserve membership of original pairs. It does not
force planarity, a third angle, \(P>0\), zero drift period, or the
potential bounds. The source contradiction uses the original
coefficient-one plane, its outgoing response, and both original
zero-wall traces. It does not assume equality in hidden fluid,
discard any original boundary, assume simple spectrum or
nonresonance, or bound the space of full germs a priori.

The first failures for arbitrary unmatched jets are now explicit:
\(P\) may vanish; even when \(P>0\), the drift period may be nonzero;
and even with zero period, the signed ordered-potential conditions
need not hold. These are operator and comparison obstructions,
not unexpanded residual terms. No conclusion is claimed that
CB forces any of them to fail or to hold. The universal arrow
from arbitrary original same-data X pairs to an incompatible
full-source restriction remains open. This candidate removes one
equality-constrained subclass assumption; it does not close X,
N, CB, or SC. World novelty is not assessed.


# Exact source register for the unmatched-jet candidate

Worker: max2. Reading date: 2026-10-10 UTC. Execution backend: PHAROS.
This register is evidence of source use, not verification of the candidate.
The three external_refs entries are copied without alteration from
X_STANDARD_EXTERNAL_REFS.json, already attached to accepted fact
9f9202935386ed39. The new candidate re-proves its boundary finite-order
and all-order jet arguments and does not cite a stronger unprinted
statement from that fact.

## CWGLS2012

S. N. Chandler-Wilde, I. G. Graham, S. Langdon and E. A. Spence,
*Numerical-asymptotic boundary integral methods in high-frequency acoustic
scattering*, Acta Numerica 21 (2012), 89--305.
DOI: 10.1017/S0962492912000037. No arXiv identifier is used.
Primary PDF:
https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf .
The project holds the PDF and
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.txt.
This round re-read text lines 700--845, especially Lemma 2.5 on
printed p.105 and Lemma 2.7 on printed p.106 (PDF pp.17--19).

The complete specialization used is stated at the start of the proof.
The paper's exterior is the complement of a bounded Lipschitz set;
application is to the complement of a ball, not a potentially nonsmooth
union of obstacles. Its field satisfies the same real-wavenumber
Helmholtz equation and Sommerfeld condition. FF4 differs by a nonzero
normalizing factor, so zero far field is unchanged. Equal fields have
difference \(O(r^{-2})\), whose squared sphere integral tends to zero.
The source refers elsewhere for the proof of Rellich's lemma; no
independent reading of that cited textbook is claimed.

## HunterPDE2

John K. Hunter, *Notes on Partial Differential Equations*, Chapter 2,
Theorem 2.10 and Corollary 2.11, printed pp.24--25, PDF pp.7--8.
Primary author-hosted chapter:
https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf .
No arXiv identifier or unverified publication year is assigned.
This round re-read the theorem and corollary and their proofs, including
the derivative-estimate Taylor remainder and the open-and-closed
equal-jet argument. The derivative estimate immediately preceding the
theorem was also inspected. No new local PDF download is claimed.

The exact used statements appear in the proof's input list. The
domain is an open connected subset of Euclidean space; the harmonic
lift \(e^{kt}u(z)\) is harmonic because
\(\Delta_{z,t}(e^{kt}u)=e^{kt}(\Delta_z+k^2)u=0\).
Apply it to each real component on the product of \(E\), or \(G_j\),
with an interval. This yields only interior continuation, with no
analytic-wall or through-material assertion.

## HunterPDE4

John K. Hunter, same notes, Chapter 4, Theorems 4.28 and 4.31,
printed pp.114 and 116, PDF pp.26 and 28, with the boundary argument
of Theorem 4.30 on printed pp.115--116.
Primary chapter:
https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf .
No arXiv identifier or unverified year is assigned. This round read
the exact statements and the boundary flattening and difference-quotient
argument. The higher-order statements cite a textbook for a detailed
general proof; that textbook was not newly inspected.

The proof states the complete Laplacian specialization used. The
paper's divergence-form principal matrix is the identity here, which
satisfies uniform ellipticity and every coefficient smoothness
requirement. Artificial outer traces are smooth by interior regularity;
a smooth lift makes the truncated solution zero-Dirichlet. Bootstrapping
an existing solution with \(f=k^2u\) plus smooth terms gives every
boundary derivative. The estimate retains an \(L^2\) term, so no
nonresonance or inverse estimate is inferred.

## Internal arguments and comparison facts

The finite boundary-order proof, tube conjugation, harmonic polynomial
recurrences, unmatched graph substitutions, gauge, nodal-interval
inequality, Wronskian argument, and original-domain deformations are
proved inside this candidate. Their proofs are not imported from
global memory, historical R007/R033, the rational-resonance draft,
or an unprinted accepted statement.

Fact 9f9202935386ed39 was retrieved with proof and supplies the exact
matched-jet comparison scope. Its statement is recovered when
\(\delta=0\). Fact e134fee5ad2d6fa8 was recalled only as an orthogonal
scope comparison and is unused. Neither N fact is a predecessor.
The proposed payload therefore has an empty internal predecessor list.
No new literature theorem or numerical assertion was needed.
