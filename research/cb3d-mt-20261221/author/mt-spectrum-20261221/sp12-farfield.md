# An outgoing far-field bound on the common angular atom and the Taylor costs

Use model units \(k=1,\ p=e^{iz}\) and the coefficients (AC1)–(AC21) of **sp12-center-v2**. In particular all real mirror rows (BG2) vanish with one fixed unit phase \(\eta\). Put
\[
    \mathcal W=\eta(U_A-U_A\circ M),\qquad
    V_\Delta=\Re\mathcal W,\quad J_\Delta=\Im\mathcal W,\qquad
    \mathcal E=\|F_A-F_A\circ M\|_{L^2(S^2)} .
\]
The complex far-field convention is \(e^{iR}/(4\pi R)\). The reflection preserves the coefficient-one incidence, so \(\mathcal W\) is exactly outgoing. Write \(\mathcal O\) for the unbounded common exterior. Assume \(\mathcal E>0\), as is forced by the reflected-wall test below. The result concerns
\[
                  b_*=\inf_{k\ge0} b_k ,
\]
where the index \(k\) here denotes angular order. In the saturated examples of **sp12-critical-v2** this is \(2\pi\kappa^2\). The following estimate uses only a far-field difference norm and explicit geometric and field priors. The constants are deliberately elementary.

## 1. An explicit upper bound

Choose the following data.

* In \(|X-P|<r_0\) the own fluid is given by \(a>H(u,s)\) with \(|H(Y)|\le B_H |Y|^2\). In this fluid let \(|\partial_x V|, |\nabla\partial_x V|\le B\), with \(B\ge1,\ V=\Re(\eta U_A)\).
* Choose \(D_1\ge\max(100,16/r_0,100(1+B_H))\), so \(t_*=1/(D_1+1)\) and \(Y_0=P+t_* e_t\) lie in the small exposed chart. Let \(0<r\le t_*^2/4096\). In this chapter \(r\) is a path clearance parameter, independent of the scale denoted by the same letter in (AT1).
* Choose a sphere of radius \(R\) centered at the physical origin and enclosing both materials. For each point of the sphere suppose there is a chain \(Y_0,Y_1,\ldots,Y_j\), \(j\le J\), with steps at most \(r/2\), ending within \(r/2\) of that point and with each ball of radius \(4r\) about the chain centers contained in \(\mathcal O\). Take \(M_{\rm path}\ge40B\) bounding \(|\mathcal W|\) on these balls.

Such data exist for every fixed legal exposed configuration by local smoothness, open connectedness, finite paths, and compactness of the sphere, reducing \(r\) as necessary. Define
\[
   C_r=16e^{5r/2},\qquad
   \mathcal C=\frac{1024\pi^3 R^2 e^{r/2}}{r}\,
                                      C_r^2 M_{\rm path}^2 .
\]
Then
\[
    2^{1/3}\limsup_m W_m^\#
       \ \le\ b_*
       \ \le\ \frac43\,2^J\log\frac{\mathcal C}{\mathcal E^2} .   \tag{AF1}
\]
The first left-hand expression can be enlarged to include the other contributions in (AC10). In the family (AT1), the middle quantity is **exactly** the scheduled mass with multiplicity and the displayed prefactor. In particular \(\kappa^2\le(2^{J+1}/(3\pi))\log(\mathcal C/\mathcal E^2)\). If the full norm is unavailable, any certified positive lower bound on it, for example the modulus of a single difference coefficient in an orthonormal spherical harmonic basis, can replace it. The estimate involves no angular cutoff in its use of the measured norm. It is conditional on the stated priors and does not provide them from noisy data.

## 2. A fixed ball, independent of the atomic coefficient

For \(\Re w>0,\ \tau=(D_1+\sqrt w)^{-1}\), the complex observation \(\tau e(\theta)\) is valid for
\[
           |\theta|\le|\tau|/4,
       \qquad |f(\theta,\tau)|\le 10 B.                           \tag{AF2}
\]
To prove this write \(\tau=\tau_1+i\tau_2\) and \(\tau e(\theta)=U+iY\) with real vectors in the mirror plane. Then \(\tau_1-|\tau_2|\ge D_1|\tau|^2\) and \(|\tau|\le1/D_1\). The two perturbations from \(\tau_1 e_t,\tau_2 e_t\) have sum of norms at most \(2|\tau|^2\) by the sine and cosine series. For a real unit fluid normal \(\nu=(e_t-e_x)/\sqrt2\) at the marked point,
\[
       \nu\cdot U-|\nu\times Y|
          \ \ge\ (D_1/\sqrt2-2)|\tau|^2 .
\]
The real disk centered at \(P+U\), perpendicular to \(Y\), with radius \(|Y|\), therefore lies in the own fluid with a collar of width at least \(cD_1|\tau|^2\), since all its points are within \(4|\tau|\) of \(P\). The inequality also covers \(Y=0\) by taking a single point.

Use (AC4) with the real center \(P+U\), imaginary length \(|Y|\) and direction \(Y/|Y|\) if nonzero. This defines the holomorphic continuation jointly in the complex coordinates. For clarity, where \(Y\ne0\), choose a local real analytic frame perpendicular to \(Y\). The wave expression is real analytic in \(U,Y\) on open neighborhoods of the disks with clearance. Near \(Y=0\) it equals the ordinary holomorphic Taylor extension by the wave series. Every disk along \(U+i vY\), \(0\le v\le1\), is a subdisk of the original, so the Cauchy–Riemann identities propagate along this path by real analyticity. Orthogonal invariance makes the definition independent of the chosen frame. In the wave expression the initial data are \(\partial_x V\) and \(i\partial_{Y/|Y|}\partial_x V\). The absolute bound is \(e^{|Y|} B(1+3|Y|)\le10B\), proving (AF2) also up to the finite boundary in \(w\).

Cauchy in \(\theta\) and \(|D_1+\sqrt w|\le(D_1+1)|1+w|^{1/2}\) give for every angular coefficient in **sp12-center-v2**
\[
       |h^{[k]}(w)|\le 10B\,[4(D_1+1)]^k
                                         |1+w|^{k/2}.
\]
After division by the corresponding holomorphic factor using the principal power of \(1+w\), the bounded function has unchanged singular coefficient \(b_k\), by (AC5a). Consequently
\[
       |h^{[k]}(w)|\le 10B\,[4(D_1+1)]^k
                        |1+w|^{k/2} e^{-b_*\Re w}.               \tag{AF3}
\]
The zero coefficients satisfy this automatically. This argument uses no uniform lower bound for the first nonzero angular coefficient. On \(|w-1|\le1/4,\ |\theta|\le1/(16(D_1+1))\) the angular series has ratio in the bounds at most \(3/8\), within the disk of (AF2). Therefore the real normal derivative continued to this patch has modulus at most \(20B e^{-3 b_*/4}\).

In complex tangential coordinates \((T,S)\), take \(|T-t_*|, |S|\le t_*^2/1024\). This polydisk lies in the preceding patch by
\[
      \tau=(T^2+S^2)^{1/2},\qquad
      \theta=\arctan(S/T),\qquad w=(1/\tau-D_1)^2
\]
with the near-positive branches. Indeed \(|\tau-t_*|\le2t_*^2/1024\), \(|\theta|\le4t_*/1024\) and \(|1/\tau-D_1-1|\le4/1024\). Denote the derivative in these variables by \(F(T,S)\). The odd real difference \(V_\Delta\) has Cauchy data \(0,2F\) at \(x=0\). Its value on the real ball about \(Y_0\) of radius \(r\) is
\[
             2x\operatorname{avg}_{\omega\in S^2}
                 F(t+i x\omega_1,s+i x\omega_2)\cos(x\omega_3).
\]
In fact the coefficient of \(2x^{2j+1}\) in this expression is
\((-1)^j(\partial_t^2+\partial_s^2+1)^j F/(2j+1)!\) by spherical averaging of the power of a linear form, matching the analytic Cauchy recursion. The indicated arguments stay in the polydisk. This proves
\[
            \sup_{B_r(Y_0)} |V_\Delta|
                        \le M_{\rm path}e^{-3 b_*/4}.              \tag{AF4}
\]
A fixed ball here is essential. Factoring a different shrinking angular cone for each atomic coefficient would not yield (AF1).

## 3. Propagation and the true outgoing flux

For any real or complex solution \(T\) of \((\Delta+1)T=0\) in \(B_{4r}(Y)\), the lift \(e^v T(X)\) is harmonic in the corresponding four-dimensional ball. Its spherical root mean square is nondecreasing and logarithmically convex as a function of the logarithm of the radius, by the orthogonal expansion into homogeneous harmonics and Cauchy–Schwarz, using absolute squares also for complex data. If \(|T|\le M_{\rm path}\) on the large ball and \(|T|\le d\) on \(B_r(Y)\), the spherical root mean square at radius \(2r\) is at most \(e^{5r/2}\sqrt{M_{\rm path}d}\), by passage to the limit at \(4r\) if necessary. The volume root mean square there is no larger. At a point within \(3r/2\) use a ball of radius \(r/2\) in the mean value formula. The square root volume ratio is \(16\), giving
\[
               \sup_{B_{3r/2}(Y)}|T|
                           \le C_r\sqrt{M_{\rm path} d}.
\]
After at most \(J\) steps starting with (AF4), the supremum on the last ball of radius \(r\) is at most
\[
             C_r^2 M_{\rm path}
                       \exp[-\tfrac34\, 2^{-J} b_*] .
\]
At each point of the sphere of radius \(R\), the normal derivative is bounded by this last bound times \(8 e^{r/2}/r\), by differentiating the four-dimensional mean over a ball of radius \(r/2\) and estimating the boundary integral. For \(J_\Delta\) use \(M_{\rm path}\) and \(8 e^{r/2}M_{\rm path}/r\) there.

The outgoing current identity gives
\[
     \frac{\mathcal E^2}{16\pi^2}
       =\Im\int_{|X|=R}\overline{\mathcal W}\,
                                  \partial_\nu\mathcal W\,dS
       =\int_{|X|=R}
          (V_\Delta\partial_\nu J_\Delta-
                                J_\Delta\partial_\nu V_\Delta)\,dS .
\]
Indeed the imaginary part of the Green flux on spheres is constant through the free annulus to infinity. Substitution of the given outgoing expansion and its radial derivative gives the first expression. The two terms on the right are bounded in total by
\[
      \frac{64\pi R^2 e^{r/2}}r\, C_r^2 M_{\rm path}^2
                     \exp[-\tfrac34\, 2^{-J} b_*] .
\]
This proves (AF1). In particular it is unnecessary to infer a lower bound for a real component of an individual high spherical mode from its complex magnitude.

## 4. The same bound with the Taylor cost added

With the graph and field hypotheses of **cost7-rate** in addition, there are constants \(C,c>0\) controlled by the local bounds and paths, for which
\[
            \mathcal E^2\le C\exp\left[-c
                    \left(b_*+\sum_{j\ge1}\frac1{j C_{2^j}(A)^2}\right)
                                      \right].                   \tag{AF5}
\]
The quantitative claim is uniform for a family with common local chart and field bounds and the above chain data. For one material this estimate is consistent with (AC20). It also uses all the central angular coefficients, so no prescribed nonzero central order or arc reading enters its constants.

To prove it, increase \(D_1\) and the local cap constants if necessary, fixing the chain data for this choice. The shift leaves the \(b_k\) unchanged by (AC5a). Retain the good orders and last windows of (BG8), allowing a fixed additional cutoff in \(j\). In the proof of (R7), replace the axial restriction of \(\partial_x V_l\) by its restriction to **any complex unit line in the two-dimensional mirror plane** through \(P\). The ball Cauchy estimates in (R6) are uniform on those lines. The limit coefficients are zero through the same fraction of the cap order since the limiting homogeneous polynomials are precisely the real jets, which vanish on the mirror plane by (BG2), hence also on its complexification. For detail, the proof of the coefficient identification after (R6) compares homogeneous polynomials on a real open box, so equality also holds in complex directions. For the first derivative \(\partial_x\), Cauchy consumes a factor \(C/r_l\) in the neighboring difference estimates, absorbed into \(e^{-c A_l}\) as in §3 of **cost7-rate**. Telescoping the coefficients of degrees below \(\epsilon n_l\) on a smaller fixed fraction of the complex radius costs
\[
                C\sum_{b\ge0} e^{-c A_{l+b}}
                             (r_l/(2r_{l+b}))^k
\]
in degree \(k\), where \(A_{l+b}\ge(1+b)n_l\) and \(\log(r_l/r_{l+b})\le C b\). The sum over \(k<\epsilon n_l\) is exponentially small for a common \(\epsilon>0\), and higher terms are handled by the same geometric remainder. Thus (R7) holds on that whole mirror polydisk with a uniform reduction in radius.

On the positive boundary window in (BG8) take \(w=iv\), \(|\theta|\le|\tau|/4\), \(\tau=(D_1+\sqrt w)^{-1}\). By increasing the fixed window coefficient the complex tangential point lies inside the preceding polydisk at the last cap \(l\), with \(|\tau|\asymp r_l\). The disk argument of §2 applies simultaneously to the actual fluid and the polynomial cap: (R5) gives a common quadratic graph bound on the real patch, and choosing the window coefficient large keeps the disk away from the outer rim of the cap. A collar of size \(c'|\tau|^2\) lies in both domains. On it \(V_l-V\) has real supremum at most \(C e^{-c n_l}\) by the cap approximation. Interior estimates for the two derivatives required in (AC4) lose only a fixed power of \(1/|\tau|\), absorbed by \(e^{-c n_l}\), since \(2^j\ge2\lceil B_0 C_{2^j}^8\rceil\) at good orders, and \(n_l\in(2^{j-1},2^j]\). The holomorphic cap value obtained by (AC4) equals that in (R7) by the same continuation from the real disk, which here lies in the cap ball of analyticity. Consequently
\[
           |f(\theta,\tau)|\le C e^{-c 2^j}
                       \qquad(|\theta|\le|\tau|/4)
\]
on each such window. By Cauchy with **the same angular radius as in (AF2)**, every nonzero coefficient after the normalization of (AF3) is bounded there by \(C e^{-c 2^j}\), uniformly in the coefficient index. This equality of the two radius choices prevents an extra exponential loss in angular order.

Apply (AC5) in the complex interior at \(|w-1|\le1/4\) to every normalized coefficient. The atomic term is \(b_k\Re w\), and the boundary contributions from the good intervals are at least a common positive multiple of \(\sum_{j\in\mathcal I}1/(j C_{2^j}^2)\), as in (AC19)–(AC20). The omitted terms have uniformly bounded sum by the bad-order estimate of **sp11-budget** §2 and the fixed cutoff. Hence the bound used in (AF4) gains the factor
\(C'\exp[-c'\sum_{j\ge1}1/(j C_{2^j}^2)]\) with uniform constants. The proof in §3 now gives (AF5).

## 5. What the reflected-wall failure supplies

If \(X_\dagger\) lies on the reflected wall in the own exterior of \(A\), is exposed to \(\mathcal O\), and \(|U_A(X_\dagger)|>1/2\), then \(|\mathcal W(X_\dagger)|>1/2\) by the wall trace. Thus \(\mathcal E>0\) by Rellich and continuation from infinity. The pointwise failure alone does not specify the constants in (AF1). With geometric clearance and field bounds one can certify an explicit positive lower bound for \(\mathcal E\), even if the arc reading is omitted.

For this purpose take \(Y_\dagger\in\mathcal O\) near that point with \(|\mathcal W(Y_\dagger)|\ge1/4\), by continuity. Use a chain of at most \(J'\) steps as in §1, now starting at a center on the sphere of radius \(R\) and ending at \(Y_\dagger\). Reduce \(r\) and enlarge the field bound if needed, taking \(M_{\rm path}\) also on this chain and throughout \(R-2r\le |X|\le R+2r\), which we assume is in the free exterior. Require \(R>4r\). Applying §3 to the whole complex \(\mathcal W\) in this direction shows that its supremum in the first ball of radius \(r\) satisfies
\[
       \sup|\mathcal W|\ge
          s_*:=M_{\rm path}
                    (1/(4C_r^2 M_{\rm path}))^{2^{J'}} .
\]
Indeed the last bound is \(C_r^2 M_{\rm path}\) times the first normalized supremum raised to the power \(2^{-j}\) after \(j\le J'\) steps. The first normalized supremum is at most one. There is therefore a point on some sphere of radius \(R'\in[R-r,R+r]\) with \(|\mathcal W|\ge s_*/2\). By interior differentiation of the lifted mean we may use \(B_1=32 e^{r/2} M_{\rm path}/r\) as a bound on the full gradient on this band, also on chords of length at most \(r/2\) from that point using the larger free band. On the cap of chord radius \(d_*=\min(r/2,s_* /(4B_1))\) the magnitude is at least \(s_*/4\). Since its area is \(\pi d_*^2\),
\[
     \|\mathcal W(R'\cdot)\|_{L^2(S^2)}\ge
             c_*:=\frac{\sqrt\pi d_*s_*}{4(R+r)} .
\]
Take an integer \(L\) so large that
\[
          \frac{4\pi(R+r)^2 B_1^2}{(L+1)(L+2)}<c_*^2/2 .
\]
The left side bounds the squared norm of modes of degree above \(L\) by integration of the squared angular gradient. Thus the first \(L+1\) levels carry at least \(c_*^2/2\).

For clarity, the degree-\(l\) outgoing radial multiplier of each orthonormal far-field coefficient is the solution of
\[
       T''+\frac2u T'+\left(1-\frac{l(l+1)}{u^2}\right)T=0,
       \qquad T\sim e^{iu}/(4\pi u).
\]
It equals \(e^{iu}/(4\pi u)\) times the polynomial in \(1/u\) with coefficients \(i^j(l+j)!/[2^j j!(l-j)!]\), \(0\le j\le l\), by direct substitution and the outgoing condition. The conjugate solution has incoming behavior and is independent. Consequently the low multipliers on the band have absolute values at most \(H_L/(4\pi)\), with the explicit finite number
\[
             H_L=\max_{0\le l\le L}
                  \frac1{R-r}\sum_{j=0}^l
                 \frac{(l+j)!}{2^j j!(l-j)!(R-r)^j}.
\]
The lower bound
\[
                       \mathcal E\ge
                           \frac{4\pi c_*}{\sqrt2 H_L}            \tag{AF6}
\]
now follows by orthogonality. This argument avoids assuming that analytic continuation from infinity is uniformly stable. The lower bound may be very small. It is uniform when the extra path and field priors and the witness margin are uniform, for example within a fixed finite-chart realization with the clearances retained and the deformations uniformly small.

The use of the far field in (AF1) is direct. Given the full complex far field one computes the norm of its reflected difference, with the normalizing factor \(4\pi\) as above. If only a finite part has a certified nonzero difference, that partial norm suffices for the indicated upper bound. The result separates a bound using specified priors from a uniqueness or stability theorem without them. Under the rescaling of **sharp-close** the calculations are applied in model coordinates after multiplying measured physical far-field amplitudes by the fixed wave number and rotating the angular variable.
