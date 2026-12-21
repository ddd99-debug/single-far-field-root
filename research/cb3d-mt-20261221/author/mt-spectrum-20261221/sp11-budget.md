# The complete sequence of one-point Taylor costs at a right-angle crossing

This chapter gives a sequence criterion for the same physical problem as **sharp-end**. Its necessary part uses the last analytic cap in **cost7-rate**. Its sufficient part replaces the radial weight, the holomorphic damping function and the root estimates in the return via **direct-pole**, **sp10-shifted-tail**, **direct-face**, **direct-return**, **cost8-root** and **cost9-close**. We use no norm-equivalence inference from (H5) of **sp7-helmholtz**.

## 1. Statements

Keep the true three-dimensional Dirichlet field \(U_A\) for the coefficient-one plane wave, the reflection \(M\) in \(x=0\) leaving the incidence invariant, and the marked exposed transverse point \(P\) with local coordinates
\[
    t=z-b,\qquad a=(t-x)/\sqrt2,\qquad u=(t+x)/\sqrt2,
       \qquad s=y,\qquad Y=(u,s).
\]
Use model units \(k=1\) and \(p=e^{iz}\). All statements rescale to each prescribed positive frequency and incidence direction by the rotation and dilation of **sharp-close**. The wall is \(a=H(Y)\) with \(H(0)=0,\ H'(0)=0\) and fluid above. On a fixed sufficiently small graph disk of radius \(d>0\), use the **least** constant through order \(N\), in the normalization of (R1) of **cost7-rate**,
\[
 C_N(A)=\max\left\{2,\
     \max_{1\le n\le N}
       \left[\sup_{0<|Y|<d}
       \frac{|H(Y)-T_{n-1}H(Y)|}
            {|Y|^n [n!\log^n(e+n)]^{1/2}}\right]^{1/(n+1)}
                  \right\}.                                      \tag{BG1}
\]
It is finite for every smooth wall, and nondecreasing. The real rows refer to the fluid-side jets
\[
        \partial_t^i\partial_s^j\partial_x
                  \Re(\eta U_A)(P)=0\quad (i,j\ge0),\qquad |\eta|=1 .
                                                                    \tag{BG2}
\]
The construction uses \(\eta=1\). Keep the complete boundary, material and own-exterior conditions of the physical problem.

**Necessary condition for every unequal pair.** If (BG2) holds and the complete complex far fields of \(A,MA\) differ, then
\[
                   \sum_{j\ge1}\frac1{j C_{2^j}(A)^2}<\infty.     \tag{BG3}
\]
Exposure here means that the small positive axial cone is in the unbounded common exterior. Consequently, under divergence in (BG3), (BG2) is equivalent to equality of the far fields. There is no assumption of a strict outer-arc reading in this implication.

**Budget criterion on one material.** Fix a finite prefix length \(N_{\rm pre}\ge0\), and sets \(\mathcal J_m\) on the respective progressions \(j=2^m(2l-1)\), \(l\ge1\), with
\[
          \sum_{j\in\mathcal J_m} j^{-\alpha_m/3}<\infty,\qquad
        \alpha_m=\frac{\pi}{2\arcsin(\cos\lambda_m/\sqrt2)},\qquad
                  \lambda_m=\frac{\pi}{12(m+1)}.                   \tag{BG4}
\]
For any given positive finite numbers \(B_n,\ 2\le n\le N\), where \(N\) can be infinite, put
\[
       \beta_n=\inf_{n\le p\le N}B_p,\qquad
       I_N=\sum_{\substack{j\ge1\\2^j\le N}}\frac1{j\beta_{2^j}^2}.
                                                                    \tag{BG5}
\]
A zero denominator contributes \(+\infty\). At \(N=\infty\) the following conditions are equivalent.

1. \(I_\infty<\infty\).
2. Some exposed unequal pair satisfying (BG2) has \(C_n(A)=O(B_n)\).
3. A single material with all the features listed below has \(C_n(A)=o(B_n)\).

The materials for the third condition satisfy the converse conclusions of **sharp-end**, including a positive quadratic coefficient of \(u^2\), and the exposed-side and interpolation conclusions of **direct-return**. In particular \(b,D>0\) are fixed as there. The crossing is orthogonal at \(P\) on a single transverse seam. The connected room has an isolated Dirichlet eigenvalue one of multiplicity exactly two in its full real space. The positive open exposed side is analytic, with no planar open piece. The physical pressure at \(P\) vanishes and its linear term is \((c_1+i)u,\ c_1>1/2\). The complete real jet (BG2) vanishes. At
\[
 X_j^v=P+(D+(2j+v)^{1/3})^{-1}
                 (\cos\lambda_m\, e_z+\sin\lambda_m\,e_y),
       \qquad v=0,1,
\]
both complex readings \(\partial_x U_A(X_j^v)\) vanish through the prescribed finite prefix. Both real readings vanish for all but finitely many indices of each \(\mathcal J_m\). The visible segments extend to the arc of radius \((D+1)^{-1}\) and angles \([0,\pi/12]\), where \(\Re\partial_xU_A>1/2\). An independent reflected-wall value has modulus \(>1/2\). The material and its reflection have connected common exterior and positive symmetric-difference volume. Their full complex far fields differ. The construction also gives \(\mathcal R_\lambda\) of **sharp-end** for every \(\lambda>1\) on this same wall, with constants allowed to depend on \(\lambda\).

**Uniform finite-order problem.** For the fixed prefix and sets (BG4), one can fix a graph disk, common scales and a family \(\mathcal F\) consisting of materials with all those features, including common starts in (BG4) depending on the lists. It has uniform local bounds as in **cost7-rate**, a uniformly visible axial segment up to the strict arc, and uniform interior field bounds on compact subsegments away from \(P\). There exist \(c,C>0\) independent of \(N\) and the budgets such that
\[
    c\sqrt{I_N}\ \le\
       \inf_{A\in\mathcal F}\ \sup_{2\le n\le N}
                                      \frac{C_n(A)}{B_n}
              \ \le\ C\sqrt{I_N},\qquad 2\le N\le\infty .          \tag{BG6}
\]
For \(I_N=\infty\) every such supremum is infinite. The lower bound holds on any family with the stated uniform local and visibility hypotheses and arc margin. There is no uniformity claim in the initial complex prefix length.

For \(B_n=1\) and finite \(N\), the middle quantity is the infimum of \(C_N(A)\), of order \(\sqrt{\log\log(e^e+N)}\). Here the selected material may depend on \(N\), but even that material already has (BG2) to every order. Every single unequal material satisfying (BG2) has
\[
                   \frac{C_N(A)}{\sqrt{\log\log(e^e+N)}}
                                      \longrightarrow\infty.     \tag{BG7}
\]
The precise constraint on a proposed envelope is (BG5).

## 2. One top interval per dyadic order

First consider a fixed material satisfying (BG2) and having unequal far fields. Some finite transverse derivative \(j_0\) has a nonzero reading at some point of the small axial subsegment
\[
      P+(D_0+\sqrt w)^{-1}e_t,\qquad 1<w<2 ,
\]
for \(D_0\) fixed as in §4 of **cost7-rate**. Indeed, if every such derivative vanished throughout, all mixed tangential derivatives of the real mirror-normal derivative would vanish at an interior point. By real analyticity this derivative would be zero on a mirror open piece. The real part of
\(\eta(U_A-U_A\circ M)\) would have zero Cauchy data there and thus vanish in the unbounded common exterior by the equation and continuation. This difference is outgoing, with the incident waves cancelling exactly. A purely imaginary outgoing field in the exterior has zero far field, by taking radii with phase \(1\) and \(i\) in each direction in its far-field expansion. This contradicts the assumption. Conversely, equality of the far fields gives equality of the fields on the unbounded common exterior by Rellich and continuation, hence (BG2) by interior symmetry and smooth one-sided limits in the exposed cone.

The holomorphic function \(B_{j_0}\) of §4 of **cost7-rate** is the fixed reading normalized by a fixed \(C_3(1+w)^{p_*}\), with modulus at most one in the right half-plane. Its normalization is independent of the Taylor budget and order. Fix \(w_*\in[1,2]\) where \(B_{j_0}\ne0\). For each \(N=2^j\) use (R1) at this \(N\) with \(C_N=C_N(A)\). If \(N\ge2\lceil B_0 C_N^8\rceil\), keep just the last of the intervals from (R8). With \(n_*\in(N/2,N]\) the last cap order, it gives
\[
   -\log |B_{j_0}(iv)|\ge c n_* ,
       \quad V_N\le v\le 2V_N,\qquad
       V_N=A_* C_N^2 n_*\log(e+n_*).                            \tag{BG8}
\]
All constants are the same for every such \(N\). The two parities of \(j\) give two separate collections of disjoint intervals. Indeed on increasing \(N\) by a factor at least four, the new last cap order exceeds twice the previous one, and \(C_N\) cannot decrease. The Jensen bound in §4 of that proof, applied to each collection, yields
\[
   \sum_{\text{these }j}\frac{1}{j C_{2^j}(A)^2}
                 \le C\big(-\log |B_{j_0}(w_*)|\big).
\]
Here the Poisson weight \(w_* /(w_*^2+v^2)\) integrates over the interval in (BG8) to at least \(c/V_N\). At the omitted \(N\), one has \(C_N^{-2}\le C N^{-1/4}\), a summable error on dyadic indices. This proves (BG3). The argument never asserts disjointness across two consecutive top intervals whose last cap orders may be closer than a factor two.

On the uniform family in the statement one may use \(j_0=0\) and choose \(w_*\) separately for each member with a uniform positive lower bound for \(|B_0(w_*)|\), where the subscript here refers to the reading. Otherwise take a sequence tending uniformly to zero on this axial subsegment. Interior estimates and subsequences on the common interior neighborhoods of compact axial subsegments give a real analytic limit of the real reading all the way to the arc. It is zero by one-variable continuation, contradicting the fixed arc margin. This uses the whole positive axial segment in the common visible chart, with the near end supplied by the uniform crossing graph bounds. Thus the sum in (BG3) is uniformly bounded there.

For any such member, if \(T=\sup_{2\le n\le N}C_n(A)/B_n<\infty\), monotonicity gives \(C_n(A)\le T\beta_n\). Therefore \(I_N\le C T^2\) on a uniform family. For a single material the same reasoning with its own constant proves condition 2 implies condition 1. To see (BG7), write \(c_j=C_{2^j}(A)\). In the convergent series (BG3), the sum over \(\lfloor\sqrt J\rfloor\le j\le J\) is at least \(c(\log J)/c_J^2\) and tends to zero. Taking \(2^J\le N<2^{J+1}\) proves (BG7).

## 3. Uniform majorants for the budgets

We first prove the upper bound of (BG6), assuming \(I_N<\infty\). Let \(b_n=\sqrt{I_N}\,\beta_n\) on the given range. It is nondecreasing and \(b_n\ge1\) by the \(j=1\) term. For \(r\ge0\) set
\[
    \ell(r)=\log(e^e+r),\qquad y(r)=\log\ell(r).
\]
Define a nonincreasing step function \(f\) for \(y\ge1\) by
\[
     k(y)=\max(2,\lfloor\exp(\exp y)-e^e\rfloor),\qquad
     f(y)=b_{k(y)}^{-2}
\]
when \(k(y)\le N\), with \(f(y)=0\) thereafter. Extend constantly to \(y<1\). Then \(0\le f\le1\), and
\[
              \int_1^\infty f(y)\,dy\le C
                  + C\sum_{2^j\le N,\ j\ge1}
                                       \frac1{j b_{2^j}^2}\le C'. \tag{BG9}
\]
Indeed \(y(2^{j+1})-y(2^j)\le C/j\). The constants are absolute.

For the single-material little-\(o\) result at \(N=\infty\), enlarge \(f\) before continuing. Since \(f\) is integrable and nonincreasing, \(v f(v)\to0\), by integrating on \([v/2,v]\). Choose \(v_i\uparrow\infty\) with
\[
        v_i f(v_i)+\int_{v_i}^\infty f(v)\,dv\le 2^{-i},
                                             \qquad i\ge1.
\]
Use \(f_1(y)=f(y)+\sum_{i\ge1} f(\max(y,v_i))\). This is nonincreasing, with supremum at most two and integral over \([1,\infty)\) at most \(C'+1\). It satisfies \(f_1(y)/f(y)\to\infty\) since all summands with \(v_i\le y\) equal \(f(y)\). For (BG6) simply use \(f_1=f\).

Now define
\[
 \begin{split}
    g_0(y)&=f_1(y)+(1+\max(1,y))^{-2},\\
    g(y)&=\int_0^\infty e^{-v}g_0(y-v)\,dv,\qquad
    W(r)=\frac{g(y(r))}{\ell(r)},\qquad
    \Phi(R)=R^2 W(R^2).
 \end{split}                                                      \tag{BG10}
\]
Here \(W\) is a scalar radial coefficient. The Green tests will carry subscripts. The function \(g\) is nonincreasing with \(g\ge g_0\). It is absolutely continuous on compact intervals, with \(g'=g_0-g\) almost everywhere, so \(-1\le(\log g)'\le0\). Its supremum and its integral over \([1,\infty)\) are uniformly bounded, the latter by integration of (BG10) and the constant extension to the left. In particular, for \(0\le r\le t\),
\[
   1\le\frac{W(r)}{W(t)}
       \le\left(\frac{\ell(t)}{\ell(r)}\right)^2,\qquad
   \frac1{\ell(t)(1+y(t))^2}\le W(t)\le\frac{C}{\ell(t)} .
                                                                    \tag{BG11}
\]
The logarithmic derivative of \(W(t)\) with respect to \(\log t\) lies between \(-2/\ell(t)\) and zero almost everywhere. Thus \(\Phi\) is increasing, with \(\Phi(R)/R\) increasing beyond an absolute radius. It dominates \(\sqrt R+\log(e+R)\) at infinity uniformly. Fixed changes of scale preserve \(\Phi\) up to uniform factors depending on the change. In particular \(\Phi(r R)\ge r^2\Phi(R)\) for \(0<r\le1\).

## 4. A holomorphic damping function for the same profile

The profile in (BG10) need not have a complex extension. Instead use a positive superposition of rational functions. Fix \(C_0>1\) large enough for the bounded part of the geometry in (P23). For \(z\in\mathbb C\setminus(-\infty,-C_0]\), let
\[
     H_{\rm an}(z)=\int_{C_0}^\infty
                         \frac{z}{t+z}W(t)\,dt,\qquad
     E(r)=\int_{\max(r,C_0)}^\infty W(t)\,\frac{dt}{t},
                    \qquad \Psi(R)=R^2 E(R^2).                    \tag{BG12}
\]
These definitions are unrelated to the wall \(H\) or the real analytic field input called \(E\) in (D24). All constants below can be fixed uniformly for the profiles in (BG10). Indeed
\[
     E(r)\le C,\qquad E(r)\ge c\,\ell(r) W(r)
                           \ge \frac{c}{(1+y(r))^2}
                                   \quad(r\text{ large}).         \tag{BG13}
\]
For the first inequality use \(dy=dt/[(e^e+t)\ell(t)]\) and the uniform integral bound on \(g\). For the second integrate from \(r\) to \(r^2\), applying (BG11). We have \(rE'(r)=-W(r)\) above \(C_0\). Consequently \(\Psi(R)/R\) is increasing for all sufficiently large \(R\), and \(\Psi\) is comparable at fixed multiples of its argument. The integral in (BG12) converges locally normally by (BG13), with uniform bounds on compact subsets of its domain. It is real on the positive axis, with \(H_{\rm an}(0)=0\).

We record estimates up to and past the imaginary axis. Uniformly for \(|\arg z|\le3\pi/4,\ r=|z|\) large,
\[
 \begin{split}
    H_{\rm an}(z)&=z E(r)+O(rW(r)),\\
    H_{\rm an}'(z)&=E(r)+O(W(r)),\\
    |(z\partial_z)^j H_{\rm an}(z)|&\le C_j r E(r)
                                               \quad(j\ge0).
 \end{split}                                                       \tag{BG14}
\]
For the first two expressions split the integral at \(t=r\), using
\(|t+z|\ge c(t+r)\) and the derivative \(t/(t+z)^2\). On \([C_0,r]\) the first expression costs at most \(C\int_{C_0}^r W(t)\,dt\le C'rW(r)\). This last estimate follows by splitting at \(\sqrt r\), applying the upper bound on \(W\) on the lower part, and (BG11) on the upper part. The derivative costs at most \(C W(r)\) there. On \([r,\infty)\) subtract the respective kernels \(z/t\) and \(1/t\). The errors are bounded by \(Cr^2/t^2\) and \(Cr/t^2\) before multiplication by \(W(t)\le W(r)\). The derivative estimates of any fixed order follow by Cauchy on relative disks, using the same proof on a slightly wider fixed sector avoiding the cut and the comparability of \(E\) there.

For each fixed \(C_b>0\), in the range \(r\) large and \(\Re z\ge-C_b\sqrt r\), we have
\[
 \begin{split}
     \Re H_{\rm an}(z)&\ge c\, r W(r),\\
     \Re H_{\rm an}'(z+y)&\ge c E(r+y)
                                                   \quad(y\ge0).
 \end{split}                                                       \tag{BG15}
\]
For \(\Re z\ge0\), the real part of \(z/(t+z)\) is
\((r^2+t\Re z)/|t+z|^2\), nonnegative and bounded below by \(1/9\) when \(r\le t\le2r\). Apply (BG11). A negative real part of the specified size costs at most \(C\sqrt r\) by (BG14) on the segment to the imaginary axis, absorbed by the lower bound in (BG11). The second line follows from (BG13)–(BG14) since \(|z+y|\asymp r+y\) and \(W(r+y)/E(r+y)=O(1/\ell(r+y))\). In any fixed closed sector \(|\arg z|\le\pi/2-\epsilon\) the stronger bounds
\[
        \Re H_{\rm an}(z),\quad \Re(z H_{\rm an}'(z))
                                   \ \ge c_\epsilon r E(r)       \tag{BG16}
\]
hold for sufficiently large radius by (BG14). All sector constants may depend on \(\epsilon\).

## 5. Uniformity of the direct linear return

We check each use of the growth profiles in (P20)–(P54), (D20)–(D27). Keep the region and the angular projection \(J\) of (H1)–(H2) of **sp7-helmholtz**. In its weight take
\[
    w(\xi)=\exp[-\Phi(R)-\rho^{-1/2}-(-\cos\phi)^{-1/2}],
             \qquad \xi\in\mathcal A=\{\xi_a<0,\ R=|\xi|\ge1\},
 \quad \rho=(\xi_a^2+\xi_u^2)^{1/2},\quad \xi_a=\rho\cos\phi.
                                                                    \tag{BG17}
\]
Thus the projection still discards precisely angular orders \(0,\pm1,\pm2\) with its original angular measure. The kernels and identities (D7)–(D9) are independent of the weight.

### 5.1. Faces before choosing the multiplier

In **direct-face** use \(d_{\rm obs}=\|w JQ^\kappa\|_2\). In the small balls of (D22) the inverse weight is at most \(\exp(C\Phi(R)+C\sqrt R)\), with a uniform constant by (BG11) and fixed-scale comparability. The powers from averaging the Helmholtz solution after Kelvin inversion are absorbed by (BG11) as well. The radial absorption with (D9), (D21) does not use any other property of the weight. Hence (D23) holds with \(\Phi\) and an exponent coefficient \(C_{\rm face}\) fixed independently of the profile. This is the only value of that coefficient needed in the Green estimate.

### 5.2. Green pole and all tail tests

Replace \(H\) in (P21)–(P26) and \(\mathfrak h\) in (P27)–(P54) by \(H_{\rm an}\), keeping the scalar multipliers
\[
              A_m=A_\infty+2^{-m},\qquad m=-1,0,1,\ldots,
\]
where \(A_\infty\) will be fixed sufficiently large. Use \(\mathfrak H(\zeta)=H_{\rm an}(\zeta^2)\). We specify the altered estimates so that the small-frequency bound and all starts can be chosen before individual profiles.

* In (P21)–(P23) the segments from zero to the contour arguments avoid the new cut by the same geometric choice of \(C_0\). The normalizing \(c_*\) in **direct-pole** and its reciprocal are uniformly bounded for the fixed multiplier \(A_{-1}\). This follows from (BG15) on the positive axis and a uniform bound on compact positive intervals. The primitive identity (P24) continues to hold by the same integration on the positive axis followed by holomorphy in the slit domain. To see the uniform bound (P25), for \(z\) in (P23) integrate (BG15) horizontally. For horizontal displacement \(v\ge r=|z|\) the additional real part is at least \(c v E(r+v)\ge c' v/(1+y(r+v))^2\) by (BG13). This is at least \(c''\sqrt v\) for all large \(v\). The portion \(0\le v\le r\) costs at most a polynomial. Thus the bound of (P25) holds with the same coefficient \(A_{-1}\) on \(\Re H_{\rm an}(z)\). Fixed-disk Cauchy estimates and (BG15) give decay \(C_j e^{-c A_{-1}\Phi(R)}\) for all fixed derivatives at large radius on the wedge. The constant \(c>0\) can be fixed independently of the profile and multiplier by absorbing polynomial factors into half the decay exponent. The distributional poles (P20) are unchanged.

* In the shifted tube and deformed circle of (P32)–(P38) the inequalities \(\Re Z'\ge0,\ |Z'|\asymp(1+R)^2\) apply on the same fixed complex disks, and in the interior cone \(\Re Z'\ge c(1+R)^2\). Equations (BG15)–(BG16) give the two bounds of (P38) with rates \(c A_\infty\Phi(R)\) on the full wedge and \(c A_\infty\Psi(R)\) on its interior cone. Polynomial degrees may increase with the direction but the rate \(c\) stays positive and fixed. Choose \(A_\infty\) once so large that the full-wedge rates in this and the previous paragraph exceed \((C_{\rm face}+2)\Phi(R)\). Hence all the needed weighted face constants are uniform for each direction, including the pole bound uniform in targets \(|X|\le5\). This use of a large fixed multiplier replaces the strict inequality between two logarithmic powers.

* The oblique sector of each fixed \(m\) has \(\cos(2\psi_m)=\gamma_m^2>0\) as in (P27). Equations (BG14)–(BG16) yield there
\[
  \Re\mathfrak H,\quad \Re(\zeta\partial_\zeta\mathfrak H)
      \ge c_m\Psi(|\zeta|),\qquad
    |(\zeta\partial_\zeta)^j\mathfrak H|\le C_{m,j}\Psi(|\zeta|).
                                                                    \tag{BG18}
\]
The \(O_m(|\zeta|+1)\) tangential changes of the quadratic argument on fixed disks cost at most that order in the exponent, by the uniform bound on \(H_{\rm an}'\). This and all polynomial losses are absorbed into every fixed exponent gap using (BG13). Thus (P26), (P29) and (P39) hold uniformly in the profile for the specified direction indices. The Mellin extension, the strict gap for every other fixed ray, the powers that kill earlier rays and the exact trace (P36) are unchanged.

* The operator (P44) and its bound use only the reciprocal sums of the translated nodes. In (P46)–(P50) use (BG18) in the radial integral for the difference of \(\mathfrak H\) at \(\zeta/u\) and \(\zeta\). Specifically, the integral \(\int_1^{1/u}\Psi(v|\zeta|)\,dv/v\) dominates \(\Psi(|\zeta|)(1/u-1)\) beyond a uniform fixed radius, because \(\Psi(R)/R\) is then increasing. Its positive multiple bounds the real part of the difference from below, and fixed multiples bound the absolute values of its first six logarithmic derivatives from above. This gives (P49) with \(\Psi\), so the same \(O_m(\kappa^2 L_0^{-2})\) operator estimate (P50) and the uniform smallness (P53) follow. The corrected integral in (P28) was retained throughout.

Consequently the induction (P54) and the choice of starts in **sp10-shifted-tail** §6 work simultaneously over the present family of profiles. The constants used for each fixed pair of directions are uniform in the profile. At each step the earlier bounds involve only finitely many such pairs. The \(L_{0,m}\) can be fixed before \(\kappa\) and the actual input. At the eventual fixed \(\kappa\), (BG4) permits a single finite deletion per direction to meet (P43). The total correction face bound can be taken to be one. The test function for any finite combination has the original Green poles, zero corrected readings at the selected nodes and uniform face cost.

### 5.3. Coefficient return and actual potential

The singular Green identity and absorption of **direct-face** now prove (D20) uniformly for all the profiles and sufficiently small \(\kappa\), with the starts just specified. The summability of the full-circle inverse of \(D\) and the ordinary harmonic coefficient estimates give (D24)–(D27) with the same uniform bounds on the indicated analytic input ball. The contraction with harmonic polynomials and the tangent derivative at the selected nodes are the identical ones in (D25). Nothing in these identities depends on a logarithmic power. The radial kernel in the test remains the exact \(S_n(\kappa/R)\), and the potential remains (H20) with (BG17).

For clarity, the Hilbert spaces may differ with the profile. For **each** profile the input and output use its own single Hilbert space. The Riesz return for all jets and retained endpoints is bounded by (D26) with a common constant and has the norm continuity there by the geometric tail. The potential has (H21) with uniform constants for each derivative by the floor in (BG11) and the two unchanged angular factors. The Cauchy–Schwarz proof of (H21) also gives the negative-side density bound of **cost8-root** (H1) with the present \(\Phi\). Indeed \(|Y|=r/R\) under that inversion, and \(\Phi(1/|Y|)\le r^{-2}\Phi(R)\) for \(r\le1\), so one may use a fixed positive exponent \(<r^2/2\) after \(r\) is fixed. The remaining exponential absorbs every required fixed power of \(R\), and the angular factors absorb every fixed inverse power of \(\rho\) and \(-\cos\phi\). The angular gap, all axis identities, weak-to-smooth compactness for the potential at a fixed profile and (H22) are therefore unchanged. Compactness between two different Hilbert spaces is never required.

## 6. The one-point estimate on the true graph

For all integers \(n\ge1\) define
\[
     L_n=\sqrt{n/W(n)},\qquad M_n=(n!)^{1/2} W(n)^{-n/2},
                         \qquad M_0=1 .                           \tag{BG19}
\]
We need a uniform form of **cost8-root**. For every fixed \(\gamma>0\),
\[
       \sup_{t>0}t^n e^{-\gamma\Phi(t)}
                                    \le C_\gamma^{n+1}M_n .      \tag{BG20}
\]
Indeed \(L_n^n\le e^{n/2}M_n\) and \(L_n\) is increasing. By (BG11),
\(\ell(L_n^2)\le C\ell(n)\), so \(W(L_n^2)\ge cW(n)\) and \(\Phi(L_n)\ge cn\). Thus for \(t=L_n v,\ v\ge1\), we have \(\Phi(t)\ge c'nv\) using the eventual monotonicity of \(\Phi(t)/t\). The same lower bound up to a smaller uniform constant covers the initial range, since \(L_n\) has a uniform positive lower bound and \(W\) has a uniform positive lower bound on each compact interval. Now \(v e^{-\gamma c' v}\) is bounded, proving (BG20) for \(t\ge L_n\). The range below \(L_n\) is immediate.

In the kernel proof of (H2) of **cost8-root** the real remainder for each fixed derivative of order \(p\) costs
\(C_p^{n+1}d_Y^{-p-1}(|X|/|Y|)^n\) at a source \(Y\), with \(d_Y=|Y_a|\). The complex homogeneous bounds have the same form. Use the uniform negative-side density bound in §5.3 and (BG20) for the sum of the potential and the analytic input. The two estimates of that lemma follow with \(M_n\) in (BG19), uniformly for \(p\le3\) and the fixed scales of the construction.

We detail the implicit-root transfer to prevent constants depending on an uncontrolled later order from entering this estimate. The scaled physical real field used to draw the graph has
\[
        F(u^2 h,u,s)=u^3 J_{\rm root}(Y,h),\quad Y=(u,s),\qquad
        J_{\rm root}(0,h)=A_0+B_0h,\qquad |B_0|\ge c>0 .
\]
Here \(J_{\rm root}\) is exactly the three-integral formula (H5) in **cost8-root**, via the axis identities and nonnegative root in **cost9-close**. Write \(h_0=-A_0/B_0>0\) and \(h=h(Y)\ge0\) for the actual smooth root. Use \(J_n\) formed with the Taylor polynomials through order \(n-1\) of the three indicated field derivatives in the integrals. At the true root, the preceding estimates give
\[
        |J_n(Y,h(Y))|\le C^{n+1}M_n|Y|^n .                       \tag{BG21}
\]
For \(|h-h_0|\le2,\ |Y|\le c'/L_n\) in the complex variables, one has
\[
                  |J_n(Y,h)-A_0-B_0h|\le C |Y| .                 \tag{BG22}
\]
In fact \(M_j\le L_j^j\le L_j L_n^{j-1}\) for \(1\le j<n\), and \(L_j\) grows at most polynomially with a uniform bound by (BG11). Each positive-degree sum of the three differentiated Taylor polynomials is thus bounded by
\(C|Y|\sum_{j\ge1}L_j(Cc')^{j-1}\) when \(Cc'<1/2\), as the substitution points are of size \(O(|Y|)\) on these disks. The last constant term also carries a factor \(u\). This proves (BG22), uniformly for bounded \(h_0\).

By Cauchy in \(h\) the iteration \(h\mapsto h-J_n(Y,h)/B_0\) on \(|h-h_0|\le1\) is a self-map with contraction factor at most \(1/2\) after decreasing \(c'\). Its bounded holomorphic root \(h_n\) has
\[
     |h_n(Y)-h(Y)|\le C^{n+1}M_n |Y|^n
                             \quad(|Y|\le c'/L_n,\ Y\ \text{real})
\]
by (BG21) and contraction. The true root lies in the unit disk about \(h_0\) on a common small graph neighborhood by the uniform low-order bounds of the fixed construction. Only the true nonnegative root is used for evaluation of the actual field in (BG21). The Taylor polynomials of \(h_n,h\) agree through order \(n-1\). On \(|Y|\le c'/(2L_n)\) the Cauchy remainder for \(h_n\) is bounded by \(C^{n+1}(L_n |Y|)^n\). Elsewhere on the common small disk use the bound on \(h\) and the finite sum of Cauchy coefficient bounds for this same polynomial, again costing at most \(C^{n+1}(L_n |Y|)^n\). Multiplying by \(u^2\) and using \(M_{n-2}\le C M_n\) for \(n\ge2\) proves
\[
      |H(Y)-T_{n-1}H(Y)|\le C^{n+1}M_n |Y|^n
                               \qquad(n\ge1).                    \tag{BG23}
\]
The comparison of \(M_{n-2}\) with \(M_n\) follows from the monotonicity and uniform upper bound of \(W\). The first two orders also follow from boundedness of \(h\). Rescaling to the physical chart as in (R21) of **sharp-close** changes \(C\) and the disk radius by fixed factors.

## 7. Fixed scales, family and budget conversion

We make explicit which uniformity the scalar estimates buy in the nonlinear physical construction. Use **cost9-start**, **cost9-ring**, **cost9-close** with the replacement in its §7. The only high-order inputs used there are the potential, estimates (H20)–(H22), axis gap and compactness, the analytic return with estimate (C7), and the graph estimate checked here. These have been supplied in §§5–6. The exact real observations are imposed by (D27) on the unchanged central ball. The estimate (C7) follows from (D26) for the same analytic input and cubic comparison as in §4 of **cost9-close**. All constants needed before selecting the finite reference family are common, by (BG11), (BG13)–(BG18) and the fixed analytic recovery of **cost8-axis**. The small bound for \(\kappa\) in (D20) is independent of all profiles and starts.

In particular select the central axis length, return-ball constant and small cubic pressure coefficient as in **cost9-close** §4, then the finite reference family for the specified prefix. Select the common scales \(r,\delta\) as there, with \(\kappa=\delta r\) sufficiently small. The common direction thresholds can now be fixed by §5.2 and **direct-return** §3, including the conditions on cone location and on separation from the prefix. These choices precede the selection of a profile, target point and individual fixed point. Precise thresholds may depend on the prescribed lists, with no uniformity requirement across different directions.

For each fixed profile use the compact return on its own closed convex input set, exactly as in **cost9-close** §6 and **direct-return** §3. The compactness of the potential and norm convergence of the analytic return were checked in §5.3. The volume source in the free annulus and the negative-side potential have the same role as in those proofs. At the fixed point the scaled field \(E+V_{x_0'}=E+V_{x_0}\) is the true real component in the common central fluid, with the new graph lying on or above the reference plane. The restrictions of the coupled components have the same coefficient-one incident plane and the original single outgoing condition. Hence (BG2), both endpoint equations for every retained pair, the finite complex prefix, and all the geometry, spectrum and strict readings stated in §1 hold for this **one** material. Neither the incident field nor a chamber eigenfunction is adjusted after extracting the fixed point.

Take \(\mathcal F\) to be the collection of these returned materials, allowing all the profiles of §3 with the fixed choices just made. Its uniform bounds follow from the finite chart, the common (H21) and (C7) estimates, and the fixed scales. More explicitly, the central real field is the sum of an input with common analytic bounds and a potential with uniform fixed-order bounds on the reference half-box. The graph at the marked point is a uniformly bounded nonnegative root as in §6, with its low derivative bounds and derivative in the root variable separated from zero as in (H29) and **cost9-close** §5. In particular a common disk and a common \(C^2\) wall and \(C^3\) real-field bound are available. Away from the origin on the segment to the arc, the common chart cone and the fixed clearances on the other pieces supply uniformly interior neighborhoods on every compact subsegment. The local bounds there follow also from the fixed coupled energy bounds and interior estimates of **sharp-close** and **cost9-close**. The strict arc and reflected-wall margins are preserved by the same smallness choices. This establishes exactly the hypotheses used for the uniform Jensen estimate in §2. No compactness assertion about a varying prefix or about the limit of a sequence of Hilbert inverses is needed.

Finally, (BG19), (BG23) and (BG10) give on this common disk
\[
     C_N(A)\le C\big[1+g(y(N))^{-1/2}\big]\qquad (N\ge2).          \tag{BG24}
\]
Indeed \(\ell(n)/\log(e+n)\) is uniformly bounded, and \(g\) is nonincreasing. Take the \((n+1)\)-st root of the normalized estimate at \(n\) and then the maximum up to \(N\). This also proves the simultaneous assertions \(\mathcal R_\lambda\) for every \(\lambda>1\), since \(g(y)\ge(1+y)^{-2}\) and \(1+\log\log(e^e+n)\) grows more slowly than every positive power of \(\log(e+n)\).

For the profile associated to (BG5), \(g(y(n))\ge b_n^{-2}\) for each index in the budget. Since \(b_n\ge1\),
\[
              C_n(A)\le C b_n\le C \sqrt{I_N}\,B_n
                         \qquad (2\le n\le N).
\]
This proves the upper bound of (BG6). For \(N=\infty,\ I_\infty<\infty\), use the enlarged \(f_1\) in §3. Then \(b_n\to\infty\) and \(g(y(n))b_n^2\to\infty\), so (BG24) gives \(C_n(A)=o(b_n)=o(B_n)\). This completes the three-way equivalence.

## 8. How much divergence remains

For nondecreasing budgets the series test is equivalently
\[
       \int_{y(2)}^\infty
              \frac{dy}{B_{\max(2,\lfloor\exp(\exp y)-e^e\rfloor)}^2}
                            <\infty .                            \tag{BG25}
\]
Indeed the lengths of the dyadic \(y\)-intervals are comparable to \(1/j\) and monotonicity bounds the integrand by its two endpoint levels. For arbitrary budgets use their tail infima. In particular, with \(y=y(N)\) and estimates understood at large \(N\),

* \(C_N=O(\sqrt{y\log y})\) is impossible on a single unequal material satisfying (BG2).
* For each \(\epsilon>0\), \(C_N=o(\sqrt{y\log y\,(\log\log y)^{1+\epsilon}})\) is attainable on one material, with every extra constraint of §1. Replacing \(1+\epsilon\) by \(1\) makes even the corresponding big-\(O\) bound impossible.

These follow by elementary successive logarithmic substitutions in (BG25). Thus there is no last distinguished iterated logarithm.

There is also no specified extra factor tending to infinity that can be inserted as a universal eventual lower bound in (BG7). Given any \(\omega_N\to\infty\), choose increasing \(N_i\) with \(y_i=y(N_i)\to\infty\) and \(\omega_{N_i}\ge i^2\). On \(N_{i-1}<n\le N_i\) prescribe \(B_n=i\sqrt{y_i}\), starting with \(N_0=1\). This is nondecreasing, and the integral contribution of each interval is at most \(C/i^2\). The single material obtained from condition 3 has
\[
           C_{N_i}(A)=o\big(\sqrt{y_i}\,\omega_{N_i}\big).
\]
The material here may depend on the chosen sequence \(\omega\).

For a check on the distinction between (BG7) and the full criterion, \(B_N=\sqrt{y(N)\log(e+y(N))}\) already grows strictly faster than \(\sqrt{y(N)}\) in ratio, yet it fails (BG25). For a check on nonmonotone data, arbitrarily large isolated budgets do not release the lower-order constraints in all subsequent maxima. The tail infimum in (BG5) is forced by the definition (BG1).

The implication under divergence in (BG3) uses the actual unbounded exterior and its outgoing difference. The constructions on the convergent side keep strict nonmatching readings. These results test the one-point regularity cost of imposing the real mirror jet. They do not produce equal far fields for two different legal materials or exclude a match with all its independent obstructions absent.
