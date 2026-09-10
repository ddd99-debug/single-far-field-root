# Independent sequential audit of S25_PROOF.md

Run: `20260910T203748Z_2c3a9f90eb0a`.
RH_MODE: `AUDIT_RH`.
Allowed history: the current submitted packet and fresh primary references only. No historical author or reviewer verdict is a premise.
This helper checks the complete S25 physical far-field corollary conditionally on Statement T with exactly its stated hypotheses. The original six-section author proof was read first from the supplied user text; its acceptance is the parent verifier's responsibility. The complete S25 text was then checked in its written order. This file makes no byte-binding, prior-execution, or independent external-retrieval claim; the parent handles those tasks and the final verification JSON.

## Statement and hypothesis extraction

The corollary fixes real k>0, a real unit direction d, and a nonempty bounded open D with smooth boundary and connected open complement Omega=R^3\closure(D). Its field is the classical outgoing Helmholtz scattered field for the coefficient-one plane wave, continuous up to the sound-soft boundary. Smooth boundary is used in its usual domain sense: locally D is on one side of a smooth graph, and the other open side belongs to Omega. Neither D nor its boundary is assumed connected.

The assertion is that for every fixed origin o, the exact far-field function F_o has infinitely many nonzero spherical harmonic degrees. It is conditional on an existing classical scattering solution. No boundary existence theorem beyond that premise is needed, and the explicit continuity premise supplies the only boundary estimate used.

## Exact statement: change of expansion origin

For x=o+r omega, put rho=|x| and theta=x/rho. Then rho/r tends to 1, rho-r tends to omega.o, and theta tends to omega. The global expansion therefore gives

    lim r exp(-ikr) u_s(o+r omega)
      = exp(ik omega.o) F_0(omega).

Continuity of the classical far field suffices for this coefficient identity; its usual smoothness also preserves the displayed uniform remainder. Thus the sign in F_o=exp(ik omega.o)F_0 is positive. No incident wave is changed in this operation.

Finding: checked; no error or gap.

## Section 1: matching a finite far field

For each fixed nonnegative integer l, the j=0 term of the exact Hankel formula is i^(-l-1)exp(ikr)/(kr), and all j>=1 terms are O(r^(-2)). Multiplication by a_lm=k i^(l+1)f_lm gives far-field coefficient f_lm exactly. The finite sum makes angular uniformity immediate. The spherical harmonic eigenvalue equation and spherical radial equation show each summand solves Helmholtz away from o. The finite exact formula also verifies the outgoing Sommerfeld condition by differentiation: (partial_r-ik) of each outgoing term is O(r^(-2)).

Choose R so large that closure(D) is strictly within the sphere centered at o. For w=u_s-v on r>R, define

    b_lm(r)=integral_(S^2) w(o+r omega) conjugate(Y_lm(omega)) dS.

Interior smoothness permits differentiation under this integral on every compact radial interval. Integration by parts on the boundaryless sphere, with Delta_S Y_lm=-l(l+1)Y_lm, yields

    b_lm''+(2/r)b_lm'+(k^2-l(l+1)/r^2)b_lm=0.

For r>R its general solution is alpha_lm h_l^(1)(kr)+beta_lm h_l^(2)(kr). The outgoing condition gives r(b_lm'-ik b_lm)=o(1). The h^(1) contribution satisfies this condition, whereas the h^(2) contribution has a nonzero constant-modulus leading multiple of exp(-ikr) unless beta_lm=0. The projected far-field coefficient is consequently alpha_lm i^(-l-1)/k. Projection of the uniform zero far field gives zero for that coefficient, hence alpha_lm=0.

There is also a direct check that avoids any dependence on an unexpanded translation-invariance statement for the radiation condition. The submitted zero far-field remainder already gives w=O(r^(-2)) uniformly and hence b_lm=O(r^(-2)). The general radial solution implies

    r exp(-ikr)b_lm(r)=A+B exp(-2ikr)+O(1/r).

Along r_n=pi n/k and r_n+pi/(2k), this forces A+B=0 and A-B=0, so both coefficients vanish. Thus the desired zero-far-field implication is valid even from the provided uniform field remainder and radial ODE alone.

Completeness of the orthonormal spherical harmonics now makes w zero in L2 on each sphere. Since w is continuous, it is zero pointwise on that sphere. This holds for every r>R, establishing equality on an open outer region. No infinite radial series is evaluated at the boundary.

Finding: checked; no error or gap. The displayed calculations expand the stated projection argument; they do not replace a false implication.

## Section 1: connected punctured exterior and continuation

If o is outside Omega, deletion changes nothing. Otherwise choose a small closed ball around o contained in Omega. Any two points of Omega\{o} can be joined by a polygonal path in the connected open set Omega. If the path passes through o, choose the ball smaller than both endpoint distances and replace the portion between its first entry and last exit by a path on its boundary sphere. That sphere is path connected and lies in Omega\{o}. The resulting path avoids o, proving the required connectedness.

The difference solves (Delta+k^2)w=0 on this connected open set and vanishes on an open outer region. Constant-coefficient Helmholtz solutions are real analytic there, so the identity principle gives w=0 throughout it. One elementary instantiation of analyticity is to observe that W(x,t)=exp(kt)w(x) is harmonic in one higher real dimension; harmonic real analyticity gives the claimed local analyticity. Complex-valued solutions are handled by real and imaginary parts. This invokes no continuation through D or through a singularity at o.

For all-zero multipole coefficients, C1 says u_s=0 on Omega\{o}; continuity at o, if it lies in Omega, gives u_s=0 on all Omega. The smooth bounded nonempty domain has nonempty boundary, each point approached from its exterior graph side. Boundary continuity and u=0 would then force the nonzero plane wave to vanish there. Thus the proof may choose an actual highest nonzero degree L.

Finding: checked; no error or gap.

## Section 2: leading singularity

The j=l term of the exact formula has phase i^(l-l-1)=-i and coefficient

    (2l)!/(2^l l!)=(2l-1)!!.

As exp(ikr) tends to 1, it follows that

    lim_(r->0+) r^(l+1) h_l^(1)(kr)
       =-i(2l-1)!!/k^(l+1).

Every j<l term vanishes after this scaling. After scaling the full finite sum by r^(L+1), all l<L degrees vanish, leaving exactly C2. For L=0 the formula reduces to -i/k with (-1)!!=1. Arbitrary complex coefficients cause no change.

If o lies in Omega, choose a smaller ball with compact closure in Omega; u_s is bounded there. C1 therefore makes the scaled field tend to zero in every direction.

If o lies on the boundary, translate o to zero and take normal coordinates in which the exterior is above x3=g(x'), with g(0)=0 and Dg(0)=0. For sufficiently small |x'|, differentiability gives |g(x')|<=|x'|/2. For omega3>3/4, therefore,

    g(r omega')<=r/2<r omega3.

Choose the radius small enough to stay within the graph neighborhood. This supplies a single nonempty open cap and a single positive radius valid for all its directions. Continuity at o bounds u_s on the local exterior neighborhood. C1 again makes C2 vanish on the cap.

The top-degree harmonic is the restriction of a homogeneous harmonic polynomial H_L, possibly complex. If it vanishes on the cap, homogeneity makes it vanish on the corresponding open cone in R3. Both real and imaginary parts are polynomials vanishing on an open set, hence zero polynomials. The degree-L basis is linearly independent, so all top coefficients vanish, contradicting maximality. There is no cancellation with lower degrees at this scaling.

Finding: checked; no error or gap. Both an exterior center and a boundary center are excluded, including L=0.

## Section 3: interior center and every boundary point

The three cases Omega, boundary(D), and D exhaust R3, so only o in D remains. Since D is open, o has positive distance from its boundary. The full M=boundary(D) is nonempty, closed and bounded, hence compact; it is a smooth embedded two-manifold without boundary and is disjoint from o.

Every p in M is approached by points of Omega from the local exterior side. C1 together with continuity of u_s and the finite multipole field at p gives equality of their traces at that point. The argument applies separately to every p, including every boundary component. Thus exp(ik d.x)+v(x) vanishes on all M.

Set x=o+y and divide by the nonzero scalar exp(ik d.o). The incident term becomes exp(ik d.y), and each multipole coefficient is multiplied by exp(-ik d.o). The translated surface remains compact, smooth, embedded and disjoint from zero. The fixed k and d are unchanged. These are precisely the hypotheses of T, so T supplies the contradiction.

Finding: checked conditionally on T; no additional error or gap.

## Scope and standard dependencies

Boundedness is used to obtain an outer sphere and compact boundary; nonemptiness excludes the empty-scatterer exception; connectedness of Omega is used only for global exterior continuation; smoothness provides the one-sided graph and the smooth surface needed by T; boundary continuity gives local boundedness and equality of traces. Finiteness gives both the matching finite formula and an actual highest degree. k>0 fixes the nonzero outgoing normalization and oscillation. The plane-wave boundary contradiction and application of T retain the exact incident wave.

The equivalent conclusion about infinitely many degrees follows because each degree space is finite dimensional and the spherical harmonics are complete. The result concerns exact far-field equality at each origin. It provides no estimate on truncation errors, no claim for arbitrary infinite multipole fields, and no inverse obstacle uniqueness conclusion.

The parent is checking the cited DLMF identities and standard forward-PDE dependencies with the required retrieval order. This helper used no author's past agreement as evidence, performed no numerical experiment, and made no formalization claim.

## Audit outcome for parent synthesis

Critical errors: none.
Gaps: none.
First unsupported implication within S25, conditional on T and the stated classical solution properties: none found.

This is a component audit, not the run's final verification verdict. The only external mathematical dependency on the other submitted proof is the final invocation of T, which the parent must verify independently.
