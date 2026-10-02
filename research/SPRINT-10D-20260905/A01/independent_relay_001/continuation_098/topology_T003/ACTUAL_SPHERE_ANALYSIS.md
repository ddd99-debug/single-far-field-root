# Complete actual sphere response and selected mechanism

Fix k>0 and unit d, p(x)=exp(ik d.x), R=40/k. The material is the closed centered ball of radius R (equivalently its open interior with sound-soft boundary). Its actual exterior response is

    U_R(r,mu)=sum_(l>=0)(2l+1)i^l
       [j_l(kr)-j_l(40)h_l^(1)(kr)/h_l^(1)(40)]P_l(mu).

For r<R this formula denotes a separately established mathematical continuation to punctured space. It is never described as a physical field inside the original solid. The plane's coefficient remains one. There are no free multipole coefficients, extra incident phases, ports, artificial wall sources or finite physical truncations.

The full source convergence, outgoing condition and zero original sphere trace are reconstructed in the frozen proof. All angular orders remain. The center is nonremovable and has no highest finite singular order; axis essential-singularity and cancellation analyses are preserved in the author A packet. The selected proof does not require a center value or a termwise oscillatory asymptotic there.

## Selected complete-source claim

The exact frozen object is submission02_equator/STATEMENT.md and PROOF.md. Its claim is

    Re U_R(r,0)<0 for every 0<kr<40.

For t=kr, define w_l(t)=j_l(t)y_l(40)-j_l(40)y_l(t), c_(2n)=binom(2n,n)/4^n, and

    a_l=(2l+1)c_l y_l(40)/(j_l(40)^2+y_l(40)^2), l even.

Then Re U_R(t/k,0)=sum_even a_l w_l(t) exactly. The equatorial Legendre signs cancel the plane-wave factors for even orders. Exact finite inequalities y41(40)<y40(40)<0, followed by the order recurrence, make all y_l(40) negative for l>=40. Radial energy with l(l+1)>1600 makes w_l(t)>0 on the entire interval(0,40). Thus every omitted even term l>=42 is negative.

Consequently S(t)=sum_(l=0,2,...,40)a_l w_l(t) is a strict upper bound for the FULL field's real part. Proving S<0 is a finite inequality for an upper bound, not a claim that the physical field consists of41 modes.

The analytic center estimate proves t^41 S(t)<0 on(0,1/10] by reversing the exact finite Hankel polynomials and bounding the negative l40 term against all lower terms. The outer-wall ODE estimate proves the derivative of V=tS positive on[3999/100,40], while V(40)=0 exactly. The middle interval is covered by1221 outward-rounded rational enclosures of the entire cells. Every arithmetic decision is BigInt; all transcendental tails and all cell variations are bounded in the proof. The known original zero at t=40 is never counted as a new wall.

This is the complete selected source-specific theorem. Both independent nonauthors reconstructed the proof and explicitly bound the revised submission02 bytes. Exact service status is recorded separately in EVIDENCE_STATUS.json; this analysis does not import a verdict as a mathematical premise.

## Independent competition retained

| Work | Concrete result | Status and limit |
|---|---|---|
|A: both actual axes|Complete-tail outward numerical exclusions on5<=t<40; exact quotient collar; isolated point certificates at1 and1/2; actual radiation-difference formula|AUTHOR_RESEARCH, not carrying the selected theorem. The summed0<t<5 axis endpoint remains unresolved.|
|B plus lead: real equator|Negative infinite even tail, finite upper sum, analytic endpoints, exact full interval certificate|Selected frozen carrying proof; independently reconstructed source and physical matching included.|
|C: imaginary equator|Positive infinite even tail; finite lower sum through38; ratio-monotonic central argument and outer ODE bound;264 exact middle cells|AUTHOR_RESEARCH: separate complete author proof preserved, not covered by reviews/verifier of the real-part object.|
|Lead: summed axis form|Exact entire functions evaluated on i/(2t), correct signed derivatives and automatic outer pole condition|Preparation and failure diagnosis, not the terminal mechanism.|

The real equator proof was selected because it was already a complete auditable object; the imaginary proof is a distinct reinforcement at author level. Their agreement is not substituted for independent nonauthor review or the actual verifier.

## Physical implication and topology

A bounded open E containing0 and compactly inside B_R has an initial equatorial ray segment inside it and a first exit at a point0<r<R. The claimed strict sign there prevents U_R from vanishing on the whole boundary. This argument allows nonspherical, nonstarshaped boundaries and does not use a genus restriction.

For smooth E with connected exterior, a complete inner zero wall is exactly what would make the continuation the actual same-plane field of E: its own entire exterior avoids0, the source remains p and the remainder remains outgoing. Conversely equal complex far fields imply exterior equality and, by continuation, the full zero trace. Hence the sign tests physical matching for this source. It excludes the candidate before topology can rescue it. Both materials would have positive dimensions and strict separation, but no such inner wall is obtained.

General CB and SC remain UNRESOLVED. No reduction of arbitrary pairs to this sphere seed is asserted.

Final selected-object status: submission02 received both exact nonauthor bindings and the actual verifier01 correct return at 2026-10-02 13:30:15 UTC, critical_errors=[], gaps=[]. This acceptance covers the complete real-equator theorem and its stated corollaries only. All alternative author records remain AUTHOR_RESEARCH.
