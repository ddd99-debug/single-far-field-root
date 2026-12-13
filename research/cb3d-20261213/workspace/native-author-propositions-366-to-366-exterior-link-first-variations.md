# Proposition 366. Two exterior first variations with different real continuations at each physical link

## statement

Keep \(W\) and \(V\) of Proposition 364 in the actual exterior \(G_D\), and let \(z\ne0\) be regular with \(C=\{V=z\}\cap W\ne\varnothing\). Extend \(V\) by zero outside \(W\) for the next definition only. The form \(d\arg(V-z)\) has a gauge representative \(B\) smooth off \(C\), zero outside a compact subset of \(W\) and equal to \(d\theta\) in oriented normal tubes of \(C\). Here changing gauge means subtracting a differential of a single-valued real function vanishing near infinity.

For an auxiliary mathematical variation use the Dirichlet form of Proposition 365 with \(B\) on the **whole own exterior**, keeping the same incident plane and free outgoing condition outside a large sphere. Use its finite form energy condition locally at the link. Let \(F_t\) be its FF4 and \(F=F_D\) the original. There are smooth angular functions \(P_C,R_C\) such that in every fixed angular smooth norm
\[
                 F_t=F+|t| P_C+t R_C+o(|t|).
\]
Using the functional from the actual column
\[
                 \mathcal L(Y)=-Y(d)+\frac{ik}{8\pi^2}
                              \int_{S^2}Y(\omega)\overline{F(\omega)}\,d\omega ,
\]
one has
\[
           \mathcal L(P_C)=2\pi |z|^2 L(z),\qquad
           \mathcal L(R_C)=-4\pi H(z,0).                              \tag{366.1}
\]
In particular in the density-one small-value limit of Proposition 365 these quantities tend to zero and \(-2E\), respectively. Both \(P_C\) and \(R_C\) are nonzero even if the second scalar in (366.1) vanishes. For any finite family of distinct regular values with nonempty fibers, **all** the corresponding \(P_C,R_C\) are complex linearly independent. Their span has zero intersection with the FF4 space of outgoing fields regular throughout \(G_D\). This is a restriction on using an auxiliary circulation as an exact replacement of a regular exterior perturbation. The \(F_t\) with \(t\ne0\) are not assumed measured.

## proof

For the gauge use first the real small lift of \(\arg(1-V/z)\) where \(|V|\) is small, multiplied by a cutoff equal to one near zero and vanishing for \(|V|\ge |z|/2\). Subtract its differential. The resulting form is smooth off the link, with support compactly in \(W\), even when the original extension has an irregular zero frontier. Perform also the tube gauge of Proposition 365. In particular
\[
             \int B\cdot J_U=\int_W\eta_z\cdot J_U .
\]
For the first subtraction use the compact Lipschitz potential, for the second use small excised tubes as in that proposition.

Work on the own fluid inside a large sphere \(S\) and impose the exact free outgoing Dirichlet-to-Neumann map \(T\) on the scattered part. Write \(a_t(u,v)\) for
\[
    \int [(\nabla-it B)u\cdot\overline{(\nabla-it B)v}-k^2u\bar v]\,dx
                                    -\int_S (Tu)\bar v\,dS .
\]
The right side for the total \(u_t\) is \(\ell(v)=\int_S(\partial_n p-Tp)\bar v\,dS\), with outward sphere normal. Use the form completion of smooth functions zero near the link and the obstacle, free on \(S\), with squared norm the covariant energy plus the squared volume \(L^2\) norm. At \(t=0\) this is the ordinary \(H^1\) space with zero own-wall trace. We give details of the bounds needed as \(t\to0\).

The outgoing sphere map is bounded \(H^{1/2}\to H^{-1/2}\) and its real part is bounded above by a constant times the squared trace \(L^2\) norm, by its multipliers \(k(h_j^{(1)})'(ka)/h_j^{(1)}(ka)=-(j+1)/a+O(1)\) on a sphere of radius \(a\). These follow from separation, the Wronskian for the nonvanishing denominator and the leading spherical Neumann series as in Proposition 363 differentiated at the fixed radius. The form norm controls ordinary \(H^1\) uniformly by the tube inequality of Proposition 365. The trace bound with arbitrarily small coefficient on the gradient follows by integration on a fixed thin spherical collar. Thus adding a fixed sufficiently large multiple of the volume \(L^2\) form gives coercivity, and compactness into \(L^2\) gives the Fredholm alternative. A null solution has zero radiation by the imaginary part, hence vanishes off the link by exterior uniqueness and continuation in local gauges \(B=d\beta\). Indeed multiplication by \(e^{-it\beta}\) makes the equation free locally and the complement of the smooth link is connected. Inverses are uniformly bounded near zero: otherwise unit form-norm solutions with right sides tending to zero have a subsequence converging weakly in \(H^1\) and strongly in \(L^2\). Off the link the limit solves the ordinary homogeneous variational problem, and tests off the link suffice by the logarithmic cutoff of Proposition 365. Thus the limit is zero, violating the coercive estimate. This proves existence and the asserted uniform estimate.

Put \(\epsilon=|t|>0\), \(w=w_\epsilon\) with fixed small tube radius \(R\) as in Proposition 365. We claim
\[
                    \|u_t-w U\|_{\mathrm{form},t}=O(\epsilon).         \tag{366.2}
\]
For a unit form-norm test subtract \(a_0(U,v)=\ell(v)\) from \(a_t(wU,v)\). The term linear in \(t\) is \(O(\epsilon)\) by the polarized bound for \(b\) in Proposition 365, which applies here as well since \(B=0\) near \(S\). The ordinary zero-order term and the gradient term with \((w-1)\nabla U\) are \(O(\epsilon)\) by the \(L^2\) bound for \(w-1\). For the remaining terms
\[
       \int U\nabla w\cdot\nabla\bar v\,dx+
                    \epsilon^2\int |B|^2 w U\bar v\,dx
\]
the part outside the tubes is \(O(\epsilon^2)\). Inside, integrate the first term by parts. The rim \(r=R\) costs \(O(\epsilon)\) by the fixed trace bound, and the singular coefficient cancels since
\[
      \Delta w=\epsilon^2 w/r^2+O(\epsilon w/r),\qquad
      |B|^2=1/r^2+O(1/r).
\]
The first follows from the radial volume factor \(r(1+O(r))\) with smooth remainder and unit radial distance gradient, the second from the normal metric. The term differentiating \(U\) costs the same \(O(\epsilon/r)\) pointwise coefficient. These remainders are \(O(\epsilon)\) in \(L^{6/5}\), giving the claim by the ordinary \(L^6\) bound. The integration is first on tests avoiding the center curves, then by form continuity. Apply the uniform inverse to finish (366.2).

For \(t=\sigma\epsilon\) let \(v_\sigma\) be any subsequential limit of \((u_t-U)/\epsilon\) weakly in \(H^1\) off the tubes on every compact set avoiding \(C\), including the two physical boundary traces in the variational sense. By (366.2) it exists with
\[
       v_\sigma=g U+v_\sigma^0,\qquad
       g={\bf1}_{r<R}\log(r/R)\ \text{in the tubes, zero elsewhere},
                  \qquad v_\sigma^0\in H^1 .
\]
Here \(v_\sigma^0\) is a weak limit of \((u_t-wU)/\epsilon\), and the logarithm follows by differentiating \(w\) off \(C\). These limits have outgoing free extensions at the outer sphere and zero own-wall values. On a local chart off \(C\) with \(B=d\beta\), the difference
\[
                        v_\sigma-i\sigma\beta U
\]
is a free homogeneous Helmholtz solution, by differentiating \(e^{-it\beta}u_t\) weakly. Thus the difference of any two limits for a fixed sign is an \(H^1\) outgoing ordinary solution across the link as well by removability with the logarithmic cutoff, and zero by exterior uniqueness. The limit is unique. The outgoing coefficient converges in every fixed smooth norm by the free representation on \(S\): the trace converges weakly in \(H^{1/2}\), the normal trace is its image under \(T\), and testing against the smooth plane kernels with any fixed number of angular derivatives is compact. Define \(P_C,R_C\) by the half-sum and half-difference of the outgoing coefficients of \(v_+,v_-\).

For the scalar extraction,
\[
 \begin{split}
 \mathcal L(F_t-F)
 &=\int_S\left(\partial_n(u_t-U)\bar U-(u_t-U)\partial_n\bar U\right)dS\\
 &=a_t(u_t,wU)-a_0(u_t,U).
 \end{split}
\]
Indeed the free Green pairing with \(\bar p\) gives minus the forward FF4 by the exterior representation. Pairing with \(\bar s_D\) gives \(2ik/(16\pi^2)\) times the angular inner product by radiation. The variational equality uses \(w=1\) near \(S\) and the unperturbed equation for \(U\) in the second term. Replacing \(u_t\) in this difference by \(wU\) costs \(O(\epsilon^2)\): for \(v=u_t-wU\) the functional \(a_t(v,wU)-a_0(v,U)\) is bounded by \(C\epsilon\|v\|_{\mathrm{form},t}\) by the conjugate of the residual estimate above. The sphere terms cancel since \(w=1\) there. Now
\[
  a_t(wU,wU)-a_0(wU,U)
    =\int \big(|\nabla((w-1)U)|^2-k^2|(w-1)U|^2\big)dx
               +t^2\int |B|^2|wU|^2dx-2t b(wU).
\]
The missing ordinary cross term is zero by \(a_0(U,(w-1)U)=0\). The two positive costs to first order are each \(\pi\epsilon\int_C|U|^2 ds\) by the calculation of Proposition 365. The linear term uses \(b(wU)\to\int B\cdot J_U\). This proves (366.1).

Finally the half-sum field is single-valued and free off \(C\), with \(gU\) plus an \(H^1\) remainder. It has no extension in \(H^1\) through any open arc of the link since \(U=zh\ne0\) there and the gradient of the logarithm has divergent local squared integral. The half-difference has a free analytic continuation from the end along paths in \(G_D\setminus C\) by subtracting \(i\beta U\) with the local primitive continued from zero. Around a positive meridian its free germ changes by \(-2\pi i U\), by the exact period of \(B\). In a linear relation modulo free outgoing fields regular in \(G_D\), Rellich gives the corresponding identity of germs at the end. A small meridian of each link in turn, reached by a path avoiding the finite disjoint union and followed by the reverse path, kills its half-difference coefficient. The linking period for all other links is zero there. The half-sum coefficients then vanish by the separate nonremovable logarithms and connected continuation. The monodromy argument extends the principle of native 71-JWX17 from an aperture with boundary on a material wall to this interior-link variation. No conclusion about equality at a nonzero circulation is drawn from equality at zero.
