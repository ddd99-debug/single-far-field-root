# Does one prescribed plane determine every legal three-dimensional Dirichlet obstacle?

## A grazing-incidence obstruction for a distributed two-wall design

This author calculation addresses the physical half-turn construction and the pressure deficit on the incoming side. It imposes no derivative or area bounds on the two radial graphs, either separately or on their envelope. It does impose a bounded physical shell thickness and an upper contact condition on a collection of angular windows. These hypotheses do not cover the full CB problem.

Fix $k>0$ and a unit direction $d$ in advance. The only incident wave is $e^{ikd\cdot X}$ with coefficient one. A legal material is nonempty, bounded, open and path-connected, with compact connected one-sided embedded smooth entire boundary and connected own exterior. The total solves Helmholtz in that exterior, is zero on the whole wall and has a Sommerfeld outgoing correction with leading term $e^{ikr}F(\omega)/(4\pi r)$. Rotate coordinates and change units to $k=1$, $d=e_3$. We write $R$ for a **length**, and $T_0$ for the half-turn. A translation of the origin changes the fixed plane in the new coordinates by a single unimodular constant. Divide both fields by that same constant when using such an origin.

## 1. Statement

Let $A,B$ be two smooth positive radial graphs about the origin with radius functions $a,b$. Assume $0$ is a regular value of $a-b$ and write $o=\max(a,b)$. One may take $B=T_0A$ about an axis through the origin parallel to $e_3$. We allow any number of transverse seams. Consider a sequence with $R\to\infty$,
\[
                  R-H\le a,b\le R,\qquad 0<H<\infty                 \tag{J1}
\]
for a fixed $H$. In particular $H$ measures a physical thickness in the units $1/k$.

Fix $0<\beta_-\le\beta_+<1$ and $0<D\le H$ with
\[
                         \beta_+ D<\pi .                            \tag{J2}
\]
Use any finite number at each $R$ of smooth real cutoffs $0\le\chi_i\le1$ with disjoint closed supports, contained in the incident band
\[
                      \beta_-\le-\omega_3\le\beta_+ .
\]
Suppose that, in the metric of the unit sphere,
\[
 \begin{split}
   &\sum_i\int\chi_i^2\,d\omega\ge c_*>0,\\
   &\max_i\big(R^{-1}\|\nabla\chi_i\|_\infty+
                           R^{-2}\|\Delta\chi_i\|_\infty\big)=o(1).
 \end{split}                                                        \tag{J3}
\]
Choose a reference radius $\rho_i\in[R-H,R]$ on each support. Require
\[
 \rho_i-D\le a,b\le \rho_i\quad\text{there},\qquad
             \sum_i\int\chi_i^2(\rho_i-o)\,d\omega\to0 .             \tag{J4}
\]
The lower depth bound and (J1) may include $o(1)$ errors uniform on the indicated sets.

**Claim.** Such a sequence cannot have $F_A=F_B$ at every stage. Equivalently the hypotheses along a given sequence imply $F_A\ne F_B$ eventually. In particular the true odd column cannot vanish in the half-turn case. The estimate is directed at **exact** equality. No uniform positive far norm is claimed.

For one example, choose $D=H$ and any fixed incoming patch with $0<-\omega_3<\min(1,\pi/H)$ bounded away from both endpoints. If $R-o$ tends to zero there in measure, this excludes matching even if the inward wall oscillates arbitrarily over the whole depth $H$. For another example, divide part of this band into cells of physical diameters tending to infinity but $o(R)$, use cutoffs on their interiors, and use each cell's own supremum of $o$ for $\rho_i$. It suffices that a positive total area in the angular measure survives and that the weighted mean of the deficits below those suprema tends to zero. No relation between the chosen heights in adjacent cells is needed. If $H>\pi$, the ordinary radial Dirichlet lower bound on the first level need not exclude any of these rooms. A plane entering obliquely is essential in (J2). The exact pressure calculation below yields the factor $\beta_+$.

All estimates apply to the **own** exterior solutions of $A$ and $B$. Only the last step uses their equality on the common exterior. We first prove an implication for a single such field $U$:
\[
 \begin{split}
 &\sum_i\int\chi_i^2 |U(\rho_i\omega)|^2\,d\omega\to0\\
 &\hspace{9mm}\Longrightarrow\quad
    \sum_i\int\chi_i^2\int_0^{D+1}
       |U((\rho_i-t)\omega)|^2\,dt\,d\omega\to0 .                    \tag{J5}
 \end{split}
\]
Zero extension into the material is understood. The single-field implication assumes (J1)–(J3) and the pointwise upper and lower bounds on that material in (J4), but no contact-integral condition. The main difficulty is that no uniform strip of fluid lies between the chosen caps and the walls.

## 2. Radial budget and physical entry data

All $o(1)$ estimates refer to $R\to\infty$. Increasing every $\rho_i$ and the outer $R$ by the same positive $o(1)$ is harmless and makes them strictly exterior on their supports. For the contact integral the change tends to zero. For (J5) the change in the traces tends to zero in the summed squared norm by the radial energy bound below and the fundamental theorem of calculus. The integrated conclusion is unchanged by that same bound. We use strict separation at each finite $R$, with no positive lower margin in the limit. If the upper bound in (J1) has an $o(1)$ error, enlarge the global outer sphere first.

Put
\[
        u(r,\omega)=(r/R)U(r\omega),\qquad p_0(r,\omega)=(r/R)e^{ir\omega_3},
        \qquad \|g\|_{1,R}^2=\|g\|_2^2+R^{-2}\|\nabla g\|_2^2
\]
on the angular sphere. Write $\|g\|_{s,R}$ for the norm with spectral multiplier $(1-\Delta/R^2)^{s/2}$ and angular mass, including the dual norms. For any fixed $C>0$ we use
\[
        \int_{R-H-C}^{R+C}\big(\|u_r\|_2^2+\|u\|_{1,R}^2\big)\,dr
                           \le C_{H,C},\qquad
                    \|u(R)\|_{1/2,R}\le C_H .                     \tag{J6}
\]
Here and below constants can be enlarged for a fixed additional margin.

We give details of the estimates needed from the radial multiplier. The star-shaped real multiplier identity (152)–(153) of [radial-gap.md](radial-gap.md), with outer size $R$ enlarged by a fixed margin, gives the bound $C R^3$ for the squared physical energy through $3R$. Its smooth radial cutoff cancels the one incident plane outside the inner region and preserves the zero trace, and $X\cdot\nu\ge0$ on the complete wall. For $u$ define the radial stress
\[
             E_u(r)=\int\big(|u_r|^2+|u|^2-r^{-2}|\nabla u|^2\big)d\omega .
\]
It is nondecreasing, since in the free part the radial derivative of its density plus the angular divergence of $2r^{-2}\Re(\bar u_r\nabla u)$ is $2r^{-3}|\nabla u|^2$. On the lower graph $r=a$ the zero extension contributes the nonnegative density $(1+r^{-2}|\nabla a|^2)|u_r|^2$ with respect to $d\omega$. The same formula holds for the other wall. Thus $0\le E_u(r)\le C$ through $R+C+2$, by averaging over $2R<r<3R$ with the above energy bound and the normalization $r/R$.

At the upper sphere $S=R+C+1$ one has
\[
 u_r(S)={\cal T}_S u(S)+g_S,\qquad
 {\cal T}_{r,\ell}=\frac{(r h_\ell^{(1)}(r))'}{r h_\ell^{(1)}(r)},\qquad
 g_S=(\partial_r-{\cal T}_S)p_0(S).                                  \tag{J7}
\]
This follows by subtracting the incident wave and using the outgoing spherical equation for the difference. In particular $\Re{\cal T}_{r,\ell}\le0$, $|{\cal T}_{r,\ell}|\le C(1+\ell/r)$ by (G18)–(G19) of [roots-loaded.md](roots-loaded.md), so $\|g_S\|_2\le C$. To obtain the radial part of (J6) take $p(r)=r-R+H+2$ in the fluid inside $S$ and add the integrated stress with weight $p$ to the real equation tested by $p\bar u$. This gives
\[
   2\int_{r<S}p|u_r|^2\,dr\,d\omega
     =\int^{S}p E_u\,dr+p(S)\Re\langle u_r(S),u(S)\rangle
                                              -\tfrac12\|u(S)\|^2 .
\]
The integrals start just below the solid radial range. The last two terms are bounded above by a constant by (J7). Integrate from the zero value on each ray for the mass bound. The nonnegative stress then bounds the integrated angular energy. The last bound of (J6) follows by taking an interval of unit size about $R$ and using the one-dimensional trace inequality on each harmonic, with frequency $\sqrt{1+\ell(\ell+1)/R^2}$. This proves (J6) with no angular regularity cost on the own wall.

### 2.1. Localization before propagating the load

Write $v_i(r)=\chi_i u(r)$, and put
\[
          f_i(r)=r^{-2}\big(2\nabla\chi_i\cdot\nabla u+
                                                     (\Delta\chi_i)u\big).
\]
In the fluid $v_{i,rr}+(1+r^{-2}\Delta)v_i=f_i$. Its zero trace is unchanged. On any fixed shell as in (J6),
\[
                    \sum_i\int\|f_i\|_2^2\,dr=o(1) .                \tag{J8}
\]
This uses disjoint supports and (J3). All the analogous summed energy bounds for $v_i$ are uniform. In a free portion of the shell (J8) holds also for the localized scattered fields $v_i^s=\chi_i(u-p_0)$ with the corresponding right sides $f_i^s$.

We need the following joint commutator at $r=R$:
\[
       \sum_i\|[\chi_i,{\cal T}_R](u-p_0)(R)\|_{-1,R}^2=o(1).       \tag{J9}
\]
Here is a proof allowing a growing number of cutoffs. With $A_R=1-\Delta/R^2$, approximate $\mathcal T_r$ by a polynomial in $A_R^{-1}$ in operator norm from $H^{1/2}_R$ to $H^{-1}_R$, to arbitrary accuracy for all sufficiently large $R$, uniformly for $|r-R|\le H+1$. Indeed the multipliers are at most $C(1+\ell/R)$ in modulus. At bounded scaled frequencies they converge uniformly to the continuous function $\tau$ of $\lambda=\ell(\ell+1)/R^2$ equal to $i\sqrt{1-\lambda}$ for $\lambda\le1$ and $-\sqrt{\lambda-1}$ for $\lambda\ge1$. This is (G19)–(G20), with the extra $1/r$ of (J7). Uniformity on compact sets follows by subsequences. The tail is arbitrarily small with weight $(1+\lambda)^{-3/4}$. Cut the limiting function off at a large fixed scaled frequency, approximate the resulting continuous function of $(1+\lambda)^{-1}$ uniformly on $[0,1]$, and use the same weighted tail bound for the cutoff error.

Multiplication $h\mapsto(\chi_i h)_i$ is bounded into the corresponding square sum in norm orders $0,1$ by disjointness and (J3), hence in order $1/2$ by Hilbert scale interpolation. At order $-1$ use duality and the disjoint supports for $(h_i)\mapsto\sum_i\chi_i h_i$ in order one. For $A_R^{-1}$ the commutator estimate follows from
\[
              [\chi_i,A_R^{-1}]
                       =A_R^{-1}[A_R,\chi_i]A_R^{-1}.
\]
The middle commutators take order one into the square sum of order zero with norm $o(1)$ by the same product rule as in (J8). Finite products preserve this estimate by telescoping. Now the polynomial approximation and (J6) prove (J9).

For $r\in[\rho_i,R]$ each $v_i^s$ is in the free region on its entire angular support. Put $P_i=v_{i,r}^s-{\cal T}_r v_i^s$. Differentiating and using the diagonal Riccati identity for (J7) gives
\[
                  P_i'=-{\cal T}_r P_i+f_i^s .
\]
The homogeneous transfer in the **decreasing** $r$ direction is contractive on every angular spectral norm since $\Re{\cal T}_{r,\ell}\le0$. At $R$ the scattered field has only outgoing components, so $P_i(R)$ is just the commutator in (J9). Integration over the fixed available width and (J8) give
\[
                        \sum_i\|P_i(\rho_i)\|_{-1,R}^2=o(1).
\]
In this step only the free slab over each individual support is used. Extend the cut field by zero outside its support. The commutator at the first sphere is essential since that extended field is not automatically outgoing there.

### 2.2. The one incident plane at the different radii

At $\rho_i$ we have
\[
 \sum_i \left\|
 {\cal T}_{\rho_i}\big(\chi_i e^{i\rho_i\omega_3}\big)
               -i|\omega_3|\,\chi_i e^{i\rho_i\omega_3}
                         \right\|_{-1,R}^2=o(1).
\]
To see this, for every fixed smooth $b$ on the sphere the product rule gives
\[
 A_R\big(b\chi_i e^{i\rho_i\omega_3}\big)=
      (1+|\nabla\omega_3|^2)b\chi_i e^{i\rho_i\omega_3}
                               +e_i,\qquad \sum_i\|e_i\|_2^2=o(1).
\]
Here $\rho_i/R=1+O_H(1/R)$ and (J3) controls even the second derivatives that occur. Substitute $b/(1+|\nabla\omega_3|^2)$ instead of $b$ and invert $A_R$ to treat one inverse power. Iteration proves the assertion for polynomials in $A_R^{-1}$ with the corresponding polynomial evaluated at $(1+|\nabla\omega_3|^2)^{-1}$. The inputs have uniformly bounded summed squared order-one norm. The operator approximation of §2.1, chosen also uniformly on the scalar range $0\le|\nabla\omega_3|^2\le1$, finishes the proof since $\tau(|\nabla\omega_3|^2)=i|\omega_3|$.

Assume the premise of (J5) and take inward time $t=\rho_i-r$. Write
\[
                 V_i(t)=v_i(\rho_i-t),\qquad \beta=-\omega_3.
\]
Combining the localized outgoing result with the incident term yields
\[
 \sum_i\|V_i(0)\|_2^2=o(1),\qquad
 \sum_i\|V_i'(0)-2i\beta\chi_i e^{i\rho_i\omega_3}\|_{-1,R}^2=o(1).
                                                                    \tag{J10}
\]
Indeed $\mathcal T_{\rho_i}V_i(0)$ is small from order zero to order minus one, and the inward derivative of the normalized incident term has leading coefficient $-i\omega_3$. The outgoing multiplier contributes $+i|\omega_3|$ after subtracting the scattered field derivative. The incident coefficient is precisely one, with no freedom to choose aperture loads. Equations (J9)–(J10) use the complete spherical operator including its turning range.

## 3. A one-dimensional limit that retains angular energy

Set $r_i(t)=\rho_i-t$ and $L=D+1$. On $-1<t<L$ put
\[
 \begin{split}
      S_R(t)&=\sum_i\|V_i(t)\|_2^2,\qquad M_R=\sqrt{S_R},\\
      K_R(t)&=\sum_i\|V_i'(t)\|_2^2,\qquad
      T_R(t)=\sum_i r_i(t)^{-2}\|\nabla V_i(t)\|_2^2,\\
      E_R(t)&=K_R(t)+S_R(t)-T_R(t).
 \end{split}                                                        \tag{J11}
\]
The symbol $T_R$ here is a nonnegative energy density, distinct from $\mathcal T_r$. Fields are still zero extended. The sums of integrals of $K_R,T_R,S_R$ are bounded by (J6), even though the origins of $t$ can differ, since the angular supports are disjoint. Their equation and the radial stress give, in the distributional sense,
\[
 \begin{split}
        \tfrac12 S_R''&=K_R+T_R-S_R+e_R,\qquad \|e_R\|_1=o(1),\\
                     E_R'&\le h_R,\hspace{34mm}\|h_R\|_1=o(1).
 \end{split}                                                        \tag{J12}
\]
For the first identity test by a radial cutoff times the conjugate cut field. The boundary value zero removes all moving-end terms. The source is bounded in pairing by (J8). For the second identity use the stress calculation in §2 for each localized field. The outward derivative has nonnegative side and metric terms and the remaining source term $2\Re\int f_i\overline{v_{i,r}}\,d\omega$ has summed integral of absolute values $o(1)$. Inward time reverses that sign of monotonicity. No assumption about slopes at the end of a slice enters.

After taking a subsequence $M_R$ converges uniformly on the closed interval to $M$ and weakly in $H^1$, by $|M_R'|^2\le K_R$. We have $M(0)=0$ and $M=0$ on $[D,L]$ by (J4) and (J10). Let $K,T$ be weak limits of the energy measures, passing further to a subsequence. By (J12), $E_R(t)+\int_t^L h_R(s)\,ds$ is nonincreasing, with the error function taken zero past the support of the localized fields. This differs from $E_R$ by $o(1)$ in supremum norm, has bounded integral of its absolute value, and vanishes near $L$. Hence on interior compact intervals it converges along a subsequence in $L^1$ to a bounded nonnegative nonincreasing function $E$. In particular there is a finite right limit $E_0=E(0+)$. We obtain, with $S=M^2$,
\[
          \tfrac12 S''=K+T-S\,dt,\qquad
          E\,dt=K+S\,dt-T,\qquad K\ge M'^2\,dt.                     \tag{J13}
\]
For the last inequality use weak lower semicontinuity with nonnegative continuous weights.

There is no energy atom at zero. Indeed test the localized equations on $|t|<2s$ by a squared cutoff equal to one on $|t|\le s$, times the conjugate field. After $R\to\infty$, the upper bound for the energy there is
\[
                    C(1+s^{-2})\int_{-2s}^{2s} M(t)^2\,dt .
\]
The source term tends to zero at fixed $s$, and the displayed bound is $o(1)$ as $s\downarrow0$ by $M\in H^1$, $M(0)=0$. This observation also controls any concentration approached from the exterior side of the entry sphere.

### 3.1. Initial slope and defect measures

In distributions $M''+M\ge0$. For example apply the chain rule for $M_\delta=(S+\delta)^{1/2}$ using (J13). The measure term is $(K+T-S\,dt)/M_\delta$ and the derivative-square subtraction is $M^2 M'^2\,dt/M_\delta^3$, dominated by the $K$ term. Let $\delta\downarrow0$. This chain rule follows also by smoothing $S$, since $S'$ has locally bounded variation and $S+\delta$ is bounded below. Thus $M$ is locally semiconvex, and has finite one-sided derivatives. Its right slope at zero
\[
                         c=M'(0+)\ge0
\]
satisfies $M(t)=ct+o(t)$ and $M'(t)\to c$ at differentiability points from the right. In particular $S'(0+)=0$. Integrate (J13) on $(0,s)$ at continuity points of the measure primitives. This gives
\[
 \begin{split}
     (K+T)((0,s)) &= M(s)M'(s)+\int_0^s M^2
                         =c^2s+o(s),\\
         K((0,s))&=c^2s+o(s),\qquad T((0,s))=o(s),\qquad E_0=c^2 .
 \end{split}                                                        \tag{J14}
\]
The second line follows from $K\ge M'^2\,dt$ and monotonicity of $E$. The measure asymptotics extend to arbitrary small endpoints by monotonicity of the primitives. Also
\[
                   \int_0^L E\,dt=2K((0,L)).
\]
Indeed use the sum of the first two equations in (J13), with the derivative of $S$ zero at both ends. If $c=0$, then $E$ is zero on $(0,L)$ and $M$ vanishes identically there. Hence a violation of (J5) would have a subsequence with $M\ne0$ there and $c>0$. We consider that case.

## 4. The incident phase forces the initial angular cost

We prove the sharper small-time inequality
\[
                 T((0,s))\ \ge\
                      (1-\beta_+^2)c^2 s^3/3+o(s^3).              \tag{J15}
\]
The $o(s)$ in (J14) is not enough for this step. No $H^1$ convergence of the wall data to a smooth pressure is available.

For each $i$ set
\[
                    G_i(t)=-i e^{-i\rho_i\omega_3} V_i(t),
                    \qquad B_i(t)=\Im G_i(t).
\]
The prescribed inward load in (J10) becomes real in these coordinates. For $0<t<D$ use the angular test
\[
                         \varphi_i=i e^{i\rho_i\omega_3}B_i(t)
\]
at **all** inward depths $0\le h\le t$. It is supported on the directions where the depth-$t$ field can be nonzero. The radial graph property implies that the whole segment from the chosen entry sphere to that slice lies in the own closed fluid there. The test vanishes at a material endpoint if reached. At fixed geometry it belongs to $H^1$ on the sphere by zero extension of the smooth Dirichlet field. More explicitly, a direction at an intermediate wall $a(\omega)=\rho_i-h$, $h\le t$, has $\rho_i-t\le a(\omega)$ and hence $B_i(t,\omega)=0$. Thus there is no pairing with a wall source when testing the equation up to time $t$. One can see this by integration over the original smooth domain with the weight $(t-h)_+\bar\varphi_i$, or by applying the distributional zero-extension equation whose surface term is killed by these zero values. At finite geometry the extended field is locally Lipschitz and the stated tests follow by approximation. Only the entry value and derivative survive at $h=0$.

Pair the identity
\[
 V_i(t)=V_i(0)+tV_i'(0)
                       +\int_0^t(t-h)V_i''(h)\,dh
\]
in this sense with $\varphi_i$ and take imaginary parts of the integrals with the complex conjugate test. The left side gives $\|B_i(t)\|_2^2$ and the specified load gives zero. Put
\[
  N_R(t)^2=\sum_i\|\varphi_i\|_{1,R}^2\le C\big(T_R(t)+S_R(t)\big).
\]
Cauchy–Schwarz in the angular norms and inward time gives
\[
 \sum_i\|B_i(t)\|_2^2
   \le C N_R(t)\left[\delta_R+
                t^{3/2}\left(\int_0^t(T_R+S_R)\,dh\right)^{1/2}\right],
                         \qquad \delta_R=o(1).                     \tag{J16}
\]
Here the source from (J8) and the errors from (J10) are included in $\delta_R$, uniformly for the bounded $t$ interval. This argument does not divide by a pointwise physical pressure or impose a phase on the true field away from the entry.

Let $s$ decrease through continuity points of the limiting energy measures. There is no atom at zero. Since $\int_0^s S=O(s^3)$ and $T((0,s))=o(s)$, integration of (J16) and Cauchy–Schwarz, with $R$ tending to infinity first at each fixed $s$ and $\int_0^s t^3\,dt=s^4/4$, give
\[
             \limsup_{R\to\infty}\int_0^s\sum_i\|B_i\|_2^2\,dt
                    \le C s^2\left(T((0,s))+\int_0^s S\right)
                    =o(s^3).                                       \tag{J17}
\]
This estimate tolerates angular energy defect measures and arbitrarily rapid movement of the walls.

Write $G_i=A_i+i B_i$ with $A_i$ real in the next calculation. For each angular gradient
\[
 \int|\nabla V_i|^2
      =\int|\nabla G_i|^2+\rho_i^2\int|\nabla\omega_3|^2|G_i|^2
          +2\rho_i\int (A_i\nabla B_i-B_i\nabla A_i)
                                                  \cdot\nabla\omega_3 .
\]
Integrate the last term involving $\nabla B_i$ by parts on the full sphere. The resulting term $-4\rho_i\int B_i\nabla A_i\cdot\nabla\omega_3$ is bounded below by $-\int|\nabla A_i|^2-4\rho_i^2\int B_i^2$. The other term has a bounded second derivative of $\omega_3$ and is bounded in modulus by $C\rho_i\int |G_i|^2$. Consequently
\[
         T_R(t)\ge (1-\beta_+^2-C/R)S_R(t)-C\sum_i\|B_i(t)\|_2^2 .
\]
Using (J17) and integrating proves (J15) at continuity points, hence at all sufficiently small endpoints in the asymptotic sense by comparison from below. This step retains the full cost of angular phase motion even for a limit with no strong convergence of the angular derivatives.

## 5. A sharp scalar comparison up to the first zero

On an interval where $M>0$, (J13) gives the two distributional identities
\[
 \begin{split}
       M M''&=K-M'^2\,dt+T-M^2\,dt ,\\
       M M''-M'^2\,dt&=2(K-M'^2\,dt)-E\,dt\ge -c^2\,dt .
 \end{split}                                                        \tag{J18}
\]
The second uses the actual radial stress, not just the equation for $S$. The first gives $M''\ge T/M-M\,dt$. Since $c>0$, $M$ is positive immediately to the right of zero. Integrate twice there. The weighted measure term is finite, by the same inequality and the finite variation of $M'$ up to zero. We obtain
\[
             M(t)\ge ct-\int_0^t(t-s)M(s)\,ds
                                +\int_{(0,t)}\frac{t-s}{M(s)}\,T(ds).
\]
Here $M(s)/(cs)\to1$. By (J15) and the nonnegative integration formula
\[
             \int_{(0,t)}\frac{t-s}{s}\,T(ds)
                  =\int_0^t\frac{t}{h^2}T((0,h))\,dh ,
\]
the last term is at least $(1-\beta_+^2)c\, t^3/6+o(t^3)$. The negative term is $-ct^3/6+o(t^3)$. Thus
\[
                M(t)\ge ct-c\beta_+^2t^3/6+o(t^3).                \tag{J19}
\]

Let $Y(t)=c\sin(\beta_+t)/\beta_+$ and $h=\log(M/Y)$ on the first interval where both are positive. The function $Y$ satisfies $Y Y''-Y'^2=-c^2$. Therefore (J18) gives
\[
             h''\ \ge\ \frac{c^2}{Y^2}(1-e^{-2h})\,dt
                          =q(t)h\,dt,\qquad q(t)>0                 \tag{J20}
\]
with the continuous quotient at $h=0$. We have $h(0+)=0$ and $h^- =o(t^2)$ by (J19). We spell out why (J20) still yields comparison from this singular endpoint.

If $h$ were negative at some $t_0$ it could not be positive earlier. A positive component before $t_0$ would be convex by (J20), with both endpoint values zero, including possibly the limit at zero. Thus $w=-h\ge0$ on $(0,t_0]$ and $w=o(t^2)$ there at zero. Since $Y=ct+O(t^3)$, one has $q(t)\le 2/t^2+C$ throughout that interval for some constant $C$. Take $v=t^2 e^{C_1t^2}$ with $C_1>0$ large enough that $v''/v\ge2/t^2+C$. Then the derivative of $v w'-v'w$ is a nonpositive measure on $(0,t_0)$. Its right-hand limit at zero is zero since $M'$ is bounded there, $M\sim ct$, and $w'=O(1/t)$ almost everywhere. It follows that $w/v$ is nonincreasing and has limit zero at zero, a contradiction.

We conclude
\[
                  M(t)\ge \frac c{\beta_+}\sin(\beta_+t)
\]
up to the first zero of either side. But $M(D)=0$ and $\beta_+D<\pi$, which is impossible for a nonzero limiting $M$. This proves (J5). The comparison constant is the first zero for a flat layer carrying the exact tangential phase of the plane. No choice of a continuous phase for $U$ was used.

## 6. The two actual walls cannot pay the entry load

Assume now that the two full columns are equal. The common exterior is connected by the radial graph condition. Rellich uniqueness and continuation give equality there. Write $Z$ for that common field, extended by zero into the union. It vanishes on the whole outer envelope $r=o(\omega)$ since one of the own walls is there. The other own solution has the same zero value by continuity. In this section all fields use the actual incident coefficient.

### 6.1. From contact in mean to small trace after a controlled localization

Let $u_A,u_B$ denote the radial normalizations of the two own fields. By the fundamental theorem on each ray, (J4), (J6) and disjointness,
\[
 \begin{split}
   \epsilon_R
       &=\sum_i\int\chi_i^2\big(|u_A(\rho_i)|+|u_B(\rho_i)|\big)\,d\omega\\
       &\le C\left(\sum_i\int\chi_i^2(\rho_i-o)\,d\omega\right)^{1/2}
                            \longrightarrow0 .                     \tag{J21}
 \end{split}
\]
The available energy could concentrate where contact fails. To promote (J21) to the premise of (J5) we may discard a small part of the illuminated area with a cutoff whose angular derivatives still obey (J3).

Take $1\ll m_R\ll R$ with $m_R\epsilon_R\to0$. Define
\[
 \begin{split}
    G_R(\omega)&=1+\int_{R-H-3}^{R+3}
                   (|u_A|^2+|u_B|^2)\,dr,\\
    J_R(\omega)&=(R/m_R)^2\int_{S^2}
       \frac{G_R(\omega')\,d\omega'}
                {(1+(R/m_R)^2|\omega-\omega'|^2)^2}.
 \end{split}
\]
Its angular integral is bounded by (J6) and the uniform integral bound on the kernel. Direct differentiation gives
\[
      |\nabla J_R|\le C(R/m_R)J_R,\qquad
      |\Delta J_R|\le C(R/m_R)^2 J_R.
\]
Let $\eta_R=\zeta(J_R/K_*)$ with a nonnegative smooth cutoff $\zeta$ equal to one through one and zero from two upward, at most one. Fix $K_*$ sufficiently large to lose at most $c_*/2$ of the first quantity in (J3) on replacing $\chi_i$ by $\eta_R\chi_i$. The derivative condition persists by the displayed estimates.

For $\eta_R(\omega)\ne0$, both actual values at $\rho_i\omega$ have modulus bounded by $C m_R\sqrt{K_*}$. Indeed the physical mass squared integrated over a unit ball about that point is at most $C m_R^2 J_R(\omega)$, by the angular cap of radius $C/R$, the radial range used in $G_R$ and the volume element. A zero-extended Dirichlet solution satisfies the local supremum bound by this mass norm. To see it, in one additional real coordinate $y$ the function $e^y U$ is harmonic on the exterior times the interval. Its modulus after zero extension is subharmonic. Test the real and imaginary equations with the derivative of $(|e^y U|^2+\tau^2)^{1/2}-\tau$ times a nonnegative smooth cutoff. The derivative is zero at the origin, so this is an admissible boundary test. The Hessian is nonnegative. Let $\tau\downarrow0$ and use the mean inequality on a fixed smaller ball. The factors $r/R$ are uniformly comparable to one here.

It follows from (J21) that the sum of the two squared trace norms with the new cutoffs is $O(m_R\sqrt{K_*}\epsilon_R)=o(1)$. Keep the notation $\chi_i$ for these cutoffs, which still satisfy all the geometric hypotheses with a positive area lower bound. Apply (J5) to each actual field. We have
\[
 \sum_i\int\chi_i^2\int_0^{D+1}
             (|U_A|^2+|U_B|^2)((\rho_i-t)\omega)\,dt\,d\omega
                            \longrightarrow0 .                      \tag{J22}
\]

### 6.2. What the full conormal on the envelope would cost

Use the zero extensions and write
\[
        w=U_A+U_B-2Z,\qquad
        \mu_z=(\Delta+1)Z,\qquad \mu_w=(\Delta+1)w .
\]
The field $w$ is supported on the closed difference chambers, equals the actual deeper solution in each, and is zero on their whole boundary. On every open face of the outer envelope its normal derivative toward the common exterior is the derivative of $Z$ from that exterior in the same direction. Indeed the deeper own solution continues across this open face. Hence $\mu_w=-\mu_z$ there. These sources are measures on the faces, with no extra seam term. At fixed geometry all own solutions are smooth up to their own smooth walls. Integrate by parts on the chambers and common exterior, or excise a tube about the compact transverse seam and use bounded first derivatives and vanishing tube area. All arguments at this step are for a fixed pair before taking limits.

For any nonnegative smooth compactly supported $\psi$,
\[
           \int\psi\,d|\mu_w|\le C\int |w|\,|(\Delta+1)\psi|\,dX . \tag{J23}
\]
For a real component $v$ of $w$, the zero extensions of $v^+$ and $v^-$ have nonnegative distributional images under $\Delta+1$. For example approximate the positive part by smooth convex functions zero near the nonpositive axis and affine of slope one above a small threshold. Their derivatives vanish at zero for the Dirichlet test, and the error of $h(t)-th'(t)$ is bounded by the threshold. After taking the limit the nonnegative distributions are measures and their sum dominates the variation of the image of $v$. Apply this to both components and test by $\psi$.

Apply (J23) to
\[
             \psi(X)=\sum_i\chi_i^2(\widehat X)\,
                                      \theta(\rho_i-|X|),
\]
with $\theta\ge0$ compactly supported in $(-2,D+2)$, one on $[0,D+1]$. On each support $w$ can be nonzero only at $0\le t\le D+o(1)$. The derivatives in $(\Delta+1)\psi$ are bounded by $C\chi_i^2+o(1)$ there, uniformly by (J3) and the product rule. Disjointness, (J22), (J6) and Cauchy–Schwarz show that the right side divided by $R^2$ tends to zero. On the envelope the equality of the two source variations gives
\[
             R^{-2}\int \sum_i\chi_i^2(\widehat X)\,d|\mu_z|(X)
                                  \longrightarrow0 .                \tag{J24}
\]

### 6.3. Entry load contradiction

For each window put $z_i(t,\omega)=(r_i(t)/R)Z(r_i(t)\omega)$. At $t=0$ both $z_i$ and its inward derivative are those of the own solutions there. Define
\[
                b_i(\omega)=-i\chi_i^2 e^{-i\rho_i\omega_3}
\]
and use a smooth real $\lambda$ equal to one near zero and supported in $(-1,D+1)$. In the following integral the source over each support lies at **positive** $t$ by the strict finite-size separation already arranged. Test with $(R/r)b_i\lambda(\rho_i-r)$, $r=|X|$, and divide by $R^2$. The exact one-dimensional Green formula gives
\[
 \begin{split}
  R^{-2}\int (R/r)b_i\,\lambda(\rho_i-r)\,d\mu_z
       &=-\int b_i z_i'(0)\,d\omega\\
       &\quad +\int_0^{D+1}\int z_i\big[
             b_i(\lambda''+\lambda)+r_i^{-2}\lambda\,\Delta b_i\big]
                                                          \,d\omega\,dt .
 \end{split}                                                        \tag{J25}
\]
Indeed $r Z/R$ has radial operator $\partial_t^2+1+r^{-2}\Delta$, and the density conversion from physical volume is $1/(Rr)$, precisely the prefactor on the left. Integrate only from $t=0$ inward, so the boundary value term with $\lambda'(0)$ vanishes.

The sum of the left sides tends to zero by (J24). The sum of the bulk terms does also. The differentiated bracket is bounded in modulus by $C\chi_i^2+o(1)$ on each support by (J3) and $\rho_i/r_i=1+O_H(1/R)$. Use (J22) since $|Z|\le|U_A|$ everywhere and (J6) for the unweighted errors. But (J10) for either actual field gives
\[
          \sum_i\int b_i z_i'(0)\,d\omega
                  =2\sum_i\int\beta\,\chi_i^2\,d\omega+o(1).
\]
Here the dual tests on the localized entries are $-i\chi_i e^{-i\rho_i\omega_3}$ in the bilinear convention, with bounded square sum of their order-one norms. The right hand side is bounded away from zero by (J3) and $\beta_->0$. This contradicts (J25) and proves the claim.

## 7. Consequences and limits

The same proof shows that under equality the initial trace on such windows cannot tend to zero even in the weighted $L^1$ norm of (J21), without the mean contact assumption. In particular it is insufficient to fill the illuminated side with a second wall at an arbitrary bounded depth while leaving the first wall close in mean to its local outer radius in the indicated grazing windows. The issue is the angular energy of the actual entry data, even if chamber resonances and multiple pressure phases exist elsewhere. The proof does not assume any multiplicity, common source expansion, axis regularity, or absence of vortices.

The implication (J5) is a statement for one measurement with the outgoing convention. Using a different incident spectrum could change (J10) and the phase estimate (J15). In the units of the original problem the thickness threshold in (J2) is $k D_{\rm phys}\beta_+<\pi$ and all window sizes and contact deficits are measured after multiplication by the same fixed $k$. The argument does not exclude outer sheets with persistent fine variation contributing appreciable deficits to every such family of windows, or geometries without a bounded physical housing. It does not produce a counterexample or establish unrestricted uniqueness.
