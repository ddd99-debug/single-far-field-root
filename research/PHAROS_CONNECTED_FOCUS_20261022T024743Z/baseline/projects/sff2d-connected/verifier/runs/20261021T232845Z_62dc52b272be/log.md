started_at_utc: 2026-10-21T23:28:45.235143+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a160cb-b8e7-7031-a7d8-beb823d71e3b
--------
user
Run_id: 20261021T232845Z_62dc52b272be. Statement: Fix k>0 and q>=16. Fix an oriented orthonormal coordinate system in R^2; all coordinates below are in this system. Define

 c=(1/2)sqrt(1-1/(2q)), eta=sqrt(1-c^2), alpha=arccos(c),
 theta=2alpha, rho=2c^2-1, sigma=2c eta,
 t_1=(c,eta), t_2=(c,-eta), n_1=(-eta,c), n_2=(-eta,-c),
 omega_1=(rho,sigma), omega_2=(rho,-sigma), beta=2k eta.

The following choices specify the control boxes, but the kernel conclusion below is uniform on every fixed bounded control rectangle. Set

 m=eta exp(-i*pi/4)/sqrt(2pi) integral_{-1/4}^{1/4} exp(i eta^2 u^2/2) du,
 m_tilde=(1+m)/2, R_1=R, R_2=qR,
 a_j(tau_j)=-m_tilde exp(i[2k eta^2 R_j-beta tau_j]).

Here R>0 is the scale parameter. The real part of m is positive, so m_tilde is nonzero. Choose the unique tau_1^0,tau_2^0 in [-pi/beta,pi/beta) such that a_1(tau_1^0)=|m_tilde| and a_2(tau_2^0)=i|m_tilde|. Define

 Q_R={tau in R^2: |tau_j-tau_j^0|<=pi/(12beta), j=1,2}.

Fix any T_*>2pi/beta+1, and put U=(-T_*,T_*)^2. For tau=(tau_1,tau_2) in U define

 ell_j=(1/4)sqrt(R_j/k),
 y_j=-R_j omega_j+tau_j n_j, E_j=y_j-ell_j t_j,
 Z=((q+1)R/2-(tau_1+tau_2)/(2eta),
       eta(q-1)R/(2c)+(tau_1-tau_2)/(2c)),
 s_1=(q-1/(2q))R/(2c)+(-rho tau_1-tau_2)/(2c eta),
 s_2=R/(4c)+(-tau_1-rho tau_2)/(2c eta), A_j=s_j+ell_j,
 T_{R,tau}=(Z-[0,A_1]t_1) union (Z-[0,A_2]t_2),
 Omega_{R,tau}=R^2\T_{R,tau}.

For sufficiently large R, both A_j are positive and E_j=Z-A_jt_j. T_{R,tau} is the entire finite bent screen, with both faces, both tips and the node. Let P_{R,tau} be the nonnegative Dirichlet Friedrichs Laplacian on Omega_{R,tau}: its form domain is the closure of C_c^infinity(Omega_{R,tau}) in H^1, and its quadratic form is integral |grad v|^2. A zero-trace locally finite-energy Dirichlet solution belongs to this form domain after compact localization. An inhomogeneous trace is interpreted by subtracting a local H^1 lift of that trace before imposing the same condition. In particular the two faces are not assigned independent unconstrained node traces.

Let Phi_k(x,z)=(i/4)H_0^(1)(k|x-z|). If f solves (Delta+k^2)f=0 near the screen, let s_{R,tau}[f] be the locally finite-energy outgoing solution in Omega_{R,tau} with complete trace -f on the screen. Outgoing means the two-dimensional Sommerfeld condition at infinity. For central source points z define

 G^s_{R,tau}(x,z)=s_{R,tau}[Phi_k(.,z)](x),
 z_1(tau,z)=z-2[n_1.(z-Z)]n_1.

Here G^s is the scattered kernel, with the free diagonal singularity already subtracted.

Fix L>0, K_0=8L+1/k, b>4K_0+4/k, and a>b+1/k. Write S_a={x:|x|=a} and B_B={x:|x|<B}. For n in Z, with h=|n|, let

 psi_n(r,v)=(2/k)^h h! J_h(kr) exp(i n v).

Its holomorphic extension to C^2 is understood by its power series. For t>0 let X_t be the real Banach space of series g=sum_{n in Z} c_n psi_n with independent complex coefficients c_n and norm sum |c_n|t^{|n|}. Let Y be the completion of the regular Helmholtz solutions holomorphic on a neighborhood of {|z|<=K_0} in C^2 under the finite norm

 ||g||_Y=sum_{n in Z}|c_n|(2L)^{|n|}+sup_{z in C^2, |z|<=K_0}|g(z)|

The actual outputs asserted below belong to the uncompleted space as well. W_a is the space of outgoing Helmholtz solutions outside the closed disk of radius a having compatible Cauchy traces in H^{1/2}(S_a) times H^{-1/2}(S_a), with norm

 M(w)=||w|_{S_a}||_{H^{1/2}}+k^{-1}||partial_r w|_{S_a}||_{H^{-1/2}}.

Compatibility means both entries are the traces of the same outgoing solution; arbitrary independent boundary pairs are not allowed. For a Y-valued map h on Q_R set

 ||h||_{C^1(Q_R;Y)}=sup_{tau in Q_R}(||h(tau)||_Y+||partial_{tau_1}h(tau)||_Y+||partial_{tau_2}h(tau)||_Y).

All derivatives in tau below are physical control derivatives at fixed central x,z; only one control differentiation is asserted.

The complete finite-screen return theorem is as follows.

(i) For every fixed B>2a and integer m_0>=0 there are C_{B,m_0},R_{B,m_0}>0, depending only on k,q,T_*,B,m_0, such that, for R>=R_{B,m_0}, tau in Q_R and x,z in B_B,

 G^s_{R,tau}(x,z)=-Phi_k(x,z_1(tau,z))+E_R(tau,x,z),
 |partial_tau^mu partial_x^v partial_z^w E_R(tau,x,z)|<=C_{B,m_0}/R
       whenever |mu|<=1 and |v|+|w|<=m_0.

The statement includes the diagonal x=z. The same assertion holds uniformly for tau in any fixed closed subrectangle of U, with constants also allowed to depend on that rectangle. Each prescribed finite derivative collection has its own constants and threshold.

(ii) The actual scattering map w -> (tau -> s_{R,tau}[w]) satisfies, for all sufficiently large R,

 c_0 R^{-1/2} <= ||s_R||_{W_a -> C^1(Q_R;Y)} <= C_0 R^{-1/2},

where c_0,C_0>0 depend only on the preceding fixed data. All positive and negative Fourier modes and the complete compatible outgoing circle data are included.

(iii) The full inverse used in (i) has the following energy bound. For any sufficiently large fixed H, take smooth nested R-scale cutoffs containing the screen and all material changes, with j-th derivatives bounded by C_j R^{-j}. If a force is supported in {|x|<=HR}, and chi_R is such a cutoff equal to one on that ball, the outgoing and incoming inverses of P_{R,tau}-k^2 satisfy

 ||chi_R u||_{L^2} <= C(R/k)||f||_{L^2},
 ||chi_R u||_{H_k^1} <= CR||f||_{H_k^{-1}},

uniformly on closed bounded control rectangles. Here ||v||_{H_k^1}^2=||grad v||_2^2+k^2||v||_2^2 on the Dirichlet energy space, and H_k^{-1} is its dual; an equivalent norm for compact weak forces f=f_0+div F is the infimum of ||f_0||_2/k+||F||_2. The cutoffs may be enlarged by any fixed factor, changing C.

To specify material derivatives in this assertion, let Z_0=Z(0), let B_tau t_j=(A_j(tau)/A_j(0))t_j, and let

 F_tau(x)=Z(tau)+B_tau(x-Z_0),
 Psi_tau(x)=x+chi_{tree,R}(x)(F_tau(x)-x),

where chi_{tree,R}=1 near the whole reference tree, vanishes on a fixed central observation ball and outside an R-scale neighborhood, and has derivatives O(R^{-j}). For large R this is a diffeomorphism carrying the reference screen to T_{R,tau}. Pull solutions and complete weak forces back by Psi_tau to the reference Dirichlet energy space, and denote them by v_tau and mathcal F_tau. For every C^1 family of such supported forces,

 ||chi_R v||_{C^1(Q_R;H_k^1)} <= CR||mathcal F||_{C^1(Q_R;H_k^{-1})}.

The physical k is fixed throughout, the scaled frequency is K=kR, and q is fixed before R tends to infinity. No uniformity as q grows, as k tends to zero, or over all derivative orders at once is asserted. This is a theorem about zero-thickness screens. It asserts no original-plane illumination estimate, positive-thickness transfer, finite regular-control feedback estimate, or pair of smooth physical obstacles with equal far field. Regular entire Helmholtz controls and the plane wave have incoming parts and are not included in W_a merely because they solve Helmholtz near the screen.
. Proof:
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

For each fixed domain order, nested cutoff estimates for R have only polynomial losses in K. To verify this claim, start with the cutoff L^2 estimate. Commuting powers of 1+P through the equation produces powers of 1+K^2 and cutoff commutators supported away from the cones. Interior elliptic estimates on the commutator supports and a finite induction give local D_j output bounds for compact D_j input. Dualizing the incoming estimate supplies negative input indices, and repeating the induction supplies any prescribed finite pair of indices. All intermediate cutoffs are constant near cones. Thus the exponent is finite for each fixed pair; no uniform exponent over all pairs is required.

Choose N in the error estimate larger than those polynomial losses and the desired final decay order. Only then localize both variables to the central neighborhoods. D_s there has the usual local H^s estimates in Euclidean charts. For J>m_0+2, centrally supported delta functions and all their derivatives of order at most m_0 have uniformly bounded D_{-J} norm: this follows by dual local H^J embedding on a chart separated from the cones. The localized output H^J estimate embeds into C^{m_0}. Applying the high-order error operator to these delta derivatives gives joint source/target bounds. Consequently the centrally localized kernel of Rchi-R_sharp is O(K^{-N_0}) in any prescribed finite C^{m_0} norm, for any prescribed N_0 after the preceding choices. The free and mirror kernels have the same rapidly decreasing late-time error by their explicit free sine kernels and the same integration-by-parts argument. This justifies the exact Green, rather than merely time-truncated, mirror term in paragraph 7.

9. Differentiated finite-time and late-time constructions.

Uniform bounds alone do not imply parameter differentiability. We supply both the coordinate construction and the variation argument. For the high-domain argument replace the affine material labeling by an auxiliary map of the very same physical screen. On disjoint physical vertex balls of radius delta_0 R use translation by that vertex's displacement. At a node both boundary copies receive the same physical translation. Along the middle of side j the endpoint displacement and node displacement have the same normal component tau_j n_j. Interpolate only their tangential displacement using a smooth function of arclength/R. In a normal neighborhood of that side make this tangential interpolation independent of the normal coordinate and keep the normal displacement constant. The map in these coordinates is (s,n)->(s+f(s),n+tau_j). It extends smoothly across the doubled seam. Make the gluing cutoffs constant near the seam and even in its normal coordinate; join to the vertex translations and to the identity away from the tree. The vertex balls and side strips have disjoint overlaps except in the prescribed translation zones. A partition with these properties exists by first choosing smaller vertex balls and then strips of width less than their separation. All spatial derivatives of the displacement satisfy the corresponding R-scale bounds, so the resulting map is a diffeomorphism for large R. It carries exactly the same entire screen, is the identity centrally and near infinity, and uses no off-screen physical control.

After scaling about Z_0 and unitary density pullback, the resulting nonnegative operator P_tau acts on a fixed L^2 space. It equals a fixed exact cone operator on fixed cone balls. Its variation P'_j is a differential operator of order at most two, with smooth compactly supported coefficients outside those balls, and every fixed coefficient seminorm is O(R^{-1}). The power-domain spaces for each fixed order have common underlying sets and uniformly equivalent norms: near cones the operators are identical; away from cones this follows by ordinary elliptic regularity and a partition constant near cones. Induction in even integer powers, followed by duality and interpolation, proves the assertion. It also gives P'_j:D_s->D_{s-2} with norm O(R^{-1}) for every fixed index needed.

On the fixed wave energy spaces let mathcal U_tau(t) be the full first-order wave group. Its generator variation mathcal B_j is compactly supported away from cones and loses at most two orders in this scale, with norm O(R^{-1}). Difference quotients in the energy equation and Duhamel's formula give

 partial_j mathcal U_tau(t)=integral_0^t mathcal U_tau(t-s) mathcal B_j mathcal U_tau(s) ds.

For a direct justification, initially use compact smooth data in a high common domain. The difference quotient solves the inhomogeneous first-order equation with the coefficient difference quotient as source. Finite-time energy estimates and convergence of those coefficients give convergence to the displayed integral in a lower domain. Density then extends this identity to any of the finite domain mappings used below with its specified loss. Thus it is a derivative identity, not an inference from family boundedness.

Insert a compact cutoff equal to one on supp mathcal B_j on each side of that operator, and use larger compact source/target cutoffs. If t exceeds twice the smoothing time for a chosen gain, then either s or t-s exceeds that smoothing time. In the first case apply uniform BW smoothing to the right localized factor and propagate the smoothed data through the insertion and the left finite-time group. In the second case apply it to the left localized factor, with the right group and insertion bounded in the lower energy order. Reserve two extra orders for the insertion and as many more as the prescribed time derivatives require. This proves arbitrary preselected smoothing for the first parameter variation on the finite late-time intervals used by zeta. Endpoint terms when differentiating in t are finite compositions with the generator and consume only the reserved orders. All constants are uniform, and the variation retains its O(R^{-1}) coefficient factor.

Use this differentiated smoothing when forming partial_j F and partial_j V in paragraph 8. The exterior Euclidean operators and cutoffs can be fixed in the auxiliary charts, since the physical map is the identity there. The same finite-time estimates and the same analytic free-tail formula then give, for any prescribed N,J,

 ||partial_j E(K)||_{D_{-J,c}->D_{J,c}}<=C_{N,J}R^{-1}K^{-N}, j=1,2,

after choosing a sufficiently large smoothing time. Weakening the displayed bound by dropping R^{-1} would also suffice. Exact inverse variation in these charts is partial_j R=-R P'_j R, interpreted with nested compact cutoffs on supp P'_j. Both inverse factors are retained. The fixed-order polynomial estimates from paragraph 8 therefore show that the derivative of the exact late remainder -R E, namely -R'_j E-R E'_j, has arbitrary prescribed central decay after enlarging N. The same delta-function and local Sobolev argument gives all its required source/target derivatives. Returning to the affine labeling of paragraph 4 only relabels the physical screen; both maps are the identity centrally, so the computed observed derivative is identical. The physical energy cost remains the O(R) estimate already proved there.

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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T232845Z_62dc52b272be/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, verify the cited theorems, and write the JSON verdict to the specified path.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

## 当前最高优先策略覆盖：原题反例C／唯一性U各半（2026-10-22香港时间）

用户明确原话：“三维和二维都分配一半力量开始找原题反例。”完整本轮命令已逐字追加INSTRUCTIONS.md。已读 materials/half-original-counterexamples-20261022/USER_REQUEST.txt、POLICY.json、HANDOFF.txt，及ops新增PROBLEM/OPERATOR顶部覆盖。

- 现有6研究份额按 **3原题反例构造C＋3唯一性U** 实际安排；每侧工人/原生助手组合由main决定，C侧至少一名实际承担构造证明的工人。main1和至多1在途verifier另计，总模型上限8，不扩容。
- 本条明确取代下文及旧TASK/历史中的 **UNIQUENESS_ONLY、只证明、禁止原题物理反例构造的human-closed**，不再请求开启许可。其他无关限制保留。旧禁令仅作历史，不再控制新的构造任务。
- 原题全部数学条件不变：二维、预先固定k/d、同一系数严格为1的平面波；两个不同非空有界连通障碍，各有完整一侧嵌入C∞连通边界与连通完整外域，所有观测方向的完整复远场严格相等。此类完整反例也是原命题的解决出口。不得把有限模态、数值近根、辅助压力/引理反例或分离材料版本当作完成。
- 立即滚动调整，保护有价值在途完整工作至自然边界，逐个native assign/回读TASK/start；助手只用pharos sub，不整批恢复。HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md持续记录每席实际侧别、任务、进程/round、待交接交付物和实际3C+3U达成时间。
- 20:37/20:43UTC后续核对：首个真实空闲份额即先启动C证明工人，不等三个助手/任务一齐完成；以本地原生状态及完整返回为准。实际max C1于20:39:05、sub2 C2于20:40:02、sub4 C3于20:42:51启动；sub5已结束不算在途U，20:47:08实际3C+3U已落实，max3旧W完整接受后自然结束，不以W替代原题C；详见根HALF回执。
- 完整且有原审查的Rethlas成果仍为高可信基线，尤其C093—C095一般局部解析输入逆、同一原平面有限真实远材料照射、联合反馈/度数闭合；二维需重建公式/辐射/拓扑，真正新缺口是原题连通条件与完整实际闭合。原二维R001–R017特殊类排除保留为构造范围检查，不能因此预判一般目标必真。
- main执行补记22:24UTC（非新增人类原话）：当前C=max/max3两证明工人与sub6原生助手，U=sub2/sub5两原生助手与max2证明工人。max4完整SECTION已接受1a8e9272aeee0a0b、报告/release读后自然结束；其释放C3份额交sub6研究新共同零切口/完整连通端口机制。sub5自然结束计数审读后转入新接受SECTION的完整曲面反检验，仍属U而非原题C。单gate已交回main，不增加第7研究角色。首次3C+3U时间不变；当前任务、round/进程和完整报告门禁见HALF回执顶部，旧在途名单仅作历史，不跨自然结束沿用。
- 继续同一持续Goal、既有模型和桌面账号、单在途验证；无外部发布/消息、接管其他项目/Rethlas/C158或新项目/automation授权。此项目main只执行本二维项目，另一项目由其原生main执行。
- main执行补记22:49UTC（非新增人类原话）：实际C=max/max3/sub6，U=max4/sub2/max2。sub6完整切口报告后转入新的C2实际返回整体审读；sub5完整改动输入曲面报告后自然结束，其U2席位由max4于22:48:21接续完整命题证明及唯一nativegate。max4当前是U2，不再按旧C3归属计数。改动输入例绝不算原题C；25项接受事实/历史正面机制保留。自然结束和新启动以HALF回执顶部为准。
- main执行补记23:03UTC（非新增人类原话）：max26/max2_25已自然结束，完整290/830行报告读后，23:02:10释放份额分别交C1sub5全局原出射场基点架构与U3sub1精确Moutard匹配接口。当前C=sub5/max3/sub6，U=sub2/max4/sub1，共6研究，max3为实际C证明工人；组合2工人＋4助手，未增加预算。U1于22:57:08转审新实际Hessian；max4独占单gate。任务始终按问题侧别计数，不沿用home旧标签。

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证与共享计算限额不变；原human-closed物理构造限制现已由顶部3C+3U明确命令取代。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal仍有效；原不增加角色限制已由12:02UTC新指令取代，原不重开物理反例构造已由顶部3C+3U明确命令取代。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目，原生事实图在本次启动时为空、现已产生事实，当前状态以fact graph与ROUTES为准；Rethlas二维R001—R017数学历史始终保留。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 当前以原题反例构造C和唯一性证明U各半持续研究，原UNIQUENESS_ONLY及禁止原题物理构造的human-closed由20:30本轮明确指令取代。旧二维TERMINAL_DUAL_TRACK或C001历史不能自动充当本次原题完成；固定数学类别和完整数据仍须逐项满足。允许反检验候选引理并保留错误/开放桥梁，不能预判主命题必真或必假。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 旧human-closed中禁止原题物理反例构造的部分已由本轮3C+3U命令取代；与此无关的限制保留。原历史证据、失败及旧命令原话不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Baskin Wunsch 1209.4883v2 Theorem 1 Theorem 2 resolvent C lambda inverse logarithmic region weak nontrapping smoothing ...
codex
The theorem search returned unrelated results, so I’m checking the exact arXiv versions directly. I’m also testing the proof’s exhaustive path classification, since the kernel estimate depends on it.

web search: 
web search: 'Theorem 1.'
web search: 
web search: 
codex
The main source statements match the cited versions, and the geometric classification appears consistent so far. I’m now checking the late-time resolvent correction and the parameter derivatives that turn the finite-time kernel estimates into the asserted full return theorem.

web search: 
web search: 
web search: 
web search: 
codex
The analytic norm estimate and the treatment of all compatible outgoing circle data check out. One concern remains in Section 8: it claims resolvent bounds between arbitrary Sobolev-domain orders. I’m checking which bounds the late-time remainder actually needs, since the resolvent retains its local diagonal singularity.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

codex
The review found one false claim in Section 8. A compactly localized full resolvent retains the logarithmic point-source singularity, so it cannot map arbitrary negative domain orders into arbitrary positive ones. The repair is to state the permitted resolvent mappings and apply them after the smoothing error operator. I’m recording a “wrong” verdict under the required strict rule.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T232845Z_62dc52b272be/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T232845Z_62dc52b272be/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T232845Z_62dc52b272be/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..3454bd9c5e4787a97907698e51b93f451cf2d36e
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T232845Z_62dc52b272be/verification.json
@@ -0,0 +1,14 @@
+{
+  "verification_report": {
+    "summary": "The cited results were checked against [BW, arXiv:1209.4883v2](https://arxiv.org/pdf/1209.4883v2) and [FW, arXiv:1411.6913v3](https://arxiv.org/pdf/1411.6913v3). The sequential review found one false operator-regularity assertion in Section 8. The proof therefore fails the strict acceptance rule; this finding concerns the proof and does not establish that the theorem is false.",
+    "critical_errors": [
+      {
+        "location": "Section 8, paragraph beginning 'For each fixed domain order'",
+        "issue": "The assertion that duality and elliptic induction supply localized resolvent bounds for 'any prescribed finite pair of indices' is false. The full resolvent retains its diagonal singularity and cannot gain arbitrarily many domain orders. For example, choose an interior central point z where the cutoffs equal one. Then delta_z belongs to D_{-2,c}, but R(K)delta_z has the local singularity -(2pi)^{-1} log|x-z|. Its gradient is not locally square integrable, so its localization is not in D_1. Thus the asserted pair D_{-2,c} to D_{1,loc} is impossible for every K; a polynomial factor in K cannot fix this. Dualizing same-order bounds and applying elliptic regularity does not remove this obstruction. Sections 8–9 invoke the unrestricted claim in their late-remainder estimates, although smoothing by E can potentially supply the additional regularity actually needed."
+      }
+    ],
+    "gaps": []
+  },
+  "verdict": "wrong",
+  "repair_hints": "Replace the unrestricted domain-index assertion with explicit admissible localized resolvent estimates, such as D_{s,c} to D_{s+2,loc} with polynomial dependence on K for each required fixed s. Then specify the domain indices in R E, R P'_j R E, and R E'_j: use the previously established arbitrary finite smoothing of E and E'_j, and account for the two-order loss of P'_j. Apply the delta-function and Sobolev-embedding argument to these smoothing compositions. The already justified same-order resolvent bounds may suffice with a sufficiently large regularity reserve."
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T232845Z_62dc52b272be/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T232845Z_62dc52b272be/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..3454bd9c5e4787a97907698e51b93f451cf2d36e
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T232845Z_62dc52b272be/verification.json
@@ -0,0 +1,14 @@
+{
+  "verification_report": {
+    "summary": "The cited results were checked against [BW, arXiv:1209.4883v2](https://arxiv.org/pdf/1209.4883v2) and [FW, arXiv:1411.6913v3](https://arxiv.org/pdf/1411.6913v3). The sequential review found one false operator-regularity assertion in Section 8. The proof therefore fails the strict acceptance rule; this finding concerns the proof and does not establish that the theorem is false.",
+    "critical_errors": [
+      {
+        "location": "Section 8, paragraph beginning 'For each fixed domain order'",
+        "issue": "The assertion that duality and elliptic induction supply localized resolvent bounds for 'any prescribed finite pair of indices' is false. The full resolvent retains its diagonal singularity and cannot gain arbitrarily many domain orders. For example, choose an interior central point z where the cutoffs equal one. Then delta_z belongs to D_{-2,c}, but R(K)delta_z has the local singularity -(2pi)^{-1} log|x-z|. Its gradient is not locally square integrable, so its localization is not in D_1. Thus the asserted pair D_{-2,c} to D_{1,loc} is impossible for every K; a polynomial factor in K cannot fix this. Dualizing same-order bounds and applying elliptic regularity does not remove this obstruction. Sections 8–9 invoke the unrestricted claim in their late-remainder estimates, although smoothing by E can potentially supply the additional regularity actually needed."
+      }
+    ],
+    "gaps": []
+  },
+  "verdict": "wrong",
+  "repair_hints": "Replace the unrestricted domain-index assertion with explicit admissible localized resolvent estimates, such as D_{s,c} to D_{s+2,loc} with polynomial dependence on K for each required fixed s. Then specify the domain indices in R E, R P'_j R E, and R E'_j: use the previously established arbitrary finite smoothing of E and E'_j, and account for the two-order loss of P'_j. Apply the delta-function and Sobolev-embedding argument to these smoothing compositions. The already justified same-order resolvent bounds may suffice with a sufficiently large regularity reserve."
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T232845Z_62dc52b272be/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The cited results were checked against [BW, arXiv:1209.4883v2](https://arxiv.org/pdf/1209.4883v2) and [FW, arXiv:1411.6913v3](https://arxiv.org/pdf/1411.6913v3). The sequential review found one false operator-regularity assertion in Section 8. The proof therefore fails the strict acceptance rule; this finding concerns the proof and does not establish that the theorem is false.",
    "critical_errors": [
      {
        "location": "Section 8, paragraph beginning 'For each fixed domain order'",
        "issue": "The assertion that duality and elliptic induction supply localized resolvent bounds for 'any prescribed finite pair of indices' is false. The full resolvent retains its diagonal singularity and cannot gain arbitrarily many domain orders. For example, choose an interior central point z where the cutoffs equal one. Then delta_z belongs to D_{-2,c}, but R(K)delta_z has the local singularity -(2pi)^{-1} log|x-z|. Its gradient is not locally square integrable, so its localization is not in D_1. Thus the asserted pair D_{-2,c} to D_{1,loc} is impossible for every K; a polynomial factor in K cannot fix this. Dualizing same-order bounds and applying elliptic regularity does not remove this obstruction. Sections 8–9 invoke the unrestricted claim in their late-remainder estimates, although smoothing by E can potentially supply the additional regularity actually needed."
      }
    ],
    "gaps": []
  },
  "verdict": "wrong",
  "repair_hints": "Replace the unrestricted domain-index assertion with explicit admissible localized resolvent estimates, such as D_{s,c} to D_{s+2,loc} with polynomial dependence on K for each required fixed s. Then specify the domain indices in R E, R P'_j R E, and R E'_j: use the previously established arbitrary finite smoothing of E and E'_j, and account for the two-order loss of P'_j. Apply the delta-function and Sobolev-embedding argument to these smoothing compositions. The already justified same-order resolvent bounds may suffice with a sufficiently large regularity reserve."
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T232845Z_62dc52b272be/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T232845Z_62dc52b272be/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..3454bd9c5e4787a97907698e51b93f451cf2d36e
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T232845Z_62dc52b272be/verification.json
@@ -0,0 +1,14 @@
+{
+  "verification_report": {
+    "summary": "The cited results were checked against [BW, arXiv:1209.4883v2](https://arxiv.org/pdf/1209.4883v2) and [FW, arXiv:1411.6913v3](https://arxiv.org/pdf/1411.6913v3). The sequential review found one false operator-regularity assertion in Section 8. The proof therefore fails the strict acceptance rule; this finding concerns the proof and does not establish that the theorem is false.",
+    "critical_errors": [
+      {
+        "location": "Section 8, paragraph beginning 'For each fixed domain order'",
+        "issue": "The assertion that duality and elliptic induction supply localized resolvent bounds for 'any prescribed finite pair of indices' is false. The full resolvent retains its diagonal singularity and cannot gain arbitrarily many domain orders. For example, choose an interior central point z where the cutoffs equal one. Then delta_z belongs to D_{-2,c}, but R(K)delta_z has the local singularity -(2pi)^{-1} log|x-z|. Its gradient is not locally square integrable, so its localization is not in D_1. Thus the asserted pair D_{-2,c} to D_{1,loc} is impossible for every K; a polynomial factor in K cannot fix this. Dualizing same-order bounds and applying elliptic regularity does not remove this obstruction. Sections 8–9 invoke the unrestricted claim in their late-remainder estimates, although smoothing by E can potentially supply the additional regularity actually needed."
+      }
+    ],
+    "gaps": []
+  },
+  "verdict": "wrong",
+  "repair_hints": "Replace the unrestricted domain-index assertion with explicit admissible localized resolvent estimates, such as D_{s,c} to D_{s+2,loc} with polynomial dependence on K for each required fixed s. Then specify the domain indices in R E, R P'_j R E, and R E'_j: use the previously established arbitrary finite smoothing of E and E'_j, and account for the two-order loss of P'_j. Apply the delta-function and Sobolev-embedding argument to these smoothing compositions. The already justified same-order resolvent bounds may suffice with a sufficiently large regularity reserve."
+}

codex
{
  "verification_report": {
    "summary": "The cited results were checked against [BW, arXiv:1209.4883v2](https://arxiv.org/pdf/1209.4883v2) and [FW, arXiv:1411.6913v3](https://arxiv.org/pdf/1411.6913v3). The sequential review found one false operator-regularity assertion in Section 8. The proof therefore fails the strict acceptance rule; this finding concerns the proof and does not establish that the theorem is false.",
    "critical_errors": [
      {
        "location": "Section 8, paragraph beginning 'For each fixed domain order'",
        "issue": "The assertion that duality and elliptic induction supply localized resolvent bounds for 'any prescribed finite pair of indices' is false. The full resolvent retains its diagonal singularity and cannot gain arbitrarily many domain orders. For example, choose an interior central point z where the cutoffs equal one. Then delta_z belongs to D_{-2,c}, but R(K)delta_z has the local singularity -(2pi)^{-1} log|x-z|. Its gradient is not locally square integrable, so its localization is not in D_1. Thus the asserted pair D_{-2,c} to D_{1,loc} is impossible for every K; a polynomial factor in K cannot fix this. Dualizing same-order bounds and applying elliptic regularity does not remove this obstruction. Sections 8–9 invoke the unrestricted claim in their late-remainder estimates, although smoothing by E can potentially supply the additional regularity actually needed."
      }
    ],
    "gaps": []
  },
  "verdict": "wrong",
  "repair_hints": "Replace the unrestricted domain-index assertion with explicit admissible localized resolvent estimates, such as D_{s,c} to D_{s+2,loc} with polynomial dependence on K for each required fixed s. Then specify the domain indices in R E, R P'_j R E, and R E'_j: use the previously established arbitrary finite smoothing of E and E'_j, and account for the two-order loss of P'_j. Apply the delta-function and Sobolev-embedding argument to these smoothing compositions. The already justified same-order resolvent bounds may suffice with a sufficiently large regularity reserve."
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T232845Z_62dc52b272be/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T232845Z_62dc52b272be/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..3454bd9c5e4787a97907698e51b93f451cf2d36e
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T232845Z_62dc52b272be/verification.json
@@ -0,0 +1,14 @@
+{
+  "verification_report": {
+    "summary": "The cited results were checked against [BW, arXiv:1209.4883v2](https://arxiv.org/pdf/1209.4883v2) and [FW, arXiv:1411.6913v3](https://arxiv.org/pdf/1411.6913v3). The sequential review found one false operator-regularity assertion in Section 8. The proof therefore fails the strict acceptance rule; this finding concerns the proof and does not establish that the theorem is false.",
+    "critical_errors": [
+      {
+        "location": "Section 8, paragraph beginning 'For each fixed domain order'",
+        "issue": "The assertion that duality and elliptic induction supply localized resolvent bounds for 'any prescribed finite pair of indices' is false. The full resolvent retains its diagonal singularity and cannot gain arbitrarily many domain orders. For example, choose an interior central point z where the cutoffs equal one. Then delta_z belongs to D_{-2,c}, but R(K)delta_z has the local singularity -(2pi)^{-1} log|x-z|. Its gradient is not locally square integrable, so its localization is not in D_1. Thus the asserted pair D_{-2,c} to D_{1,loc} is impossible for every K; a polynomial factor in K cannot fix this. Dualizing same-order bounds and applying elliptic regularity does not remove this obstruction. Sections 8–9 invoke the unrestricted claim in their late-remainder estimates, although smoothing by E can potentially supply the additional regularity actually needed."
+      }
+    ],
+    "gaps": []
+  },
+  "verdict": "wrong",
+  "repair_hints": "Replace the unrestricted domain-index assertion with explicit admissible localized resolvent estimates, such as D_{s,c} to D_{s+2,loc} with polynomial dependence on K for each required fixed s. Then specify the domain indices in R E, R P'_j R E, and R E'_j: use the previously established arbitrary finite smoothing of E and E'_j, and account for the two-order loss of P'_j. Apply the delta-function and Sobolev-embedding argument to these smoothing compositions. The already justified same-order resolvent bounds may suffice with a sufficiently large regularity reserve."
+}

tokens used
126,701
{
  "verification_report": {
    "summary": "The cited results were checked against [BW, arXiv:1209.4883v2](https://arxiv.org/pdf/1209.4883v2) and [FW, arXiv:1411.6913v3](https://arxiv.org/pdf/1411.6913v3). The sequential review found one false operator-regularity assertion in Section 8. The proof therefore fails the strict acceptance rule; this finding concerns the proof and does not establish that the theorem is false.",
    "critical_errors": [
      {
        "location": "Section 8, paragraph beginning 'For each fixed domain order'",
        "issue": "The assertion that duality and elliptic induction supply localized resolvent bounds for 'any prescribed finite pair of indices' is false. The full resolvent retains its diagonal singularity and cannot gain arbitrarily many domain orders. For example, choose an interior central point z where the cutoffs equal one. Then delta_z belongs to D_{-2,c}, but R(K)delta_z has the local singularity -(2pi)^{-1} log|x-z|. Its gradient is not locally square integrable, so its localization is not in D_1. Thus the asserted pair D_{-2,c} to D_{1,loc} is impossible for every K; a polynomial factor in K cannot fix this. Dualizing same-order bounds and applying elliptic regularity does not remove this obstruction. Sections 8–9 invoke the unrestricted claim in their late-remainder estimates, although smoothing by E can potentially supply the additional regularity actually needed."
      }
    ],
    "gaps": []
  },
  "verdict": "wrong",
  "repair_hints": "Replace the unrestricted domain-index assertion with explicit admissible localized resolvent estimates, such as D_{s,c} to D_{s+2,loc} with polynomial dependence on K for each required fixed s. Then specify the domain indices in R E, R P'_j R E, and R E'_j: use the previously established arbitrary finite smoothing of E and E'_j, and account for the two-order loss of P'_j. Apply the delta-function and Sobolev-embedding argument to these smoothing compositions. The already justified same-order resolvent bounds may suffice with a sufficiently large regularity reserve."
}
