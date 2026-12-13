# Removing an arbitrary translation with the forward two-jet

## Statement

At any real \(k>0\) and unit incidence \(d\), let \(F=F_D(k,\cdot;d)\) be the complete complex FF4 column of an original sound-soft obstacle. With the sphere gradient and Laplacian in the *observation* variable define the real vector
\[
 c(F)=\Re\left\{\frac{i}{k}\nabla_S\log F(d)
              +\frac{1}{2ik}d\,\Delta_S\log F(d)\right\}.
                                                               \tag{1}
\]
The forward value is always nonzero. The derivatives in (1) are independent of a local branch of the logarithm. For every real translation \(a\), \(c(F_{D+a})=c(F_D)+a\). Consequently
\[
              F^\circ(\theta)=e^{-ik(d-\theta)\cdot c(F)}F(\theta)
\]
is the column of the translated physical obstacle \(D-c(F)\). Two original columns arise from patterns differing by a translation factor exactly when their normalized patterns agree; in that case the unique shift that aligns the second pattern with the first is \(c(F_1)-c(F_2)\). This conclusion concerns the measured patterns even when the geometric uniqueness problem for a given pattern is open. For a sufficiently large fixed housing ball the vectors \(c(F)\) of genuine bodies in that ball are dense in all of \(\mathbb R^3\).

There is a finite-data statement for physical template families. Fix a finite list of original templates with any allowed topology, a compact positive frequency interval and a compact positive interval of scales. Each of two candidates may have any orientation in \(O(3)\), any scale in its interval and **any translation in space**. Both are tested at the same \(k,d\) while \(d\) may range over the entire sphere. The following constants depend only on the compact parameters and templates. Let
\[
   \delta=\inf_{a\in\mathbb R^3}\|F_1-e^{ik(d-\cdot)\cdot a}F_2\|_2,
                      \qquad h=F_1^\circ-F_2^\circ .
\]
There are \(M<\infty\) and \(C<\infty\) such that, uniformly at every observation point \(\omega\),
\[
 \delta\ \le\ \|h\|_2\ \le C\delta,\qquad
 C^{-1}\|h\|_2
 \ \le\ \max_{0\le j\le M}|\nabla_S^j h(\omega)|
 \ \le C\|h\|_2.                                                 \tag{2}
\]
Furthermore whenever a proposed shift \(a\) gives sufficiently small norm residual \(\epsilon\), then
\[
                 |a-(c(F_1)-c(F_2))|\le C\epsilon .
\]
In particular the raw forward angular derivatives through some fixed finite order determine complete-column equality for every pair in this family, with unbounded locations. Equality of those derivatives includes equality of (1); comparing their normalized derivatives at the same forward direction then tests the whole column. The constants do not require geometric identifiability within the template family.

## Proof

The optical identity \(\Im F(d)=k\|F\|_2^2/(16\pi^2)>0\) follows from energy conservation and the nonzero scattered pattern of a nonempty original obstacle. The shift factor is \(e^{ik(d-\theta)\cdot a}\), and at \(\theta=d\)
\[
 \nabla_S\bigl(-ik\theta\cdot a\bigr)=-ik(I-dd^T)a,\qquad
 \Delta_S\bigl(-ik\theta\cdot a\bigr)=2ik\,d\cdot a .
\]
This gives the claimed translation law and the normalization. For another expression, use the normalized complex wall measure
\(d\mu(y)=-e^{-ikd\cdot y}q_d(y)dS_y/F(d)\), of total mass one, in the material-outward conormal convention. Its first moment is \(m=\int y\,d\mu\). Direct differentiation gives the complex vector within the real part of (1) as
\[
 m+\frac{ik}{2}d\left(\int |P_dy|^2\,d\mu-(P_dm)\cdot(P_dm)\right),
 \qquad P_d=I-dd^T ,
\]
where the second dot product is bilinear. For the density assertion fix any one genuine column \(F_*\). Its arbitrary translates are smooth exact optical patterns, with vectors \(c(F_*)+a\) covering \(\mathbb R^3\). The protected three-room realization theorem reproduced in the accompanying source approximates each of these patterns in \(C^2\) by genuine original obstacles inside the same sufficiently large ball at the same input, without any bound on the desired translation. The forward value in each target is nonzero, so (1) is continuous at it in \(C^2\). This proves density of the directly observed vector in that fixed housing.

**Analytic families of angular differences.** We need the following fact. Let \(p\) range in a compact globally subanalytic parameter domain (a finite union of chart pieces suffices). Let \(f(p,\theta)\) be real analytic in real parameters and angular coordinates on a neighborhood, holomorphic in the complex observation variables on \(Q=\{\zeta\in\mathbb C^3:\zeta\cdot\zeta=1\}\), jointly locally real analytic also when the observation is complex. All physical families used below have these properties. For each compact coordinate box of complex observations one has
\[
                   \sup_\zeta |f(p,\zeta)|\le C_{\rm box}
                                         \|f(p,\cdot)\|_{L^2(S^2)} .
                                                               \tag{3}
\]
Indeed the squared angular norm is real analytic on a parameter neighborhood by integration on the fixed compact real sphere; the local real analytic extensions are uniform on a finite cover. If (3) failed, compactness and subanalytic curve selection applied to the graph of
\(\|f(p,\cdot)\|_2^2/|f(p,\zeta)|^2\) on the set of nonzero denominator would give a real analytic arc \((p(t),\zeta(t))\) at a limit point along which the quotient tends to zero. Along this arc expand \(f(p(t),\theta)\) in \(t\). There is a first coefficient not identically zero on the real sphere, of some finite order \(j\). Otherwise joint analyticity on a finite cover gives identical vanishing for small \(t\) on the sphere and thus on all \(Q\), contradicting the nonzero denominator. The angular \(L^2\) norm has leading size \(t^j\) times the positive norm of that coefficient, by uniform Taylor expansion. All lower coefficients vanish on all of connected \(Q\), by holomorphic uniqueness on the sphere. Local uniform expansion about the limiting complex observation therefore gives \(f(p(t),\zeta(t))=O(t^j)\). This contradicts the quotient limit and proves (3). The values \(\zeta(t)\) are permitted to vary. Standard real-analytic curve selection permits an analytic parametrization through the limiting endpoint.

The nonzero functions divided by their sphere \(L^2\) norms form a locally bounded holomorphic family on \(Q\) by (3), and thus a normal family. Every locally uniform subsequential limit has \(L^2\) norm one on the real sphere, is holomorphic on \(Q\), and is nonzero. All sphere derivatives of each fixed order are uniformly bounded by Cauchy estimates in finite coordinate covers. There are also a finite \(M\) and a uniform positive lower bound for the maximum of the derivatives of orders \(0,\ldots,M\) at **every** real sphere point. Otherwise one could find normalized functions and points for which the maximum through order \(j\) tends to zero as \(j\to\infty\). Pass to converging points and a normal subsequence. All real tangential derivatives of the limit vanish at the limiting point; real analyticity and connectedness force its restriction to be zero, contradicting norm one. The covariant derivative norm in (2) can use the ordinary round metric. This proves the two finite-jet bounds for any such compactly parametrized angular family.

For canonical representatives without translations, the columns of all templates under the stated rotations, scales, \(k,d\) are a finite union of such real-analytic families. This follows from the exact scaling \(sF_D(sk,O^T\theta;O^Td)\), real frequencies in a positive compact interval, the bounded combined-layer inverse locally in frequency, and entire dependence in the complex angular variables. The vectors in (1) depend real analytically on the real parameters because the forward values stay nonzero. They stay bounded and the forward moduli have a uniform positive minimum. Multiplication by the indicated normalization phases preserves the required analytic properties even for complex observations. The family of differences between two normalized representatives is therefore compactly parametrized in the required sense. The lemma proves the jet inequalities in (2) and applies to all translated bodies since their normalized representatives are unchanged.

**Comparison to the unknown-location residual.** Reduce both candidates separately to their representatives with the template origins placed at zero. This only relabels the relative shift; it preserves \(\delta\), \(\|h\|_2\) and the error in the predicted relative shift. For the compact family now considered, all sufficiently small residuals are attained only at bounded candidate shifts, uniformly. At unbounded shifts the cross inner products tend to zero uniformly by compactness of the unshifted angular columns, \(k\) bounded above and bounded away from zero, and the sphere Riemann–Lebesgue argument. The individual norms have positive minima. On the resulting compact parameter set, apply (3) and Cauchy estimates to the raw difference between the first representative and the second representative multiplied by the proposed shift factor. Its derivatives through order two on the real sphere are bounded by a constant times the residual \(\epsilon\). All individual two-jets are bounded, and their forward moduli stay uniformly away from zero; formula (1), using \(\partial F/F\) and its first derivative, is Lipschitz on this set of jets. Thus the norm of the difference of their vectors (1) is at most \(C\epsilon\). The shift covariance proves the claimed error bound, and lifting back to unbounded locations preserves it exactly.

Using the shift given by the difference of the two vectors instead of the proposed shift changes the \(L^2\) discrepancy by at most \(2k\|F_2\|_2 C\epsilon\), by the real phase factor. Its residual norm is exactly \(\|h\|_2\). Taking a minimizing sequence establishes the upper comparison to \(\delta\) for small \(\delta\); for larger \(\delta\) uniform boundedness of both columns suffices. The lower comparison is the definition of the infimum. If raw forward jets through order \(\max(2,M)\) agree, formula (1) gives identical vectors, and the normalized jets through order \(M\) agree by the product rule. The lower jet bound gives identical normalized patterns, hence identical raw columns with this common vector. The converse follows by differentiation. This treats location and full-column equality throughout the specified family at the single common experiment.


# Conjugating a monopole density that makes one prescribed plane inside an enclosing wall

## Statement

Fix \(k>0\), \(d\in S^2\), and the unit plane \(p=e^{ikd\cdot x}\). Use area measure on \(S^2\) and scattered fields \(e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). Fix a closed ball \(H\) containing any candidates strictly in its interior. There is one larger ball \(K\), chosen before specifying the target, with the following properties. All auxiliary solids \(C\) have connected material, complete smooth connected one-sided wall and connected own exterior. They enclose \(H\) with a common positive clearance and lie in \(\bar K\). Their boundary areas may be kept uniformly bounded. For \(C\) let \(\sigma_C=\partial_{\nu_C}U_C[p]\), with normal out of its material. Both \(\sigma_C\) and its ordinary complex conjugate are smooth finite-power monopole densities on the same actual surface.

1. On all of \(H\), the outgoing single layer of \(\sigma_C\) gives \(p\) exactly. The single layer of \(\bar\sigma_C\) gives a whole-space Herglotz incidence restricted to \(H\), with angular law denoted by \(\mu_C\). Given **any finite complex Borel measure** \(\mu\) on \(S^2\), such surfaces can be chosen with \(\mu_C\to\mu\) weak-* as finite measures, with uniformly bounded total variation of the angular laws. Their fields converge in every spatial derivative on compact sets of their entire Herglotz extensions. In particular every other prescribed unit plane can be approximated by just conjugating the exact monopole density for \(p\). No one of these conjugated densities produces an exact unit plane, in any direction, even on an open interior ball. The surfaces can be chosen to coincide with \(\partial K\) outside a set \(M\) of open mouths of total area \(a\to0\).
2. For every such \(C\subset\bar K\) agreeing with the fixed outer sphere outside \(M\), each \(n\ge0\) satisfies
\[
 \|F_C(\cdot;d)-F_K(\cdot;d)\|_{C^n(S^2)}
 \le C_{n,K,k}\left(a+\sqrt a\,\|\sigma_C\|_{L^1(\partial C)}\right).
\]
Thus a distributional endpoint different from \(\mu_K\) requires \(\liminf\sqrt a\,\|\sigma_C\|_1>0\). If \(\mu-\delta_{-d}\) has any nonzero part singular with respect to area measure, then \(\sqrt a\,\|\sigma_C\|_1\to\infty\). With the area bound in part 1 the same lower bounds hold, up to a fixed factor, for \(\sqrt a\,\|\sigma_C\|_2\).
3. Suppose two distinct original CB obstacles \(A,B\) inside \(H\) have identical complete complex far fields for just \(p\). Let \(D=F_B-F_A\) denote their operator difference and let \(m\) be the Dirichlet multiplicity at \(k^2\) in any nonempty bounded comparison chamber on either side as in the attached fixed-pair argument. The original density \(\sigma_C\) gives zero far-field difference for \(A,B\); the physical far-field difference for its conjugate can approach \(D\delta_e\) in \(C^\infty(S^2)\) for every direction \(e\). Apart from a set of at most \(m-2\) directions outside \(\{d,-d\}\), the latter target is **never attained exactly by the conjugate source**, on any smooth enclosing \(C\), with or without a housing restriction. At each of the nonexceptional \(e\notin\{d,-d\}\) and every \(L<\infty\) there is a strictly positive \(L^2\)-gap from \(D\delta_e\) for every such probe with \(\|F_C(\cdot;d)\|_2\le L\). Hence approximation there requires \(\|F_C(\cdot;d)\|_2\to\infty\) and \(\Im F_C(d;d)\to\infty\). The assertions about other incidences describe forward experiments on the proposed candidates. The only matching datum assumed is the original single plane column.

## Proof

Write \(R\mu\) for complex conjugation and antipodal pushforward on the angular sphere, \(\beta=k/(8\pi^2)\) and \(b=\beta/2\). The physical scattering operator is \(S_C=I+i\beta F_C\). Green's formula gives the single layer of \(\sigma_C\) as \(p\) in \(C\) and minus the true scattered field outside \(C\). Taking the conjugate of the *total* solution interchanges incoming and outgoing spherical waves. Its new Herglotz incident law is the antilinear time reversal \(RS_C\delta_d\); its wall conormal is \(\bar\sigma_C\). Applying the same single-layer formula gives
\[
        \mu_C=RS_C\delta_d=\delta_{-d}-i\beta\,R F_C(\cdot;d)\,dS .
\]
These identities, including the normalization, are proved in the attached enclosing-surface calculation. If this law gave a unit plane on an open ball, analytic continuation and Fourier uniqueness of compact angular measures would give \(\mu_C=\delta_e\). Its atomic part forces \(e=-d\), and the smooth part would then force \(F_C(\cdot;d)=0\). Rellich gives a vanishing scattered field, inconsistent with \(p\) having modulus one on the nonempty hard wall.

**Arbitrary target laws.** It suffices to approximate an arbitrary finite measure \(\eta\) weak-* by physical columns \(F_C(\cdot;d)dS\), with uniformly bounded variation. First mollify \(\eta\) on the sphere to smooth densities \(g_j\) with \(\|g_j\|_1\le\|\eta\|_{\rm TV}\). Impose the exact optical identity \(O(f)=\Im f(d)-b\|f\|_2^2=0\) without changing the weak limit. Choose \(T_j>2(|\Im g_j(d)|+b(\|g_j\|_2+1)^2+1)\). Choose a real smooth bump \(0\le\chi_j\le1\), \(\chi_j(d)=1\), so small that \(T_j\|\chi_j\|_2\le1/j\). The values of \(O(g_j+it\chi_j)\) at \(t=-T_j,+T_j\) have opposite signs. A root gives a smooth \(f_j\) with \(\|f_j-g_j\|_2\le1/j\). This construction also covers atomic \(\eta\) at \(d\).

We use the three-room theorem proved in the accompanying full source (native return 20261203T103457Z_f502131b258b). A smooth solid \(K\) with three disjoint deep balls of radius \(\pi/k\) realizes every smooth \(f_j\) satisfying \(O(f_j)=0\) arbitrarily well in all fixed angular derivatives using true walls, before the optional final inward deformation. We record why the same construction protects \(H\) and bounds area. Choose \(K\) a ball large enough that a slightly larger concentric neighborhood of \(H\) and three room balls with positive scale margins are all disjoint and strictly in \(K\) (the neighborhood here is concentric with \(H\)). In each finite construction route all finitely many channel centerlines in the complement of those four closed balls in \(K\); this corridor is connected. General position for finitely many smooth arcs in three dimensions gives disjoint routes, with the required prescribed endpoints on the room spheres and on \(\partial K\), and the required normal terminal segments. Take each finite array first, then sufficiently small widths. The protected closed neighborhood is untouched, with the desired clearance. The outer wall minus the mouths and the three nearly spherical room walls have uniformly bounded total area. For each fixed finite list of smooth routes the lateral area of its smoothly tubulated arcs tends to zero with the common width bound (in tube coordinates it is bounded by a constant times width times length). Smoothly scaled junction and lip roundings cost \(O(\text{width}^2)\) per endpoint, with finite stage-dependent constants. These bounds are uniform in the relative widths bounded above by the chosen common width and in the small room scale offsets in the fixed stage. Thus the widths can satisfy the original approximation and tuning and additionally make the total channel and rounding area below one, even if the number, lengths and separation of the arcs vary between stages. The original construction gives connected complete smooth walls, material and exterior after each finite tuning. It uses disjoint rooms, each open to the outside. Take \(a<1/j\) and approximate \(f_j\) to \(1/j\) in \(C^0\) at least. This gives the claimed weak limits and variation bound. For bounded angular measures, weak-* convergence gives convergence of their Herglotz waves and each fixed order of derivatives uniformly on compact spatial sets, by compactness of the corresponding families of angular test functions. Apply the affine formula for \(\mu_C\) to get part 1.

**Charge cost.** The trace of \(U_C[p]\) on \(\partial K\) is zero off \(M\); free-space layer representation gives everywhere on the sphere
\[
 |U_C(x)|\le1+\frac1{4\pi}\int_{\partial C}\frac{|\sigma_C(y)|}{|x-y|}\,dS_y
\]
in the continuous-trace sense (an almost-everywhere estimate suffices). For the fixed smooth sphere, \(|B_r(y)\cap\partial K|\le C_Kr^2\) uniformly in \(y,r\), so the layer-cake formula gives \(\sup_y\int_M |x-y|^{-1}dS_x\le C'_K\sqrt a\). The exterior of \(K\) sees the outgoing Dirichlet solution with trace \(U_C|_{\partial K}\) when we subtract the physical total for \(K\). Its full far field and any angular derivative are bounded by a constant times that \(L^1\) trace norm: the far-field Poisson kernel is the smooth wall conormal for the reverse incident plane. Integration proves part 2. A subsequence with \(\sqrt a\,\|\sigma_C\|_1\to0\) has the endpoint \(\mu_K\). Any subsequence with that quantity bounded has uniformly bounded smooth far columns in all angular derivatives and has a smooth subsequential limit for the correction to \(\delta_{-d}\). This excludes a singular change of the limiting law. Cauchy–Schwarz gives the stated finite-power cost.

**The original candidate pair.** On all finite angular measures the kernel of \(D\) has complex dimension at most \(m\): a matching total restricts injectively to the Dirichlet eigenspace of the selected chamber. The attached proof establishes this for actual complete walls including bounded joint-fluid components. Denote by \(P_{\rm at}\) the linear operation of retaining the atoms of a measure. The space \(P_{\rm at}\ker D\) contains \(\delta_d\) and \(\delta_{-d}\). The first comes from the prescribed match, and the second is the atomic part of \(RS_A\delta_d=RS_B\delta_d\), a matching law by time reversal and unitarity. If \(D\mu_C=D\delta_e\), the same finite-dimensional space also contains \(\delta_{-d}-\delta_e\) and hence \(\delta_e\). Distinct unit point masses are linearly independent. Consequently at most \(m-2\) directions outside \(\{\pm d\}\) even have their point mass in this projected space. If the scattering norms of a sequence of auxiliary columns stay bounded in \(L^2\), take a weakly convergent subsequence there. The far difference for the conjugate then converges strongly in \(L^2\) by the compact smoothing operator \(D\). Equality of that limit with \(D\delta_e\) would put \(\delta_e\) in the same projected space, also when the limiting smooth corrections have only \(L^2\) regularity since these give finite measures. This proves the positive uniform error and the divergence conclusion by the optical identity. Finally weak-* convergence in part 1 gives convergence of \(D\mu_C\) in every angular derivative by smoothness of its fixed kernel. The physical proof thus distinguishes approximation of an incident response from exact equality at the original experiment.


# Supporting proofs in their original scope

# Finite-power monopole probes on enclosing surfaces at a single-plane collision

## Statement

Fix \(k>0\), \(d\in S^2\), and \(p=e^{ikd\cdot x}\). Let \(A\ne B\) be original smooth connected CB sound-soft solids with complete connected smooth walls and connected own exteriors. Suppose their full complex far fields for this one prescribed plane agree. Fix a nonempty bounded comparison chamber as in the attached fixed-pair argument and write \(m\) for its complex Dirichlet multiplicity at \(k^2\).

For any smooth enclosing surface \(\Sigma=\partial C\) under consideration, \(\bar A\cup\bar B\Subset C\). The genuine free-space near-field operator \(N_\Sigma\) on \(L^2(\Sigma,dS)\) has kernel \(G_B^s(x,y)-G_A^s(x,y)\), with an outgoing monopole at \(y\in\Sigma\) and its scattered value observed at \(x\in\Sigma\). Sources and receivers use the **same** surface and same physical positions. Let \(\sigma_C\) be the material-outward normal derivative of the true total for incidence \(p\) on the solid comparison body \(C\) itself; it is a smooth ordinary monopole density on \(\Sigma\).

1. One has \(N_\Sigma\sigma_C=0\) on every enclosing original surface. Among **all enclosing spheres of arbitrary centers and radii**, at most \(m-1\) have \(N_\Sigma\overline{\sigma_C}=0\) as well. On every other enclosing sphere these two explicit smooth finite-power inputs give opposite exact outcomes: one matches and the other separates. In particular the two Hilbert kernels \(\ker N_\Sigma,\ker N_\Sigma^*\) are incomparable on such a sphere. The count is global, not per center.
2. Among **all distinct enclosing ellipsoids**, including arbitrary centers, orientations and semiaxes, at most one can fail the following test. There is a smooth ordinary density \(\sigma\) on its entire wall such that
\[
                 N_\Sigma\sigma=0,\qquad
                 N_\Sigma\bar\sigma\ne0 .
\]
The source is obtainable by synthesizing an angular incident law consisting of at most the two atoms at \(\pm d\) and a smooth density. Its conjugate exchanges the roles of \(N_\Sigma,N_\Sigma^*\). On every ellipsoid passing this test the two Hilbert kernels and the two actual ranges are incomparable. For any positive-area input and observation apertures there are also restricted incident density sequences giving vanishing response in one channel and convergence to a nonzero pattern in the other. On any common positive-area aperture the numerical range of the near-field difference contains an open disk centered at zero. The exact input in part 2 is a whole-surface density; the aperture sequences need not have bounded power.
3. More generally, two distinct smooth enclosing surfaces cannot both fail the whole-surface test if their own sound-soft obstacles distinguish every incident law \(\delta_d+g\,dS\) with smooth \(g\). This is the property of the auxiliary obstacles needed for the all-ellipsoid assertion. Accordingly if two distinct enclosing ellipsoids have even one-sided kernel inclusion for their physical near-field differences, the original candidates cannot be distinct with a common prescribed-plane column.

The near-field experiments here are consequences for the two candidate forward problems. The matching hypothesis concerns just the original plane. No agreement of the candidates' near fields for point sources is included as input.

## Proof

**Monopole synthesis and conjugation on a physical surface.** Let \(F_D\) be the physical FF4 operator and \(S_D=I+i\beta F_D\), \(\beta=k/(8\pi^2)\). For an angular law \(\mu\) write \(H\mu=\int e^{ik\omega\cdot x}\,d\mu(\omega)\), \(R\mu(\omega)=\overline{\mu(-\omega)}\) with the pushforward convention on measures. For any enclosing \(C\) set
\[
                  \sigma_C[\mu]=\partial_{\nu_C}U_C[\mu].
\]
Green's formula shows that the outgoing single layer with this density is exactly \(H\mu\) inside \(C\), and is minus the physical scattered field of \(C\) on its exterior. Indeed the piecewise function \(H\mu\) inside and \(-s_C[\mu]\) outside has equal Dirichlet traces, with interior-minus-exterior normal derivative \(\partial_\nu(H\mu+s_C[\mu])\). The single-layer jump and outgoing uniqueness give the claim, including interior resonances. With clearance from \(A,B\), this layer is the prescribed Herglotz incident on a neighborhood of both candidate walls. Its sources on \(\Sigma\) are ordinary smooth densities. Thus
\[
              N_\Sigma\sigma_C[\mu]=0
                 \quad\Longleftrightarrow\quad (F_B-F_A)\mu=0 .        \tag{1}
\]
For the reverse direction the outgoing difference of the two scattered fields has zero trace on \(\Sigma\); exterior Dirichlet uniqueness gives zero far field. In the forward direction a zero far difference makes the field zero on the unbounded common exterior, including \(\Sigma\).

Time reversal of a real hard scattering problem gives
\[
        \overline{U_C[\mu]}=U_C[R S_C\mu],\qquad
        \overline{\sigma_C[\mu]}=\sigma_C[J_C\mu],\quad J_C=R S_C .
 \tag{2}
\]
For example conjugation exchanges the incoming and outgoing spherical coefficients and conjugates their antipodal directions. This first proves (2) for smooth incident measures, and then for distributions by the smooth-kernel identities (or approximating the angular laws on compact spatial sets). In more detail the scattered conjugate is incoming. Subtracting its entire Herglotz wave with matching incoming coefficient leaves an outgoing correction. The new incident law is \(R\mu+R(i\beta F_C\mu)=R S_C\mu\). The zero real wall trace and exterior uniqueness identify the physical total. The map is an antilinear involution by \(R S_C R=S_C^*\) and unitarity. Acoustic near-field reciprocity follows from the bilinear Green identity for the two point-source totals, integrating outside the wall and removing their poles. In particular \(G_C^s(x,y)=G_C^s(y,x)\); hence \(N_\Sigma^*=\mathcal C N_\Sigma\mathcal C\) for plain complex conjugation \(\mathcal C\) of surface densities.

Let \(\mathcal W=\mathbb C\delta_d+\mathbb C\delta_{-d}+C^\infty(S^2)dS\) and \(L=\ker(F_B-F_A)|_\mathcal W\). The attached fixed-pair proof bounds its dimension by \(m\), including hidden components. It contains \(\delta_d\), and every \(J_C\) preserves \(\mathcal W\). In particular (1) at \(\delta_d\) proves the first assertion for any \(C\).

**All balls, for the specified source.** We require linear independence of the one prescribed plane's columns for any finite collection of distinct balls. For a ball at the origin of radius \(a\), the scattered field has zonal partial waves with outgoing radial factor \(h_l^{(1)}(kr)\) and wall coefficient proportional to
\[
                 -(2l+1)i^l\,j_l(ka)/h_l^{(1)}(ka).
\]
The common outgoing coefficient of \(h_l^{(1)}\) at infinity for a fixed \(l\) is nonzero. For fixed \(x>0\),
\[
 j_l(x)=\frac{x^l}{(2l+1)!!}(1+O(1/l)),\qquad
 h_l^{(1)}(x)=-i\,\frac{(2l-1)!!}{x^{l+1}}(1+O(1/l)).
\]
Consequently for two radii \(0<a<b\) the ratio of their degree-\(l\) wall coefficients is \((a/b)^{2l+1}(1+O(1/l))\) as \(l\to\infty\). A linear combination of balls centered at the same point cannot have zero far field unless the coefficient of its largest radius vanishes, and then the same argument removes the rest. The fixed translation of a common center multiplies all these patterns by the same nonvanishing phase; it does not change the conclusion.

Each individual outgoing field has a free Helmholtz continuation to all real space except its center. Indeed on any compact radial annulus bounded away from zero the displayed ratios times \(h_l^{(1)}(kr)\) are bounded by a factorially summable series, also after any fixed derivatives. Now suppose the total combination from several centers has zero far field. Rellich and continuation in the complement of the finitely many centers give zero there. At each center the combined contribution of all balls at that center consequently agrees on a punctured ball with a smooth Helmholtz field from the other centers. Its singularity is removable. This group of contributions is now entire and outgoing, so has zero far field, impossible by the concentric independence unless all its coefficients vanish. This proves independence for the whole collection.

For each ball satisfying \(N_\Sigma\bar\sigma_C=0\), (1) and (2) put
\[
        J_C\delta_d=\delta_{-d}-i\beta\,R(F_C\delta_d)\,dS \quad\text{in } L
\]
where \(R\) on the smooth pattern includes conjugation. These measures are linearly independent over any finite selection of distinct balls by the just-proved independence of their smooth parts, also after the antilinear map \(R\). Together with \(\delta_d\) they are independent since their singular support is at \(-d\), and that of \(\delta_d\) at \(d\). The dimension bound gives at most \(m-1\). Where (1) separates \(\bar\sigma_C\), reciprocity separates \(N_\Sigma^*\sigma_C\) exactly. Taking the conjugate density reverses the two outcomes.

**Two arbitrary enclosing probes.** Call an enclosing surface exceptional in this paragraph if \(J_C L\subset L\). If it is not exceptional, take \(h\in L\) with \(J_Ch\notin L\); (1) and (2) give the required exact pair of finite-power densities. If two surfaces with solids \(C_1,C_2\) are exceptional, their involutions send \(L\) onto \(L\). The unitary
\[
                        V=J_{C_1}J_{C_2}=S_{C_1}^*S_{C_2}
\]
preserves this finite-dimensional space containing \(\delta_d\). The operator \(K=V-I\) is compact normal with smooth kernel. The vector \(K\delta_d\) is smooth and belongs to a finite cyclic space for \(K\), since all \(V^j\delta_d\) lie in \(L\). It is orthogonal to \(\ker K^*\), by pairing that distribution with \(K^*v=0\). If nonzero, the compact normal spectral theorem puts it in finitely many nonzero-eigenvalue spaces of \(K\), all smooth. Dividing those components by their eigenvalues gives a smooth density \(g\) with \(Kg=K\delta_d\). If zero take \(g=0\). Thus \(S_{C_1}(\delta_d-g)=S_{C_2}(\delta_d-g)\). If the two probe obstacles distinguish every such one-atom-plus-smooth incidence, this is impossible. This proves part 3 for a pair of probes and, using the attached full result that distinct ellipsoids distinguish all measures with a singular angular component, proves the at-most-one assertion in part 2. It needs no commutation or common center for the auxiliary bodies. A one-sided Hilbert kernel inclusion on one surface implies equality of its two kernels by reciprocity. In view of (1)–(2) it in particular implies \(J_C L\subset L\).

If \(\ker N_\Sigma,\ker N_\Sigma^*\) are incomparable with witnesses as above, the two actual ranges are incomparable as well: an inclusion implies the reverse inclusion of orthogonal kernels. For input restrictions to any positive-area patch, apply the adjoint annihilator to the pair \((N_\Sigma,N_\Sigma^*)\). The adjoint outputs are analytic on the enclosing analytic surface, so their sum vanishing almost everywhere on the patch implies global vanishing. As a result the exact witness output pairs on the full surface lie in the closure of the restricted pairs. The same nonzero analytic outputs remain nonzero on arbitrary positive-area observation apertures.

For a Hermitian part \(H=\operatorname{Re}(e^{i\alpha}N_\Sigma)\) the two test vectors \(\sigma,H\sigma\) give an indefinite form on the full surface: \(N_\Sigma\sigma=0,\ N_\Sigma^*\sigma\ne0\), so its first diagonal value is zero and its mixed value is \(\|H\sigma\|^2>0\). The kernel of \(N_\Sigma\) is jointly real analytic, including on the diagonal since the free-space point-source singularity cancels from the scattered difference. This follows also by the analytic dependence of the incident source trace on its point on the enclosing surface, bounded exterior Dirichlet solution operators, and the outgoing formula at positive distance. On an ellipsoid the affine angular parametrization of the sphere, with the positive analytic square root of its surface Jacobian for the \(L^2\) change of variables, yields a uniformly analytic kernel on the sphere. For such a selfadjoint kernel \(\operatorname{Ran}|H|^{1/2}\) consists of real-analytic functions. Briefly its outputs have spherical harmonic coefficients \(O(e^{-cl})\) uniformly on the unit input ball, by Cauchy estimates on a fixed complex tube and integrating by parts with the spherical Laplacian. The same holds for \(|H|=H\operatorname{sgn}H\), giving half the exponential rate for \(|H|^{1/2}\) by the identity \(\||H|^{1/2}Y_{lm}\|^2=\langle Y_{lm},|H|Y_{lm}\rangle\). The convergent continued spherical harmonic series is analytic on a smaller tube. Hence \(|H|^{1/2}L^2(I)\) is dense in the feature range closure for every positive-area \(I\), by annihilation and analytic continuation. Both strict global signs occur on \(I\). This holds for each phase, and convexity of the numerical range gives zero in its interior.

## Relation to the original problem

The sources used in the comparison are ordinary monopoles distributed on a genuine exterior measurement surface. The known free plane inside that surface, and conjugation of its physical surface density, give exact tests on the original candidates without imposing wall symmetries. The extra source responses need not be known from the originally measured column. The result requires them to differ in the stated configurations if a distinct original matching pair exists.


# A single matched plane forces two-sided reciprocal mismatch on every angular aperture

## Statement

Let \(A\ne B\) be actual three-dimensional smooth sound-soft obstacles in the original CB class, with connected materials, entire smooth one-sided connected walls and connected own exteriors, any topology and possibly bounded common-fluid components. Fix \(k>0\) and a prescribed \(d\in S^2\). On \(Y=L^2(S^2,dS)\) write \(F_C\) for the true FF4 far-field operator, \(S_C=I+i\beta F_C\) for its unitary scattering operator (\(\beta=k/(8\pi^2)\)), and
\[
 D=F_B-F_A,\qquad (Rh)(\theta)=\overline{h(-\theta)}.
\]
Suppose just \(D\delta_d=0\), equality of the complete complex far fields of the unit plane at this one direction. No other incidence is assumed to match. Take \(m\) to be the Dirichlet multiplicity at \(k^2\) in any nonempty bounded component of an own exterior minus the closure of the unbounded common exterior. Such a component exists on at least one side.

1. For some \(1\le j\le m-1\), the finite angular measure \(\psi=S_A^j\delta_d=\delta_d+\text{smooth density}\) satisfies \(D^*\psi=0,\ D\psi\ne0\). Its reversed conjugate satisfies \(D R\psi=0,\ D^*R\psi\ne0\). One can interchange \(A,B\). For \(m=2\), \(j=1\) and \(\psi=\delta_d+i\beta F_A(\cdot;d)\,dS\) uses just the originally measured column.
2. Given **any** input aperture \(I\) of positive surface area, there are ordinary \(L^2\) densities \(h_n\) supported there with \(D^*h_n\to0\) and \(Dh_n\to D\psi\ne0\) in \(L^2(S^2)\). There is a second sequence on the same \(I\) for which \(Dh_n\to0\) and \(D^*h_n\) converges to a nonzero analytic pattern. On any positive-area output aperture a nonzero limiting pattern stays nonzero in restricted norm. Thus neither response can be uniformly bounded by a constant times the other, even with arbitrary positive-area apertures chosen separately. Globally the actual Hilbert-space ranges \(\operatorname{Ran}D\) and \(\operatorname{Ran}D^*\) are incomparable. No uniform bound on the incident powers of these sequences is asserted.
3. On **every** positive-area aperture \(I\), the numerical range of the compression \(D_I=\mathbf1_I D|_{L^2(I)}\) contains an open disk centered at zero. Thus for every real \(\alpha\), the real quadratic form \(\operatorname{Re}(e^{i\alpha}\langle h,Dh\rangle)\) has strictly positive and strictly negative values on \(L^2(I)\). In particular an operator-normal difference, one of the two Hilbert-space range inclusions, or a single semidefinite such form on one positive-area aperture suffices to exclude a distinct pair matching any one prescribed plane. In the range test and the aperture sign test the comparison is a property of the two candidate forward problems.

Conclusions 1–3, with \(\psi=S_A^j\mu\), hold also when the matching incidence is \(\mu=a\delta_d+h\,dS\), \(a\ne0\), \(h\) smooth; the formula involving the uncorrected measured column in the \(m=2\) case is for \(\mu=\delta_d\). This extension specifies one limitation of these necessary conditions for the original problem.

## Proof

We use inner products conjugate-linear in the first slot. The standard acoustic flux identity gives unitary \(S_A,S_B\), and reciprocity gives \(D^*=R D R\), \(S_C^*=R S_C R\). In the FF4 normalization the scattered coefficient is \(F_Ch/(4\pi)\) and the outgoing spherical coefficient of a Herglotz density is \(2\pi h/(ik)\); the flux normalization is precisely \(\beta\) above. These angular kernel identities act on finite measures by duality since \(F_C\) and its adjoint are smoothing.

We give the needed fixed-pair and single-body arguments. Let \(\mathcal N\) denote the complex space of matching finite incident measures. If \(E\) is the unbounded common fluid, actual matching totals coincide on \(E\) by Rellich. After interchanging indices, regular openness of the distinct bodies supplies a ball in one material outside the closure of the other, and hence a nonempty component \(W\) as in the statement. If \(W\) is on side \(C\), the true field \(U_C\) vanishes on \(\partial W\): it vanishes on its own wall, and at a point in \(G_C\cap\partial W\) it vanishes by continuation from \(E\) and the other complete wall. Indeed such a point lies on \(\partial E\), and any connected neighborhood contained in the open common fluid and meeting \(E\) would lie in \(E\). Truncating the real and imaginary parts away from zero gives compactly supported \(H^1\) approximations on \(W\); regularity up to the true smooth wall and the Sobolev chain rule give convergence to the actual restriction in \(H^1_0(W)\). The restriction is a Dirichlet \(k^2\) eigenfunction. If zero, continuation in \(G_C\) makes the whole incident wave outgoing outside a ball; an entire outgoing Helmholtz field is zero by flux and Rellich. Fourier uniqueness on finite angular measures gives zero incidence. Thus \(\dim_{\mathbb C}\mathcal N\le m\) even with hidden common fluid.

For an individual body a wave with one nonzero angular atom and a smooth angular density cannot have identically zero scattering. We recall the underlying complete-wall argument. For
\[
 u(x)=a e^{ikd\cdot x}+\int_{S^2}h(\omega)e^{ik\omega\cdot x}\,dS,\qquad a\ne0 ,
\]
suppose \(u=0\) on the complete boundary of a bounded nonempty open material. Write \(x=b+(s+it)d\), \(b\perp d\) real. As \(t\to-\infty\), the integral divided by the plane factor tends to zero uniformly in \(b,s\): take absolute values inside the integral and use \(e^{kt(1-\omega\cdot d)}\) and dominated convergence. Thus \(u\) has no zeros there. Apply the same argument reflected by holomorphic conjugation \(u^\#(z)=\overline{u(\bar z)}\) to exclude *common* zeros for \(t\to+\infty\). For bounded \(t\) and \(|b+sd|\to\infty\), the smooth angular integrals decay uniformly by the usual sphere Fourier decay, uniformly for the compact family of weighted smooth densities in \(t\). Common zeros above real \(b\) therefore stay in a compact set. Choose a transverse real affine line in \(d^\perp\) passing through the projection of an interior ball. For \(b\) on this line each fiber of common complex longitudinal zeros is finite, since an entire nonidentically-zero \(u(b+\cdot\, d)\) has isolated zeros. The set of real bases supporting common zeros is locally real analytic: around the finitely many common roots use small disjoint disks, Weierstrass preparation in the longitudinal variable, and the holomorphic resultant of the two prepared functions. Both functions are nonidentically zero on each such fiber by the preceding end bounds. Compactness excludes additional roots for nearby real bases. A finite union of the local zero sets is analytic. This projected set is bounded and closed, so it cannot contain an interval (in one real variable, an analytic subset with an interval is the whole connected line). But every longitudinal real line over an interval through the interior ball meets the complete wall. This contradiction proves the one-atom claim.

Let \(S=S_A\), \(F=F_A\) and \(h_0=\mu\) for either allowed matching incidence. The vectors \(h_j=S^j\mu\), \(j=0,1,\ldots\), are complex linearly independent. Otherwise their finite span up to a first dependence contains all subsequent iterates and is \(S\)-invariant. The smooth vector \(F\mu\) would lie in a finite cyclic subspace of the compact normal \(F\) (indeed the nonnegative powers of \(F\) follow from \(S=I+i\beta F\)). It is orthogonal to \(\ker F^*\), by distributional pairing. It is nonzero by the complete-wall argument. The compact normal spectral theorem expresses it as a sum of finitely many nonzero-eigenvalue components, whose eigenvectors are smooth. Dividing those components by the eigenvalues gives a smooth \(g\) with \(F\mu=Fg\), again contradicting the one-atom claim applied to \(\mu-g\,dS\).

The measure \(R S_A\mu=R S_B\mu\) also lies in \(\mathcal N\), since applying either \(S_C\) to it gives \(R\mu\). It has its sole atom at \(-d\), independent of any combination of the \(h_j\), whose singular parts are multiples of \(\delta_d\). Hence \(h_0,\ldots,h_{m-1}\) cannot all belong to \(\mathcal N\). At the first exit \(1\le j\le m-1\), \(h_j=S_A h_{j-1}=S_B h_{j-1}\) and \(D h_j\ne0\). Applying \(S_A^*,S_B^*\) gives \(D^*h_j=0\). Reversal gives the other two claims.

**Limited-aperture illumination.** Consider the bounded map \(h\mapsto (Dh,D^*h)\) from \(L^2(I)\) to \(Y\oplus Y\), using zero extension. A vector \((v,w)\) orthogonal to its range satisfies \(D^*v+Dw=0\) on \(I\) almost everywhere. Both terms are real analytic on the angular sphere; hence their sum vanishes globally by positivity of the aperture measure. Pairing the identity with any finite measure shows that \((D\psi,D^*\psi)\), and likewise the pair from \(R\psi\), lie in the closure of that range. This proves the asserted sequences on the whole output sphere. For an open input aperture one can in addition take smooth densities compactly supported there by ordinary \(L^2\) approximation. A nonzero analytic limiting output cannot vanish on a positive-area subset. A bounded range factorization \(\operatorname{Ran}D^*\subset\operatorname{Ran}D\) would give \(D^*=DC\) with \(C\) bounded by the Douglas range theorem, hence \(\|Dh\|\le\|C\|\|D^*h\|\); the opposite inclusion gives the reversed inequality. The constructed sequences rule out both. A direct proof of the factorization from inclusion takes the unique preimage orthogonal to \(\ker D\) of each \(D^*h\) and applies the closed graph theorem.

**Signs of the Hermitian parts.** For a fixed phase let \(H_\alpha=\operatorname{Re}(e^{i\alpha}D)\). On finite measures its sesquilinear form is well defined using the smooth kernel. With \(u=\psi\),
\[
 \langle u,H_\alpha u\rangle=0,\qquad
 v=H_\alpha u=\tfrac12 e^{i\alpha}D u\ne0,\qquad
 \langle v,H_\alpha u\rangle=\|v\|^2>0 .
\]
The two-by-two Hermitian form on \(u,v\) is indefinite (its determinant is strictly negative). Mollifying the atom in \(u\) preserves that property for sufficiently fine mollification by continuity of the kernel and bounded total variation. Hence \(H_\alpha\) has both signs on \(Y\).

We need the same result on every aperture with the **input and output tested by the same density**. Put \(H=H_\alpha\). Every element of \(\operatorname{Ran}|H|^{1/2}\) is real analytic. Here is a justification that avoids assuming this regularity of an arbitrary abstract square root. For a unit \(h\in Y\), the physical wall conormals for incidence \(h\) have uniformly bounded \(L^1\) norms on both fixed walls by elliptic regularity and the exterior Dirichlet estimate. The measured output of \(D\) is the sum of their signed surface Fourier transforms. In any enclosing ball, the plane expansion and the fixed-argument bound for \(j_l\) give
\[
 |\langle Y_{lm}, D h\rangle|
       \le C(1+l)^c B^l/(2l+1)!! ,
\]
uniformly in \(m,h\), for fixed finite \(B,C,c\). This follows directly from the spherical-harmonic plane coefficient \(4\pi(-i)^l j_l(k|x|)\overline{Y_{lm}(\widehat x)}\) up to conjugation and \(\sup|Y_{lm}|\le \sqrt{(2l+1)/(4\pi)}\). Reciprocity gives the same bound for \(D^*\) since \(R\) preserves the harmonic degree with conjugated orders. It therefore holds for \(H\) and for \( |H|=H\,\operatorname{sgn}H\). Thus \(\||H|^{1/2}Y_{lm}\|^2=\langle Y_{lm},|H|Y_{lm}\rangle\) obeys this bound. The coefficients of each \(|H|^{1/2}g\) consequently decay at least as fast as its square root, uniformly in \(m\). This implies even entire extension to the complex unit quadric: on any compact subset the continued harmonics grow at most exponentially in \(l\), by the complexified addition theorem \(\sum_m|Y_{lm}(\zeta)|^2=(2l+1)P_l(\zeta\cdot\bar\zeta)/(4\pi)\).

If \(g\) is orthogonal to \(|H|^{1/2}L^2(I)\), then \(|H|^{1/2}g\) vanishes almost everywhere on \(I\) and hence globally by this analyticity. Therefore
\[
 \overline{|H|^{1/2}L^2(I)}=\overline{\operatorname{Ran}|H|^{1/2}} .
\]
The sign of the quadratic value is that of \(\langle |H|^{1/2}h,(\operatorname{sgn}H)|H|^{1/2}h\rangle\). By the density just proved, each strict global sign is attained on \(L^2(I)\). This holds for every phase. The numerical range of \(D_I\), using unit vectors, is convex by Toeplitz–Hausdorff. If its closure failed to contain zero in its interior, planar separation would leave some rotated real part semidefinite. A convex subset of the plane contains the interior of its closure when that interior is nonempty. This proves the disk assertion and the aperture sign exclusion. Finally a normal \(D\) satisfies \(\|Dh\|=\|D^*h\|\) identically, already ruled out.

## Scope

The preceding repository argument on the physical commutator \([F_A,F_B]\) established independence of the iterates and that at least one commutator value is nonzero. The new conclusions concern the difference \(F_B-F_A\): incomparability of its two ranges, failure of reciprocal response bounds under arbitrary restricted illuminations, and both signs of every Hermitian part on every common aperture. Matching the prescribed column supplies these restrictions without assuming agreement at any second input. The existence or impossibility of a distinct unrestricted pair at the uncorrected plane remains the original question.


# Three separate resonant rooms and the closure of genuine one-plane far fields

## Statement

Fix \(k>0\), \(d\in S^2\), the unit plane \(p=e^{ikd\cdot x}\), and \(b=k/(16\pi^2)\). Use surface area on \(S^2\) and the outgoing normalization \(e^{ikr}F(\theta)/(4\pi r)\). Let \(K\) be any prescribed bounded original smooth body which can contain three disjoint closed balls of radius \(\pi/k\), separated from each other and from its complete boundary \(\Gamma\) by positive distances. Its material, complete boundary and exterior are connected; its topology is arbitrary. Then the \(C^\infty(S^2)\) closure of the true single-plane columns of original smooth sound-soft bodies compactly inside \(K\) is exactly
\[
       \{F\in C^\infty(S^2;\mathbb C):
               \operatorname{Im}F(d)=b\|F\|_{L^2(S^2)}^2\}.          \tag{1}
\]
Every target can also be approached by bodies formed from \(K\) by opening three fixed limiting rooms to its wall. The net area of the apertures tends to zero, and the rest of the exterior wall equals \(\Gamma\) before an arbitrarily small final inward deformation. The three room interiors do not connect to one another within \(K\). Their physical coupling takes place through the ordinary exterior of the same sound-soft obstacle. Each finite material, entire smooth one-sided boundary and own exterior is connected.

In particular every genuine fixed-plane column of another smooth original obstacle, at this same \(k,d\), can be approximated in all observation derivatives. The zero column also belongs to this closure. It is never the exact column of a nonempty original body because the incident plane has no zeros. For a smooth original \(\bar A\Subset K\) with \(F_A\ne F_K\), exact matches to \(A\), or to references converging smoothly to \(A\), are impossible at infinitely many indices of the constructed approximations. The closure in (1) does not determine injectivity of the original exact map.

## Proof

**The outgoing wall source and its flux.** Write \(q(x,e)=\partial_{\nu_K}U_K(x;e)\) in the material-outward normal. For a finite real measure \(\rho\) on the smooth wall set \(Q_\rho(e)=\int q(x,e)\,d\rho(x)\), \(B\rho(\theta)=Q_\rho(-\theta)\). Extend \(B\) complex linearly. This is the Dirichlet Poisson far-field operator, by Green's identity with the physical plane of direction \(-\theta\); its kernel is smooth in both variables. Distributional boundary traces and exterior uniqueness make \(B\) injective. For wall densities the outgoing Dirichlet-to-Neumann map is \(\Lambda^+=R+iI\), with \(R\) real symmetric and \(I=bB^*B\) real symmetric. The flux of an outgoing field proves the last factorization by polarization; incoming and outgoing maps are interchanged by both adjoint and conjugation. Inner products are linear in the second variable.

For any complex smooth density \(t\) relative to \(dS\), add its outgoing Poisson field to \(U_K\). The trace is \(t\), derivative \(q(\cdot,d)+\Lambda^+t\), far field \(F_K+Bt\). The imaginary flux through a large sphere is
\[
 \operatorname{Im}\int_\Gamma\bar t\,q(\cdot,d)+b\|Bt\|^2
             = b\|F_K+Bt\|^2-\operatorname{Im}(F_K+Bt)(d).         \tag{2}
\]
The cross flux of the incident plane and an outgoing field of amplitude \(V\) is \(-\operatorname{Im}V(d)\), from the bilinear plane-wave Green identity, and the pure outgoing flux is \(b\|V\|^2\). This proves (2), including its sign. Every original column satisfies the optical identity by zero wall trace, proving the necessity in (1).

**Three positive profiles.** First let \(t\) satisfy the zero-flux condition that the left side of (2) vanish. Suppose \(\Re t,\Im t\) are linearly independent as real functions. Let \(\omega_i\) be the three cube roots of unity. Choose a smooth real \(h>1+\|t\|_\infty\) outside their real linear span, where the span meant is that of \(\Re t,\Im t\). Set
\[
  w_i=h+\tfrac23\Re(\bar\omega_i t),\qquad
  c_i=\int_\Gamma w_i\,dS,\quad z_i=c_i\omega_i,\quad \rho_i=w_i\,dS/c_i .
\]
Each \(\rho_i\) is a strictly positive probability and \(t\,dS=\sum_i z_i\rho_i\). The three real densities are linearly independent, since the three coefficient rows of \(1,\Re\omega_i,\Im\omega_i\) are independent. Define
\[
       g_i=Q_{\rho_i}(d),\qquad G_{ij}=b\langle B\rho_i,B\rho_j\rangle .
\]
Here \(G\) is real symmetric positive definite by the preceding reality and injectivity. By (2), \(\Im[z^*(g+iGz)]=0\). There is a real symmetric matrix \(T_0\) with \(T_0z=g+iGz\). In fact its values on \(x=\Re z,\ y=\Im z\) must be \(\Re(g+iGz),\Im(g+iGz)\), and these assignments on the independent real vectors \(x,y\) are symmetric on their span precisely by that scalar imaginary-part condition. Complete to a symmetric matrix on \(\mathbb R^3\) by its transpose entries and an arbitrary complementary diagonal. The positive vector \(n_i=1/c_i\) is orthogonal to both \(x,y\). Therefore \(T_0-Lnn^\top\) has the same action on \(z\) for every \(L>0\), and all three of its off-diagonal entries tend to \(-\infty\). The sign and the ability to shift all three entries together will be used in the actual geometry.

**Prescribing exterior interactions using pairs of nearby outlets.** On distinct wall points use the real symmetric kernel \(R(x,y)\) relative to surface area. This kernel is smooth away from the diagonal. Near the diagonal its leading term is strictly positive of order \(\operatorname{dist}(x,y)^{-3}\), uniformly in the direction. In surface coordinates the principal symbol is \(-|\xi|_g\) in the chosen outward normal. The inverse Fourier kernel of this symbol off the diagonal has positive leading coefficient, as for the normal derivative of the half-space Poisson kernel. Terms of order zero contribute \(O(\operatorname{dist}^{-2})\). This is the same kernel sign used in the single-ground-room proof. [Dirichlet-to-Neumann principal symbol](https://doi.org/10.4171/JST/399)

Approximate each \(\rho_i\) weakly by finite probabilities on distinct wall points, with all three supports disjoint. At this finite stage choose three further distinct centers on \(\Gamma\), disjoint from these original atoms, one center per unordered pair \(\{i,j\}\). Use disjoint small neighborhoods of all three centers missing every original atom. Fix \(0<\eta<1/4\), to tend to zero as the finite approximations are refined. Multiply each original finite probability by \(1-2\eta\). In each of the two pairs incident to room \(i\) give its profile an additional atom of mass \(\eta\). For the pair \(i<j\), the new \(i\)-atom is its center and the \(j\)-atom moves a distance \(r_{ij}>0\) along a fixed short geodesic from that center. All the radii vary independently below a small \(r_0\) within their respective neighborhoods. Write the resulting probabilities as \(\nu_i(r)\). For any finite angular derivative order their \(B\) and \(Q\) images approach those of \(\rho_i\) uniformly over the radii as the finite approximations are refined and \(\eta\to0\). No bound on derivatives of this atomic approximation on \(\Gamma\) is used.

For each pair define
\[
 E_{ij}(r)=-\int_{\Gamma^2}R(x,y)\,d\nu_i(x)d\nu_j(y)\qquad (i\ne j).
\]
At this fixed finite stage \(E_{ij}\) is \(-\eta^2R(y_{ij},y'_{ij}(r_{ij}))\) plus a function bounded uniformly for all three radii down to zero. All other pairings in this entry stay at a positive separation, even if the radii assigned to different pairs tend to zero. In particular \(E_{ij}\) is bounded below on its face \(r_{ij}=r_0\). Choose \(L\) large enough that \(T=T_0-Lnn^\top\) has \(T_{ij}\) below all three such face lower bounds. Then choose \(r_{\min}>0\) small enough so \(E_{ij}<T_{ij}\) on the opposite face \(r_{ij}=r_{\min}\), simultaneously for all pairs. The continuous map \(E_{ij}-T_{ij}\) on this three-dimensional box has a zero by the Poincaré–Miranda theorem (equivalently, homotope componentwise to the centered coordinates using the face signs). Fix these radii for this finite array. Thus its true cross-kernel pairings have exactly the requested off-diagonal signs and magnitudes. Self-interactions of room \(i\) will be included in its separately tuned real form.

**The three actual rooms at the fixed frequency.** Take the three deep balls in the hypothesis, each with simple Dirichlet ground energy \(k^2\) and a fixed next-level gap. They and their small independent scale offsets have disjoint closures in \(K\). The corridor obtained by removing the three closed balls from \(K\) is connected; paths can detour in their disjoint spherical collars. For this finite array connect each ball to its assigned atoms by mutually disjoint embedded arcs, disjoint from all other balls and all other arcs, normal to the walls at the endpoints, by general position in three dimensions. Cut narrow smooth channels around them, with disjoint closures across rooms. Round the junctions and use flat smooth tangent lips with real open mouths, as in the one-ground-room construction. The remaining material stays connected by detours along the fluid tubes' material-side lateral collars. At least one tube joins each room boundary to the punctured outer boundary, so the full wall is connected; additional tubes add handles and the open rooms all join the connected exterior. Before the optional last inward move, all finite bodies have the full original Dirichlet condition and agree with the outer wall off the mouths.

For the fluid \(W_i\) of room \(i\) in \(K\), use \(V_i\subset H^1(K)\) of functions zero a.e. outside \(W_i\) (values on boundary sets of volume zero are immaterial). Its diagonal real form is \(\|\nabla v\|^2-\langle\gamma v,R\gamma v\rangle\), with \(L^2(K)\) mass. By the one-ground-room tuning theorem, for each sufficiently small common width scale we can choose its individual channel widths and its ball scaling so that its real normalized ground state \(\phi_i\) has absolute trace shares exactly the atomic weights of \(\nu_i\), and
\[
        m_i=\|\gamma\phi_i\|_1>0,\qquad
          (\mu_{1i}-k^2)/m_i^2=T_{ii}.
\]
For completeness the tuning varies the relative channel widths on their closed simplex. A vanishing width removes that channel, preserving the appropriate face for the normalized absolute trace shares. The room scale moves the ground eigenvalue across \(k^2\) with the other levels uniformly above it. Trace compactness and convergence of the bounded forms give continuity up to faces: the active room and surviving channels move by a diffeomorphism tending to identity, extra new channels only enlarge the spaces, and collapsing channels leave volume-zero arcs. The trace mass cannot be zero, because the variational boundary condition then gives zero Cauchy data at an open mouth. The homotopy to the identity simplex map times the reversed centered scale coordinate, using the face conditions and the opposite signs of \(\mu_{1i}-k^2-T_{ii}m_i^2\) at the scale ends, gives nonzero product degree. This tuning involves no other room's form. The three disjoint constructions thus work simultaneously. Orient \(\phi_i\) by \(\langle|\phi_i|,\phi_i\rangle\ge0\); the signed normalized traces \(\sigma_i=(\gamma\phi_i)dS/m_i\) have total variation one and converge weakly to \(\nu_i\). The last fact uses the spectral gap and the bounded negative off-diagonal part of \(R\): put \(v=|\phi_i|-\langle|\phi_i|,\phi_i\rangle\phi_i\). Its \(H^1\) norm is \(O(m_i)\) by the spectral gap and the bound \(a(|\phi_i|)-a(\phi_i)\le C m_i^2\). Thus the negative trace mass is \(O(|\Sigma|^{1/2}m_i)\), where \(\Sigma\) is the union of the mouths. These arguments and the detailed single-room geometry are given in the appended single-room proof.

**Actual scattering, including all off-diagonal terms.** The space for the fluid in \(K\) is the direct sum of the three \(V_i\), by positive separation at this fixed array. Let \(w\) be the true interior total zero-extended through the remnant material. Matching it to the exterior outgoing solution of its wall trace plus \(U_K\) gives the weak equation on this sum with bulk form \(\int\nabla\bar v\cdot\nabla w-k^2\bar v w\), wall form \(-\langle\gamma v,R\gamma w\rangle-i b\langle B\gamma v,B\gamma w\rangle\), and right side \(\int\overline{\gamma v}\,q(\cdot,d)\). The exact observed difference from \(F_K\) is \(B\gamma w\).

Split each room into its first real mode and its orthogonal complement. On the combined complement the direct sum of the three diagonal real restrictions minus \(k^2\) is uniformly coercive in \(H^1\), by the second-level gaps and the fixed-container Gårding inequality. Every interaction through \(R\) between different rooms has a smooth bounded kernel on their separated aperture neighborhoods for this finite array. The radiation kernel \(I\) is smooth also on the diagonal. Therefore the remaining complementary interactions have norm \(O(|\Sigma|)\), by \(\|\gamma v\|_1\le C|\Sigma|^{1/2}\|v\|_{H^1(K)}\). The complementary inverse stays bounded. Pairing one normalized mode \(\phi_i/m_i\) with the complement through these interactions costs \(O(|\Sigma|^{1/2})\) in either slot since its wall trace has unit absolute mass. The same-room diagonal real coupling to its own complement is exactly zero by the eigenfunction equation. The complementary incident load is \(O(|\Sigma|^{1/2})\). These constants may depend on the finite array including its smallest positive atom separation. No uniformity across a later diagonal choice is required.

Write \(w=\sum_i \xi_i\phi_i/m_i+v\) with \(v\) in the complement. Eliminating \(v\) gives errors \(O(|\Sigma|)\) in the scaled \(3\)-by-\(3\) system and its right side. Its diagonal real entries are \(T_{ii}\); its off-diagonal real entries are \(-\int R\,d\sigma_i d\sigma_j\to E_{ij}=T_{ij}\) by separated supports. Its imaginary matrix is \(-iG_\sigma\), \((G_\sigma)_{ij}=b\langle B\sigma_i,B\sigma_j\rangle\). The right side before the vanishing error is \(g_{\sigma,i}=Q_{\sigma_i}(d)\). The eliminated part of the observed field is \(O_{C^r}(|\Sigma|(1+|\xi|))\). Smoothness of the physical Poisson kernel and the fixed-array weak convergence give the limit
\[
    F_K+\sum_i [\, (T-iG_\nu)^{-1}g_\nu\,]_i\, B\nu_i .               \tag{3}
\]
For all sufficiently fine arrays \(G_\nu\) stays uniformly positive since \(G_\rho>0\). Once an array is fixed the same is true through its small-width limit. For real symmetric \(T\), \(\|(T-iG_\nu)^{-1}\|\le1/\lambda_{\min}(G_\nu)\), independently of how large the chosen \(L\) or the individual diagonal detunings become. Norms of all remaining error constants at fixed array are finite. Because \(Tz=g+iG_\rho z\) for every chosen \(L\), subtracting this equation shows \((T-iG_\nu)^{-1}g_\nu\to z\) as the arrays are refined. The limiting output (3) thus tends to \(F_K+Bt\) in all angular derivatives. At each array take the widths small enough for its actual output to be within \(1/j\) in the first \(j\) derivatives, its total aperture area below \(1/j\), and the individual room scales within \(1/j\) of their limiting values. This is a sequence of actual hard obstacles.

**Every optically admissible column.** Finite outgoing spherical multipole sums centered at an interior point of \(K\) give smooth exterior wall traces. Their far amplitudes span a translation phase times the spherical polynomials, dense in \(C^\infty(S^2)\). Given \(F\) on the right of (1) with \(V=F-F_K\ne0\), choose smooth wall traces \(\tilde t_j\) with \(B\tilde t_j\to V\) in \(C^\infty\). We may make their real and imaginary parts independent by arbitrarily small smooth perturbations at each step (use two independent real test functions outside the span of the two original parts). These do not affect the convergence. By (2) and the target optical law, \(\operatorname{Im}\int\overline{\tilde t_j}q\to-b\|V\|^2<0\). Scale each trace by the positive real number \(-\operatorname{Im}\int\overline{\tilde t_j}q/(b\|B\tilde t_j\|^2)\to1\). This imposes the exact zero-flux identity and preserves independence. Apply the proved construction and take another diagonal choice. The case \(F=F_K\) follows either from smooth inward approximations of \(K\) or, with the three fixed rooms, by detuning all three real diagonals to infinity for each finite array with fixed disjoint points, further taking the width sufficiently small. The latter follows from the finite-width reduction above with three distinct point probabilities (which are linearly independent under \(B\)), fixed cross terms, and common diagonal tending to \(+\infty\).

Finally smooth ambient inward moves taking \(\bar K\) strictly inside \(K\) can be chosen arbitrarily small at each index, preserving all the limiting columns by individual fixed-body forward continuity. For an exactly matching reference \(A_j\to A\) with \(\bar A\Subset K\), the physical fields of the references would vanish on the surviving outer web, accessible from the unbounded common exterior, also on the images of those points after a small common ambient inward flow. Their uniform convergence on a fixed collar would force \(U_A=0\) on \(\Gamma\) since the removed area tends to zero. Exterior uniqueness would give \(F_A=F_K\). This proves the asserted barrier for nonzero discrepancy and completes the closure calculation.



## Single-room proof and its distributed-aperture estimate

# Prescribing the entire wall measure of a single ground-state resonator

### Single-room statement

Let \(K\) be a bounded connected smooth sound-soft obstacle in three dimensions, with connected embedded complete boundary \(\Gamma\) and connected exterior. Fix \(k>0\). Let \(q(d,x)=\partial_{\nu_K} U_K(x;d)\) for the coefficient-one incident plane \(e^{ikd\cdot x}\), with \(\nu_K\) pointing into the exterior. Write \(Q_\mu(d)=\int_\Gamma q(d,x)\,d\mu(x)\), \(N_\mu=\|Q_\mu\|_{L^2(S^2)}\), \(b=k/(16\pi^2)\) and use \(e^{ikr}F/(4\pi r)\).

Suppose \(\lambda_1^D(K)<k^2\). For every Borel probability \(\mu\) on the entire wall and every \(T\in\mathbb R\) there are smooth sound-soft solids \(C_j\subset K\), with connected material, complete boundary and individual exterior, such that
\[
 F_{C_j}(\theta,d)-F_K(\theta,d)\longrightarrow
       \frac{Q_\mu(-\theta)Q_\mu(d)}{T-i bN_\mu^2}
       \qquad\text{in every } C^r(S^2\times S^2).                 \tag{1}
\]
The open fluid inside \(K\) consists of one connected room and thin channels to \(\Gamma\). The total mouth area tends to zero. The first eigenvalue \(\mu_{1j}\) of the real form below tends to \(k^2\) and \(\liminf\mu_{2j}>k^2\). For its real first normalized mode \(\phi_j\), the absolute wall densities \(|\gamma\phi_j|\,dS/m_j\) converge weakly to \(\mu\), where \(m_j=\int_\Gamma|\gamma\phi_j|>0\). At every finite index the real detuning \((\mu_{1j}-k^2)/m_j^2\) equals \(T\). For a target probability on finitely many distinct points, the absolute masses in their disjoint mouth neighborhoods equal the prescribed shares at each index. The limit of zero kernel discrepancy is also possible.

Fix one direction \(d_*\) and a smooth original body \(\bar A\Subset K\) with \(F_A(\cdot,d_*)\ne F_K(\cdot,d_*)\). There is a sequence of original bodies of the preceding small-area, gapped single-ground-mode type whose physical column converges to \(F_A(\cdot,d_*)\) if and only if the values of \(t=U_A(\cdot;d_*)|_\Gamma\) belong to one closed ray in \(\mathbb C\). In this characterization the inequality \(\lambda_1^D(K)<k^2\) follows from the trace condition. The approximating bodies can be moved strictly inside \(K\) while preserving kernel convergence. Exact matches with a sequence \(A_j\to A\) smoothly are impossible for the constructed bodies at infinitely many indices, including after the specified inward moves.

### Single-room proof

**The room.** A sufficiently small smooth inward parallel domain \(Q_0\Subset K\) has first Dirichlet eigenvalue below \(k^2\). Indeed a compactly supported test in \(K\) already has Rayleigh quotient below \(k^2\), and fits inside \(Q_0\). The inward copy is diffeomorphic to \(K\) and has connected boundary. The collar outside it is connected. There is a smooth ambient isotopy of \(K\), fixed near its boundary, taking \(Q_0\) to a domain of arbitrarily small volume. Choose a smooth positive function \(f\) equal to a small \(\delta>0\) on \(\bar Q_0\), equal to one near \(\Gamma\), with \(\int_K(f-1)=0\), using a compensating bump in the intervening collar. There is \(X\in C^\infty_c(K;\mathbb R^3)\) with \(\operatorname{div}X=1-f\), since a compactly supported top form of integral zero on a connected orientable open manifold is exact with compact support. Set \(\rho_s=1+s(f-1)\). The flow of \(X/\rho_s\) pulls \(\rho_s\,dx\) back to \(dx\), by differentiation. Its inverse at \(s=1\) has Jacobian \(f\) and therefore sends \(Q_0\) to a set of volume \(\delta|Q_0|\). The inverses give a smooth isotopy. Equivalently one can use the support-controlled prescribed Jacobian construction. [Teixeira, Theorem 1](https://doi.org/10.3934/dcds.2017173)

By Faber–Krahn the final first eigenvalue exceeds \(k^2\) for small \(\delta\). Continuity along the isotopy gives a smooth room \(Q\Subset K\) with \(\lambda_1^D(Q)=k^2\), connected wall and connected surrounding corridor \(K\setminus\bar Q\). Let \(Q_s\), \(-s_0\le s\le s_0\), be small normal offsets of this room, increasing strictly in \(s\), implemented by ambient diffeomorphisms supported away from \(\Gamma\). Take \(Q_{0}=Q\) in this new parameter. The first levels at the endpoints lie strictly on opposite sides of \(k^2\) by strict domain monotonicity, and the second level is uniformly above \(k^2\) by simplicity at zero and continuity. This room and its offsets can be fixed for all arrays used to approximate a given measure.

**Independent apertures.** First let \(\mu=\sum_{i=1}^n w_i\delta_{y_i}\), with distinct \(y_i\) and strictly positive \(w_i\) summing to one. In the connected three-dimensional corridor join the \(y_i\) to distinct room-wall points by pairwise disjoint smooth arcs, normal near both endpoints. This follows by transversality of finitely many one-dimensional paths in dimension three with distinct endpoints. For a fixed small \(\epsilon\) and a simplex point \(u_i\ge0,\ \sum u_i=1\), cut out a channel of width \(\epsilon u_i\) around each active arc, joined to the room and to the exterior. A zero-width channel is omitted altogether. Use mutually disjoint chart neighborhoods for the surgeries. For positive widths the smooth geometry varies by ambient diffeomorphisms preserving \(K\) setwise. In straight product collars the tube joins the wall through a scaled smooth surface of revolution. Its meridian follows the vertical pipe and flattens to the original horizontal wall to all orders at its rim. It bounds a cavity containing a relative open neighborhood of the center on either side of \(\Gamma\). At the room end perform a rounded union retaining the open room. Widths can be varied by local rescaling and smooth interpolation in the tubular coordinates. These choices affect no other junction. Use the interior ambient normal flow already chosen to move the whole inner assembly with \(s\). The cuts have aperture disks of diameter \(O(\epsilon)\) near the \(y_i\). A channel that disappears converges outside the room to its center arc.

Removing such tubes from the previously connected open corridor leaves connected material. Indeed one can perturb any joining path off their center arcs and push its pieces in the tube neighborhoods out along a transverse radial coordinate to the material side, using the product normal end collars (equivalently, detour along their connected lateral half-collars). The old two boundary components, the outside and the room surface, each lose one disk per active tube and are connected by its annulus. Puncturing these connected closed surfaces in finitely many disjoint disks leaves them connected. At least one tube is active, so the resultant complete wall is connected. The open room and all channels belong to the connected exterior. These facts persist under the specified smooth junction rounding and the room flow. There is no genus restriction.

**Dependence of the real eigenproblem.** Let \(V=\{v\in H^1(K):v=0\ {\rm a.e.\ on}\ C\}\) with its inherited \(H^1(K)\) norm, and let \(R=(\Lambda_K^++\Lambda_K^-)/2\) be the real part of the outgoing exterior Dirichlet-to-Neumann map in the specified normal. Use the real form \(a(v,v)=\|\nabla v\|_2^2-\langle\gamma v,R\gamma v\rangle\) on \(V\), with the \(L^2(K)\) mass. Its eigenfunctions are supported in the cut-out fluid. The harmonic exterior operator \(-\Lambda_0\) is nonnegative. Its difference from \(-R\) is bounded on \(L^2(\Gamma)\) by cancellation of the principal symbols. Compact trace into \(L^2(\Gamma)\) yields a fixed Gårding estimate \(a+C\|v\|_2^2\ge c\|v\|_{H^1(K)}^2\).

For fixed \(n\), along any sequence \(\epsilon\downarrow0,\ s\to s_*,\ u\to u_*\), the first two levels tend to the Dirichlet levels of \(Q_{s_*}\). For upper bounds use tests compactly inside the limiting room. Normalized bounded-energy sequences are weakly compact in \(H^1(K)\), strongly compact in \(L^2(K)\) and have strongly compact \(L^2(\Gamma)\) traces. The limits vanish outside \(\bar Q_{s_*}\), since the remaining channels shrink to finitely many volume-zero arcs, and belong to \(H^1_0(Q_{s_*})\). The negative part of the boundary energy is bounded by the strong \(L^2\) trace error, which tends to zero since the aperture areas vanish. Apply min–max to the limits of orthonormal low-mode spans. This sequential proof gives uniformity in \((u,s)\), including all simplex faces. In particular the first eigenvalue is simple and isolated uniformly for small \(\epsilon\).

For each such fixed \(\epsilon\), the two levels are continuous even when one or more coordinates \(u_i\) vanish. To see the lower semicontinuity use the same compactness. Limit functions vanish on the interior material away from disappearing arcs and surviving moving surfaces, so they vanish a.e. on all the limiting material. The nonnegative harmonic boundary form is weakly lower semicontinuous, and its order-zero remainder passes to the limit by compact trace. For the reverse inequality retain only the surviving channels. A smooth diffeomorphism tending to the identity carries the limiting assembly to the perturbed room and surviving channels. Its transported functions are admissible also with the extra channels cut out, because every extra cut only removes material. The transported \(H^1(K)\) tests converge strongly. Min–max gives continuity and compactness plus simplicity gives convergence up to sign of the ground states in \(L^2(K)\) and of their traces in \(L^2(\Gamma)\). Thus their absolute traces are continuous in \(L^1(\Gamma)\). This does not use positivity of the kernel between distant mouths.

If the trace of a ground state vanished on the whole wall, the form equation at an active open mouth would give zero trace and zero conormal there. The zero extension solves the same free equation locally across that mouth, and unique continuation into the connected room-channel system contradicts normalization. Thus \(m=\int_\Gamma|\gamma\phi|>0\). Also \(m\to0\) uniformly for the fixed array as \(\epsilon\to0\), by the area bound and uniform trace estimate.

**Simultaneous tuning.** Enclose the outlets in fixed disjoint relative neighborhoods \(D_i\) on \(\Gamma\). At each parameter let
\[
 P_i(u,s)=m^{-1}\int_{D_i}|\gamma\phi|,\qquad
 L(u,s)=\mu_1(u,s)-k^2-Tm(u,s)^2.
\]
The continuous \(P\) takes its values in the simplex and preserves each face \(u_i=0\). The continuous \(L\) is strictly positive at \(s=-s_0\) and strictly negative at \(s=s_0\), uniformly in \(u\) for sufficiently small \(\epsilon\). On the product of the simplex with this interval, the map \((P-w,L)\), using the affine tangent space for the first factor, has nonzero degree at zero. Indeed its straight homotopy to \((u-w,-s)\) has no boundary zero. On a simplex face the fixed missing coordinate has first component \(-w_i<0\) throughout the homotopy. On an interval end the last component has fixed strict sign. The affine comparison map has degree of absolute value one. This also handles \(n=1\), with no simplex coordinate. At a zero the desired absolute shares and finite detuning are both exact. Along such choices \(s\to0\), by strict monotonicity of \(\lambda_1^D(Q_s)\).

**Scattering law.** For clarity the PDE estimate used here is the distributed-aperture ground-state estimate, reproduced in the accompanying dependency. With \(g=\gamma\phi\), choose the sign so that \(\langle|\phi|,\phi\rangle\ge0\). The measures \(\sigma=g\,dS/m\) and \(\rho=|g|\,dS/m\) then satisfy \(\|\rho-\sigma\|_{\rm TV}=O(|\Sigma|^{1/2})\). This follows by testing the ground spectral gap on the orthogonal part of \(|\phi|\), using the lower bound on the off-diagonal kernel of \(R\) between opposite signs. The real gap controls the remaining modes, their outgoing response is \(O(|\Sigma|)\), and the scalar resonant equation has denominator \(T-i bN_\sigma^2+O(|\Sigma|)\). The Poisson map of \(K\) is injective on boundary distributions by Rellich and its trace, so \(N_\rho\) has a positive lower bound on probabilities by compactness. These estimates give (1) on passing to the limit. For finite targets the trace shares and the shrinking support imply \(\rho\rightharpoonup\mu\). For general targets choose finitely supported probabilities tending weakly to \(\mu\). Take an index for each finite problem making the aperture area and diameters, the first two spectral errors, and the kernel errors through the current derivative order all tend to zero. The same fixed limiting room ensures the required gap and resonance uniformly along the diagonal. Smoothness of the fixed kernel \(q\) implies convergence of \(Q_\rho\) in each angular norm. One can realize zero limiting discrepancy by the same diagonal construction with finite detunings tending to infinity and index chosen separately for each finite detuning.

**Criterion for an actual smooth target.** For any sequence in the small-area model with the stated spectral gap, weak compactness of the probabilities and compactification of the real detunings yield subsequential limits of (1), allowing the zero discrepancy. A nonzero limiting \(d_*\)-column has the form \(\alpha Q_\mu(-\cdot)\) with \(\alpha\ne0\). Uniqueness of the radiating solution and of its distributional trace gives \(t\,dS=\alpha\mu\). This proves necessity.

Conversely, write \(t=\alpha f\) for a smooth nonnegative density with \(\int_\Gamma f\,dS=1\), absorbing the phase and mass into \(\alpha\ne0\). Its nontriviality follows by exterior uniqueness and the assumed different column. The real function \(\operatorname{Im}(U_A/\alpha)\) vanishes on both walls of \(K\setminus\bar A\). It cannot vanish identically on any open set by continuation to infinity, where its incident quadrature does not decay. Its zero extension into \(A\) belongs to \(H^1_0(K)\) and has Rayleigh quotient \(k^2\) by Green's identity. It vanishes on a nonempty open set in \(K\), so it cannot minimize the Rayleigh quotient of the connected \(K\). This proves \(\lambda_1^D(K)<k^2\). Take \(\mu=f\,dS\). On \(\Gamma\), the true derivative is \(q(d_*,\cdot)+\Lambda_K^+t\). The imaginary part of its pairing with \(t\) vanishes by Green's formula in \(K\setminus\bar A\). Since \(\operatorname{Im}\Lambda_K^+=b\mathcal B^*\mathcal B\), where \(\mathcal Bf=Q_{f\,dS}(-\cdot)\),
\[
       \operatorname{Im}(Q_\mu(d_*)/\alpha)=-bN_\mu^2.
\]
In particular the incident coupling is nonzero. Set \(T=\operatorname{Re}(Q_\mu(d_*)/\alpha)\) in (1). It gives the desired column because the outgoing Dirichlet Poisson field with trace \(t\) equals \(U_A-U_K\) in the exterior of \(K\). All operations use the fixed real \(k\) and prescribed plane.

Finally one may apply a smooth ambient flow taking \(\bar K\) strictly inside \(K\). Choose its positive time at each finite index so small that the change of angular kernels in the first \(j\) derivatives is below \(1/j\), and its \(C^1\) distance from the identity tends to zero. This uses ordinary continuous dependence for each individual smooth exterior problem. The exact finite real-form tuning was proved before this move. If a sequence \(A_j\to A\) had exact equality at infinitely many indices, its true fields would vanish on the unchanged outer-web points of \(C_j\), or on their images after the move. These points are accessible from the common unbounded exterior along the collar, since \(A_j\) stays a fixed distance inside. Smooth convergence of the reference gives uniform convergence of its fields to \(U_A\) on a fixed neighborhood of \(\Gamma\). Pull back along the small flows. Since the excluded mouth area tends to zero on the fixed wall, this would imply \(t=0\) everywhere, contradicting the nonzero target discrepancy. Thus the singular limiting construction diagnoses a physical approximation mechanism and a barrier to its promotion to a CB counterexample.



## Appended proof of the distributed-aperture estimate

# A positive wall measure for arbitrary arrays of shrinking apertures in a single ground-state resonance

### Dependency statement


Let \(K\) be a fixed original smooth sound-soft obstacle in three dimensions, \(\Gamma=\partial K\), \(k>0\), and \(q(d,x)=\partial_{\nu_K}U_K(k,d,x)\). Put \(b=k/(16\pi^2)\). Let \(C_j\subset K\) be original smooth solids opening a connected fluid system \(W_j=K\setminus\bar C_j\) to the exterior. On the smooth fixed container use
\[
   V_j=\{v\in H^1(K):v=0\text{ a.e. on }C_j\},\qquad
   a_j(v,w)=\int_K\nabla\bar v\cdot\nabla w
                 -\langle\gamma v,R\gamma w\rangle ,
   \quad R=(\Lambda^+_K+\Lambda^-_K)/2 .
\]
Here the two operators are the outgoing and incoming exterior Dirichlet-to-Neumann maps in the material-outward normal, and \(\langle\cdot,\cdot\rangle\) is linear in its second entry. Assume traces of \(V_j\) are supported up to surface-null sets in measurable aperture sets \(\Sigma_j\subset\Gamma\) of area \(a_j^0\to0\). Their number, location, diameter and separation are unrestricted; their union can become dense on the complete wall. Assume some open mouth admits a ball centered on \(\Gamma\) in the true \(C_j\)-fluid. Suppose the first two ordered eigenvalues of the form in \(L^2(W_j)\) satisfy
\[
              \mu_{1j}\to k^2,\qquad \mu_{2j}\ge k^2+\eta,\quad\eta>0.
\]
This spectral condition includes a system of thin channels meeting one fixed limiting chamber in its simple ground mode, assuming the bounded mixed-form limit gives its Dirichlet spectrum. The theorem itself only uses the displayed gap and the stated aperture and connectedness conditions.

Let \(\phi_j\) be a real \(L^2(K)\)-normalized ground eigenfunction, with sign chosen by \(\langle |\phi_j|,\phi_j\rangle\ge0\). Its trace \(g_j\) has \(m_j=\|g_j\|_{L^1(\Gamma)}>0\). Define a signed measure, a probability measure, and a real detuning by
\[
   d\sigma_j=(g_j/m_j)\,dS,\qquad d\rho_j=(|g_j|/m_j)\,dS,\qquad
   T_j=(\mu_{1j}-k^2)/m_j^2 .
\]
For a finite real measure \(\mu\) on \(\Gamma\) set \(Q_\mu(d)=\int_\Gamma q(d,x)\,d\mu(x)\), \(N_\mu=\|Q_\mu\|_{L^2(S^2)}\). Then
\[
 \|\sigma_j-\rho_j\|_{\rm TV}\le C(a_j^0)^{1/2},\qquad
 \inf_{\substack{\mu\ge0\\\mu(\Gamma)=1}}N_\mu>0,                 \tag{1}
\]
and for the genuine full two-angle scattering kernels
\[
 F_{C_j}(\theta,d)-F_K(\theta,d)
     =\frac{Q_{\sigma_j}(-\theta)Q_{\sigma_j}(d)}
                   {T_j-i b N_{\sigma_j}^2}+O_{C^r}(a_j^0)
     =\frac{Q_{\rho_j}(-\theta)Q_{\rho_j}(d)}
                   {T_j-i b N_{\rho_j}^2}+O_{C^r}((a_j^0)^{1/2}) .  \tag{2}
\]
All fixed angular derivative orders are allowed. In particular every subsequential limit is described by a positive probability \(\mu\) on the whole wall and one real \(T\), with the one-point compactification value \(\infty\) giving zero discrepancy. Equation (2) does not assert realizability of every positive wall measure by an aperture array. If the interior of K accommodates a closed ball of radius π/k with positive clearance, the explicit single-port family realizes any point measure and any limiting detuning. [Real single-port phase construction](2026-12-03-a-single-shrinking-hard-port-realizes-every-rank-one-phase-at-the-prescribed-plane.md)

### Dependency proof

## The sign of the radiating trace

The real symmetric kernel of \(R\) is positive off the diagonal at all sufficiently close pairs on the fixed compact smooth wall. Its local order-one symbol is \(-|\xi|_g\), whose off-diagonal kernel has a positive homogeneous leading coefficient of degree \(-3\), while order zero contributes \(O(|x-x'|^{-2})\). Away from that diagonal neighborhood the smooth kernel is bounded below by a fixed \(-C_0\). It follows that for every real \(g\in H^{1/2}(\Gamma)\)
\[
        \langle g_-,R g_+\rangle
                  \ge -C_0\|g_-\|_{L^1}\|g_+\|_{L^1} .              \tag{3}
\]
For smooth \(g\) first truncate the positive and negative parts at a positive value to give separated supports, so that the kernel expression is an ordinary integral. Then take the truncation level to zero and approximate a general \(g\) by smooth traces in \(H^{1/2}\). The positive and negative part maps are continuous in this fractional Sobolev norm by their Lipschitz bound on difference quotients and uniform integrability along norm-convergent sequences. The order and sign facts for the exterior symbol are detailed in the single-port proof. [Boundary factorization](https://doi.org/10.4171/JST/399)

The uniform inequality \(a_j(v,v)+C\|v\|_2^2\ge c\|v\|_{H^1(K)}^2\) follows from the nonnegative form of the negative harmonic exterior map, the order-zero difference, and compact outer trace in \(L^2(\Gamma)\). Since \(\mu_{1j}\to k^2\), the spectral gap implies
\[
       a_j(v,v)-\mu_{1j}\|v\|_2^2\ge c'\|v\|_{H^1(K)}^2
        \quad (v\perp\phi_j)
\]
for large \(j\), by combining the spectral \(L^2\) bound with this form estimate. Set \(s=\langle\phi_j,|\phi_j|\rangle\ge0\) and \(v=|\phi_j|-s\phi_j\). The bulk energy of a real Sobolev function and its modulus is the same. Using the ground eigenvalue identity and (3),
\[
  c'\|v\|_{H^1}^2
  \le a_j(|\phi_j|,|\phi_j|)-a_j(\phi_j,\phi_j)
  = -4\langle(g_j)_-,R(g_j)_+\rangle \le C m_j^2 .
\]
The trace cannot vanish identically: in that event the variational equation near an open mouth would also impose zero normal derivative there and give unique continuation of the zero extension into the connected fluid. On \(g_j<0\), the trace of \(v\) equals \((1+s)|g_j|\). Thus
\[
     \|(g_j)_-\|_{L^1}\le (a_j^0)^{1/2}\|\gamma v\|_2
                            \le C(a_j^0)^{1/2}m_j .
\]
This proves the first part of (1) without requiring the two mouths in a bilinear pairing to be close.

For any finite measure \(\mu\), the outgoing exterior Dirichlet Poisson field with distributional trace \(\mu\) has FF4 amplitude \(Q_\mu(-\theta)\). This follows by differentiating the Dirichlet point Green function at its source-wall point and integrating against \(\mu\). The local Poisson extension recovers its data at the wall in distributions. Thus \(N_\mu=0\) forces \(\mu=0\) by Rellich and unique continuation in \(G_K\). The probabilities on the compact wall are weak-star compact, and their \(Q_\mu\)'s depend continuously in every fixed angular \(C^r\) norm, by the smooth fixed two-variable kernel and compactness. Their norms therefore have strictly positive minimum. In particular \(N_{\sigma_j}\) also has a uniform positive lower bound by the total variation estimate. This proves the other part of (1).

## Radiating equation

For a wall trace write \(\mathcal B g(\theta)=\int_\Gamma q(-\theta,x)g(x)dS_x\); let \(Bv=\mathcal B\gamma v\). The physical normal flux gives \(\Im\Lambda_K^+=b\mathcal B^*\mathcal B\) in boundary duality. For the true inner field \(w\) with unit plane \(d\), extended by zero in \(C_j\), the exact equation on \(K\) is
\[
 a_j(v,w)-k^2\langle v,w\rangle-i b\langle Bv,Bw\rangle=f_d(v),
 \qquad f_d(v)=\int_\Gamma\overline{\gamma v}\,q(d,x)\,dS_x .
\]
Its full far-field difference from \(K\) is \(Bw\) by the exterior Dirichlet representation. This weak equation is valid at the physical lip by gluing on the fixed smooth container. Equip \(V_j\) with its inherited \(H^1(K)\) norm. Both \(\|B|_{V_j}\|_{V_j\to C^r}\) and the corresponding \(C_d^r\) bound on \(f_d\) are at most \(C_r(a_j^0)^{1/2}\). The ground evaluations are exact:
\[
        \alpha=B\phi_j=m_j Q_{\sigma_j}(-\cdot),\qquad
        f_d(\phi_j)=m_j Q_{\sigma_j}(d).
\]
On \(v\perp\phi_j\) the real part of the true form is uniformly coercive by \(\mu_{2j}\ge k^2+\eta\). Let \(G_\perp\) be the uniformly bounded inverse of its complex restriction and \(B_\perp\) the restricted radiation map. Set \(Y=B_\perp G_\perp f_d|_\perp\), \(J=B_\perp G_\perp B_\perp^*\). Thus \(\|Y\|_{C^r_{\theta,d}}+\|J\|_{L^2\to C^r}\le C_r a_j^0\). Splitting \(w=c\phi_j+v\), \(v\perp\phi_j\), gives exactly
\[
 \begin{split}
  Bw&=Y+c(\alpha+i bJ\alpha),\\
  c\,[\mu_{1j}-k^2-i b\|\alpha\|_2^2+b^2\langle\alpha,J\alpha\rangle]
        &=f_d(\phi_j)+i b\langle\alpha,Y\rangle .
 \end{split}
\]
The bracket divided by \(m_j^2\) has its imaginary part uniformly separated from zero by (1). Consequently replacing it by \(T_j-i b N_{\sigma_j}^2\) costs \(O(a_j^0)\) in its inverse, uniformly in real \(T_j\). The remaining normalized errors have this same bound in all fixed angular norms. This proves the first formula of (2). Replacing \(\sigma_j\) by \(\rho_j\) with (1) proves the second, again uniformly in \(T_j\). [Direct scalar elimination for a single aperture](2026-12-03-uniform-single-port-detuning-law-and-recovery-from-one-physical-column.md)

## What one actual limiting column determines

Fix \(d_*\). A nonzero limiting column difference determines both the probability measure \(\mu\) and the finite \(T\) uniquely, even when the aperture centers become dense. In fact (2) represents this column by a nonzero multiple of the far field with Dirichlet boundary source \(\mu\). Equality of two such columns identifies the two scaled boundary distributions by Rellich and their Dirichlet traces. Their total masses, each previously normalized to one, identify the scalar factors, and hence the measures coincide. Since \(Q_\mu(d_*)\ne0\), the coefficient then identifies \(T\). Compactness shows that \(\rho_j\) converges weak-star and \(T_j\) converges in the one-point compactification whenever that single complex column has a nonzero limit. A subsequence with zero limiting discrepancy requires \(T=\infty\) or \(Q_\mu(d_*)=0\).

Suppose a smoothly convergent sequence of genuine reference bodies has limit \(A\) with \(\bar A\Subset K\), and the discrepancy of its \(d_*\)-column from that of \(C_j\) tends to zero. If the common limiting column differs from that of \(K\), then

* \(K\) has a real analytic complete wall.
* The recovered \(\mu\) has a nonnegative real analytic density on \(\Gamma\), with support the whole connected wall.
* \(k^2\) is a Dirichlet eigenvalue of \(K\setminus\bar A\) strictly above its ground eigenvalue.

Indeed on \(G_K\) the true \(U_A-U_K\) equals the outgoing Poisson field for \(\alpha\mu\), \(\alpha=Q_\mu(d_*)/(T-i bN_\mu^2)\ne0\). Taking boundary traces gives \(U_A|_\Gamma=\alpha\mu\) in distributions. Since \(U_A\) is real analytic through the complete wall, \(\mu\) first has a smooth nonnegative density, and the nontrivial real Helmholtz solution \(\Im(U_A/\alpha)\) vanishes on the entire smooth \(\Gamma\). Its nontriviality on every open set follows by continuation and the nondecaying standing incident quadrature at infinity. A smooth hypersurface contained in the zero set of a nontrivial real analytic function is itself real analytic, including at critical points (Malgrange, Ideals of Differentiable Functions, VI, Proposition 3.11 and Example 3.11.2). Applying this to \(\Gamma\) shows that the density \(\Re(U_A/\alpha)|_\Gamma\) is real analytic and nonzero somewhere. It has full support by connectedness. The distribution/area convention here means that the coefficient of \(\mu\) as a density relative to \(dS\) equals the smooth wall value divided by \(\alpha\).

The imaginary part \(v=\Im(U_A/\alpha)\) vanishes on both walls of the connected smooth shell \(K\setminus\bar A\), and there is nontrivial. If \(k^2\) were its ground eigenvalue, after a sign choice the outer normal derivative of \(v\) would be strictly negative on all of \(\Gamma\) by the Hopf lemma. Apply Green's identity with \(u=\Re(U_A/\alpha)\), zero on the inner wall, to obtain \(\int_\Gamma u\,\partial_\nu v=0\). This contradicts \(u\ge0\) on \(\Gamma\) and its positive total integral. This proves the spectral statement.

Thus any singular component of the recovered probability, any proper closed support, any nonanalytic wall germ of \(K\), or a shell with \(\lambda_2(K\setminus\bar A)>k^2\), excludes such a smooth strictly inner reference. If merely \(\bar A\subset\bar K\), the first trace identity still forces a smooth density: the physical \(U_A\) is smooth up to its own wall and has a smooth extension as a function near that wall, while on the filled exterior it is the true field. Smooth dependence of the original direct scattering problem on smoothly convergent walls passes these conclusions to the varying references. These are restrictions on true single-plane data in a singular hard-obstacle limit. The unrestricted CB problem remains open.

