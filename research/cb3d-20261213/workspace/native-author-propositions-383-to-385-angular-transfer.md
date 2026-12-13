# Proposition 383. A lower bound for the intervening mass of the single prescribed direction

## statement

Use Proposition 382 and let \(L=L(s)>1\) solve \(2L\log L=s\). Thus \(L\sim N(s)\). For each original body \(D\) and every point \(\theta\), put
\[
               M_D(s,\theta)=\|Q_D(s)\delta_\theta\|_2^2 .
\]
For the operators of Proposition 379, uniformly on the sphere, including at any interior resonance,
\[
          M_D(s,\theta)=\frac{L^2}{4\pi}
                              +O_D(L^2/\log L).                    \tag{383.1}
\]
For \(\bar A\subset B\) with \(B\) analytic, use \(\alpha\) in (382.2). For any fixed \(\beta>0\) there are constants \(C_0,c_0,c_1>0\) such that for all large \(s\) and every \(\theta\) one can choose \(u\in[s,s+C_0N(s)]\) with
\[
 \begin{split}
 J&=Q_B(u+\beta N(u))-Q_B(u),\qquad Q=Q_A(u+\alpha N(u)),\\
 \|J\delta_\theta\|_2^2&\ge c_0 N(u)^2/\log N(u),\\
 M_B(u+\beta N(u),\theta)-M_A(u+\alpha N(u),\theta)
                    &\ge \|J\delta_\theta\|_2^2-O(e^{-c_1N(u)}),\\
 \|Q_B(u+\beta N(u))\delta_\theta-Q\delta_\theta\|_2^2
         &= M_B(u+\beta N(u),\theta)-M_A(u+\alpha N(u),\theta)
                                                 +O(e^{-c_1N(u)}).
 \end{split}                                                       \tag{383.2}
\]
Here \(u\) may depend on \(\theta\). This applies at the prescribed direction of every hypothetical strict match, by Proposition 381.

## proof

The single-operator truncation estimate is included to specify the precision for the products. Compare the earlier nonresonant Picard argument and the comparison-space truncation in local reference 2002, (8)–(11). We give the estimate directly for the present sharp projections.

Take a ball of radius \(r\) with center \(a\) in the material and a larger concentric ball of radius \(R\) strictly containing its closure and the whole closed material. By (379.1) and the interior gradient estimate we can bound the form of \(\widetilde P_D\) below and above by positive constants times the incident squared \(L^2\) norms on the small and large balls respectively. The projections onto harmonics through degree \(m\) after the unitary coordinate change \(h\mapsto e^{ik a\cdot\theta}h\) will be denoted by \(\Pi_m^a\) in the original coordinates. In the changed coordinates each ball form has weights
\[
 (4\pi)^2\int_0^t j_l(kx)^2 x^2\,dx
        =\exp(-2l\log(1+l)+O_t(1+l)),\qquad t=r,R .
\]
Indeed the plane expansion gives the diagonal formula. In the power series for \(j_l(v)\), the leading \(v^l/(2l+1)!!\) is multiplied by \(1+O_t((1+l)^{-1})\) uniformly for \(0\le v\le kt\), by summing the remaining terms with consecutive absolute ratios \(v^2/(2j(2l+2j+1))\), \(j\ge1\). Integration and the factorial estimate give the claim. Each fixed remaining weight is positive.

Write \(L_\pm=L\pm C_*L/\log L\) with integer cutoffs obtained by rounding outwards. For any fixed \(a_0>0\), increasing \(C_*\) if needed gives
\[
 \|(1-Q_D(s))\Pi_{L_-}^a\|
       +\|Q_D(s)(1-\Pi_{L_+}^a)\|
       +\|Q_D(s)(1-\Pi_{L_+}^a)\delta_\theta\|_2
                          \le C e^{-a_0 L}.                         \tag{383.3}
\]
In fact the minimum lower weight through \(L_-\) is at least \(e^{-s+3a_0 L}\), by bounding the logarithms above in absolute loss with the same linear error. Apply this lower bound on \(\operatorname{Ran}(1-Q_D)\) and take adjoints. For upper tails use
\(\|Q_D h\|^2\le e^s\langle h,\widetilde P_D h\rangle\).
The upper weights above \(L_+\) are at most \(e^{-s-3a_0L}\) with further geometric decay by the explicit upper envelope. The addition formula gives squared mass \((2l+1)/(4\pi)\) at degree \(l\) for each shifted atom, so the same argument by truncation proves the distributional estimate. This upper-tail argument alone works about any center, taking a sufficient enclosing radius.

The upper mass bound follows by contractivity and the upper tail estimate. For the lower bound, the component of \(Q_D\delta_\theta\) through \(L_-\) differs from \(\Pi^a_{L_-}\delta_\theta\) by \(O(L e^{-a_0 L})\), by truncating at \(L_+\) and applying the adjoint of the first estimate. This proves (383.1) since the squared norm through \(m\) is \((m+1)^2/(4\pi)\).

For \(v=u\) or \(v=u+\beta N(u)\), we have
\[
                  \|Q(1-Q_B(v))\delta_\theta\|_2\le C e^{-c_1N(u)} .
\]
Indeed truncate the atom at degree \(2L(u)\) about a common origin. The discarded part gives an exponentially small error for both \(Q\) and \(Q_B(v)\) by the upper tail argument. The retained part has norm \(O(L(u))\), so use (382.2), diminishing the exponent as necessary. Therefore \(M_B(u,\theta)\ge M_A(u+\alpha N(u),\theta)-O(e^{-c_1 N(u)})\) by orthogonal projection, and the scalar product at the larger \(v\) differs from the squared norm for \(Q\) by an exponentially small error. This gives the last two relations of (383.2) for any large \(u\).

Finally \(L'(s)=1/(2(\log L+1))\). Across \([s,s+C_0N(s)]\) the increase of the leading term in (383.1) is asymptotic to \(C_0 L(s)^2/(4\pi\log L(s))\) for fixed \(C_0\). Choose \(C_0\) to dominate the two uniform error constants. Subdivide into a fixed finite number of intervals each of length at most \(\beta N(s)\). Some interval carries at least a fixed positive multiple of \(N(s)^2/\log N(s)\) of the increase. Choose its left endpoint as \(u\) and use monotonicity. This proves the remaining assertion.

# Proposition 384. A required transfer from exponentially larger eigenvalues

## statement

At a hypothetical strict original match, set \(\zeta=T-ib\) and use the positive operators of Proposition 379. Put
\[
 C_D=\widetilde P_D(I-\zeta\widetilde P_D)^{-1}.
\]
Then \(C_A\delta_d=C_B\delta_d=f\). In the nonresonant case \(C_D\) is the physical negative FF4 operator. At resonance only the indicated column is needed or asserted to be preserved.

There exist fixed \(\beta,\gamma,c>0\) such that for every large \(u\), with \(n=N(u)\),
\[
 J=Q_B(u+\beta n)-Q_B(u),\quad R_u=Q_A(u-\gamma n),\quad
 W_u=(C_B|_{\operatorname{Ran}J})^{-1} J C_A R_u ,
\]
one has
\[
        \|J R_u\|\le C e^{-cn},\qquad
        \|W_u\delta_d-J\delta_d\|_2\le C e^{-cn}.                  \tag{384.1}
\]
Use the zero map on an empty band. For every sufficiently large \(s\) there is a \(u\in[s,s+C_0N(s)]\) with
\[
             \|W_u\delta_d\|_2\ge c\,n/\sqrt{\log n},
        \qquad \|W_u\|_{2\to2}\ge c/\sqrt{\log n}.                 \tag{384.2}
\]
The ratio of the smallest modulus of an eigenvalue of \(C_A\) on \(R_u\) to the largest modulus of an eigenvalue of \(C_B\) on \(J\) is at least a positive multiple of \(e^{\gamma n}\) on these nonempty bands. Thus the result requires a specific weighted transition despite an exponentially small ordinary overlap.

## proof

The multiplier \(\lambda/(1-\zeta\lambda)\) is comparable in modulus to \(\lambda\) on both spectra since \(b>0\). Equation (379.1) gives \(\widetilde P_D\delta_d=(I-\zeta\widetilde P_D)f\). The operator identity for zero resonance multiplicity follows by the same interior cancellation for any smooth incident density \(h\): the true charge \(q\) obeys \((R+ib E^*E)q=H_h\) throughout the material by zero extension of the total, so \(P_{\bar D}(T)(h+\zeta E q)=E q\). The distributional actions used here are smooth-kernel actions, equivalently by the identity for the multiplier as \(\widetilde P_D+\zeta \widetilde P_D(I-\zeta\widetilde P_D)^{-1}\widetilde P_D\).

For \(t\) large, (383.1) gives
\[
          \|C_A(1-Q_A(t))\delta_d\|_2\le C e^{-t}N(t).             \tag{384.3}
\]
Indeed sum over successive unit intervals above \(t\) with summands bounded by \(C e^{-t-j} N(t+j+1)\). This expansion also follows by testing the spectral series on smooth angular truncations, for which the same bound is uniform by the ball estimates of (383.3) with a common upper center at the origin. In detail the retained part through \(2L(t+j+1)\) has norm \(O(L(t+j+1))\) and the tail of any truncation obeys the same upper ball estimate as the full tail.

Take \(\alpha\) in (382.2) and write \(Q=Q_A(u+\alpha n)\). Since \(J\le 1-Q_B(u)\), we have \(\|JQ\|\le C e^{-a n}\) for some \(a>0\). This gives the first estimate of (384.1). Split the complement of \(R_u\) at \(Q\). On \(Q-R_u\) the output of \(C_A\) stays in \(Q\) and has norm on the atom at most \(C n e^{-u+\gamma n}\). On \(1-Q\) use (384.3). Thus
\[
  \|J C_A(1-R_u)\delta_d\|_2
     \le C n e^{-u}\big(e^{-(a-\gamma)n}+e^{-\alpha n}\big).
\]
The inverse on \(J\) has norm at most \(C e^{u+\beta n}\). Using \(C_A\delta_d=C_B\delta_d\) now proves (384.1) for \(\beta,\gamma>0\) smaller than \(\min(a,\alpha)/4\), after absorbing the polynomial loss. Proposition 383 supplies the bands for (384.2), and \(\|R_u\delta_d\|_2\le C n\) proves the operator lower bound. The eigenvalue ratio follows from the cutoffs. No estimate of the inverse by a uniform constant, or commutation of the different bodies' projectors, is used.

# Proposition 385. Exact realization of the spectral transfer by releasing two boundary traces

## statement

The exponential separation, optical unitarity, reciprocity, critical mass and full weighted transfer in Propositions 382–384 can hold simultaneously with equality for the actual unit atom when the outer comparison permits just a two-dimensional space of nonzero boundary values. More precisely take any original \(\bar A\subset B\) with \(B\) analytic and \(k^2<\lambda_1^D(B)\). Such examples exist at any given \(k,d\), by shrinking the bodies. Keep \(A\) hard. On \(\Gamma=\partial B\) there is a real lossless boundary relation with the following properties.

* Its negative FF4 operator \(C_*\) differs from the hard \(C_B\) by rank exactly two and is the same transform as in Proposition 384 of a positive injective operator \(P_*\) satisfying (379.1)'s two-sided comparison on \(B\).
* It obeys (382.1)–(382.2) with exponential decay for \(P_*\) in the outer position. Equations (383.1)–(384.2) hold with this replacement, for the true inner operator and prescribed atom.
* \(C_*\delta_d=C_A\delta_d\). The whole distributional equal-input space for \(C_*,C_A\) has complex dimension two. The outer trace for the prescribed plane is nonzero. Neither the modified operator nor the construction is a second original hard obstacle.

## proof

Use the real interior Dirichlet-to-Neumann maps \(\Lambda_B,\Lambda_W\) on \(\Gamma\), where \(W=B\setminus\bar A\) has zero trace on the inner wall. Both derivatives point out of \(B\). These problems are coercive on the zero-trace spaces by the assumption and zero extension, and the maps are symmetric. Moreover
\[
                    \langle t,(\Lambda_W-\Lambda_B)t\rangle>0
                     \quad(t\ne0).
\]
Indeed extend the \(W\)-solution by zero through \(A\) and subtract the free interior solution with the same trace. Its zero-trace difference has energy exactly the displayed form by the weak equation. If it vanishes, the free solution vanishes on \(A\) and hence everywhere.

Let \(Y:\mathbb C^2\to H^{1/2}(\Gamma)\) have columns the real and imaginary traces of the hard total \(U_A\) for the prescribed plane. They are real analytic on \(\Gamma\) by the separation, and independent: a real combination vanishing there would vanish on \(W\) by coercivity and on \(G_A\) by continuation, contrary to the plane at infinity. Put
\[
 M=Y^*(\Lambda_W-\Lambda_B)Y>0,\qquad K_0=YM^{-1}Y^*.
\]
For exterior trace \(t\) and derivative \(v\) in the same orientation impose
\[
          t\in\operatorname{Ran}Y,\qquad Y^*(v-\Lambda_W t)=0 ,
             \quad\text{equivalently}\quad t=K_0(v-\Lambda_B t).     \tag{385.1}
\]
The equivalence follows by substituting \(t=Yz\). The boundary flux is real in the Hermitian pairing and the bilinear Green pairing of any two such data vanishes. The given \(U_A\) satisfies this relation from the exterior by the actual equation in \(W\).

Write \(E_\Gamma\) for \(E\) on wall charges, and \(K\) for the trace of \(R+TE^*E\) there. For all large \(T\), \(K\) is real symmetric coercive by Proposition 379 with no resonance. Define
\[
           P_*=E_\Gamma(K+K_0)^{-1}E_\Gamma^* .
\]
The incident density \(h\) gives the exterior total \(H_h-S^+q\) with
\[
             (K+K_0-\zeta E_\Gamma^*E_\Gamma)q=E_\Gamma^*h .
\]
The left side is invertible by coercivity plus a compact perturbation: the imaginary part on a null vector gives \(E_\Gamma q=0\) and then coercivity forces zero. The trace of the total is \(K_0q\) and its exterior derivative minus the free interior derivative is \(q\), by the single-layer jump. This proves (385.1) and existence. Uniqueness follows by the zero imaginary boundary flux for an outgoing homogeneous solution and Rellich. Hence
\[
                     C_*=P_*(I-\zeta P_*)^{-1}.
\]
The real symmetric inverse commutes with conjugation on real space, so \(P_*\) commutes with \(h(\theta)\mapsto\overline{h(-\theta)}\). This gives FF4 reciprocity \(C_*(\theta,\phi)=C_*(-\phi,-\theta)\) by adjunction of the scalar transform. The multiplier of \(I-2ib C_*\) is \((1-\bar\zeta\lambda)/(1-\zeta\lambda)\) for \(\lambda\in\sigma(P_*)\), of modulus one. The resolvent identity for the two inverses with and without \(K_0\) gives the exact rank two difference for \(P_*,P_B\): \(E_\Gamma\) is injective by Rellich and interior nonresonance and \(E_\Gamma^*\) has dense range by duality. This rank remains two after the transform by multiplying on both sides by the invertible factors.

For any distributional incidence giving equality, the genuine total of \(A\) has trace in \(\operatorname{Ran}Y\) by Rellich. The trace map from these incidences is injective, since zero trace gives zero in \(W\), then in \(G_A\), then an outgoing entire incident field which must vanish. Conversely both real and imaginary fields of the prescribed total are attained by mathematical incidences. In fact
\(\overline{U_A}=H_{\delta_{-d}}-S^-\overline{q_A}
 = H_{\delta_{-d}+2ib E\overline{q_A}}-S^+\overline{q_A}\)
with \(S^-=\overline{S^+}\) in kernel notation. Their two traces span \(\operatorname{Ran}Y\) and both obey (385.1). Thus the dimension is exactly two and the original atom returns.

Finally boundedness and coercivity of \(K+K_0\) give the two-sided comparison as in Proposition 379 without interior modes. For a unit \(h\) in the low spectral subspace of \(P_*\), write \(\rho=(K+K_0)^{-1}E_\Gamma^*h\). Then
\(\|\rho\|_{H^{-1}}\le C e^{-s/2}\) and \(\|E_\Gamma\rho\|\le e^{-s}\).
In \(B\), \(H_h\) is the sum of \((R+TE^*E)\rho\) and the interior Dirichlet lift of \(K_0\rho\), by equality of trace and nonresonance. The first term satisfies (382.3) by the same analytic kernel tests. For the second, test \(e^{s/2}\rho\) against the interior lifts of the two analytic columns of \(Y\). Propositions 380–381 give \(\|Y^*\rho\|\le C e^{-s/2-cN(s)}\). The fixed lift estimate and interior regularity now give (382.1) on each \(V\Subset B\). All remaining product and transfer estimates use just these bounds, the two-sided comparison and exact equality for the prescribed atom.

The released trace has nonzero value as a function and the boundary relation uses two global integrals. In particular (385.1) cannot be identified with a pointwise sound-soft wall. It shows how a rank-two change of the hard exterior problem realizes even the weighted high-band constraints.
