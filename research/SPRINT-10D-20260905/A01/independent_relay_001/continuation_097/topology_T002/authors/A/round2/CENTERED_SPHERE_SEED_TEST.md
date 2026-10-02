# Focused bypass test: the actual centered-sphere response

Same AUTHOR A; branch C097-A-round2-nonseparable. This supplements, rather than overwrites, the first round2 draft preserved under evidence/draft01_before_centered_sphere/. It answers the additional user request. It is not a claim of uniqueness of a sphere among all obstacles.

## Exact question and fixed source

Fix the original k>0 and unit d, p(x)=exp(ik d.x). Take the actual outer body D_R=B_R(0), for example R=40/k, and K=kR. Let U_R=p+s_R be its physical sound-soft solution. Its complete continuation to punctured space is

    U_R(r,eta)=sum_(l>=0)(2l+1)i^l
       [j_l(kr)-j_l(K)h_l^(1)(kr)/h_l^(1)(K)]P_l(eta).       (C1)

The finite polynomial bounds and denominator identity in PROOF Sections3 and7 prove convergence, with every derivative, on compact subsets of r>0. Every mode is included. The incident coefficient and its phase are fixed. In the example R=40/k, the inner P2/P4 materials of the box are strictly inside this sphere, with separation at least(40-13.05)/k.

The seed question is whether there exists a smooth bounded regular material E with 0 in E, closure(E) compactly inside B_R, connected own exterior and a smooth closed zero wall Gamma=boundary(E) for THIS continued complex U_R. No spherical or radial assumption is imposed on Gamma in this question. Such a wall, if found with all its components zero, would give an actual matching obstacle: U_R on the exterior of E has the original p and the same outgoing s_R, and exterior Dirichlet uniqueness identifies it with U_E. Conversely matching implies this zero wall. This is a genuine potential starting construction, with a physical outer solve and no free source.

## 1. The continuation arrow is really bypassed

In the normalized Y_l0 convention the scattered coefficient is

    B_l=-sqrt(4pi(2l+1))i^l j_l(K)/h_l^(1)(K).

The bounds already proved give

    (2l-1)!! |B_l|
       <=sqrt(4pi(2l+1)) K^(2l+1)/(2l+1)!!
                           exp[K^2/(2(2l+3))].             (C2)

Its l-th root tends to zero. Thus R_c=0, with no assumption that the point at the center is regular. In fact the center is nonremovable: a removable center would make s_R an entire outgoing solution, hence zero by the flux/Rellich argument, contrary to U_R=0 on r=R with |p|=1. This is the exact physical centered-sphere bypass of the earlier first arrow. It does not by itself provide an inner zero wall.

## 2. No finite maximum singular order is available

For every sufficiently large l, j_l(K)>0. To see this without asymptotic sign assumptions, use its exact alternating series. The ratio of successive absolute terms is

    K^2/[2(m+1)(2l+2m+3)].

Once K^2/[2(2l+3)]<1, these terms decrease. Hence

    j_l(K)>=K^l/(2l+1)!! [1-K^2/(2(2l+3))]>0.             (C3)

Also h_l^(1)(K) is nonzero. Thus B_l is nonzero at every sufficiently large order; for K=40, all l>=400 suffice.

Suppose that U_R had a finite-order point singularity in the concrete sense |U_R(r,omega)|<=C r^(-M) uniformly on small spheres, for some finite M. Its l-th spherical coefficient would have the same bound with a fixed l-dependent constant. But for each fixed l with B_l nonzero,

    lim_(r->0) r^(l+1)[A_l j_l(kr)+B_l h_l^(1)(kr)]
       =-i B_l (2l-1)!! k^(-l-1),

which is nonzero. Choosing l+1>M contradicts the bound. Therefore the continued physical field has no finite polynomial growth bound at its center. There is no largest singular multipole from which an elementary leading-order nodal-surface argument can be started. This statement does not assert absence of other methods for its zero set.

## 3. The whole-field flux/current test is identically compatible

Define the real radial standing-wave factor

    w_l(r)=j_l(kr)y_l(K)-j_l(K)y_l(kr).

Then exactly

    U_R=sum_l d_l w_l(r)P_l(eta),
    d_l=(2l+1)i^(l+1)/h_l^(1)(K).                         (C4)

All w_l and w_l' are real for r>0. Orthogonality and the convergent complete series imply

    Im integral_(|x|=r) conjugate(U_R) partial_r U_R dS
       =Im [4pi r^2 sum_l |d_l|^2 w_l(r)w_l'(r)/(2l+1)]
       =0,                       for every r>0.          (C5)

Thus the total current J=Im(conjugate(U_R) grad U_R), whose divergence is zero away from0, already has zero net flux on every enclosing surface on which the divergence theorem applies. A hypothetical zero wall also has J=0 pointwise, but its integrated zero-flux requirement gives no contradiction at all. Applying an outgoing-only positivity argument to U_R would be invalid: only s_R is outgoing. At a hypothetical zero wall s_R=-p, not zero, so the outgoing scattered flux also does not vanish by a Dirichlet argument.

Equation(C5) is a full physical calculation, not a finite-mode or numerical cancellation. It disproves the proposed route from positive outgoing flux to exclusion of every enclosing zero wall for this total field. It does not prove that the pointwise current vanishes identically or that a wall exists.

## 4. Any such wall is forced to be axisymmetric, but not spherical

Let Gamma be any smooth zero wall as above, and let Z(x)=d cross x be the infinitesimal rotation field. Axisymmetry of the actual U_R gives Z.grad U_R=0. Since U_R=0 on Gamma, tangential differentiation gives grad U_R=q nu there, with the actual complex q=partial_nu U_R. Consequently

    q (Z.nu)=0 on Gamma.                                (C6)

The set where q is nonzero is dense in Gamma. Otherwise a nonempty wall patch has U_R=q=0. Extending U_R by zero through that patch gives a distributional Helmholtz solution (both boundary terms vanish); interior elliptic regularity and unique continuation then force U_R to vanish in the connected punctured space. This contradicts its nonzero incident behavior at infinity. This reasoning does not require analytic Gamma.

Continuity in(C6) now gives Z.nu=0 on all of Gamma. The rotation field is tangent to the compact smooth surface, so its complete flow preserves Gamma. Hence every hypothetical smooth zero wall of the requested kind must be a surface of revolution. This is derived from the actual field and not assumed as a shortcut. A surface of revolution need not be a sphere or even a radial graph; neither stronger assertion follows.

## 5. What remains after these physical tests

For a centered sphere r=r0<R to be zero, every w_l(r0) would have to vanish. That cannot happen: for l(l+1)>K^2, the radial equation

    (r^2 w_l')'=[l(l+1)-k^2r^2]w_l

and its nonzero Wronskian derivative at r=R exclude a second zero in(0,R). For example, multiply by w_l and integrate between any two claimed zeros; the sum of integral r^2(w_l')^2 and integral[l(l+1)-k^2r^2]w_l^2 would be zero, which is impossible. The mode's incident coefficient never vanishes. This only rejects a SPHERICAL inner wall.

For a nonspherical surface of revolution generated by (r(t),eta(t)), the necessary equation is instead the genuinely coupled complete system

    Re sum_l d_l w_l(r(t))P_l(eta(t))=0,
    Im sum_l d_l w_l(r(t))P_l(eta(t))=0                  (C7)

at EVERY point of a smooth closed embedded generating surface enclosing0. Orthogonality on one constant-radius sphere cannot be applied to(C7). No result above supplies a fixed phase or a sign for this coupled sum. In particular (C3), (C5), and axisymmetry do not exclude all such surfaces. They also do not construct one.

The precise unresolved bypass step is therefore: decide whether the complete actual U_R in(C1), for the chosen finite R=40/k (or another explicitly proved choice), admits a smooth closed interior common zero surface of its real and imaginary parts enclosing0. It is this step, not inward continuation, that remains unsupported in the centered-sphere construction. No matched seed, nonlinear degree or real-control inverse is claimed.

This finite test neither proves nor disproves P2/P4 matching. In that family its own source-specific R_c condition remains open; even a solution of that condition would still face the zero-wall step illustrated here.

## Sources and reproduction

All special-function identities are the exact NIST DLMF formulas already downloaded and read in this round2 packet (10.49.6,10.49.17-18,10.53.1,10.60.7). The inequalities and arguments(C2)-(C7) are reconstructed here. The only general PDE facts used are local elliptic regularity, unique continuation for the constant-coefficient Helmholtz equation, and outgoing exterior uniqueness, with their hypotheses identified above and in DEPENDENCY_SCOPE.md.

The generic native query about finite-order isolated Helmholtz singularities returned arXiv1209.4869 Proposition2.2.1 (regular harmonic vanishing on surfaces), arXiv2005.04420 Lemma3.3 (corner decomposition), and arXiv2107.06324 Theorem1.1 (boundary vanishing order). None treats the needed punctured three-dimensional physical solution; no returned theorem was used. No private candidate was uploaded. No new numerical scattering search, selected finite modes, reviewer or verifier was used.

Reproduction requires only the displayed exact series, differentiation on compact punctured annuli, spherical orthogonality and the indicated Cauchy unique-continuation argument. The result is an honest open seed test, not an accepted uniqueness theorem.
