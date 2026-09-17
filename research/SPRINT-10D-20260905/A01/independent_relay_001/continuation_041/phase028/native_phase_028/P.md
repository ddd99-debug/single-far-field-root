# Full proof: inner control and the actual outer zero wall

## 0. Dependency boundary and conventions

The complete statement is at the end. All mathematical steps used below are supplied here; no earlier verdict is a premise. Standard elementary complex analysis is used in its usual form: the Cauchy integral formula, the argument principle/Rouche theorem and the real/complex inverse function theorem. A short normal-family/injectivity argument and the local boundary analysis needed here are included explicitly. The basic potential construction and its invertibility/continuity are also proved below, to retain the actual outgoing field instead of an arbitrary load.

Coordinates are physical length coordinates: z=x dot d, rho=|x-zd|. A meridian complex number is z+i rho. Its upper half is revolved in the two directions perpendicular to d. Orthogonal rotations do not change the Laplacian, radiation condition, incident amplitude or equality of the far fields; we write d=e_z only as this coordinate convention. There is no frequency rescaling in the theorem. The test example has L=10/k explicitly.

Write A_Q={Q<|w|<1}. The meridian disks bounded by Phi_n(|w|=Q_n) and Phi_n(|w|=1) are B_-,n and B_+,n; they are symmetric across the real axis and their upper boundary arcs have positive imaginary part. By the physical mapping convention Phi_n(A_Qn)=B_+,n minus closure(B_-,n). Their revolutions are the stated three-dimensional obstacles and shell. No statement about arbitrary nonnested pairs is inferred from this special construction.

## 1. Actual scattering continuity and a scaled small-obstacle estimate

For a smooth compact wall Gamma, outward normal pointing out of its bounded obstacle, put
 G_k(x,y)=exp(ik|x-y|)/(4pi|x-y|),
 S_k mu(x)=int_Gamma G_k(x,y)mu(y)dS_y,
 D_k mu(x)=int_Gamma partial_(nu_y)G_k(x,y)mu(y)dS_y.
Use V=(D_k-i S_k)mu, with coupling 1. On the wall its exterior value is
 A_(Gamma,k)mu=(1/2 I+K_k-i S_k)mu.                 (1)
Here K is the boundary double-layer integral; the single-layer notation also denotes its continuous boundary trace.

We record the required elementary layer facts and their justification. In a smooth surface chart X(v), |X(v)-X(u)| is comparable to |v-u| locally, and
 nu(u) dot (X(v)-X(u))=O(|v-u|^2).
Thus both boundary kernels in (1) are O(1/|v-u|). Their tangential first derivatives are O(1/|v-u|^2). Near-diagonal integrals on a surface are O(delta), uniformly in the observation point. Split at delta and use the derivative bound on the complement: the image of the unit ball of C(Gamma) has a common modulus of continuity, for example C[h log(1/h)+h]. Far from the diagonal the kernels are smooth. This proves compactness on C(Gamma), either by Arzela--Ascoli or by cutoff followed by finite-rank approximation of continuous kernels.

The same chart calculation gives the familiar one-derivative smoothing on Holder densities. For clarity, tangentially differentiate after subtracting mu(v)-mu(u); the singular derivative is then bounded by C|v-u|^(alpha-2), integrable on the two-dimensional chart for alpha>0. The term for a constant density is smooth: for the Laplace double layer this follows by applying the divergence theorem to a constant harmonic function, and the Helmholtz remainder has a less singular kernel; for the single layer its local flat Fourier multiplier is 1/(2|xi|), with the smooth-chart remainder treated by the same subtraction. Differentiating this subtraction in overlapping smooth charts, and then iterating, gives C^(r,alpha)->C^(r+1,alpha) locally, with any smaller Holder exponent if desired. Only one such gain is needed below. An initially continuous solution of a homogeneous equation (1) first becomes Holder by the preceding kernel modulus, and then C^(1,alpha). This also justifies the energy and jump calculations for a null vector without presupposing a smooth density.

The value jump of D is +mu from interior to exterior, and its exterior limit is +mu/2+Kmu. On a flattened plane this is the explicit integral of t/[4pi(|v|^2+t^2)^(3/2)] as t decreases to0 from the exterior, equal to1/2; subtract the tangent-plane density and use the quadratic normal remainder above to pass to a curved chart. The single layer is continuous. Its normal derivative jump is -mu, from the same plane calculation with the observation derivative. The normal derivative of D is continuous in the weak trace sense: subtract the common hypersingular part on the two sides, or differentiate the value-jump identity tangentially and use Green's formula; the opposite remaining normal terms agree. For C^(1,alpha) densities the resulting potentials lie in H1 on each bounded side, so Green's identity with these traces is legitimate by approximation. These arguments establish the signs used in (1), not a chosen alternative boundary operator.

The operator (1) is invertible on C(Gamma) for a smooth obstacle with connected exterior. To see injectivity, let its value be zero. V is outgoing and has zero whole exterior Dirichlet trace. Green's identity out to a large sphere gives zero imaginary flux. The outgoing expansion into spherical harmonics gives the limiting flux k int|V^infinity|^2; hence the far field is zero. For each harmonic the exterior radial solution is a multiple of h_l^(1)(kr), and its far-field coefficient is a nonzero constant times that multiple. All coefficients therefore vanish, and analytic continuation makes V zero in the connected exterior. This is the usual Rellich argument with the complete expansion, not a mode truncation. Interior values of V then satisfy
 V^-=-mu,  partial_nu V^-=-i mu=i V^-.
Green's identity inside each bounded component has real left side int(|grad V|^2-k^2|V|^2); the imaginary part of its boundary side is int|V^-|^2. Thus V^-=0 on the wall and mu=0. Since (1) is one half of the identity plus a compact operator, injectivity implies surjectivity and a bounded inverse. One direct version of this Fredholm step is to approximate the compact part by finite rank, invert the small remainder by a Neumann series, and observe that injectivity of identity plus finite rank is equivalent to its invertibility on that finite range.

For k=0, with exterior decay O(1/r), the same proof works: exterior uniqueness follows by the real energy identity and decay, instead of the positive imaginary radiation flux. The interior impedance argument is unchanged. We will use this at the unit sphere only.

If smooth embeddings of Gamma_n converge in C2 to a fixed smooth embedded Gamma_*, pull all kernels and normal-area factors back to Gamma_*. The distance, normal and area expansions above give
 |kernel_n-kernel_*| <= C epsilon_n/|X(u)-X(v)|,
where epsilon_n is the C2 embedding difference (plus |k_n-k_*| if k varies in a bounded interval). Off-diagonal constants are uniform by compact embeddedness. Supremum integration proves operator-norm convergence C->C. The inverses converge by the resolvent identity once the limit operator is invertible. For converging incident traces the actual densities mu_n=-A_n^-1 q_n converge uniformly. At observation points a positive distance from Gamma_*, the potentials and every fixed observation derivative converge uniformly by differentiating their smooth kernels under the integral. This proves actual scattered-field continuity on all exterior compact sets, retaining both layer terms and every mode.

Here and below Helmholtz solutions are real analytic in their open solution domain. For a direct reason their lift exp(kt)u(x) is harmonic in four variables; the Poisson formula on an interior ball gives a convergent power series with factorial derivative bounds. Overlapping balls also prove unique continuation. The entire outgoing Helmholtz solution is zero: apply its imaginary Green flux on every ball and the preceding full-harmonic Rellich argument. Thus a nonzero entire incidence cannot have identically zero physical total field in a connected exterior.

Finally consider obstacles c_n+epsilon_n E_n, where epsilon_n->0 and E_n are C2-small perturbations of the unit ball, with all needed smoothness. In scaled coordinates the wavenumber is k epsilon_n. The inverse of (1) tends to the invertible unit-sphere Laplace inverse just proved. If the actual incident traces are uniformly bounded, the scaled densities are uniformly bounded. For a physical observation x separated from c_n by delta>0, the exact scaling is
 G_(k epsilon_n)((x-c_n)/epsilon_n,y)=epsilon_n G_k(x,c_n+epsilon_n y),
 partial_(nu_y)G_(k epsilon_n)((x-c_n)/epsilon_n,y)
             =epsilon_n^2 partial_(nu_Y)G_k(x,Y), Y=c_n+epsilon_n y.
The scaled wall areas and densities are bounded. Consequently the ACTUAL scattered field obeys
 |s_n(x)| <= C_delta epsilon_n,                       (2)
uniformly on bounded observation sets with this separation, and similarly for each fixed derivative. The coupling1 was in scaled variables; the corresponding physical coupling is 1/epsilon_n. It has not been silently held fixed in the scaling. The potential is identified with the physical solution by exterior uniqueness.

## 2. Uniform location bounds, shell energy, and exclusion of the two modulus endpoints

Work first in the normalized coordinates of the theorem, Phi_n(1)=0 and q_n->p. A radial segment followed by a circle arc joins1 to any w in the complex annulus with length at most (2+pi)exp(eta). Integrating |Phi_n'|<=M gives
 |Phi_n(w)| <= R0:=(2+pi)exp(eta)M.                   (3)
Thus all physical walls and their bounded interiors lie in a fixed ball, and actual incident traces are uniformly bounded there.

Let Omega_n=D_+,n minus closure(D_-,n). Equality of the two far fields, first outside a large sphere and then throughout the connected outer exterior, identifies their scattered fields there. The inner total field therefore vanishes on the whole outer wall as well. Its restriction U_n to Omega_n is a nonzero H0^1 Dirichlet eigenfield. It is nonzero by the entire/outgoing observation at the end of section1 and unique continuation; q_n is nonzero for all sufficiently large n since q_n->p. Integration by parts on the actual smooth shell gives
 int_Omega |grad U_n|^2=k^2 int_Omega |U_n|^2.         (4)
No claim that its zero extension solves a source-free equation is made.

Here is an elementary volume bound sufficient for this argument. Normalize the zero extension f to L2 norm1. It is H1 with gradient norm k. With the unitary Fourier transform, |hat f|<=(2pi)^(-3/2)|Omega|^(1/2). At radius sqrt(2)k the high-frequency mass is at most1/2. The low-frequency mass is at most sqrt(2)k^3|Omega|/(3pi^2). Therefore
 |Omega_n| >= v0:=3pi^2/(2sqrt(2)k^3)>0.             (5)
This uses only (4), not deletion of its actual boundary-normal surface sources.

In upper meridian coordinates the shell volume is
 2pi int_(A_Qn intersect {Im w>0}) Im(Phi_n(w)) |Phi_n'(w)|^2 dA(w).
The area change is valid because Phi_n is univalent on the physical annulus. Equations(3) and the derivative bound give
 |Omega_n| <= pi^2 R0 M^2(1-Q_n^2).                  (6)
Thus Q_n cannot tend1. The thin-shell mechanism is a supporting classical energy fact, not the new outer-boundary deduction.

Suppose next that Q_n->0. The INNER-circle chord inequality, differentiated at w=Q_n, gives |Phi_n'(Q_n)|>=m_I. The physical real orientation makes lambda_n=Phi_n'(Q_n)>0, so m_I<=lambda_n<=M. Put
 c_n=Phi_n(Q_n)-Q_n lambda_n in R, epsilon_n=Q_n lambda_n.
On a fixed relative subannulus Q_n exp(-eta/2)<|w|<Q_n exp(eta/2), paths from Q_n have length at most C_eta Q_n. Twice integrating the bound on Phi_n'' gives
 Phi_n(w)=c_n+lambda_n w+O(Q_n^2).                  (7)
The error is holomorphic on that relative annulus, uniformly in n. With w=Q_n z its Laurent coefficients on a smaller fixed annulus obey |a_j|<=C Q_n^2 exp(-eta'|j|). Real-conjugation symmetry makes these coefficients real. The even boundary part is a sum of cos(j theta), and the odd part divided by sin(theta) is a sum of the polynomials U_(j-1)(cos theta), with the appropriate sign for negative j. The sup norms of any fixed derivatives of these Chebyshev polynomials grow at most polynomially in |j| (this also follows immediately by differentiating their finite trigonometric formulas). Exponential coefficient decay makes the sums and the required derivatives O(Q_n^2), including at both poles. Hence translating the inner surface by c_n d and dividing by epsilon_n makes it a C2 perturbation of the unit sphere of size O(Q_n/m_I). This is a statement about the full revolved surface, not just an off-axis curve.

Apply the scaled actual source estimate(2): away from c_n d the scattered field of the inner obstacle is O(epsilon_n). The centers are bounded by(3) and M Q_n. By(5), D_+,n has volume at least v0. Choose delta>0 with the volume of B_delta smaller than v0. Some point x_n of the outer wall must have |x_n-c_n d|>=delta; otherwise its whole bounded interior would lie in B_delta(c_n d). All x_n lie in the fixed ball(3). Whole outer trace gives
 0=q_n(x_n)+s_n(x_n)=p(x_n)+o(1)+O(epsilon_n),
which contradicts |p(x_n)|=1. Thus Q_n cannot tend0. This proof uses the actual two-wall source, not a freely assigned shell eigenfunction.

After subselection Q_n->Q_* in (0,1). In particular fixed complex collars now exist around both limiting circles. Bounds(3) and Cauchy's formula give a subsequence converging with all derivatives on compact subannuli of
 Q_* exp(-eta)<|w|<exp(eta)
to a holomorphic, real-symmetric Phi. The INNER-circle lower chord bound passes to the limit. It makes Phi on |w|=Q_* an injective immersion. Its revolution is a regular analytic sphere: the limits of the two axis derivatives have modulus at least m_I and positive sign, and the polar divided differences used after(7) give analytic surface coordinates. There are no extra zeros of its cylindrical radius, since such a zero would violate the inner circle's injectivity by conjugation. Its upper arc has positive imaginary part. Denote its meridian disk by B_- and its obstacle by D_-.

The limit Phi is nonconstant. It is univalent in A_Q*: if Phi(z1)=Phi(z2) for two distinct interior points, Rouche's theorem on a small circle about z2 applied to Phi_n(z)-Phi_n(z1) gives an additional zero there for large n, contradicting univalence. The same local root argument excludes an interior critical point. A constant limit would contradict the inner chord inequality. This argument applies on compact subannuli contained in all sufficiently large moving annuli.

## 3. Separation of the prospective outer image from the regular inner obstacle

Let K=Phi(|w|=1). At this stage K is NOT assumed simple or regular. It is compact and connected. For every interior w, Phi(w) lies outside B_-, by convergence of the physical meridian disks and their inner embeddings. Open mapping then excludes its lying on boundary(B_-), so
 Phi(A_Q*) is contained in C minus closure(B_-).
Likewise K cannot enter the interior B_-.

In fact K cannot meet boundary(B_-). If Phi(w0)=Phi(v0)=y with |w0|=1 and |v0|=Q_*, the nonzero inner derivative gives a local holomorphic inverse near v0. The exterior side of the analytic inner curve in a sufficiently small neighborhood of y is exactly the image of the local inner annular collar Q_*<|w|<Q_*+delta. Take w in A_Q* approaching w0. Its image is outside closure(B_-) and near y, hence is also Phi(v) for v in that inner collar. The neighborhoods of w0 and v0 in the w-plane are disjoint. This contradicts the already proved interior univalence. Therefore
 dist(K,closure(B_-))>0.                             (8)
This is a geometric consequence of the regular INNER limit, not an assumed outer separation.

The inner surfaces converge with all derivatives. Section1 applied to them and to q_n gives the actual outgoing solution s_* for D_- and incident p, with U_*=p+s_*. On a neighborhood of the revolution of K, (8) supplies uniform convergence of the actual U_n with every fixed derivative. Passing the whole outer zero traces to the limit yields
 U_*(Re Phi(e^(i theta)), Im Phi(e^(i theta)))=0 for all theta. (9)
The notation uses the even meridian extension to negative rho. No equality in a buried disconnected common exterior is used. Each field here is the actual inner-obstacle field evaluated outside that inner obstacle.

The solution U_* is axisymmetric by uniqueness and rotation of its incidence and obstacle. Its real part u is not identically zero in any exterior open set: otherwise analyticity would force it zero in the connected exterior, contrary to Re(p+s_*)=1+O(1/N) at x=(2pi N/k)d as N->infinity. Thus its real analytic meridian germ is nonzero at every point in a neighborhood of K. The common outgoing part s_* is nonzero, since otherwise p would vanish on the nonempty inner wall.

## 4. Two local nodal facts for this ACTUAL field

Off the axis, u(z,rho) solves
 u_zz+u_rhorho+rho^-1 u_rho+k^2 u=0.                 (10)
At a zero y with rho!=0, let m>=1 be its finite leading Taylor degree. The degree m-2 equation says its leading homogeneous polynomial P_m is harmonic in two variables. It has the form r^m(a cos(m theta)+b sin(m theta)), with a,b not both zero. Its angular zeros are simple, giving m distinct tangent lines.

Here is the full local branch conclusion, not only a leading-jet assertion. The quotient
 F(r,theta)=u(y+r(cos theta,sin theta))/r^m
extends real analytically to r=0 by the convergent Taylor series. At each simple angular zero of P_m the analytic implicit function theorem gives a unique analytic theta=theta_j(r). For all small r>0 these are all the zeros: away from these finitely many directions the leading angular polynomial is uniformly separated from0. Allowing signed r pairs the opposite directions, since
 F(-r,theta)=(-1)^m F(r,theta+pi).
Thus the entire local zero set is a finite union of regular real analytic arcs through y with DISTINCT tangent lines. In particular two zero arcs with the same tangent coincide locally. An analytic parametrized zero curve with a critical parameter remains on the one such arc selected by its leading tangent; it cannot form a non-retracing cusp. These conclusions use the analytic solution of(10), not a generic real analytic function with an arbitrary cusp zero.

On the axis, use the three-dimensional analytic solution u. Its leading nonzero homogeneous polynomial is harmonic and invariant under rotations about d. Write it as
 sum_(j=0)^floor(m/2) a_j z^(m-2j)(x^2+y^2)^j.
Harmonicity gives
 4(j+1)^2 a_(j+1)+(m-2j)(m-2j-1)a_j=0.
Consequently a_0 cannot be zero, for that would make the whole polynomial zero. Its value on either axial direction is nonzero. It follows that NO analytic meridian zero arc can have leading tangent along the axis, even if its parameter derivative vanishes: substitution of its first nonzero axial vector into this leading polynomial would give a nonzero lowest Taylor coefficient. This treats the regular-singular rho^-1 term by the actual three-dimensional PDE, not by extending(10) as a flat equation through rho=0.

## 5. Axis contacts of the outer image

The harmonic function Im Phi is positive in the upper half of A_Q*: it is nonnegative there by convergence, and an interior zero would force it identically zero, contradicting the regular inner curve. If an upper unit-circle point w0 different from +/-1 had real image, Im Phi>=0 on the interior half-neighborhood and equals0 at w0. In local coordinates its first nonzero holomorphic term has order r. The imaginary part of that homogeneous term cannot keep one sign on an angle pi when r>=2. Hence r=1. Along the circle its image has real tangent, since the imaginary part of the boundary curve has a minimum0 there. Equation(9) would then give an axial-tangent zero arc, forbidden by section4. There are no such contacts in the upper or lower semicircle.

At any unit-circle point, a holomorphic map univalent on the interior side can have zero derivative of order at most one, that is, its first nonzero map term has degree at most2. To justify this fact, write Phi(w)-Phi(w0)=psi(w)^r with psi biholomorphic locally. The annular side has limiting angle pi in the psi coordinate. If r>=3, two r-th roots with separation 2pi/r<pi lie strictly in that angle for a suitable small target; for sufficiently small targets both roots are in the true side. This violates univalence. No boundary regularity of its image was used.

At w0=+/-1 real symmetry makes the Taylor coefficients in w-w0 real. If the first map degree were2, the parametrization w=w0 exp(i t) would have a nonzero REAL leading image vector, again an axial-tangent zero arc forbidden by section4. Thus the outer derivative is nonzero at +/-1. The derivatives along the real intervals (Q_*,1) and (-1,-Q_*) are real and nonzero by interior univalence and have the positive sign inherited from the inner boundary. Integration gives
 Phi(1)>Phi(Q_*)>Phi(-Q_*)>Phi(-1).
In particular the two outer axis images are distinct. They are the only axis images, their meridian tangents are perpendicular to the axis, and the local outer curve is regular at each. The revolution will therefore have ordinary analytic poles once global outer embeddedness is proved.

## 6. The global outer boundary: why local slit alternatives do NOT suffice

We prove regular embeddedness, rather than concluding it merely from exclusion of ordinary cusps. All remaining target points y of K are off the axis. There are finitely many preimages on the circle: an infinite set would accumulate in the holomorphic domain and force Phi identically constant.

At each preimage, section4 places the analytic boundary curve on a SINGLE regular analytic nodal arc through y. A local biholomorphic target coordinate straightens that arc to the real axis: extend a regular real analytic arc parameter holomorphically and take its local inverse. A local biholomorphic source coordinate straightens the unit circle to the real axis. In these coordinates the map is holomorphic and real on the real axis, so its coefficients are real. Its first map degree is1 or2 by section5. For degree1 its annular side maps onto one side of the nodal arc in a full small neighborhood. For degree2, take the analytic square root of the nonzero real leading factor and change the source coordinate again. The local map is then exactly t->+t^2 or -t^2, up to a real nonzero scale. Its annular half-neighborhood covers a slit neighborhood: BOTH sides of one half-arc, with that half-arc as boundary. This is the possible retracing fold; it has not been discarded as an ordinary cusp.

Images of disjoint small annular neighborhoods of distinct preimages must be disjoint, by interior univalence. A degree2 neighborhood already occupies a full angle2pi, except its slit, and therefore precludes any other preimage of y. If there are two degree1 preimages with different tangent lines, their open half-neighborhoods overlap in an open sector, impossible. If their tangent line agrees, the uniqueness of the nodal arc with that tangent makes their image arcs identical. Their annular sides must be opposite; a third preimage would overlap one of the first two. Thus precisely the following local image types are possible:
 (a) one regular preimage: a regular analytic arc;
 (b) two regular preimages, on the SAME arc with opposite sides: still one analytic arc as a set;
 (c) one degree2 preimage: a half-arc with endpoint y.
Compactness of the rest of the parameter circle ensures no additional distant part of K enters a sufficiently small neighborhood of y. At the two axis points only(a) occurs by section5. Therefore K is a compact connected embedded one-dimensional manifold, possibly with boundary. It is either a simple closed curve or a simple closed arc. This elementary classification follows by continuing a local interval parameter; in a compact connected one-manifold the continuation either closes or meets its two endpoints. There is no branching or transverse crossing left.

Choose y0 in the interior of B_-. Equation(8) keeps y0 away from K. For every large n the outer curve winds once positively around y0. Uniform convergence without crossing y0 passes its winding to Phi on the unit circle, so this winding is1. A loop contained in a simple arc has winding0 about every point outside that arc, since the arc is contractible in its complement of y0. Hence K is a simple closed curve. Type(c) would be an endpoint of K and is now impossible. All outer derivatives are nonzero.

The map of the unit circle onto K is a local diffeomorphism, hence a finite covering. Its local orientation is constant on the connected parameter circle. Its winding around y0 is the signed covering number times the winding of the Jordan curve K. Since that winding is1, the covering has one sheet, with the positive physical orientation. Equivalently, a two-sheet overlap of type(b) would have opposite local orientations and contradict this covering orientation. Thus Phi on the outer circle is an injective immersion. This is the global step excluding retraced slits and self-contacts; equality of local tangent data alone would not suffice.

## 7. Whole-annulus injectivity and actual original-plane endpoint

The inner and outer curves are disjoint regular Jordan curves, nested with the positive orientation. Their gap is positive by(8). Interior injectivity was proved in section2. An interior point cannot map to either boundary curve: a regular boundary half-neighborhood would then overlap the open image of a small interior neighborhood, contradicting interior injectivity. Therefore Phi is injective on the closed annulus and has nonzero derivative throughout it, including the inner and outer circles.

A holomorphic injective map with nonzero derivative on this compact closed annulus has a positive lower difference quotient there. This assertion is also uniform along the chosen subsequence Phi_n. Indeed |Phi'| has a positive minimum; uniform convergence of derivatives on a fixed collar gives the same lower bound divided by2 for Phi_n. For pairs z,w close together the straight segment lies in that fixed complex collar, and
 Phi_n(z)-Phi_n(w)=Phi_n'(w)(z-w)+O(M|z-w|^2).
For sufficiently small separation this is bounded below by a fixed positive multiple of |z-w|. For separated pairs, a failed uniform quotient would yield, by compactness and Q_n->Q_*, two distinct limiting points with equal Phi values, impossible. This proves the asserted whole-annulus m_*; it was NOT assumed or obtained by extending an inner inequality without the PDE.

Real symmetry and the pole regularity proved in section5 show that the outer curve revolves to an analytic embedded sphere. Its interior D_+ contains closure(D_-) with positive separation. Both are bounded one-sided analytic open obstacles with connected exteriors, and they are distinct. The actual U_*=p+s_* constructed in section3 is outgoing after subtraction of the original coefficient-one p, is zero on the whole inner boundary by the source construction, and zero on the WHOLE outer boundary by(9). Restricting this same scattered field to the two exteriors gives identical full complex far fields. It is nonzero as proved in section3. Thus these would be an exact original admissible pair IF the hypothesized sequence and inner/collar bounds exist. No such global sequence is claimed to have been supplied here.

## 8. Exact application to the standing auxiliary incidence and translations

Let a>0 be the fixed base parameter (the proof below works for every fixed a>0, so no root certificate for it is needed), zeta=u+i/10, u in [.08,.09]. The actual finite auxiliary incidence is
 q0=e^(i chi)[A0 j0(k|x|)+A3 j3(k|x|)P3(d dot x/|x|)],
 A0=-i h0^(1)(a), A3=-i zeta h3^(1)(a).
The degree0 and3 functions are entire regular Helmholtz solutions. The exact sphere-integral identity
 int_S2 exp(ik x dot omega)P_l(d dot omega)dOmega
    =4pi i^l j_l(k|x|)P_l(d dot x/|x|)
follows by projecting the plane into spherical harmonics. In detail Rodrigues' polynomial formula, l integrations by parts, and the power series for the exponential give int_-1^1 exp(i r mu)P_l(mu)dmu=2 i^l j_l(r); rotation and the addition formula give the displayed zonal identity. Both sides extend to complex x by their normally convergent entire series.

Thus q0 is the sphere integral with smooth density
 rho=e^(i chi)[A0/(4pi)+A3 P3(d dot omega)/(4pi i^3)],
and ||rho||_1<=C0=|h0^(1)(a)|+sup_(u in [.08,.09])|u+i/10||h3^(1)(a)|. For every multi-index beta,
 |partial^beta q0(x)|<=k^|beta| C0 exp(k|Im x|).        (11)
This bound is uniform under ALL real translations. The exact traveling plane remains a separate coefficient-one atom; it is not replaced by this smooth density.

For an actual pair with incidence (1-t_n)q0+t_n p and t_n->1, divide both its total and scattered fields by t_n. Then choose the real axial translation z_n=Phi_n(1) and multiply the translated fields by exp(-ik z_n). The normalized incidence is
 q'_n(x)=p(x)+[(1-t_n)/t_n] exp(-ik z_n) q0(x+z_n d).
The auxiliary density is multiplied by exp(ik z_n(omega dot d-1)), of modulus1. Equation(11) proves convergence to p with all derivatives on every complex compact even if z_n diverges. The meridian map becomes Phi_n-z_n, preserving all derivative and inner-chord bounds. The scattered far fields acquire the SAME factor
 t_n^-1 exp(ik z_n(hat x dot d-1)),
so equality and radiation are preserved exactly. These observations verify the application without assuming bounded absolute position or altering the prescribed k,d or incident coefficient. They give no actual endpoint-approaching roots, and do not change the separate earlier prescribed-full-W local family.

## 9. Executed nonround degeneration test and its physical meaning

For L=10/k, Q=1/2 set Phi_s(w)=L(w+s w^3/3), 0<=s<1. On the closed unit disk,
 Re(Phi_s'(w)/L)=Re(1+s w^2)>=1-s>0.
For two distinct points in that convex disk, integrate Phi_s' along their segment; the real part of the divided difference is positive. Hence Phi_s is injective there with nonzero derivative. The two circle images are nested analytic Jordan curves. For w=r exp(i theta), 0<theta<pi, r<=1,
 Im(Phi_s(w))/L=r sin(theta)[1+s r^2-(4/3)s r^2 sin^2(theta)]
                         >=r sin(theta)(1-s r^2/3)>0.
Axis derivatives are positive. Their revolutions are therefore genuine analytic admissible nested geometries, without assuming any physical equality of far fields.

Uniform upper derivative bounds hold on any fixed collar, since Phi_s'=L(1+s w^2) and Phi_s''=2Ls w. For |z|=|w|=Q,
 [Phi_s(z)-Phi_s(w)]/(z-w)=L[1+(s/3)(z^2+zw+w^2)],
whose modulus is at least L(1-s Q^2)>=3L/4. Thus the exact INNER hypothesis is uniform. At s=1, the outer derivative at w=i is zero. Its exact boundary Taylor expansion is
 Phi_1(i exp(i t))=L[2i/3+i t^2-(4/3)t^3+O(t^4)].    (12)
The t^2 and t^3 vectors are linearly independent over R. This is an off-axis ordinary cusp, not a retraced analytic arc. The finite rational coefficient check is supplied after the proof, but(12) follows directly from i[exp(i t)-exp(3i t)/3] and does not rely on floating point.

If actual whole-zero-wall equal-data physical pairs with axisymmetric entire incidences approaching p existed for a sequence s_n->1 on these geometries, the theorem just proved would force a uniform lower derivative on the outer circle. This contradicts Phi_s'(i)=L(1-s). One can also see the contradiction locally: the actual inner obstacles have a regular analytic limit, so their actual fields converge near the cusp. If a nonzero real meridian solution has leading harmonic P_m and vanishes on v t^2+w t^3+..., its first coefficient gives P_m(v)=0, and the next gives grad P_m(v) dot w=0. A harmonic two-variable polynomial has a simple angular zero at v; with v,w independent these two equations are inconsistent. No finite harmonic cutoff, generic replacement load or assumed physical pair is used.

This test shows exactly why the new deduction is not automatic conformal geometry: all the geometric upper/inner bounds permit this outer cusp, while the ACTUAL whole-wall field forbids it. L=10/k is fixed; no improvement of a small-radius uniqueness certificate is claimed. It does not prove that arbitrary continuation stays inner-regular, nor rule out loss of its uniform complex collar/upper derivatives.

## 10. Scope, antecedents, first unresolved implication, and reproducibility

New deduction: actual source convergence from INNER control, nodal arcs and the global boundary degree recover the OUTER embedding and the entire-annulus lower quotient. The local nodal proof, axis argument and exclusion of retraced folds are supplied above. The earlier endpoint criterion required that lower quotient as a premise. The thin-shell volume argument, small-obstacle source scaling and smooth source continuity are supporting mechanisms, fully reproduced here, not counted as new discoveries. No earlier independent verdict is a logical premise.

Primary comparison, not an imported carrying theorem: Stefanov and Uhlmann, 'Local Uniqueness for the Fixed Energy Fixed Angle Inverse Problem in Obstacle Scattering', Proc. AMS132(2004),1351--1354, DOI10.1090/S0002-9939-03-07363-5, paper_id=StefanovUhlmann2004, Theorem1/Proposition1/Lemma1, arXiv id not supplied. Their complete proof was retrieved from the author's PDF and read. Their Theorem1 assumes O_- subset O_j subset O_+ and Vol(O_+ minus O_-)<omega_n k^-n, and concludes equality for equal fixed-plane far fields; Proposition1 uses the filled common-exterior differences. Its Poincare argument explains why the initial nearby-wall-collision proposal is antecedent local uniqueness. It supplies no uniform inner/collar bound along a global continuum and is not used as a black box in the present proof. The small-volume calculation actually needed here is the explicit Fourier proof(5).

Native theorem search returned a harmonic positive-function free-boundary result with hypotheses absent from(10); it was not imported. WEB interfaces I16-M/I16-R/I19-O are different conditional operator objects. Their uninspected complete parents/certificates are not dependencies and no mathematical WEB result is accepted here.

The first unproved ORIGINAL physical implication remains an ACTUAL coefficient-free sequence with t_n->1 and appropriate uniform geometry. This proof, if accepted, reduces the required lower-quotient control to the INNER circle; it does not construct the sequence or prove those remaining bounds. No full-class uniqueness, original counterpair, or final nonauthor audit is claimed. A local scoped correct verdict is not original success.

Reproduce the finite diagnostic with the installed interpreter on cusp.py. It uses only Fraction and verifies the finite Taylor coefficients, not an infinite field. The proof's analytic estimates are exact. The exact statement/proof/request are materialized with write_bytes by m.py; raw native verification must be retained unchanged. No Horizon/Lean formalization is asserted.


## Complete finite diagnostic source (not a physical existence certificate)

```python
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def ipow(n):return [(F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1))][n%4]
out=[]
for n in range(9):
 a,b=ipow(n+1);c=(F(1)-F(3**n,3))/factorial(n)
 out.append({'n':n,'real':str(a*c),'imag':str(b*c)})
assert out[0]['imag']=='2/3' and out[1]['real']=='0' and out[1]['imag']=='0'
assert out[2]['imag']=='1' and out[3]['real']=='-4/3'
v=(F(0),F(1));w=(F(-4,3),F(0));det=v[0]*w[1]-v[1]*w[0]
assert det==F(4,3)
r={'status':'EXACT_FINITE_DIAGNOSTIC_NOT_PHYSICAL_EXISTENCE','phi':'w+s*w^3/3; evaluated at s=1,w=i*exp(i*t)','coefficients':out,'cusp_second_third_direction_determinant':str(det),'inner_Q':'1/2','inner_chord_factor_lower':'3/4','outer_derivative_at_i':'1-s','proof_of_all_s_bounds':'Contained in P; not inferred from this finite Taylor computation.','no_physical_pair_assumed':True}
(p/'cusp.json').write_bytes(json.dumps(r,indent=2).encode())
print(json.dumps(r))

```

## Actual finite diagnostic output

```json
{
  "status": "EXACT_FINITE_DIAGNOSTIC_NOT_PHYSICAL_EXISTENCE",
  "phi": "w+s*w^3/3; evaluated at s=1,w=i*exp(i*t)",
  "coefficients": [
    {
      "n": 0,
      "real": "0",
      "imag": "2/3"
    },
    {
      "n": 1,
      "real": "0",
      "imag": "0"
    },
    {
      "n": 2,
      "real": "0",
      "imag": "1"
    },
    {
      "n": 3,
      "real": "-4/3",
      "imag": "0"
    },
    {
      "n": 4,
      "real": "0",
      "imag": "-13/12"
    },
    {
      "n": 5,
      "real": "2/3",
      "imag": "0"
    },
    {
      "n": 6,
      "real": "0",
      "imag": "121/360"
    },
    {
      "n": 7,
      "real": "-13/90",
      "imag": "0"
    },
    {
      "n": 8,
      "real": "0",
      "imag": "-1093/20160"
    }
  ],
  "cusp_second_third_direction_determinant": "4/3",
  "inner_Q": "1/2",
  "inner_chord_factor_lower": "3/4",
  "outer_derivative_at_i": "1-s",
  "proof_of_all_s_bounds": "Contained in P; not inferred from this finite Taylor computation.",
  "no_physical_pair_assumed": true
}
```

# Final scoped theorem

## statement
# Inner-boundary control recovers outer physical compactness

Fix the original k>0 and d in S2 and p(x)=exp(ik x dot d). The following is a sufficient special physical counterpair criterion, NOT full-class uniqueness or a construction of the hypothesized sequence.

Choose orthogonal coordinates with axial coordinate z=x dot d and cylindrical radius rho. For each n let 0<Q_n<1 and let Phi_n be holomorphic and real-conjugation symmetric on Q_n exp(-eta)<|w|<exp(eta), for one eta>0. It maps the CLOSED physical annulus Q_n<=|w|<=1 injectively, with nonzero derivative there, onto a closed meridian annulus between two nested analytic Jordan curves. Its upper half has positive imaginary part. Both circles, traversed counterclockwise, have the counterclockwise physical orientation; the real derivatives at their positive/negative axis endpoints are positive. Revolving the curves about the real axis gives two distinct nested analytic admissible obstacles D_-,n strictly inside D_+,n. Thus each wall is a whole smooth embedded sphere, with its usual one-sided interior. These are assumptions on a special sequence, not restrictions on the original uniqueness alternative.

Suppose these are ACTUAL same-data physical pairs for entire, axisymmetric Helmholtz incidences q_n, and, after a common axial translation and scalar phase normalization if needed, Phi_n(1)=0 and q_n converges to p with all derivatives on every complex compact set. Their scattered fields are outgoing and their total fields vanish on BOTH WHOLE walls. Suppose

 |Phi_n'|, |Phi_n''| <= M on the stated complex annuli,
 |Phi_n(z)-Phi_n(w)| >= m_I |z-w| for ALL |z|=|w|=Q_n,

with fixed finite M and m_I>0. The last inequality is ONLY on the INNER circle. No lower difference quotient on the outer circle or the rest of the annulus, no modulus separation, no source/field bound and no outer limiting embeddedness is assumed.

Then a subsequence has Q_n->Q_* in (0,1) and Phi_n converging holomorphically near the closed physical annulus, with all derivatives, to Phi_*. The limit is injective on the CLOSED annulus, its derivative is nonzero there, and its outer meridian is a regular analytic Jordan curve with precisely two regular axis contacts. There are no outer cusps, retraced slits, extra axis contacts, self-contacts or contacts with the inner wall. In particular there is m_*>0 such that, on this subsequence for all sufficiently large n,

 |Phi_n(z)-Phi_n(w)| >= m_* |z-w| for every Q_n<=|z|,|w|<=1.

The limiting two revolved walls bound DISTINCT analytic admissible obstacles for the original SAME coefficient-one plane p. Their common limiting scattered field is outgoing and nonzero and their full complex far fields are equal. This is a conditional endpoint theorem; it does not provide an actual approaching physical sequence or the inner/collar bounds.

Application to the actual auxiliary-incidence route: this criterion applies to an ACTUAL sequence with t_n->1 and incidence (1-t_n)q0(u_n,chi_n)+t_n p, where
 q0=e^(i chi)[-i h0^(1)(a) j0(k|x|)-i(u+i/10)h3^(1)(a)j3(k|x|)P3(d dot x/|x|)],
 a>0 is the fixed base parameter and u_n in [.08,.09], provided its meridian maps satisfy the upper collar bounds and the INNER-circle inequality above. Arbitrary axial drift is removed exactly. No local-root, continuous-selection or global-degree assertion is added.

Executed physical degeneration test: for Q=1/2, L=10/k, Phi_s(w)=L(w+s w^3/3), 0<=s<1, the meridian geometries satisfy all the stated geometric upper bounds and an inner chord bound 3L/4 uniformly as s->1. Nevertheless there cannot be ACTUAL whole-wall same-data pairs on these geometries for any entire axisymmetric incidences tending to p as s->1. The outer ordinary cusp at s=1 violates the conclusion; its exclusion uses the actual limiting Helmholtz field, not a finite source or an arbitrary residual. No physical pair on these trial geometries is asserted to exist.

Scope: the new implication is recovery of OUTER/whole-annulus nondegeneration from INNER control and actual physics. Thin-shell/small-inner exclusions and ordinary smooth-domain scattering continuity are supporting antecedent mechanisms proved in full here. This does not establish a global root sequence, inner compactness, a uniform complex collar, or original Goal completion. No WEB result, historical verdict or unsubmitted author derivation is a premise. A complete original candidate would still need the final nonauthor audit.

## proof
Sections0--9 give the complete proof, with the exact scope and first unproved original implication in section10.
