# Matching the fourth chamber coefficient as well as the leading pair

## H1. Statement

**Theorem H.** The whole-circle matching in Theorem W can be arranged with the additional exact condition
$$
                              d_Q(\theta)=0
                       \quad\text{on the entire circle},           \tag{H.1}
$$
in the coordinates of (G.7). Consequently, on the same physical geometry the two real pressure components of the true exterior and the two corresponding Dirichlet conormals from the actual even part of the complete chamber triplet agree through order four in the normal distance to the seam on $\Sigma$. The order-six free field coefficients are not prescribed by this result.

We use the balanced prototype B and the uniform estimates of F, including the uniform angular strip for the extracted coefficients. The local expansion is needed through order six here, so increase the fixed finite $K$ of F once if necessary. All finite norms used in this chapter are fixed before the choices of $b$ and $\eta$. In particular the estimates are uniform even though the chosen normalized chamber modes can be large on the remote ball. We start at (B.1), before the iteration of W, and perform one joint iteration.

## H2. Two independent wall motions and their four moments

Use $s>0$ for the coordinate on each ray in the scaled charts, not physical arclength. In the chamber let the two increasing-coordinate face displacements be
$$
     F_I=P+T,\qquad F_\Sigma=P-T,\qquad
       \dot h(-s)=P+T,\qquad \dot h(s)=-P+T .
$$
Here $P,T$ are real even-in-$\theta$ functions supported at $\delta<s<2\delta$. Thus the exterior has the two identical graph displacements $-P+T$. We continue to use the same full triplet correction and basis increment $\dot B=i\mu B$ as in G.

Write $[F]_j=\int s^{-j}F(s,\theta)\,ds$. We prescribe the following moments:
$$
 \begin{array}{c|cccc}
           &4&2&1&0\\ \hline
     P&0&A&0&B_1\\
     T&X&Y&0&D
 \end{array}
 \qquad A=A_1+Y/2,\qquad B_1=B_2+D/2 .                            \tag{H.2}
$$
The profiles exist as actual smooth radial bumps. The functions $s^{-j}$ for $j=4,2,1,0$ are independent on $(1,2)$, and taking their Gram matrix against a positive interior bump gives smooth dual functions $\chi_j$ there. For a prescribed moment of index $j$ use $\delta^{j-1}\chi_j(s/\delta)$ times its amplitude. The largest radial size is $O(\delta^{-1})$ as in G. Thus (G.5) and (G.6) hold with $M_0$ replaced by the sum $M_*$ of the supremum norms of $A_1,B_2,X,Y,D$. We use separate subscripts to distinguish the angular control $B_1$ from the basis matrix $B$.

Set $d=d_Q$ and
$$
           \mathcal B(C_1,V)=L_0(C_1V)/4-V L_0 C_1/12 .
$$
The degree-two extraction of G3 now gives, modulo errors of the same form as (G.3),
$$
 \begin{split}
   \dot c_E&=\frac8\pi\{c_E(A-Y)+\mathcal B(c_E,B_1-D)\},\\
   \dot c_Q&=-\frac8\pi\{c_Q A+\mathcal B(c_Q,B_1)+2dD\}
                                                    +i\mu c_Q .
 \end{split}
$$
In fact the $d$ terms in (G.8) cancel for the $P$ displacement and add for the $T$ displacement. Consequently
$$
 \dot R=\frac{16}\pi\{c A_1+\mathcal B(c,B_2)\}-i\mu c_Q
       -\frac4\pi\{R Y+\mathcal B(R,D)\}+\frac{16}\pi dD
       +\mathcal E_2 .                                           \tag{H.3}
$$
The last two explicit terms contain current mismatches, to be estimated in the iteration. In particular the leading controls for $d$ do not interfere with the degree-two principal solve.

## H3. The fourth singular test

Use just the chamber for this section, with the letter $k$ denoting its common cubic graph coefficient $-1/4$ in scaled units. Its two quartic graph coefficients are opposite, and the quintic coefficients are equal. In (F.1) the term of degree one in the lower operator is antisymmetric under exchanging $p,q$ while the degree-two term is symmetric. Let $e$ denote the coefficient of $\sin(6\varphi)$ in the ordinary homogeneous degree-six polynomial in $W_Q$, in the angular harmonic decomposition on the unit circle. This is a local normalization, and $e$ is extracted from the true chamber field.

There is no logarithm through order six for **any** current chamber pair. To verify this, the data with leading coefficient $c_Q$ and $d=0$ are realized locally to that order by reflecting and negating the exterior polynomial recursion with arbitrary leading data $c_Q$. The two wall polynomials then agree with the chamber wall jets, by the smooth single graph through degree five, and the exterior sixth obstruction vanishes identically as proved in E and the trace calculation. This concerns polynomial solvability, not actual continuation. The additional mode $d r^4\sin(4\varphi)$ has no degree-five effect, and its degree-six contribution can be taken to be
$$
 r^6\left(-\frac{L_0d}{20}\sin(4\varphi)-4 k d\cos(6\varphi)\right).
                                                                    \tag{H.4}
$$
Indeed the radial divisor is $36-16=20$ and the two wall errors are $\pm4 k d$, cancelled by the displayed cosine. The order-six homogeneous freedom is the indicated $e$. Through degree six the contributions independent of $d$ are symmetric in $p,q$ at even degrees and antisymmetric at degree five. This follows directly from the equal cubic and quintic terms, opposite quartic terms, and the parity of the lower operator coefficients. The first free harmonic at six is symmetric too. There is no claim that the actual choice $e$ equals the choice required by the exterior.

For a periodic test $\psi$ take the singular function starting at degree $-4$:
$$
 \begin{split}
   K_{-4}&=r^{-4}\psi\sin(4\varphi),\qquad K_{-3}=0,\\
   K_{-2}&= r^{-2}\left(\frac{L_0\psi}{12}\sin(4\varphi)
                                      -4 k\psi\cos(2\varphi)\right).
 \end{split}                                                       \tag{H.5}
$$
The harmonic correction cancels the opposite order $-2$ traces from the leading term. No free multiple of $r^{-2}\sin(2\varphi)$ is included. Continue as in G3 and P3 to degree two, with zero actual face traces by lifting the remaining errors and then cutting off radially. At degree $-1$ and zero there is no Dirichlet angular kernel. There is no log through degree zero. Under $p,q$ interchange $K_{-4},K_{-2},K_0$ are antisymmetric and $K_{-1}$ symmetric by the same coefficient parities. At degree zero its part of highest angular differential order is exactly
$$
                    \frac{L_0^2\psi}{192}\sin(4\varphi) .           \tag{H.6}
$$
Indeed the source for this term is $-L_0^2\psi\sin(4\varphi)/12$ and the angular divisor is $-16$. The term itself vanishes on both straight rays. All other terms at degree zero, including the boundary correction, involve at most two angular derivatives of $\psi$ with real coefficients.

As in G3, the test has a residual bounded in $L^2$ by a fixed finite norm of $\psi$. The inner cylinder contributes the constant
$$
                          -2\pi\int\psi\,\dot d .
$$
To verify the absence of lower cross terms, take the shape derivative with the basis held fixed for now. Its degree-two and degree-four terms have the form (G.7) with differentiated amplitudes, since the annulus misses the seam for each fixed $\delta$. The leading product of $K_{-4}$ and the degree-two derivative integrates to zero on the straight angular interval by orthogonality. The shifts of the endpoints of order $r^2$ make a vanishing error after multiplication by $r^{-2}$, since both straight angular factors vanish there. At total degree zero the degree-two field term paired with $K_{-2}$ and the symmetric parts at degree four paired with $K_{-4}$ integrate to zero by opposite interchange parities. The only remaining term uses $\sin^2(4\varphi)$ with factor $-8$, giving the displayed constant.

## H4. Face products through the constant term

Form the face products $M_I,M_\Sigma$ of the increasing-coordinate derivatives of $W_Q$ and $K$, times the conormal factor $1+f_s^2+R_c^{-2} f_\theta^2$ for the appropriate graph $f$. Write
$$
                         M_2=\frac23(c_Q L_0\psi-\psi L_0c_Q).
$$
The face expansions are
$$
 \begin{split}
 M_I &=8c_Q\psi\,s^{-4}+(M_2+16d\psi)s^{-2}
                  +A_{-1}s^{-1}+H+J_d+O(s^{1/2}),\\
 M_\Sigma &=-8c_Q\psi\,s^{-4}+(-M_2+16d\psi)s^{-2}
                  +B_{-1}s^{-1}-H+J_d+O(s^{1/2}),\\
 J_d&=\frac43 d L_0\psi-\frac45\psi L_0d .
 \end{split}                                                       \tag{H.7}
$$
The errors use a fixed finite norm of $\psi$. The two terms of order $s^{-1}$ will not be used by (H.2). There is no order $s^{-3}$ since the cubic solution term and the relative first singular correction both vanish and the graph starts at cubic order.

Here $H$ is completely specified as the constant coefficient in $M_I$ using $d=0$ at fixed $c_Q,e$. For explicit computation take $W_Q$ through degree six by the recursive wall trace and equation with those coefficients, and $K$ through degree zero by (H.5) and the same singular recursion. Multiply their $q$ derivatives at $q=h(-p)$, $p=s$, by the metric factor and retain degree zero. To check (H.7), the two leading test derivatives on the first face are $4\psi s^{-5}$ and $(L_0\psi)s^{-3}/3$. They change sign on the second face. Combine with (G.8) and (H.4), using the fact that the derivative of the $\cos(6\varphi)$ term in (H.4) vanishes on both straight rays. This gives the displayed $s^{-4},s^{-2}$ and $J_d$ terms. Corrections from evaluating the derivative of the $d$ harmonic at the cubic graph have relative order four by oddness across the straight face, so do not enter $J_d$. The other degree-zero terms in the two products have opposite signs. Indeed through relative order four an odd change of graph or operator coefficient occurs first at relative order three and cannot pair with an order-one change. The remaining coefficients, including the leading order-four metric correction, preserve the even-degree interchange parities of H3. The angular term of $e$ is symmetric, so it too enters with opposite signs. The remainder bound follows from the degree-six field expansion with remainder of order $6+1/2$ and the singular expansion through zero with all subsequent terms bounded by $O_{\rm ann}(r^{1/2})$.

Define the differential expression $\mathcal H(D;c_Q,e)$ by
$$
                     \int\psi\,\mathcal H(D;c_Q,e)
                                    =\int D H .
$$
This is a finite differential expression obtained by integration by parts on the circle. We need its endpoint behavior. The part of $H$ containing four angular differentiations distributed over $c_Q,\psi$, keeping the indicated $L_0$ operators, is
$$
      \frac{c_Q L_0^2\psi}{24}
               -\frac{(L_0 c_Q)(L_0\psi)}{18}
               +\frac{\psi L_0^2 c_Q}{48}.                         \tag{H.8}
$$

In fact the first term comes from (H.6), the second from the product of the two order-two relative corrections, and the third from the particular degree-six field contribution $r^6 (L_0^2 c_Q)\sin(2\varphi)/(12\cdot32)$. Its radial divisor is $36-4=32$. These particular terms already vanish on the straight rays, so the trace adjustments cost at most two angular derivatives. The remaining degree-zero terms consist of $24e\psi$ and expressions using $c_Q,\psi$ with at most two total angular derivatives and real coefficients. This also follows from the recursion, since using a nonconstant term of the lower operator or a geometry correction consumes additional radial degree without adding angular order.

Let $\omega_Q=\Im(\bar c_Q c_Q')$. At $\theta_*=0,\pi$ and for even $D$ with $D(\theta_*)=0$, we have
$$
       \Im\big(\bar c_Q\,\mathcal H(D;c_Q,e)\big)(\theta_*)
                  =\frac7{36}\,\omega_Q'(\theta_*)D''(\theta_*).
                                                                    \tag{H.9}
$$
Indeed $D'=0$ and $c_Q'=0$ there by parity. In the lower part only a real multiple of $c_Q D''$ may survive, with zero transverse projection. In (H.8) integration by parts yields the terms
$$
       L_0^2(c_QD)/24-L_0(DL_0 c_Q)/18+D L_0^2c_Q/48 .
$$
The terms with $c_Q D^{(4)}$ or constant multiples of $c_QD''$ are again parallel. The coefficient of $c_Q''D''$ is $6/24-1/18=7/36$, proving (H.9). The term with the unknown actual $e$ does not enter that endpoint coefficient.

Use the Green formula with $K$, remembering that the chamber boundary derivative trace of a positive graph displacement is minus that displacement times the increasing-coordinate derivative. The $-2\pi$ normalization above and the two signed products in (H.7) give
$$
 \begin{split}
 \dot d={}&-\frac1\pi\left[
        8c_Q X+\frac23\{L_0(c_QY)-Y L_0c_Q\}
                       +\mathcal H(D;c_Q,e)\right]\\
 &-\frac1\pi\left[16d A+\frac43 L_0(dB_1)-\frac45 B_1 L_0d\right]
                              +i\mu d+\mathcal E_4 .               \tag{H.10}
 \end{split}
$$
The bulk error uses (G.5), the wall error uses the support and size in (H.2), and the order $s^{-1}$ terms have zero moments. Thus both $\mathcal E_2$ and $\mathcal E_4$ satisfy (G.3) with $M_*$ and possibly a larger fixed finite $k_0$. The last basis term in (H.10) has now been included.

## H5. Joint exact iteration

Take the same angular sequence of W3 with $N=N_j$, $M=M_j$, $N'=N_{j+1}$. Put
$$
                             E_*=\|R\|_\infty+\|d\|_\infty .
$$
Truncate all current coefficient data $c_E,c_Q,d,e$ at order $N$. Their tails satisfy (W.6) through every required fixed finite angular order by F6, increasing the fixed extraction order and decreasing the exponential constant if necessary. Use tildes for the truncated quantities. Products, conjugation and real or imaginary parts are continued to the complex angular strip as in W2.

First solve (W.2) for $A_1,B_2,\mu$ instead of $X_1,Y_1,\mu$, with exactly the same right side. This removes $\widetilde R$ in the first two principal terms of (H.3). Next solve
$$
        8\widetilde q X+\frac23\{L_0(\widetilde qY)-Y L_0\widetilde q\}
              +\mathcal H(D;\widetilde q,\widetilde e)
                        =\pi\widetilde d,\qquad
                          \widetilde q=\widetilde c_Q .             \tag{H.11}
$$
For $D$ take $\sin^2\theta(a_*+b_*\cos\theta)$. Its second derivatives at $0,\pi$ are $2(a_*+b_*)$ and $2(a_*-b_*)$, so by (H.9) choose $a_*,b_*$ to solve the two transverse endpoint equations exactly. The coefficients $\widetilde\omega_Q'(\theta_*)$ are bounded away from zero by $C^2$ closeness to $1+i\cos\theta$.

Now solve
$$
        \frac43\widetilde\omega_Q Y'
             =\Im\left(\overline{\widetilde q}
                        [\pi\widetilde d-\mathcal H(D;\widetilde q,\widetilde e)]\right).
$$
The right side vanishes at both endpoints and is even. The Wronskian has only these simple zeros and is odd. The quotient is regular, odd and periodic, hence has zero circle integral and a periodic even primitive. Use $Y(0)=0$. The real part against $\overline{\widetilde q}$ now gives $X$ by division by $8|\widetilde q|^2$. This supplies a real even solution of (H.11), including its endpoints.

All these solved controls are bounded by $C N^{L_0'}E_*$ on a strip of width $a'/N$ for fixed constants $a'>0,L_0'<\infty$. For the first two functions and the scalar this follows from (W.5). For the others all coefficients on the starting strip have at most polynomial bounds in $N$ by their finite bandwidth and the common bounds of F. The truncated $\widetilde d$ has strip bound $C N E_*$. Operations producing $\mathcal H$ are a fixed number of differentiations and products. Division by $\widetilde\omega_Q$ uses the same endpoint factorization as in W2; for the numerator vanishing at an endpoint, factoring out the endpoint variable costs at most a constant times $N$ on a smaller strip by Cauchy's estimate. Integration for $Y$ costs only a bounded length. Subsequent differentiations on smaller strips cost further fixed powers of $N$. This proves the bound and gives (W.7) with $E_*$ and the required finite derivatives for the truncation of all five functions at $M$.

Implement the truncated controls (H.2) with $\delta=N^{-D_0}$, the same basis update and the same actual end retuning as in W3. Their cost in the fixed graph norm and basis norm is at most $C N^L E_*$ for some fixed finite $L$ after fixing $D_0$. Their cost in any fixed $C^r$ norm is bounded by the analogous estimate with a possibly larger finite exponent depending on $r$. The finitely many powers in $N$ for the *angular amplitudes* are independent of $D_0$. Thus $D_0$ can be chosen first to make the sum of both (G.3) errors through frequency $N'$ at most $C N^{-4} E_*$. The terms involving $R,d$ explicitly in (H.3) and on the second line of (H.10) cost at most
$$
                       C N^{L'} E_*^2+C e^{-c_4(\log N)^2}
$$
in that finite sum for some fixed $L',c_4>0$. Indeed the truncated discrepancies with any required derivatives have bounds by fixed powers of $N$ times $E_*$, and the discarded tails are exponentially small in $(\log N)^2$. Each of these explicit terms multiplies a discrepancy or its derivative by a control or its derivative. The same tail estimates justify using the truncated coefficient data to solve the principal equations.

All remaining estimates of W3 now apply to the pair of discrepancies. Specifically the uniform analytic dependence of F provides the genuine quadratic Taylor remainder also for $d$ via E in the chamber. The rotated exact fields in F6 give the new tail beyond $N'$ on both components. Increasing $L$ if necessary gives
$$
           E_{\rm new}\le C\left(e^{-c_5(\log N)^2}
                         +N^{-4}E_*+N^{2L}E_*^2\right).
$$
As in W3 choose the initial $N_0$ and smallness threshold with the fixed uniform constants, then choose $b,\eta$ and the actual balanced reference of B. Its initial $E_*$ is $O(b)$ because (B.1) holds exactly. The iteration remains small, crosses every fixed polynomial decay rate in $N_j$, and converges with summable costs in every fixed smooth norm. Both discrepancies vanish in the same limit by continuity. The physical and full spectral assertions of W persist.

Finally at exact $R=d=0$ the two normalized polynomials related by $W_Q(p,q)=-W_E(-p,q)$ agree through degree four by (G.7). They also agree at degree five since the two boundary traces and differential equations are then the same through this order and there is no degree-five Dirichlet harmonic. Both have no logarithm through degree six by H3. Differentiating and returning to the common physical normal and geodesic distance shows agreement through order four in the two pressures, with remainder $O(s^5)$. This proves H. The next equation concerns the actual free $\sin(6\varphi)$ coefficient in the continued polynomial. Neither its equality nor the degree-ten exterior log equation is imposed by H.
