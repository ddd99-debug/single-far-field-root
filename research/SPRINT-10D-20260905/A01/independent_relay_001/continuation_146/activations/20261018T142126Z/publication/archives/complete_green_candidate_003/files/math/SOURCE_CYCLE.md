# Actual analytic level-source test: a thin-collar linking obstruction

Working source calculation. Its frozen A-D scope received coordinator-owned review002 correct at 2026-10-18T15:16:35.910140Z; see review_002/ACCEPTANCE.json and ACTUAL_RESPONSE.json. Only the actual paid collar, noncriticality, finite transverse intersections and specified thin-collar closed-cycle obstruction are accepted. This is not impossibility of a larger source deformation, not a field singularity, and not T_QN. No verifier has been called by this author; later FULL_GREEN_PERIODS and ABEL_FOLD_TEST are outside that acceptance.

## 1. Actual objects and conclusion being tested

Keep the actual support endpoint already supplied by C145 review002:

\[
 A=(r,\alpha,\beta)\in\Gamma_D,\quad r\ge\alpha\ge\beta\ge0,\quad r>0,
 \quad t=(0,t_2,t_3),\quad |t|=1,
 \quad Y_*=A+B_*(e_1+it)\in Q,\quad B_*>0.
\]

D lies in v_1<=r. All fields, roots, traces and the full sharp are the original ones. Set delta_D=-max_{closure D} P>0. We will choose an ACTUAL epsilon in (0,delta_D) and the analytic level

\[
 \Gamma_\epsilon=\{v\in\mathbb R^3:P(v)=-\epsilon\},\qquad
 M_\epsilon=\{v\in\mathbb C^3:P(v)=-\epsilon\}.
\]

There exists a positive explicitly controlled collar radius rho for which the following all hold:

1. The complete actual fields and both Green traces are holomorphic in the collar C_rho={v in M_epsilon:dist(v,Gamma_epsilon)<rho}; its closure stays in a genuinely paid source neighborhood, and chi(v)=grad P(v) dot grad P(v) is bounded away from zero there.
2. For EVERY Y in Q, q(Y,v)=(Y-v)^2 has no source critical zero in that collar.
3. At the SPECIFIED old endpoint Y_*, no compact closed oriented source 2-cycle in C_rho, homologous there to the original Gamma_epsilon, can avoid all zeros of q(Y_*,v).

Thus an original closed cycle transported from a real physical target to Y_* cannot both stay in this collar and avoid all kernel zeros. The implication "no source critical zeros in a positive paid collar, therefore complete cycle transport within it" is false in this actual geometry. The target Y_* itself is already paid by review002; there is no claimed new middle arrival.

The radius is deliberately specified below. An obstruction in this collar does NOT show that every larger actually paid collar is obstructed. Such a larger domain and its cycle must be exhibited and controlled, rather than inferred from the existence of some positive collar.

## 2. An analytic level entirely in the actual fluid, with quantitative data radius

On real space, Hess P=diag(12v_j^2+2) is positive definite, its only critical point is 0, and P(0)=-1. Since D has nonempty interior, 0<delta_D<1. Every epsilon in (0,delta_D) gives a compact smooth analytic strictly convex level Gamma_epsilon enclosing closure D. This strict convexity is a property of the fixed P level, not an assumption on D. Both the surface and a real neighborhood lie in the actual shell.

Let d=dist(Gamma_epsilon,closure D)>0 and fix 0<r_f<d/8. If a complex point z is within r_f of some real x_0 in Gamma_epsilon, then for every v in Gamma_D,

\[
 \Re[(z-v)^2]\ge(d-r_f)^2-r_f^2=d^2-2dr_f>3d^2/4.       \tag{C1}
\]

The real center is also exterior to D. Hence the original principal D single layer gives the ACTUAL fields holomorphically on this entire complex neighborhood. This argument uses the true zero D representation and fixed smooth physical densities, not analytic D. It also identifies the field label directly.

For completeness, put T=max_{x_0 in Gamma_epsilon,v in Gamma_D}|x_0-v|+2r_f and Q_sigma=area(Gamma_D)||q_D^sigma||_infinity. A valid finite bound on this neighborhood is, after harmlessly increasing T,

\[
 |e_\sigma(z)|\le e^{\kappa r_f}
       +\frac{Q_\sigma e^{\kappa T}}{4\pi\sqrt{3}d/2}.       \tag{C2}
\]

Indeed |sqrt(q)|<=|z-v|<=T and (C1) bounds its reciprocal. Cauchy estimates on smaller balls give all derivatives with factorial bounds and radius, for example, r_f/4. Both phases are treated separately with their actual densities. Shrink additionally so grad P is nonzero and chi has a positive modulus lower bound on the closed complex source neighborhood. This is possible by compactness and the real value chi=|grad P|^2>0 on Gamma_epsilon. Thus the complex normal and both complete Green traces are paid there.

With the real surface oriented outward from its enclosed domain, the starting physical exterior formula is

\[
 e_\sigma(Y)=p_\sigma(Y)+I_{\Gamma_\epsilon}^\sigma[e_\sigma](Y),\qquad
 I_\Gamma^\sigma[e]=\int_\Gamma(e\,\partial_\nu\Phi_\sigma-\Phi_\sigma\,\partial_\nu e).
                                                               \tag{C3}
\]

The value term does not vanish on Gamma_epsilon. For complex source cycles the integrand is the full holomorphic two-form

\[
 \omega_\sigma(Y,v)=\sum_{j=1}^3(-1)^{j-1}
 [e_\sigma(v)\partial_{v_j}\Phi_\sigma-\Phi_\sigma\partial_{v_j}e_\sigma(v)]
 dv_1\wedge\cdots\widehat{dv_j}\cdots\wedge dv_3.       \tag{C4}
\]

Away from q=0 on the actual root lift it is closed, because d omega=(e Delta Phi-Phi Delta e)dv_1 wedge dv_2 wedge dv_3=0. This is the legitimate Stokes integrand; neither a missing value layer nor a reset kernel root is allowed.

## 3. Exact noncriticality and why it is not yet transport

At a source critical zero of q on M_epsilon, the complex tangent annihilator gives

\[
 Y-v=\lambda\nabla P(v),\qquad 0=q=\lambda^2\chi(v).
\]

Since chi!=0 on the paid closed collar, lambda=0. But then Y=v contradicts P(Y)=0 and P(v)=-epsilon. There are therefore no source critical zeros in that collar for ANY Y in Q. All local divisor pieces there are smooth complex curves. This calculation will hold simultaneously with the obstruction below, so it cannot be promoted to a proper cycle-lifting theorem.

## 4. Choose epsilon so the ACTUAL endpoint has transverse source intersections

Let l be a real unit vector perpendicular to e_1 and t, and set X=A+B_*e_1. The real sources null-separated from Y_* form exactly the circle

\[
 \mathcal C_*:\quad v(\theta)=X+B_*(\cos\theta\,e_1+\sin\theta\,l).
                                                               \tag{C5}
\]

In particular v(pi)=A and v(0)=A+2B_*e_1. We check that the first lies strictly inside every level with 0<epsilon<delta_D, while the latter lies outside K.

Put c_4=t_2^4+t_3^4 in [1/2,1]. The real part of the actual endpoint polynomial along B is

\[
 H(B)=P(A)+(4r^3+2r)B
 +6[r^2-\alpha^2t_2^2-\beta^2t_3^2]B^2+4rB^3+(1+c_4)B^4.
                                                               \tag{C6}
\]

Its nonconstant coefficients are nonnegative and its linear coefficient is positive. Since -1<P(A)<0 and H(1)>0, the actual positive root B_* satisfies 0<B_*<1. At that root,

\[
 P(X)=B_*^2[(6\alpha^2+1)t_2^2+(6\beta^2+1)t_3^2]-c_4B_*^4
       \ge B_*^2(1-B_*^2)>0.                         \tag{C7}
\]

Increasing the positive first coordinate from r+B_* to r+2B_* strictly increases P. Thus P(v(0))>0, whereas P(v(pi))=P(A)<=-delta_D. The real analytic trigonometric polynomial theta -> P(v(theta)) is nonconstant. Its derivative has only finitely many zeros on the circle. Choose any epsilon in (0,delta_D) for which -epsilon is not one of these finitely many critical values. This is an exact available choice, not a floating parameter scan.

Then Gamma_epsilon meets C_* in a finite nonempty even collection v_1,...,v_m of transverse crossings, with m>=2. Equivalently the real differential

\[
 d_v(\Re q(Y_*,v),\Im q(Y_*,v))|_{T_v\Gamma_\epsilon}
                                                               \tag{C8}
\]

has rank two at each v_j. To see the equivalence, the two ambient real gradients defining q=0 are the nonzero orthogonal vectors proportional to v-X and I=B_*t. Their common tangent is exactly the circle tangent. Their restriction to the level tangent has rank two precisely when that circle tangent is not tangent to Gamma_epsilon, which is the chosen nonzero derivative of P(v(theta)). Every local oriented intersection index is consequently +1 or -1. The real circle changes sides at every crossing, so both signs occur (their total is zero); cancellation of the TOTAL does not cancel the individual separated components below.

## 5. A genuinely paid thin collar separates the divisor components

Choose pairwise disjoint small complex coordinate neighborhoods U_j of the v_j in M_epsilon. By section3, the divisor Z={v in M_epsilon:q(Y_*,v)=0} is smooth there, and U_j can be chosen as local submersion charts. Their real intersections with Gamma_epsilon contain just the corresponding transverse zero. On the compact complement of smaller real neighborhoods of these finitely many points, q(Y_*,v) has a strictly positive modulus minimum c_gap.

Let M_q be an actual bound for its complex first derivatives on the already paid closed source neighborhood. Shrink rho so that

\[
 0<\rho<r_f/4,\qquad M_q\rho<c_{gap}/2,               \tag{C9}
\]

and so that source points within rho of the smaller real neighborhoods stay in their respective U_j. Also retain the closed-neighborhood nonzero bound for chi. Compactness and the finitely many positive chart separations make all these requirements compatible.

For C_rho={v in M_epsilon:dist(v,Gamma_epsilon)<rho}, every point of Z in C_rho lies in the union of the disjoint U_j. The sets Z_j=Z intersect C_rho intersect U_j are therefore relatively closed disjoint unions of smooth oriented complex curves in C_rho. Each Z_j meets the original real cycle Gamma_epsilon at exactly v_j and with index i_j=+1 or -1. No connection between two different Z_j is possible inside this collar. A connection in a larger domain is not excluded.

## 6. The actual closed-cycle obstruction, retaining all missing costs

Suppose Sigma were a compact closed oriented real 2-cycle in C_rho, homologous there to Gamma_epsilon, and disjoint from Z. Let H be its compact homology 3-chain with boundary Sigma-Gamma_epsilon, all inside C_rho. Intersect H with a fixed Z_j. After an arbitrarily small transverse perturbation in local submersion charts, this is an oriented compact 1-chain. Its algebraic boundary count is zero. The boundary count on Sigma is zero because Sigma avoids Z_j, whereas that on Gamma_epsilon is i_j=+1 or -1. This is a contradiction.

The intersection argument does not require a global compact divisor: Z_j is relatively closed in the collar and H is compact inside it, so there is no unrecorded endpoint on the collar boundary. The local index is the ordinary degree of the rank-two map (C8) on a small oriented real disk; perturbing H preserves this degree. The same argument is additive for finite integer source chains. It is a direct oriented-chain argument, not an appeal to a nonproper fibration theorem.

At a real physical starting target on Gamma_K, the original real Gamma_epsilon cycle has strictly positive q and its original positive roots. A continuous compact closed-cycle transport within C_rho would preserve its projected homology class. At the final actual target Y_* section6 prohibits an incidence-free representative of that class. Hence any such proposed transport has to leave this collar, meet the kernel divisor, or introduce compensating boundaries/side/contact pieces whose full contribution must be calculated. Replacing it by a cycle of another homology class, changing source labels, or discarding those pieces does not continue (C3).

This resolves a specific failure mechanism for the paid thin-collar construction. It also exhibits why opposite-index pairs and the absence of critical zeros are insufficient: the opposite intersections lie on different divisor pieces in this nonproper restricted source domain. A local flow can be continued only until a relevant piece reaches its collar boundary; noncriticality does not pay its later displacement or analytic data.

Crucially, the full original field germ AT Y_* is already known. This cycle obstruction is not an actual field singularity. It does not prohibit a larger paid collar, a linked surgery with all compensation, or another useful target path. It proves no new original-pair exclusion. The new unpaid arrow for this route is to exhibit such a larger ACTUAL source-data domain and a complete compensated cycle, with its entire displacement and all source terms bounded, that reaches beyond the old zero-Q domains.

## Dependencies and reproducibility

The actual support point and endpoint are from the complete read C145 review002 carrying proof; only their displayed properties are used here. Real physical source representation, exterior uniqueness, smooth densities and the original plane/sharp conventions are from the complete read C143 packet002 and C048 Appendix F section2. No later C145 author verdict is inherited. The new calculation is motivated by fully read coordinator input004, which is a proposal, not acceptance.

Reproduce (C1)-(C2) from the original fixed real D source formula, (C6)-(C7) by expanding the fixed quartic P, (C8) by the two real circle equations, and (C9) by compact complementary-source separation. The proof of section6 uses only the stated finite transverse zeros and the boundary of an oriented intersection chain. No numerical scattering, parameter scan, external paper theorem, service retry or new role is used. All first failures and the complete two-term representation are retained.
