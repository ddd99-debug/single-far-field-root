# When the simultaneous two-arm feedback cannot continue

Author calculation for CR VI. This proof uses the physical estimate (B7) and the domain and objective hypotheses of the paired-step calculation. It concerns a sequence on one material, not an asymptotic comparison between unrelated states. It allows the current normals to be recomputed, and does not assume real analyticity of either arm or an exact terminal candidate.

## T1. Two restrictions

At each stage of the actual paired update (B1)–(B2), write \(0\le\lambda_n\le1\) for the chosen parameter, \(\xi_n\) for the cutoff and \(\tau_n=\sqrt{\Phi_n}>0\) for the true recomputed error norm. Use the actual moving envelope, face, pressure, area and fixed operator prescription there. Suppose the configurations retain the compact smooth bounds, chart margins and subpower cutoff assumptions of that calculation. Identify successive exposed faces by the material maps \(T_{\lambda_n}\) there and use the unitary surface transports, with square roots of their Jacobians. In the resulting common \(L^2\) space on the first face let \(f_n\) be the real two-component physical trace \(\chi_n\). We use the same notation \(\xi_n\) for the transported scalar multiplier, by ordinary composition. Its values lie in \([0,1]\).

Assume a geometric rate
\[
       \tau_{n+1}\le\rho\tau_n,\qquad 0<\rho<1,
       \qquad \sum_n\sqrt{R_n(1+|\log R_n|)}<\infty ,                   \tag{T1}
\]
where \(R_n\to0\) is the outer collar radius of the step. All trajectory assertions or conditions can be imposed just on a tail.

**First restriction.** This is impossible if there are \(b>0\) and \(C<\infty\) such that
\[
  1-\lambda_n\ge b,\qquad
  \frac{\tau_k}{\tau_n}\le C\prod_{j=n}^{k-1}(1-\lambda_j)
                                     \quad(k\ge n).                    \tag{T2}
\]
In particular choosing the fixed fraction \(\lambda=1-1/\sqrt2\) of the nominal full correction cannot keep giving actual objective halvings under (T1). This restriction allows arbitrary overlapping and nonmonotone cutoff sets with no coverage condition.

**Second restriction.** Suppose the cutoffs cover later active regions at full strength except for a summable amount of relative physical mass. Precisely, put \(U_n=\bigcup_{k>n}\operatorname{supp}\xi_k\) in the common chart and assume
\[
           \sum_n
        \frac{\|\mathbf1_{U_n}(1-\xi_n) f_n\|_2}{\tau_n}<\infty .       \tag{T3}
\]
Then (T1) is impossible with either of the following bounds,
\[
             \inf_n(1-\lambda_n)>0
       \qquad\text{or}\qquad
             \inf_n(\tau_{n+1}/\tau_n)>0 .                              \tag{T4}
\]
This includes exact halvings with adaptively selected parameters under (T3). In the remaining case any continued path with (T1), (T3) must have some ratios arbitrarily close to zero, and some parameters arbitrarily close to one. The proof gives an explicit inequality for those ratios. These statements concern the given feedback law. They do not rule out controls outside that law or other rates of approach to the seam.

## T2. Exact physical recurrence and common chart

The paired-step proof gives, on the fixed trace space,
\[
 \begin{split}
  c\tau_n&\le\|f_n\|_2\le C\tau_n,\\
  f_{n+1}&=(\mathrm{Id}-\lambda_n \xi_n P_n) f_n+e_n,\\
  \|e_n\|_2&\le C\delta_n\tau_n,\qquad
      \delta_n=\sqrt{R_n(1+|\log R_n|)}+\tau_n^{1/4}.
 \end{split}                                                           \tag{T5}
\]
Here \(P_n\) is pointwise orthogonal projection onto the real line in (B1), zero if its generator vanishes. The first estimate is (G1). The other two are (B7), with the unitary coordinate identifications. No assumption on the sign of intermediate derivatives of the objective is needed. By (T1), \(\sum_n\delta_n<\infty\).

The composed material maps have uniform smooth bounds and inverses. Indeed each differs from the identity in each fixed \(C^m\) norm by at most \(\tau_n^{1-o(1)}\), summable by (T1). The first derivative product and inverse product are bounded by the convergent products of \(1+C\tau_n^{1/2}\) on a late tail. At order \(m\ge2\) the chain rule gives the previous highest derivative multiplied by the new first derivative and the other terms bounded by \(C_m\tau_n^{1/2}\) times products of lower derivatives, proving boundedness inductively. The same argument applies to inverses, whose increments have the same fixed-order estimates by inverse differentiation. Each finite composition fixes a neighborhood of the seam, and hence all its seam derivatives. In particular the supports transported to the common chart lie in a tube of width \(K R_n\) and eventually miss any fixed point off the edge.

## T3. Proof of the first restriction

Let \(M_n=\mathrm{Id}-\lambda_n\xi_n P_n\). Under (T2), each pointwise inverse has norm at most \((1-\lambda_n)^{-1}\). At almost every fixed face point, only finitely many \(M_j\) differ from identity, by the support statement. Also \(f_n\to0\) almost everywhere since \(\sum\|f_n\|_2^2<\infty\). Solving the recurrence backwards at such a point gives
\[
             f_n=-\sum_{k\ge n} M_n^{-1}\cdots M_k^{-1} e_k .
\]
The order of the inverses is as displayed and no commutation of projections is used. The terminal term in the finite formula vanishes pointwise since for each point the inverse product eventually stops changing. On the other hand the infinite sum converges absolutely in \(L^2\) in the sense of summable norms, because
\[
    \|M_n^{-1}\cdots M_k^{-1}e_k\|_2
         \le C\delta_k\tau_k\prod_{j=n}^{k}(1-\lambda_j)^{-1}
         \le C' b^{-1}\delta_k\tau_n .
\]
Therefore \(\|f_n\|_2\le C'b^{-1}\tau_n \sum_{k\ge n}\delta_k=o(\tau_n)\), contradicting (T5).

## T4. Alignment of the physical lines for the second restriction

We give the details because (T3) alone would not restrict an arbitrarily rotating sequence of projections. Use the pressure \(q_{A,n}\) of (B1), computed by taking the true derivative on the internal face. At the seam it vanishes, since its direction there is tangent to the true wall with zero trace. In the current geodesic coordinates write
\[
        q_{A,n}(s_n,\theta_n)=s_n G_n(\theta_n)+O(s_n^2)
\]
with uniform bounds on the required derivatives. Here \(G_n\) is the derivative of the **internal-face** quantity. It does not stand for the load of the room problem. The seam and its frame are unchanged in the successive motions. We have
\[
        \|G_{n+1}-G_n\|_\infty\le K\tau_n^{1/2}.
\]
Indeed after pullback, subtraction of the true truncated exterior identities as in B4 gives an \(H^1\) difference at most \(K\tau_n^{1-o(1)}\) on the working ball. The two pulled fields have uniformly bounded smooth norms through every fixed order by the priors and the map estimates. Interpolation on fixed smooth patches up to the physical wall gives a \(C^2\) difference \(O(\tau_n^{1/2})\). For instance interpolate between \(H^1\) and a sufficiently high uniformly bounded \(H^m\), then use the embedding from \(H^4\) into \(C^2\) in dimension three. The pullback is identity in a neighborhood of the edge at each step, so comparison of the derivatives there loses no scale factor. The same proof applies for the reference-normal evaluation \(q_{\rm ref}\) in L4 of the analytic-patch proof.

By (T1) the edge functions thus converge to \(G_\infty\) with \(\|G_n-G_\infty\|_\infty\le K\tau_n^{1/2}\). They are uniformly Lipschitz. On the reference collar with fixed arclength \(\theta\), the corresponding footpoint \(\theta_n\) differs by at most \(K R_n\) on the support of the \(n\)-th multiplier, by uniform chart bounds and agreement at the edge. Thus on that support
\[
               q_{A,n}/s_n=G_\infty(\theta)+O(R_n+\tau_n^{1/2}).
\]
By the active lower bound \(|q_{A,n}|\ge c s_n\), \(G_\infty\) there has norm at least \(c/2\) for late \(n\). Let \(P\) project pointwise onto the line of this limiting vector, taking zero where it vanishes, and define it arbitrarily as zero off the collar. The projections on the active set differ by at most \(K(R_n+\tau_n^{1/2})\), using the elementary Lipschitz bound for \(u u^t/|u|^2\) away from zero. The unitary Jacobian weights are scalar and do not change these lines. Hence we may rewrite (T5) as
\[
             f_{n+1}=(\mathrm{Id}-\lambda_n\xi_n P)f_n+\widetilde e_n,
              \qquad \|\widetilde e_n\|_2\le K\delta_n\tau_n.             \tag{T6}
\]

## T5. Proof of the second restriction

Set \(\bar\delta_n=\sum_{k\ge n}\rho^{k-n}\delta_k\), still summable, and \(d_n=\|\mathbf1_{U_n}(1-\xi_n)f_n\|_2/\tau_n\). The normalization in (T3) means \(\sum d_n<\infty\). Summing the \(I-P\) component of (T6) to infinity gives
\[
               \|(\mathrm{Id}-P) f_n\|_2\le K\bar\delta_n\tau_n .
\]
Similarly outside \(U_n\) all subsequent multipliers vanish, so summing from \(n+1\) gives
\[
                     \|\mathbf1_{U_n^c} f_{n+1}\|_2
                                  \le K\bar\delta_n\tau_n .
\]
In both cases \(f_k\to0\) in \(L^2\) and \(\tau_k\le\rho^{k-n}\tau_n\) justify the terminal passage. On \(U_n\), (T6) and (T3) now imply
\[
         \|\mathbf1_{U_n}(f_{n+1}-(1-\lambda_n)f_n)\|_2
                                \le K(\bar\delta_n+d_n)\tau_n .
\]
In particular
\[
               \frac{\tau_{n+1}}{\tau_n}
                    \le K\big(1-\lambda_n+\bar\delta_n+d_n\big).         \tag{T7}
\]
Thus either case in (T4) gives \(1-\lambda_n\ge b>0\) for sufficiently late \(n\).

With this lower bound we can also control \(f_n\) outside \(U_n\) by inverting the current factor in (T6), of inverse norm at most \(1/b\). It gives \(\|\mathbf1_{U_n^c} f_n\|_2\le K_b\bar\delta_n\tau_n\). Combining the inside and outside estimates,
\[
              \|f_{n+1}-(1-\lambda_n)f_n\|_2
                                \le K_b(\bar\delta_n+d_n)\tau_n .
\]
The two nonzero vectors on the left, after normalization, differ by at most twice their difference divided by \((1-\lambda_n)\|f_n\|_2\). Hence \(f_n/\|f_n\|_2\) converges strongly in the fixed trace space by summability. Its limit has norm one. But \(\mathbf1_{U_n^c} f_n/\|f_n\|_2\to0\) strongly and \(U_n\) lies in an edge tube of width \(K\sup_{k>n}R_k\to0\). For any fixed \(L^2\) test, the norm of its restriction to these tubes tends to zero by absolute continuity, so the normalized traces tend weakly to zero. This contradiction proves the second restriction.

## T6. Meaning of the coverage hypothesis

Condition (T3) is a relative requirement on ordinary physical traces. For example, take a common collar coordinate \(s\) on the transported reference and require all future supports at \(s\le R_{n+1}\) with \(R_n\) decreasing. A cutoff equal to one between \(2l_n\) and \(R_{n+1}\), vanishing at and below \(l_n\) and above \(R_n\), has the required coverage if the omitted inner strip has norm at most \(C(n+1)^{-2}\tau_n\). This can be arranged in the radial variable by taking
\[
 l_n=\min\left\{\tfrac18 R_{n+1},\
            \frac{\tau_n^2}{(n+1)^4\|f_n\|_\infty^2}\right\}.
\]
Indeed the measure of the inner strip is \(O(l_n)\). The uniform interpolation bound in B2 for each fixed small loss, the lower norm bound in (T5) and geometric decay show \(l_n=\tau_n^{o(1)}\) provided \(R_{n+1}=\tau_n^{o(1)}\). For instance \(R_n=e^{-\sqrt{n+n_*}}\) with fixed \(n_*\ge1\) has this property, satisfies (T1)'s summability condition, and its transition width \(R_n-R_{n+1}\) also has inverse growing subpolynomially in \(1/\tau_n\). The reference and current collar distances are uniformly comparable, so the support and cutoff bounds of B1 are preserved with changed constants. This example presumes the active line lower bound in B1 throughout these strips, for instance if the limiting \(G_\infty\) is nowhere zero. With restricted angular supports, full-strength coverage in angle or its mass version in (T3) must be checked as well.

The argument does not say the step lacks an instantaneous gain on such a strip. It shows that continuing the same gain control and the stated geometric priors on one trajectory would force an inconsistent evolution of the actual normalized traces. It leaves open strategies with changing masks and insufficient coverage, with slower support shrinkage outside (T1), with substantially different directions, or with occasional much faster drops near full relaxation. The conclusion gives no general lower bound on the cost of all possible paths.
