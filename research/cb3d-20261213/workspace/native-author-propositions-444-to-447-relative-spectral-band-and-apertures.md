# Proposition 444. At fixed frequency the relative angular spectrum omits at most the room multiplicity from a whole polynomial band

## statement

Take one original solid \(A\) and an enclosing compact filled region \(K\) with bounded Lipschitz interior, connected exterior \(E\), and \(\bar A\subset K\). Require
\(Q=G_A\setminus\bar E\ne\emptyset\), and a smooth open face of \(\partial E\) in \(G_A\). No separation elsewhere is required. In particular, under an original match one can take \(E\) the unbounded joint fluid and choose either side having a nonempty \(Q\). Let \(m\) be the full Dirichlet multiplicity of \(k^2\) on \(H^1_0(Q)\). Fix the original \(k\). Use the relative unitary on the usual sphere area space
\[
    R=S_K^*S_A,\qquad S_j=I+ic F_j,\qquad c=k/(8\pi^2).
\]
For a sufficiently large fixed \(\gamma>0\) put
\[
  L=(R-R^*)/(2i)+\gamma(R-I)^*(R-I),\qquad
  P_s={\bf1}_{[e^{-s},\infty)}(L).
\]
Then \(L\ge0\) and its nullspace is exactly the coincidence space, also on distributions. Thus \(P_s\) consists of genuine nonidentity relative eigenchannels. With \(2n\log n=s\), \(s\) large, write \(\Pi_j\) for the spherical harmonic projection through degree \(j\). There are constants \(C,C'>0\) and positive contractions \(D_s\) of rank at most \(m\) supported in the lower band \(j_-=\lfloor n-C n/\log n\rfloor\) such that
\[
 \left\|\Pi_{j_-}(I-P_s)\Pi_{j_-}-D_s\right\|\le e^{-n},
 \qquad
 \|(I-\Pi_{j_+})P_s\|_{L^2\to C^r}\le C_r e^{-n},
 \quad j_+=\lceil n+C n/\log n\rceil .                            \tag{444.1}
\]
Here \(r\) is any fixed nonnegative integer. With the same \(D_s\), for all fixed derivative orders \(a,b\),
\[
 \sup_{\omega,\eta}
 \big|\nabla_\omega^a\nabla_\eta^b
 [P_s-\Pi_{\lfloor n\rfloor}+D_s](\omega,\eta)\big|
       \le C'_{a,b}\,n^{2+a+b}/\sqrt{\log n}.                        \tag{444.2}
\]
All operators in this formula have smooth kernels. It concerns fixed-frequency spectra on a proposed geometry, without prescribing any agreement for another incidence.

## proof

Here are the field estimates with the sign convention for the relative operator. Work on a fixed large ball \(H\) with an exterior collar around \(K\). For an angular input \(g\) write \(Wg\) for the difference of the two genuine totals on \(H\), in order \(A,K\), each extended by zero in its own material. Let \(M\) consist of the Dirichlet modes of \(Q\) extended by zero, and \(X\) denote \(L^2(H)\) projection onto \(M\). Thus \(Wg=U_A^g\) on \(Q\), including every hidden part in the filled comparison. With \(\Lambda\) the outgoing Dirichlet to Neumann map on the sphere and \(h=(F_A-F_K)g\), put
\[
 {\cal B}(w)=\int_H(|\nabla w|^2-k^2|w|^2)
                  -\Re\langle w,\Lambda w\rangle_{\partial H}.
\]
In the inner product linear in the second argument, Green's formula gives
\[
 \langle g,Lg\rangle
     = c[{\cal B}(Wg)+\gamma c\|h\|_2^2],\qquad
 {\cal B}(Wg)={\cal B}((I-X)Wg).
\]
Indeed \((\Delta+k^2)Wg=q_A-q_K\) with the genuine conormals into the fluids as surface distributions. Testing against \(Wg\) in the energy form gives the real part of the pairing of \(q_K\) with \(U_A^g\) on the enclosure. Testing the second Green identity with the two totals gives this real part as \(\Re\langle S_Ag,h\rangle=\Re\langle S_Kg,h\rangle\). Equivalently at the outer sphere the difference wave is outgoing and the outgoing coefficient of \(U_A^g\) is \(2\pi S_Ag/(ik)\) in the \(1/r\) convention. The mixed boundary Wronskian there gives the same factor one for the \(h/(4\pi)\) coefficient. This computation can first use smooth densities and then continuity. The mode cross term vanishes by the weak Helmholtz equation on \(Q\), and the mode self energy is zero.

For \(y=(I-X)Wg\) one has
\[
        \|y\|_{H^1(H)}^2\le C\langle g,Lg\rangle,\qquad
        \langle g,Lg\rangle\le C\|Wg\|_{H^1(H)}^2.                 \tag{444.3}
\]
To see the first bound, otherwise take norm-one such \(y\) with
\({\cal B}(y)+j\|h\|_2^2<1/j\) for unbounded integers \(j\). The real part of the spherical exterior map is nonpositive, as follows from the decreasing squared radial Hankel modulus. Thus \(h\to0\). On a subsequence \(y\) has a weak \(H^1\), strong \(L^2\) limit. In \(E\) the limit is outgoing with zero pattern by continuity of the exterior sphere solution in the boundary trace. Hence it vanishes there. It also vanishes in \(A\), belongs on \(Q\) to \(H^1_0(Q)\), and solves the homogeneous equation there. For the zero-trace assertion, vanishing in each of the Lipschitz regions \(E,A\) gives zero quasi-continuous values quasi-everywhere on both closures by zero-trace approximation, hence quasi-everywhere off \(Q\) after extension outside the ball. This gives the Dirichlet space even at coinciding faces. The limit is therefore in \(M\) and orthogonal to \(M\). The zero limit contradicts the energy inequality for the norm-one sequence. Increase \(\gamma\) to obtain strict coercivity and the second bound follows from the trace and exterior solution estimates. These are the fixed-\(k\) estimates of native 41-radical, including the filled comparison. For a genuine original match the exposed-boundary alternative of references 27 and 93 gives the stated Lipschitz enclosure and, for a nonempty \(Q\), a separating open face inside \(G_A\).

All form identities extend to distributions since the incident-to-local-field maps are smooth in the incidence variable. A null vector of \(L\) has \(Wg\in M\) by (444.3), so \(h=0\). Conversely \(h=0\) gives \(Rg=g\), also \(R^*g=g\), proving the assertion.

We recall two estimates needed for \(W\). For a degree-\(l\) block \(g_l\) and for a polynomial \(g\) through degree \(J\),
\[
 \|Wg_l\|_{H^1(H)}\le e^{-l\log l+C_0(l+1)}\|g_l\|_2,\qquad
 \|H_g\|_{H^2(H)}\le e^{C_0(J+1)}\|Wg\|_{H^1(H)},                 \tag{444.4}
\]
where \(H_g\) is the regular incident superposition. The first follows from the spherical Bessel series on a larger ball and the bounded Dirichlet solution operators. For the second use a fixed interior ball in \(Q\), where \(Wg=U_A^g\), and a fixed chain of balls through the connected \(G_A\) to a free annulus in \(H\) enclosing \(K\). Three-ball interpolation gives the annular norm bounded by
\(C\|Wg\|^\alpha\|H_g\|_{H^2(H)}^{1-\alpha}\)
for some fixed \(\alpha>0\), by the bounded physical solution map. On the annulus, recover the regular coefficients of \(U_A^g\) by taking value and radial derivative on an intermediate sphere. The determinant of \(j_l(kr),h_l^{(1)}(kr)\) there with their radial derivatives is \(i/(kr^2)\). The Hankel and derivative cost at most \(e^{C(l+1)}(2l-1)!!\), whereas the regular function in \(H^2(H)\) costs at most \(e^{C(l+1)}/(2l+1)!!\) by the power series and interior estimates. Thus recovering \(H_g\) costs at most \(e^{C(J+1)}\) times the annular norm, giving (444.4) after division. Also the regular expansion on a small ball about the harmonic origin, taken inside \(H\), gives
\[
 \|\Pi_j g\|_2\le e^{j\log j+C_1(j+1)}\|H_g\|_{L^2(H)} .
\]
Indeed the leading power of \(j_l\) bounds it below up to a constant on a fixed small annulus.

By (444.3–4), \(\|P_s g_l\|\le e^{s/2-l\log l+C_2(l+1)}\|g_l\|\). Take adjoints and sum the upper tail, using the addition theorem and its differentiated bounds \(C_r(l+1)^{r+1/2}\) on evaluation of a unit block. This proves the second estimate in (444.1) with any fixed exponential margin by increasing \(C\). For \(v\in\operatorname{ran}(I-P_s)\) of unit norm with \(XWv=0\), (444.3) gives \(\|Wv\|\le C_3 e^{-s/2}\). Truncate \(v\) through \(j_+\), preserving this bound by (444.4). The second estimate in (444.4) and the last small-ball inequality now give
\[
                   \|\Pi_{j_-}v\|\le e^{-2n}
\]
for \(C\) sufficiently large, since \(n\log n-j_-\log j_-\ge (C-o(1))n\). In the small spectral space split off the orthogonal complement of the condition \(XWv=0\). Its dimension is at most \(m\). Compress its orthogonal projection to the lower band to define \(D_s\). The remaining compression has norm at most \(e^{-4n}\).

Finally, the norm of derivative evaluation on the whole band through \(j_+\) is \(O(n^{1+r})\), and on \(j_-<l\le j_+\) is \(O(n^{1+r}/\sqrt{\log n})\), by the same addition bounds. Apply these to either variable of the compressed kernels. The block above \(j_+\) is exponentially small in derivative evaluation on \(\operatorname{ran}P_s\) by (444.1). Each term with a middle-band factor satisfies the stated error by Cauchy–Schwarz, while the lower square block uses the first part of (444.1). This proves (444.2).

# Proposition 445. The fixed-frequency tail measures the full incident distribution, including its regular correction

## statement

Use Proposition 444 and write \(T_s=I-P_s\). Let \(\mu_1,\ldots,\mu_l\) be finite complex angular measures with \(R\mu_i=\mu_i\). Suppose their vectors of atomic coefficients are orthonormal in \(\ell^2(S^2)\). Then \(l\le m\). For every \(r>1\), in quadratic forms on \(H^r(S^2)\),
\[
       \frac{n^2}{4\pi} T_s\ \ge\
           \sum_{i=1}^l\mu_i\mu_i^* -o(1)I_{H^r}.                   \tag{445.1}
\]
If \(l=m\), one has convergence
\[
       \frac{n^2}{4\pi} T_s\longrightarrow
                     \sum_{i=1}^m\mu_i\mu_i^*
            \qquad\text{in }{\cal L}(H^r,H^{-r}).                  \tag{445.2}
\]
The rank-one expressions pair distributions with smooth tests using the area-space convention. Convergence distinguishes one single atom from a single atom with a nonzero smooth correction, provided the atomic coordinate is specified and the full atomic rank holds.

For an original match there are always two such measures,
\[
       \mu_+=\delta_d,\qquad
       \mu_-=\delta_{-d}+J(ic F),\qquad
                Jv(\omega)=\overline{v(-\omega)} .
\]
Here \(F\) is the common FF4. Thus at \(m=2\) there are no identity eigenchannels in \(L^2\), and for every smooth test \(h\)
\[
 \lim_{s\to\infty}\frac{n^2}{4\pi}
       \sum_{0<\lambda_\alpha<e^{-s}}
                |\langle g_\alpha,h\rangle|^2
          = |h(d)|^2+|\langle\delta_{-d}+J(ic F),h\rangle|^2,       \tag{445.3}
\]
where the \(g_\alpha\) form an orthonormal basis of the nonidentity channels and \(\lambda_\alpha\) are their eigenvalues for \(L\). Every individual \(g_\alpha(d)\) is zero. The formula uses only the one physical column on the right.

## proof

For any matched distribution \(\mu\), \(W\mu\in M\), and this map on the matched space is injective. If it vanishes then the true \(A\)-total vanishes in the open \(Q\) and hence throughout the connected own exterior. The entire incident would be radiating, hence zero, and the angular distribution is zero by Fourier injectivity. This proves the dimension bound. The two displayed original measures follow from conjugating the true total, which replaces the incoming angular profile \(g\) by \(JS_A g\). This follows also by subtracting the incoming spherical wave of the outgoing pattern from the conjugated scattered field via the plane-wave integral of the sine kernel. The same prescription on the enclosure gives the identical input and output. If \(l=m\), no independent matched distribution exists, and no nonzero combination of the \(\mu_i\) is in \(L^2\).

Write \(c_n=n/\sqrt{4\pi}\). The vectors \(v_i=c_n^{-1} T_s\Pi_{j_+}\mu_i\) are asymptotically orthonormal. In fact \(P_s\mu_i=0\) by testing against eigenvectors of nonzero eigenvalue. Consequently
\(\|P_s\Pi_{j_+}\mu_i\|_2\le C e^{-n}\|\mu_i\|_{\rm TV}\) by the adjoint of (444.1) for \(r=0\). The normalized inner products of the truncated measures converge to those of the atomic parts by the addition-kernel argument of Proposition 194. Also \(c_n v_i\to\mu_i\) in \(H^{-r}\), by the convergent spherical harmonic expansions there. Since the projection onto their span is bounded above by \(T_s\), taking its exact inverse Gram matrix gives (445.1).

Suppose now \(l=m\). For any \(v=T_s v\) of norm at most one, write uniquely \(XWv=\sum b_i W\mu_i\). The coefficients are bounded uniformly by finite dimensionality. Apply (444.3) to \(v\). It gives
\(\|W(v-\sum b_i\mu_i)\|_{H^1}\le C e^{-s/2}\).
The truncation and inversion proof of Proposition 444 applies to \(v-\sum b_i\mu_i\), since the added measures cost at most \(C(l'+1)^{1/2}\) on harmonic block \(l'\). Thus, increasing the band margin constant if needed,
\[
                \|\Pi_{j_-}(v-\textstyle\sum b_i\mu_i)\|_2
                                    \le e^{-n}.
\]
The lower-band atomic Gram limit gives \(c_n |b|\le 1+o(1)\), uniformly. Above this band the \(H^{-r}\) norm of \(c_n v\) is \(O(n^{1-r})\) and the corresponding tails of \(c_n\sum b_i\mu_i\) tend to zero uniformly. Therefore
\[
       \inf_{|a|\le1}\|c_n v-\textstyle\sum a_i\mu_i\|_{H^{-r}}=o(1)
\]
uniformly on the spectral unit ball. Take the supremum of \(|\langle c_n v,h\rangle|\) over this ball and square. This proves the matching upper bound in (445.1) and hence (445.2) by polarization. In particular the range of the limiting form as a map into distributions is exactly the measured coincidence span in this case, and the atomic coordinates select the unique representative of each vector. This gives (445.3), including its dependence on the regular term, even though at the very same frequency every nonidentity channel is orthogonal to \(\delta_d\). There is no assertion of norm convergence on angular \(L^2\).

# Proposition 446. Nonidentity phases alone must radiate on each aperture after deleting every fixed finite set of regular outputs

## statement

Take any two distinct original candidates \(A,B\) at the fixed \(k\), assuming a pure match at the prescribed \(d\). Use \(R_0=S_B^*S_A\) on the actual pair, and put \(N=\ker(R_0-I)\) on \(L^2\). Use a complete orthonormal system \(g_\alpha\) of nonidentity eigenchannels with eigenvalues \(\zeta_\alpha\). Let \(Y\) be any fixed finite-dimensional angular \(L^2\) subspace containing \(N\). On any positive-area receiver set \(I\) let \(C v=(F_Av)|_I\), and put
\[
       z=(I_{\rm op}-\operatorname{proj}_{CY})F|_I ,
\]
where \(F\) is the common measured column. Then \(z\ne0\). Write \(s_\alpha=\log(1/|1-\zeta_\alpha|)\) and let \(b\log b=s\) for large \(s\). One has
\[
 \liminf_{s\to\infty}\frac{b^2}{4\pi}
       \sum_{s_\alpha>s}|\langle z,Cg_\alpha\rangle|^2
                        \ \ge\ \|z\|^4 .                            \tag{446.1}
\]
In particular
\[
 \sum_{s_\alpha>3}
 \frac{(s_\alpha/\log s_\alpha)^2}{\log s_\alpha}\,
              |\langle z,Cg_\alpha\rangle|^2=\infty.                \tag{446.2}
\]
One may interchange \(A,B\). The claims also hold for the filled comparison \(A,K\) of Proposition 444, choosing the true smooth side as \(A\). There one can improve the constant by using \(2b\log b=s\) in (446.1).

## proof

The dimension bound on \(N\) is by the actual chamber injection, with no identification of the two hidden responses. If \(z=0\), analyticity of the angular pattern extends \(F_A h=F_A\delta_d\) from the positive-area receiver set to the whole sphere for some \(h\in Y\). Then the single atom minus the regular wave of \(h\) has zero trace on the entire physical wall of \(A\) by exterior uniqueness of the zero outgoing discrepancy. This is impossible by the vertical resultant proof of reference 38: for \(h\in L^1(S^2)\) the plane dominates the correction uniformly on the lower imaginary half-lines in direction \(d\), and the conjugate reflected function does so on the upper ones. In bounded strips the correction decays at real infinity. The common zeros over real transverse bases are compact, and the resultant of the finitely many slice roots inside a local circle enclosing that set is real analytic in the base. Its vanishing on an open projection would therefore continue over the entire transverse plane. A smooth real patch either has open projection or contains a line segment parallel to \(d\), also impossible by the half-line estimate. This applies since \(Y\subset L^2\subset L^1\).

Let \(G_s\) project onto \(|1-\zeta|\ge e^{-s}\). The smooth integral operator \(R_0-I\) sends a unit vector in harmonic degree \(j\) to a vector of norm at most \(\exp(-j\log j+C(j+1))\), by the same incident series and Dirichlet estimate as in (444.4). Thus \(G_s\) on that block costs at most this bound times \(e^s\). In the filled case use instead (444.3) and the upper estimate of (444.4). Indeed for the nonnegative \(L\) of Proposition 444, its eigenvalue is bounded below by a constant times \(|1-\zeta|\). Near \(1\) this follows from nonnegativity and \(\Im\zeta+\gamma|1-\zeta|^2\), away from \(1\) from finiteness and the kernel assertion. The resulting bound uses \(e^{s/2}\) in place of \(e^s\).

Take \(j_+=\lceil b+C' b/\log b\rceil\) with \(C'\) sufficiently large. As \(G_s\delta_d=0\), summing the upper tail gives \(\|G_s\Pi_{j_+}\delta_d\|_2=o(1)\). Write \(E_s=1-G_s-\operatorname{proj}_N\). Then
\[
        \langle z,C E_s\Pi_{j_+}\delta_d\rangle\longrightarrow\|z\|^2
\]
by the deletion of \(CY\) and the smoothness of \(C\) in the incident direction. The norm of \(\Pi_{j_+}\delta_d\) is \((j_++1)/\sqrt{4\pi}\), so Cauchy–Schwarz gives (446.1). Integrate the resulting lower bound \(c(\log s/s)^2\) on the squared tail against the derivative of \(s^2/(\log s)^3\) for large \(s\). The integral dominates a positive multiple of \(\int^\infty ds/(s\log s)\), giving (446.2) by nonnegativity.

The observable in (446.1) is the individual response to the relative eigenchannels. The corresponding difference of the two responses on each such channel has norm exactly \(|1-\zeta_\alpha|/c\) on the full sphere. Thus an estimate with even a small positive power of this phase distance and square-summable prefactors would be incompatible with the original match.

# Proposition 447. Two simultaneous transfers between widely separated relative and pressure spectra

## statement

At a pure match use the filled comparison of Proposition 444, at the exact \(k\). Use either true side as the smaller solid when \(Q\ne\emptyset\). Let \({\cal C}_i\) be any finite list of linear maps sending angular inputs to the actual conormal on a nonempty relatively open smooth patch of either of the two original bodies, with surface \(L^2\) norm there. Use the full physical exterior for each, including for a patch invisible from \(E\). Define
\[
    D_i(t)={\bf1}_{[e^{-t},\infty)}({\cal C}_i^*{\cal C}_i).
\]
Fix \(0<\alpha<\beta<1\) and \(\epsilon>0\). There is a fixed \(B>1\) such that, for every sufficiently large \(s\), at some \(s\le u<Bs\) there is a two-dimensional space \(V\) of finite combinations of genuine nonidentity relative eigenchannels satisfying
\[
 V\subset\operatorname{ran}(P_{Bs}-P_u),\qquad
 \|(D_i(\beta u)-D_i(\alpha u))v\|
       \ \ge\ (\sqrt{\beta^2-\alpha^2}-\epsilon)\|v\|
           \quad(v\in V)
                                                                    \tag{447.1}
\]
simultaneously for every \(i\). In particular the same two inputs have relative pattern error \(O(e^{-u})\) times their norm while each prescribed pressure norm is at least
\((\sqrt{\beta^2-\alpha^2}-\epsilon)e^{-\beta u/2}\) times that norm. Neither exact identity eigenchannels nor other frequencies enter \(V\). Any finite list of geometries with their own smooth patches can also be used for the pressure tests.

## proof

For the individual smooth solids, measure angular harmonics about the same fixed origin. If \(2n_t\log n_t=t\), the projections \(D_i(t)\) obey
\[
 \|(1-D_i(t))\Pi_{\lfloor n_t-C n_t/\log n_t\rfloor}\|
 +\|D_i(t)(1-\Pi_{\lceil n_t+C n_t/\log n_t\rceil})\|\le C'e^{-n_t}
                                                                    \tag{447.2}
\]
for large fixed \(C\). For the upper band use the incident series estimate in (444.4) with bounded smooth conormal response on a fixed larger ball. For the lower band the same proof of (444.4) works with \(\|{\cal C}_i g\|\) in place of \(\|Wg\|\). To start propagation, extend the total by zero across a smaller open disk in the patch and cancel its distributional surface source by adding the outgoing single layer of the cut-off conormal, with cutoff one there. In a ball meeting only the smaller disk of the wall, the result is homogeneous and has norm \(O(\|{\cal C}_i g\|)\) in an interior material subball by the bounded local single-layer map. On the whole ball its norm is \(O(\|H_g\|_{H^2(H)})\), with \(H\) a sufficiently large common housing. Propagate to a fluid ball and subtract the same bounded layer. Use the connected own exterior and the annular recovery of (444.4) to obtain, for degree through \(J\), the estimate
\(\|H_g\|_{H^2(H)}\le e^{C(J+1)}\|{\cal C}_i g\|\).
For a unit vector in the low-value subspace of \({\cal C}_i^*{\cal C}_i\), truncate through the upper band edge at cost \(O(e^{-t/2})\) in pressure and then use the small-ball estimate of Proposition 444. This proves (447.2) by taking adjoints. This argument also explains why an interior Dirichlet resonance of the solid itself need not be removed from a conormal test.

Let \(u_j=2^j s,\ 0\le j<q\), \(B=2^{q+2}\), where \(q\) is a large fixed integer. Write \(l_j=j_+(u_j)\) for the upper cutoff of Proposition 444, and put
\[
        a_j^\pm=\frac{\sqrt{4\pi}}{l_j+1}\Pi_{l_j}\delta_{\pm d}.
\]
Both are unit vectors. For fixed \(q\), \(l_j/n_{u_j}\to1\), \(n_{u_j}/n_s\to 2^j\), and all lie in the lower band at \(Bs\). For the same sign their Gram entries are \((l_{\min(i,j)}+1)/(l_{\max(i,j)}+1)\). Opposite signs give entries of modulus at most \(1/(l_{\max(i,j)}+1)\), by the alternating sum of \(2l+1\). The joint Gram norm is at most \(5\) for all sufficiently large \(s\), by the limiting geometric row sums. Hence (444.1) gives
\[
     \sum_{j,\pm}\|(1-P_{Bs})a_j^\pm\|^2\le 5m+o(1).
\]
On the other hand \(\|P_{u_j}a_j^\pm\|=o(1)\) for every \(j\). For \(+d\) use \(P_{u_j}\delta_d=0\) and the upper tail. For \(-d\) the norm of \(P_{u_j}\delta_{-d}\) is uniformly bounded by the regular correction in Proposition 445.

Choose \(q\) large enough that for some common \(j\) the sum of the two squared losses at \(Bs\) is at most an arbitrarily small fixed number. Put \(u=u_j\). The projected vectors
\((P_{Bs}-P_u)a_j^\pm\) are then as close as desired to the two asymptotically orthonormal original vectors. Take their span for \(V\). For the original two vectors, compressing \(D_i(\tau u)\) to their span gives a matrix tending to \(\tau^2 I_2\) for each fixed \(0<\tau<1\): (447.2) reduces the test to polynomial truncation with an intermediate band of \(o(1)\) mass, and the Gram calculation gives the limit because \(n_{\tau u}/l_j\to\tau\). This is simultaneous for the finite list. Taking the difference and using contractivity under the preceding small change of vectors proves (447.1). The final relative bound follows from \(|1-\zeta|\le C(\Im\zeta+\gamma|1-\zeta|^2)\) on the relative spectrum by Proposition 446. The pressure bound follows by testing on the indicated band.

The transfer in (447.1) also follows if the zeroth input is \(\delta_d+h\) with a fixed \(L^2\) correction giving coincidence for the filled comparison, since then both point evaluations of \(P_u\) have uniformly bounded \(L^2\) norm as well. The lower bound alone has no sensitivity to that regular term.
