# An actual current-field correction at the exact second Bernstein endpoint

Fix the original k>0 and d in S2, the coefficient-one incident wave exp(ikx·d), and the outgoing normalization u^s=e^(ik|x|)f(hatx)/|x|+O(|x|^-2). Choose an orientation-preserving orthogonal R with Re3=d. Define the following objects first in y=kR^T x coordinates, where the incident field remains exactly exp(iy3). Physical obstacles are k^-1R times the normalized ones, and physical far fields are k^-1f(R^T hatx).

Let c±=±2e3 and B_j(mu)=binom(8,j)((1+mu)/2)^j((1−mu)/2)^(8−j), j=0,...,8. All following decimal strings denote the exact written rationals. Set

beta+=[−0.03787222063511271,0.8769244502230195,−0.2,−0.2,−0.2,−0.2,−0.2,−0.2,−0.2],

beta−=[−0.2,0.6123484839476737,−0.2,−0.2,−0.2,−0.2,−0.2,1.6397690588037537,1.8],

eta+=[−6159317/125000000,202073909/500000000,0,0,0,0,0,0,0],

eta−=[0,−6777881/1000000000,0,0,0,0,0,−356188033/500000000,0].

For 0≤t≤1 let D±(t) be the radial solids about c± with whole boundaries

y=c±+[6+sum_j(beta±,j+t eta±,j)B_j(omega3)]omega, omega in S2.

Let U±(t)=exp(iy3)+u±s(t) be the COMPLETE actual sound-soft outgoing solutions on their own exteriors, f±(t) their full complex far fields, Delta(t)=f+(t)−f−(t), and J(t)=||Delta(t)||²_L2(S2). The two direct problems are independent; all own-wall feedback is retained. No field is evaluated on an opposite wall lying inside a solid.

1. The complete real current shape derivative exists. For arbitrary smooth real normal velocities h± at t=0, its outgoing Eulerian fields have whole-wall data −h±partial_nu U±(0). For radial velocities eta, the normal velocities are eta(omega·nu), so the exact current source is −eta partial_r U±(0). The full real adjoint, with respect to surface measure and real pairing, has components ∓Re[q±q_Z±,psi]/(4pi), where q±=partial_nu U±(0) and Z±,psi is the current total response for the mathematical Herglotz test incidence integral conjugate(psi(theta))exp(−iy·theta)dtheta. This is an adjoint identity only; the original measured incidence is unchanged.

2. At this exact CURRENT beta geometry, let Aeta=Delta'(0) for the specified real radial eta. Then the full physical quantities in normalized coordinates satisfy

15.15<||Delta(0)||<15.16,

1.71<||Aeta||<1.72,

−6<J'(0)<−5.7,

15.05<||Delta(0)+Aeta||<15.07,

14.96<||Delta(1)||<14.97,

.15<||Delta(1)−Delta(0)−Aeta||<.17.

In particular ||Delta(1)||<(989/1000)||Delta(0)||, and this actual nonlinear endpoint has smaller norm than the current linear prediction.

3. Every coefficient beta±,j+t eta±,j lies in[−1/5,9/5] throughout0≤t≤1. Both obstacles are bounded one-sided real-analytic radial solids with connected exteriors, their common exterior is connected, they contain the closed B_(7/2) in their interiors, their union contains closed B5, and both closures lie inside B10. The fixed exclusive balls P±=closed B_(1/4)(±(15/2)e3) stay in their own interiors with clearance≥1/20 and outside the opposite closure with clearance≥29/20. Both boundaries have reach>3/20. Thus the pair remains distinct throughout the whole step. The additional maximum-material-speed integral is at most356188033/500000000=.712376066.

For completeness define the earlier coefficient vertex

beta1+=[0.1010388239708876,0.24435517818900607,0.02077310557637992,−0.2,−0.2,−0.2,−0.2,−0.2,−0.2],

beta1−=[−0.2,0.6602796505357917,−0.2,−0.2,−0.2,−0.2,−0.2,−0.2,1.8].

At the same centers and with the same radial Bernstein parametrization, the three coefficient line segments0→beta1→beta→beta+eta all preserve the stated geometry. Their cumulative maximum-material-speed integral is at most2256188033/500000000=4.512376066. This follows by adding the respective coefficient maximum-increment bounds9/5,2 and356188033/500000000; no separate family or unrelated path is concatenated.

All far-field norm and remainder bounds return to the original fixed k,d by dividing by k; the J' bound divides by k², and clearances, reach and material cost divide by k. Only scattered fields and derivative fields are outgoing. The numerical inequalities are supported by outward rational whole-wall Taylor/Cauchy bounds, exact all-angle integrals and full exterior PDE error estimates, not finite-mode equality or sampled residuals.

This is a standalone finite current-field correction. It asserts neither full-real surjectivity nor sufficient accumulated contraction to an exact same-data endpoint. It is not original-class uniqueness or an exact counterpair. The original alternative remains unresolved.
