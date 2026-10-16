# M / R003 / full endpoint-jet probe and its unpaid source term

RH_MODE=RETHLAS_ONLY. This is a failed global closure calculation, not a theorem excluding N2. It answers the concrete SUP011 probe using only the original actual q, both phases, the complete N2b jumps and the same actual S. No auxiliary physical illumination or obstacle is selected. All previously frozen artifacts remain unchanged.

## Exact input and intended implication

R001 B/BOUNDARY_JET_PROOF_001 proves that every fixed real phase Re(exp(-i alpha)q) of the original wall normal has a finite-order first nonzero tangential jet at each of its zeros. The proof uses local conformal flattening, odd reflection and its displayed weighted estimate, then the planar harmonic leading polynomial. This is a statement on the ORIGINAL real wall, for a FIXED alpha. It is not a finite-order statement for H, H#, the determinant, or their restrictions to an off-diagonal source torus.

The attempted bridge is: unbounded actual sheet arrivals accumulating at a nonisolated joint source zero, with degeneration of the component derivatives, force all jets of one such fixed real-phase q to vanish at one original endpoint. The calculation below does not establish that bridge. It identifies the term preventing the proposed deduction already at first order and retains its higher-order version.

## 1. Separate the bounded arc from the actual integer

In a local parameter chart fix real endpoint representatives t,u, period L, and let n be the ACTUAL unwrapped integer at that arriving sheet. Set
  P(t,u)=(gamma(t),conjugate(gamma(u))),
  K(t,u;s)=J((gamma(t)-gamma(s))(conjugate(gamma(u))-conjugate(gamma(s)))),
  I_q(t,u)=integral_u^t K(t,u;s)q(s)ds,
  H_q(P)=-integral_0^L K(t,u;s)q(s)ds.
Here H_q=H, H_conjugate(q)=H#. The periodicity of gamma and q gives the EXACT identity
  A_n(t,u)=integral_u^(t+nL) K(t,u;s)q(s)ds
           =I_q(t,u)-n H_q(P(t,u)).                       (1.1)
It holds for positive and negative n and arbitrary ordering of t,u. At a common corner zero of the actual two phases,
  I_q=n H_q,  I_conjugate(q)=n H_conjugate(q).            (1.2)
No endpoint or regular source term has been discarded: (1.1) is N2b's complete corner trace. On a mixed face one must instead retain its U^ie remainder as well.

Let lambda be a real differentiable source correspondence derivative, and write T=partial_t+lambda partial_u at the contact. A005 proves the first derivative of A_n vanishes at nonisolated contacts of its fixed local chart. This is valid at almost every good corner by nonatomicity; it neither creates an arc through a closed set nor compares integers on different local components. Substituting all endpoint terms gives
  q(t)-lambda q(u)
  + integral_u^t (T K)(t,u;s)q(s)ds
  - n (T H_q)(P(t,u))=0,                                (1.3)
and the second equation with conjugate(q). Explicitly,
  T K=J'(r_s)[tau(t)(conjugate(gamma(u))-conjugate(gamma(s)))
          +lambda conjugate(tau(u))(gamma(t)-gamma(s))].
The last term in (1.3) is the full-turn contribution, not an error term.

## 2. The first surviving term at an unbounded-sheet cluster

At a sequence of finite good arrivals with |n_j| tending to infinity and compact base, (1.2) gives H_q(P_j)=I_q(P_j)/n_j, hence H_q(P_*)=0. It gives NO implication I_q(P_*)=0. The bounded short-arc term can converge to a nonzero value while the whole-period transform is of order 1/n_j. The same is true for the reflected phase.

Even under the additional favorable boundedness of lambda_j, equation (1.3) only gives
  n_j T_j H_q(P_j)
    =q(t_j)-lambda_j q(u_j)+integral_(u_j)^(t_j) T_jK q.
The right side is bounded and may converge to a nonzero value. Thus T_j H_q tending to zero does not permit setting n_j T_j H_q to zero. This is exactly the first unpaid limit. If lambda_j is unbounded, even this boundedness simplification is unavailable; reparameterizing by a unit tangent still leaves the scaled source derivative from M007,
  R dH_q(v)=4pi dV_q(v)-H_q dlog P(v),
with the complete, potentially nonzero dV_q. Neither formulation deletes the forcing.

Suppose more strongly, without claiming it follows, that one has a smooth limiting joint-zero curve and T H=T H#=0 on it. That does not establish that the ACTUAL arriving zeros lie on that curve or that their scaled transverse derivatives tend to zero. Even if one also assumes I_q=I_conjugate(q)=0 on a limiting contact arc, differentiation yields the full endpoint/nonlocal balance in (1.3) without the n term; it does not separately set either endpoint density to zero.

Reflection swaps the ordered endpoints and conjugates the other phase. It does not replace the off-diagonal kernel by a real kernel at the same point. The endpoint sum for lambda<0 remains a sum of complex values, not a nonnegative scalar.

## 3. Higher endpoint derivatives retain the same debt

For clarity assume a genuine C^m contact arc u=u(t) and one fixed n on its chart. This is an EXTRA regularity hypothesis for this diagnostic calculation, not a conclusion about arbitrary angular arrival sets. Repeated Leibniz differentiation, with D=d/dt along that arc, gives for every available m>=1
  D^m I_q
    =q^(m-1)(t)-(u')^m q^(m-1)(u)
       +E_m[q,gamma,u]
       +integral_u^t D^m K(t,u;s)q(s)ds,               (3.1)
where E_m is exactly the finite sum of all lower endpoint terms generated by Leibniz differentiation. Its density derivatives have order at most m-2. Formula (3.1) follows by induction: differentiate the two displayed highest endpoint terms; the new top orders are q^m(t) and -(u')^(m+1)q^m(u); differentiating the previous lower terms and the moving limits of the last integral supplies the next E_(m+1), while the interior derivative supplies integral D^(m+1)K q. At m=1, E_1=0. This recurrence specifies every term rather than calling it negligible.

For example, writing K_t^D=D K at fixed s,
  E_2=-u''q(u)+K_t^D(t,u;t)q(t)
                    -u'K_t^D(t,u;u)q(u).
The evaluations are retained; their kernels need not vanish off the diagonal. The full identities are
  D^m I_q=n D^m(H_q o P),                              (3.2)
and their conjugate-density companions. Thus the highest endpoint jets are coupled to the other endpoint, lower geometric jets, the full interior kernel jet and the scaled whole-period jet. The mixed kernel equation
  partial_v partial_u A_n=-(k^2/4)tau(v)conjugate(tau(u))A_n
does not set pure derivatives to zero and supplies no closure of these nonlocal jets.

On a merely C2 projected graph only the justified finite derivatives may be used. Even if a smooth function vanishes to all orders on the accumulation set of a smooth contact parameterization, the object flat in this statement is A_n along that parameterization, not a fixed real phase of q at either endpoint. Equations (3.1)--(3.2) show the difference.

## 4. Result and reproducibility

The physical finite-order theorem therefore remains consistent with all currently established actual-source arrival restrictions. This probe establishes neither a finite-type estimate for H/H# on the source torus nor an upper bound on their joint sublevel mass. No all-order vanishing of Re(exp(-i alpha)q) with one fixed alpha has been derived.

The failed line is precisely deletion of n D H (already at first order), or subsequent deletion of the nonlocal kernel and second endpoint terms. A new estimate controlling these quantities by the original fixed-source condition would be substantive input; re-differentiating the same balanced identity is not such an estimate.

Reproduce (1.1) by periodicity before differentiating. Keep n fixed within each local arriving chart. Use N2b's full mixed formula when one endpoint leaves its source. Differentiate both limits, both coordinate arguments and the regular terms. Compare the resulting quantity with the actual statement and proof of R001 B3--B5; do not substitute a transform zero for an original physical phase-normal jet.

First open arrow of the current main chain: the complete original-source relations exclude the general N2 mixed-arrival / nonisolated joint-source-zero tail alternative.
Terminal verdict: CHECKPOINT.

