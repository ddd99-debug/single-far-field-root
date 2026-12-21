# True exterior calibration with an analytic open exposed face

## S1. Statement and scope

Use the positive-arm geometry of O, P and C. The fixed five-jet is (E7). The symbol $J$ denotes $(x,y,z)\mapsto(x,-y,z)$. We use Theorem E, the trace formulas (T3), (T6), (T7), the physical construction O, the singular test of P3, the transport solve and correction chart of C2–C5, and, for the nonsymmetric variant, the corresponding transport equations and modification in the chapter on calibration without $J$. This chapter supplies changes to the shape spaces and annular estimates used there.

**Theorem S.** There exist finite one-seam examples as in the material assertion of C1, also in its version without $J$, with an additional property. One can arrange simultaneously that

* the **entire open exposed face** is real analytic with no rotational open patch,
* at the edge its graph $H(u,\theta)$ extends holomorphically to
$$
 0<|u|<r_0,\qquad |\arg u|<\pi/2+\epsilon,\qquad
 |\Im\theta|<c\sqrt{|u|}                                      \tag{S1}
$$
for some $\epsilon,c>0$, with $|H|\le C |u|^2$,
* the actual pure-wave field of that exterior is free of logarithms at **every** order on the whole circle,
* the legal completed pair retains the connected difference chamber, the genuine full Dirichlet doublet at one, the strict leading pressure tests of O and the invertible matrix of pressure projections in (O.11).

In the $J$-symmetric calibration the outer envelope can be $J$-symmetric while the buried retuning can break $J$. In the other construction the outer envelope itself can be chosen non-$J$. All the preceding properties except the third can instead be achieved with any prescribed first logarithmic degree $10,14,\ldots$.

In particular the actual all-order construction can respect the holomorphic disk test (NC1) for the positive wall from MT, normal-continuation. Indeed $\Re u>D|u|^2$ lies in (S1) at real $\theta$ when $D$ is large. The result removes the elementary obstruction of nonanalytic splices inside the open exposed face. We do not assert joint analyticity **at** $u=0$, satisfaction of the whole pressure equation, or vanishing Robin loss. The real analytic edge theorem in the companion continuation chapter requires a stronger hypothesis at zero.

The motions here are global on the positive face. Their tails away from the edge are controlled in fixed complex neighborhoods. In particular on a preselected small analytic cap of the initial positive wall, one can require the change to be arbitrarily small in a fixed complex neighborhood of a smaller cap as specified in S2 and S3. This applies also if only the exterior calibration under the strict pressure assumptions is sought, without the spectral setup of O.

## S2. Analytic reference wall and global deformation chart

Start with the positive open arm of the examples in O or its non-$J$ variant. Work with the full $A$-wall, whose two arms lie in $x>0$ and $x<0$ and meet $x=0$ just on the circle. The sixth coefficient can be a nonconstant trigonometric polynomial as after the $\cos\theta$ adjustment to the central rotational collar in O6. One can always arrange this by arbitrarily small preliminary smooth changes in any required finite norm and with the required parity, since the pressure inequalities and the spectral correction neighborhood are open. To break $J$ one can impose a strict asymmetry on a patch, also an open condition. The exposed positive arm is connected, as for the one-seam examples of O. Indeed deleting one separating circle from a connected closed surface gives two connected sides.

We first approximate by a real analytic reference surface $\mathcal S$ having the same edge jets through degree six. In a tube at the circle write $\rho=R(x,\theta)$. The coefficients in $x$ of $R^2$ through order five are constant and its coefficient of order six is a trigonometric polynomial. This follows by the invertible change from $u$ to $x=(u-H)/\sqrt2$ and $\rho=b+(u+H)/\sqrt2$. Write $Y=(y,z)$ and $n(\theta)=(\sin\theta,\cos\theta)$. Let $P_5^*(x)$ be the polynomial through degree five of $R^2$ and take a real polynomial $P_6^*(Y)$ whose values at $Y=b n(\theta)$ give the sixth coefficient. Near the wall consider
$$
 F_0=\rho^2-P_5^*(x)-x^6P_6^*(Y),\qquad F=F_0-x^7 B(X).
$$
One can choose $F$ to be a smooth defining function with correct sign, increasing toward the fluid. Indeed near the circle put
$$
 B(X)=\big(R^2-P_5^*(x)-x^6 P_6^*(R n(\theta))\big)/x^7 .
$$
The quotient is smooth and $\partial_\rho F>0$ there. Away from the circle extend $F$ smoothly as a defining function using a partition of unity with consistently oriented defining functions. The corresponding quotient $B$ is smooth since the rest of the wall stays off $x=0$ outside a smaller collar. Use a compactly supported smooth extension of $B$ from a smaller tubular neighborhood. In the $J$-even case perform this construction on the positive wall and a short negative collar with an even extension of its germ if needed. One may first use a smooth $J$-symmetric full reference wall before the independently chosen buried adjustments of O8. Alternatively retain the positive data and reflect-average the defining function where only the reference for the negative collar is needed. A fixed buried shape may be joined back by ordinary smooth interpolation at small displacement inside a negative collar. No symmetry of the final buried wall is needed here.

Approximate $B$ by normalized real Gaussian convolution
$$
 B_\eta(X)=(\pi\eta^2)^{-3/2}
       \int_{\mathbb R^3}\exp\big(-\textstyle\sum_i(X_i-Y_i')^2/\eta^2\big)
                       B(Y')\,dY' .
$$
This is entire and converges in every fixed finite real norm. The zeros of $F_0-x^7 B_\eta$ in a smaller tube give the desired reference surface by the implicit function theorem in normal coordinates. Only this embedded nearby copy is used. The terms through order six on it are unchanged. For an open reference arm this procedure is applied on a slightly larger surface with negative collar, and the normal comparison with the original wall gives the smooth joining just described. The seams coincide, since the defining equations on the plane near the circle are identical. Geometry, the strict pressure tests and any open spectral correction conditions persist by taking a sufficiently close approximation in a fixed finite norm, using E for the pressure tests. Subsequent global analytic motions will be made on this fixed reference arm.

A preselected cap where the initial wall admits a defining function analytic in a neighborhood disjoint from $x=0$ may be retained to high accuracy in a fixed smaller complex neighborhood. Take $F$ equal to that defining function there. Then $B$ is analytic there too. For complex $X$ close to a smaller compact cap, localize the real Gaussian integral to a box centered at $\Re X$ within that analytic neighborhood. Shift the box to imaginary part $\Im X$, one coordinate at a time. Each connecting side integral is exponentially small since the squared real side distance exceeds $|\Im X|^2$ by a fixed margin. The omitted real tail has the same bound. On the shifted box the kernel is the real Gaussian and the integral converges uniformly to $B(X)$ by continuity. A finite cover and the complex implicit function theorem give convergence of the cap graphs in fixed smaller complex charts. For a cap away from the axis of a translated spherical or slightly ellipsoidal end with center $(R_*,0,0)$, $R_*$ large, these neighborhoods may be chosen of fixed small size independently of $R_*$. Use the ordinary quadratic defining function on the cap in translated coordinates. The size of $\eta$ for a desired tolerance can depend on the whole fixed example.

### Coordinates on the reference arm

For each point with $x>0$ put
$$
 E_x=\exp(-1/\sqrt x),\qquad
 \rho_*=(y^2+z^2+E_x^2)^{1/2},\qquad
 v_*=(\rho_*-b+x)/\sqrt2,\qquad
 U_*=\tfrac12\big(v_*+\sqrt{v_*^2+E_x^2}\big).                \tag{S2}
$$
All roots are positive on real points. In particular $U_*>0$ even where the original meridian coordinate is negative, and the formulas are analytic at $Y=0$. Displace the reference point by the real scalar $P$ times the fixed vector
$$
                  \frac1{\sqrt2}(-1,Y/\rho_*).
$$
In the seam chart of $\mathcal S$, with parameter $u$ and graph $H_0(u,\theta)$, the new coordinates are exactly
$$
 u_{\rm new}=u+\ell(u,\theta)P,\qquad
 a_{\rm new}=H_0(u,\theta)+(1+\ell(u,\theta))P,\qquad
 \ell=\tfrac12(\rho/\rho_*-1).                               \tag{S3}
$$
The azimuth is unchanged in the collar. These formulas add all controls in the *same reference chart*. They do not successively reparametrize the wall.

There are fixed complex sectors as in (S1) with slightly larger margins on which $U_*=u+\text{flat}$, $\ell=\text{flat}$. More precisely both errors are bounded by $C\exp(-c_0/\sqrt{|u|})$, also after any fixed finite mixed derivatives upon decreasing $c_0$. Indeed $x=(u-H_0)/\sqrt2$ and $\rho=b+(u+H_0)/\sqrt2$ are analytic and $H_0=O(u^3)$ here. Use the branches close to the positive real values, expanding each square root around its nonzero leading term after factoring $u$ in the last one. Polynomial losses in $1/|u|$ are absorbed by the exponential bound. These estimates also hold on a fixed initial strip in $\theta$ for just the reference functions. Thus the **whole jet** of the actual wall as a graph in its physical coordinate is exactly that of $H_0+P$. The difference in graph parameters has zero jet. On the negative side of the seam use ordinary smooth extensions with these jets.

### Dependence of the physical coefficients

For the exterior pullback set $J_1=\ell P$, $J_2=H_0+(1+\ell)P$ in the collar and use
$$
               u=U+J_1(U,\theta)+J_2(A,\theta),\qquad
               a=A+J_1(A,\theta)+J_2(U,\theta) .              \tag{S4}
$$
This is the exact chart for the displaced faces, with identity derivative at the corner. On the rest of the fixed arm use smooth extensions of the vector displacements to a neighborhood and cutoffs in fixed coordinates. They can be joined to (S4) by a partition of unity on the domain since the specified boundary displacements agree on overlaps. The pullback is an analytic function of the reference displacement in the small Lipschitz neighborhood needed to invert the exterior equation. Specifically one can use fixed tubular extensions away from the seam, with undisturbed enclosing sphere, and the matrices and Jacobians in the weak equation depend analytically on the first derivatives. The unperturbed truncated exterior operator is invertible by the outgoing argument of O2. Small enough changes preserve this by its Neumann series.

The estimates for the physical $c_j$, $j\le m$, for $m\ge6$, in the proof of E hold with input $C_u^m C_\theta^{s+2m+6}$ in the collar and the additional ordinary $C^1$ bound on the rest of the arm, for output in $C^s$ on the circle. To check the slight chart change, $J_1$ has zero jets, and (S4) is identity plus $O(R^2)$ with all the derivative bounds used in (E9)–(E11). In the trace lift in the expansion proof one evaluates on $(u,a)=(U+J_1(U),J_2(U))$. Only jets through $m-1$ can contribute in orders through $m$ since the field begins in degree two. The unchanged Taylor calculation therefore applies, with the same order of the remainder and its first two scaled derivatives, also on complex parameter balls. The analytic extraction argument of E is unchanged. This avoids differentiating an inverse reparametrization of a varying merely smooth graph in a fixed finite norm.

## S3. Analytic extensions of a single prescribed jet

For positive real $s$ put
$$
        \zeta_*(s)=\exp\big(-\sqrt s\,\exp(-1/\sqrt s)\big).
$$
It continues to $|\arg s|<\pi/2+3\epsilon$ for a small fixed $\epsilon>0$ with principal roots. On closed smaller sectors
$$
 |\zeta_*(s)|\le C e^{-c_1\sqrt{|s|}},\qquad
 |\zeta_*(s)-1|\le C e^{-c_1/\sqrt{|s|}}\quad (|s|\le1).
$$
Indeed $\Re\sqrt s$ and $\Re(1/\sqrt s)$ have uniform positive lower bounds relative to their moduli there, and at infinity $\sqrt s\exp(-1/\sqrt s)=\sqrt s-1+O(|s|^{-1/2})$. The bounds persist under fixed scaled derivatives on still smaller sectors.

For an integer frequency $l$ set
$$
 T_l(X)=\big((z+i\,\operatorname{sgn}(l)y)/\rho_*\big)^{|l|},
 \quad T_0=1,\qquad
 \eta_l=\tau/(1+|l|)^B,\quad B\ge4 .
$$
Use an integer $B$ at least as large as needed in each step of C4. For a real function $v=\sum_l v_l e^{il\theta}$ define the positive-arm scalar field
$$
 \mathcal U_r^\tau v
     = U_*^r\sum_{l\in\mathbb Z}v_l T_l(X)
                            \zeta_*(U_*/\eta_l) .             \tag{S5}
$$
Take the cosine subclass when $J$-symmetry is imposed. At any fixed frequency this has exactly the seam Taylor term $u^r e^{il\theta}$, all remaining terms flat, by (S2)–(S3). On the negative collar use the ordinary smooth compact extension (C.9) with the same frequency scales and jets. There is no change to the smooth joining at the seam in the physical graph by (S3).

Here are the estimates, including the ones needed at finite angular regularity. On a sector as in (S1) the absolute value of one positive summand without $v_l$ is bounded by
$$
           C_r |u|^r \exp(-c_2\sqrt{|u|/\eta_l}) .            \tag{S6}
$$
In fact $T_l=e^{il\theta}(\rho/\rho_*)^{|l|}$ in this chart. The possible growth is at most
$\exp(|l|(c\sqrt{|u|}+C\exp(-c_0/\sqrt{|u|})))$,
absorbed by the damping factor upon decreasing the fixed sector radius and $c$. This can be done uniformly for $B\ge4$ and $0<\tau\le1$. For fixed $r$ we absorb $|U_*/u|^r$ into $C_r$. On any compact part of the open positive arm away from the seam, there are fixed complex charts with $U_*$ bounded away from zero in a small sector about the positive axis and $|T_l|\le C_0^{|l|}$. The damping there is at least $\exp(-c_3(1+|l|)^{B/2}/\sqrt\tau)$ up to the constants in the estimate. It controls this growth, also on the preselected translated cap in S2. There the fixed neighborhoods can be taken in translated coordinates since $x$ is large, $\rho$ bounded away from zero and $U_*$ large positive on the real cap. These estimates imply holomorphy and convergence on fixed smaller complex neighborhoods for each summand series. Supremum norms away from the seam tend to zero faster than any power of $\tau$ for amplitude bounded in $C^0$, with the integer $r$ and the geometry fixed.

On the real collar the $(i,q)$ mixed derivative of the summand without $v_l$ is bounded by
$$
                     C_{i,q,r}(1+|l|)^q\,\eta_l^{\,r-i}.       \tag{S7}
$$
For $u\ge\eta_l$ use Cauchy estimates with circle sizes $c'u$ in $u$ and $c'/(1+|l|)$ in $\theta$. On the latter disks, even where wider than (S1), the reference flat estimates remain valid by the fixed reference strip, and the pure Fourier factor is bounded. The damping controls the other factors as above. For $u<\eta_l$ first subtract $u^r e^{il\theta}$. The remainder on these disks is bounded by
$C_r u^r\exp(-c_4\sqrt{\eta_l/u})$.
Indeed the errors from $U_*/u$ and the power of $\rho/\rho_*$ are exponentially flat in $1/\sqrt u$ even after a polynomial factor of $1+|l|$, since here $1+|l|\le u^{-1/B}$. The remaining error uses $\zeta_*-1$. Cauchy estimates yield (S7), with the subtracted polynomial satisfying the same bound directly. Thus smooth inputs give smooth real graphs up to the seam by termwise differentiation. In the norms of C4 this proves exactly
$$
 \|\mathcal U_r^\tau v\|_{C_u^k C_\theta^{s+L}}
  \le C\tau^{r-k}\|v\|_{C^s},\qquad
         k<r,\quad B(r-k)>L+1,                               \tag{S8}
$$
with the extra $C^1$ away from the collar included for $k\ge1$. Conversely, for a previously fixed $\tau,B$ there is a finite loss independent of $s$ for every fixed $k,L$, namely input $C^{s+L+B\max(k-r,0)+2}$ suffices. These are the two extension bounds used in C4. For the complex seam norm, (S6) gives
$$
         \sup_{(S1)} |u|^{-2}|\mathcal U_r^\tau v|
                   \le C_r\tau^{r-2}\|v\|_{C^2}\qquad (r>2).
                                                                    \tag{S9}
$$
On previously fixed extensions this is continuous in $C^2$. The estimates are on the positive reference chart, before taking its physical graph parameter.

## S4. A rapidly decaying pulse in place of the compact annulus

Let $m=6,10,\ldots$. Use a real profile on $s>0$
$$
             \chi(s)=(a_0+a_2s^2)e^{-\sqrt s-1/\sqrt s}
$$
with the two moments of (P.1), integrated on $(0,\infty)$. They determine $a_0,a_2$ because the moment matrix is the positive definite Gram matrix of $1,s^2$ for the weight $s^{-m}e^{-\sqrt s-1/\sqrt s}$. The profile is holomorphic in the same sectors as $\zeta_*$ with rapid decay at both ends, including after fixed scaled differentiations.

For a real trigonometric polynomial $D(\theta)=\sum d_l e^{il\theta}$ take the positive reference scalar
$$
            P_\delta=\delta^{m-3}\chi(U_*/\delta)
                                           \sum_l d_l T_l .    \tag{S10}
$$
Use zero on the negative side. The pulse is flat at the seam. Its $C_u^k C_\theta^j$ norm is $O_j(\delta^{m-3-k})$ for fixed $k,j$. On (S1) the supremum of $|u|^{-2}|P_\delta|$ is $O(\delta^{m-5})$, and its complex bounds on the compact remainder decay faster than any power of $\delta$. Finitely many such columns with parameters on a bounded set are allowed.

**Pulse assertion.** With (S10) in the reference chart, the conclusion of Lemma P including (P.3) and (P.4) is unchanged. In (P.11) use the present $\chi$ on the half-line. This also holds for the varying baselines required for C4 and its nonsymmetric version.

We give the estimates for transferring P. For the current baseline use physical meridian variables and its flattened coordinates $(U,A)$ as in E. On its positive arm, the displacement per pulse amplitude has $u$ component flat and $a$ component equal to
$\delta^{m-3}\chi(u/\delta)D(\theta)$
up to a flat remainder. More precisely for every fixed integer $N$, on dyadic shells of radius $r$ near zero the error in either component, including the entire $u$ component, is at most
$$
 C_N\delta^{m-3} r^N
                     \min\{(r/\delta)^N,(\delta/r)^N\}          \tag{S11}
$$
in any required finite number of scaled meridian and unscaled angular derivatives. Indeed $U_*$, the original $u$ on the reference and the current physical $u$ differ by flat terms from (S2)–(S3), and $T_l-e^{il\theta}$ is flat for each of the finitely many modes. All arguments compared are positive and comparable. Use the mean-value formula in their logarithms together with rapid decay of the profile and its scaled derivatives. This proof uses only finitely many baseline bounds and persists under the indicated two parameter derivatives when the earlier chart varies. For the whole displacement rather than its error the bound is (S11) without the factor $r^N$.

In the flattened collar extend the positive-face displacement by multiplication by $\beta(A/U)$, where $\beta$ is smooth, one near zero and supported in $[0,1/2)$, using the face values at $u=U$. Add the reflected term. Outside a smaller collar join to a fixed smooth extension of the rapidly small displacements. This is the exact linear displacement of the faces at the baseline, including its tangential component. It is smooth and flat at the seam. Write
$$
     M_N(s)=\min(s^N,s^{-N}).
$$
The displacement $V$ is bounded on the shells by $C_N\delta^{m-3} M_N(r/\delta)$ and its first derivatives by $C_N\delta^{m-4}M_N(r/\delta)$, with all the fixed scaled derivative versions by increasing the initial $N$ as needed. All subsequent estimates can use any fixed $N$ in this decay factor. In particular each finite upper bound is uniform as $\delta\to0$ on the specified families.

### Energy and coefficient bounds

Use a complex amplitude $z_0$ in $|z_0|\le\epsilon_0\delta^{4-m}$ in the exterior pullback, as in P2. The principal changes remain small for the fixed outgoing inverse at small $\epsilon_0$. On a shell $r$ the changed form minus the baseline has coefficients, including their angular derivatives, bounded by $C_N M_N(r/\delta)$ in the collar, and the baseline field has $H^1$ size $O(r^2)$ there with the required angular derivatives by E. The sum of $r^2 M_N(r/\delta)$ over dyadic shells is $O(\delta^2)$ for $N>2$. Outside the collar the change is rapidly small. Thus the pulled-back field difference has global energy norm $O(\delta^2)$, also with fixed angular derivatives on a smaller collar by (E10) as in P2. The shell estimates are valid for every dyadic radius in this collar. In particular the difference is $O(\delta^2)$ on each such shell in fixed scaled $C^k$ norms. Indeed its zero-trace transverse $L^2$ bound on a scaled shell follows from the energy by angular-section Poincaré. The source in the scaled equation has size $O(r^2 M_N(r/\delta))$ in every needed scaled norm. The uniformly elliptic transverse estimates (E11) and their higher versions apply since all scaled coefficient derivatives are bounded and angular derivatives were estimated in energy. By Cauchy estimates, the material coefficient of order $j\ge1$ has energy and scaled shell bounds
$$
                       C(C'\delta^{m-4})^j\delta^2 .            \tag{S12}
$$
For the first two Eulerian coefficients these bounds persist by the explicit pullback correction of P2. For instance $V\cdot\nabla W$ is controlled on shell $r$ by $C_N\delta^{m-3}r M_N(r/\delta)$ in scaled norms, and the similar terms $V\cdot\nabla Y_1$ and $\nabla^2 W[V,V]$ have size bounded by $C\delta^{2m-6}$ with rapid decay in $r/\delta$ or its reciprocal. The scaled bounds sum for energy since the correction terms have that rapid decay.

There is one change to the proof of (P.7). The motion need not vanish anywhere on $0<r<c\delta$. Instead consider the **entire analytic pullback family** at transverse scale $\delta$ there. The scaled flattening differs from the scaled baseline flattening by $z_0 V/\delta$ with all scaled derivatives uniformly bounded, and this additional term is flat at zero. These statements follow from (S11) for the error and its bound without $r^N$ for the whole term. The scaled transverse Jacobian stays uniformly close to the identity for $\epsilon_0$ small. The tangential energies on the amplitude disk in this inner tube are $O(\delta^2)$ for the full pulled-back field, by the preceding bound and the same bound for the baseline. The proof of E applies in this scaled chart to the full family. In detail the scaled operator of (E1) has lower operator $\delta^2 L(\delta T)$ in physical scaled coordinates. The energy input with angular derivatives has already been obtained, and (E11) onward uses only transverse ellipticity and upper coefficient bounds. The extra smooth flattening term changes no physical wall or coordinate jet, and its uniform scaled bounds control all the remainders in (E14). The two face traces of the pulled-back total are exactly zero. Hence the extracted scaled coefficients are analytic on the disk with bounds $C\delta^2$. This argument also applies to the complex pullbacks since they have the same elliptic estimates after taking real parts.

Undo the radial scaling and $\log r=\log\delta+\log(r/\delta)$ and take the Cauchy coefficient at order $j$. For each free degree $l\le m$ we get the bound
$$
         C\delta^{2-l}(C'\delta^{m-4})^j (1+|\log\delta|)^{N_0}
                                                               \tag{S13}
$$
in each required finite angular norm. This gives all the small lower terms and all the Taylor tail estimates in P2. For the first two Eulerian coefficients, flatness of the displacement at the seam means that their edge series equal the differentiated physical ones for each fixed $\delta$. To see this, in the material expansion differentiate using the analytic parameter estimates of E. Every coordinate correction contains a factor of $V$ or its derivatives and is flat to arbitrary finite order by the bounds on the field derivatives on small annuli. There is therefore no extra term at any fixed order. At $l=m$ the terms of order at least two for $m>6$ are $O(\delta^{m-6}(1+|\log\delta|)^{N_0})$ on bounded parameter sets. The terms of order at least three for every $m$ are $O(\delta^{2m-10}(1+|\log\delta|)^{N_0})$ there.

### Linear and quadratic terms

The Green identity of P3 uses the Eulerian solutions, which still solve the baseline equation in the open collar. Their traces are obtained by differentiating the zero value at the displaced points of the fixed reference wall, namely
$$
 Y_1=-V\cdot\nabla W,\qquad
 Y_2=-V\cdot\nabla Y_1-\tfrac12\nabla^2 W[V,V].
$$
All gradients in this display are in the meridian variables. By (S11) these have the leading expressions of (P.6) with $F_\delta=\delta^{m-3}\chi(u/\delta)D(\theta)$, up to terms negligible to every algebraic order of $\delta$ after integration against the finite singular test. In fact each error factor from (S11) affords an arbitrary power of $u$ times rapid decay in $u/\delta$ and its reciprocal. Differentiated fields have at worst fixed inverse powers of $u$ in any of the needed norms by (S12) and E. This proves the assertion by the change of variables $u=\delta s$. The singular test construction and the inner-cylinder constant term of P3 use just the unchanged edge jets and the expansions above. Lower and bulk errors tend to zero by (S12)–(S13). Hence (P.9) holds. Substituting (P.10) and using the two exact half-line moments gives the same linear term as in (P.3), since truncation at the outer collar radius costs $O(\delta^N)$ for every fixed $N$. The wall expansion errors are $O(\delta(1+|\log\delta|)^{N_1})$ by integrability against $|\chi(s)|$ with arbitrary fixed powers and log powers of $s$. Angular derivatives are handled by the same integrations by parts in the test as in P3.

At $m=6$ the scaled first coefficient $\delta^{-4}Y_1$ converges on every compact annular range to $c(\theta)D(\theta)\mathcal U(s,v)$ exactly as in P4. The uniform estimates needed there are (S12). The limiting real harmonic profile has finite energy and trace $-2s\chi(s)$ on one face and its reflection on the other. It exists and is unique by the strip argument of P4, since the trace and its logarithmic derivative decay rapidly at both ends, so the constant-in-angle lift has finite strip $H^1$ norm. For passage under the singular integral, (S12) gives
$$
            |(Y_1)_a|\le C\delta^4/u
$$
on the wall in the whole smaller collar, also in any fixed number of angular derivatives. The resulting term after $u=\delta s$ is dominated by $C s^{-8}|\chi(s)|$, integrable at both ends. The $W_{aa}$ term is $O(\delta^2)$ in that integral by (P.10). Thus the same real $\kappa$ formula (P.11) holds with this profile and the new $\chi$. In particular the quadratic term is a real multiple of $cD^2$ and has zero imaginary projection against $\bar c$.

The varying-baseline argument uses separate baseline and pulse parameters. For finite lists of previously fixed controls converging in the required smooth norms with two parameter derivatives, the shell estimates (S11)–(S13) hold also with those derivatives. In fact (S3) is linear in the controls and the inverse change to the baseline meridian parameter is uniformly smooth with the finitely many additional derivatives needed in (S11). Differentiation of the inverse change introduces only flat factors at the seam because the parameter change in $u$ is flat. Thus the differentiated form differences still have the shell weight. Differentiating the inverse equation as in P4 preserves the $O(\delta^2)$ energy bounds, and the parameter-differentiated chart estimates of E yield the same bounds after extraction. One may also use bounded complex variations of the scaled chart coefficients for the local estimates after taking these finite real derivatives. The Green formulas are used on real baselines, where the lower, bulk and rapidly small terms just estimated retain their bounds. Compactness on each scaled annulus with two parameter derivatives gives convergence with one derivative by uniqueness of the limit profile. The integrable bound $C s^{-8}|\chi(s)|$ persists for those derivatives. This proves (P.3)–(P.4) for (S10), including one derivative in the actual parameter. A fixed finite vector of amplitudes obeys the same proof on a complex polydisk after decreasing $\epsilon_0$, with quadratic term at $m=6$ obtained by using the combined trigonometric polynomial.

## S5. Using the finite charts and taking the limit

We verify that the correction argument C2–C5 and its nonsymmetric variant apply without inserting any nonanalytic patch on the open positive face.

1. At the start of step $m$ the actual graph is described in one fixed reference chart by previously chosen coefficients, annular amplitudes and possibly a fixed initial analytic adjustment. The physical unknowns still represent $\Delta h_{m+1}=f$ and $\Delta h_{m+3}=g$ in the formal trace equation (C.5). Each new extension (S5) produces exactly its named jet and each pulse (S10) changes none. Older extensions retain their own labels, even after changing amplitudes, by the flatness in (S3). The reference coefficients of $H_0$ must be included at each degree.
2. The missing scalar functional in C3, or the finite vector in the nonsymmetric calibration, can use trigonometric polynomials $D_j$ of the required parity. The limiting nonzero scalar or invertible matrix constructed there depends continuously on the $D_j$ in a fixed finite $C^k$ norm, by the finite-part formulas and their derivative orders at that step. Approximate the finite list of smooth functions by trigonometric polynomials in this norm. Full rank persists. The pulse assertion now gives exactly the same limiting affine residual with these polynomials. At step $m>6$ the pulse is $O(\delta)$ in $C_u^{m-4} C_\theta^s$ for every fixed $s$, also in the additional norm away from the collar. The previously fixed correction chart therefore tends to zero on this input with the two parameter derivatives in every required finite norm. This supplies the varying baseline in S4. Consequently at zero extension scale the same small finite $\delta$ argument gives a true finite pulse with a simple residual root. The projection uses the two real phases of the newly computed pressure throughout.
3. Use the mixed norms and controls of C4, adding an ordinary $C^1$ bound on the compact remainder of the positive face at all steps. Norms can be taken as sums on a closed collar and overlapping compact remainder. The shape variable for the correction chart is an additive displacement on the reference arm. As in C4, an extra input with zero jets through $m$ is assigned no higher direct labels in the auxiliary Banach equations. The outgoing field is always computed with the whole displaced surface. For the actual smooth recorrection inputs these higher jets through $m+3$ also vanish. This holds because the next step uses extensions at higher degrees and flat pulses. The lower controlled labels are entered explicitly. The dependence estimate following (S4) gives the input to the regularity estimate (C.13). In particular for $n=m+4$ the free amplitudes can still be estimated in $C^{s+4+2n}$ by using $s+4+2n+2m+6$ angular derivatives of the graph and $m$ radial derivatives in the collar. Each previously fixed extension has only fixed further loss by (S7), independent of $s$. Use the additional angular derivatives in the nonsymmetric variant there as well.
4. At the new step choose $B>\max(3,L_m+2)$ in (S5), where $L_m$ is the fixed loss in (C.13) including the old charts. Then (S8) makes the two physical extension operators small from the new function spaces to the input graph norm as $\tau\downarrow0$. For the direct labels they still act as identities. Hence the implicit system at zero extension scale has the same invertible finite block and identity function blocks as in C4. Treating the small operators as parameters gives a solution for finite $\tau$ by the base implicit function theorem. The higher-order bootstrap of C4 applies with the same estimate (C.13), since it only uses the one-derivative gain of the solved right sides, the same composition estimates and the finite-loss bounds. In detail, a solution continuous at angular index $s$ is inserted into those right sides to obtain one at $s+1$. The right sides depend on the new unknown functions only via their small physical extensions within the data, with their direct appearances already isolated on the left sides. Thus the output at $s+1$ is continuous in the previous solution and the input at the higher index. Repeating gives all fixed higher orders and the corresponding parameter derivatives, using the two-derivative chart version in the nonsymmetric case. This proves the new correction chart on smooth physical inputs with the indicated vanishing jets.
5. At each step first choose the pulse radius small, then the extension scale small. Require the increment of the whole graph in $C^{m-4}$, the change of $c$ in the prescribed finite angular norms including $C^2$, the increment in the complex norm $\sup_{(S1)}|P|/|u|^2$ and the complex suprema on the fixed compact remainder all to fit any assigned small allowance. For the pulse this follows from S4 and $m-5>0$, with the small change in $c$ given by (P.3) for the lower coefficients. The previous corrections converge to zero in each of these norms by the finite control list, the continuity in (S9) and the compact chart bounds. Once $\delta$ is fixed the new extension amplitudes are bounded in $C^2$ as $\tau\downarrow0$, so the new extensions fit the same allowances by (S8)–(S9), their damping away from the seam and E. No uniform estimate on the sizes of the highest new jets is needed.

With summable small allowances the real $A$-wall converges in $C^\infty$ since $m-4$ tends to infinity. The negative smooth extensions can be confined to a small negative collar by the original cutoff construction (C.9). The whole positive arm converges also in the stated complex norms of the reference charts. To pass to the actual graph parameter in (S1), note that $u_{\rm new}-u=\ell P$ is uniformly bounded there by a constant times $|u|^2\exp(-c_0/\sqrt{|u|})$, using slightly larger sectors and narrowing them now. Its first $u$ derivative is uniformly small on a smaller sector by Cauchy's estimate. For $u_{\rm new}$ on a still smaller sector the inverse lies in a disk about it of radius a small fixed fraction of $|u_{\rm new}|$, by the analytic implicit equation or contraction. The disk stays inside the former sector and strip by taking a smaller $c$ in (S1). Formula (S3) now proves (S1) and the stated bound for $H$ itself. Compact cap comparison in ordinary graph coordinates follows by the same local implicit principle with fixed positive chart margins. Since the initial cap change and subsequent complex perturbations may all be made arbitrarily small, one retains convergence on a common smaller complex cap whenever the initial sequence has such a cap as in S2.

For each fixed degree the physical coefficients converge by the exterior pullback and E. Every finite obstruction has been zero since its correction step. It therefore vanishes for the actual limit field. To get a prescribed first nonzero degree instead, use the finite-order alternative of C5 with the last single change $\mathcal U_{m+3}^\tau \lambda$ for a constant $\lambda=0$ or $1$. The estimates above imply the same asymptotic row $T_n^{\rm old}+2\lambda c^{\rm old}+o(1)$ at small finite $\tau$, so one of these two changes gives a nonzero row.

## S6. Physical checks

Use small total $C^2$ cost, preserving the leading pressure margins and the two simple zeros condition on the Wronskian by small $C^2$ cost for $c$. Away from the seam, $x>0$ on the positive arm remains strict by compactness and smallness there. Near it, (S3) is tangent to the reference to high order and the two full arms remain attached in a single smooth embedding at the prescribed angle. The changes can be taken as a small isotopy of the two original surfaces respecting the crossing. In the seam chart interpolate the graphs with identity derivative at the circle and use the simultaneous flattening on both sides. Away from that collar there is positive clearance between the walls and ordinary tubular adjustments apply. Equivalently the velocities of the two interpolating surfaces extend to a single time-dependent ambient velocity near the crossing by the chart map and away from it by separate tubular maps, joined by a partition of unity. Thus connectivity, exposure, the two domains and the chamber topology persist. A strict witness of asymmetric volume away from the seam persists too.

Since the connected open positive arm is now analytic, absence of any rotational open patch follows directly from the unchanged sixth angular coefficient. An affine rotation field tangent on a patch is tangent throughout the arm. Write it as $(\alpha+w\cdot Y,\beta-xw+K Y)$ with skew $K$. At the edge $\rho=b+x+O(x^3)$ and the angular variation starts in degree six. Tangency and its $x$ derivative on approaching the edge give $\alpha=0$, $\beta=bw$ and $-w\cdot n=w\cdot n$ for every $n=n(\theta)$. Thus $w=0$, leaving only rotation about the axis, excluded by the nonconstant sixth coefficient. Reflection proves the same for the other open face.

Finally take the buried derivative tests in O8, or their winding version without $J$, away from the chosen negative collar. These neighborhoods and the separate buried correction patches can be kept unchanged throughout the positive calibration. The smallness in $C^1$ of the pair keeps the isolated full cluster in its retuning neighborhood. Energy continuity of the spectral projections and ordinary local regularity at the unchanged negative test circle preserve the needed strict derivative tests. Restore the doublet by the buried controls of O5 and use O8 or the nonsymmetric argument on the recomputed true pressure to arrange (O.11). These last changes affect no part of the exterior. If starting with the parity refinement of O, one may perform the entire positive construction with $J$ symmetry and a $J$-symmetric negative wall first, as in C6, and drop the negative symmetry at the last buried step. This proves the claims without a continuity assertion for a wall pressure computed on some different final geometry.

The construction provides analytic continuation of the exposed wall into a sector and physical smoothness of the field at the edge. Neither property identifies a common interior nodal face for the two real phases of the field continued into the chamber. That is an additional requirement for an exact mirror example.
