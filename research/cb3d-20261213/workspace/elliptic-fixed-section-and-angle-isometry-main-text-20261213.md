# Rigidity along an elliptic section for a prescribed plane, without symmetry of either wall

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0,\ |d|=1\), any attainable full column, and an auxiliary original smooth solid \(C\) to whose real exterior the end total has a single Helmholtz continuation \(U\), smooth to the boundary from outside. No Dirichlet condition is imposed on this auxiliary wall. Suppose in some orthonormal coordinates
\[
   \overline C\subset\{x:x\cdot Sx\le1\},\qquad
   S=\operatorname{diag}(a_0^{-2},b_0^{-2},c_0^{-2}),\qquad
                 a_0\ge b_0>c_0>0 .
\]
The whole ellipse \(L=\{x_3=0,\ x\cdot S x=1\}\) is on \(\partial C\), with the normal curvature in the vertical direction equal to that of this ellipsoid there, using positive curvature for a sphere with outward normal. In particular the two horizontal and vertical principal directions along this ellipse have their ellipsoid curvatures. The core can be asymmetric and can have any topology consistent with these assumptions.

Continue \(F=U,\ G=\overline U\) holomorphically from real space. The following singularity assumption concerns this one pair. Write \(y\in\partial C,\ n=\nu_C(y)\), and let \(v\) be a real unit tangent. Call a target \(Z=y+\lambda(n+i v)\), \(0\ne\lambda\in\mathbb C\), ordinary when its real circle \(\mathcal C_Z=\{x:(Z-x)^2=0\}\) misses \(\overline C\) except at \(y\), with strictly positive second derivative of signed exterior distance on the circle in arclength there. Use bilinear squares and dot products. Take determinations reached from the real exterior along targets with circles missing \(\overline C\), using the same distance determinations in both kernels. Assume there is **no nonempty open set of frames** \((y,v)\) on which both entries at every frame extend holomorphically through every ordinary point of this generator on every such determination.

Then, if two distinct original realizers exist, the boundary of one must contain **the whole ellipse** \(L\). Thus a nonzero trace of \(U\) at any one point on the ellipse implies uniqueness among all original competitors. The actual walls and data need not have any symmetry, nor need the plane of the ellipse be generic for the actual walls, their intersections or the zeros of their conormals. No incidence direction is excluded. Existence of such a continuation core for general columns is not asserted.

## Proof

Normalize the constant incident phase under translation. Write \(e\) for the vertical unit vector. Along the ellipse the normals agree by containment. Differentiation along it shows that the tangent is principal and fixes its curvature, as used above.

<!-- ordinary -->

### 3. The plane product

Write \(x=Z_1+i Z_2,\ y=Z_1-i Z_2,\ z=Z_3\) when using complex plane coordinates. Denote the closed filled ellipse by \(K\), its exterior by \(E\), and let
\[
                x\in E,\qquad y\in\bar E,\qquad z=0,\qquad
                                  \xi^2=xy .
\]
Here a bar on a plane set denotes conjugation. The two real endpoints in the horizontal plane are \(p_1=x,\ p_2=\bar y\) in planar notation. They are the endpoints of a diameter of the real characteristic circle, whose other diameter is vertical. This follows by taking the real and imaginary parts of \(Z\). At fraction \(t\) along the horizontal chord the squared vertical displacement on the circle is \(t(1-t)|p_2-p_1|^2\). Hence the ellipsoid quadratic there equals its linear interpolation between endpoint values plus
\[
       t(1-t)\big(c_0^{-2}|p_2-p_1|^2-(p_2-p_1)\cdot S(p_2-p_1)\big).
\]
This gives free targets on the full product, a strict ordinary contact for one endpoint on its boundary with the other exterior, and exactly two strict contacts for distinct boundary endpoints. Strictness follows from the positive coefficient for a nontrivial chord and the quadratic variation of the chord fraction at either end. Use the same square-root marking throughout the closed ellipsoid at free points, with value \(\xi\) at zero. Both signs are attained by continuation: the product is connected and a loop in just one coordinate around the ellipse reverses the sign. The physical diagonal uses \(\xi>0\).

Let \(\Phi:E\to\{|w|>1\}\) be the exterior conformal map normalized at infinity and put \(\widehat\Phi(y)=\overline{\Phi(\bar y)}\). Near the boundary both maps are holomorphic across the ellipse with nonzero derivatives. Indeed the inverse of \(\Phi\) is
\[
       \Phi^{-1}(w)=\tfrac12(a_0+b_0)w+\tfrac12(a_0-b_0)/w .
\]
It is one-to-one on the closed exterior by factoring the difference and maps the circle to the ellipse, giving the claim by the exterior mapping property. Use local logarithms
\[
       a=\log\Phi(x),\quad b=\log\widehat\Phi(y),\quad
          u=\Re a,\quad v_0=\Re b,\quad
          \theta=\Im a,\quad\psi=\Im b .
\]
The plane Green function \(g=\log|\Phi|\) has normal derivative
\[
          \eta_i=|\nabla g(p_i)|=\frac{1}{a_0 b_0\,|S p_i|}
\]
at each boundary endpoint by the arclength of the ellipse parametrization. In this plane chart \(u,v_0\) are the normalized clearances to first order, respectively. More precisely, multiply each signed minimum clearance of Section 1 by its positive \(\eta_i\) at the point. The differentials are \(du,dv_0\), also in the ambient chart: at \(z=0\) the endpoint is the critical point of the circle near it for the ellipsoid, the normals agree for the core, and the complex conormal is horizontal. The opposite coordinate runs along the null ruling (with nonzero speed). In particular at a nonreal joint contact the two clearances are independent.

No simultaneous zeros can have both coordinate moduli comparable and tending to infinity. Indeed \(Q=Z^2=xy,\ |Z|=O(|\xi|)\) there, and the two scattered estimates have product \(O(|\xi|^{-2})\) since all roots are \(\xi+O(1)\) on the marking, whereas the planes have product one. The first field is not identically zero on the marked plane product by continuation to large real points.

### 4. Which multiplicities to count

Consider the zero curves of \(F\) in this marked plane product. We use smooth parts of the reduced curves where both projections are regular and the following generic orders and tests hold. The construction is local in \(a,b\) and invariant under changing logarithms. Write the plane curve as \(b=H(a)\) with \(H'\ne0\), and \(r=b-H(a)\). Work at points where the plane order is a locally constant \(m\ge1\), so \(F(a,b,0)=r^m\) times a unit. Along the curve take a locally constant ambient order \(l\), \(1\le l\le m\). Equivalently, expanding in \((r,z)\), all degrees below \(l\) vanish along the arc and degree \(l\) is nonzero everywhere on it. Further require the homogeneous polynomial of degree \(l\) to have \(l\) distinct projective zeros and the normal of each of the corresponding planes to have nonzero bilinear square. Here a linear factor \(L_1 r+L_2 z\) gives the conormal \(L_1(db-H'da)+L_2 dz\). Keep all such open curve portions carrying at least one common ambient sheet, as specified next.

There are precisely \(l\) smooth branches of the ambient first zero along each such arc. Indeed substitute \(r=zT\) and divide by \(z^l\), or \(z=rT\) and divide by \(r^l\). The distinct roots give simple implicit functions in the corresponding charts. Each finite slope gives
\[
                       r=c_j(a) z+d_j(a) z^2+O(z^3).                 \tag{10}
\]
If \(l<m\) there is just one more, tangent to \(z=0\), of the form
\[
                    z=L(a)r^p+O(r^{p+1}),\qquad
                      p=m-l+1\ge2,\quad L\ne0 .                       \tag{11}
\]
In fact the equations of all these graphs divide \(F\), and their product does by successive division and identity away from their intersections. The remaining quotient is a unit by the order and the leading polynomial. Restrict to \(z=0\) to obtain the stated exponent and nonvanishing in (11). Call a branch common precisely if \(G\) vanishes identically on it as an ambient hypersurface germ. This property continues in both directions along every such implicit chart by analytic identity. Give a common branch (10) weight one, a common branch (11) weight \(p\), and let \(n_*\) be their sum, locally constant even if the finite labels permute. Each marked plane arc is counted only once with this total weight. It is possible that \(l=m=1\).

Here are details of the cutoff used below. For each fixed \(m,l\) there is a holomorphic jet product \(J\) on the retained curves, nonzero there, with smooth finite terminal values, for which a limit with \(J\ne0\) retains all the order and simplicity tests. For example take both \(m\)-th pure derivatives in \(a,b\). Their nonvanishing makes the graph and its inverse simple for the corresponding derivatives of order \(m-1\). In formulae for jets use
\[
                   H'=-F_{a b^{m-1}}/F_{b^m}.
\]
Multiply by the discriminant of the binary polynomial of leading derivatives in \(b,z\) (use one for the linear discriminant), and by the product of the squared conormal norms of its linear factors, with the scalar coefficient incorporated into the factors. This last expression can equivalently be made as a homogeneous resultant: for the polynomial in \((r,z)\) take the resultant with the quadratic \((z(db-H'da)-r\,dz)^2\) using the Cartesian bilinear form on covectors. Its nonzero test is precisely the one required, including the linear case. Clear denominators by multiplying by sufficiently many powers of the pure derivatives, retaining the nonvanishing test of both also. Thus only holomorphic expressions in the plane coordinates, their local log differentials and field jets are used. These expressions are single-valued on the marked product since log coordinates change by additive constants. All lower-order vanishing identities at limiting points follow by continuity. At interior limits retaining \(J\ne0\), the arc persists with those identities by the one-variable identity theorem on the implicit curve and the common labels persist there by the two-variable identity theorem. In particular the retained locus is relatively closed in these regular charts.

At an ordinary or joint finite limit with \(J\ne0\) we have a smooth real extension of the plane graph using \(F_{b^{m-1}}=0\) and the one-sided smooth jets, and likewise for the inverse. At the limit its differential is complex linear. At an ordinary point or a joint point with \(H'=s>0\) real, the part with \(u,v_0>0\) is connected locally on the graph. For an ordinary point this uses the coordinate at its boundary face as parameter. For the positive joint slope both inequalities are lower bounds for \(\Re a\), with boundary the maximum of two smooth functions by horizontal monotonicity. There the graph is holomorphic and all vanishing identities extend throughout that part by identity. The common labels can be followed to the limit using the distinct projective factors, taking the finite slopes and the possible tangent line separately. Their coefficients in (10)–(11) have smooth one-sided limits as given by the implicit equations after division. In particular the listed weights are well-defined at those limits. These arguments only use a smooth extension of jets across a face to set up real implicit charts. No holomorphic continuation to the other side is assumed.

### 5. A common angular measure at the two frames

For distinct joint endpoints put \(n_i=S p_i/g_i,\ g_i=|S p_i|\), and use the two horizontal unit tangents \(v_i\) given by the oriented null lines of the respective fixed coordinates, so \(Z=p_i+\lambda_i(n_i+i v_i)\). Write
\[
     d=(p_2-p_1)/|p_2-p_1|,\qquad
     \kappa_i=c_0^{-2}/g_i,\qquad
     L_i=\kappa_i+\Re(1/\lambda_i)>0 .
\]
The letter \(d\) in this section alone denotes the chord direction. By the null equations
\[
         \Re(1/\lambda_i)=-d\cdot S d/g_i,\qquad
         |\lambda_1|=|\lambda_2|=|\Im Z| .                            \tag{12}
\]
Indeed \(1/\lambda_i=2(n_i+i v_i)\cdot(p_j-p_i)/|p_j-p_i|^2\), and use equality of the two ellipsoid quadratics. In particular \(g_1 L_1=g_2 L_2\).

Let \(h_i\) be signed minimum clearances multiplied by \(\eta_i\) as in Section 3. The quadratic term in the vertical increment \(\zeta\in\mathbb C\) at fixed horizontal coordinates is
\[
 P_i(\zeta)=\frac{\eta_i}{2}\left\{
           \Re(\zeta^2/\lambda_i)-
        \frac{\Re(\zeta/\lambda_i)^2}{L_i}\right\},                   \tag{13}
\]
where the second numerator means the square of the real part. Indeed a real circle point near the contact at height \(t\) has horizontal displacement with normal component \(\Re((\zeta-t)^2/\lambda_i)/2\) through second order. To see it, put the horizontal displacement \(Y\) in the null equation: \(2\lambda_i(n_i+i v_i)\cdot Y=Y^2+(\zeta-t)^2\) with invertible real-linear horizontal left side. Add the signed distance curvature term \(\kappa_i t^2/2\) and minimize the quadratic with positive second derivative \(L_i\) in \(t\). This proves (13). In particular \(P_1,P_2\) have the **same strictly negative real Laplacian**, namely \(-\eta_i/(L_i|\lambda_i|^2)\) by (12) and Section 3.

At either frame consider the two-dimensional real space of variations with foot velocity \(X e\) and vertical tangent velocity \(Y e\). These are allowed independently since the vertical direction is principal. Realize them by smooth paths of frames with parameter \(\epsilon\); at each frame use the same such paths for all incidences there. The induced first variation of the vertical target coordinate is
\[
                     T_i(X,Y)=(1+\lambda_i\kappa_i)X+i\lambda_i Y .  \tag{14}
\]
This is independent of the parameter variation along the ruling, and is a real-linear isomorphism by \(L_i>0\). At a given frame take the angular probability in the positive quadratic norm
\[
                 \mathcal B_i(X,Y)=
       (\kappa_i X n_i+Y v_i)\cdot(c_0^{-2}I-S)(\kappa_i X n_i+Y v_i).
                                                                         \tag{15}
\]
This means uniform angle on its unit ellipse under any linear reduction to the standard unit circle. The norm depends on the frame alone, not on which target is being examined.

We claim that \(T_2^{-1}T_1\) is an isometry for these norms. For the proof use the exact ellipsoid in place of the core. Give the target vertical velocity \(\zeta\) and zero horizontal velocity. There is a path retaining both contacts since the two clearance differentials are independent horizontal differentials and vanish on that velocity. The feet and frames are smooth by strictness. Their foot velocities are purely vertical by the horizontal equation in the verification of (13), also with second-order horizontal target changes. The normal velocities are therefore vertical. So are the tangent velocities by differentiating unit length and tangency to the normal, since the original tangent is horizontal. They give the inverse images in (14).

For any two distinct ellipsoid contacts on one real circle, unit tangents \(E_1,E_2\) to the circle can be chosen to satisfy
\[
                E_2=E_1-2(E_1\cdot d)d,\qquad E_1\cdot S E_1=E_2\cdot S E_2.
\]
The first equation is reflection along the chord, with its current direction \(d\). For the second use \(E_i\cdot S p_i=0\) and \(d\cdot S p_2=|p_2-p_1|\,d\cdot S d/2\). Substitution gives \(E_1\cdot S d=(E_1\cdot d)d\cdot S d\), proving the equality. Now \(E_i\) is normal to \(n_i,v_i\) and initially vertical up to sign. The horizontal derivative of this unit vector is therefore \(\pm(\kappa_i X n_i+Y v_i)\) up to overall sign. Taking the coefficient of \(\epsilon^2\) in \(c_0^{-2}-E_i\cdot S E_i\) gives (15). The coefficients agree, proving the claim. Only ellipsoid jets already shared by the core are used in the resulting angular law.

### 6. Opening branches by frame perturbations

Fix a retained arc limit with nonzero jet test at an ordinary contact or a nonreal joint contact of positive slope \(s\). First work from the first foot, so \(a=a_*\) on the incoming ruling and \(b_*=H(a_*)\). Use perturbations of Section 5 with \(\epsilon>0\). For a single ordinary contact use the same (14), valid by strictness, and any uniform angular probability (15) at that frame. Its curvature and tangent are those along the ellipse. In the rules below \(\zeta=T_1(X,Y)\). Every rule counts ordinary graphs obtained for all sufficiently small positive \(\epsilon\) in that direction. Distinct counted graphs at the same perturbed frame count separately.

* At an ordinary limit, every common branch contributes its full weight.
* At a joint limit a common branch (10) with \(c_j\ne0\) contributes one at the first end if \(\Re(c_j\zeta)>0\).
* For (10) with \(c_j=0\), the first end receives one if
\[
               P_2(\zeta)-s P_1(\zeta)+\Re(d_j\zeta^2)>0 .           \tag{16}
\]
* For (11), the first end receives one for each of the \(p\) roots \(R\) of \(L R^p=\zeta\) with \(\Re R>0\).

Here all coefficients without an argument are evaluated at the limit. At the second end interchange the roles and use the same \(\zeta\) by (14)–(15). Then the tests are opposite. In the first-order case the inverse graph coefficient becomes \(-c_j/s\), and in (16) the expression is multiplied by \(-1/s\). For (11) the leading displacements become \(-R/s\) by replacing \(b-H(a)\) with \(a-H^{-1}(b)\). For \(s\ne1\), the zeros of all sign tests occupy zero angular probability: the linear and root tests are immediate, and (16) has nonzero Laplacian by (13). Thus for each joint incidence with \(s\ne1\) the expected counts at its two ends add to \(n_*\).

We prove that the rules give genuine graphs. Let \(\tilde p,\tilde n,\tilde v\) be the first perturbed frame data. Consider the lines
\[
             Z=\tilde p+\lambda(\tilde n+i\tilde v)+q n_1/\eta_1,
                         \qquad 0\le q\le q_0                         \tag{17}
\]
for a fixed small \(q_0>0\). Use \(b\) as complex coordinate along the line locally, since the unperturbed ruling derivative is nonzero in that coordinate. At \(\epsilon=0\) the first coordinate \(a=a_q\) is independent of \(b\), \(a_q=a_*+q+O(q^2)\), as the horizontal gradient of \(\Re a\) is \(\eta_1 n_1\) and the argument derivative on the normal vanishes. For \(q>0\) the center \((a_q,H(a_q),0)\) lies in the regular open plane region, by positive slope or the second endpoint being interior. For all \(q\) the perturbed \(a\) is \(a_q+O(\epsilon^2)\) at fixed \(b\) since the frame variations are vertical. The vertical coordinate is \(\epsilon\,\zeta_q(b)+O(\epsilon^2)\), with \(\zeta_0(b_*)=\zeta\ne0\) and smooth dependence. All expansions here have bounded derivatives in \(q,b\) on small fixed charts, to any prescribed finite order after retaining sufficiently many terms. The first clearance is zero at \(q=0\) for every nearby parameter by strict local minimization at the perturbed foot, and strictly positive for \(q>0\) by its positive \(q\)-derivative, uniformly after shrinking.

Use smooth extensions across the real clearance faces in these calculations. For each \(q\) expand at the unperturbed center, with \(r=b-H(a)\) in the extended plane chart. At the center including \(q=0\) all needed Taylor jets are holomorphic jets, and the coefficients obey the identities from Section 4 by passage to the limit. In particular \(z\)-free terms start at \(r^m\), and all terms have total order at least \(l\). Uniformly for \(0\le q\le q_0\), in the variable \(b=H(a_q)+\epsilon R\) the first equation divided by \(\epsilon^l\) has limiting polynomial the leading degree \(l\) polynomial at the center evaluated on \((R,\zeta_q(H(a_q)))\). Thus every finite slope (10) gives a simple rescaled root. For the possible (11) use \(b=H(a_q)+\epsilon^{1/p} R\) and divide by \(\epsilon^{m/p}\). The limit is a nonzero factor times
\[
                R^{l-1}\{\zeta_q(H(a_q))-L(a_q)R^p\}.
\]
Indeed the terms of lowest weighted degree for weights \(1,p\) are \(r^m\) and \(r^{l-1}z\), as also follows from the product in Section 4. The coordinate error \(a-a_q=O(\epsilon^2)\) does not change these leading terms. The nonzero roots are distinct and remain separated on a small fixed \(q\)-interval.

For precision, substituting \(\epsilon=\delta^p\) for the second scaling and \(\epsilon=\delta\) for the first gives smooth equations in the real variables \((q,\delta,\Re R,\Im R)\) after division. All coefficients in powers of \(\delta\) below the divisor order vanish for each \(q\) by the stated center jets, so this follows by smooth Taylor division with parameters, also one-sided in \(q\). The real implicit theorem at the simple complex roots therefore gives distinct smooth branches up to \(q=0\), converging with first \(q\)-derivatives to the unperturbed target paths in the original coordinates. For the finite branches,
\[
       b=H(a)+c_j(a)z+d_j(a)z^2+o(\epsilon^2)
\]
on these roots at \(q=0\), using smooth extensions of the coefficient jets. This follows by matching the next coefficient in the finite scaling: at the simple root the derivative in \(R\) is nonzero, and the jets satisfy the implicit identity (10) through that order. Equivalently substitute this expression in the divided equation to order one in \(\epsilon\). In particular when \(c_j(a_*)=0\) its linear term in \(z\) is \(O(\epsilon^3)\) there. The ambient gradients on the finite roots after scaling by \(\epsilon^{1-l}\) approach nonzero multiples of the corresponding conormals \(db-H'da-c_j dz\); this follows by differentiating the leading polynomial at the nonzero direction of a simple line. On the tangent roots, scaling by \(\epsilon^{(1-l)/p}\) gives nonzero multiples of \(dz\), since the derivative of \(r^{l-1}z\) in \(z\) has the leading order and the \(r\)-derivatives have strictly higher order. These statements concern the complex jets where the fields are genuine, with the same limiting real derivative expansions on the extensions. In particular the gradients are nonisotropic near the limits, and the roots are simple in the ruling parameter wherever genuine, by the rescaled implicit equations.

At \(q=0\) for a joint point, \(\Re(a-a_*)=O(\epsilon^2)\). The second clearance has leading term \(\epsilon\Re(c_j\zeta)\) in the moving linear case, or \(\epsilon^{1/p}\Re R\) in the tangent case, since its first differential is \(d\Re b\). For the stationary finite slope both horizontal changes have order \(O(\epsilon^2)\). First clearance zero then gives \(\Re(a-a_*)=-\epsilon^2 P_1(\zeta)+o(\epsilon^2)\). The second clearance has leading coefficient (16) at order two. For every strictly positive choice in the rules the other clearance thus stays positive at \(q=0\); it stays positive throughout the path since its derivative along the actual implicit path is close to the unperturbed positive derivative \(s\) near zero. In the ordinary case there is no second constraint. Compact separation of all other circle portions keeps the fields genuine on the entire path for \(q>0\). The marking agrees by the local connected side and continuation from the open plane center at \(q_0\).

At the fixed positive \(q_0\) the selected common branches truly carry \(G=0\) as an ambient identity. The perturbed simple roots there lie on the selected branches by the separated scalings and the analytic factorizations. This includes all \(p\) roots for a common (11). Propagate along the path by local implicit uniqueness and holomorphic identity. The endpoints at \(q=0\) are strictly ordinary and are regular common graphs by Section 2. This proves the rules. The argument at the other end uses exactly the same parameter construction with the roles reversed.

### 7. Total cost of the plane curves

Let \(\mathcal S\) be the retained plane portions in Section 4. We always count with the weight \(n_*\) there. We discuss finite limits with the corresponding \(J\ne0\). The two limiting orders \(m,l\) are unambiguous, since the pure derivatives through order \(m-1\) vanish and that of order \(m\) does not, with the analogous exact test on the ambient order. At an ordinary limit or a positive-slope joint limit at most one retained plane arc germ occurs at a specified marked point: use uniqueness for the implicit derivative equation and connectedness in Section 4. For nonreal slope the implicit equation still gives the unique extended first derivative at the point. Countable charts suffice throughout.

At a joint limit use \(s=H'\). If \(\Im s\ne0\) the incidence is isolated among joint points of that chart, since \(d\Re H(i\theta)/d\theta=-\Im s\). For \(s>0\) the relation of boundary angles is locally the restriction of a smooth increasing diffeomorphism with derivative \(s\). At a real diagonal endpoint \(\psi=-\theta\) modulo \(2\pi\), so among such positive-slope incidences the real ones are isolated on the diagonal in each chart. Thus these two discarded sets have zero length in both projections.

The case \(s=1\) has length zero. Otherwise take a positive-length subset in one chart. The portion \(\Re a>0,\ \Re H(a)>0\) is locally a connected Lipschitz epigraph in the horizontal direction, and the holomorphic function \(H'-1\) has bounded values there and zero boundary values on positive length. It vanishes identically: enclose a smaller such boundary portion retaining positive length in a rectifiable Jordan region, map from the disk and use mutual absolute continuity of harmonic measure and arclength by the F. and M. Riesz theorem. A bounded nonzero holomorphic function on the disk cannot have zero boundary values on a set of positive measure, by Jensen's inequality and Fatou's lemma applied to the negative logarithm, centering at a nonzero point. Thus \(b=a+i\gamma\) for a real constant. Both fields vanish along that graph. Continue on \(\widehat\Phi(y)=e^{i\gamma}\Phi(x)\) out to comparable infinity on the marked cover by identity, contradicting Section 3. The same reasoning by a constant unimodular quotient excludes any interior open equality \(u=v_0\).

At each endpoint angle of a given side, every retained ordinary incidence costs its full \(n_*\) units of angular probability by Section 6. For joint nonreal incidences with \(s>0,\ s\ne1\), write \(p_1^*,p_2^*\) for the expected numbers given by the sign rules. They add to \(n_*\). On either side the sum of all the assigned probabilities at one angle is at most one. Indeed, for any finite collection of the incidences take the same perturbation paths in that frame. Except on a null set of directions all tests are strict. Every graph counted for that perturbation is obtained at the very same perturbed frame, for sufficiently small positive perturbation. Distinct limiting positions or markings stay distinct. Within a marked incidence the separated roots give distinct graphs too. Section 2 permits only one. Integrating and taking finite sums proves the bound.

Write \(I_{\rm ord}\) for the total angular integral of ordinary counts on both circles. Then
\[
         I_{\rm ord}+\int\sum_{\rm joint} n_* \min(1,s)\,d\theta
                            \le 4\pi .                               \tag{18}
\]
Indeed \(n_*\min(1,s)\le p_1^*+s p_2^*\); use angular change of variable on the second summand. These counts are measurable. For fixed orders exhaust by compact pieces of the closure retaining the nonzero jet tests and the indicated slope and incidence conditions, using the implicit charts. The labels of common branches are locally constant by continuation on the connected open side with the simple coefficient labels, and their probabilities are measurable by the sign formulas. Use countable graph charts for the single and joint incidences, then disjointify on the incidence space, with the angle projections locally one-to-one there. This justifies the count with multiplicities and the changes of angle.

Set \(f=\min(u,v_0)\) and \(\mu=-\Delta f\) on \(\mathcal S\), without including the weights in the definition of \(\mu\). The Laplacian includes area in conformal coordinates. This measure is positive with density \(|\nabla(u-v_0)|\) times arclength on regular equality arcs by the jump formula. Critical equality points are locally isolated by nonidentity and have no atoms by bounded first derivatives and excision.

For a finite collection of orders \(m,l\), restrict to those parts. Choose a smooth convex nonincreasing function \(\chi\) on \([0,\infty)\) equal to one at zero and zero from one onwards. For \(R>1\) use
\[
         \chi_*=\chi\big((u+v_0)/R+\epsilon\log(C_R/|J|)\big)
\]
on \(u+v_0<2R\), zero elsewhere, with \(\epsilon>0\). Here \(C_R\) exceeds all the jet products in modulus on this bounded range for the selected orders, by Section 1. These cutoffs are subharmonic by convexity applied to harmonic arguments. The closure of their supports lies on a compact marked set of finite targets with \(|J|\) bounded below. Their supports on \(\{f\ge h\}\) for \(h>0\) are compact in the retained locus by Section 4 and local constancy of the labels. The use of the harmonic sum in the cutoff avoids any direction restriction at infinity.

For almost every \(h>0\),
\[
              \int_{f>h} n_*\chi_*\,d\mu
                \le\int_{f=h} n_* \chi_*|\nabla f|\,d\sigma .         \tag{19}
\]
Indeed use a smooth convex approximation \(\varphi\) of \((f-h)_+\) as a function of \(f\), with second derivative an approximate identity just to the right of \(h\). The chain rule on the harmonic pieces with the same jump gives
\[
       \int n_*\chi_* \varphi'(f)\,d\mu
        =\int n_*\chi_* \varphi''(f)|\nabla f|^2-
                         \int n_*\varphi(f)\Delta\chi_* .
\]
Use compact auxiliary cutoffs equal to one near the joint support. The weights are locally constant. The last term is nonpositive and coarea and differentiation of integrals give (19). For almost all levels the ties on the level have zero length by the area-null equality set and coarea on the two regular projections.

On \(u=h,\ v_0\ge h\) the level density is \(|d\theta|\), and on the other piece it is \(|d\psi|\). For fixed cutoffs counts at fixed angle in the support are uniformly bounded as \(h\downarrow0\), by finitely many implicit derivative charts covering the compact closure, simple for both projections. Any subsequential limits at a fixed angle are ordinary or joint limits retaining \(J\ne0\). Distinct points in a simultaneous count cannot coalesce by the same local uniqueness, with unchanged weights at ordinary and positive-slope joint arrivals. In the first count at a joint limit \(a=h+i\theta,\ \Re H(a)\ge h\) gives \(\Re s\ge1\) by first variation on the smooth extension. Thus only \(s>1\) matters almost everywhere. For the other count it is \(0<s<1\) by the reciprocal test. The two upper counts therefore integrate to at most (18), using the angle change in the second count. Reverse Fatou with the uniform bound along good levels tending down to zero in (19) gives \(\int n_*\chi_*\,d\mu\le4\pi\). Let \(\epsilon\downarrow0\), then \(R\uparrow\infty\), then exhaust the orders to obtain
\[
                           \int_{\mathcal S}n_*\,d\mu\le4\pi.          \tag{20}
\]

### 8. Real wall contributions

<!-- analytic -->

Use the compact contact sets of \(H,H'\) on \(L\), with lengths \(e_H,e_{H'}\) measured by the angle of \(\Phi\). They are disjoint by inclusion and the tangency exclusion. Outside its contact set a given wall must be met by the plane ray
\[
                     x=\Phi^{-1}(R e^{i\theta}),\qquad 1<R<\infty ,
\]
since the starting point is in the open material and the ray reaches infinity. We show that almost every such angle contributes on real regular plane arcs with the weights of Section 4, even at a conormal vanishing along an entire arc.

The plane intersection of either real analytic wall off the core is locally a real analytic zero set, with no plane interior on the exterior of the ellipse since the total cannot vanish there identically by continuation along the plane to infinity. On a ray as displayed, each meeting is isolated by the same analytic continuation. In coordinates \(\rho=\log R,\theta\) use the real analytic wall equation, complexified, and prepare in \(\rho\) about each meeting as a monic polynomial times a unit. Outside a discrete set of angles in the chart its distinct roots vary locally analytically: take the square-free part over the meromorphic field in the angle, excluding poles and zeros of its discriminant. A real root there remains real locally by conjugation and uniqueness as a distinct root. Countably many charts give real analytic arcs with varying angle at almost every required angle. These are regular as reduced plane arcs. In particular their complexifications have both derivatives of projection nonzero since \(a=\rho+i\theta,\ b=\rho-i\theta\) on real arcs. Use the physical marking.

Along each such arc, away from discrete exceptional points locally, the first field on the plane vanishes to finite locally constant order \(m\) along the complexified arc. This follows by expansion in \(b-H(a)\) and nonidentity in the plane. Both pure derivatives of order \(m\) are nonzero after discarding isolated zeros, since \(H'\ne0\). The ambient transverse order \(l\) is likewise locally constant after discarding isolated zeros. The first homogeneous term at a real point with this order is a homogeneous harmonic polynomial on the two-dimensional real normal space to the real arc, extended complex linearly. Indeed the expansion has no transverse terms of lower degree along the arc, so its ordinary leading term is that transverse polynomial in linear normal coordinates, and harmonicity follows by the equation. This applies to order one as well. In real orthonormal normal coordinates \(s,t\) the polynomial has the form
\[
                       c_+(s+i t)^l+c_-(s-i t)^l .
\]
Both coefficients are nonzero: it vanishes along the real normal-plane line given by the real wall tangent, and one nonzero pure null power could not do so. Thus it has \(l\) distinct lines, none with isotropic normal. This verifies the remaining jet tests in Section 4. The real wall germ complexifies to a smooth common hypersurface through the arc, and is one of the analytic factors there by the product factorization. Each real wall therefore supplies at least one unit in \(n_*\). Even if both walls contain the very same plane arc they give different factors by the tangency exclusion. Isolated intersections or the isolated exceptional angles do not affect the count.

Finally the real arc lies on \(u=v_0\), and in the complex coordinate \(\theta=(a-b)/(2i)\) on this curve,
\[
                       f=\Re((a+b)/2)-|\Im\theta|.
\]
Consequently \(d\mu=2|d\theta|\) there. Applying change of variable along the real arcs (disjointifying the chart cover on each wall, and using the distinct factors when plane arcs coincide) gives
\[
                  2(2\pi-e_H)+2(2\pi-e_{H'})\le4\pi
\]
by (20). Hence the disjoint compact contact sets cover \(L\): any open gap has positive angular length. By connectedness one of the two is the entire ellipse. The claimed trace test follows by agreement with that realizer.


