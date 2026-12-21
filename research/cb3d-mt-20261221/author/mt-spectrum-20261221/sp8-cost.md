# Quantitative deterioration of the finite dual problem at the logarithmic endpoint

This note works on the linear test space of **sp7-exact-sharp.md**. The exact multiplier (U1) is retained throughout the lower bound. Let \(m\ge1\) be fixed and let \(\mathcal V_N\) be the antisymmetric real harmonic tests with all full-circle modes \(|j|<m\) absent and degree at most \(N\). Fix \(\kappa>0,\ \gamma>0\). Write
\[
  \Phi_\lambda(T)=T^2/\log^\lambda(e+T),\qquad
  \mathcal T_\lambda(N)=
           \int_e^{\max(e,N)}\frac{dv}{v(\log v)^\lambda},
                      \qquad 1\le\lambda\le2 .                   \tag{Q1}
\]
In particular
\[
 \mathcal T_1(N)=\log\log N,\qquad
 \mathcal T_{1+\epsilon}(N)=
         \frac{1-(\log N)^{-\epsilon}}{\epsilon}\quad(N\ge e).
\]
All constants in this note may depend on the fixed functional and fixed parameters, but are uniform in \(N\) and \(\lambda\) in the displayed range.

## 1. Lower bound for every fixed nonzero finite block

Let \(\Lambda\ne0\) be a fixed real linear functional supported on finitely many homogeneous degrees of the space. Define, using \(R=|X|\),
\[
    \mathcal B_{\lambda,N}=
      \sup_{0\ne P\in\mathcal V_N}
       \frac{|\Lambda(P)|}
        {\| \mathcal H_\kappa P\|_{L^2(\{a<0,\ R\ge1\},
                                      e^{-2\gamma\Phi_\lambda(R)}dX)}} .
\]
For all sufficiently large \(N\) one has
\[
                 \log \mathcal B_{\lambda,N}
                          \ge c\mathcal T_\lambda(N)-C.          \tag{Q2}
\]
This bound therefore also holds with the weaker projected norm in (H1)–(H2) for \(m=3\), or with the analogous projection onto \(|j|<m\). In particular at the critical exponent the norm grows at least as a fixed positive power of \(\log N\). For \(1<\lambda\le2\), taking the unrestricted supremum over finite tests yields
\[
                  \log \mathcal B_{\lambda,\infty}
                           \ge c/(\lambda-1)-C.                  \tag{Q3}
\]
This is a lower estimate on degeneration, with constants not asserted optimal.

The denominator is a norm on each finite-dimensional space. Indeed an identically zero measured function extends by analyticity to \(R>0\). On real radial rays as \(R\to\infty\), division by the highest degree isolates its leading homogeneous term since \(S_n(0)=1\). The same argument for the projected norm first uses that at fixed transverse radius and axial coordinate the finite angular polynomial, if equal to a discarded low polynomial on an open arc, is equal to it on the full circle. Its known full-circle gap then makes it zero. This also follows from a vanishing projected norm by almost-everywhere slice equality and continuity of the unprojected expression.

### Finite-order representation

For \(N\) at least the last active degree, put \(B_N=1+\mathcal B_{\lambda,N}\). Repeat §§2–3 of **sp7-exact-sharp.md** with this finite-dimensional domain and a Hilbert representative of norm at most \(B_N\). With the notation there, the representing measure \(\mu_N\) on \(R\ge1,\ a\le0\) or \(u\le0\) now satisfies
\[
          \int e^{c_0\Phi_\lambda(R)}\,d|\mu_N|
                     \le C B_N,\qquad c_0=\gamma/2.              \tag{Q4}
\]
This follows by Cauchy–Schwarz with \(\Phi_\lambda\ge\Phi_2\), using invariance under interchange. Its actual-coordinate potential \(V_N\) is (U5). The finite polynomial \(A\) on the unit sphere and entire comparison field \(U_*\) of §3 there are **fixed** by \(\Lambda\), independent of \(N,\lambda\). They use the same factors \((i\kappa)^{-n}\) and \((2n-1)!!\) as in that proof. With
\[
     D=\Omega\prod_{j=1}^{m-1}(\Omega^2+j^2),
             \qquad W_N=D(V_N-U_*),
\]
the integrated formal Taylor coefficients of \(W_N\) vanish **through degree \(N\)**. In fact (U6)–(U7) apply through just these degrees, and any first nonzero homogeneous term of degree at most \(N\) would still pair nontrivially with a harmonic of that degree. No restriction is placed on the remaining coefficients of the represented potential.

### A uniform family of complex paths giving smallness on a real ball

Use the orthogonal coordinates \(t=(Z_a+Z_u)/\sqrt2,\ x=(Z_a-Z_u)/\sqrt2,\ s=Z_s\) in the actual variable \(Z\). Unlike line uniqueness using derivatives one at a time, quantitative propagation needs simultaneous estimates on an open set. Fix \(b>1\) and take
\[
             Z(t)=(t,t^2 p,t^2 q)_{t,x,s},\qquad
             p,q\in\mathbb R,\quad p^2+q^2\le\epsilon_0^2 ,
                                                                    \tag{Q5}
\]
with \(\epsilon_0>0\) sufficiently small depending on \(b\) only. Here \(q\) is a real transverse parameter, unrelated to the argument of \(S_n\). Work in \(\mathcal D_b=\{\Re t>|\Im t|+b|t|^2\}\). For a source \(Y=X/R^2\) outside the missing wedge, put \(d_Y=(Y_x^2+Y_s^2)^{1/2}\). The two distances from \(t\) to \(Y_t\pm i d_Y\) are each at least \(b|t|^2/\sqrt2\) on the closed domain other than zero. The larger distance is at least \(d_Y\) by the triangle inequality. The product is consequently at least
\[
       c b |t|^2(d_Y+b|t|^2).
\]
This product is the modulus of the unperturbed complex squared distance at \((t,0,0)\). Adding the transverse displacement in (Q5) changes that squared distance by at most
\(2\epsilon_0 |t|^2 d_Y+\epsilon_0^2 |t|^4\). Choose \(\epsilon_0\) so the change is at most half the preceding lower bound. This proves nonvanishing, a common square-root branch fixed from positive real \(t\), and a bound \(C(1+|t|^{-M_0})\) for every kernel after applying the fixed angular operator \(D\). Indeed \(\mathcal D_b\) is simply connected (it is the inversion of the translated sector), all coordinates are bounded, and derivatives introduce only fixed powers of the inverse squared distance. The real points on these paths are in the true wedge \(Z_a,Z_u>0\) by reducing \(\epsilon_0\) if needed. The bounds are uniform in \(p,q\) above.

Write \(F(t)=W_N(Z(t))\). The estimates just given imply
\[
 \begin{split}
       |F(t)|&\le C B_N(1+|t|^{-M_0}),\\
       |F(t)|&\le C B_N e^{-c_1\Phi_\lambda(T)}
                   \quad\text{when } T=1/|t|\ge T_0,\
                                    \eta\Phi_\lambda(T)\le N .    \tag{Q6}
 \end{split}
\]
For the second bound use \(k=\lfloor\eta\Phi_\lambda(T)\rfloor\) with a fixed small \(\eta>0\). The Taylor polynomials in the three \(Z\)-variables through degree \(k-1\) cancel upon integration. At \(R\le\delta T\) the scaled kernels of (U5) after \(D\) have Taylor tails bounded by \(C2^{-k}\), since \(|Z(t)|\le C/T\) and a sufficiently small fixed \(\delta\) keeps \(R|Z(t)|\) within half the common complex radius in §2 of **sp7-exact-sharp.md**. The entire comparison field has the same tail bound for \(T\) large. At \(R>\delta T\) the truncated kernels have modulus at most \(C k\max(1,(C'R/T)^k)\). Uniformly in \(1\le\lambda\le2\),
\[
 \Phi_\lambda(R)\ge c_\delta\Phi_\lambda(T)
                             (1+\log^+(C'R/T))\quad(R>\delta T)
\]
for large \(T\). On \([\delta T,T]\) use \(\Phi_\lambda(R)\ge\delta^2\Phi_\lambda(T)\), and above \(T\) use eventual monotonicity of \(\Phi_\lambda(R)/R\), uniformly for these \(\lambda\). Thus the actual kernels and the truncated kernels in the large-\(R\) range cost at most \(C e^{c_0\Phi_\lambda(R)/2}\) for small enough \(\eta\), by the first polynomial bound and the displayed estimate. Integration using (Q4) proves (Q6). This argument needs no cancellation above degree \(N\).

On \(\Re\zeta>0\) put \(t=1/(b+\sqrt\zeta)\) and
\(H(\zeta)=t^{M_0} F(t)/(C_1B_N)\). It is holomorphic with \(|H|\le1\), by (Q6) for a large enough \(C_1\). It is continuous at finite boundary points. At \(\zeta=iv\), \(T=|b+\sqrt{iv}|\) is comparable to \(\sqrt v\) for large positive \(v\). Fix \(v_0\) large and \(c_2>0\) small. For \(v_0\le v\le c_2 N\), the second inequality of (Q6) gives, increasing \(C_1\) if necessary,
\[
                   -\log |H(iv)|\ge c_3\,v/(\log v)^\lambda .
\]
The half-plane logarithmic mean inequality proved in §5 of **sp7-exact-sharp.md** now yields, at every \(A_0\in[1,2]\),
\[
                    |H(A_0)|\le C e^{-c_4\mathcal T_\lambda(N)}.
\]
Indeed the relevant portion of the Poisson integral has density at least a constant times \(v^{-2}\). Discarding \([e,v_0]\) and replacing the upper limit \(N\) by \(c_2 N\) changes the integral by a uniformly bounded amount. If \(H(A_0)=0\) the bound needs no argument. On the resulting fixed positive \(t\)-interval the factor \(t^{M_0}\) is bounded below. By the open range of \((t,p,q)\mapsto(t,t^2p,t^2q)\) at any interior point with \(t>0\), we have a fixed real ball \(\mathcal B\) compactly in the wedge with
\[
            \sup_{\mathcal B}|W_N|
                              \le C B_N e^{-c_4\mathcal T_\lambda(N)} .
                                                                    \tag{Q7}
\]

### Propagation to a fixed exterior shell and a nonzero discrepancy

Use the connected open set
\(\mathcal O=\{Z_a,Z_u>0\}\cup\{|Z|>1\}\).
The equation for \(W_N\) there is \((\Delta+\kappa^2)W_N=0\). On each fixed compact subset, \(|W_N|\le C B_N\) by (Q4), because the kernel and its fixed derivatives are bounded away from the closed source set. It follows from (Q7) that
\[
             \sup_{2\le |Z|\le3}|W_N|
                               \le C B_N e^{-c_5\mathcal T_\lambda(N)}
                                                                    \tag{Q8}
\]
with \(c_5>0\). Here are details of the propagation. Lift to the harmonic function \(e^{\kappa v} W_N(Z)\) in the additional real variable \(v\). The normalized squared ball norm of a harmonic function is logarithmically convex in the log radius, by the orthogonal homogeneous harmonic expansion on a concentric ball. In detail, on any smaller ball the Poisson kernel on a larger ball gives the convergent expansion in harmonic homogeneous terms, orthogonal by Green's identity. Dividing the squared integral by the ball volume gives a sum of nonnegative multiples of \(r^{2n}\), so Hölder gives the asserted convexity. Thus normalized \(L^2\) smallness on radius \(r\) and boundedness on radius \(4r\) give the geometric mean bound on radius \(2r\). Shift the center by at most \(r\), at a fixed volume-ratio cost. Finite chains of such balls from the initial ball cover the compact real shell at \(v=0\), since the lifted open set is connected and the chains along fixed compact paths can use a fixed positive clearance for each path. The mean estimate on smaller balls gives the supremum. Each step shrinks the positive exponent only by a fixed factor. This proves (Q8) independently of \(N,\lambda\).

There is a lower bound \(c_6>0\) for the left side of (Q8), independent even of the particular representing measure. To see this, take a real spherical harmonic \(Y_l\) of some fixed degree \(l\) for which
\(c_l=\int_{S^2}(D_\omega A)(\omega)Y_l(\omega)\,d\omega\ne0\).
It exists since the fixed density has the angular gap and \(D_\omega A\ne0\). Project \(D V_N\) and \(D U_*\) onto \(Y_l\) at radius \(r>1\). Both radial functions obey
\[
          f''+2f'/r+(\kappa^2-l(l+1)/r^2)f=0 .
\]
The former belongs to the subspace whose incoming coefficient at infinity is \((-1)^l\) times the outgoing coefficient, by (U11). The latter has the **opposite** relation with nonzero coefficients by (U12). More explicitly, if two solutions from the first family have the same outgoing coefficient, their difference has both coefficients zero, hence vanishes. Indeed \(g=r f\) and \(g'\) tend to zero for this difference by the differentiated expansions. For \(E=|g'|^2+\kappa^2|g|^2\), the ODE gives \(|E'|\le C_l r^{-2}E\); integration forces \(E\equiv0\). The expansions can be differentiated once in \(r\) by the same distance expansion in (U11) and polynomial integration by parts in (U12). The span of all first-family restrictions to \([2,3]\) is therefore of dimension at most one, since the outgoing coefficient is injective on that span by uniqueness for the radial ODE. It is closed in \(C([2,3])\). The fixed projected comparison wave is outside this subspace by the two nonzero opposite relations and radial uniqueness. Its distance from it is strictly positive. Dividing that distance by \(\int |Y_l|\) proves the claimed lower bound.

Combining with (Q8) gives \(\log B_N\ge c_5\mathcal T_\lambda(N)-C\). To replace \(B_N=1+\mathcal B_{\lambda,N}\) by \(\mathcal B_{\lambda,N}\), use a single fixed test on which \(\Lambda\ne0\); its norm is bounded above uniformly since \(\Phi_\lambda\ge\Phi_2\). This proves (Q2)–(Q3).

## 2. Matching upper bound, including the exact multiplier

Use the stronger conclusion that the same upper estimate holds with the smaller norm
\[
     K=\|w\,J\mathcal H_\kappa P\|_{L^2(\mathcal A)},\qquad
     w=\exp[-\gamma\Phi_\lambda(R)-1/\sqrt\rho-1/\sqrt{-\cos\phi}]
\]
where \(\mathcal A=\{a<0,\ R\ge1\}\), \(\rho,\phi\) are transverse polar coordinates in \((a,u)\), and \(J\) subtracts the projection on the modes \(|j|<m\) on the half-circle in the weighted angular norm of **sp7-helmholtz.md**. For any fixed real ball of radius \(B\),
\[
                 \sup_{|X|\le B}|P(X)|
                           \le C_B e^{C_B\mathcal T_\lambda(N)} K .
                                                                    \tag{Q9}
\]
This also bounds every fixed derivative on a fixed ball by the harmonic mean formula. Consequently on either of the two measured norms,
\[
     c\mathcal T_\lambda(N)-C
         \le \log\|\Lambda\|_{\lambda,N}
         \le C_\Lambda(1+\mathcal T_\lambda(N)).                  \tag{Q10}
\]
Here the norm denotes the dual norm on the finite test space with the exact \(\mathcal H_\kappa\) measurement. The upper bound does not require taking \(\kappa\) to zero with \(N\) or \(\lambda-1\). It works for any fixed \(\kappa>0\), and also for \(\kappa=0\) with the obvious static interpretation. It is uniform on compact bounded sets of \(\kappa\) for the upper estimate. The lower bound in §1 was for fixed \(\kappa>0\).

### 2.1. Recovering the differentiated test on a measured ray

Set \(V=\mathcal H_\kappa P,\ Q=DP,\ Z=D V=\mathcal H_\kappa Q\), where in this section \(D\) acts in the \(X\)-variable and \(Z\) denotes a function. Put \(d=2m-1\). Kelvin inversion \(I(X)=X/|X|^2\) gives the homogeneous Helmholtz solution
\[
                       U(Y)=|Y|^{-1} Z(I Y),\qquad Y\ne0 .
\]
Indeed each term is \(|Y|^{-2n-1}Q_n(Y) S_n(\kappa|Y|)\) with \(Q_n=D P_n\); insertion of (U1) in the radial equation verifies the claim. This real spherical branch is used on both sides of the argument. On the open measured region \(Z=D(JV)\) distributionally, by angular annihilation on the open interval as in (W4).

Take \(X_1\) with \(R_1=|X_1|\ge4,\ a_1<-\delta,\ 0<\delta\le1\). Then
\[
       |Z(X_1)|\le C\,\delta^{-3/2}(R_1/\delta)^d
           \exp\big[C\Phi_\lambda(R_1)+C\sqrt{R_1/\delta}\big] K . \tag{Q11}
\]
To prove it take the radial smooth mean of the harmonic lift \(e^{\kappa v} U(Y)\) centered at \((I X_1,0)\) with radius \(\varepsilon=c_1\delta/R_1^2\) for a small absolute \(c_1>0\). Integrating the extra real variable gives a kernel \(\psi_\varepsilon(Y-I X_1)\) with derivatives through degree \(d\) bounded by \(C\varepsilon^{-3-l}\) at order \(l\), supported in the indicated radius. After inversion this expresses \(Z(X_1)\) as the integral of \(Z(X)\) against
\[
                   R_1^{-1} R^{-5}
                             \psi_\varepsilon(I X-I X_1).
\]
Its support is in \(|X-X_1|<\delta/2\); for instance use the inversion distance formula
\(|I X-I X_1|=|X-X_1|/(R R_1)\), and the comparability \(R\asymp R_1\) there. Move the angular operator from \(J V\) to this kernel by integration by parts in ordinary Lebesgue measure. Every nonzero angular derivative of \(I X\) has size at most \(C/R_1\), and the radial factor is unchanged. Thus the differentiated kernel has supremum at most \(C\delta^{-3}(R_1/\delta)^d\), and the volume of support is \(O(\delta^3)\). There \(|a|>\delta/2\), so \(\rho^{-1/2}+(-\cos\phi)^{-1/2}\le C\sqrt{R_1/\delta}\). The radial exponent is at most \(C\Phi_\lambda(R_1)\). Cauchy–Schwarz proves (Q11).

In particular for \(a<-3\) and \(X_1=tX\) with \(0<t\le1,\ tR\ge4\), take \(\delta=t\). Since \(t\ge4/R\), all polynomial factors and \(e^{C\sqrt R}\) can be absorbed, giving
\[
                    |Z(tX)|\le C e^{C\Phi_\lambda(R)} K.          \tag{Q12}
\]
The bound is uniform for \(1\le\lambda\le2\). One uses \(\sup_{4\le v\le R}\Phi_\lambda(v)\le C\Phi_\lambda(R)\), which follows by monotonicity here or the comparisons in (H8). Neither the full angular polynomial nor its missing low modes have been estimated on a contracted unmeasured slice.

### 2.2. Controlling the interior term by a fixed fraction of the measured smallness

Choose \(r_0\ge4\) sufficiently large compared to \(|\kappa|\), to be specified by an absolute absorption below, and increase it so \(16r_0\ge B+1\). Write
\[
             r_1=4r_0,\qquad r_2=4r_1,\qquad
                        M=\sup_{|X|\le r_2}|P(X)|.
\]
The following estimate has some \(\theta\in(0,1)\) independent of \(N,\lambda\):
\[
       |Q_n(r\omega)|\le C\sqrt{n+1}(r/r_1)^n
                               M^{1-\theta}K^\theta
                           \qquad(r\ge0,\ \omega\in S^2).         \tag{Q13}
\]
First \(\|P_n\|_{L^2(S^2)}\le \sqrt{4\pi}r_2^{-n}M\) by spherical orthogonality. On its degree-\(n\) space the angular operator has norm at most \(C(n+1)^d\) since all azimuthal indices have absolute value at most \(n\). Point evaluation costs at most \(C\sqrt{n+1}\), as in (W6). With \(|S_n(\kappa/r)|\le e^{\kappa^2/(2r^2)}\), their sum bounds \(|Z|\le C M\) on the entire shell \(r_1/2\le R\le2r_1\). By (Q11) it is bounded by \(C K\) on one fixed smaller real ball in that shell with \(a<-1\). Inversion takes that ball to a set containing a fixed real ball. Apply the same harmonic-lift propagation as in (Q8) in the inverted shell to \(U(Y)\), between the smaller ball and the whole sphere \(R=r_1\). This bounds \(|Z(r_1\omega)|\le C M^{1-\theta}K^\theta\), using also the trivial bound if \(K\ge M\). All inversion factors are bounded on this fixed shell. The estimate
\[
           |S_n(\kappa/r_1)-1|\le e^{\kappa^2/(2r_1^2)}-1
\]
is at most \(1/2\) for our large choice of \(r_0\). Projecting onto degree \(n\) on that sphere and again using the point-evaluation estimate proves (Q13). This step gains an actual positive power of the small measured norm. Treating the whole interior contribution as merely \(O(M)\) would not give the quantitative bound.

### 2.3. Exact Volterra inversion outside the fixed middle sphere

Put \(L_0=C_* M^{1-\theta}K^\theta\) with a constant large enough to include the factor in (Q13), and fix \(X=R\omega\) with \(a<-3,\ R\ge r_0\). Let
\(Y_*=\sup_{r_0\le r\le R}|Q(r\omega)|\).
For \(r_0\le r\le R,\ j\ge1,\ 0<t\le1\),
\[
 \begin{split}
          \sum_{n<j}|Q_n(r\omega)|&\le C L_0(r/r_0)^j,\\
          |Q_{\ge j}(tr\omega)|&\le (Y_*+C L_0)(tr/r_0)^j ,
 \end{split}                                                       \tag{Q14}
\]
where \(Q_{\ge j}=\sum_{n\ge j}Q_n\). This follows by summing the convergent factors \(\sqrt{n+1}\,4^{-n}\) in (Q13). For the second line, when \(tr<r_0\) use the tail directly. When \(tr\ge r_0\) subtract the lower terms from the full \(Q\) and use \(Y_*\). The constants in (Q14) are absolute after the indicated normalization of \(L_0\).

As in (H15), for \(n\ge j\) use the exact reciprocal product formula
\[
        \frac{1}{\prod_{\ell=0}^{j-1}(2n-1-2\ell)}
          =\frac{2^{-j}}{(j-1)!}\int_0^1
                             t^{n-j-1/2}(1-t)^{j-1}\,dt .
\]
In the sum at fixed \(j\), insert \(Q_{\ge j}(tr\omega)\) into this integral with multiplier \(t^{-j-1/2}(1-t)^{j-1}\). The right side of (Q14) leaves an integrable factor \(t^{-1/2}\). For \(n<j\) simply bound the absolute reciprocal product by one and apply the first line of (Q14). Multiplying by the remaining factor \((\kappa/r)^{2j}/(2^j j!)\) of (U1) and summing gives
\[
       |Z(r\omega)-Q(r\omega)|
           \le C (Y_*+L_0)
                           \big[\exp(\kappa^2/(2r r_0))-1\big].
\]
Choose \(r_0\) so that \(C[\exp(\kappa^2/(2r_0^2))-1]\le1/2\). This is consistent because this \(C\) is independent of \(r_0\), and (Q13) was normalized by \(C_*\) separately. Taking suprema, absorbing \(Y_*/2\), and using (Q12) gives
\[
                |Q(X)|\le C e^{C\Phi_\lambda(R)}(K+L_0)
                                                \quad (a<-3).    \tag{Q15}
\]
For \(R<r_0\) use (Q13) alone. The same bound holds on \(u<-3\) by definite exchange parity. In particular no estimate with a supercritical global growth exponent was used to pass through unmeasured radii.

### 2.4. A finite-height Poisson estimate through the missing wedge

We prove the static estimate needed for (Q15). For \(|X_0|\le r_2\) set \(h=r_2+5\) and
\[
          F(z)= Q(a_0+z,u_0-z,s_0)/(K+L_0),\qquad
                    z=x+i y .
\]
The zero test can be discarded so that the denominator is positive. Apply the real-ball argument (W6)–(W7) to (Q15). It gives uniformly
\[
           \log^+|F(x+i y)|\le C_h\Phi_\lambda(h+|y|)
                                    \quad (|x|=h+|y|).
\]
The degree of \(F\) is at most \(N\). On the real segment \([-h-2,-h-1]\) it is bounded by a fixed \(C_h\) using (Q15). For \(Y=\max(10h,(1+N)^2)\), Lagrange interpolation at \(N+1\) equally spaced points of that segment gives
\[
        \log^+|F(z)|\le C_h(1+N)\log(C_h Y)
                       \le C'_h \Phi_\lambda(Y)
                          \quad(|y|=Y,\ |x|\le h+Y).
\]
Indeed for \(N\ge1\) the denominator products at node \(k\) have modulus \(k!(N-k)!/N^N\), and each numerator factor is at most \(C_hY\). Sum the resulting bounds and use \(N^N/N!\le e^N\). The last inequality uses \(\Phi_\lambda\ge\Phi_2\).

On the upper and lower truncated half-domains use respectively \(w_0=h-i z,\ w_0=h+i z\). Then \(\Re w_0=h+|y|,\ |\Im w_0|<\Re w_0\). The square \(\xi=w_0^2\) lies in the right half-plane. Put \(L=100Y^2\) here, and take \(U(\xi)\) to be the Poisson integral there of the nonnegative data
\[
               f(\tau)=(1+\Phi_\lambda(\sqrt{|\tau|}))
                                          \mathbf 1_{|\tau|\le L} .
\]
Explicitly \(U(\xi)=\pi^{-1}\int f(\tau)
  \Re \xi\,[(\Re \xi)^2+(\Im \xi-\tau)^2]^{-1}\,d\tau\).
It is harmonic and takes the displayed continuous boundary values away from the cutoff endpoints, directly by the Poisson kernel. The slanted sides are sent to \(\Re\xi=0,\ |\Im\xi|=2(h+|y|)^2\), so \(C_h U\) majorizes the sloping-side bound. On \(|y|=Y\), \(Y^2\le|\xi|\le3Y^2\). The Poisson mass of the region \(Y^2/4\le|\tau|\le8Y^2\) is then bounded below by a positive constant. Indeed scale by \(Y^2\). On the resulting compact half-annulus the mass is positive in the open half-plane and continuous up to its imaginary boundary, where it equals one, as this boundary stays away from the four interval endpoints. It follows that \(C_h U\) also majorizes the remote horizontal cut bound, with a constant uniform in \(N,\lambda\).

Write \(M_0=\sup_{|x|\le h}\log^+|F(x)|\). On the base \(2h\Re(1/w_0)\ge1\). The maximum principle in either half-domain therefore gives
\[
              \log^+ |F(z)|\le C_h U(w_0^2)+2hM_0\Re(1/w_0).
\]
At \(|y|=3h\) the second term is at most \(M_0/2\), while
\[
             U(w_0^2)\le C_h(1+\mathcal T_\lambda(N)).
\]
For this last estimate \(|w_0^2|\le32h^2\); on bounded \(\tau\) use the bounded data and unit mass, and on \(|\tau|\ge 100h^2\) use the upper bound \(C_h/\tau^2\) on the kernel. The remaining integral is at most
\(C_h(1+\int_e^{100Y^2} d\tau/(\tau\log^\lambda\tau))\).
Replacing the upper limit by \(N\) for large \(N\) changes it by a bounded amount uniformly for \(\lambda\ge1\), since \(Y\) grows polynomially in \(N\). The values up to the fixed threshold are absorbed in \(C_h\). Now apply the maximum principle on the central truncated domain \(|y|\le3h\) across the base, with the same slanted-side estimate. We obtain \(M_0\le M_0/2+C_h(1+\mathcal T_\lambda(N))\).

This bounds \(\sup_{|X|\le r_2}|Q(X)|\) by \(C e^{C\mathcal T_\lambda(N)}(K+L_0)\). The inverse multiplier of \(D\) on the allowed full-circle modes is absolutely summable, as in (W10). Thus
\[
               M\le C e^{C\mathcal T_\lambda(N)}
                               (K+M^{1-\theta}K^\theta).
\]
If \(M>K\), division by \(M^{1-\theta}K^\theta\) bounds \((M/K)^\theta\) by \(2C e^{C\mathcal T_\lambda(N)}\). Otherwise the estimate is already immediate. This proves (Q9) and (Q10). For \(1<\lambda\le2\), \(\mathcal T_\lambda(N)\uparrow1/(\lambda-1)\), proving the analogous matching upper bound to (Q3) for unrestricted finite tests.

## 3. Analytic data beyond finite rows and quantitative scope

Let \(U_0\) be any fixed real analytic germ at zero in the actual \(Z\)-coordinates, solving \((\Delta+\kappa^2)U_0=0\) near zero. Define, on finite tests,
\[
         \Lambda_{U_0}(P)=\sum_n
                \frac{P_n(\partial_Z)U_0(0)}{(2n-1)!!}.          \tag{Q16}
\]
The upper bound (Q9) gives the right side of (Q10) for this functional as well, independent of truncation, with constants depending on the germ. Indeed each derivative of total order \(n\) at zero is bounded by \(C^{n+1} n!\), by fixed-disk analyticity. The sum of absolute monomial coefficients of \(P_n\) is at most \((3e)^n\sup_{S^2}|P_n|\), by polarization of its symmetric \(n\)-linear form and the multinomial formula. The elementary inequality \(n!\le(2n-1)!!\) and spherical orthogonality on a sufficiently large **fixed** ball of radius \(B>6eC\) now give a summable majorant by (Q9), since \(\sup_{S^2}|P_n|\le C'\sqrt{n+1}\,B^{-n}\sup_{|X|\le B}|P|\).

For a lower bound put \(U_0^-=(U_0-U_0\circ S)/2\) and \(F_0=D U_0^-\). Instead of the finite comparison wave in §1, use \(U_0^-\) when deriving the formal zero terms, by (U6), the angular adjoint identity and (Q16). The bounds (Q6)–(Q7) depend only on this fixed analytic germ: choose \(b\) so large that all points in (Q5) are inside a smaller complex ball of convergence, and then take \(T_0\) large enough for geometric estimates on its Taylor remainder. One thus obtains smallness of \(D V_N-F_0\) on a fixed real ball in the missing wedge. This conclusion alone asserts no continuation of a physical solution through other walls.

Here are two sufficient conditions giving the lower bound (Q2) for (Q16). In each case require a single-valued analytic continuation of \(F_0\) along a connected open subset of \(\mathcal O\) from that real ball to the indicated entire compact shell.

1. On a shell \(2\le |Z|\le3\), some fixed spherical harmonic projection of \(F_0\) has radial data outside the subspace with incoming coefficient \((-1)^l\) times outgoing coefficient at degree \(l\), as defined by the radial ODE in §1. This includes a nonzero purely outgoing projected mode, or any nonzero projection of an entire regular comparison solution. The condition is checked after any cancellations under the antisymmetric projection and angular differentiation. For a solution regular throughout the ball, the degree-\(l\) radial projection is proportional to the regular spherical mode: this follows from the radial Taylor recursion at zero and uniqueness of the radial ODE. Its nonzero antipodal far relation is the minus one in (U12), by using a single degree in that sphere integral.
2. A closed ball about a point \(Z_0\) lies inside \(\mathcal O\), and on a concentric smaller annular shell some spherical harmonic projection of \(F_0\) about \(Z_0\) does not extend by a regular radial solution to zero radius. This includes an isolated nonremovable pole accessible on its whole surrounding shell. Indeed if every coefficient extended regularly, take a sufficiently small surrounding sphere on which the interior Dirichlet problem is uniquely solvable. For clarity, each regular degree-\(l\) radial factor is \(r^l\) times a power series starting at one with recurrence multiplier \(-\kappa^2/[2j(2l+2j+1)]\) at step \(j\). On a small fixed ball its normalized series differs from one by less than \(1/2\) uniformly in \(l\), by the exponential majorant. Extending the sphere coefficients by the ratios of these radial factors gives a normally convergent series on each smaller ball, by the geometric factor and the polynomial spherical evaluation bound. It solves the equation distributionally, hence analytically, and agrees with the original solution on the punctured overlap by equality of coefficients. This would remove the singularity.

In case 1 use the same fixed-shell discrepancy as after (Q8). In case 2 every \(D V_N\) is analytic in that ball, since its sources are excluded there. The regular radial solutions on the chosen shell form a closed one-dimensional subspace, giving a fixed positive discrepancy by the stated condition. The propagation by fixed compact chains to the whole shell in each case proves (Q2) exactly as before. In particular the second case handles the exact point tests of **sp7-exact-sharp.md** §8 with accessible source poles. These tests need no assumption that the analytic target consists of a single angular mode or finitely many modes.

These statements distinguish two different possibilities for full analytic data. An accessible incompatible component entails logarithmic growth of the dual cost. In contrast, a germ represented by (U5) with a fixed square-integrable density in the measured norm already has a bounded functional by (U6) and Cauchy–Schwarz. The latter statement uses the unprojected norm for a general density, and for a projected norm requires a representing density in its corresponding dual space. No lower bound is inferred just from an arbitrary analytic germ being nonzero.

At \(\lambda=1\), (Q10) determines the **order** \(\log\log N\) of the logarithm of the cost, not an asymptotically exact numerical prefactor. It is an estimate for the stated fixed test and dual spaces. It does not preclude a candidate material with an unrelated source representation, a different test space or a nonlinear adjustment that changes the analytic target.
