# W6 packet001 complete ordered proof

Read with MATHEMATICAL_STATEMENT.md. All bodies below are exact author bytes decoded as UTF-8 and separated by headings; original byte-identical files are retained under authors/. Status sentences in author originals record their pre-review stage and remain unmodified. No proof of the open half-block arrow is asserted.


# Part I. Frozen witness and exact selector audit

# W6 frozen-witness audit

Author-only finite package. RH_MODE = RETHLAS_ONLY. History visibility: the task, its bound local source packet, and this author's own workspace memory. No new model, verifier, native registration, Pharos process, or Goal was started. The explicit finite dispatch governs this assignment.

## 1. What is actually frozen

The record freezes an existentially selected physical instance, not a table of evaluated numerical parameters. This is stated explicitly in the original W1 parameter window embedded at W5 SUBMITTED_PROOF.md:3013–3070, especially 3015. The audit searched the bound source packet, not external paths named in its provenance metadata. Hashes and actual reading coverage are in SOURCE_READ_LEDGER.json.

| Object | Recorded construction | Numerical/algebraic witness available? |
|---|---|---|
| k,d,p | Arbitrary prescribed k>0, d in S²; p(x)=exp(ik d·x), coefficient one | Exact symbolic data; no evaluated k,d |
| B0 | Axis d, major radius 32/k, minor radius 8/k; exact torus parametrization | Explicit algebraic geometry in the fixed frame, conditional on k,d |
| q0,W0 | Actual full scattering conormal and its analytic collar continuation | Defined by the complete PDE; no evaluated field |
| theta_* | A phase point selected from a specified nonempty open set, avoiding finitely many antipodal zeros | Existential choice; no chosen coordinate |
| bump and f_N | Real odd two-lobe bump, then a finite symmetric Fourier cutoff satisfying response errors | Existential bump/cutoff; no N or coefficient array |
| delta | One positive gap satisfying the phase, response, collar and geometry predicates below | Existential choice; no numeric value or certified interval locating it |
| L,V0,eta | Complete fields on that same choice; eta>0 follows from the original pairing proof | Exact definitions and bounds; no evaluated Gram entries |
| n | First admissible finite even integer for the retained predicates | An exact selection rule, not an evaluated integer |
| routes, row perturbations, feedback | One finite admissible design with the specified clearances and contractions | Existence and formulas; no coordinate/row realization in the bound packet |
| h | First sufficiently small positive dyadic satisfying the full list | An exact selection rule, not an evaluated exponent |
| six roots | Unique root in the prescribed contraction ball for each point of the fixed path | Implicit exact branch; no evaluated root vector |
| B=B_a | Already executed W1 outer rule, a=(I,V0)_R/(4v0²) | Fixed through the actual I, not a fresh control |
| D_in | The actual retained source material at t0=3/5 after W4 | Fixed by the above instance; no separate mesh/geometry certificate |

Here the W6 notation t0=3/5 is the entrance parameter. AC6's unrelated step-size constant called t0=1/4 is not substituted for it. The field L_delta in AC6 is observed to obtain the vector L used here.

The absence of evaluated choices does not prevent universal deductions from their predicates. It does prevent claiming a numerical test on an instantiated body. No missing choice has been filled in during W6.

## 2. Exact macroscopic predicates

The original physics and norms are AC6:21–104. With e3=d,

    Y0(theta,phi)=((32/k+(8/k)cos theta)cos phi,
                  (32/k+(8/k)cos theta)sin phi,(8/k)sin theta),
    T=diag(-1,-1,1), q0=partial_nu U_B0,
    Y_delta=Y0-delta nu0,
    J_delta=(8/k-delta)(32/k+(8/k-delta)cos theta).

The normal is the material normal into fluid. P_delta,y is a Poisson column per unit physical area, so its integral uses dS, with J_delta only once in the coordinate quadrature.

1. **Phase point** (AC6:311–368): choose theta_* in

       {theta: Im(conj(q0(theta)) q0'(theta)) != 0}

   with q0(theta_*+pi) != 0. For the originally permitted small gaps this implies Im(conj(g_delta(theta_*))g_delta'(theta_*)) != 0 and g_delta(theta_*+pi) != 0. There is no maximization of an observation Gram or half-block margin.

2. **Profile** (AC6:576–612): put y=Y0(theta_*+pi,pi) and

       Z0=-J0(theta_*+pi) q0(y) Obs(P0,y-P0,Ty)/2,
       z0=||Z0||_X>0.

   Choose a disk O about y disjoint from TO with q0 nonzero there, and a nonnegative smooth beta supported in O with integral beta dS0=1. Set f_lob=-J0(beta-beta composed T)/2. The disk is small enough that its response differs from Z0 by at most z0/16 in Y. Choose a real symmetric rectangular Fourier cutoff, keeping only odd phi frequencies, so

       |Sigma| K0 Q0 ||f_N-f_lob||_infinity <= z0/16.

   Freeze f=f_N and every derivative norm F_j. Consequently V0=Obs E0(q0 f) is odd and ||V0-Z0||_Y<=z0/8. This is a response approximation to the odd point-pair field, not an even-energy selector.

3. **Gap** (AC6:614–631, 983–992): choose one delta so that

       ||delta^-1 L^- - Z0||_Y <= z0/8,

   together with the phase predicates, the pre-existing complete inverse/collar and geometric smallness conditions, 4delta<epsilon_available and delta<1/(2k). This yields G=(L^-,V0)_R>=47delta z0²/64>0 (the stated retained bound also uses delta z0²/2). Freeze L,ell,v0,eta,mu=eta/8 and all outer response reserves. No condition on A+/A-, on the sign of the even cross term, on eta<=1/2, or on the later half-block margin is imposed.

4. **Outer neighborhood** (AC6:633–832 and the W1 window): the full pulled outgoing inverse, collar regularity, shape derivatives, scalar conormal factors and physical area factors are fixed before the finite design. They supply finite constants and the original first-step reserve. They do not select an optimal even part of L.

## 3. Exact finite-source and h predicates

AC6:983–1093, AFFC:411–631, 763–1016, and the W1 window at W5:3013–3070 bind these to the same original witness. W4:45–92 and 500–552 binds their uniformity at the already frozen n,h.

The first admissible even n>=max(8,N_affc), s=2pi/n, must satisfy:

- the shifted n by n product quadrature, total real row perturbation at most s^8, required distinct directions and nonzero first/third coordinates;
- the one fixed nonzero horizontal feedback row, its contraction at most 1/4, and exactly n² routes/channels; physical feedback scale s³/k;
- full three-column radiation Gram >=lambda_min(G0)I/2 and 3/4<rho<5/4, linked original-plane load, positive strengths, invertible balancing determinant and contraction at most 1/4, protected source-zero margins;
- s<=1, max(1,C_R)s<=ell eta/32, max(1,C_R)s<=ell/64, S=s²ell<=e_*/8;
- the W1 optical addition (1+eta/16)S<=E_opt.

At that n, all rows, endpoints, directions, disjoint routes, route clearances and supports are frozen. The strength box keeps sigma_w in [1/2,5/2], sigma_+ and sigma_- in [1/2,3/2], and ordinary strengths in their original small interval about one. K_A is the originally bounded real symmetric target box. Its full Gram lower bound g_K>0 and the finite-endpoint separating reserve d_n>0 are retained. The latter compares with the old outer body and is not a second-half lower or upper bound for the changed B.

The first sufficiently small dyadic h=2^-N_h satisfies all of:

    h<h_geo, h max_Kbeta|beta|<=1/2, Delta_G(h)<=g_K/2;
    all full complementary-inverse and six-root thresholds on Kbeta x KA;
    mouths within fixed caps, feedback diameter<(s³/k)/8;
    Eplus(h)<=min(S eta/32,S/64,d_n/4);
    C_Psi E_q,1(h)<=lambda_min r_s/64, E_q,2(h)<=1;
    C_X E_q,1(h)/[min_t|B_t| min(1,s³/k)]
                     <min(j_* r0/32,j_*/32).

The actual radii are ell_p h(1+h beta_p)/k, with the prescribed rounded junctions and smoothing width h²/100 in dimensionless coordinates. All six equations Re Z=t_h² A, t_h=h³exp(-mu_ch/h), hold on the same unique branch |u_h|<=C_Ah³. The path uses beta_p(t)=beta_p(0)+mu_ch^-1 log sigma_p(t); the original two balancing variables x_+(t),x_-(t) and all linked coefficients change as specified, not freely.

These are value, geometry, complement, root and spatial-conormal controls. Their list contains no signed anchored secant estimate in X and no small parameter derivative estimate obtained by differentiating Eplus.

## 4. Status and the consequence of the audit

W4's fixed review accepts its scoped first-half result and applicability binding (fact bd62f7fad5a34b2f). It does not recertify every historical construction. W5's fixed review says accepted=false, verdict=wrong; it provides no partial accepted fact. The old native registration remains BLOCKED. This author's successful local memory calls do not change that status.

The most useful additional consequences of the existing selectors are derived, not assumed, in ACTUAL_COMPARISON.md: the odd-direction cosine is at least 31/32, and the even energy is a strictly positive quadratic with its actual signed cross term retained. Neither quantitatively controls the relative even energy enough to pay a half-block. The second attack therefore follows the complete loaded response, rather than stopping at the unevaluated eta.

No extra restriction such as A+>=3A-, eta<=1/2, a smaller h, or a different f_N can be imposed on this frozen member. Such a restriction would be a future initial-design selection, not W6.


# Part II. Actual Gram and complete signed physical response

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


# Part III. Incoming-DtN coefficient and auxiliary full-field limit

# W6: the actual passive coefficient and its auxiliary-gap limit

Author-side bounded INTERFACE assessment, 2026-10-26. RH_MODE=RETHLAS_ONLY.
History visibility: the supplied W6 packet, bound local sources, and this role's own native memory. No independent verification was requested or performed. Nothing in this file is an accepted fact or a solution of the remaining-path halving problem.

The proposed incoming-DtN identity has the correct sign and normalization. The finite auxiliary-gap limit follows from the supplied full inverse/collar ingredients after the nonzero-boundary-data step below. The estimates obtained here do **not** pay a second-half comparison at the previously frozen gap.

## 1. Source boundary, hypotheses, and notation

The mathematical inputs are the exact local originals:

* AC6, historical identifier `ac6edaca56e3ddfa`, `input/sources/AC6.md`, SHA-256 `20e70b323da6fa057ad2c598f9c218ea7d424935318fd8576546b48c7645a18c`.
* AFFC, historical identifier `affc6ad13adab66d`, `input/sources/AFFC.md`, SHA-256 `564e8b7342aed0d9816ad4a33cc72e218f1a5336e0ecd9ea7997baa16cdc20b4`.

Both were personally read in full, including their statements and proofs. Bound-source provenance is not a fresh certification of their historical foundations. The present argument uses their explicit full PDE, reciprocity, weak inverse, collar regularity and kernel interfaces. The separately supplied W4/W5 review records establish historical status only: W4 accepted scoped fact `bd62f7fad5a34b2f`; W5 `accepted=false`, `verdict=wrong`. No W5 theorem is imported here. No external-paper theorem is newly imported.

Keep the actual coefficient-one plane, k>0, B0, W0, complete own exteriors, and physical material normal. Put Sigma=partial B0, q=partial_nu W0 on Sigma. In the auxiliary family let

\[
 \Gamma_t=\{x-t\nu(x):x\in\Sigma\},\quad C_t\text{ its inner torus},
 \quad \iota_t(x)=x-t\nu(x),
 \quad g_t=W_0|_{\Gamma_t},\quad h_t=\partial_{\nu_t}W_0|_{\Gamma_t}.
\]

The letter t in this file is **only an auxiliary gap**, not the source-path parameter in W6. Denote the already frozen physical gap by delta_f. Taking t to zero performs no deformation, retuning, or reselection of that frozen instance.

E_t^+ is the complete outgoing Dirichlet solver, Lambda_t^+ its material-normal DtN. If C denotes complex conjugation, define

\[
 E_t^-\phi=C E_t^+ C\phi,\qquad
 \Lambda_t^-\phi=C\Lambda_t^+ C\phi.
 \tag{1}
\]

These are complex-linear incoming operators. In particular Lambda_t^- g is **not** the pointwise conjugate of Lambda_t^+ g. Superscript infinity always means ordinary far field; FF4 is 4pi times it. The observation Obs has the full FF4 H2 sphere term and the original annular H2 norm. Inner products are conjugate-linear in the first slot.

Fix the AC6 point x=y=Y0(theta_*+pi,pi), and write y_t=iota_t(y), J_t=J_t(theta_*+pi). Unless a variable is displayed, g_t and h_t in scalar products below are evaluated at y_t. The quantity q(y) is nonzero by the original phase-point selection.

The full column map, direction, and passive derivative are precisely

\[
 H_{t0}=E_t^+(\Re g_t,\Im g_t,\cos\varphi),\quad c_0=(1,i,0)^T,
 \quad D_t=J_tP_{t,y_t}(\Re g_t,\Im g_t,\cos\varphi)(y_t)^T,
\]
\[
 \mathcal E_t=\|(E_t^+g_t)^\infty\|_{L^2(S^2)}^2>0,
 \qquad
 r_t=\frac{-\Im(c_0^*b(D_t))
       -2k\Re\langle (E_t^+g_t)^\infty,(D_tc_0)^\infty\rangle}
                  {k\mathcal E_t},\qquad
 b(D_t)=4\pi D_t^\infty(-d).
 \tag{2}
\]

This is AC6 S2, equivalently AFFC S5 and proof (4.2)-(4.3). It is the actual derivative of rho at H_t0 in direction D_t. The three-column definition has not been replaced by an independently chosen load. The third component disappears from the particular contractions with c0 because c03=0; it is not deleted from the system.

## 2. Complete kernel, distributional meaning, and flux signs

At any fixed t, the bilinear outgoing Green identity gives symmetric Dirichlet Green kernel G(x,z)=G(z,x). Its material-normal derivative is the Poisson column **per unit physical area**. Its two normal derivatives give the transpose-symmetric distributional kernel of Lambda_t^+; away from the diagonal it is K_z(x) in AFFC. The real hypersingular part is interpreted as the full DtN distribution, not as an unregularized integral of its off-diagonal r^-3 expression.

Set

\[
 B_t=\frac{\Lambda_t^+-\Lambda_t^-}{2i}.
 \tag{3}
\]

Conjugating the complete outgoing problem produces (1), since k and every coefficient and normal are real. Transpose symmetry implies that the L2 physical-area adjoint of Lambda_t^+ is Lambda_t^-. Thus B_t is the Hermitian imaginary part as well as the operator with the coefficientwise imaginary kernel.

For clarity its complete identity, including any potential diagonal term, follows directly from Green's identity. Let u=E_t^+phi, v=E_t^+psi for smooth traces. On the exterior truncated at radius R, the domain normal on the inner wall is -nu_t. The boundary skew identity is therefore

\[
 \langle\phi,\Lambda_t^+\psi\rangle
 -\langle\Lambda_t^+\phi,\psi\rangle
 =\lim_{R\to\infty}\int_{S_R}
 (\bar u\partial_rv-\partial_r\bar u\,v)\,dS
 =2ik\langle u^\infty,v^\infty\rangle.
 \tag{4}
\]

Consequently, if T_t phi=(E_t^+phi)^infinity,

\[
 B_t=kT_t^*T_t,\qquad
 B_t(x,z)=k\int_{S^2}\overline{P_{t,x}^\infty(\omega)}
                          P_{t,z}^\infty(\omega)\,d\omega.
 \tag{5}
\]

This is the complete version of AFFC (1.3). The kernel on the right is smooth jointly in x,z by AFFC (1.5)-(1.6); (4) excludes an extra imaginary distribution supported on the diagonal. Since it is also the imaginary part of a symmetric kernel, it is real and symmetric. None of this makes Lambda_t^+ itself real. For complex g, B_t g need not be real and is not Im(Lambda_t^+g).

The full DtN applied to smooth g has a classical smooth value at y_t. Only the smooth kernel B_t is integrated pointwise below. No singular diagonal K(y_t,y_t) is assigned a value. P_y's singular wall trace is irrelevant to its smooth separated annulus/far-field observations.

## 3. The exact same-field identity

The continuation and actual total field satisfy

\[
 W_0=U_{C_t}+E_t^+g_t,\qquad q_{C_t}=h_t-\Lambda_t^+g_t.
 \tag{6}
\]

Indeed their difference is outgoing with trace g_t, so complete uniqueness identifies it. The plane-wave test in AFFC (1.5), or AC6 (2.12), at omega=-d is the original physical plane p. Hence

\[
 4\pi P_{t,y_t}^\infty(-d)=q_{C_t}(y_t),
 \quad D_tc_0=J_tg_t(y_t)P_{t,y_t},
 \quad c_0^*b(D_t)=J_t\overline{g_t(y_t)}q_{C_t}(y_t).
 \tag{7}
\]

The conjugation in the last identity is forced by c0*: its row contraction is Re g-i Im g. In contrast Dc0 uses g, not bar g.

Use the real symmetric kernel in (5), with physical dS_z, to compute

\[
\begin{split}
 k\langle (E_t^+g_t)^\infty,P_{t,y_t}^\infty\rangle
 &=\int_{\Gamma_t}\overline{g_t(z)}B_t(z,y_t)\,dS_z
 =\overline{(B_tg_t)(y_t)},\\
 2k\Re\langle (E_t^+g_t)^\infty,(D_tc_0)^\infty\rangle
 &=2J_t\Re\{\overline{g_t(y_t)}(B_tg_t)(y_t)\}.
\end{split}\tag{8}
\]

Substituting (6)-(8) in (2) and using Lambda_t^-=Lambda_t^+-2i B_t gives

\[
 \boxed{r_t=
 \frac{J_t\{\Im[\overline{g_t(y_t)}(\Lambda_t^-g_t)(y_t)]
                 -\Im[\overline{g_t(y_t)}h_t(y_t)]\}}
 {k\|(E_t^+g_t)^\infty\|_{L^2}^2}.}
 \tag{9}
\]

This holds at the same frozen gap delta_f without any new smallness condition, whenever the original objects in (2) are defined. It is an identity, not yet a small or sign-definite estimate.

There is precisely one J_t, from the coordinate quadrature row. The column itself is per physical area. Pulling an integral to Sigma introduces dS_Gamma=(J_t/J0)dS_Sigma, not another factor at a point column. The numerator in (9) uses the physical scalar normal, without a surface determinant. If the denominator is written using FF4 instead, (9) becomes 16pi^2 J_t times the displayed bracket divided by k||FF4(E_t g_t)||_L2^2. There is no 4pi factor left in (7)'s load.

An independent algebraic sign check uses the same physical fields. Allow the point y to run over the wall and denote the associated derivative by r_t(y). Linearity of the derivative in D and the physical-area Poisson formula give

\[
 \int_{\Gamma_t}\frac{r_t(y)}{J_t(y)}\,dS_y
 =D\rho(H_{t0})[H_{t0}]=-1,
 \tag{10}
\]

because rho((1+a)H_t0)=1/(1+a) near a=0. In (9), the W0 term integrates to zero: apply the real Helmholtz flux identity to the shell between Gamma_t and Sigma, where W0=0 on Sigma. Also
Im<g,Lambda^-g>=-k||T_tg||^2 by (4)-(5). Thus (9) gives exactly (10). The outgoing-only version would give +1 and is false. Formula (10) is a mean identity, not the sign of r_t at the selected point.

## 4. Moving DtN with nonzero boundary data: the missing regularity step

This step is derived from AC6 (2.1)-(2.6) and §§5.1-5.4, rather than assuming that a fixed-domain DtN bound is uniform as t varies.

Work on Omega=B_(45/k) minus closure(B0) with V the zero-inner-trace H1 space. Use the real parallel map Psi_t of AC6 (2.1), identity near S45, and the full pulled weak operator

\[
 A_t(u,v)=\int_\Omega(M_t\nabla u\cdot\nabla\bar v-k^2j_tu\bar v)
             -\langle\Lambda_{45}^+\operatorname{Tr}u,\operatorname{Tr}v\rangle.
 \tag{11}
\]

All outgoing Hankel multipliers are retained. On an auxiliary interval 0<=t<=t_bar within the AC6 coefficient/collar neighborhood, choose the following **ingredient bounds**, using fixed equivalent chart norms. They are not names for the desired DtN error:

* K=2 kappa0 bounds ||A_t^-1||, by kappa0||A_t-A0||<=1/2.
* a_* bounds the extended weak form H1(Omega) to V*; a_1 t bounds its difference. These come from the determinant/inverse matrix formulas and the fixed sphere trace term.
* ell_* bounds ||L_t u||_H2 by ell_*||u||_H4 on the needed collar; ell_1 t bounds ||(L_t-L0)u||_H2. Finite Leibniz sums of the W3,infinity coefficient bounds in AC6 (2.4)-(2.5) give both.
* C_reg is the uniform zero-trace H4 collar estimate in AC6 (2.4), using sufficiently many fixed nested collars. For multiple applications take the maximum of their finitely many constants.
* Choose a fixed real collar lift R phi=chi_lift(r)phi(y), extended by zero before S45. It has trace phi and bounds R_1:H4(Sigma)->H1(Omega), R_4:H4(Sigma)->H4(Omega). Product and chart derivatives through order four bound these constants explicitly from the fixed collar and cutoff.
* C_tr bounds the normal trace H4 to C1(Sigma), via H^(5/2)(Sigma) and the stated two-dimensional embedding. C_obs is AC6 §5.3's full outgoing sphere observation bound from H1(Omega) to Y_plus.

Here ell_* and ell_1 concern differential coefficients; a_* and a_1 concern weak forms, including the fixed trace operator. In their difference the outer DtN cancels. Enlarging these finite ingredient bounds does not impose a new physical restriction. Their numerical values are not provided by the bound source packet.

For fixed phi in H4(Sigma), pull E_t^+(phi composed iota_t^-1) to Omega and call it u_t. The exact construction is

\[
 u_t=R\phi+v_t,\qquad v_t=-A_t^{-1}(A_tR\phi),\qquad v_t\in V.
 \tag{12}
\]

The lift is not a physical load choice: it is a representation of the prescribed Dirichlet solution. Put

\[
 B_1=(1+Ka_*)R_1,\quad
 B_4=R_4+C_{\rm reg}(\ell_*R_4+Ka_*R_1),
\]
\[
 D_1=Ka_1B_1,\qquad
 D_4=C_{\rm reg}(\ell_1B_4+D_1).
 \tag{13}
\]

Then ||u_t||_H1<=B1||phi||_H4, and ||u_t||_H4 on an outer nested collar <=B4||phi||_H4. Indeed L_t v_t=-L_t R phi and the weak inverse bounds v_t. The difference w=u_t-u0 has zero trace and obeys

\[
 A_tw=-(A_t-A_0)u_0,\qquad L_tw=-(L_t-L_0)u_0.
\]

First the weak identity gives ||w||_H1<=D1 t||phi||_H4. The second identity and the next collar estimate give ||w||_H4<=D4 t||phi||_H4. This proves strong convergence; it is not inferred just from H1 convergence.

At a parallel wall the physical unit normal equals nu0, F_t nu0=nu0 and F_t^-1 nu0=nu0. Thus even for **nonzero trace**,

\[
 (\partial_{\nu_t}E_t^+\phi_t)\circ\iota_t
 =\nu_0\cdot F_t^{-T}\nabla u_t=\partial_{\nu_0}u_t.
 \tag{14}
\]

A general graph with nonzero trace would require the tangential terms; the zero-trace normal identity alone would not justify this step. Define pulled DtN maps \widehat Lambda_t phi=(Lambda_t(phi composed iota_t^-1)) composed iota_t. Equations (13)-(14) prove

\[
 \|\widehat\Lambda_t^\pm\phi\|_{C^1}\le C_{\Lambda0}\|\phi\|_{H^4},
 \quad
 \|(\widehat\Lambda_t^\pm-\Lambda_0^\pm)\phi\|_{C^1}
       \le C_{\Lambda1}t\|\phi\|_{H^4},
 \quad C_{\Lambda0}=C_{tr}B_4,\ C_{\Lambda1}=C_{tr}D_4.
 \tag{15}
\]

Incoming estimates have the same constants because conjugation is an isometry and changes the full outgoing sphere operator to the incoming one. This is the same-domain conjugate problem at S45, not an inference about any separate endpoint incoming56 problem.

Likewise the observation maps satisfy uniform and difference bounds with constants

\[
 C_{O0}=C_{obs}B_1,\qquad C_{O1}=C_{obs}D_1.
 \tag{16}
\]

The derivation uses fixed smooth geometry and the complete inverse only. It does not assert that the postulated small interval has any newly desired accuracy at delta_f.

## 5. Taylor cancellation and an explicit finite-error budget

All boundary functions in this section are pulled to Sigma. Let

\[
 a=\partial_\nu^2 W_0|_\Sigma,\qquad H=\operatorname{div}\nu_0|_\Sigma.
\]

H is the sum of principal curvatures in the convention Delta=partial_r^2+H partial_r+Delta_Sigma at r=0. If 'mean curvature' is defined as their average, H here is twice that average. Since W0 has identically zero boundary trace, the Helmholtz equation gives

\[
 a=-Hq.\tag{17}
\]

Let Q=||q||_infinity, Q4=||q||_H4, A=||a||_infinity. On the fixed closed analytic collar set M_2,4=sup||partial_r^2 W0(Y0+r nu0)||_H4 and M_3,0=sup||partial_r^3 W0(Y0+r nu0)||_infinity. These are finite **actual continuation-field derivative inputs**, not DtN-error norms. Their finiteness is supplied by the analytic collar; their numerical values require that field's bounds. Set G4=M_2,4/2 and G0=(sup||partial_r^2W0||_infinity)/2. Taylor integration yields

\[
 g_t=-tq+\tfrac12t^2a+e_g,\quad |e_g|\le M_{3,0}t^3/6,
 \quad h_t=q-ta+e_h,\quad |e_h|\le M_{3,0}t^2/2,
\]
\[
 \|g_t/t+q\|_{H^4}\le G_4t,\qquad
 \|g_t/t+q\|_\infty\le G_0t.
 \tag{18}
\]

Because a=-Hq with H real, the product of (-tq+t^2a/2) conjugated and (q-ta) is real. In particular the t and t^2 terms are -t|q|^2 and -(3/2)t^2H|q|^2. The remaining products give

\[
 |\Im(\overline{g_t}h_t)|\le C_{gh}t^3,\qquad
 C_{gh}=M_{3,0}\left(\frac{2Q}{3}+\frac{5t_{bar}A}{12}\right)
                        +\frac{t_{bar}^2M_{3,0}^2}{12}.
 \tag{19}
\]

No claim of exact zero at each point is made.

Define

\[
 V_q=\operatorname{Obs}E_0^+q,\quad F_q=(E_0^+q)^\infty,
 \quad E_q=\|F_q\|_{L^2}^2>0,\quad
 T_0=\Im\{\overline{q(y)}(\Lambda_0^-q)(y)\},\quad N_0=J_0T_0.
 \tag{20}
\]

Positivity of E_q is qualitative but exact: if the full outgoing far field vanished, every outgoing spherical-harmonic coefficient outside S45 would vanish, hence the solution would vanish there and, by unique continuation, on its connected exterior. Its trace q would be zero, contradicting AC6 §1. This supplies no numerical lower bound for E_q.

For explicit constants put

\[
 C_\lambda=C_{\Lambda1}Q_4+C_{\Lambda0}G_4,\quad
 C_U=C_{O1}Q_4+C_{O0}G_4,\quad C_F=C_U/(4\pi),
\]
\[
 C_E=(2\sqrt{E_q}+t_{bar}C_F)C_F,\quad
 C_{prod}=G_0 C_{\Lambda0}Q_4+(Q+t_{bar}G_0)C_\lambda.
 \tag{21}
\]

Equations (15)-(18) give

\[
 \|\widehat\Lambda_t^- (g_t/t)+\Lambda_0^-q\|_\infty\le C_\lambda t,
\quad
 \|\operatorname{Obs}E_t^+(g_t/t)+V_q\|_{Y_+}\le C_Ut,
\]
\[
 \left|\mathcal E_t/t^2-E_q\right|\le C_Et,\quad
 \left|t^{-2}\Im(\overline{g_t}\Lambda_t^-g_t)-T_0\right|\le C_{prod}t.
 \tag{22}
\]

Here the notation E_t(g_t/t) means the actual physical trace divided by t. The pulled estimates specify precisely how different walls are compared. The factor 1/(4pi) in C_F is essential: Y_plus contains FF4, whereas E_q is ordinary L2 radiation energy.

At the selected theta put J_* = sup_(0<=t<=t_bar) J_t and choose
J_1=R0+2a0+2t_bar, so |J_t-J0|<=J1 t. These follow directly from J_t=(a0-t)(R0+(a0-t)cos(theta_*+pi)). Define

\[
 C_N=J_1|T_0|+J_* (C_{prod}+C_{gh}),\qquad
 t_{rad}=\min\{t_{bar},E_q/(2C_E)\},
 \tag{23}
\]

with the second entry omitted if C_E=0. For 0<t<=t_rad the normalized denominator is at least E_q/2. Thus (9) proves

\[
 r_0=\frac{J_0\Im[\overline{q(y)}(\Lambda_0^-q)(y)]}{kE_q},
 \quad |r_t-r_0|\le C_rt,
 \quad C_r=\frac{2C_N}{kE_q}+\frac{2|N_0|C_E}{kE_q^2}.
 \tag{24}
\]

This is the proposed finite limit with a derivation of its finite constants. AC6's statement that it provides no uniform r_t bound is a statement about what that source proved; it is not a claim that r_t must diverge. Equation (24) adds an author derivation within the inherited analytic interface.

The new radius t_rad is not part of the old selection predicates. In particular, neither t_rad>=delta_f nor C_r delta_f being small has been established. The constants in (13), (19), (21)-(24) reduce the error to actual inverse/coefficient/collar/field inputs; they are not a paid numerical estimate for this frozen instance.

## 6. Full leading field, parity, and signed Gram

Write mathcal L_t=Obs L_t, retaining both terms in AC6 S2. Let kappa_t=Obs P_(t,y_t), and let C_P be AC6 (2.14)'s actual full Y_plus moving-column constant. Put K0=||kappa0||_Yplus and K_*=K0+C_P t_bar. Direct subtraction of the atomic terms gives the bound

\[
 C_{atom}=J_*[G_0K_*+QC_P]+J_1QK_0.
\]

Using (22),(24), for 0<t<=t_rad,

\[
 \mathcal L_0=-J_0q(y)\kappa_0-r_0V_q,\qquad
 \|\mathcal L_t/t-\mathcal L_0\|_{Y_+}\le C_Lt,
\]
\[
 C_L=C_{atom}+(|r_0|+t_{bar}C_r)C_U+C_r\|V_q\|_{Y_+}.
 \tag{25}
\]

The half-turn T is unitary in precisely the given H2 norms, as checked in AC6 §3. q, g_t and E_tg_t are even. Hence

\[
 \mathcal L_0^-=Z_0=-J_0q(y)(\kappa_0-T\kappa_0)/2,
\quad
 U_+=\mathcal L_0^+=-J_0q(y)(\kappa_0+T\kappa_0)/2-r_0V_q.
 \tag{26}
\]

Here U_+ is an observation vector. Set z0=||Z0||_X, e0=||U_+||_X, v0=||V0||_X and G0=(Z0,V0)_R. In this section G0 is a scalar full-X pairing, not AFFC's three-column radiation Gram matrix. AC6's profile choice yields G0>=7z0^2/8 and 7z0/8<=v0<=9z0/8.

The signed even Gram is exactly

\[
 e_0^2=J_0^2|q(y)|^2\|\kappa_0^+\|_X^2+r_0^2\|V_q\|_X^2
           +2J_0r_0\Re\{\overline{q(y)}\langle\kappa_0^+,V_q\rangle_X\},
 \quad \kappa_0^+=(\kappa_0+T\kappa_0)/2.
 \tag{27}
\]

At finite t replace -J0 q by J_t g_t and -r0 Vq by r_t Obs E_tg_t. In particular the finite-t cross term is
2r_t Re< J_t g_t kappa_t^+, Obs E_tg_t >_X. A large passive summand is not a lower bound for the sum.

Both even observations are nonzero. For example, if the finite-t even field vanished on the annulus, unique continuation would make it zero throughout G_Ct. On wall patches away from y_t and Ty_t its trace is r_t g_t. Nonzero analytic g_t forces r_t=0, after which the nonzero point-column coefficient and AFFC (1.2)'s conormal singularity contradict vanishing. The same argument for the limiting field uses q and r0. This is qualitative strict positivity A_+>0 and e0>0, without a usable size bound.

It follows that the auxiliary angle has the finite limit

\[
 \eta_0=\frac{G_0}{v_0\sqrt{e_0^2+z_0^2}}\in(0,1),\qquad
 |\eta_t-\eta_0|\le\frac{2C_Lt}{\|\mathcal L_0\|_X}.
 \tag{28}
\]

The normalized-vector inequality used here is
||u/||u||-v/||v||||<=2||u-v||/||v|| for nonzero u,v. Nonzero odd part supplies the required nonzero vectors on the original small-gap range. At the actual frozen gap one also has eta_f<1 by the finite-t even argument, but no quantitative separation from one and no eta_f<=1/2 follows.

Here is a finite-error **conditional** Gram test, preserving signs. Let epsilon_+=C_L t, epsilon_-=C_Z t, where C_Z is the original odd estimate AC6 (3.1). Define

\[
 \mathfrak T_0=v_0^2(e_0^2+z_0^2)-4G_0^2,
\]
\[
 \mathcal B(t)=v_0^2[(2e_0+\epsilon_+)\epsilon_+
                      +(2z_0+\epsilon_-)\epsilon_-]
                 +4(2|G_0|+v_0\epsilon_-)v_0\epsilon_-.
 \tag{29}
\]

For t<=t_rad, writing A_+(t)=||mathcal L_t^+||_X^2, A_-(t)=||mathcal L_t^-||_X^2 and G(t)=(mathcal L_t^-,V0)_R, direct difference-of-squares estimates prove

\[
 \left|\frac{[A_+(t)+A_-(t)]v_0^2-4G(t)^2}{t^2}
                   -\mathfrak T_0\right|\le\mathcal B(t).
 \tag{30}
\]

Thus t<=t_rad **and** mathfrak T0>=mathcal B(t) would certify eta_t<=1/2. Neither premise has been paid at delta_f, and even mathfrak T0>=0 is unknown. Equations (27)-(30) are a checkable conditional interface, not a second-half theorem or a newly paid comparison. No necessity of eta<=1/2 is asserted.

## 7. Original selector audit and the first open arrow

AC6 §§1-4 select theta_* from actual q; f once from the two-lobe approximation; then delta so that the phase conditions, geometry/continuation conditions, and
||mathcal L_delta^-/delta-Z0||_Yplus<=z0/8 hold. This last inequality pays a positive pairing with V0. AC6 §4 explicitly removes the passive term only from that pairing, not from L or its norm. AC6 §8 then fixes n,h using source and physical-transfer error predicates involving the already frozen L and eta. Those subsequent selectors do not bound the even Gram or make the gap smaller.

The source copies contain an existentially frozen selection, with exact geometric formulas and predicates, but no evaluated q, theta_*, polynomial coefficients, numerical delta, E_q, selected-point r0, signed (27), or relative constants establishing (29). The reading ledger distinguishes the original sources read in full from W4 metadata and W5 candidate tables. No absent numerical witness has been invented, and no claim is made that none exists outside the allowed packet.

The exact identity (9) is valid at delta_f. The limit (24)-(28) is valid on an auxiliary interval. A numerical/rigorous lower bound on E_q, the derived error bounds and their radii, and especially the signed even observation (27), have not been supplied as actual quantitative data. Their finiteness does not imply the needed comparison. The original phase and odd-part tolerance do not impose an arbitrary new tolerance for the full limit.

For this probe the **one first open arrow** is

\[
 \boxed{\text{the original frozen AC6 selection predicates}
 \quad\Longrightarrow\quad
 [A_+(\delta_f)+A_-(\delta_f)]\,v_0^2-4G(\delta_f)^2\ge0.}
 \tag{31}
\]

This is the particular eta<=1/2 comparison route. A negative or unpaid value of (31) does not refute actual remaining-path halving: the root may use a different signed residual comparison. This role does not derive or assume the W5 conditional half theorem, estimate its actual b/error correlation, or choose a source endpoint. In particular it does not certify m(eta,b)>0, the actual signed secant, a second-half endpoint, or that endpoint's reentry data.

## 8. Final scoped proposition and reproducibility

Under the fixed AC6/AFFC full-operator and analytic-collar hypotheses stated in §1, with the original material-normal, physical-area and ordinary-far-field conventions, the actual passive derivative (2) obeys the same-field identity (9). The auxiliary family obeys the finite limit (24), full observation limit (25), and odd limit (26); their finite-error bounds and new denominator radius are given in (13)-(25). Equations (28)-(30) state their conditional quantitative consequences. None asserts the frozen comparison (31).

To reproduce the derivation, read AC6 S2-S6 and §§1-5,8 and AFFC's complete S definitions and §§1,3,4. Check the two source hashes against BOUND_SOURCE_INDEX.json. Reproduce (7)-(9) with c0* in the load and c0 in the field; test the mean -1 in (10). For the limit, use the fixed nonzero-trace lift (12), the full weak difference and collar equations, the unchanged parallel normal (14), and Taylor cancellation (17)-(19). Carry ordinary far-field energy, not the X Gram, in (20)-(24); retain the full X signed cross term in (27). No PDE discretization, numerical evidence, external retrieval, verifier, or formal proof is part of this assessment.

Scope limitation: these are complete author analytic derivations inside the inherited source interface, awaiting any independent audit arranged by root. Historical source existence/native-registration limitations are unchanged. The frozen second-half margin is still unproved. The bounded task ends here.


# Part IV. Self-contained citation repair and proof closure

# W6 proof packet and elementary dependency repair

Status: AUTHOR_ONLY, NOT_INDEPENDENTLY_REVIEWED. This is a record of limited derivations and an explicit unproved target, not a submitted proof of a second half or of CB.

The full source-bound comparison proofs are in ACTUAL_COMPARISON.md §§1–7. The exact frozen assumptions and selection rules are in WITNESS_AUDIT.md. No historical W5 assertion is accepted by citation to its review's favorable discussion.

## Lemma: elementary logarithmic comparison

### Statement and hypotheses

Let \(e_0>0\), and let real sequences \(e_j,\tau_j\), \(j\ge0\), satisfy
\[
 0<\tau_j\le1/4,\qquad
 (1-49\tau_j/32)e_j\le e_{j+1}
                  \le(1-15\tau_j/32)e_j .
\]
Then every \(e_j>0\),
\[
 \frac{15}{32}\tau_j
 \le\log\frac{e_j}{e_{j+1}}
 \le\frac{196}{79}\tau_j,
\]
and \(e_j\to0\) if and only if \(\sum_{j=0}^\infty\tau_j=\infty\).

### Proof

The lower factor is at least \(1-49/128=79/128>0\). Induction proves positivity of every \(e_j\); the upper factor is less than one, so the sequence is decreasing.

For \(0\le x<1\), the integrand \(1/(1-u)\) lies between \(1\) and \(1/(1-x)\) on \([0,x]\). Consequently
\[
 x\le-\log(1-x)=\int_0^x\frac{du}{1-u}
                         \le\frac{x}{1-x}.
\]
Dividing the two decrement inequalities by \(e_j\), then taking logarithms of reciprocals, gives
\[
 -\log(1-15\tau_j/32)
 \le\log(e_j/e_{j+1})
 \le-\log(1-49\tau_j/32).
\]
The integral bounds imply the stated lower bound, and
\[
 -\log(1-49\tau_j/32)
 \le\frac{49\tau_j/32}{1-49\tau_j/32}
 \le\frac{49\tau_j/32}{79/128}
 =\frac{196}{79}\tau_j .
\]
Summing for \(j=0,\ldots,N-1\) telescopes:
\[
 \frac{15}{32}\sum_{j<N}\tau_j
 \le\log(e_0/e_N)
 \le\frac{196}{79}\sum_{j<N}\tau_j .
\]
If the series diverges, the left side tends to infinity, so \(e_N\to0\). If the series converges to \(T<\infty\), the upper bound implies \(e_N\ge e_0e^{-196T/79}>0\) for all \(N\). This proves both directions.

### Dependencies, limitations and reproduction

Only the stated sequence assumptions and the displayed elementary integral are used. There is no appeal to a task as a theorem. The historical defective argument is in W5's appended W3 §9, at SUBMITTED_PROOF.md:4266; its bytes and the original wrong review remain untouched. This lemma does not assert that an actual physical schedule satisfies a divergent sum, does not construct any next body, and does not prove the W6 second half.

To reproduce the other derivations, follow ACTUAL_COMPARISON.md in order: (2.1) from the actual selector and parity; (2.3) by expanding the complete norm; (2.5)–(2.6) from the two original radius-1/8 balls; (3.1) from original-plane reciprocity; (4.1)–(4.3) from the retained caps; (5.1)–(5.14) from the exact source, loaded and complete-operator equations. No numerical solver or truncated mode computation is used.

## Target left unproved

The frozen target is to find on the SAME remaining original source family \(t\in[3/5,1]\), with \(B=B_a\) fixed, a finite actual endpoint with
\[
 0<\|\operatorname{Obs}(U_B-U_{D_t})\|_X\le e_{\rm in}/2,
\]
and to supply its full physical reentry data, costs and stopping certificate. The exact complete original task remains data/W6.md; this paragraph is a scope reminder, not a replacement statement submitted as proved.

The single first open arrow is (OPEN) of ACTUAL_COMPARISON.md: existence of \(t>3/5\) with the complete aperture signed gain at least \(3e_{\rm in}^2/4\). No proof is asserted for this arrow. The downstream endpoint obligations have therefore not been claimed discharged.
