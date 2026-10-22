There are no fact-graph predecessors in this proof. The two external sources used are specified here with their exact versions; the family and parameter extensions needed below are proved within this proof.

BW: Dean Baskin and Jared Wunsch, Resolvent estimates and local decay of waves on conic manifolds, arXiv:1209.4883v2 (2012; J. Differential Geometry 95 (2013), 183–214), Theorems 1–2, Propositions 4–6, Lemmas 3–6 and Sections 3–6. Theorem 1 says that for a nonnegative Friedrichs conic Laplacian, Euclidean outside a compact set, satisfying Assumptions 1–3, every compactly cut off resolvent continues from Im lambda>0 to Im lambda> -delta log Re lambda, Re lambda>delta^{-1}, and is bounded L^2 to L^2 by C|lambda|^{-1} exp(T|Im lambda|). Assumption 1 is uniform escape of every locally geometric geodesic, including geometric continuations through cones; Assumption 2 excludes three-cone geometric chains; Assumption 3 is transversality of cone flowouts along cone-to-cone geodesics up to the escape time. A continuation is geometric precisely when its two link directions are connected by a link geodesic of length pi. Proposition 6 identifies the transversality condition with absence of a nonzero normal Jacobi field whose metric length vanishes at both cone endpoints. Theorem 2 says that for each smoothing gain s, a sufficiently large time T_s has chi U(t) chi: E_r -> E_{r+s} for all r and t>T_s; E_r=D_r direct-sum D_{r-1}, where D_r is the Friedrichs power scale. Section 5 proves that the wave argument holds with two Euclidean ends, and that the odd subspace of a double gives the Dirichlet problem. Section 6 proves the resolvent assertion from that smoothing property using the free wave correction on each end. Only the real positive-frequency bound is needed here.

FW: G. Austin Ford and Jared Wunsch, The diffractive wave trace on manifolds with conic singularities, arXiv:1411.6913v3 (2016 revision; first posted 2014), Proposition 2.1, Corollary 2.3, Theorem 3.5, Section 4, Lemma 6.1 and the complete composition argument of Section 6. The point-kernel result used is the following specialization to dimension two. On an exact product cone with link Y, away from link geodesics of length pi, the single-diffraction half-wave kernel has the representation integral exp(i[r+r'-t]lambda)d(t,r,y,r',y',lambda) d lambda, with full symbol d in S^0. Its principal coefficient is (rr')^{-1/2}(2pi i)^{-1} chi_+(lambda) K[exp(-i pi sqrt(Delta_Y))](y,y'), when written on scalar kernels with their metric densities understood; the remainder is of strictly negative symbol order. For a conic metric the formula has the nonzero Jacobi determinant factors Theta^{-1/2} on its legs; Theorem 3.5 still gives the full S^0 class, with remainder S^{-1/2+epsilon} for every epsilon>0. Lemma 6.1 transports this result along a single diffractive path with nonconjugate initial and final legs: the phase is their total length minus t, the amplitude is S^0, and the principal coefficient has the same link kernel, the inverse square roots of the two leg lengths, the two Theta factors, the Morse factors, and the composed order-zero microlocalizer symbols. Section 6 composes finitely many such factors by nondegenerate stationary phase under nonconjugacy of consecutive cones. Starting from Lemma 6.1, each further diffraction in dimension two decreases the point-kernel symbol order by 1/2. Thus an itinerary with h>=1 diffractions has order -(h-1)/2 and, in particular, order at most zero. We use this conservative S^0 consequence with its full symbol estimates. We do not use the trace theorem or its extra stationary phase factor. In particular the single-diffraction order is taken from Theorem 3.5/Lemma 6.1 and the order calculation in Section 6, not from the inconsistent printed class exponent preceding (4.9), nor from the trace order. The needed order calculation is also spelled out in paragraph 7 below.

The source versions were checked against their current arXiv pages. Theorem search was attempted and returned unrelated hits; none of those hits is cited as either paper's theorem. The paper identifiers in this proof are their actual arXiv identifiers and in-paper labels.

1. The actual domain and its double.

The formulas for Z and s_j follow by solving y_1+s_1t_1=y_2+s_2t_2. Consequently the two arms have the asserted endpoints. Their angle is theta=2alpha in (2pi/3,pi), and their lengths are positive for all sufficiently large R uniformly for bounded tau. The broken arc is simple. Its complement is connected: the two sectors at the node can be joined by passing around either finite tip. All coordinates on the screen have first coordinate at least R/3 for large R, since its endpoints have first coordinates -rho R_j-c ell_j-eta tau_j and its node has first coordinate (q+1)R/2+O(1).

Take the intrinsic metric completion of the cut plane. There are two distinct boundary copies of Z, one for the sector of angle theta and one for the sector of angle 2pi-theta. Their intrinsic distance is positive: any joining path must pass around one of the finite tips. Their equality as physical coordinate pairs does not identify them in this completion. Doubling along both faces gives a boundaryless conic surface with two Euclidean ends and four cone points: the two tips have angle 4pi, and the node copies have angles 2theta and 4pi-2theta. The involution interchanges the two copies of the slit completion. Its odd subspace, under the isometry u -> (u,-u)/sqrt(2), has exactly the screen's Dirichlet Friedrichs form. This follows first for smooth functions vanishing near the boundary by reflection and the equality of form integrals, and then by closure in H^1. It includes the Friedrichs finite-energy condition at every tip and both node sectors. Thus the Dirichlet kernel is the difference of the double's kernels from the same and the opposite source copies; there is no extra factor of two.

Scale by R about Z_0=R Z_*, where Z_*=((q+1)/2,eta(q-1)/(2c)). The scaled tip distances A_j/R tend to

 lambda_1=(q-1/(2q))/(2c), lambda_2=1/(4c).

Choose once a sufficiently small closed rectangle of positive lengths around this pair, and a small closed neighborhood of the scaled vertex positions. The family arising for bounded tau and large R is contained there. The cone angles are fixed. The central physical balls shrink to the interior point -Z_*, which is separated from every cone and seam. We choose fixed scaled open source and target neighborhoods about that point, with closures separated from the screen. The neighborhoods and the length rectangle are decreased below whenever needed. This makes each strict inequality below uniform, without claiming it for every possible pair of positive arm lengths.

2. Geometric escape and the cone hypotheses.

Use the radial function r=|x-Z| in scaled coordinates. On a straight unit-speed leg, (r^2)''=2. At an ordinary seam crossing, its physical projection is a specular reflection in a radial side. The change of velocity is normal to that side, so (x-Z).dot x is unchanged. At a tip, the link has circumference 4pi. A link continuation by length pi projects either to straight continuation or to the limiting reflection in that supporting line. The same radial scalar product is preserved in both cases. A ray tangent to a side is covered by these equalities. At a node r=0, the one-sided derivatives of r^2 both vanish, regardless of which allowed geometric continuation is chosen. Hence along every geometric geodesic, including those only locally approximable at successive cones,

 r(t)^2=t^2+b_0t+c_0.

If r(0)<=H_0, unit speed gives |(r^2)'(0)|<=2H_0, and consequently r(t)>=t-H_0 for t>=H_0. Once outside a sufficiently large radial ball and pointing outwards the geodesic never returns. This is uniform geometric escape; it makes no assertion of escape for arbitrary diffractive paths.

We enumerate the cone-to-cone legs without an intervening cone. A leg from a node is radial, so it reaches a tip along a seam or escapes; it cannot meet a second radial side transversely. The other possible legs are the tip-to-tip chord on its permitted lifts. To justify completeness, unfold ordinary reflections in radial sides. Three side contacts require angular sweep at least 2theta>pi in the smaller sector, whereas a straight line missing the origin has angular sweep less than pi. In the larger sector the two sides are already separated by more than pi. A tip-to-opposite-side-to-the-same-tip leg would require the perpendicular foot on that other side; its radial coordinate is rho times a positive length and is negative since rho<0, so that foot is outside the side. A path starting or ending at a tip is counted with that side contact in the unfolding test. Passing beyond a finite tip removes a potential side contact and introduces no additional intersection with a supporting line. These observations leave precisely the radial legs and the chord.

There is no geometrically continued three-cone chain. At a node, the two seam directions differ by theta, or by 2pi-theta at the other node; neither is pi modulo the corresponding link circumference. At a tip, the two radial directions toward the two node copies differ by 2pi on the 4pi link. They are not a geometric pair. Let vartheta_i be the chord angle from the ray toward the node at tip i. The nondegenerate triangle has

 0<vartheta_i<pi-theta,
 tan vartheta_1=sigma lambda_2/(lambda_1-rho lambda_2),
 tan vartheta_2=sigma lambda_1/(lambda_2-rho lambda_1).

Thus neither radial/chord pair nor a repeated chord gives a link difference pi. This also treats repeated cone labels. Along each leg unfolding makes a normal Jacobi field an affine scalar function of arclength. Its metric length vanishes at both endpoints only if that affine function is zero. This verifies BW Proposition 6 and FW's leg nonconjugacy, including the source-to-cone and cone-to-target legs when they are used below. Cone separations, leg lengths between different cones and the finitely many angular gaps have positive lower bounds on the chosen compact family. All three BW hypotheses hold with uniform margins.

3. Uniform weak smoothing and full energy inverse.

Here is why applying BW to this family supplies common constants. Choose cone balls of a radius less than 1/200 of the minimum cone separation. Their product cone metrics are identical throughout the family. Away from these balls choose a finite atlas, finite time subdivisions and a microlocal partition of sufficiently small diameter. BW's Lemmas 3 and 4 exclude, respectively, a long geometrically realizable word and a three-cone word geometric at its middle interaction. If there were no uniform partition diameter, compactness of the family and closedness of the geometric relation, exactly as in their proofs, would give a limiting forbidden geometric trajectory for a member of the compact family. The escape estimate and angular gaps in paragraph 2 rule this out. The transverse Jacobi constants in their Proposition 5 are uniform, since the relevant affine legs have lengths in compact positive intervals.

For completeness the smoothing mechanism is the following. BW Lemma 5 decomposes a wave over three successive cone interactions. A pair of successive strict diffractions acquires 1/2-epsilon regularity in dimension two: the first provides coisotropic regularity, transverse propagation to the next cone provides nonfocusing relative to that higher regularity by Proposition 5, and Proposition 4 at the second cone gives the gain. A geometric middle interaction between three cones is excluded. The remaining word with only a middle strict diffraction escapes during the next uniformly bounded interval. A source initially near a cone is propagated for a small common time to the interior microlocal partition before this decomposition. Escaped terms lie in the outgoing region and do not return. Iterating the decomposition gives any prescribed finite gain in D_r direct-sum D_{r-1}. Only finitely many cone model, interior propagation, energy and cutoff seminorms occur for each prescribed gain and each fixed finite time interval. They are bounded uniformly on this compact family. Thus BW Theorem 2 holds here uniformly for every preselected finite collection of domain orders. Its smoothing time is chosen after those orders; there is no assertion of infinite smoothing at one fixed time.

BW Section 6, applied on both ends, now gives ||chi(P-K^2-i0)^{-1}chi||_{2->2}<=C/K for K large, uniformly in the scaled family. The spatial cutoffs can all be chosen constant near each cone, so they preserve every power domain needed. An explicit version of its free-tail correction, also needed for point kernels, is given in paragraph 8. The error there is eventually smaller than 1/2 on L^2, so inversion is the full convergent operator inverse. This step includes arbitrary later propagation. The uniqueness of the outgoing solution follows from the flux identity, Rellich's argument on the Euclidean ends and unique continuation; there is no independent bounded interior component. Incoming estimates follow by complex conjugation.

Unitary L^2 dilation supplies the factor R^2 for the resolvent operator. Therefore, with K=kR, the physical cutoff norm is <=CR/k. Local Caccioppoli on nested cutoffs gives L^2 force to H_k^1 solution with the same O(R) bound for fixed k. In detail, testing with chi^2 conjugate(u) bounds ||chi grad u||^2 by C(k^2||chi_1u||^2+||f|| ||chi_1u||+R^{-2}||chi_1u||^2); using the L^2 estimate gives the assertion. Taking the adjoint of this estimate for the incoming inverse gives H_k^{-1} force to local L^2 with O(R) norm. For f=f_0+div F, the same weak test yields a gradient bound by C(k||chi_1u||+||f_0||/k+||F||); the F term is absorbed by Cauchy–Schwarz. Taking the infimum over decompositions proves the H_k^{-1} to H_k^1 bound. Every cutoff commutator is supported in a smooth annulus with derivative O(R^{-1}). No H^2 regularity at a tip is used. These estimates hold for arbitrarily enlarged fixed cutoff radii, as required for the nested estimates.

4. Exact first physical material derivatives.

The map Psi_tau in the statement satisfies, on its support,

 F_tau-x=O(1), D Psi_tau-I=O(R^{-1}),
 D partial_j Psi_tau=O(R^{-1}), j=1,2.

The estimates hold with the corresponding R-scale bounds for higher spatial derivatives. They follow from A_j comparable to R and their bounded control velocities, and from the cutoff bounds. Psi_tau is a global diffeomorphism for sufficiently large R, equal to the identity centrally and near infinity. Write J_tau=det D Psi_tau and G_tau=J_tau D Psi_tau^{-1}D Psi_tau^{-T}. On the fixed reference Dirichlet form space the pulled-back equation is

 a_tau(v,h)=mathcal F_tau(h),
 a_tau(v,h)=integral [G_tau grad v.grad conjugate(h)-k^2 J_tau v conjugate(h)].

Both partial_jG_tau and partial_jJ_tau have size O(R^{-1}), with compact support in the allowed R-scale region. Difference quotients and the uniform inverse bound first prove differentiability and then give the exact equation

 a_tau(v_j,h)=mathcal F_j(h)-a'_j(v,h),
 ||a'_j(v,.)||_{H_k^{-1}}<=C R^{-1}||chi_R v||_{H_k^1}.

Indeed, subtract the two equations, apply the inverse to the difference, and use convergence of the coefficient difference quotients in their multiplier norms. The term multiplying the difference of solutions tends to zero for fixed R, proving the derivative equation rather than assuming it. Applying the energy inverse to this equation and to the original one gives

 ||chi_R v_j||_{H_k^1}<=CR||mathcal F_j||_{H_k^{-1}}+C||chi_1 v||_{H_k^1}
 <=CR(||mathcal F_j||_{H_k^{-1}}+||mathcal F||_{H_k^{-1}}).

Thus the inverse variation contains both inverse factors: R times R^{-1} times R is R. All source, endpoint, Jacobian and coordinate derivatives belong to mathcal F_j or a'_j. This proves (iii), with no frozen endpoint density and no assertion of an Eulerian H^1 derivative at a moving tip. Since the maps are the identity centrally, observed material derivatives are physical derivatives.

5. Every central geometric path and every strict diffraction margin.

First take tau=0 and x=z=0, and measure tangential coordinates from Z. Put h_j=eta R_j and b_j=t_j.Z. The central point has components -b_j t_j+h_j n_j. Direct computation gives

 b_1=[q-1/2-1/(4q)]R/(2c),
 b_2=(3/2-q)R/(4c)<0.

The normal foot on side 1 is b_1, strictly between 0 and A_1, with both endpoint distances bounded below by positive multiples of R. The side-2 foot is outside the finite side. Thus there is exactly one ordinary single-reflection return, on the long side. Its reflection point remains a uniformly positive scaled distance from the node and tip for all the fixed central neighborhoods and nearby scaled family members.

There is no two-reflection central path. For an initial side-2 reflection followed by a point Z-st_1 on side 1, the tangential coordinates relative to line 2 of the reflected central source and that target are -b_2>0 and -rho s>0. Their joining segment cannot intersect line 2 in its allowed negative tangential half-line. For the other order, the source reflected in side 1 has line-2 tangential coordinate -b_2+2h_1 sigma>0, as does the central target. The same test excludes the final reflection. Three ordinary reflections are excluded by the unfolding sweep 2theta>pi. A reflection twice consecutively on the same line is impossible for a straight intervening leg. Passing around a finite endpoint creates no bend. These tests include every sheet of the double via physical projection. The direct central segment misses the screen. The only non-direct geometric path is therefore the one long-side reflection, with Dirichlet coefficient -1.

It remains to classify cone legs from or to a central point. Direct central-to-tip directions have limiting angle alpha from the ray pointing toward Z. A central ray can also first reflect on the long side and then reach the short tip. The reflection point lies in the long side, and its terminal angle a_ref satisfies

 tan a_ref=eta(q+2rho)/[c(q+4eta^2)], 0<a_ref<alpha.

This follows by reflecting the central source in side 1 and resolving the vector from tip 2 to that image in the (t_2,n_2) basis. Positivity of q+2rho and q+4eta^2 proves the first inequality, and q+2rho<q+4eta^2 proves the second. There is no corresponding reflection on the short side before reaching tip 1 by the positive tangential-coordinate test just used. A last leg to a node must be radial, so an earlier ordinary reflection would have to be tangent to the side; it creates no additional leg. The source lies in the inner sector. There is no cone-free central leg to the other node copy. The list is unchanged under reversing paths. It includes the long-side-reflected leg ending at the short tip.

Here is a check on the full cone links, rather than on a single planar drawing. At the long tip, the directions in the relevant lifts form a subset of

 {0,2pi,alpha,4pi-alpha,vartheta_1,4pi-vartheta_1}

on the circle of length 4pi. At the short tip they form a subset of

 {0,2pi,2pi+alpha,2pi-alpha,2pi+vartheta_2,2pi-vartheta_2,
                 2pi+a_ref,2pi-a_ref}.

The directions 0 and 2pi lead to the different node copies. Since

 2alpha=theta<pi,
 alpha+(pi-theta)=pi-alpha<pi,
 2(pi-theta)<pi,

no difference in either set is pi modulo 4pi. Taking subsets of these sets covers all permitted incoming and outgoing pairings, including the reflected first and last legs and arbitrary repeated cone visits.

At the inner node use link length 2theta. The allowed directions are 0,theta,theta-delta,theta+delta, where delta is the angle between the central ray and the appropriate side. At the limit

 sin delta=eta/|Z_*|<=2eta/(q+1).

For q>=16, alpha<3pi/8 and delta<pi/12, whereas alpha>pi/3. In particular theta+delta<pi, theta-delta>pi/2 and 2delta<pi/3<2theta-pi. Link geodesics of length pi can give differences pi or 2theta-pi. The possible nonzero smaller differences in this set are delta,2delta,theta-delta,theta,theta+delta. The first two are below 2theta-pi, the others exceed it, and all are below pi; hence none is geometric. At the other node only its two side directions occur. They differ by 2pi-theta, strictly greater than pi and strictly less than 2(2pi-theta)-pi. These are not a geometric pair either.

The inequalities are strict for the fixed q and fixed limiting length pair. Shrinking the compact family and fixed scaled central neighborhoods preserves a positive lower bound on all these finite angle gaps, leg lengths and reflection-point margins. The actual ell_j/R perturbations are O(R^{-1/2}), and the physical x,z,tau perturbations give O(R^{-1}) changes. Thus, for R large, every cone interaction of every central-to-central itinerary is strictly diffractive with a common positive angular margin. Arbitrarily many repeated visits do not create new direction types, because the list of cone-to-cone legs is already complete.

6. The cross-arm wave is retained.

The preceding classification does not assert that the raw source cross trace is small. One can check the relevant geometric contribution directly. On line 1 use the full-line current 2 partial_{n_1}Phi_k(.,0), restricted to its finite arm. For a point Z-st_2 with R/8<=s<=R/4 on the short arm, stationary reflection in line 1 occurs at radial coordinate

 t_*(s)=s(q-1-1/(2q))R/(R+2cs).

For q>=16 this point lies strictly within the long arm, with distances of order R from both endpoints. The full-line single-layer field on the source side equals Phi_k(Z-st_2,z_1(tau,0)). At tau=0 the two omitted tails have no stationary point. Their phase derivatives are bounded away from zero, their endpoint amplitude is O(R^{-1}), their amplitude derivative is O(R^{-2}), and their far-tail amplitude is O(R|t|^{-2}). Integration by parts bounds their sum by O(R^{-1}). Consequently the restricted current produces the image wave plus O(R^{-1}) on this short-side window. The image wave is O(R^{-1/2}) on a window of length proportional to R and is not a small L^2 trace. Bounded physical controls and fixed source derivatives preserve these estimates, since the phase derivatives acquire only bounded physical factors and the endpoint velocities are bounded.

This check is included to identify a contribution that cannot be discarded. It is not used as a lower bound for the actual central return and no small norm for this raw cross trace is assumed. Its ordinary reflected leg, its later cone interactions, and all their repetitions remain in the following full wave construction.

7. Finite-time full point kernels.

Fix a finite scaled propagation time T. The minimum cone separation and the finite list of cone-free legs imply that only finitely many cone itineraries have length at most T. Their numbers may depend on T. Source/target neighborhoods are away from all cones. Cover the finitely many relevant wavefronts by the path microlocalizations of FW Section 4.1, with ordinary propagations on unfolded Euclidean charts and exact cone propagations in the fixed cone neighborhoods. Every cone factor is uniformly away from its length-pi link relation by paragraph 5. The link kernel of exp(-i pi sqrt(Delta_Y)) and all its needed derivatives are therefore bounded. All ordinary legs and their subdivisions are nonconjugate.

The full S^0 estimate, not just a principal coefficient, is preserved in this construction. For the order count, set the intermediate frequency to lambda v when composing two positive-frequency conormal kernels. The frequency Jacobian supplies lambda; stationary phase in v and the two intermediate spatial variables supplies lambda^{-3/2}. Joining another diffraction therefore supplies lambda^{-1/2}; joining a geometric leg with symbol order 1/2 supplies net order zero. The transverse Hessian of the sum of Euclidean leg lengths is nonzero: in a normal coordinate at an interior subdivision it is the sum of the reciprocals of the two positive leg lengths, and the longitudinal/frequency block has nonzero determinant. This is the flat case of FW Section 5's Jacobi determinant calculation. Thus its inverse and every required derivative are uniformly bounded on the chosen compact sets. Stationary phase with remainder gives symbol seminorm estimates of every fixed finite order. Iterating finitely many times gives, for a path gamma with h>=1 diffractions,

 integral exp(i[ell_gamma(xi,zeta)-t]lambda)
       b_gamma(t,xi,zeta,lambda) d lambda,
 b_gamma in S^{-(h-1)/2},

modulo a smooth kernel, uniformly in the family. Here xi,zeta are scaled source/target coordinates and ell_gamma is the sum of the appropriate smooth leg lengths. In particular b_gamma is in S^0. The negative-frequency branch has the corresponding conjugate phase and the same order. Finite sums of these expressions and smooth residuals cover the complete finite-time central kernel. The full remainder in each cone model is lower order and remains in the stated symbol class; no leading-symbol replacement of the actual propagator is made.

FW formulates its result on a compact manifold. To use it here, close both Euclidean ends outside a ball beyond the causal range for time T. The sine propagator S(t)=sin(t sqrt(P))/sqrt(P) on the region in question is unchanged by finite propagation. This comparison is made for the sine wave equation; the half-wave operator itself is not claimed to have finite propagation. The positive and negative half-wave formulas give the sine kernel by the microlocal inverse-frequency factor, plus smooth low-frequency terms. Thus the diffractive sine symbols have order at most -1.

With a smooth compact time cutoff the Fourier transform at K>0 of such a term is exp(iK ell_gamma)c_gamma(K), with c_gamma in S^{-1}. One way to see the bound with derivatives is to rescale lambda=Kv and apply stationary phase in (t,v) near t=ell_gamma,v=1. The Jacobian K cancels the two-variable stationary-phase factor K^{-1}; the S^{-1} amplitude remains O(K^{-1}). Away from this critical point integration by parts gives arbitrary powers. A finite number m of scaled spatial derivatives costs at most K^m. Uniform base-variable symbol estimates provide all mixed source/target derivatives in this assertion.

All non-diffractive propagations are flat. Their complete local wave kernels agree with the unfolded Euclidean kernel modulo a smooth kernel, by the wave equation and local uniqueness on their propagation neighborhoods. This identifies the direct and the one long-side reflected contribution to all symbol orders, rather than only to principal order. Odd projection gives the reflected sign -1. The direct term is removed before taking any point-kernel norm, including on the diagonal. More explicitly, on central neighborhoods the screen and free sine kernels agree for small positive times before a signal can reach the screen and return. Their difference vanishes on that whole interval. Hence subtracting the complete free kernel introduces no t=0 boundary term. The reflected kernel is also zero before its positive travel time. Smooth compact-time residuals after these cancellations have Fourier transforms decreasing faster than every preselected power of K. We have therefore identified the finite-time scattered contribution as the negative mirror Green contribution, plus diffractive terms of order K^{-1}, plus an arbitrarily decreasing smooth remainder, subject to the exact late-time assembly next.

8. The outgoing correction and arbitrary late returns.

We give the construction with real wave equation convention (partial_t^2+P)S=0, S(0)=0, partial_tS(0)=I, so that for Im K>0 the outgoing inverse is integral_0^infinity exp(iKt)S(t)dt. This fixes all signs without depending on Fourier normalizations in BW. Let chi_1,chi_2,chi_3 be nested smooth spatial cutoffs, with chi_1=1 on supp chi_2 and chi_2=1 on supp chi_3. The smallest equals one near all cones, the central source/target neighborhoods and the supports of all coefficient variations. All are constant on cone neighborhoods. Their transition regions are in Euclidean ends. Let chi=chi_1. Choose a smooth spacetime cutoff zeta equal to one for t<=r+T_0 and zero for t>=r+T_1 on the ends, independent of space on the compact interior. Here T_1>T_0 is fixed after choosing the required smoothing gain, and r is a smooth end radial coordinate.

For t>=0 put A(t)=zeta(t)S(t)chi and

 F(t)=[partial_t^2+P,zeta]S(t)chi.

Extending A by zero to negative t gives (partial_t^2+P)(H(t)A(t))=delta(t)chi+H(t)F(t). Thus its time transform R_tilde satisfies (P-K^2)R_tilde=chi+F_hat. On each free end solve

 (partial_t^2+P_0)V=(1-chi_2)F, V(0)=partial_tV(0)=0,

where P_0 is the Euclidean positive Laplacian and the source is extended by zero. Define

 R_sharp=R_tilde-(1-chi_3)V_hat,
 E=the time transform of [chi_2 F+[P_0,chi_3]V].

The relations chi_3(1-chi_2)=0 and P=P_0 on the transition regions give the exact identity

 (P-K^2)R_sharp=chi+E=chi(I+E).

The last equality holds since E is supported where chi=1. The construction is applied separately on the two ends and then summed. Its correction factor 1-chi_3 vanishes on the central target neighborhood, where R_sharp is exactly the finite-time sine transform.

Here are the estimates needed on E, including negative input orders. Use D_s=Dom((1+P)^{s/2}) for s>=0, its dual for s<0, and the energy pairs E_s=D_s direct-sum D_{s-1}. Given finite integers N,J and a finite number of time derivatives, choose the gain in paragraph 3 larger than 2J+N plus the orders of all the commutators and time derivatives that will be used. On any compact spatial region the support of derivatives of zeta is a fixed finite late-time interval. Thus F and its required time derivatives map D_{-J,c} to D_{J,c} uniformly, and have as many continuous time derivatives as chosen. Spatial cutoff multiplication preserves these domains: it is constant near the cones, while its commutator with P is supported in the smooth region. Induction in integer powers, local elliptic estimates there, duality and interpolation justify the same assertion for the finite domain indices being used. This avoids any false use of ordinary H^s regularity at a cone.

The exterior correction has a nonzero free tail in dimension two. To bound it, compute the real-convention counterpart of BW (12)–(13):

 V=(1-chi_2)A-S_0(t)(1-chi_2)chi+q(t),
 (partial_t^2+P_0)q=[P_0,chi_2]A,
 q(0)=partial_tq(0)=0.

The source of q is compact in space and time, since [P_0,chi_2] has compact support and zeta eventually vanishes there. For large t and x in a fixed compact set its convolution is evaluated strictly inside the smooth part of the two-dimensional free sine kernel

 S_0(t,x,y)=(2pi)^{-1}(t^2-|x-y|^2)^{-1/2}, t>|x-y|.

For t beyond the maximum source time plus all relevant distances, this kernel is analytic in t and its j-th time derivative is O(t^{-1-j}); fixed spatial derivatives and pairings against compact D_{-J} distributions give analogous polynomial bounds. The same holds for S_0(t)(1-chi_2)chi. At [P_0,chi_3], the first term (1-chi_2)A vanishes. On bounded time intervals the smoothness of V follows directly from its smooth late forcing F and finite-time wave energy estimates; the separate expressions in the displayed decomposition need not each be smoothing at early times. Therefore the combined function [P_0,chi_3]V has the prescribed finite time regularity, vanishes near t=0, and has the controlled analytic free tail. Time integration by parts is now legitimate, with no boundary contribution at zero or infinity; after sufficiently many differentiations the tail is integrable. This is precisely the mechanism of BW Lemma 6, and it applies between the specified positive and negative power-domain spaces. It gives

 ||E(K)||_{D_{-J,c}->D_{J,c}}<=C_{N,J}K^{-N}.

Uniformity holds because source supports, maximal times, free-end coordinates and the finite domain estimates all have already been chosen uniformly. Increasing a desired finite N or J increases T_0; it does not require controlling an uncut infinite wave integral.

For N>=1 and K large, ||E||_{L^2->L^2}<1/2. The exact outgoing identity is

 R(K)chi=R_sharp(K)(I+E(K))^{-1}.

It follows first for Im K>0 from the equation and outgoing uniqueness and then on the real axis by the preceding estimates. Since E maps into the region where chi=1, one also has the particularly useful exact remainder identity

 R(K)chi-R_sharp(K)=-R(K)E(K).

Every later return is included in R on the right; no finite itinerary sum is substituted for that inverse.

Only the following same-order resolvent estimates are needed. For each fixed nonnegative even integer s, fixed compact input support and fixed local output cutoff chi_o constant near the cones, there are finite M_s>=0 and C_s such that

 ||chi_o R(K)g||_{D_s}<=C_s(1+K)^{M_s}||g||_{D_s},
             g in D_s with that compact support.                 (R_s)

The constants may depend on the selected supports and s; use the maximum for the finite list of supports below. To prove (R_s), start at s=0 with the cutoff L^2 bound. On any compact annulus away from the cones, nested interior elliptic estimates for (P-K^2)u=g bound each prescribed finite ordinary Sobolev norm of u by a polynomial in 1+K times the local L^2 norm of u plus the corresponding finite Sobolev norms of g. The coefficients and cutoff derivatives in these estimates are uniform. For s=2p, use nested cutoffs constant near the cones and induct on p in the graph-domain identity

 (1+P)(chi_o u)=chi_o g+(1+K^2)chi_o u+[P,chi_o]u.

At p=1, local energy regularity and the L^2 right-hand side place chi_o u in the Friedrichs operator domain D_2. For the induction step, the first two terms belong to D_{2p-2} by the input assumption g in D_{2p} and the preceding step on larger cutoffs. The commutator is supported away from cones, where the just established ordinary interior estimates control it in H^{2p-2}, and therefore in D_{2p-2}, by a polynomial times ||g||_{D_{2p}}. The graph norm now gives chi_o u in D_{2p} with the same type of bound. This proves (R_s) for the nonnegative even orders actually used. It does not assert arbitrary regularity gain by R. In particular, R delta_z retains its logarithmic diagonal singularity and is not locally H^1; no estimate from D_{-2,c} to D_{1,loc} is asserted or used.

Choose an even J>m_0+2. Apply the already proved error estimate with domain parameter J+2. Since D_{-J} embeds continuously in D_{-(J+2)}, this gives

 E:D_{-J,c}->D_{J+2,c}, with norm <=C_N K^{-N}

for any selected finite N after increasing the smoothing time. In the undifferentiated remainder the exact sequence of spaces is

 D_{-J,c} --E--> D_{J,c} --R--> D_{J,loc}.

Here the first arrow may discard two of E's available positive orders, and the second is precisely (R_J). Hence the cutoff remainder -R E has norm at most C K^{M_J-N} from D_{-J,c} to D_{J,loc}. The regularity gain belongs to E, not to the full resolvent.

Take N>N_0+M_J and only then localize both variables to the central neighborhoods. D_J there has the usual local H^J estimates in Euclidean charts. Centrally supported delta functions and all their derivatives of order at most m_0 have uniformly bounded D_{-J} norm, by dual local H^J embedding on a chart separated from cones. The localized target H^J norm embeds into C^{m_0}. Apply the smoothing composition -R E, rather than R alone, to those delta derivatives. This proves that its central kernel is O(K^{-N_0}) in every prescribed joint source/target C^{m_0} norm. The free and mirror kernels have the same rapidly decreasing late-time error by their explicit free sine kernels and the same integration-by-parts argument. This justifies the exact Green, rather than merely time-truncated, mirror term in paragraph 7.

9. Differentiated finite-time and late-time constructions.

Uniform bounds alone do not imply parameter differentiability. We supply both the coordinate construction and the variation argument. For the high-domain argument replace the affine material labeling by an auxiliary map of the very same physical screen. On disjoint physical vertex balls of radius delta_0 R use translation by that vertex's displacement. At a node both boundary copies receive the same physical translation. Along the middle of side j the endpoint displacement and node displacement have the same normal component tau_j n_j. Interpolate only their tangential displacement using a smooth function of arclength/R. In a normal neighborhood of that side make this tangential interpolation independent of the normal coordinate and keep the normal displacement constant. The map in these coordinates is (s,n)->(s+f(s),n+tau_j). It extends smoothly across the doubled seam. Make the gluing cutoffs constant near the seam and even in its normal coordinate; join to the vertex translations and to the identity away from the tree. The vertex balls and side strips have disjoint overlaps except in the prescribed translation zones. A partition with these properties exists by first choosing smaller vertex balls and then strips of width less than their separation. All spatial derivatives of the displacement satisfy the corresponding R-scale bounds, so the resulting map is a diffeomorphism for large R. It carries exactly the same entire screen, is the identity centrally and near infinity, and uses no off-screen physical control.

After scaling about Z_0 and unitary density pullback, the resulting nonnegative operator P_tau acts on a fixed L^2 space. It equals a fixed exact cone operator on fixed cone balls. Its variation P'_j is a differential operator of order at most two, with smooth compactly supported coefficients outside those balls, and every fixed coefficient seminorm is O(R^{-1}). The power-domain spaces for each fixed order have common underlying sets and uniformly equivalent norms: near cones the operators are identical; away from cones this follows by ordinary elliptic regularity and a partition constant near cones. Induction in even integer powers, followed by duality and interpolation, proves the assertion. It also gives P'_j:D_s->D_{s-2} with norm O(R^{-1}) for every fixed index needed.

On the fixed wave energy spaces let mathcal U_tau(t) be the full first-order wave group. Its generator variation mathcal B_j is compactly supported away from cones and loses at most two orders in this scale, with norm O(R^{-1}). Difference quotients in the energy equation and Duhamel's formula give

 partial_j mathcal U_tau(t)=integral_0^t mathcal U_tau(t-s) mathcal B_j mathcal U_tau(s) ds.

For a direct justification, initially use compact smooth data in a high common domain. The difference quotient solves the inhomogeneous first-order equation with the coefficient difference quotient as source. Finite-time energy estimates and convergence of those coefficients give convergence to the displayed integral in a lower domain. Density then extends this identity to any of the finite domain mappings used below with its specified loss. Thus it is a derivative identity, not an inference from family boundedness.

Insert a compact cutoff equal to one on supp mathcal B_j on each side of that operator, and use larger compact source/target cutoffs. If t exceeds twice the smoothing time for a chosen gain, then either s or t-s exceeds that smoothing time. In the first case apply uniform BW smoothing to the right localized factor and propagate the smoothed data through the insertion and the left finite-time group. In the second case apply it to the left localized factor, with the right group and insertion bounded in the lower energy order. Reserve two extra orders for the insertion and as many more as the prescribed time derivatives require. This proves arbitrary preselected smoothing for the first parameter variation on the finite late-time intervals used by zeta. Endpoint terms when differentiating in t are finite compositions with the generator and consume only the reserved orders. All constants are uniform, and the variation retains its O(R^{-1}) coefficient factor.

Use this differentiated smoothing when forming partial_j F and partial_j V in paragraph 8. The exterior Euclidean operators and cutoffs can be fixed in the auxiliary charts, since the physical map is the identity there. The same finite-time estimates and the same analytic free-tail formula then give, for any prescribed N,J,

 ||partial_j E(K)||_{D_{-J,c}->D_{J,c}}<=C_{N,J}R^{-1}K^{-N}, j=1,2,

after choosing a sufficiently large smoothing time. Weakening the displayed bound by dropping R^{-1} would also suffice. Exact inverse variation in these charts is partial_j R=-R P'_j R, interpreted with nested compact cutoffs on supp P'_j. Both inverse factors are retained. We now specify all indices for differentiating the exact remainder -R E. Use the same even J>m_0+2 as in paragraph 8 and choose the smoothing reserve for both E and E'_j with domain parameter J+2. Their restrictions map D_{-J,c} to D_{J+2,c}, with norms respectively C_N K^{-N} and C_N R^{-1}K^{-N}. The two derivative terms have the following mappings:

 D_{-J,c} --E--> D_{J+2,c} --R--> D_{J+2,loc}
       --P'_j--> D_{J,c} --R--> D_{J,loc},
 D_{-J,c} --E'_j--> D_{J,c} --R--> D_{J,loc}.

The first line is R P'_j R E. Before P'_j insert a compact cutoff equal to one on its support; multiplying by that cutoff is bounded on D_{J+2}. P'_j has the proved two-order loss and O(R^{-1}) coefficient norm, and its output is compactly supported. Thus both uses of R are exactly the admissible same-order bounds (R_{J+2}) and (R_J). The second line is R E'_j and uses (R_J). Their norms are bounded by

 C R^{-1}K^{M_{J+2}+M_J-N} and C R^{-1}K^{M_J-N}, respectively.

Together with the undifferentiated norm C K^{M_J-N}, these prove arbitrary prescribed remainder decay by taking N>N_0+M_{J+2}+M_J+1 before choosing the smoothing time. Only these smoothing compositions are applied to central delta derivatives. The local Sobolev argument of paragraph 8 then gives every required mixed source/target derivative of the remainder and its first control derivative. No full resolvent is applied as an arbitrary-order smoothing operator. Returning to the affine labeling of paragraph 4 only relabels the physical screen; both maps are the identity centrally, so the computed observed derivative is identical. The physical energy cost remains the O(R) estimate already proved there.

For the finite-time part, every constituent cone model is fixed in these charts. The unfolded leg maps, cutoffs, phases and the nondegenerate stationary-phase operations are smooth in the scaled vertex and length parameters. Differentiating their finite composition gives the first parameter derivative with all symbol seminorms controlled. The smooth residuals have the same property by the Duhamel identity, with an arbitrary finite regularity reserve. A physical control moves a scaled vertex and a scaled length by O(R^{-1}); hence partial_j ell_gamma=O(R^{-1}) and partial_j b_gamma=O(R^{-1}) in each fixed symbol seminorm. A physical source or target derivative is R^{-1} times a scaled coordinate derivative. Consequently differentiating exp(iK ell_gamma) in any one physical variable produces a factor at most C K/R=Ck. For any fixed finite source/target orders and at most one physical control derivative, the finite diffractive contribution is still O(K^{-1})=O(R^{-1}). The arbitrary-order late remainder is smaller after its orders have been selected. No two-control mixed derivative has been used.

10. Physical kernel, complete analytic norms and full outgoing input.

Under x=Z_0+R xi and z=Z_0+R zeta, a two-dimensional scalar Green kernel has dilation factor one: the operator and its delta source both acquire R^{-2}. This differs from the R^2 factor for the unitarily scaled L^2 resolvent operator. The scalar density normalization of the FW formulas converts trivially on the central Euclidean charts; the auxiliary map and its density Jacobian are the identity there. Paragraphs 5–9 therefore give exactly

 G^s_{R,tau}(x,z)=-Phi_k(x,z_1(tau,z))+E_R(tau,x,z),

with the derivative bounds in (i). The reflected source formula is the actual reflection in the moving line 1. In particular its physical control velocity is partial_{tau_1} z_1=2n_1 and partial_{tau_2}z_1=0. The formula holds on the diagonal because the free singularity was canceled at the wave-kernel level before estimating it. Enlarging the fixed physical ball before choosing R covers every B and every finite derivative order in the statement.

The scattered kernel satisfies Helmholtz in both central variables. In the first variable this is its defining equation after removal of the source. Reciprocity in the second variable follows either by the symmetric Friedrichs resolvent and continuation from Im K>0, or by the bilinear Green identity with both outgoing fields. The bilinear identity has no complex conjugation. It yields G^s(x,z)=G^s(z,x). Reflection is a rigid Euclidean map in z, so the image term also satisfies Helmholtz in both variables. The error and all the indicated control derivatives consequently satisfy Helmholtz centrally. This is the structure used for the following analytic-norm estimate.

For any regular Helmholtz solution g on a real disk larger than B_b, Fourier orthogonality gives its complete regular expansion g=sum_{n in Z}c_n psi_n. No singular Bessel solution is permitted at the origin. Write h=|n|. Uniformly on 0<=r<=b, the normalized Bessel series has

 (2/k)^h h! J_h(kr)=r^h(1+O((h+1)^{-1})).

This follows directly from its power series: the sum of the absolute values of the nonconstant normalized terms is at most exp(k^2 b^2/[4(h+1)])-1. Hence for all sufficiently large h its magnitude is at least r^h/2. Integrating its squared modulus in r dr and using angular orthogonality gives

 |c_n|<=C sqrt(h+1)b^{-h-1}||g||_{L^2(B_b)}.

For the finitely many remaining h, the corresponding radial integrals are positive since J_h is not identically zero. Their constants can be absorbed into C. No division by a possibly zero J_h(kb) is made.

For complex z=(z_x,z_y), the holomorphic formula is

 psi_n(z)=(z_x+epsilon_n i z_y)^h
  sum_{l>=0} [(-k^2(z_x^2+z_y^2)/4)^l h!/(l!(h+l)!)],

where epsilon_n=1 for n>=0 and -1 for n<0. Thus on |z|<=K_0,

 |psi_n(z)|<=C_k,K_0 (sqrt(2)K_0)^h.

Both sums of |c_n|(2L)^h and of |c_n|sup|psi_n| converge and are bounded by C||g||_{L^2(B_b)}, because b exceeds 2L and sqrt(2)K_0. Uniform convergence on a slightly larger complex ball also gives the required holomorphic extension. The two coefficients for n and -n remain independent. Applying this estimate to the kernel, its finitely many source derivatives and each first control derivative gives the required Y bounds. The image distance from fixed central source/target points is 2eta R+O(1), so Hankel asymptotics and their fixed finite derivatives give O(R^{-1/2}) bounds on the real balls. The image therefore has Y norm O(R^{-1/2}), while the error has Y norm O(R^{-1}).

For w in W_a the exact exterior circle representation, with nu_z pointing radially out of the disk, is

 w(y)=integral_{S_a}[partial_{nu_z}Phi_k(y,z) w(z)
                       -Phi_k(y,z)partial_nu w(z)] ds_z,

for |y|>a. It follows by Green's identity in an annulus and the outgoing cancellation at infinity, first for smooth outgoing traces and then by trace-space continuity. All y near the screen lie outside this circle. Apply the bounded finite-R screen scattering operator to this representation, or equivalently solve the represented Dirichlet trace using uniqueness. This gives

 s_{R,tau}[w](x)=integral_{S_a}[partial_{nu_z}G^s_{R,tau}(x,z) w(z)
                         -G^s_{R,tau}(x,z)partial_nu w(z)] ds_z.

The integrals are the H^{-1/2},H^{1/2} dual pairings on the fixed circle. The source-circle kernels and their first control derivatives have uniformly bounded C^2 dependence on the circle parameter with values in Y, of size CR^{-1/2}, by (i) and the analytic lift. This controls both pairings in Y. For an explicit vector-valued justification, their Fourier coefficients in the circle parameter have Y norm bounded by C R^{-1/2}(1+|n|)^{-2}. Cauchy–Schwarz against the H^{1/2} or H^{-1/2} trace weights gives an absolutely convergent Y-valued series bounded by C R^{-1/2}M(w). The same argument applies to both physical first derivatives, uniformly on Q_R. This proves the upper bound in (ii) for the whole W_a unit ball, not merely pointwise convergence for fixed sources. The source kernels with z on S_a are representation kernels and are not asserted individually to be elements of W_a.

For the lower bound use w_0(y)=Phi_k(y,0)/M(Phi_k(.,0)). Its source is strictly inside the circle, so it belongs to W_a and has norm one. At x=z=0 the reflected distance is 2|eta R-tau_1|=2eta R+O(1), uniformly in the bounded box. The outgoing Hankel expansion gives

 |Phi_k(0,z_1(tau,0))|=(16pi k eta R)^{-1/2}(1+O(R^{-1})).

By (i) the actual scattered value differs from its negative by O(R^{-1}). For R large its modulus is at least a fixed positive multiple of R^{-1/2}, uniformly in tau. Evaluation at the origin is bounded by the Y norm, and the fixed denominator M(Phi_k(.,0)) is finite and nonzero. This proves the positive lower bound in (ii).

Finally, Re m>0 because the phase of exp(-i*pi/4+i eta^2 u^2/2) lies strictly between -pi/2 and pi/2 on [-1/4,1/4]. The choices of tau_j^0 and Q_R in the statement are therefore well defined and stay in a fixed closed subrectangle of U. All constants and derivative choices were made before R tends to infinity, so they apply to these possibly R-dependent boxes without differentiating their centers. The proof controls the complete actual outgoing return and its full inverse; it does not apply this return bound to a plane wave or a regular entire control field with an incoming part. The distinct illumination and physical connected-obstacle obligations in the statement are not used as hypotheses or conclusions. This completes the whole screen theorem.
