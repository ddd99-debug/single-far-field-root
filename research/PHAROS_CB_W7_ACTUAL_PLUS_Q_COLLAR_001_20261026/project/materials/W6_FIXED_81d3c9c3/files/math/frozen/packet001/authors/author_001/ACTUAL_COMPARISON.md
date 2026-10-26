# W6 actual comparison and proof record

Author derivations, not independently reviewed or accepted. This package contains no proof of the second half and no physical counterexample. The outcome is W6_NO_NEW_CARRYING_ESTIMATE. The two attacks below keep the identical frozen W4 witness. All references are to the local immutable aliases in DEPENDENCIES.md.

## 1. Setting and dependency boundary

Work with the complete coefficient-one plane \(p(x)=e^{ikd\cdot x}\), the same \(k,d,B_0,C_\delta,\theta_*,f_N,n,h\), the same root branch, and the fixed current outer body \(B=B_a\). Set
\[
 t_0=3/5,\quad R_t=\operatorname{Obs}(U_B-U_{D_t}),\quad
 R_{\rm in}=R_{t_0},\quad e_{\rm in}=\|R_{\rm in}\|_X,
\]
\[
 S=s^2\ell,\quad \ell=\|L\|_X,\quad
 l=L/\ell,\quad w=V_0/v_0,\quad
 \eta=(l,w)_{\mathbb R}.
\]
The squared norm in \(X\) is precisely the sum of the squared Cartesian multiindex \(H^2\) norm on \(50/k<|x|<52/k\) and the squared covariant \(H^2(S^2)\) norm of full complex FF4. \(Y\) uses the larger annulus \(46/k<|x|<54/k\). Complex inner products are conjugate-linear in the first argument; their real parts define the underlying real Hilbert space. Restriction \(Y\to X\) is contractive.

The complete kernel, inverse, finite-source realization, same-root and geometric premises are the original AC6/AFFC premises, at their inherited scope, together with W4's accepted fixed-instance applicability. They are not re-certified here. W5 is not an accepted dependency. Every W5 algebraic identity consumed below is derived again; the historical logarithm defect is repaired in PROOF.md.

## 2. Attack I: reconstruct the actual half-turn Gram

Let \(y=y_\delta=Y_\delta(\theta_*+\pi,\pi)\), and abbreviate
\[
 a_y=J_\delta(\theta_*+\pi)g_\delta(\theta_*+\pi),\qquad
 K_y=\operatorname{Obs}P_{\delta,y},\qquad
 U=\operatorname{Obs}E_\delta g_\delta .
\]
Here \(a_y\ne0\); it is unrelated to the already executed outer-step amplitude \(a\). The involution \(T=\operatorname{diag}(-1,-1,1)\) is unitary on the exact norm: every Cartesian derivative term acquires only a sign, and the spherical covariant contractions and both measures are preserved. This argument does not assert general rotational invariance of the Cartesian norm.

The complete Dirichlet solver commutes with \(T\). Thus \(U\) is even, \(V_0\) is odd, and \(T K_y=K_{Ty}\). Define \(K_\pm=(K_y\pm K_{Ty})/2\). AC6's actual passive derivative gives exactly
\[
 \boxed{L^-=a_yK_-,\qquad L^+=a_yK_++r_\delta U.}       \tag{2.1}
\]
No passive term was removed from the residual or its norm. With
\[
 A_\pm=\|L^\pm\|_X^2,\quad C=\|V_0\|_X^2,\quad
 G=(L^-,V_0)_{\mathbb R},
\]
orthogonality gives
\[
 \ell^2=A_++A_-,\qquad
 \eta=\frac{G}{\sqrt{(A_++A_-)C}}.                      \tag{2.2}
\]

### 2.1 The full observation kernel and the signed even cross term

Define the continuous full observation kernel
\[
 {\cal H}(y,z)=\langle K_y,K_z\rangle_X .
\]
Explicitly it is the sum, for every \(|\alpha|\le2\), of
\(\int_A\overline{\partial^\alpha P_y}\partial^\alpha P_z\,dx\),
and of the spherical function/gradient/Hessian inner products of
\(4\pi P_y^\infty\) and \(4\pi P_z^\infty\).
It contains all observation modes. It is not the three-column \(L^2\) radiation Gram.

Put \(D_+=\|a_yK_+\|_X^2\), \(H_U=\|U\|_X^2>0\), and
\(B_{\rm ev}=(a_yK_+,U)_{\mathbb R}\). Direct expansion yields
\[
 \begin{split}
 A_-&=\frac{|a_y|^2}{2}
       \left({\cal H}(y,y)-\Re{\cal H}(y,Ty)\right),\\
 D_+&=\frac{|a_y|^2}{2}
       \left({\cal H}(y,y)+\Re{\cal H}(y,Ty)\right),\\
 B_{\rm ev}&=\Re\left[
       \overline{a_y}\int_{\Gamma_\delta}g_\delta(z)
                                {\cal H}(y,z)\,dS_z\right],\\
 H_U&=\int_{\Gamma_\delta}\int_{\Gamma_\delta}
       \overline{g_\delta(y')}g_\delta(z)
                       {\cal H}(y',z)\,dS_{y'}dS_z,\\
 A_+&=D_++2r_\delta B_{\rm ev}+r_\delta^2H_U\\
          &=D_+-\frac{B_{\rm ev}^2}{H_U}
                  +H_U\left(r_\delta+\frac{B_{\rm ev}}{H_U}\right)^2.
                                                               \tag{2.3}
 \end{split}
\]
For the third equality, \(U\) is even, so \(\langle K_+,U\rangle=\langle K_y,U\rangle\). The measures are physical measures; the coordinate factor already in \(a_y\) is not inserted again. The mixed term in (2.3) has its actual sign. A large absolute passive coefficient alone does not bound \(A_+\) from below by \(3A_-\).

The quadratic floor in (2.3) is in fact strictly positive for this actual kernel. If it were zero, real Hilbert projection would give \(a_yK_+=\lambda U\), \(\lambda=B_{\rm ev}/H_U\in\mathbb R\). The observation equality implies equality of the outgoing fields on the open annulus and then throughout the connected exterior. On a source-free open wall patch the point columns have zero Dirichlet trace, whereas \(E_\delta g_\delta\) has trace \(g_\delta\). Since \(g_\delta\) is nonzero analytic, this forces \(\lambda=0\). The remaining sum \(P_y+P_{Ty}\) cannot vanish: near \(y\), away from the point itself, its conormal has the nonzero \(1/(2\pi r^3)\) leading singularity, whereas the column based at \(Ty\) is smooth there. The points are distinct. This is the same complete physical-area singularity used in AC6:561–574 and AFFC:659–670, applied to the sum instead of the difference.

Consequently \(A_+>0\), \(A_->0\), and \(0<\eta<1\). This is qualitative positivity, not a quantified relative floor.

### 2.2 Two sharper deductions from the original selector

The original choices give, in \(X\),
\[
 \left\|\frac{L^-}{\delta z_0}-\frac{Z_0}{z_0}\right\|\le\frac18,
 \qquad
 \left\|\frac{V_0}{z_0}-\frac{Z_0}{z_0}\right\|\le\frac18,
 \qquad \|Z_0/z_0\|=1.                                  \tag{2.4}
\]
These are consequences of the old \(Y\) bounds, with no changed norm.

First, for two vectors \(u=z+a,\ v=z+b\), where \(\|z\|=1\) and \(\|a\|,\|b\|\le\varepsilon=1/8\), write \(m=(a+b)/2,\ n=(a-b)/2\). Then \(\|m\|^2+\|n\|^2\le\varepsilon^2\), and, with \(r=\|m\|\le\varepsilon\),
\[
 (u,v)_{\mathbb R}
 =\|z+m\|^2-\|n\|^2
 \ge1-\varepsilon^2-2r+2r^2
 \ge(1-\varepsilon)^2.
\]
The last function decreases on \(0\le r\le1/8\). Applied to (2.4), this proves
\[
 \boxed{G\ge\frac{49}{64}\delta z_0^2,}\qquad
 \frac{49}{64}\delta^2z_0^2\le A_-\le\frac{81}{64}\delta^2z_0^2,
 \quad \frac{49}{64}z_0^2\le C\le\frac{81}{64}z_0^2.      \tag{2.5}
\]
The original displayed lower bound was \(47\delta z_0^2/64\).

Second, normalize \(e=u/\|u\|\). Its real inner product with \(z\) is positive, and the distance of \(z\) to the line spanned by \(e\) is at most \(\varepsilon\). Therefore \((z,e)\ge\sqrt{1-\varepsilon^2}=\sqrt{63}/8\). The same holds for \(f=v/\|v\|\). Splitting both into their components along \(z\) and perpendicular to it gives
\[
 (e,f)\ge\frac{63}{64}-\frac1{64}=\frac{31}{32}.
\]
Hence the actual odd-direction cosine \(\gamma\) obeys
\[
 \boxed{\frac{31}{32}\le
 \gamma:=\frac{G}{\sqrt{A_-C}}\le1,\qquad
 \frac{961}{1024}\frac{A_-}{A_++A_-}
       \le\eta^2\le\frac{A_-}{A_++A_-}.}                \tag{2.6}
\]
This proves that uncertainty about \(\eta\) is principally uncertainty about the even energy relative to the odd energy; a nearly orthogonal \(V_0\) is not the missing phenomenon.

In particular,
\[
 \eta\le\frac12
 \quad\Longleftrightarrow\quad
 A_+\ge(4\gamma^2-1)A_- .                               \tag{2.7}
\]
Thus \(A_+\ge3A_-\) is sufficient; \(A_+\ge(705/256)A_-\) is necessary for this particular threshold. Neither inequality follows from a bound explicitly paid by the original selection. The sharper alignment in (2.6) is an author-derived comparison on the actual fields, but does not locate the frozen member on either side of (2.7), nor otherwise certify a half-block.

## 3. The passive scalar is a linked physical quotient

Let \(U^\infty=(E_\delta g_\delta)^\infty\), in the ordinary far-field convention, and let \(q_C=\partial_{\nu_C}U_{C_\delta}\) for the original unit plane. AC6's full FF4 reciprocity at the indexed test \(\omega=-d\) gives \(4\pi P_{\delta,y}^\infty(-d)=q_C(y)\). Since the row \((\Re g,\Im g,\cos\phi)\) is real and \(c_0=(1,i,0)^T\),
\[
 c_0^*b(D_\delta)
    =J_\delta\overline{g_\delta(y)}\,q_C(y),\qquad
 D_\delta^\infty c_0=a_yP_{\delta,y}^\infty.
\]
Therefore the actual coefficient in (2.1) is exactly
\[
 \boxed{r_\delta=
 \frac{-J_\delta\Im(\overline{g_\delta(y)}q_C(y))
       -2k\Re\langle U^\infty,a_yP_{\delta,y}^\infty\rangle_{L^2(S^2)}}
      {k\|U^\infty\|_{L^2(S^2)}^2}.}                   \tag{3.1}
\]
This includes both the original-plane load variation and the radiation-energy variation. The observation cross term \(B_{\rm ev}\) in (2.3) is a different inner product, including the annulus and spherical derivatives. Neither optical compatibility nor positivity of the radiation Gram identifies it with the second numerator term of (3.1).

There is also an asymptotic diagnostic derivable from the complete AC6 estimates; it is not used to shrink the frozen gap. On the originally defined small-gap family, write in pulled coordinates
\[
 g_\delta=-\delta q_0+O_{C^1}(\delta^2),\quad
 q_C(Y_\delta\cdot)=q_0+O_{C^1}(\delta),\quad
 P_{\delta,Y_\delta\cdot}^\infty=P_{0,\cdot}^\infty+O(\delta).
\]
The first is AC6 (1.2); the second is AC6 (2.13) at \(\omega=-d\); the third follows from (2.14). Because the first-order product
\(\overline{g_\delta}q_C=-\delta|q_0|^2+O(\delta^2)\)
is real to first order, the first numerator term of (3.1) is \(O(\delta^2)\). The second is \(O(\delta^2)\) since \(a_y=O(\delta)\) and \(U^\infty=O(\delta)\).

The physical-area Poisson formula, with \(J_\delta/J_0=1+O(\delta)\), also gives
\[
 \delta^{-1}U^\infty\longrightarrow-(E_0q_0)^\infty .
\]
The limit is nonzero: a zero far field would annihilate the complete outgoing spherical series, then the field in the connected exterior by continuation, contradicting its nonzero boundary value \(q_0\). Thus for some additional comparison threshold \(\delta_E>0\),
\[
 \|U^\infty\|^2\ge
 \tfrac14\delta^2\|(E_0q_0)^\infty\|^2
 \quad(0<\delta<\delta_E),
\]
and (3.1) implies \(r_\delta=O(1)\) on that sufficiently small-gap tail. AC6 did not supply this uniform bound; the cancellation and nonzero limit above supply its argument.

Crucially, no value of the constants or of \(\delta_E\) is recorded, and the original selection does not explicitly test this additional comparison threshold. This argument neither changes the frozen delta nor certifies a useful numerical bound at it. Even on the tail it only implies \(A_+=O(\delta^2)\), the same order as \(A_-\), with no lower ratio or favorable signed cross term. It cannot pay (2.7). At the fixed selected gap, (3.1), \(E_{\delta0}>0\), and (2.3) are the exact formulas that remain applicable without additional smallness assumptions.

## 4. Re-prove the scalar packet actually used

The retained selectors impose both caps
\[
 C_Rs\le\min(\ell\eta/32,\ell/64),\qquad
 E_+(h)\le\min(S\eta/32,S/64).
\]
W4's applicability binding makes \(C_R\) the uniform AFFC remainder constant and \(E_+\) the complete physical error on the original box at this same \(h\). Thus
\[
 R_t=S[(1-t)l-bw]+\varepsilon_t-H_{\rm out},\qquad
 \sup_{[0,1]}\|\varepsilon_t\|_Y\le\alpha S,\quad
 \alpha=\min(\eta/16,1/32),                              \tag{4.1}
\]
where \(b=av_0/S=(\eta+(\varepsilon_0,w)/S)/4\).
This follows by adding \(C_Rs^3\) and \(E_+\); no remainder is differentiated.

The old outer rule and response bounds give
\[
 \frac{\eta-\alpha}{4}\le b\le\frac{\eta+\alpha}{4}
 \le\frac{33}{128},\qquad
 \frac{\|H_{\rm out}\|_Y}{S}\le\frac{b^2}{15}
 \le\frac{\eta^2}{192}.                                \tag{4.2}
\]
For completeness, \(\|I\|\ge(1-\eta/16)S\ge15S/16\) and
\(M_{\rm out}\|I\|/v_0^2<1/16\) imply \(M_{\rm out}S/v_0^2\le1/15\);
\(\|H_{\rm out}\|\le M_{\rm out}a^2\) gives the first error bound.
Also \(b\le17\eta/64\), and \(289/61440<1/192\), proving the last bound.
The reverse triangle inequality now proves
\[
 \boxed{e_{\rm in}\ge S(2/5-b-\alpha-\eta^2/192)
                \ge \frac{203}{1920}S>0.}             \tag{4.3}
\]
The last arithmetic is \(2/5-33/128-1/32-1/192=203/1920\). These are re-proved W5 candidates, not new accepted W6 facts.

The wider sufficient criterion in the task has the following complete short proof. Put
\[
 \rho_{\rm err}=\alpha+b^2/15,\quad
 A=\sqrt{4/25+b^2-(4/5)b\eta},\quad
 B_\perp=b\sqrt{1-\eta^2}.
\]
At \(t_*=1-b\eta\), the linear residual has norm \(SB_\perp\), while its entrance norm is \(SA\). Since \(b>0\), \(0<\eta\le1\), and \(b\le33/128<2/5\), this parameter lies in \((3/5,1)\). Equations (4.1)–(4.2) imply
\[
 e_{\rm in}\ge S(A-\rho_{\rm err}),\qquad
 \|R_{t_*}\|\le S(B_\perp+\rho_{\rm err}).
\]
Consequently \(m=A/2-B_\perp-3\rho_{\rm err}/2>0\) suffices for a strict half. Its validity at the actual correlated \((\eta,b)\) is unproved. No scan or enlarged conditional eta range is counted as W6 progress.

## 5. Attack II: complete loaded response on the same fixed-h path

This attack keeps the actual physical correlation rather than assigning independent worst-case errors.

### 5.1 Exact source-column and passive finite differences

Let \(\mathsf H_t\) be the three limiting source columns on the fixed housing, and \(F_t=\mathsf H_t^\infty\). With \(\mathsf W,\mathsf U_+,\mathsf U_-\) the original whole-row columns,
\[
 \mathsf H_t=\mathsf H_{\rm init}
        +t\mathsf W+x_+(t)\mathsf U_++x_-(t)\mathsf U_- .
\]
The two real balances are the original equation
\[
 x=-B_s^{-1}\{t\alpha_w K_{y_w}^{\rm con}(y_*)
       +q_C(y_*)[\rho(\mathsf H(t,x))^{-1}
                         -\rho(\mathsf H(0,0))^{-1}]\}. \tag{5.1}
\]
Here \(K^{\rm con}\) is the boundary conormal kernel, not the observation kernel \({\cal H}\). For each original real row \(r_p\), put \(\alpha_p=r_{p,1}+ir_{p,2}\). The real map \(B_s:\mathbb R^2\to\mathbb C\) is
\(B_sx=x_+\alpha_{p_+}K^{\rm con}_{y_{p_+}}(y_*)+
x_-\alpha_{p_-}K^{\rm con}_{y_{p_-}}(y_*)\).
Its original determinant and contraction bounds select the same \(x(t)\).
For \(\Delta\) denoting the difference from \(t_0\), set
\(N_t=-\Im(c_0^*b(\mathsf H_t))\),
\(E_t=\|F_tc_0\|^2\), \(\rho_t=N_t/(kE_t)\).
Then exactly
\[
 \begin{split}
 \Delta\mathsf H&=(t-t_0)\mathsf W+
                  \Delta x_+\mathsf U_++\Delta x_-\mathsf U_-,\\
 \Delta E&=2\Re\langle F_{t_0}c_0,\Delta F c_0\rangle
                                      +\|\Delta F c_0\|^2,\\
 \Delta\rho&=\frac{\Delta N/k-\rho_{t_0}\Delta E}{E_t},\\
 \rho_t\mathsf H_tc_0-\rho_{t_0}\mathsf H_{t_0}c_0
             &=\rho_t\Delta\mathsf Hc_0+
                             \Delta\rho\,\mathsf H_{t_0}c_0 .
                                                               \tag{5.2}
 \end{split}
\]
All radiation cross terms and the linked load remain. Equations (5.1)–(5.2) are finite-difference identities, not derivatives of a \(C^0\) asymptotic error. The original positivity \(3/4<\rho<5/4\) and positive row strengths ensure admissibility, but give no signed \(X\) comparison of (5.2) with \(R_{\rm in}\).

### 5.2 Full physical coefficients, complement and six roots

Let \(w^{\rm phys}_{h,t,j}\), \(j=1,2,3\), be the complete lifts, \(v^{\rm phys}_{h,t}\) the complementary/background field, and \(F^{\rm phys}_{h,t}\) the full ordinary far-field matrix of the lifts. The exact equations are
\[
 Z_t=t_h^2 A_t-ik(F^{\rm phys}_{h,t})^*F^{\rm phys}_{h,t},
 \quad b^{\rm phys}_t=4\pi F^{\rm phys}_{h,t}(-d),\quad
 Z_t\alpha_t=b^{\rm phys}_t,\quad
 U_{D_t}=w^{\rm phys}_{h,t}\alpha_t+v^{\rm phys}_{h,t}.  \tag{5.3}
\]
\(A_t\) is the real symmetric matrix obtained from AFFC (3.5). To make its dependence explicit, for the limiting source let \(G_t=F_t^*F_t\), \(b_t=4\pi F_t(-d)\), \(c_t=\rho_tc_0=x_c+iy_c\), and \(b_t=u_b+iv_b\). The inherited real-column source construction gives real \(G_t\). Set
\[
 X_c=[x_c,y_c],\quad Y_c=[u_b-kG_ty_c,\ v_b+kG_tx_c],
 \quad Q_c=X_c(X_c^TX_c)^{-1/2},\
 R_c=Y_c(X_c^TX_c)^{-1/2},
\]
\[
 A_t=R_cQ_c^T+Q_cR_c^T-Q_c(Q_c^TR_c)Q_c^T.
\]
The quotient defining \(\rho_t\) implies
\(\Im(c_t^*b_t)+k c_t^*G_tc_t=0\). Therefore \(X_c^TY_c\) is symmetric. Since \(X_c\) has rank two, direct multiplication gives \(A_tX_c=Y_c\), or \((A_t-ikG_t)c_t=b_t\), including its third equation. All six equations \(\Re Z_t=t_h^2A_t\) are enforced on the original root branch; \(A_t\) is not an independent control.

At the fixed positive \(h\), define
\[
 \widehat{\mathsf H}_t=t_h^{-1}w^{\rm phys}_{h,t},\
 \widehat F_t=t_h^{-1}F^{\rm phys}_{h,t},\
 \widehat G_t=\widehat F_t^*\widehat F_t,\
 \widehat b_t=4\pi\widehat F_t(-d),\
 M_t=A_t-ik\widehat G_t,\
 \gamma_t=t_h\alpha_t=M_t^{-1}\widehat b_t.             \tag{5.4}
\]
The original Gram-transfer threshold gives \(\widehat G_t\ge g_K I/2\).
For any \(z\in\mathbb C^3\),
\[
 \|M_tz\|\|z\|\ge|\Im(z^*M_tz)|
     =kz^*\widehat G_tz\ge kg_K\|z\|^2/2.
\]
Thus \(\|M_t^{-1}\|\le2/(kg_K)\). This controls the normalized loaded inverse, not a signed response or a small forcing increment.

The exact finite-difference relations are
\[
 \begin{split}
 \Delta\gamma&=M_t^{-1}
          [\Delta\widehat b-\Delta M\,\gamma_{t_0}],\\
 \Delta M&=\Delta A-ik\Delta\widehat G,\qquad
 \Delta\widehat b=4\pi\Delta\widehat F(-d),\\
 \Delta\widehat G&=\widehat F_{t_0}^*\Delta\widehat F
       +(\Delta\widehat F)^*\widehat F_{t_0}
       +(\Delta\widehat F)^*\Delta\widehat F .
                                                               \tag{5.5}
 \end{split}
\]
In particular \(\gamma_{t,3}\) is retained and need not vanish. The limiting \(c_t=\rho_tc_0\) has third component zero only because its full interpolation equation is solved; this does not set the physical third component to zero.

One can also display the exact correlated transfer defect. Let
\(\delta F_t=\widehat F_t-F_t\),
\(\delta b_t=\widehat b_t-b(\mathsf H_t)\),
\(\delta G_t=\widehat G_t-F_t^*F_t\),
\(\delta\mathsf H_t=\widehat{\mathsf H}_t-\mathsf H_t\).
Since \((A_t-ikF_t^*F_t)c_t=b(\mathsf H_t)\),
\[
 \gamma_t-c_t=M_t^{-1}(\delta b_t+ik\delta G_tc_t),       \tag{5.6}
\]
\[
 U_{D_t}-(U_C+\mathsf H_tc_t)
 =(v^{\rm phys}_{h,t}-U_C)+\delta\mathsf H_tc_t
  +\widehat{\mathsf H}_tM_t^{-1}
                            (\delta b_t+ik\delta G_tc_t). \tag{5.7}
\]
Here \(\delta G=F^*\delta F+\delta F^*F+\delta F^*\delta F\) and
\(\delta b=4\pi\delta F(-d)\). AFFC's \(E_+(h)\) bounds this complete expression, including the background, all lifts and full forcing cancellation. For anchored differences its supplied bound is \(2E_+(h)\), not a derivative estimate.

Exact differentiation at fixed \(h\), if used, must differentiate the complete moment-complement equations as well as
\[
 u_h'(t)=(D_u\Re Z)^{-1}
       [t_h^2 A_t'-D_\beta\Re Z\,\beta'(t)].            \tag{5.8}
\]
AFFC/W4 pays finite constants for this system and physical maps. It supplies no new favorable signed bound for (5.5). There is no need to assert an unavoidable unnormalized \(t_h^{-2}\) loss in (5.4); the outstanding issue is the actual linked increment. Neither the full inverse nor a complement is discarded.

### 5.3 Exact aperture-measure comparison in the full observation norm

On the fixed housing wall \(\Gamma_\delta\), set
\[
 d\mu_{t,j}=t_h^{-1}\operatorname{Tr}_\Gamma
                    w^{\rm phys}_{h,t,j}\,dS,\qquad
 d\nu_{{\rm bg},t}=\operatorname{Tr}_\Gamma
                    (v^{\rm phys}_{h,t}-U_C)\,dS,
\]
\[
 \nu_t=\sum_{j=1}^3\gamma_{t,j}\mu_{t,j}+\nu_{{\rm bg},t}.
                                                               \tag{5.9}
\]
These are actual complex physical-area measures with their moving aperture supports. The exterior fields satisfy
\[
 U_{D_t}=U_C+E_\delta\nu_t,\qquad
 {\cal P}\nu:=\int_{\Gamma_\delta}K_y\,d\nu(y)
                     =\operatorname{Obs}E_\delta\nu.             \tag{5.10}
\]
Indeed the difference is outgoing, solves the homogeneous equation in the entire exterior of the housing after the complete lift/background forcing cancellation, and has the displayed trace. Complete Dirichlet uniqueness gives (5.10).
The supplied bounded total variation, mass-error and aperture-diameter estimates justify the finite-measure integrals against the continuous \(X\)-valued kernel. They do not assert total-variation convergence to point masses.

At the two parameters, exactly
\[
 \Delta\nu=\sum_{j=1}^3\mu_{t,j}\Delta\gamma_j
                 +\sum_{j=1}^3\gamma_{t_0,j}\Delta\mu_j
                 +\Delta\nu_{\rm bg},\qquad
 R_t=R_{\rm in}-{\cal P}\Delta\nu.                      \tag{5.11}
\]
Combining (5.5) with (5.11) exhibits the physical correlation of all coefficients, Gram/load changes, mouth traces and complementary fields.

Define the real signed gain
\[
 {\cal J}(t)=2\Re\langle R_{\rm in},{\cal P}\Delta\nu\rangle_X
                              -\|{\cal P}\Delta\nu\|_X^2.
\]
With \(a_{\rm in}(y)=\langle R_{\rm in},K_y\rangle_X\), its complete kernel expression is
\[
 \boxed{{\cal J}(t)=
 2\Re\int a_{\rm in}(y)\,d\Delta\nu(y)
 -\int\!\!\int{\cal H}(y,z)\,
                  d\overline{\Delta\nu}(y)\,d\Delta\nu(z).}       \tag{5.12}
\]
This is an exact full-physics test, not a replacement by an arbitrary Hilbert vector or a radiation-only Gram.

The one first open arrow for the main task is
\[
 \boxed{\exists\,t\in(3/5,1]\quad
              {\cal J}(t)\ge\tfrac34 e_{\rm in}^2.}              \tag{OPEN}
\]
To see the equivalence, expansion of (5.11) gives
\(\|R_t\|_X^2=e_{\rm in}^2-{\cal J}(t)\).
The original selectors bound absolute transfer errors and ensure geometry; they supply neither a lower bound on the first integral of (5.12) nor the needed comparison with the second. Positivity of strengths is not positivity of these complex measures or their pairing with \(R_{\rm in}\). Radiation passivity is positivity in a different quadratic form. The observed coefficient bound from (5.4) therefore does not close (OPEN).

### 5.4 Independent complete-operator reconstruction of the same gap

Rebase the actual source maps by \(\Theta_t=\Phi_{\rm src}(t)\Phi_{\rm src}(t_0)^{-1}\). On the complete fluid \(\Omega_{\rm in}=B_{45/k}\setminus\overline{D_{\rm in}}\), use the pulled coefficients
\(C_t=j_tF_t^{-1}F_t^{-T}\), \(F_t=D\Theta_t\), \(j_t=\det F_t\).
Here \(F_t\) denotes the deformation gradient only in this subsection, not the far-field matrix in §5.1.
The exact form is
\[
 \langle{\cal A}_tu,z\rangle
 =\int_{\Omega_{\rm in}}
      (C_t\nabla u\cdot\nabla\bar z-k^2j_tu\bar z)
       -\langle\Lambda_{45}^+\operatorname{Tr}u,\operatorname{Tr}z\rangle.
\]
The domain has zero trace on the entire inner wall; the exact DtN contains every spherical harmonic. Since the maps are the identity near sphere45, the load
\(f_p(z)=\langle\partial_rp-\Lambda_{45}^+p,\operatorname{Tr}z\rangle\)
is fixed. Write \(u_t={\cal A}_t^{-1}f_p\).
Subtracting the two equations gives
\[
 R_t-R_{\rm in}
 ={\cal O}{\cal A}_t^{-1}({\cal A}_t-{\cal A}_{t_0})u_{\rm in},
\quad
 d_t:=\varepsilon_t-\varepsilon_{t_0}
 ={\cal O}{\cal A}_t^{-1}({\cal A}_t-{\cal A}_{t_0})u_{\rm in}
                                      +S(t-t_0)l.              \tag{5.13}
\]
\({\cal O}\) observes only outgoing differences; the total plane-loaded field is not declared outgoing. Formula (5.13) agrees with (5.11), with \(R_t-R_{\rm in}=-{\cal P}\Delta\nu\).

For \(p_\parallel=(R_{\rm in},l)_{\mathbb R}\),
\(z=R_{\rm in}-p_\parallel l\), and
\(d_t=d_\parallel l+d_\perp\), real orthogonality gives
\[
 \|R_t\|^2=
 [p_\parallel-S(t-t_0)+d_\parallel]^2+\|z+d_\perp\|^2.    \tag{5.14}
\]
This includes the transverse error. Even an estimate \(d_t=0\) would leave the actual transverse component and the available projected travel to be compared. The generic W5 Hilbert diagnostic illustrates that logical issue only; it supplies no physical counterexample.

## 6. Comparison table and exact scope

| Quantity | Original retained information | Author deduction here | Evaluated / accepted in W6? |
|---|---|---|---|
| A- | Nonzero; odd response within delta z0/8 of delta Z0 | [49/64,81/64] delta²z0² | No numeric value; no review |
| C | v0 in [7z0/8,9z0/8] | Same squared interval | No numeric value; no review |
| G | >=47delta z0²/64 (weaker retained bound delta z0²/2) | >=49delta z0²/64 | No numeric value; no review |
| gamma | Positive | >=31/32 | Exact selector consequence; no review |
| A+ | Complete passive term retained, no relative bound | Strictly positive quadratic (2.3) with signed cross term | No sized lower ratio; no review |
| eta | 0<eta<=1 | 0<eta<1 and sandwich (2.6) | No certified threshold interval |
| r_delta | Exact linked quotient; no original uniform small-gap bound | (3.1), cancellation and eventual O(1) tail diagnostic | No selected-gap numerical estimate |
| b | Correlated with epsilon_0; [15eta/64,17eta/64] | [(eta-alpha)/4,(eta+alpha)/4], <=33/128 | Re-proved candidate; no review |
| epsilon,H_out | Original source/physical and outer response bounds | (4.1)–(4.2), retaining actual correlations in (5.5)–(5.12) | No signed secant gain |
| e_in | W4 positive first-half endpoint | >=203S/1920 from frozen caps | Re-proved candidate; no review |
| physical response | Complete C0 box transfer and same-root smoothness | Exact loaded/aperture signed test (5.12) | (OPEN) unpaid |
| endpoint/cost | Whole remaining family safe; finite path prices | No new endpoint chosen; resource account in RESOURCE_DELTA.md | No second half |

The sharpened odd comparison is useful diagnostic information, but it does not change the task's second-half eligibility decision. The scalar strengthening and conditional margin are already W5/task candidates, not new carrying results. The appropriate finite outcome is therefore W6_NO_NEW_CARRYING_ESTIMATE, not a claim of accepted comparison or impossibility.

## 7. What would follow from the open arrow, and what has not been done

If (OPEN) were proved, continuity on the already safe compact interval would give a first level \(t_{\rm out}\) with \(e_{\rm out}=e_{\rm in}/2\ge203S/3840>0\). A strict test at \(t_*\) would put \(t_{\rm out}<t_*\); a non-strict test permits equality. The source velocity is unchanged by rebasing, so the additional debit would be at most \((t_{\rm out}-3/5)C_{{\rm src},m}\le(2/5)C_{{\rm src},m}\), with the complete physical map/inverse/normal/area and root costs.

This implication is not an endpoint construction in this package because (OPEN) is not proved. In particular there is no claimed new outgoing45/incoming56 endpoint pair, no copied endpoint inverse constants, no normalized residual at a fictitious endpoint, and no successor consumer. The independent incoming56 reconstruction, actual q-zero and nonzero charts, physical densities/inverses, optical denominators and the actual Y2 numerator would all still have to be established at that endpoint, as the task requires.

No +Q flow, numerical scattering or geometry search, alternate parameter choice, third half or infinite CB iteration was undertaken. A finite half would itself remain far short of a CB counterexample.
