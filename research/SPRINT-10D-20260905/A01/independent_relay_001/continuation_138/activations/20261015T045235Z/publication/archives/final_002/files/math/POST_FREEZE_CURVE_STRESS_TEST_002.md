# Post-freeze hostile tests of the actual packet-002 mechanism

Status: AUTHOR_RESEARCH, not independent verification. Frozen packet 002 is unchanged. These tests address its analytic-curve maximum/envelope argument and do not alter the illumination or claim a counterexample to T_sph.

## 1. An explicit connected curve with infinitely many center ends

Consider the closed smooth analytic curve in C_mu x C*_t

    C_test={mu=t+sin(1/t)}.

It is globally parametrized by t in C*, so it is connected and pure one-dimensional. It is closed in the stipulated punctured ambient manifold, since it is the zero set of the holomorphic function mu-t-sin(1/t); its mu derivative is 1.

It satisfies the local upper bound on |t| without a proper projection. If |t|=T>=1, then

    |sin(1/t)|<=sinh(1/T)<=exp(1/T)/T<=e/T,
    |mu|>=T-e/T>=T-e.

Hence |mu|<=R implies |t|<=max(1,R+e). There are nevertheless infinitely many points in the fiber mu=0 approaching t=0. Put s=1/t. On the real interval [(2n+1)pi,(2n+3/2)pi], the function sin(s)+1/s is positive at the first endpoint and negative at the second, for every integer n>=0. The intermediate-value theorem gives s_n in that interval with sin(s_n)=-1/s_n. Then t_n=1/s_n tends to zero and (0,t_n) lies on C_test. The preimage of the compact singleton {0} is not compact in C*, so projection is not proper and does not have a finite global fiber bound.

The packet's disk comparison remains applicable to this curve whenever its stated boundary hypotheses hold: its compactified disk pieces have exactly the allowed t=0 added limits. The functions t exp(-H(mu)) tend to zero on those limits. The positive fiber suprema are still attained; the infinitely many small points cannot create a missing positive supremum. Thus local boundedness alone does not exclude center ends, and the packet does not use such an exclusion.

This example does not refute the rigidity lemma, because it fails precisely the second hypothesis. Along t=R exp(i pi/4), R tending to infinity,

    mu=t+1/t+O(1/t^3),
    (mu-1)t=t^2-t+1+O(1/t^2),
    Im((mu-1)t)=R^2-R/sqrt(2)+O(1/R^2),
    |mu|=R+O(1/R).

No fixed L can bound that imaginary part by L(1+|mu|). This exhibits exactly where the actual correlated-phase estimate excludes an infinitely sheeted model. It is an exact calculation, not a parameter scan.

## 2. Relative closedness is essential and actually available

On a proper subarc or a truncated branch, a positive modulus maximum can hide at an artificial nonzero-t boundary. Such a set is not closed analytic in C x C*. In packet 002 the selected set is a connected component of the full one-dimensional part of the global common-zero set {W=Wsharp=0}. Its closedness comes from finite local analytic branches and topological closedness of connected components. It is not the mere image of a local analytic continuation parametrization.

For example, the graph t=1+mu restricted to |mu|<1/2 has bounded t and a linear imaginary-part estimate on that restricted domain, but is not closed in C x C*. Its missing circle consists of nonzero-t points. It therefore cannot be substituted as a counterexample to the global lemma or as the component chosen in the physical proof. This tests the precise reason the global component construction is needed.

## 3. The choice of comparison function matters at t=0

If F fails to tend to zero at a center end, the compact maximum argument with a zero artificial boundary is invalid. Packet 002 uses only F_R=t psi_R((mu-1)t) and F=t exp(-H(mu)). On each bounded base disk, psi_R is bounded near 0 and H is holomorphic on a neighborhood of the closed disk, so both limits are uniformly zero as t tends to zero. In particular no division by mu-1 remains at a center end with mu=1.

The strict perturbation log|F|+epsilon(|mu|^2+|t|^2) does not assert that |F| itself is strictly subharmonic. It uses the squared coordinate norm after pulling back to a nonconstant local branch. Even if the parametrization has derivative zero at its center, its derivative is not identically zero, so the pullback cannot be constant on a neighborhood. This closes the apparent singular-branch loophole without assuming a regular maximum point.

## 4. Empty fibers and the subharmonic envelope

At a base point mu_0 with empty fiber, a hypothetical sequence mu_n->mu_0 with r(mu_n)>=epsilon>0 would yield a nonzero limiting t point by the global upper bound. Closedness would put that point in the supposedly empty fiber. Therefore r(mu_n)->0 and log r tends to -infinity; assigning -infinity at an empty fiber is genuinely upper semicontinuous. No assertion that the projection is open or surjective is used at this step. Surjectivity follows only after Liouville makes the envelope a finite constant.

When a harmonic comparison function is merely continuous on the closed disk, its holomorphic conjugate need not extend across the circle. Packet 002 first uses the neighborhood version and then h_s(mu)=h(mu_0+s(mu-mu_0))+delta_s. Uniform continuity gives delta_s->0 and the required boundary domination. Thus this boundary issue is handled before the subharmonic criterion is invoked.

## 5. Current outcome

No counterexample to the stated rigidity lemma was found in these tests. This is not acceptance, and the frozen proof remains subject to the coordinator's fresh independent review. The tests do refute two stronger shortcuts: local boundedness does not imply a proper projection, and a bounded truncated analytic graph is not automatically a closed global component. Neither shortcut is used in packet 002.
