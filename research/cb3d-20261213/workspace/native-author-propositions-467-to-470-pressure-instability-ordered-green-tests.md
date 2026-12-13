# Proposition 467. The required positive coefficients are locally unbounded at every original free-end datum

## statement

Fix any original \(D\), any \(x_*\in\partial D\) and the prescribed \(k,d\). There exist original solids \(D_n\) containing \(D\), agreeing with it outside \(B_{1/n}(x_*)\), with the same genus and with wall areas tending to that of \(D\), such that
\[
 F_{D_n}\longrightarrow F_D\quad\text{in }C^\infty(S^2),\qquad
 \inf_{\substack{b\in\mathbb C^3\\ |b|=1}}
                M_{D_n}\!\left(\Re(b\cdot\nabla s_{D_n})\right)
                                         \longrightarrow\infty .    \tag{467.1}
\]
The actual fields converge with all derivatives on every compact subdomain of \(G_D\), including full fixed free collars. In particular all point forces (464.2) for the finite list in Proposition 465 converge. This is an instability result and does not equate two different finite columns.

## proof

For a fixed stage use a small open ball in the exterior portion of \(B_{1/n}(x_*)\) accessible from a small normal wall collar there. It contains points \(y_1,y_2\) with \(z_i=U_D(y_i)\) linearly independent over \(\mathbb R\). Otherwise a real quadrature vanishes on that ball and hence on the connected exterior, impossible by the unit plane at infinity. Consequently there is \(\delta>0\) such that
\[
      \sum_{i=1}^2 |z_i|\,|\Re(z_i b)|\ge 2\delta
                          \quad (b\in\mathbb C^3,\ |b|=1).
\]
This follows by compactness and real invertibility for each of the three coordinates. Take two small disjoint neighborhoods where the paired inequality remains valid with \(\delta\), and put \(m\) distinct points in each, for \(m\) as large as needed **before** choosing a satellite radius. All these choices may depend on the stage.

Temporarily add disjoint closed balls of equal small radius \(r\) about the \(2m\) points \(y\). On every added sphere the genuine pressure of this finite problem obeys
\[
     q(y+r\omega)=U_D(y)/r+O(1),\qquad \omega\in S^2.                \tag{467.2}
\]
For detail use the outgoing Green kernel with zero Dirichlet data on \(D\), obtained by adding to \(\Phi(x-z)\) the exterior solution cancelling its trace. The correction is smooth in both entries on the fixed placement neighborhoods by smooth dependence on source position and interior estimates. Express the new total as \(U_D\) minus single layers of this kernel on the small spheres. For unknowns \(r q(y+r\omega)\) the diagonal rescaled trace is the unit Newton single layer plus \(O(r)\) and the off-diagonal traces are \(O(r)\), from \(H^j(S^2)\) to \(H^{j+1}(S^2)\) for fixed \(j\). Indeed the smooth kernels have factor \(r\). For the free diagonal use \(e^{ikr|\omega-\omega'|}/(4\pi|\omega-\omega'|)\). Its difference from the Newton kernel has size \(O(r)\) with bounded weak first derivatives \(O(r^2)\) by expansion, and rotation commutation gives the higher estimates. The Newton operator has harmonic eigenvalues \(1/(2\ell+1)\) by the regular and decaying harmonic extensions and the derivative jump. It is invertible between the indicated spaces and fixes constants. Thus perturbative inversion gives \(r q=U_D(y)+O(r)\) in a fixed \(H^j,\ j>1\). The layer density is the actual conormal by the jump and the zero field inside each small ball, which is below its first Dirichlet frequency. This proves (467.2) and gives convergence to the old field in every fixed number of derivatives off the placements and of all prescribed far-field derivatives as \(r\downarrow0\). No estimate uniform in the placement count or spacing was assumed.

On each added wall, \(\nabla s=q\omega-ikdp\), so its contribution to the first integral of (464.1) converges uniformly in unit \(b\) to
\[
             |U_D(y)|\int_{S^2}|\omega\cdot\Re(U_D(y)b)|\,d\omega
                      =2\pi|U_D(y)|\,|\Re(U_D(y)b)|.
\]
Choose \(m\) to make the total lower bound exceed \(4n\), then \(r\) small for a lower bound \(3n\), as small a far-field error in \(C^n\) as desired, and total added area below \(1/n\).

Connect the satellites to the original wall inside the chosen small neighborhood by a finite embedded tree of thin tubes with disjoint normal attachments. One may choose disjoint arcs from separate wall disks to the individual spheres, perturbing their interiors in three dimensions to avoid each other, and work throughout in the fluid side of a local wall chart. Trim tiny attachment disks on the spheres before choosing widths, leaving a uniform lower bound \(2n\) on the remaining closed patches. This is possible by boundedness at this finite stage, uniformly for the compact coefficient sphere. Round outward, retaining the old open material and the protected patches. As widths tend to zero at fixed placements and radii, the capacity cutoff and truncated-domain argument of Proposition 460 gives convergence to the finite separated solve. Local boundary estimates give convergence of conormals uniformly on the protected smooth patches, and the free sphere representation gives convergence of every prescribed far derivative. The joined boundary is a connected sum with spheres, has the old genus, and bounds a connected material with connected exterior. The tube areas and changes at the finitely many lips can be made arbitrarily small by decreasing widths. Choose positive widths retaining a lower bound \(n\), and take both far errors smaller than \(1/n\) in \(C^n\).

Finally the entire enlargement lies in a ball of vanishing capacity at \(x_*\). The same truncated argument with strong approximants avoiding this ball gives convergence in local \(H^1\) of the zero extensions to the original solve. Interior estimates yield the asserted free-fluid convergence. This proves (467.1). The example uses many pressure-bearing patches because a single diverging point pressure, as in the mechanism of native record 72-QBW7, need not give a diverging surface integral.

# Proposition 468. No continuous local bilinear operation on solution germs can produce a Helmholtz solution

## statement

Let \(O\subset\mathbb R^3\) be open and \(L=\Delta+k^2\), \(k>0\). Suppose for every open \(V\subset O\) we have a continuous bilinear operation on two smooth \(L\)-solutions in \(V\), giving a smooth \(L\)-solution there, compatible with restriction to all smaller open sets. Use the topology of smooth convergence on compact subsets. Then the operation is zero. It suffices to work locally on balls. Real bilinearity on complex solutions is allowed. In particular the second variation of any twice continuously differentiable local rule with these solution spaces vanishes, also at a nonzero background where the rule is defined on compatible open neighborhoods of the restrictions of that background.

No bound on the number of derivatives read by a local rule is assumed.

## proof

Treat complex bilinear operations \(B\) first. Use complex bilinear dot products and write \(e_a(x)=\exp(a\cdot x)\). For any \(a=ik\omega,\ b=ik\omega'\) on the real direction sphere choose null vectors \(\lambda,\mu\) in \(a^\perp,b^\perp\), respectively, such that
\[
          c=\lambda+\mu,\qquad c\cdot c\ne0 .
\]
Each perpendicular plane contains two distinct null lines and two nonproportional null vectors in three complex dimensions cannot be orthogonal. Now \(e_{a+t\lambda},e_{b+t\mu}\) are solutions for every complex \(t\). Set
\[
 H(t,x)=B(e_{a+t\lambda},e_{b+t\mu})(x),\quad
 A(t,x)=e^{-tc\cdot x}H(t,x)=\sum_{j\ge0}a_j(x)t^j .
\]
These are entire in \(t\) locally in the smooth topology by the power series for the inputs and continuity. On each compact real box in \(O\), for every \(\epsilon>0\),
\[
                     |A(t,x)|\le C_\epsilon e^{\epsilon|t|}.          \tag{468.1}
\]
Indeed cover the box by finitely many arbitrarily small balls with closures in \(O\), using concentric smaller closed balls to cover. On each use the continuity bound for the output there by a product of finitely many seminorms of the inputs in the larger ball, by restriction compatibility. Removing the exponential at the point of evaluation leaves only the variation of the two exponents on the ball, and a polynomial in \(|t|\) depending on the ball. This proves (468.1). Cauchy's estimate with radius \(j/\epsilon\) implies \(\limsup_j\|j!a_j\|^{1/j}=0\) uniformly on the real box.

We need this same estimate on a **fixed complex neighborhood** of each interior point. On a sufficiently small complex polydisc there is first the weaker bound \(|j!a_j|\le C^{j+1}\). Indeed \(H\) has a continuation there by its ordinary Green representation from a small real enclosing sphere. The kernel and its normal derivative extend holomorphically in the target on a fixed complex neighborhood since the squared distance stays near strictly positive values. The Cauchy data on the sphere grow at most exponentially in \(|t|\) by the original continuity bound. This proves the weaker estimate by multiplication by the exponential and Cauchy's formula in \(t\).

Take a real cube centered at the point, with the corresponding complex coordinate discs inside this polydisc. In the first complex coordinate, use the upper and lower half discs with real diameter in the cube. On the diameter the functions \(j!a_j\) are bounded by \(\delta^j\) for large \(j\), with arbitrary \(0<\delta<1\), and on the arc by \(C^{j+1}\). In the concentric disc of half the radius the harmonic measure of the diameter is bounded below by an absolute positive constant on either side, by positivity and continuity up to the middle of the diameter. Applying the subharmonic maximum principle to the logarithm gives a uniform bound \(\delta^{\alpha j}C^{j+1}\) there with \(\alpha>0\). This argument can equally use continuous boundary data supported on the diameter and equal to one on its middle three quarters. Thus the root limit is zero with that coordinate complex. Repeat for the two remaining coordinates to obtain the desired fixed complex polydisc.

The equation \(L H=0\) gives for each \(j\)
\[
        (c\cdot c)a_j=-2c\cdot\nabla a_{j+1}-L a_{j+2}.             \tag{468.2}
\]
Iterating \(N\) times expresses \(a_j\) as a sum of constant-coefficient derivatives of \(a_{j+l}\), \(N\le l\le 2N\), of orders at most \(l\), with total absolute coefficients bounded by \(C_1^N\). Cauchy estimates at the center bound the derivatives by \(l! C_2^{l+1}\delta^{j+l}/(j+l)!\) for sufficiently large \(N\) with any fixed \(\delta>0\). Choosing \(\delta\) small makes the sum tend to zero. This proves \(H=0\), in particular at \(t=0\), for all choices of \(\omega,\omega'\).

For clarity, finite linear combinations of these real-direction planes approximate any local solution on smaller concentric balls. Expand the solution on spheres around the center in spherical harmonics. Smoothness at the center selects the regular radial solution \(j_\ell(kr)\) in each degree. At a sufficiently small positive radius the angular series with these radial factors converges on smaller balls with all derivatives, for instance by smooth convergence of the angular series on a bounding sphere below the first Dirichlet frequency and interior estimates. Each regular mode is the integral of planes against a spherical harmonic up to a nonzero factor. One can see this by expanding the exponential in powers, integrating against a trace-free harmonic tensor of rank \(\ell\) and using the rotationally invariant spherical moments. The first nonvanishing term contracts that tensor with \(x^{\otimes\ell}\) with nonzero coefficient, and each higher term multiplies the same harmonic by a power of \(|x|^2\). The radial equation fixes the mode. Such integrals are limits of finite sums. Restriction and continuity now give the result at every point. A real bilinear operation on complex solutions splits on the two real components of each input, and complexification on each pair gives the same conclusion. The second derivative in the last assertion is a bilinear operation of exactly this kind.

# Proposition 469. Only disjoint pairs can carry singular Green contacts in any number of copies

## statement

Let \(O\subset\mathbb R^3\) be open. Take any smooth kernel \(K(x_1,\ldots,x_n)\) on pairwise distinct points of \(O\), solving \(L=\Delta+k^2\) in each variable there. There is **no size or distributional extension assumption** along the diagonals. For distinct labels \(i,j\), a local solution \(f\), and all remaining points distinct, define
\[
 R_{ij}^f K=\int_{|x_i-x_j|=r}
            (K\,\partial_{\nu_i} f(x_i)-f(x_i)\partial_{\nu_i}K)\,dS_i
\]
on sufficiently small spheres. This removes \(i\) and retains \(j\). Every iterated contact using a label already retained by a previous contact vanishes. More precisely the first contact is regular through coincidences of \(j\) with any other remaining single label, with all the others distinct. After several contacts the retained variables can coincide freely with each other and with any unpaired variables. Only collisions between two still unpaired variables can remain.

One has an exact finite expansion of \(K\) in terms indexed by partial matchings of the labels. In each term the only allowed singularities are those of its disjoint pairs. For each pair \(i,j\) with \(i<j\) the term, as a function of \(x_i\), is the outgoing fundamental solution with source at \(x_j\) acted on in its source variable by a continuous linear local map from solution germs to solution germs. The map can depend on the other variables. No finite differential order or separation into a finite sum of products of one-pair kernels is asserted.

## proof

Green's identity gives independence of the small sphere and permits a fixed contour surrounding \(x_j\) on each small neighborhood. This proves that \(R_{ij}^f K\) is a solution in all remaining variables separately. Hold the points other than \(i,j,l\) fixed. For \(f,g\) on a ball avoiding these points, the second contact
\[
                         R_{jl}^g R_{ij}^f K
\]
is a local continuous bilinear map from the two solutions to a solution in \(x_l\). Indeed compute the outer integral over a small fixed sphere enclosing a neighborhood of \(x_l\), and the inner integral over small spheres about its integration points avoiding \(x_l\). All needed derivatives are continuous on separated compact contours. For the inner integral one can also use fixed contours on finitely many patches to differentiate in \(x_j\). Both contours may be shrunk inside any prescribed neighborhood, so the map commutes with restriction. Proposition 468 makes it zero. The same argument gives \(R_{lj}^g R_{ij}^f K=0\), with the variable used in the second test now \(x_l\).

For a solution \(v\) punctured at \(y\), zero contact against every local \(g\) implies removability. Use \(\Phi(x-z)=e^{ik|x-z|}/(4\pi|x-z|)\), so \(L_z\Phi=-\delta_x\). On a fixed ball about \(y\), the representation at \(x\ne y\) equals the regular outer integral of \(\Phi\partial_\nu v-v\partial_\nu\Phi\) plus the inner contact of \(v\) against \(\Phi(x-\cdot)\) on a sphere avoiding \(x\). This proves the claim, as the last test is regular near \(y\). It proves joint smoothness with the other variables at an isolated two-point collision by using a fixed outer contour enclosing the varying puncture. Separate equations persist by continuity. In particular the first contact has the regularity claimed for its retained label.

Here is the full expansion, including simultaneous collisions. Allow a set of active labels and assume a kernel is already smooth and separately a solution except when two **active** labels coincide. Initially all labels are active. With distinct active points other than \(i\), set
\[
 S_{ij}K(x_1,\ldots,x_n)
            = R_{ij}^{\Phi(x_i-\cdot)}K,\qquad i<j
\]
for active \(i,j\). The right hand side uses a dummy integration variable in place of \(x_i\). By the preceding argument this is smooth except for \(x_i=x_j\) and coincidences among the active labels other than \(i,j\). In detail, when \(x_i\ne x_j\) use a contact sphere about \(x_j\) avoiding \(x_i\). A coincidence of \(x_i\) with another remaining point away from \(x_j\) causes no difficulty. At a coincidence of \(x_j\) with one other active point use the just-proved removable extension by an outer sphere in the \(j\) variable, within a ball away from \(x_i\). All formulas are smooth also in the inactive variables. Each equation holds off the indicated exceptional sets, including that in \(x_i\) by the equation for \(\Phi\). For fixed other variables the expression in \(x_i\) is outgoing outside a ball when \(O=\mathbb R^3\), directly by the fixed contour formula. It is a local linear operator applied in the source variable by the definition of \(R\).

Choose \(i\) least among the active labels. Remove all its contacts by writing
\[
            K=K_0+\sum_{\text{active }j>i} S_{ij}K .
\]
With the other active points distinct, \(K_0\) extends through all of them in \(x_i\). Indeed near \(x_i=x_j\), the punctured representation just given subtracts precisely \(S_{ij}K\). Each different summand is regular in \(x_i\) there. This is a joint extension using a fixed contour, and so \(K_0\) has one fewer active label. Recursively apply this operation to \(K_0\) and, separately, to the displayed singular terms using only their remaining active labels. In the latter case work on the open parameter set off the already selected pair diagonals. Further contact operations in other variables preserve the local source representation in the selected pair. This follows on distinct configurations by commuting the integrals on mutually separated small contours, and at allowed coincidences by regular extension. To be explicit, for fixed remaining parameters the kernel after any new subtraction is still of the form \(R_{ij}^{\Phi(x_i-\cdot)}\) of the corresponding subtraction on the previous kernel before extraction, wherever the contours are separated. The extension with the retained point meeting an unpaired point follows by the same outer sphere representation, now applied to arbitrary local \(f\) in place of \(\Phi(x_i-\cdot)\). Thus the contact operator itself extends there. The recursion ends after at most \(n\) levels. This proves the expansion and the assertion for multiple contacts. No singular integration on coincident contours is used.

# Proposition 470. Exact reduction of every ordered Green test on whole walls to regular pressure products

## statement

Take \(K\) as in Proposition 469 on all of space. On \(n\) disjoint strictly nested smooth surfaces enclosing the whole solid, indexed from outside to inside, apply in each variable the integral
\[
 {\cal W}_i K=\int_{\Sigma_i}
         (K\,\partial_\nu V_i-V_i\partial_{\nu_i}K)\,dS_i,\qquad
              V_i=U\ \text{or}\ \bar U .
\]
Use the outward normal of the bounded side. The result is independent of the surfaces, including their genera, and is exactly a finite sum of **regular** integrals
\[
        \int_{\Gamma^{n-r}}
                 T(x_{j_1},\ldots,x_{j_{n-r}})
                        \prod_{\alpha=1}^{n-r} q_{j_\alpha}(x_{j_\alpha})
                               \,dS_{j_\alpha},                     \tag{470.1}
\]
where \(0\le r\le\lfloor n/2\rfloor\), \(q_i=q\) or \(\bar q\) according to \(V_i\), and \(T\) is smooth everywhere, solving Helmholtz in every slot. The kernels use only \(K\), the ordering, the conjugation choices and the incident plane. This includes all limits as the surfaces tend to the true wall while remaining in this order. Every term separately agrees for any two original realizers of the same column. For different orderings the kernels can change.

## proof

At any step use indices in their original order. For the first remaining variable \(i\), remove all its contacts as in Proposition 469, using the outgoing fundamental solution if \(V_i=U\) and its incoming conjugate if \(V_i=\bar U\). Write \(p_i=p\) or \(\bar p\) accordingly. The regular remainder in variable \(i\) can be integrated all the way down to the actual wall, giving simply an integral against \(q_i\). This is legitimate even while the other surfaces remain fixed, because that remainder extends through all the corresponding points. Its regular variable may for now be carried as a parameter, leaving that wall integration until the end.

On a contact summand \(S_{ij}K\) the result of the \(i\)-integration is precisely
\[
                                R_{ij}^{p_i}K .
\]
Indeed the small sphere in its definition can be chosen strictly inside \(\Sigma_i\). Pairing the fundamental solution in \(x_i\) with \(p_i\) on \(\Sigma_i\) returns \(p_i\) at its source, with the same rule for derivatives in the source. Pairing with \(V_i-p_i\) gives zero, by Green's identity out to infinity for two outgoing or two incoming waves. The retained variable \(j\) in this resulting kernel is regular through all other single points. As subsequent operations are made, previously regular variables stay regular by the fixed contour arguments in Proposition 469. In particular a later contact cannot remove \(j\) or have \(j\) as its center. This proof also works by integrating all still regular parameters on their original contours until the very end, when the final kernels are jointly smooth. Each contact removes one variable and retains one, and recursion gives exactly (470.1) with the stated bound on \(r\).

For any entire Helmholtz test \(T\) in one slot, the pairing with the pressure is its Green integral with \(V_i\) on any fixed large sphere. This depends only on the free-end germs. Apply this successively in (470.1), using distinct fixed large spheres if desired. It proves the claimed equality, including when the physical fields differ in bounded components of the joint fluid. Alternatively, one can directly move all the nested original integrals to distant spheres, starting at the outside. The reduction proves in addition that singularities in arbitrary numbers of these integrals produce no irreducible three-variable contact or unsupplied diagonal density.

This does not identify two pressure measures from (470.1). Entire separate tests of the pressures already agree by the single-column hypothesis. In particular no fixed finite combination of such tests continuous in their values can universally return the positive coefficient of Proposition 467, since the integrals on fixed distant surfaces converge along its sequence. Nonordered intersecting surfaces, additional singular sets of the kernel, or unknown dependence on the specific obstacle require separate arguments.
