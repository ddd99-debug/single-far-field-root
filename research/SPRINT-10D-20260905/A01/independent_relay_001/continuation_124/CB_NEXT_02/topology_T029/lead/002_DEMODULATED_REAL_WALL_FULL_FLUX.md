# M002: natural demodulated real wall and its exact physical phase flux

This is an actual-source interface calculation, not a new theorem or wall-existence assertion. Fix the actual U_A for original p. Set Z=p^{-1}U_A=u+i v in true fluid. Then
Delta Z+2ik d.grad Z=0,
Delta u-2k d.grad v=0, Delta v+2k d.grad u=0.
The two components are coupled. Multiplying by p^{-1} is a test/change of variables, not a new incident. Since s_A is outgoing and O(1/r), Z=1+O(1/r) uniformly at real infinity. Thus any u=0 component is bounded in the far zone, but no closed enclosing regular component is thereby constructed.

Suppose a closed surface Sigma in true fluid encloses A and u=0 on it. Write v=P there, g=pP, and nu its outward material orientation. Then U_A|Sigma=i pP. The actual current is
j=Im(conj(U_A)grad U_A)=k d |Z|^2+Im(conj(Z)grad Z).
Consequently j.nu=k(d.nu)P^2-P partial_nu u on Sigma. Because j is divergence-free and vanishes on every own A wall,
int_Sigma P partial_nu u dS = k int_Sigma(d.nu)P^2 dS.       (2.1)
This replaces the constant-phase Green compatibility when eta=p^{-1}; deleting the quadratic plane term would be wrong.

Let Lambda_Sigma be the complete outgoing exterior DtN, and q_Sigma^p=partial_nu p-Lambda_Sigma(p|Sigma), the outer material's OWN actual response normal. Exterior uniqueness gives
partial_nu U_A=q_Sigma^p+i Lambda_Sigma(pP).
Since partial_nu(p^{-1}U_A)=p^{-1}partial_nu U_A-ik(d.nu)Z,
partial_nu u=Re(conj(p)q_Sigma^p)-Im(conj(p)Lambda_Sigma(pP))+k(d.nu)P.
Substitution into(2.1) yields
int_Sigma P Re(conj(p)q_Sigma^p)dS
 = Im int_Sigma conjugate(pP)Lambda_Sigma(pP)dS
 = k ||G_Sigma(pP)||^2_(L2(S2)).                           (2.2)
Here s=exp(ikr)f/r is the farfield convention. All real surface measures, outgoing imaginary part and angular modes are kept. This is the exact optical energy paraboloid on the actual remaining phase, not a real-shape inverse or sufficient source compatibility.

Testing whether Re(conj(p)partial_nu U_A)>0 or whether P is small without accounting for these actual terms is unsupported. A complete u=0 enclosing wall could still have P changing sign; (2.2) is one scalar condition and cannot eliminate its whole function. An arbitrary real P satisfying(2.2) need not be the trace of the actual U_A; the inner full Cauchy relation remains. The task's graph direction nu0 also differs from nu on the deformed surface, so normal transversality cannot be substituted for the chart condition without the actual metric.

Useful design question retained: can an actual nontranslation material force a compact demodulated u=0 component with paid collar and signs, and what additional whole-phase structure does that SAME field provide? Nothing in this interface answers that. It may guide A's selected object, but is OLD/standard physical flux, no main result.
