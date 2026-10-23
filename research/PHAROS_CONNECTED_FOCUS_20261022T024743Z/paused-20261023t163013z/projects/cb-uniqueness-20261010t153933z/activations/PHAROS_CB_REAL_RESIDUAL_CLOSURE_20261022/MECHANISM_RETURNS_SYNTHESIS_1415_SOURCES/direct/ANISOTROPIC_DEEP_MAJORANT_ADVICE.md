**ADVICE_ONLY — sub65, same native home — 2026-10-23 — execution_backend: PHAROS.**

**R5's azimuthal continuation debit \(128T_1\) can be replaced by an explicit \(\beta<4/21\), with its original poloidal loss, every azimuthal mode, both actual Cauchy traces, and the old-wall normal transfer retained.** For a fixed certificate of the actual old-wall trace on a much narrower strip, the resulting deep Taylor radius is \(R_{\rm tr}e^{-\beta M}\), compared with \(R_{\rm tr}e^{-128T_1M}\) using R5's old modal estimate on that same trace certificate. This is a strict quantitative improvement of that certificate. It is **not** a comparison with an evaluated numerical radius in the published R5 packet, nor a certificate that the frozen endpoint \(a_H\) is included.

The exact support also gives a genuine remaining debit: the graph Jacobian reciprocal has a nonzero order-\(j\), frequency-\(jM\) coefficient. On azimuthal width \(v\), any absolute majorant for that chart must pay an \(e^{vM}\) amplitude cost. Finite support of the input does not make the nonlinear output finite-band. The statement and derivation below distinguish this chart debit from any assertion about the physical field.

Nothing changes in the frozen ac6 witness: the same \(f\), finite even design \(n\), positive \(h\), roots, original incident plane, complete residual, and executed \(a_H\) are used. Taylor order is denoted \(j\), to distinguish it from that frozen design \(n\). The previous frozen-amplitude advice and its complete direct ledger are reused. The current COMMON update reports separate whole acceptance as native \(60541c9bdc0832e4\); its body was not fetched or reviewed here. The original R5 AUTHOR bytes are unchanged. The replacement estimates in this note are new advice, outside that separate gate event. DeepR8's moving-source question is not used.

**The exact support available in the source.** Write
\[
 \bar f=kf=\sum_{(\ell,m)\in\mathcal F}d_{\ell m}
                  e^{i(\ell\theta+m\phi)},\qquad
 d_{\ell m}=k c_{\ell m}.
 \tag{1}
\]
Here \(\mathcal F\) is exactly the nonzero coefficient set of the already selected polynomial, not its rectangular bounding box. Native ac6 P4 gives
\[
 \mathcal F=-\mathcal F,\qquad
 d_{-\ell,-m}=\overline{d_{\ell m}},\qquad
 m\text{ odd for every }(\ell,m)\in\mathcal F,\qquad f\ne0.
 \tag{2}
\]
In particular, with \(S=\{m:(\ell,m)\in\mathcal F\}\),
\[
 m_*=\min_{m\in S}|m|\ge1,\qquad M=\max_{m\in S}|m|\ge1.
 \tag{3}
\]
Both are fixed odd integers. The proof selects a bump, a sufficiently accurate symmetric Fourier partial sum, then freezes it. It supplies no numerical coefficient list or selected cutoff \(N\). This note therefore uses the exact coefficients symbolically and their proved support structure; it does not pretend to know which additional coefficients vanish or manufacture a particular polynomial.

The exact order-\(j\) azimuthal support of every actual Taylor coefficient is contained in the Minkowski sum
\[
 jS=\{m_1+\cdots+m_j:m_i\in S\}.
 \tag{4}
\]
Use \(0S=\{0\}\). Thus \(m\equiv j\pmod2\) and \(|m|\le jM\), but all allowed intermediate sums, including zero modes at even orders, remain. To see (4), start with the axisymmetric original-plane field. In R5's exact wall identity
\[
 g_j=-\sum_{p=1}^j {\bar f^{\,p}\over p!}
                  \left.\partial_r^p u_{j-p}\right|_{r=8},
 \tag{5}
\]
each product adds its azimuthal indices, and the complete reference Poisson operator preserves each azimuthal index. The radial trace has the same property. Equivalently, differentiating the exact pulled operator shows that its order-\(p\) coefficient is homogeneous of degree \(p\) in profile derivatives; its full Neumann compositions obey the same sums. The analytic normal and area factors obey this rule too. No poloidal finite-band conclusion follows: the axisymmetric torus coefficients mix poloidal frequencies.

**A balanced modal norm removes the \(128\) loss.** Keep R5's constants
\[
 L=\log(7/4),\quad T=\log(400/237),\quad
 \sigma=(T+L)/2,\quad \varepsilon=(L-T)/16,
\]
\[
 \sigma_0=\sigma+\varepsilon,\quad \sigma_I=\sigma+6\varepsilon,
 \quad T_1=(T+\sigma)/2,\quad T_o=\log(5/4).
 \tag{6}
\]
In particular \(T<T_1<\sigma_0<L\). Use precisely R5 P9's scalar gauge and complete equation:
\[
 F_{m,tt}+F_{m,\theta\theta}+Q_mF_m=0,\qquad
 Q_m=r^2\left[1+{1/4-m^2\over(32+r\cos\theta)^2}\right],
 \quad r=8e^t.
 \tag{7}
\]
The \(1/4\) and all \(m^2\) terms stay. For the poloidal Fourier algebra norm at width \(s\),
\[
 \|(32+r\cos\theta)^{-2}\|^W_s
       \le (32-r e^s)^{-2},\qquad r e^s<32.
 \tag{8}
\]
This follows from the same absolutely convergent reciprocal series used in R5. We now retain its \(r,s\) dependence.

For either direction set \(\tau=|t|\) and \(s(\tau)=\sigma_0-\tau\). Define
\[
 r_\pm(\tau)=8e^{\pm\tau},\qquad
 D_\pm(\tau)=32-r_\pm(\tau)e^{s(\tau)},\qquad
 D_0=32-8e^{\sigma_0}>18.
 \tag{9}
\]
Then \(D_+=D_0\) and \(D_-=32-8e^{\sigma_0}e^{-2\tau}\). A suitable modal weight is
\[
 \lambda_{m,\pm}(\tau)=r_\pm(\tau)
       \left(\sqrt{1+{1\over4D_\pm(\tau)^2}}
                          +{|m|\over D_\pm(\tau)}\right).
 \tag{10}
\]
Its square dominates the full upper bound for \(\|Q_m\|^W_{s(\tau)}\). Let
\[
 \mathcal N_{m,\pm}(\tau,s)=
 \lambda_{m,\pm}(\tau)\|F_m(\pm\tau)\|^W_s+
 \|F_{m,t}(\pm\tau)\|^W_s+
 \|F_{m,\theta}(\pm\tau)\|^W_s.
 \tag{11}
\]
The two tangential derivative blocks cost \(\partial_s\mathcal N\), just as in R5. The two remaining off-diagonal blocks cost at most \(\lambda\mathcal N\), since their coefficients are \(\lambda\) and \(Q_m/\lambda\). Differentiating the weight contributes only \((\lambda'/\lambda)_+\mathcal N\). Outward, \(\lambda'/\lambda=1\). Inward, \(r_-\) decreases and \(D_-\) increases, so \(\lambda'<0\) and there is no positive contribution. Consequently, along the unchanged poloidal characteristic,
\[
 \mathcal N_{m,\pm}(\tau,\sigma_0-\tau)
 \le \exp\{\kappa_\pm(\tau)+|m|\beta_\pm(\tau)\}
                         \mathcal N_m(0,\sigma_0),
 \tag{12}
\]
where
\[
 \beta_+(\tau)={8(e^\tau-1)\over D_0},\qquad
 \kappa_+(\tau)=8(e^\tau-1)\sqrt{1+{1\over4D_0^2}}+\tau,
 \tag{13}
\]
\[
 \beta_-(\tau)=\int_0^\tau
    {8e^{-v}\over32-8e^{\sigma_0}e^{-2v}}\,dv,\qquad
 \kappa_-(\tau)=\int_0^\tau8e^{-v}
        \sqrt{1+{1\over4(32-8e^{\sigma_0}e^{-2v})^2}}\,dv .
 \tag{14}
\]
The norm at \(\tau=0\) is uniformly equivalent, independently of \(m\), to R5's norm with \(\mu=1+|m|\). On the entire compact propagation interval the same equivalence holds with fixed constants. Thus this change does not require an extra strip or conceal a frequency-dependent prefactor.

Define the common charge
\[
 \boxed{\ \beta=\max\{\beta_-(T_1),\beta_+(T_o)\}\ <\ {4\over21}.\ }
 \tag{15}
\]
Indeed \(\beta_+(T_o)=2/D_0<1/9\), while
\[
 \beta_-(T_1)<{8(1-e^{-T_1})\over18}
             <{8(1-4/7)\over18}={4\over21}.
 \tag{16}
\]
An optional exact expression for the first integral is
\[
 \beta_-(T_1)={1\over2e^{\sigma_0/2}}
 \left[\operatorname{arctanh}{e^{\sigma_0/2}\over2}
 -\operatorname{arctanh}{e^{\sigma_0/2-T_1}\over2}\right].
 \tag{17}
\]
All arguments of arctanh are strictly below one. No numerical computation is used in (15)–(17).

For existence rather than just an a priori estimate, use R5's finite poloidal projections. The projected products are contractive in the same Fourier norms; (12) holds uniformly. On a strictly smaller poloidal cone their tails are exponentially small. The difference estimate with these tails as forcing gives convergence, equation, uniqueness and parameter holomorphy. The identity \(F_{m,\theta}=\partial_\theta F_m\) is preserved by its zero initial defect. Summing all \(m\) is justified by the retained azimuthal width described next. This changes only R5's crude modal bound; it is not a reflection argument or a homogeneous replacement of the actual Cauchy data.

**Two ways to spend the improved charge.** The direct product-strip version sets
\[
 B_{\phi,\mathrm{new}}=4+\beta
 \tag{18}
\]
in R5 P5–P10. The base inverse and all poloidal widths are unchanged. The inverse now needs azimuthal width \(10+\beta\); the normal solve, evaluation, gauge, and final four-unit azimuthal reserve retain their original margins. Equation (12) replaces P9's exponential estimate. The resulting field still glues on \(9<r<10\) to the complete outgoing exterior field and gives the same candidate common domain \(G_{C_{237/(50k)}}\), including the axis through the exterior piece. This construction is conditional on the unchanged inverse and normal arguments at their new, narrower widths.

A more explicitly anisotropic version uses the exact support. Run only R5 P5–P8 with \(B_\phi=4\), and let \(R_{\rm tr}>0\) be any certified complex amplitude circle, with an open enlargement, on which the actual gauged old-wall Cauchy data are uniformly bounded in the Fourier norm at \((\sigma_0,4)\). This is the same local construction with inverse width \(10\), not an arbitrary analytic trace sequence. It still includes the complete inverse and the exact evaluation \(s=-a\bar f\).

For its normalized Taylor coefficients, Cauchy's formula and (4) give
\[
 \sum_{m\in jS}e^{4|m|}\mathcal N_{j,m}(0,\sigma_0)
                          \le Q_{\rm tr}R_{\rm tr}^{-j}.
 \tag{19}
\]
Applying (12) to each coefficient yields
\[
 \sum_{m\in jS}e^{4|m|}
       \mathcal N_{j,m}(t,\sigma_0-|t|)
 \le e^{\kappa_*}\!
       \sum_{m\in jS}e^{(4+\beta)|m|}
                          \mathcal N_{j,m}(0,\sigma_0)
 \le e^{\kappa_*}Q_{\rm tr}
                  (e^{\beta M}/R_{\rm tr})^j ,
 \tag{20}
\]
where \(\kappa_*=\max\{\kappa_-(T_1),\kappa_+(T_o)\}\). The middle expression retains the exact sum set and weights; the final bound is its safe extreme-support simplification. Therefore the actual series converges normally, with the same common deep domain and fixed interior derivative margins, for
\[
 \boxed{\quad |a|<R_{\rm deep}:=R_{\rm tr}e^{-\beta M}.\quad}
 \tag{21}
\]
Use any strictly smaller closed amplitude interval for uniform derivatives. Identification with the physical family uses the actual coefficients and the unchanged exterior overlap, as in R5. If necessary the real interval is intersected with the original ac6 admissible interval; this does not change any physical member.

Using the old modal inequality on **the identical trace certificate** instead gives only \(R_{\rm tr}e^{-128T_1M}\) by this argument. Hence the explicit gain in the certified open radius is
\[
 \exp\{(128T_1-\beta)M\}>1.
 \tag{22}
\]
This is a proved comparison of two majorants, not a measured gain over R5's unspecified chosen \(a_*\). In particular neither \(R_{\rm tr}\) nor its comparison with the old \(a_H\) is evaluated in the carrying records. There is no asserted newly covered nonempty segment beyond a previously quantified R5 endpoint.

More generally an actual trace certificate \(R_{\rm tr}(v)\) at width \(4+v\), constructed with inverse width \(10+v\), gives
\[
 R_{\rm deep}(v)=R_{\rm tr}(v)
                 e^{-M(\beta-v)_+},\qquad 0\le v\le\beta.
 \tag{23}
\]
This records the amplitude/azimuthal trade without resetting either budget. No optimization or new amplitude choice is claimed.

**Profile dependence and all nonlinear convolutions.** For any required fixed derivative order \(q\), keep the exact finite sum
\[
 P_q(u,v)=\sum_{(\ell,m)\in\mathcal F}
 (1+|\ell|+|m|)^q|d_{\ell m}|e^{u|\ell|+v|m|}.
 \tag{24}
\]
At each corresponding R5 stage, the direct substitution (18) reduces its azimuthal width by the same
\[
 \Delta=128T_1-\beta>0.
\]
Because the frozen support has no \(m=0\),
\[
 e^{-\Delta M}P_q(u,v_{\rm old})
 \le P_q(u,v_{\rm new})
 \le e^{-\Delta m_*}P_q(u,v_{\rm old}).
 \tag{25}
\]
This is a uniform, explicit saving on every profile derivative norm, with the original coefficients. It is stronger than saying that a polynomial is entire. It does not by itself multiply the actual inverse radius by that factor: reciprocal margins, the inverse defect, normal coefficients, fixed floors such as \(\max(1,\cdot)\), and real admissibility caps still enter.

For finer convolution accounting, retain the Laurent polynomial
\[
 \mathcal P_q(u,w)=\sum_{\mathcal F}
 (1+|\ell|+|m|)^q|d_{\ell m}|e^{u|\ell|}w^m.
 \tag{26}
\]
Products and reciprocal/Neumann expansions then keep every sum \(m_1+\cdots+m_p\). On the two strip faces use \(w=e^{\pm v}\). Multiplication is submultiplicative for each weighted Fourier algebra since \(w^{m_1+m_2}=w^{m_1}w^{m_2}\); the poloidal triangle inequality pays its usual cost. Reality makes the two profile values equal, with the paired coefficients weighted by \(\cosh(vm)\). For general complex response coefficients use both faces: the maximum of their norms is at most the symmetric norm, which is at most twice that maximum. No derivative estimate is transferred between these norms without this fixed equivalence factor.

The full solution is still \(A_a^{-1}\ell_p\); its exact operator products, the normal PDE and its composition all precede the modal propagation. Neither (25) nor (26) drops opposite-sign couplings, solves only a leading mode, or identifies the physical coefficients with their positive majorant. The simpler symmetric R5 normal norm can be retained throughout; (26) is the exact-support refinement, not permission to replace its constants for free.

**An unavoidable debit from the actual extreme support.** Put
\[
 \bar f_M(\theta)=\sum_{\ell:(\ell,M)\in\mathcal F}
                           d_{\ell M}e^{i\ell\theta}\ne0.
 \tag{27}
\]
In precisely the graph chart of the previous frozen-amplitude advice,
\[
 \Theta=\theta+z\chi(\log(r/8)),\qquad
 J=1+a\eta'(r)\bar f(\Theta,\phi+\zeta).
 \tag{28}
\]
Let \(Q_J(v)\) be the supremum of
\(|\eta'\bar f(\Theta,\phi+\zeta)|\) over the actual compact chart set, \(|\Im z|\le\sigma_I\), and \(|\Im\zeta|\le v\), with the same bounded real shift ranges. Also put
\[
 E_M=\sup_{r,\theta,z}
              |\eta'(r)\bar f_M(\theta+z\chi(\log(r/8)))|>0.
 \tag{29}
\]
The supremum uses the actual cutoff and its actual poloidal shift, not an unjustified full \(\sigma_I\) shift at every \(r\). Positivity follows from the required cutoff transition and \(\bar f_M\ne0\).

On the face \(\Im\zeta=-v\), the \(M\)-th Fourier coefficient of the quantity inside \(Q_J\) is \(\eta'\bar f_M(\Theta)e^{vM}\). A Fourier coefficient is bounded by the supremum on that circle, so
\[
 Q_J(v)\ge E_M e^{vM}.
 \tag{30}
\]
Nonvanishing of \(J\) on a **closed centered complex amplitude disk** of radius \(R\), with strict room for the estimates, is exactly \(RQ_J(v)<1\) for this factor. Thus it necessarily entails
\[
 \boxed{\quad R<E_M^{-1}e^{-vM}.\quad}
 \tag{31}
\]
At the new direct inverse width this reads \(R<E_M^{-1}e^{-(10+\beta)M}\). For the coefficient-support version the inverse width is \(10\), followed by the separately paid \(e^{-\beta M}\) propagation price. These are genuine remaining costs of these chart-majorant implementations, not a claim that either is the optimal physical continuation radius.

There is also a direct nonlinear proof of the support debit. Before the shift,
\[
 J^{-1}=\sum_{j\ge0}(-a\eta')^j\bar f^{\,j},\qquad
 [a^j e^{ijM\phi}]\,J^{-1}
                  =(-\eta')^j\bar f_M(\Theta)^j.
 \tag{32}
\]
The coefficient is not identically zero, and no lower profile frequency can contribute to \(jM\) in a product of \(j\) factors. Its absolute amplitude/strip series alone has ratio
\(R|\eta'\bar f_M(\Theta)|e^{vM}\). Keeping only \(|m|\le M\) at all orders, replacing \(M\) by the smallest supported frequency, or arguing that all high-frequency nonlinear terms cancel is therefore invalid for this exact reciprocal. This does **not** prove that the physical trace has a nonzero \(jM\) coefficient at every order; further solution-level cancellations remain possible.

The exact graph-factor radius \(1/Q_J(v)\) does strictly increase when the width is reduced: for a maximizing nonzero chart coefficient at the narrower width, its nonconstant periodic holomorphic dependence on \(\phi\) has strictly larger supremum on the wider strip, by the maximum principle. Compactness then gives the strict comparison. This is a real enlargement for that one factor. It cannot be substituted for the full inverse, principal-symbol or normal-transfer radius.

**The old-wall transfer remains paid.** In the direct version the unchanged width ledger is:

| Stage | Poloidal width | Azimuthal width |
|---|---:|---:|
| Graph and complete shifted inverse | \(\sigma_I\) | \(10+\beta\) |
| Available radial Cauchy data in Fourier algebra | \(\sigma+4\varepsilon\) | \(8+\beta\) |
| Normal-system input actually used | \(\sigma+4\varepsilon\) | \(6+\beta+2\varepsilon\) |
| Normal-system output and \(s=-a\bar f\) evaluation | \(\sigma+2\varepsilon\) | \(6+\beta\) |
| Actual gauged modal input | \(\sigma_0\) | \(4+\beta\) |
| Entire propagated layer | at least \(\sigma_0-T_1\) | at least \(4\) |

Only the \(128T_1\) contribution is replaced. For (21), replace every \(\beta\) in the pre-propagation rows by zero and pay \(e^{\beta M}\) per Taylor degree in (20).

In particular R5 P7's exact coefficients remain
\[
 A=1+{a^2\bar f_\theta^2\over R^2}
       +{a^2\bar f_\phi^2\over\rho^2},\quad
 B_\theta=-{2a\bar f_\theta\over R^2},\quad
 B_\phi=-{2a\bar f_\phi\over\rho^2},
\]
\[
 c_s={1\over R}+{\cos\theta\over\rho}
       -{a\bar f_{\theta\theta}\over R^2}
       -{a\bar f_{\phi\phi}\over\rho^2}
       +{a\bar f_\theta\sin\theta\over R\rho},\qquad
 c_\theta=-{\sin\theta\over R\rho},
 \quad R=8+s+a\bar f,\quad\rho=32+R\cos\theta.
 \tag{33}
\]
Their reciprocal margins and full matrix norm determine \(C_N\). The original one-loss series still gives
\[
 r_C=\min\{r_0/2,\,2\varepsilon/(4eC_N)\},\qquad
 2a_C<a_I,\qquad 2a_CF_*<r_C/4.
 \tag{34}
\]
The comparison with \(a_H\) still requires the actual absolute displacement \(s=-a_H\bar f\), not the last increment of an inverse-disk chain. For example the exact evaluation supremum at widths \(u=\sigma+2\varepsilon,\ v=6+\beta\) is at least
\[
 e^{vM}\sup_{|\Im\theta|\le u}|\bar f_M(\theta)|.
 \tag{35}
\]
Thus even this stage retains a support-dependent exponential debit after the \(128\) loss has gone. Equation (35) is a lower bound on a complex profile norm, not a lower bound on physical field growth.

The actual scalar normal \(q_a=kN_a h_a\), area \(k^{-2}R_a\rho_aN_a\,d\theta d\phi\), and their product are unchanged. The entire outgoing inverse, all sphere modes, original load, full actual normal Cauchy vector and both angular periods remain. An anisotropic propagation estimate supplies no substitute for those inverse and normal facts.

**Exact outcome and remaining limits.** The new derivation supplies the explicit charge (15), a complete replacement modal inequality, the support-sensitive radius transfer (19)–(23), exact profile savings (25), and the unavoidable extreme-support debit (30)–(32). It does not merely append another endpoint smallness hypothesis.

There is nevertheless no evaluated same-member inclusion of \([0,a_H]\). The carrying sources specify neither the Fourier coefficients numerically nor the necessary shifted-inverse and normal constants at that amplitude. The earlier real reserves \(a_HF_6<r_B/256\) and \(a_HF_0<\delta/256\) remain valid, but do not give the missing complex comparisons. The corrected modal estimate removes one major avoidable loss and exposes the remaining factors \(10\), \(6\), \(M\), the profile coefficients, and the full inverse/normal costs. It does not infer non-inclusion from an inconclusive bound.

No real first-H failure, physical singularity, failure of the accepted ac6 path, cavity continuation, continuation on all drilled \(G_D\), moving-source alignment, renewal, invariant trajectory, or exact CB pair follows. A complex chart failure would only invalidate that chart certificate. All new mathematics remains ADVICE_ONLY and needs the main-controlled evidentiary route before downstream use as a fact.

The companion [complete direct read ledger](/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/ANISOTROPIC_DEEP_MAJORANT_READ_LEDGER.md) records fresh reading, exact reuse, truncated-display limits, documentary identities and the observed COMMON update. No Goal call, actor/gate operation, native-store mutation, credential/private-memory access, mathematical computation, publication or automatic successor occurred.
