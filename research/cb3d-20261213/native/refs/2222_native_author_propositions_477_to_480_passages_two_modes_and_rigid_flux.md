# Proposition 477. Exponential cost in every fixed open passage where little omitted volume reaches an actual connection

## statement

Fix a ball housing the two original solids, and a closed annulus \(Z\) of positive thickness strictly outside this ball and centered at its center. Let \(\Omega\) be any bounded connected open set containing \(Z\), and \(S\) any compact subset of \(\Omega\). Use a distinct original match in the ball with
\[
 K=\mathbb R^3\setminus E,\quad
 S\cap K\ne\varnothing,\qquad \delta=|\Omega\cap Q|.
\]
No condition is put on the material or the fields outside this passage except the original hypotheses and the stated housing. There are \(c,\delta_*>0\) depending only on the fixed choices and \(k\) such that \(0<\delta\), and for \(\delta<\delta_*\) one has
\[
 \|Pf\|_{L^2(\Omega)}+\|PW_1\|_{L^2(\Omega)}+\|PW_2\|_{L^2(\Omega)}
  \ \ge\ \|Pf\|_{L^2(Z)}
                \exp\!\left(\frac{c}{\sqrt\delta\,\log(1/\delta)}\right).
                                                                    \tag{477.1}
\]
This is uniform in the identity or any one real quadrature \(P\). The norm on \(Z\) is bounded below by a positive constant for the identity, independently of the column. It is bounded below uniformly also for **every** real quadrature when \(\|F\|_{L^2(S^2)}\) stays bounded by a given constant.

In particular the same exponential lower bound, up to changing constants, holds for the sum of the two **global omitted** \(L^2\) norms of the complex fields, and under the angular bound for the least such sum over real quadratures. The passage may be chosen to exclude arbitrary large active chambers. If \(K\) connects two separated closed housings and \(S\) separates those housings in the containing ball, the incidence \(S\cap K\ne\varnothing\) is automatic.

## proof

Use the projected fields and lift as in Propositions 473–476. Cover \(S\) and \(Z\) by finitely many small balls, and connect their centers to a fixed point of \(Z\) by finitely many compact paths in \(\Omega\). We may fix a compact subset of \(\Omega\) containing all these balls and paths with positive clearance. In particular every \(S\)-point connects to \(Z\) through this subset, and a point of \(\partial E\) occurs on such a path starting at \(S\cap K\). Thus \(\delta>0\) by the local exposed geometry. Taking a smaller fixed scale \(s>0\) if necessary, use centers along these paths and in the covering balls with \(B_{128s}\subset\Omega\) and \(128ks\le1\). All points of \(Z\) and the boundary point just found can be connected by chains of at most a fixed number of steps of length at most \(s\) with the same clearance. For example take polygonal paths in the open connected set and use the original finite small balls to reach their chosen centers. Use another finite covering of \(Z\) by \(s\)-balls for the norm comparison below.

Let \(M\) be the left hand side of (477.1), and \(m=\|Pf\|_{L^2(Z)}>0\). By submean on lifted balls about points at height zero, the suprema of all three projected fields on the \(B_{64s}\) are at most \(C M\). On each \(B_{32s}\) the occupied fraction is at most \(C_s\delta\). For small \(\delta\), (473.3) and (473.2) therefore give harmonic replacements of the lift \(u=e^{kt}Pf\) on every \(\mathbb B_{8s}\) about those centers with uniform error
\[
                        C M e^{-c_0/\sqrt\delta}.
\]
Use a common \(C M\) also as an upper bound for the lifted field on these balls, increasing \(C\) as needed. Define \(A(y)=\sup_{\mathbb B_s(y,0)}|u|/(CM)\le1\). For neighbors \(y,z\) in a chain the ball at \(y\) is contained in \(\mathbb B_{2s}(z,0)\). The harmonic estimate gives
\[
          A(y)\le C'\big(A(z)+e^{-c_0/\sqrt\delta}\big)^\alpha ,
                          \qquad 0<\alpha<1.                        \tag{477.2}
\]
Indeed apply submean to bound the harmonic supremum on the ball of radius \(2s\) by its root mean square at \(4s\), then use the three-ball inequality of Proposition 474 at \(s,4s,8s\). The replacement error is added on all three balls.

Choose an initial center \(y\) with \(A(y)\ge c'm/M\), using the finite covering of \(Z\). Iterating (477.2) to the boundary point \(x_0\) gives
\[
              A(x_0)+e^{-c_0/\sqrt\delta}\ge c''(m/M)^b
\]
with a finite fixed \(b\ge1\). If the exponential accounts for at least half this bound then (477.1) follows already. Otherwise in \(B_s(x_0)\) the supremum of \(|Pf|\) is at least \(c''' M(m/M)^b\), since the lifted factor is bounded. Proposition 474 at radius \(16s\) now gives
\[
       \delta\ge\frac{c_1}{(1+\log(M/m))^2
                                   \log^2(3+\log(M/m))}.
\]
This implies (477.1) after reducing \(\delta_*\) and \(c\), by monotonicity of \(t\log(2+t)\).

For the full complex field the angular mean on \(Z\), in the distance variable \(r\) from its center, is a unit scalar times \(j_0(kr)\) plus a multiple of \(h_0^{(1)}(kr)\). These are independent on the radial interval, so its \(L^2\) norm has a uniform lower bound. For the real assertion suppose a sequence of projected norms there tends to zero. Pass to a limiting phase and a weak \(L^2\) limit of \(F\), writing the incident and outgoing coefficients with the common origin at the annulus center, which changes only unit phases. In every real orthonormal spherical harmonic the corresponding projected radial coefficient must vanish on the whole interval. The plane coefficient for a harmonic \(Y_{lm}\) is \(4\pi i^l Y_{lm}(d)\) times the common unit phase, multiplying \(j_l(kr)\). This follows from the spherical plane expansion, equivalently by integrating the exponential against the harmonic and matching the leading radial coefficient. The outgoing coefficient multiplies \(h_l^{(1)}(kr)=j_l(kr)+i y_l(kr)\) and is a fixed nonzero modulus factor times the limiting far coefficient, independent of \(l,m\) in modulus by the outgoing normalization. Since \(j_l,y_l\) are independent, the outgoing coefficient must have modulus at least
\[
                      4\pi|\Re(c i^l)|\,|Y_{lm}(d)|
\]
for a common \(|c|=1\). Summing its square in \(m\) uses \(\sum_mY_{lm}(d)^2=(2l+1)/(4\pi)\) by orthonormality and rotations. At least one parity has \(|\Re(c i^l)|\ge 1/\sqrt2\). This contradicts square summability. Thus the claimed uniform lower bound holds.

Finally \(\|Pf\|_{L^2(\Omega)}\) is at most a constant times one plus the global sum of the projected omitted norms, by the pressure representation in Proposition 476. In the real case that estimate also uses the given angular bound. Absorb constants into the exponent. The assertion on connectors follows from connectedness in Proposition 476.

# Proposition 478. Two independent low modes must survive in the separate material limits of an exact thin connection, with no gain bound

## statement

Use the fixed ball, \(Z,\Omega,S\) of Proposition 477 and a sequence of original distinct matches with \(S\cap K_n\ne\varnothing\) and \(|\Omega\cap Q_n|=\delta_n\to0\). Suppose the two materials are eventually within shrinking neighborhoods of compact sets \(C_j\) in the housing, and fill measurable \(T_j\) there in volume, i.e. \(|T_j\setminus D_{j,n}|\to0\). Define real spaces
\[
 Y_j=\{v\in H^1(\mathbb R^3;\mathbb R):
       v=0\text{ a.e. outside }\operatorname{fill}(C_j)\setminus T_j\}.
\]
There is a real two-dimensional subspace \(V\subset Y_1\oplus Y_2\) on which
\[
            \int|\nabla v_j|^2\le k^2\int |v_j|^2
                 \qquad(j=1,2,\ v\in V).                           \tag{478.1}
\]
The same inequalities hold with either sign part of \(v_j\) in place of \(v_j\). We may take \(C_j\) to be the Hausdorff limits of the individual solids after any convergent subselection, and may discard also the sets where a weak star limiting material density is strictly positive. No a priori bound on any field or on the common far amplitude is used.

In fact, if the common far fields are unbounded along a subsequence, **each** \(Y_j\) separately contains two disjoint nonzero nonnegative functions satisfying (478.1). This last gain test applies even to one arbitrary family of individual sound-soft bodies in the given housing, with no matching or thin-connection assumption.

## proof

We first prove the gain test. Its sign argument extends native record 55-PC8 beyond critical ground rooms. Write \(U_n^0\) for one own total extended by zero, \(F_n\) for its column, \(H_n=1+\|F_n\|_2\) and assume \(H_n\to\infty\). Take \(B\) a concentric ball strictly larger than the housing, with room for a fixed free annulus just inside its boundary. We have
\[
               N_n=\|U_n^0\|_{L^2(B)},\qquad H_n/N_n\to0.
\]
Indeed, interior estimates on an enclosing sphere in this annulus bound the scattered trace and its first derivatives there by \(C(1+N_n)\), using the known incident field. Green representation outside the sphere then bounds \(\|F_n\|_\infty\) by the same expression up to a constant. Apply the true FF4 optical identity
\(\|F_n\|_2^2=(16\pi^2/k)\Im F_n(d)\).

The fields divided by \(N_n\) tend to zero smoothly on compact subsets of the free annulus. They are bounded there with derivatives and every fixed spherical coefficient tends to zero by the incident normalization and the Hankel expansion as in Proposition 477. This convergence covers a larger annulus across \(\partial B\) by exterior Green representation from a fixed sphere in the first one. For any real quadrature \(g_n\) of the whole total, its two sign parts \(h_n=(g_n)_\pm\), and the total itself, the cutoff energy identity is
\[
       \int|\nabla(\chi h_n)|^2
          =k^2\int|\chi h_n|^2+\int|\nabla\chi|^2|h_n|^2.            \tag{478.2}
\]
Use the sign truncation times \(\chi^2\) as test in the true fluid, or the conjugate total times \(\chi^2\) for the complex identity. Thus the normalized totals have a strong \(L^2(B)\) limit \(u\) after subselection, of norm one, vanishing in an inner collar of \(\partial B\). On the unbounded complement of \(C_j\) the limit is zero by interior continuation from the annulus, since every compact subset is eventually free. It vanishes on the filled material \(T_j\) by strong convergence, and even where the limiting material density is positive, by testing the indicators against \(|u|^2\). Extend the limit by zero outside \(B\). For any fixed real quadrature both sign parts of its limit lie in \(Y_j\) and satisfy (478.1) by (478.2), using a cutoff transitioning inside the free annulus of convergence.

Suppose \(Y_j\) has no two disjoint nonzero nonnegative functions with the required estimate. Every real projection of \(u\) has a single weak sign. Thus \(u=e^{i\beta}v\) with \(v\ge0\), for otherwise two nonzero values in its essential range not on the same ray can be strictly separated in sign by a real linear functional. Choose two linearly independent unit real projections \(P\) strictly positive on \(e^{i\beta}\). For either, put \(g_n=PU_n^0\) and \(L_n=\|(g_n)_-\|_{L^2(B)}\). We claim \(L_n=O(H_n)\).

If \(L_n/H_n\to\infty\) on a subsequence, the projections \(g_n/L_n\) have bounded \(L^1\) on the free annulus inside \(B\). Indeed the negative parts have bounded \(L^2\), and the spherical mean of \(g_n\) is \(O(H_n)\) there by the zeroth outgoing coefficient and the fixed plane. Use \(|g|=g+2g_-\). Interior compactness (or the harmonic lift) and every fixed spherical coefficient give smooth convergence to zero on smaller annuli. For the negative parts divided by \(L_n\) this suffices for compactness in \(B\) provided no mass escapes to its outer edge. To see this, for \(g_n=\Re(cU_n^0)\) and the physical wall pressure measure \(\mu_n=LU_n^0\), write
\[
 g_n=-\Phi*\Re(c\mu_n)+\Re(cp)+i\Im\Phi*\overline{c\mu_n}.
\]
Here \(\Phi=e^{ik|x|}/(4\pi|x|)\). The last two terms are \(O(H_n)\) with all fixed local derivatives by the sphere integral for \(\Im\Phi\) and \(\widehat\mu_n(k\theta)=-F_n(\theta)\). The first term is outgoing. Its Cauchy traces on a smaller free sphere divided by \(L_n\) tend to zero, giving the claimed convergence across \(\partial B\) by exterior representation.

On the unbounded component off \(C_j\), the real fields \(g_n/L_n\) converge to zero locally smoothly. In detail their negative parts are locally \(L^2\) bounded there. In balls with fixed clearance the harmonic lift has a uniform lower bound on smaller balls by the submean inequality for its negative part. Adding a local constant, use the positive harmonic Harnack inequality along finite chains from the annulus to obtain local upper bounds. Compactness and continuation prove the assertion. Now (478.2) gives a strong \(L^2(B)\) subsequential limit \(h\) of \((g_n)_-/L_n\), nonnegative of norm one in \(Y_j\) satisfying (478.1). As before the true material indicators remove the positive-density region. The limit is zero where \(v>0\), by almost everywhere subsequential convergence of \(g_n/N_n\) to a strictly positive function there. Thus \(v,h\) give the forbidden disjoint pair.

The claim for the two projections bounds the entire complex \(U_n^0\) in \(L^1\) on the interior annulus by \(C H_n\), using the mean once again. Interior estimates and exterior representation now give \(\|F_n\|_\infty\le C H_n\), contradicting the optical identity. This proves the gain test. Disjoint nonnegative functions have disjoint gradients almost everywhere in the sense of zero scalar product, by vanishing of the gradient on a level set. They give a plane with (478.1) also for sign parts.

It remains to handle bounded angular norms. In this case Proposition 477 gives uniform divergence of the **least** projected sum of the two omitted norms. Hence the real linear map
\[
  (a,b)\longmapsto
   \big(a\Re U_{j,n}^0+b\Im U_{j,n}^0\big)_{j=1,2}
                  \quad\text{in } L^2(B;\mathbb R)^2
\]
has both singular values tending to infinity. Indeed on each true omitted region the own total equals the corresponding \(W_{j,n}\). Choose orthonormal images in this space with coefficient vectors tending to zero, by dividing the principal images by their respective singular values. On compact subsets of the free annulus these images converge smoothly to zero by their \(L^2\) bounds and the vanishing of each fixed projected incident and far coefficient. The convergence up to and across \(\partial B\) follows from the same real outgoing plus regular decomposition above, since the regular term is bounded by \(C H_n\) times the length of the coefficient vector. Equation (478.2) gives strong compactness and hence an orthonormal limiting pair. Free continuation and volume filling put the pair in \(Y_1\oplus Y_2\). Applying (478.2) to every fixed real linear combination, separately on each side and for both sign parts, proves (478.1) throughout the plane. This argument does not project the two real parts onto different physical experiments.

The proof imposes a two-dimensional restriction in a possibly very large space. An arbitrary individual original pair need not supply any vanishing-volume passage, and an arbitrary limiting hollow enclosure can have many low modes.

# Proposition 479. No thin omitted passage between separately filled sites of arbitrary size, even with unrestricted intersite hardware

## statement

Let \(H_i\), \(1\le i\le m\), be disjoint closed balls with disjoint slightly larger open concentric balls \(H_i^+\), all in a fixed ball housing the original bodies. Write \(H=\bigcup_i H_i\). Consider proposed distinct exact matches in which at least two different \(H_i\) meet \(K_n\) and
\[
                         |Q_n\setminus H|\to0 .
\]
For each label \(j\) and each \(i\), suppose that in \(H_i^+\) the material is eventually confined to shrinking neighborhoods of a relatively closed set \(A_{ji}\) whose relative complement there is connected and meets \(H_i^+\setminus H_i\). Suppose also that \(A_{ji}\cap H_i\) is filled in volume by the true \(j\)-material. Then no such sequence exists.

In particular inside each site one may take a different fixed full solid on each label, or none, with any volume and any attached null volume hardware leaving the indicated local complement connected. Outside the enlarged sites the hypothesis controls only the **omitted fluid** in the common housing. Material in common there is not charged to that volume. Hidden common fluid is charged.

## proof

Use subselection to keep the same two occupied sites. Take \(\Omega\) a large open ball minus \(H\), containing a free closed annulus beyond the entire housing. A fixed intermediate sphere in the enlargement of the first occupied site meets \(K_n\) because \(K_n\) is connected by Proposition 476. Thus Proposition 477 applies.

First suppose the far norms tend to infinity along a subsequence. Normalize both whole fields by a common factor making the sum of their squared \(L^2(B)\) norms one on a ball \(B\) strictly enclosing the housing. This factor tends to infinity and the far fields divided by it tend to zero by the optical and interior estimates of Proposition 478. For bounded far norms, normalize in exactly the same way, using Proposition 477 for divergence of the factor. Proposition 478's free annulus and cutoff arguments give strong \(L^2(B)\) limits \(u_j\) of combined norm one, zero on the free annulus. Extract strong \(L^2\) limits of the two normalized \(W_{j,n}\) as well by the exact Dirichlet energy identity. They vanish off \(H\), by the omitted volume assumption.

The normalized common \(f_n\) therefore has a strong limit on \(B\), equal to both \(u_j\) off \(H\). It is free on \(B\setminus H\) by (473.1), tested against compactly supported cutoffs in that set, and hence identically zero there by connection with the annulus. In each \(H_i^+\setminus A_{ji}\) the corresponding \(u_j\) is a free solution, since the true \(j\)-body is eventually absent on compact subsets. It is zero by continuation from the overlap with \(B\setminus H\). The remaining \(A_{ji}\cap H_i\) cannot carry \(L^2\) mass by strong convergence and filling in volume. This contradicts the unit combined norm.

One sufficient condition for the omitted volume assumption is that outside the sites the two solids are asymptotically confined to a compact null set \(S\) together with the sites, with \(\mathbb R^3\setminus(H\cup S)\) connected. Every compact in that open set eventually lies in \(E_n\), by paths to infinity with positive clearance, so the assertion follows by volume convergence. In particular the result obstructs attempts to repair disconnected physical returns as in local source 1365 by such connections to full sites. No restriction on the frequencies of the separate filled sites occurs. A macroscopic chamber behind a narrowing mouth may violate the local complement or filling hypothesis.

# Proposition 480. The six measured rigid fluxes obstruct two independently weak physical pressure directions

## statement

For each label \(j=1,2\) of an arbitrary distinct match choose a real unit functional \(P_j:\mathbb C\to\mathbb R\), possibly different for the two labels. Write \(a_j=P_j f\), \(b_j=P_jW_j\), and \(q\) for the actual conormal into \(E\) on its exposed boundary. On any ball \(B_r\), \(kr\le1\), take \(A_j=\|a_j\|_{L^2(B_{4r})}\), \(B_j'=\|b_j\|_{L^2(B_{4r})}\). Then
\[
 \int_{\partial E\cap B_r}|(P_1q)(P_2q)|\,dS
 \ \le\ C r^{-3}\left(A_2\sqrt{A_1 B_1'}
                              +A_1\sqrt{A_2 B_2'}\right).           \tag{480.1}
\]
In particular if both selected omission norms are bounded on an open passage with vanishing omitted volume and both selected common norms are bounded there, the product converges to zero in total variation on compact subsets of the passage, exponentially in the inverse square root of that volume.

For a fixed ball housing the bodies take a larger concentric ball \(B\) with positive clearance and \(N_j=\|P_j U_j^0\|_{L^2(B)}\). Put
\[
 T(a,b)=\nabla a\otimes\nabla b+\nabla b\otimes\nabla a
                 -I(\nabla a\cdot\nabla b-k^2 ab).
\]
Let \(\mathcal L_F\) be the linear map from real symmetric two by two matrices to \(\mathbb R^6\) determined on \(P_1\odot P_2=(P_1P_2^t+P_2P_1^t)/2\), using column coordinates, by
\[
 (\mathcal L_F(P_1\odot P_2))_X
       =\int_{\partial B} X\cdot T(a_1,a_2)\nu_B\,dS ,
\]
where \(X\) runs over a fixed basis of rigid velocities. It is determined by the prescribed single column. Define
\[
          \rho(F)=\min_{|P|=|Q|=1}|\mathcal L_F(P\odot Q)| .
\]
Then
\[
 \rho(F)\le C_{B,k}
      \left(N_2\sqrt{N_1\|b_1\|_2}
                 +N_1\sqrt{N_2\|b_2\|_2}\right),                   \tag{480.2}
\]
allowing the constant to depend also on the housing and basis. Here \(\rho(F)>0\) precisely when the kernel contains no nonzero matrix of nonpositive determinant. Thus a stable positive value prevents simultaneous small omission in any two independently selected directions with bounded corresponding own fields, irrespective of the sizes of both remaining real components.

## proof

At each open exposed face there is one label \(j\) fluid on both sides. There Proposition 475 gives the pointwise bound
\[
                  |P_j q|\le Cr^{-5/2}\sqrt{A_j B_j'} .
\]
For the other label \(i\), the modulus of the common real field provides the bound
\[
 \int_{\partial E\cap B_r}|P_i q|\,dS
               \le \int |a_i| L\chi \le Cr^{-1/2} A_i ,
\]
by a nonnegative cutoff equal to one in \(B_r\), supported in \(B_{2r}\), with first and second derivatives bounded by \(C/r,C/r^2\). Indeed \(L|a_i|\) is positive and pays the absolute one-sided ramp on every exposed face, by the lifted submean argument of Proposition 473. Multiplication on the two sets of faces gives (480.1). There is no product mass at the transverse rims for a fixed smooth pair. To see the passage assertion, on any compact subpassage apply (473.3) to \(|b_1|+|b_2|\), again subharmonic in the lift, on slightly larger balls with fixed clearance. The initial suprema on these balls are controlled by submean from the assumed norms. A finite covering with smaller balls in (480.1) proves the exponential claim.

The zero-extended tensor has distributional divergence
\[
                    \operatorname{div}T(a_1,a_2)
                           =(P_1q)(P_2q)\nu_E^{\rm in}\,dS ,
\]
where \(\nu_E^{\rm in}\) points into \(E\). Indeed the divergence is zero in the open fluid by the equations, the boundary gradients are normal and the fields vanish there. Integrate by parts, excising thin tubes around the finitely many exposed crossing curves, whose tube areas tend to zero with the gradients bounded for the particular pair. As the stress is symmetric and \(DX\) skew, the displayed flux at \(\partial B\) is exactly the integral of the product against \(X\cdot\nu_E^{\rm in}\). The complete exterior Cauchy data on \(\partial B\) are determined by the one plane and its FF4, e.g. by the outgoing partial waves. No scattering of one of the individual real projections as a new incident wave is assumed. Sum (480.1) over finitely many balls covering the housing, with their enlargements in \(B\). The disjointness of \(a_j,b_j\) gives \(\|a_j\|_{L^2(B)}\le N_j\). This proves (480.2). Finally \(P\odot Q\) has determinant \(-\det(P,Q)^2/4\) and is nonzero for unit factors. Conversely in an eigenbasis a diagonal matrix with entries \(s,-t\) for \(s,t\ge0,\ s+t>0\) is the symmetric product of \((\sqrt s,\sqrt t)\) and \((\sqrt s,-\sqrt t)\), and the overall sign is free. Compactness proves the assertion about the kernel.

In particular this controls a possible **quadratic** concentration even when the limiting linear pressures lie on separate rays, the situation of native records 55-PC10 and 56-CN3. Conservation alone is limited. If all six measured components are multiples of one functional then for any \(P\) one can choose \(Q\) in its linear kernel with \(P\) fixed, giving \(\rho=0\). This occurs for the single physical column of a ball centered at the origin: axial rotations force each real mixed force and torque parallel to \(d\), and reflection in a meridional plane kills the axial torque, as can be seen directly by changing variables in the stress integral. This is a test of the measured rank, not a matching example.
