# Full linear expansion and smoothness of every annihilator

This note treats the smooth seed and the whole linear operator for the real and reflected folds of **sp3-kelvin.md**. We use the complete reflected formula, including the radial term (K1). The short-arc hypotheses, paired supports, and transversality are those of that note and **sp3-cross.md**. The conclusions also hold for any finite list of such observation circles when all other interactions are separated or satisfy the same transverse hypotheses. All assertions are at a fixed frequency. The estimates are locally uniform in families with uniform smooth bounds, positive chart and speed margins, and bounded fixed-domain outgoing inverses in the required norms.

## 1. Two choices of boundary amplitudes

On the true fixed smooth body let \(u_b\) be the **outgoing** Helmholtz solution with the sum of the Dirichlet data
\[
      z^2\chi_i(z)\gamma_i(s)\,B_i(s,z)
                   (e^{-z^4 D_s^2}b_i)(s)                        \tag{L1}
\]
on the mutually disjoint active collars, zero elsewhere. The factors \(B_i\) are arbitrary smooth complex functions there. The following choices will be used:

* For real shape controls \(b_i\), use \(B_i=(\nu_0\cdot n_i)\partial_{\nu_0}u_0\) evaluated on the wall, with \(u_0\) the actual total plane-wave solution, as in (S3).
* For an auxiliary independent complex Dirichlet input use \(B_i=1\), \(b_i\) complex. This input need not be a shape derivative.

Let \(\mathcal L b\) be the angular observation of this field including (R8) and (K1) in the interior of the ball. In the first case this is the derivative of the true continued observation. Indeed exterior differentiation gives (L1) by (S3), the central sphere is fixed, and all evaluated paths are exterior up to their indicated boundary contacts. At those contacts the moving graph still fixes the point. The estimates (C8)–(C9) and (K3) justify differentiation under the angular and radial integrals, so no new endpoint density is needed. In the auxiliary case the formula means direct application of the same linear continuation and observation formulas. The auxiliary datum vanishes on the central sphere. The expansion uses only the smooth evaluation paths in the closure of the exterior; it does not require an unrestricted continuation through other walls. The same proof at zero frequency uses the decaying Laplace solution and the zero Volterra kernel. For the fixed-body estimates at zero one can use the exact spherical exterior boundary operator with eigenvalues \(-(\ell+1)/R_{\rm out}\) on harmonics of degree \(\ell\), at an outer radius \(R_{\rm out}\). Its negative boundary form plus the interior gradient energy is coercive for zero physical Dirichlet trace by the Poincaré inequality on the truncated domain. This gives the bounded fixed inverse, followed by the same local Schauder estimates.

Use, provisionally, complex-linear input and one complex-valued scalar output. For each designated input and output circle write \(\kappa=2\pi n/l\) for nonzero Fourier frequency, \(\lambda=|\kappa|,\ \epsilon=\lambda^{-1/2},\ \varsigma=\operatorname{sign}\kappa\). For every integer \(N\ge0\) the designated block of \(\mathcal L\) on a unit Fourier mode is
\[
 e^{i\kappa s}\left\{\sum_{j=0}^N \lambda^{-(3+j)/2}
           c_{j,\varsigma}(s) + E_{\kappa,N}(s)\right\},
 \qquad
 \|E_{\kappa,N}\|_{C^a}\le C_{a,N}\lambda^{-(4+N)/2}              \tag{L2}
\]
for every fixed integer \(a\ge0\). The coefficients are smooth and independent of \(N\) once included. Every separated or purely transverse block, including a block between different circles, has output \(O(\lambda^{-M})\) in every \(C^a\) norm for every fixed \(M\). If several terms feed one block they are added. The frequency-zero term is smooth and of finite rank.

## 2. Endpoint expansion and leading column

Use the WKB construction (S3)–(S5) with \(B\) there replaced by \(\gamma_i B_i\). In every desired finite number of derivatives, the true full solution differs from (S5) by \(O(\lambda^{-M})\) for any prescribed \(M\), by taking the construction to sufficiently high order. This is a compact-patch estimate up to the smooth physical wall. The scaled amplitudes have the form
\[
       V_j(s,Z,T)=e^{-Z^4-p(s)T}
                 P_{j,\varsigma}(s,Z,T),\qquad
       P_0=\gamma_i(s) B_i(s,0) Z^2 ,
\]
with \(P_j\) polynomial in \(Z,T\) and smooth in \(s\), and \(p=\sqrt{g^{ss}}\) for the designated physical sheet. For a designated endpoint, (S6) gives the expansion of that term of (L2) in the target coordinates. In particular
\[
       c_{0,+}=c_{0,-}=
       w(s,0)\gamma_i(s)B_i(s,0)
          \int_{\mathbb R} Z^2 e^{-Z^4-p(s) A_i(s,0)Z^2}\,dZ.    \tag{L3}
\]
Here \(w\) is the smooth angular weight including the endpoint multiplier, \(w=\cos\phi\) on the high physical branch and \(w=-e^\sigma\cos\phi\) on the low branch, with \(\sigma=\log(R/|Y-O|)\). In target arclength and target azimuth coordinates \(p=1\) or \(q\), respectively. Include any additional fixed smooth angular weight or Jacobian in \(w\). There is no \(K\) term of the same order, as shown below.

## 3. The low designated radial integral to all orders

Use \(\ell\ge0\) for the logarithmic radial integration variable called \(\lambda\) in (K1). Near a designated low contact the physical evaluation point \(X_\ell\) of (K1) has old chart coordinates \((s_1,z_1,g)\). Smoothness and the positive outward normal speed give smooth functions \(\beta_a\) such that
\[
   s_1=s+\ell\beta_1(s,z,\ell),\qquad z_1=z+\ell\beta_2(s,z,\ell),
   \qquad g=\ell\beta_3(s,z,\ell),\quad\beta_3\ge c>0 .
\]
The upper integration limit \(\sigma(s,z)\) is uniformly positive there. Localize with smooth cutoffs to small \(z,\ell\) and take \(z=\epsilon Z,\ \ell=\epsilon^2 v,\ v\ge0\). Suppress the arguments \((s,\epsilon Z,\epsilon^2 v)\) of the \(\beta_a\). The carrier divided by \(e^{i\kappa s}\) and the two scaled arguments for (S5) are exactly
\[
 e^{i\varsigma v\beta_1},\qquad
 Z_1=Z+\epsilon v\beta_2,\qquad
 T_1=Z_1^2 A_i(s_1,z_1)+v\beta_3.                               \tag{L4}
\]
In particular \(T_1\ge c'(Z^2+v)\), since \(\epsilon^2v\) is bounded and \(Z^2\le 2Z_1^2+C\epsilon^2v^2\). After removing the original carrier the total scale from the amplitude and the two integrations is
\[
                      \epsilon^2\epsilon\epsilon^2=\epsilon^5 .
\]
Writing \(W\) for all smooth integration factors, including \(-e^{\sigma-\ell/2}K(\sigma,\sigma-\ell)\), the angular weight and local cutoffs, the remaining integral for amplitude number \(j\) is
\[
 \epsilon^j\int_{\mathbb R}\int_0^\infty
 W(s,\epsilon Z,\epsilon^2 v)\,e^{i\varsigma v\beta_1}
                  V_j(s_1,Z_1,T_1)\,dv\,dZ .                    \tag{L5}
\]
The cutoff of (S5) may be included in \(W\). Extend the localized formula by zero off the smooth coordinate support. All prescribed finite numbers of derivatives in \(s,\epsilon\) of the integrand without \(\epsilon^j\) are bounded by \(C(1+|Z|+v)^M e^{-c'(Z^2+v)}\), with constants and a smaller \(c'>0\) depending on the orders. This follows by polynomial differentiation of (L4), the smooth bounded coefficients on the support and the positive lower bound for \(p\). Each cutoff has a margin to the edge of its chart; the derivatives of cutoffs satisfy the same bound. Taylor's formula at \(\epsilon=0\), integrated with that bound, gives a full expansion with \(C^a\) remainders and first overall power \(\epsilon^5\). For the common weight above the first radial contribution to \(c_{2,\varsigma}\), alone, is
\[
          c_0(s)\,
          \frac{K(\sigma(s,0),\sigma(s,0))}
               {p(s)\beta_3(s,0,0)-i\varsigma\beta_1(s,0,0)} .    \tag{L6}
\]
This follows by performing the \(v\)-integral in the leading term. Other endpoint terms of order \(\epsilon^5\) have to be added as well. The true-solution error from (S5) is arbitrarily small in each prescribed derivative norm before the integrations, with enough powers reserved for removing the carrier. This justifies (L2) for the designated radial term at all orders.

## 4. Transverse endpoint and radial terms

At each transverse observation, write \(v_0\) for the other output coordinate and use the designated \(s\) in place of the other integration angle, as in (C1). For a radial term at small \(\ell\) do this **at fixed \(\ell\)**, which is legitimate by the transverse margin in **sp3-kelvin.md** §3. The carrier in (S5) is then exactly \(e^{i\kappa s}\). The arguments of its amplitudes are
\[
   Z_1=\sqrt\lambda\, z(s,v_0,\ell),\qquad
   T_1=\lambda\, t(s,v_0,\ell),\qquad
   t=g+z^2 A_i(s,z)\ge0 .
\]
For an endpoint omit \(\ell\). At fixed \(\ell\), smooth nonnegativity of \(t\) gives \(|\partial_{s,v_0}t|\le C\sqrt t\) on the smaller coordinate rectangles, uniformly in \(\ell\). Hence a first derivative of \(T_1\) costs \(O(\sqrt\lambda\sqrt{T_1})\); a derivative of order \(j\ge2\) costs \(O(\lambda)\), bounded by \(O(\lambda^{j/2})\) for \(\lambda\ge1\). All positive derivatives of \(Z_1\) cost \(O(\sqrt\lambda)\). With the exponential decay in \(Z_1,T_1\), the full amplitude after removal of the carrier thus has derivatives of total order \(j\) in \(s,v_0\) bounded by \(C_j\lambda^{j/2}\). This estimate includes the smooth Jacobian and weights. Integrate by parts \(h\) times in \(s\) against the carrier with compact chart cutoffs. After \(a\) derivatives in \(v_0\) one gets \(O(\lambda^{(a-h)/2})\) uniformly also in the short \(\ell\) interval. Take \(h\) arbitrarily large. The expansion remainder before these manipulations may instead be estimated directly in the original variables by the fixed-domain bound for (S5).

Contributions separated from all active arcs, including the rest of the radial paths, have arbitrarily small amplitude by (S5), since at least one of the coordinate distances \(|z|,t\) is bounded below on its support there. At a fixed spherical transition use both one-sided formulas: they agree smoothly for their combined field by the source-free local continuation on the fixed spherical patch. At any fixed finite order the decay estimates follow from the bounded interval formulas and the high-order physical-field estimates. This completes (L2), with all secondary terms accounted for.

## 5. Operator estimates on the entire Sobolev scale

For a real observation split the scalar complex operator into two real outputs on real inputs and complexify *that* operator for Fourier estimates. Thus at frequency sign \(\varsigma\) the two coefficients coming from \(c_{j,\varsigma}\) are
\[
 \frac{c_{j,\varsigma}+\overline{c_{j,-\varsigma}}}{2},
 \qquad
 \frac{c_{j,\varsigma}-\overline{c_{j,-\varsigma}}}{2i}.
\]
This uses the negative-frequency test for the conjugate operator. By (L3) its principal column is simply the real and imaginary parts of \(c_0\). For complex Dirichlet inputs and a complex output one may use (L2) directly over \(\mathbb C\).

Let \(D_s=-i\partial_s\), \(\Pi_\pm\) the positive and negative Fourier projections, omitting zero. For each designated block, (L2) is the operator expansion
\[
 \mathcal L=\sum_{j=0}^N\sum_{\varsigma=\pm}
      c_{j,\varsigma}(s)\Pi_\varsigma |D_s|^{-(3+j)/2}
                        +R_N,\qquad
 R_N:H^u\longrightarrow H^{u+(4+N)/2}\quad(u\in\mathbb R).       \tag{L7}
\]
Here and below use either the complex or the corresponding real coefficients. To verify the remainder statement, the Fourier matrix entries of \(R_N\) have bounds
\[
       |(R_N)_{mn}|\le C_{a,N}\langle n\rangle^{-(4+N)/2}
                                        \langle m-n\rangle^{-a}
\]
for arbitrary \(a\), by taking Fourier coefficients of \(E_{\kappa,N}\). The zero mode is a smooth finite-rank column. Conjugate the matrix by the two Sobolev weights; the extra ratio \((\langle m\rangle/\langle n\rangle)^{u+(4+N)/2}\) grows at most polynomially in \(\langle m-n\rangle\). Summation of both row and column bounds for sufficiently large \(a\) proves (L7). A separated or purely transverse block has frequency matrix decaying arbitrarily fast in both indices by §4, including for unequal circles. By duality every remainder adjoint gains the same number of derivatives on the whole Sobolev scale. Formula (L7) is an operator expansion to arbitrary order without requiring a symbol-class theorem for nonsmooth domains.

Replacing a designated input \(b\) by a fixed smooth matrix times \(b\) on its circle preserves this expansion with the appropriate compositional coefficients. To see it for the explicit multiplier terms, expand the matrix in Fourier modes \(\ell\) and apply the multiplier at \(n+\ell\). For \(|\ell|\le |n|/2\) Taylor expand the one-sided power about \(n\), gaining \(j\) inverse powers for \(j\) derivatives and multiplying by \(\ell^j\). These sums reconstruct smooth derivatives of the matrix. For \(|\ell|>|n|/2\) its rapidly decreasing Fourier coefficients absorb every fixed number of powers, including after differentiating the residual amplitude in \(s\); the omitted zero mode of the power is harmless. Expanding further than any prescribed truncation gives the same remainder orders for those terms. For the true remainder one may take (L2) to arbitrarily high order first, or use (L7) and smooth multiplication at the required Sobolev levels. The principal matrix is multiplied pointwise by the input matrix. This covers antisymmetric mirror combinations and local smooth real right frames.

## 6. Smoothness of the annihilator in a little Hölder dual

Use \(\Lambda=(1+D_s^2)^{1/2}\) blockwise. Let \(Q\) be the full principal matrix from (L3), after the intended real or complex choices. Assume full row rank at every point of every output block. This is the real two-row condition for physical controls, or the complex one-row condition for independent complex amplitudes. In the auxiliary case any nonzero weighted active column at each point suffices. Set \(B=Q^*(QQ^*)^{-1}\) with the transpose for real matrices, and \(P=B\Lambda^{3/2}\). Smooth input combinations can be included in \(Q\) as above. We have
\[
 \mathcal L=Q\Lambda^{-3/2}+K_2,\qquad
 K_2:H^u\to H^{u+2},\qquad
 \mathcal L P=I+R,\quad R:H^u\to H^{u+1/2}\quad(u\in\mathbb R).
                                                                    \tag{L8}
\]
The first claim follows from \(N=0\) in (L7) and the order \(-7/2\) difference of the two leading multipliers. For the second, the commutator
\(\Lambda^{-3/2} B\Lambda^{3/2}-B\) gains one full derivative. Its \((m,n)\) entry is the corresponding Fourier coefficient of \(B\) at \(m-n\) times \((\langle\kappa_n\rangle/\langle\kappa_m\rangle)^{3/2}-1\). For \(|m-n|\le |n|/2\) this last factor is \(O(|m-n|/\langle n\rangle)\); otherwise it is bounded by a polynomial in \(\langle m-n\rangle\) and the arbitrarily rapid decay of \(B\)'s coefficients gives the extra power of \(\langle n\rangle^{-1}\). Apply the same weighted matrix estimate as in (L7). The contribution \(K_2P\) gains a half derivative. In particular \(R^*:H^u\to H^{u+1/2}\) for all real \(u\), using duality at \(-u-1/2\).

Let \(b>0\) be a nonintegral Hölder exponent and \(\eta\) a continuous linear functional on the output little Hölder space \(h^b\) annihilating \(\mathcal L\) on smooth controls. It suffices that the smooth controls appearing in \(P\) are among the allowed tests. By density its restriction to smooth functions determines it. By the circle Sobolev embedding \(H^t\hookrightarrow h^b\) for \(t>b+1/2\) (use a slightly higher nonintegral Hölder exponent and smooth approximation), this restriction belongs to \(H^{-t}\). Testing on \(Pf\) for smooth \(f\) gives distributionally
\[
                              \eta=-R^*\eta .
\]
Iteration of (L8) puts it in every Sobolev space, hence \(C^\infty\). It represents the original functional by integration with that smooth density, using smooth density in \(h^b\). The same conclusion holds for a continuous real-linear functional in the complex-control case by working over the underlying real spaces, or recovering the associated complex-linear functional by \(\eta_{\mathbb C}(f)=\eta(f)-i\eta(if)\).

There is also a useful augmented version. Suppose finitely many scalar rows \(Jb\) are appended whose restrictions to the designated smooth controls are smooth densities in \(s\). This holds for values and fixed finite jets of the differentiated field at fixed points separated from the changing arcs, including on unchanged smooth wall patches, by (S5) and the arbitrary-power bounds in §4. Finite smooth control columns may also be appended. For an annihilator \((\eta,\zeta)\) of the augmented operator, tests in the original smooth controls give \(\eta=-R^*\eta-(JP)^*\zeta\). The last term is smooth, so the same conclusion holds. No attainment of full row rank or vanishing of the actual finite-dimensional cokernel is inferred from regularity.

