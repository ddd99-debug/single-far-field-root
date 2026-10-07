# Source normalization, radiation and exact physical implication

This appendix supplies derivations used to identify the sign-tested field with the specified original response. It introduces no adjustable load, mode or phase. Throughout the physical frequency is k>0; dimensionless radial variables are t=k|x| and K=40.

## The full positive Hankel modulus identity

The finite formula h_l(t)=(-i)^(l+1)e^(it)t^(-1) sum_(m=0)^l (l+m)!/[2^m m!(l-m)!] (i/t)^m follows by induction from h_0=-i e^(it)/t, h_1=-(1+i/t)e^(it)/t and the spherical order recurrence. Its squared modulus is a finite even polynomial in1/t times t^-2: terms with odd total power cancel against their conjugates. Write

    H(t)=j_l(t)^2+y_l(t)^2=sum_(m=0)^l s_m t^(-2m-2), s_0=1.

For any two real solutions of f''+p f'+q f=0, direct differentiation of their squared sum gives

    H'''+3p H''+(p'+4q+2p^2)H'+(2q'+4pq)H=0.

Here p=2/t and q=1-l(l+1)/t^2. Matching the coefficient of t^(-2m-5) yields

    s_(m+1)=[(2m+1)(l-m)(l+m+1)/(2(m+1))] s_m.

Induction from s_0=1 gives

    s_m=(2m)!(l+m)!/[2^(2m)(m!)^2(l-m)!].

All coefficients are nonnegative and s_l=[(2l-1)!!]^2, proving the denominator bound used in every angular tail estimate. This derives the cited DLMF10.49.17--18 identity in the exact real-positive convention, rather than appealing to an asymptotic inverse estimate.

## Coefficient-one plane and the full source

Rodrigues' formula for P_l and l integrations by parts give its Legendre coefficient in exp(it mu):

    (2l+1)/2 integral_(-1)^1 exp(it mu) P_l(mu) dmu
      =(2l+1)(it)^l/[2^(l+1)l!] integral_(-1)^1 exp(it mu)(1-mu^2)^l dmu
      =(2l+1)i^l j_l(t).

For the second equality, expand the exponential and integrate each even monomial; the elementary beta integral (obtainable by integration by parts) yields exactly the j_l power series printed in the proof. The factorial bound proves uniform convergence of the resulting Legendre series for bounded t and |mu|<=1. Thus the incident term is the one plane p=exp(ik d.x) with coefficient one, not a finite angular approximation.

At t=40, every complete radial bracket j_l(t)-j_l(40)h_l(t)/h_l(40) vanishes. The full field therefore has zero trace on the original sphere, with all derivatives justified by compact annular convergence. Its scattered part is

    u^s=-sum_l (2l+1)i^l [j_l(40)/h_l(40)] h_l(t) P_l(mu).

It is outgoing. To check this without a nonuniform large-radius limit, fix t0>0 and write h_l(t)=e^(it)t^-1 times its finite polynomial in1/t. For t>=t0, the absolute polynomial and any fixed number of its derivatives are bounded by their positive coefficient sums evaluated at t0, times polynomial factors in l. Multiplication by |j_l(40)/h_l(40)| leaves a summable factorial majorant from the proof. Dominated convergence yields the usual e^(it)/t far-field expansion uniformly in direction and t(partial_t-i)u^s ->0. The incident field itself is not outgoing, and no outgoing positivity argument is applied to the total field.

The radial ODE and angular Legendre equation give (Delta+k^2)U=0 on punctured space. Standard real-analytic regularity for the constant-coefficient Helmholtz equation, or the locally convergent differentiated series, gives its analytic continuation there. On the exterior of B_(40/k), the zero trace, coefficient-one incidence and outgoing condition identify U as the actual sound-soft sphere response by exterior Dirichlet uniqueness.

## Exactly what a complete inner wall would mean

Let E be a smooth bounded material containing0, compactly contained in the original ball, with connected exterior. If the complete continuation vanishes on all of boundary(E), its restriction to the exterior of E solves the homogeneous Helmholtz equation, has that entire zero material wall, has the same coefficient-one p and the same outgoing scattered remainder. Exterior sound-soft uniqueness identifies it with the actual U_E. No trace or wall is omitted; no free Green load is introduced.

Conversely, if E and the original sphere have equal complex far-field patterns for this same p and k, Rellich's lemma makes their scattered fields equal outside the original ball. Both U_E and the separately defined continuation U solve Helmholtz in the connected exterior of E, which avoids0, so analytic unique continuation gives U_E=U throughout that exterior. Smooth boundary regularity then gives U=0 on boundary(E). These are the ordinary exact uniqueness statements: a radiating Helmholtz solution with zero far field vanishes in the connected exterior, and a solution vanishing on an open set vanishes on its connected domain. They do not supply stability from a small residual.

The equatorial sign proof excludes that entire zero wall. The same conclusion applies to the task's smooth embedded ball interior, whose exterior is connected. Its topology is an assumption on the candidate, not inferred from the sphere's symmetry. The geometric ray contradiction actually needs only a bounded open E containing0 and strictly inside the ball with zero U on its entire boundary. Hence a putative nonspherical or nonstarshaped wall cannot evade the obstruction.

This is a source-specific exclusion, not a general uniqueness theorem for CB or SC. The pole-order argument, old exposed-wall C033 theorem, old C096 contact theorem, C095 realization/inverse/degree, a simple shell spectrum, and any uniform inverse are not used in this carrying mechanism.
