# Complete new proof core

This text proves S(A-C). Full exact carrying texts C033 and F040 are appended in P.md, with byte bindings. Their proofs, not their historical verdicts, are used. C033 supplies finite boundary order, actual equality only on the unbounded common exterior, smooth boundary jets, and the older exposed-contact comparison used for scope. F040 supplies the full exterior variational inverse and outer trace/far-field map for a fixed actual smooth obstacle. No historical author-only ATTACK is a premise.

## 1. Actual physical jets and the least transverse order

For an admissible obstacle its total field is smooth up to each smooth wall and is analytic in the true interior of its fluid region. C033 proves these facts by smooth Dirichlet elliptic regularity and the harmonic lift, and proves Rellich equality only on E. Thus if the far fields of D1,D2 agree, their actual fields agree on E and all their limiting derivatives agree at every point of the specified exposed contact circle. Smooth extensions through the individual walls may be used to record their jets; these extensions are NOT asserted to satisfy the PDE in the solids.

The two graph sheets in A are transverse along the circle. In a small defining-function box their actual common exterior is one connected quadrant times an interval. Since each point of the circle is in boundary(E), that quadrant meets E and hence belongs to E. The limiting jets can therefore be differentiated along the entire periodic circle. Each actual zero wall trace gives zero Taylor coefficients after substitution of its graph, even if only one side of that graph is approached from E: a smooth function vanishing on a one-sided open interval has all the corresponding endpoint jets zero.

Let P_j(s,X,Y) be the homogeneous degree-j transverse Taylor polynomial of this common complex jet. Every coefficient is smooth and periodic in s. There is a least n for which P_n is not identically zero as a function of s,X,Y. Otherwise every transverse coefficient would vanish identically around the circle; its tangential derivatives would also vanish, so the full jet would be flat at every point. This contradicts C033's complete finite-boundary-order proof applied to Re U_D1, which is nonzero on every open fluid set because its actual unit-plane asymptotics are nontrivial. Thus n is finite. No uniform order bound or constant pointwise vanishing order has been assumed.

All P_j for j<n vanish identically, including their s derivatives. The lowest normal-degree PDE term gives Delta_perp P_n=0, and the two zero wall traces give P_n(0,Y)=P_n(X,0)=0. A homogeneous harmonic polynomial in two variables of degree n is a complex linear combination of Re(X+iY)^n and Im(X+iY)^n. Zero on Y=0 removes the real-power term, and zero on X=0 forces n even. The constant and linear cases cannot satisfy both zero axes nontrivially. Consequently n is even, n>=2, and

P_n=A(s)H_n, H_n=Im(X+iY)^n,

for a smooth periodic complex A not identically zero. The operations Re and Im in the definition of these polynomials refer to their real polynomial coefficients, not to the possibly complex scalar A.

## 2. The exact cylindrical operator in the rotating tube

Set theta=s/R, tau=1/R, c=cos theta, q=sin theta, xi=cX-qY, eta=qX+cY. In ordinary circle coordinates the Euclidean metric is dxi^2+deta^2+(1+xi/R)^2 ds^2. Rotating the normal coordinates as above gives

dxi^2+deta^2=(dX-tau Y ds)^2+(dY+tau X ds)^2.

The derivative in s at fixed xi,eta is partial_s-tau J, where J=-Y partial_X+X partial_Y. Also partial_xi=D_theta=c partial_X-q partial_Y. The exact Euclidean Laplacian is therefore

Delta=Delta_perp+D_theta/(R+xi)+(1+xi/R)^-2(partial_s-tau J)^2.                 (2.1)

This identity follows as well directly from the ordinary cylindrical Laplacian with radius R+xi. In particular (partial_s-tau J)xi=0, so no omitted derivative of the coefficient is hidden in the last term. The coordinates are nonsingular on a sufficiently small whole tube, with R+xi>0. For the finite geometry in B we use |(X,Y)|<3b<R.

Write zeta=X+iY and H_n=Im zeta^n. Then JH_n=n Re zeta^n, J Re zeta^n=-nH_n. The terms of degree n-1 in (Delta+k^2)U=0 give

Delta_perp P_(n+1)=-(A/R)D_theta H_n.                                        (2.2)

Set

Q_c=n/(2b)(Re zeta^(n+1)-Im zeta^(n+1)),
Q_n=Q_c-xi H_n/(2R).

Since Delta_perp(xi H_n)=2D_theta H_n, A Q_n satisfies (2.2). The degree n+1 boundary expansions give

P_(n+1)(X,0)=A n X^(n+1)/(2b),
P_(n+1)(0,Y)=-A n epsilon_n Y^(n+1)/(2b), epsilon_n=(-1)^(n/2).

They follow by inserting Y=-X^2/(2b)+O(X^3), respectively X=-Y^2/(2b)+O(Y^3), into P_n+P_(n+1). The displayed Q_n has these values because xi H_n vanishes on both axes. The difference between P_(n+1) and A Q_n is harmonic homogeneous of the odd degree n+1 and vanishes on both axes; such a polynomial is zero. Hence

P_(n+1)=A Q_n.                                                              (2.3)

## 3. The next equation and the exact resonant boundary projection

The degree n terms of the full operator (2.1), including k^2, are

Delta_perp P_(n+2)
 = A F_n-A''H_n+2tau n A' Re zeta^n+(tau^2 n^2-k^2)A H_n,                    (3.1)
F_n=-D_theta Q_c/R+H_n/(2R^2)+3xi D_theta H_n/(2R^2).                         (3.2)

To verify every term, expand (R+xi)^-1=R^-1-xi R^-2+O(r^2), apply its derivative part to P_n and P_(n+1), and use (2.3). This yields -D_theta Q_c/R+H_n/(2R^2)+3xi D_theta H_n/(2R^2). The last term of (2.1) at degree n has coefficient 1 and equals (partial_s-tau J)^2(AH_n)=A''H_n-2tau n A'Re zeta^n-tau^2 n^2 A H_n. All its further coefficient terms and all its actions on higher P_j have greater normal degree. This proves (3.1) without discarding a physical term or a tangential derivative.

On the unit quarter-circle write X=cos phi,Y=sin phi, 0<=phi<=pi/2, and p(phi)=P_(n+2)(s,cos phi,sin phi). The cubic wall terms now enter. Taylor substitution at degree n+2 gives

p(0)=A[-n(n+1)/(4b^2)-n cos theta/(4bR)-n mu2(s)],                            (3.3)
p(pi/2)=A epsilon_n[n(n+1)/(4b^2)-n sin theta/(4bR)+n mu1(s)].                 (3.4)

For completeness at Y=0,
partial_Y Q_n=-[n(n+1)/(2b)+n cos theta/(2R)]X^n,
partial_Y H_n=nX^(n-1), partial_Y^2 H_n=0.
At X=0,
partial_X Q_n=epsilon_n[n(n+1)/(2b)-n sin theta/(2R)]Y^n,
partial_X H_n=-n epsilon_nY^(n-1), partial_X^2 H_n=0.
These four substitutions prove (3.3)-(3.4). In particular the squared quadratic-displacement terms vanish exactly. Quartic and higher wall coefficients first affect the next degree and have not been assumed zero.

Let m=n+2 and psi(phi)=sin(m phi). For a homogeneous degree-m polynomial, Delta_perp restricted to r=1 is p''+m^2 p. Twice integrating by parts, with psi zero at both endpoints, gives

integral_0^(pi/2) psi(p''+m^2p)dphi
 =m p(0)-m(-1)^(m/2)p(pi/2)
 =A n(n+2)[mu1-mu2-(cos theta+sin theta)/(4bR)].                              (3.5)

The elementary trigonometric integrals are

integral psi sin(n phi)dphi=0,
integral psi cos(n phi)dphi=(n+2)/(2(n+1)).                                   (3.6)

The first is orthogonality of distinct even sine modes on [0,pi/2]. For the second use twice the product equals sin((2n+2)phi)+sin(2phi); their integrals are 1/(n+1) and 1. Thus projection removes the A'' term, the k^2 term and the tau^2 term in (3.1), but RETAINS the A' term with its sign and coefficient.

With I_n(s)=integral_0^(pi/2) psi(phi)F_n(s,cos phi,sin phi)dphi, (3.1)-(3.6) imply the exact first-order equation

tau n(n+2)/(n+1) A'
 = A{n(n+2)[mu1-mu2-(cos theta+sin theta)/(4bR)]-I_n(s)}.                     (3.7)

All coefficients are real and smooth periodic functions. Therefore A, initially only known not to vanish identically, is nowhere zero: the elementary solution formula for A'=c(s)A shows that a single zero would force A identically zero. This also resolves possible apparent changes of leading order along the curve; constancy of that order is a consequence of the equation, not an assumption.

## 4. The period calculation proves A

The mean of I_n over a whole s-period is zero. Indeed the average of D_theta Q_c is zero because Q_c is independent of s. The term proportional to H_n projects to zero by (3.6). Finally

average_s[xi D_theta H_n]
 = (1/2)(X partial_X+Y partial_Y)H_n=(n/2)H_n,

whose projection is again zero. The sine and cosine in (3.7) also have zero mean. Since A is a nonzero periodic solution of the real scalar equation (3.7), its multiplier after one period is 1 and hence

0=integral_0^(2pi R) A'/A ds
 =(n+1)/tau integral_0^(2pi R)(mu1-mu2)ds.                                   (4.1)

Equivalently solve (3.7) explicitly and note that its exponent is real; a nonzero multiple of 2pi i cannot rescue a nonzero real integral. This proves A. For constant mu1=mu and mu2=0 the multiplier is exp(2pi(n+1)mu R^2), unequal to 1 for mu!=0.

The proof used finitely many Taylor coefficients once n was chosen. No Taylor convergence, field inside a solid, or continuation from an inaccessible component has been used. The first and second graph jets ensure orthogonal contact all along this particular band, so the conclusion is not merely the older rational/constant-angle condition.

## 5. Analytic construction and its admissibility

We prove B using dimensionless parameters delta=b/R and m=mu b^2. Write x=X/b,y=Y/b. The scalar equation for T=t_mu/b is

T[(1+mT^2)^2+1]=2.                                                         (5.1)

At m=0 it has the simple root T=1, with derivative 2 in T. The ordinary one-variable implicit-function proof (solve monotonically in T near 1; differentiate the nonzero derivative) gives a real-analytic root T(m) near 1. Moreover for |m| sufficiently small the left side is strictly increasing on 0<=T<=5, because its derivative is 2+12mT^2+7m^2T^4, positive there after decreasing the parameter interval. Hence there is exactly one positive root in this range. This monotonicity will exclude extra intersections inside the tube.

The chart Phi is injective for |(X,Y)|<3b<R: cylindrical radius is positive, determines theta modulo 2pi, and then the normal rotation is invertible. All its coefficients and inverse coefficients are analytic. With p_mu as in S, its two scaled coordinates approach (-1,-1), r_mu/b approaches sqrt 2, a_mu(s)>0, and the denominator defining beta_mu is bounded below by a positive multiple of b^2. The coefficient beta_mu is a real-analytic periodic function. In scaled coordinates it tends to zero with all derivatives as (delta,m)->(0,0). Here delta=0 is only a coefficient limit used to obtain estimates; every actual obstacle has delta>0 and finite R.

Let H_mu=f1_mu-beta_mu w_mu f2. Uniformly on the compact scaled tube x^2+y^2<=9, H_mu/b^2 and its first derivatives converge to x^2+y^2+2x. The same is true for all fixed finite derivatives, although only C1 is needed for topology. In polar coordinates about (-1,0), the reference function is r_c^2-1. On, for example, 9/10<=r_c<=11/10 its radial derivative is at least 9/5. For sufficiently small delta and |m| the perturbed radial derivative remains positive, and the signs at those two radii remain negative and positive. Away from this annulus its sign remains the reference sign, by a uniform positive margin on the compact set. The implicit radial root is thus a single positive smooth periodic radial graph r_c=r_c(s,angle), and is analytic in its local charts. The negative set is its full disk interior, with no other components. It stays inside |(X,Y)|<3b, where H_mu is positive at the tube rim. This proves that D1_mu is a bounded analytic solid torus with one-sided smooth boundary. D2 has exactly the circle disk centered at (0,-b) of radius b and is also such a torus.

Each exterior is connected. In any fixed s-fiber a point outside the closed disk can be joined within that fiber's disk complement to the outer tube circle: for D1_mu use the radial-graph coordinates about (-b,0), and for D2 use its circle-center radial coordinates. These paths can be kept in the tube until they enter its obstacle-free outer collar. The complement of the standard closed circular tube |(xi,eta)|<=9b^2 under the square-root interpretation, namely xi^2+eta^2<=9b^2, is connected: in the ordinary meridian half-plane (cylindrical radius>=0,z) it is the complement of the disk centered at (R,0) with radius 3b<R, which has paths to large |z| or large radius; rotations give the required three-dimensional paths. Equivalently the explicit cylindrical condition (rho-R)^2+z^2>9b^2 is a connected open exterior. Combining with the outer collar proves connectedness of each full actual exterior. This is a finite-geometry statement, not a limiting argument about scattering fields.

## 6. All intersections, exact orthogonalization, and exposure

On f2=0, H_mu=f1_mu exactly, independent of the nonzero correction. The equation f2=0 gives Y=-(X^2+Y^2)/(2b)<=0. At a nonzero common solution set t=-Y>0. Subtracting f2 from f1_mu gives X=Y+mu Y^3=-t-mu t^3. Substitution gives (5.1) in dimensional form. Inside |(X,Y)|<3b, t<=9b/2, so the monotonicity established above yields exactly t=t_mu. Besides this point there is the origin. Hence the only boundary intersections are the two stated closed curves.

For a defining function f(s,X,Y), its physical gradient has orthonormal components

(f_X, f_Y, [f_s-tau Jf]/a), a=1+xi/R,

in the moving frame (n1,n2,e_s). In particular at p_mu, for the s-independent f_j, its tangential component is -tau j_j/a_mu. Therefore beta_mu is EXACTLY (grad_x f1_mu dot grad_x f2)/|grad_x f2|^2 at that point. Since f2=0 and w_mu=1 there,

grad_x H_mu=grad_x f1_mu-beta_mu grad_x f2.

It is perpendicular to grad_x f2 and remains nonzero by the already proved smooth radial graph and by transversality near the reference circles. At the origin w_mu f2 has total normal degree at least five, so its first three jets vanish. The implicit graph for H_mu=0 has

X=-Y^2/(2b)+mu Y^3+O(Y^4),

while that for f2=0 is Y=-X^2/(2b)+O(X^4). Their gradients at the circle are 2b n1 and 2b n2, so their outward normals are perpendicular. There are no other intersections and therefore no hidden coincident patches or parallel contacts.

Exposure to the unbounded common exterior is checked, not inferred from individual exterior connectedness. At the origin, along X=Y=t>0 up to the outer tube, f2=2t^2+2bt>0 and f1_mu=2t^2+2bt-2b mu t^3. In scaled variables 0<t/b<=3/sqrt 2, these values remain uniformly positive after division by t/b for all sufficiently small |m|. The additional term -beta_mu w_mu f2 is a uniformly small multiple of f2 on the compact scaled tube. Thus H_mu and f2 are positive along this whole ray except at its initial contact, and it reaches the obstacle-free outer collar.

At p_mu take the ray (X,Y)=p_mu-lambda(1,1), lambda>=0, until it reaches |(X,Y)|=3b. At (delta,m)=(0,0), the directional derivatives of both defining functions along this ray are 2b+4lambda, positive, and their initial values are zero. In scaled variables the ray has uniformly bounded length; for sufficiently small parameters the corresponding derivatives of H_mu and f2 remain positive uniformly, say at least b. Hence the ray is in the common exterior after the initial point and also reaches the outer collar. Small open tubes around the noninitial portions of these rays provide fluid access; all these are finite fixed positive geometries. The outer collar and exterior are shared and connected, so both contact curves lie in boundary(E).

The two solids are distinct because their first normals at the origin differ and their interiors occupy different local sides. All of B's admissibility and angle assertions are now proved. Applying A at the first curve gives mu times 2pi R=0 as a necessary condition for equal physical data. Thus every nonzero legal mu is excluded. No physical conclusion at mu=0 follows. In particular the orthogonalization changes D1 globally enough to destroy the original uncorrected quarter-rotation relation; it is not used in this proof.

## 7. Complete actual response, matrix estimates and nonlinear remainder

We prove C. F040 gives the exact fixed-obstacle form and its inverse for any admissible D, including all its components. In the notation of S,

a0(v,w)=integral_X(grad v dot grad conjugate(w)-k^2 v conjugate(w))
         -<T_k gamma v,gamma w>.

The forcing is <partial_r p-T_k p,gamma w> on S_L. It is the actual unit-plane forcing. F040 proves invertibility using the full outgoing spherical DtN, positive imaginary flux, connected-exterior unique continuation and Fredholm alternative, not a finite partial-wave truncation or a small-body Neumann hypothesis.

Extend h smoothly by zero to R^3. The bound ||Dh||<=1/4 makes I+h globally injective and bi-Lipschitz: |(I+h)x-(I+h)y|>=(1-t)|x-y|. Properness and the contraction equation x=y-h(x) give surjectivity. Smooth local inversion gives a global smooth diffeomorphism, identity outside the prescribed support. It preserves the one-sided walls, number of components, connected exterior and compactness. Pulling the EXACT physical variational equation back gives

a_h(v,w)=integral_X(M_h grad v dot grad conjugate(w)-k^2 J_h v conjugate(w))
         -<T_k gamma v,gamma w>.

There is no altered sphere operator or forcing because the map is identity near S_L. There is also no omitted inner-wall load: both pulled total fields belong to the same V with zero trace on the whole pulled old wall.

Here are explicit norm estimates, using the Euclidean matrix operator norm. Put H=Dh, B=(I+H)^-1, t=||H||_infty<=1/4. The determinant expansion in dimension three gives

|J-1|<=4t, |J-1-tr H|<=4t^2,
||B||<=4/3, ||B-I||<=4t/3, ||B-I+H||<=4t^2/3.

The first determinant bound follows from the three linear singular-value bounds, or from |tr H|<=3t, the three principal second minors bounded in total by 3t^2, and |det H|<=t^3. The corresponding remainder is <=3t^2+t^3<=4t^2. Expanding BB^T then gives

||BB^T-I||<=4t,
||BB^T-I+H+H^T||<=5t^2.

For example the latter is bounded by 2(4/3)t^2+t^2+2(4/3)t^3+(16/9)t^4<5t^2. Consequently

||M-I||<=12t,
||M-I-[(tr H)I-H-H^T]||<=32t^2.

For the last estimate write M=J BB^T and bound its second-order remainder by 4t^2(16/9)+3t(4t)+5t^2<25t^2, so 32 is conservative. These pointwise estimates and Cauchy-Schwarz in the standard H1 norm imply

||A_h-A0||_(V->V*)<=c0 t,
||A_h-A0-A1[h]||_(V->V*)<=c2 t^2,

with the c0,c2 in S. A Neumann series for A0^-1(A_h-A0) now gives ||A_h^-1||<=2N, specifically in this fixed-base neighborhood. This is not a claim of a uniform bound over arbitrary moving obstacles.

Let DeltaA=A_h-A0 and R_A=DeltaA-A1[h]. From A_h v_h=A0 v0 we have
v_h-v0=-A_h^-1 DeltaA v0,
so ||v_h-v0||<=2N c0 V0 t. For v1=-A0^-1 A1[h]v0, the exact resolvent identity gives

v_h-v0-v1=-A0^-1 R_A v0-A0^-1 DeltaA(v_h-v0).

Its norm is <=N(c2+2N c0^2)V0 t^2. This establishes the two complete-field estimates with all feedback retained.

The bounded trace V->H^(1/2)(S_L), followed by the full outgoing trace-to-far-field series in F040, gives K and C_far. Since h is identity in that collar and the incident plane is unchanged, the difference of physical far fields is exactly K(v_h-v0). This proves the far-field estimates.

For the path I+epsilon h, the material derivative is v1. On each true fluid compact set the Eulerian derivative is w=v1-h dot grad U_D. Differentiating the constant-coefficient physical PDE there shows (Delta+k^2)w=0. Outside the compact support it equals v1 and is outgoing. Since v1 has zero pulled old trace and U_D has zero tangential derivative on every old wall, its whole boundary trace is w=-rho partial_nu U_D, rho=h dot nu. Thus this is the genuine outgoing response on the actual exterior, including every old component and its induced interaction. The material calculation has not prescribed an arbitrary complex wall forcing.

## 8. Application of the response bound and its precise stopping line

The analytic radial graph construction of D1_mu is smooth in mu on any closed legal parameter interval. Around a fixed mu* it has a smooth normal-graph representation over the whole old wall. Extend that scalar graph in a fixed tubular neighborhood using a real smooth cutoff, identity outside, to obtain ambient maps I+h_mu with h_mu=(mu-mu*)h1+O_C1((mu-mu*)^2). These cutoffs belong to the coordinate realization of a map, not to the actual analytic wall definition. They do not create extra wall pieces or discard any source. By decreasing the parameter neighborhood we meet the explicit operator bounds and preserve all old finite geometric properties.

For a nonzero legal mu*, B gives delta*=||f_D1_mu*-f_D2||>0. If a deformation within the operator neighborhood reached equal complete data with D2, its far-field change would have norm exactly delta*. Section 7 bounds that change by 2N c0 V0 C_far ||Dh||. This proves the correction-size lower bound in C. The same section and the normal-graph expansion give the actual one-parameter linear response plus quadratic remainder, including the quadratic contribution from h_mu itself. These estimates are fixed-base and use actual, generally unknown inverse and field norms; no numerical values or complete-residual contraction are asserted.

For every nonzero parameter B already gives a nonlinear exclusion independent of a tangent approximation. The only parameter not decided by that exclusion is the balanced value zero. Neither the response bounds, analytic dependence, zero mean in A, nor the finite admissibility of that point proves its full complex fields equal or unequal. No path from an isolated hypothetical pair is assumed. A fortiori these results do not give full original-class uniqueness.

## 9. Antecedents and countertests included in the scope assessment

The original uncorrected pair f1_mu,f2 (with or without a cutoff near the first curve) has, at mu=0 and in its cutoff version for small mu, a second exposed curve with normal cosine -R^-2 b^2/[a(s)^2+R^-2 b^2], a(s)=1+[-b cos(s/R)+b sin(s/R)]/R. This varies with s, so old C033 already excludes it. The corrected analytic family in B was derived to remove that exact failure; its complete intersection/angle proof is in section 6. No claim of a new exclusion for the old uncorrected pair is made.

The zero-mean condition in A is necessary, not sufficient: (3.7) then admits a periodic leading coefficient, but no higher jet compatibility, convergent common field or original outgoing realization follows. Open contact arcs need not satisfy a period condition. A restriction to this circular contact chart is genuine; no arbitrary original competitor has been reduced to it.

Targeted primary context: Cao, Diao, Liu and Zou, arXiv:1909.10174, definitions 1.1-1.2 and Theorem 2.7 with its proof concern nodal/generalized singular PLANES of a Helmholtz eigenfunction in a full open neighborhood and rational-angle vanishing-order arguments. They do not supply the curved closed-contact transport proved here, or continuation through a smooth obstacle. Kirsch, Inverse Problems 9 (1993), 81-96, DOI 10.1088/0266-5611/9/1/005, Theorem 2.1 and its complete proof give the actual domain derivative with boundary -rho partial_nu U under that paper's connected C2 obstacle assumptions. The shape formula and the stronger explicit fixed-base quadratic bound needed here were proved directly in section 7 for the present full-component setting. These papers are contextual comparisons, not unchecked carrying inverse theorems. Their actual primary files and extracted proof text were read and are preserved. No worldwide novelty claim is made.

## Main scoped theorem

Sections 1-4 prove S(A), sections 5-6 prove S(B), and sections 7-8 prove S(C), under exactly the physical and geometric hypotheses of S. The complete original uniqueness-or-counterpair alternative remains UNRESOLVED.
