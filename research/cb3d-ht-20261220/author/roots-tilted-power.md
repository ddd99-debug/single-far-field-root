# Local field growth for all matched radial pairs, without a housing bound

## 1. A field norm at unit scale

Use the physical problem and normalization in §§1–2 of [review-proposal.md](review-proposal.md), here denoted by **D**. In particular $k>0$ and $|d|=1$ are prescribed in advance. There is one incident plane $e^{ikd\cdot x}$ with coefficient one, and two distinct legal three-dimensional smooth sound-soft materials with connected material, entire boundary and own exterior, compared by their actual complex far fields under the three-dimensional Sommerfeld condition. Suppose that the two far fields agree and the materials have smooth positive radial functions about the same point. This includes half-turn crossings. No symmetry, ordering, crossing assumption, fixed lower radius or upper radius is imposed.

In lengths scaled by $k$ with this center as origin, after rotation and removal of the common incident phase, write
\[
 p=e^{iz},\quad z=x_3,\quad r=|x|,\quad\omega=x/r,\quad
 W=\max|a-b|,\quad R=(1-\pi^2/W^2)^{-1},
\]
where $a,b$ are the two radii. A match has $W>\pi$ by D. The result here is that for all sufficiently large $R$,
\[
  \boxed{\quad
       \max_{D'\in\{A,B\}}\sup_y
                \left(\int_{G_{D'}\cap B_1(y)}|U_{D'}(x)|^2dx\right)^{1/2}
                              \ \ge\ c\,\exp(R^{.01}) .
         \quad}                                                     \tag{T1}
\]
In physical variables $W=k W_{\rm phys}$, the ball has radius $1/k$ and the integral is multiplied by $k^3$. For a half-turn either material gives the same supremum.

In fact for any fixed $P_0>0$, at **every** supporting point $x_*=S\omega_0$ defined in §2 below, at least one actual total violates
\[
                 |U_{D'}(x)|\le e^{R^{.01}}(1+|x-x_*|)^{P_0}
                                     \qquad (x\in G_{D'}).          \tag{T2}
\]
The threshold for this stronger assertion may depend on $P_0$. The implication to (T1) uses a fixed $P_0$, and the local mean inequality for the Dirichlet total. Indeed $e^t U_{D'}(x)$ is harmonic in one extra variable in the own fluid, and its squared modulus extended by zero across the trace wall is subharmonic by integration by parts. Thus the pointwise modulus is bounded by a numerical constant times the local unit-ball norm.

This estimate differs from a bound on the total volume or integrated energy, which need not give any large local field if the support is sufficiently extended. It does not prove existence at high amplitude, or exclude all matches. The argument reuses the **local** calculations of D with the same notation and numbered equations, and the exact spatial Fourier localization idea in [pressure-back-amplitude.md](pressure-back-amplitude.md), §3. The housing-dependent estimates are replaced below. The radial packing in [roots-stack.md](roots-stack.md) is made quantitative here and no conclusion of that note is needed.

### 1.1. Inputs from D and error convention

Use the common exterior and room equations D(1)–(5). In particular $O=A\cup B$, $a_*=\min(a,b)$, $b_*=\max(a,b)$; $w$ is the sum of actual room fields extended by zero, on the **single** radial interval $a_*<r<b_*$ of length $\le W\le4$ at each occupied angle. The signed pressure $\beta$ is the conormal of the common exterior total, equivalently the outward conormal from the room on its upper face. $F^s$ equals the zero-extended common total minus $p$ and is $-G*\beta$ with the outgoing $G(x)=e^{i|x|}/(4\pi|x|)$. In particular $F^s=-p$ in $O$. The absolute pressure bounds D(2) and (3) hold locally by the zero-trace positive-part test. The argument for degenerate contact in D permits these inputs without adding a crossing hypothesis.

Use D(12) with $X=R$, as established in the second pass of D, §10. Specifically the weighted room mass has a fixed positive fraction at $r\ge cR$, $|\omega+e_3|\le C/\sqrt R$. Also the angular energy of $u=rw$ obeys
\[
          \int_{r\ge\sqrt R/4} r^{-1}|\nabla_\omega u|^2dr\,d\omega\le C N/R,\qquad
                         N=\int r |u|^2dr\,d\omega ,
\]
by D(14) on its retained scales for the angular selection below. No upper bound on $N$ in terms of $R$ is used. The required local estimates from D, §§8–9, will be applied with explicitly justified changes.

All decimal powers are exact rational numbers. Put $J=\lfloor R^{.01}\rfloor$. Write $\mathcal E$ for errors bounded by $C\exp(-c J\log R)$ with positive constants independent of the geometry. This convention absorbs $e^{C R^{.01}}$ and any fixed powers of $R$, as well as a fixed number of positive powers of errors. For contradiction assume (T2) for both totals at a chosen winning support along a sequence $R\to\infty$. By (1)–(3) of D and a unit cutoff we then have
\[
 |w(y)|+|F^s(y)|+|\beta|(B_1(y))+
                 \int_{|y-y'|<1}|y-y'|^{-1}\,d|\beta|(y')
     \le C e^{R^{.01}}(1+|y-x_*|)^{P_0}.                            \tag{T3}
\]
There is no uniform estimate on the total charge available from (T3). The factors involving distance are never summed over the housing without decay.

## 2. Select a tilted supporting plane

Choose a fixed transverse unit vector, written $e_1$, and the linear function
\[
                  P(x)=-z+x_1/2 .
\]
At $s\ge c_0 R$ call $(s,\theta)$ eligible if the superlevel disk
\[
                     \{b_*\ge s,\quad s|\omega-\theta|\le H\},
                      \qquad H=R^{.49}
\]
supports a nonzero $H^1(S^2)$ function zero almost everywhere off the set, with Rayleigh quotient at most $R^{-.94}$ in the sphere metric at $s$. The constant $c_0>0$ is sufficiently small. There is an eligible pair with $s\ge10c_0 R$ and $|\theta+e_3|\le C/\sqrt R$. Indeed localize the backwards mass from D(12) with a smooth angular taper to a slightly larger cap, dyadic radial scales $s\le r\le4s$ and bounded-overlap physical disks of radius $H$ at each $s$. Use the angular norms $\|\zeta\sqrt r\,u\|_{L^2(dr)}$ for product cutoffs $\zeta$. Their squared norms in $d\omega$ sum to at least $cN$ with suitable coverings. The sum of their squared gradient norms with each gradient divided by its own $s$ is at most $C N(R^{-1}+R^{-.98})$. Here the derivative of a Hilbert norm costs at most the norm of the derivative, and the angular taper costs $C\sqrt R/s$. This is the selection proof of D, §6, with different powers and without the cap restriction on centers. The factor $s^2$ from the metric area cancels in the quotient.

Choose any eligible pair $(S,\omega_0)$ maximizing $P(s\theta)$, and put $x_*=S\omega_0$, $P_*=P(x_*)$ and $p_0=P(\omega_0)$. The eligible set is compact at fixed geometry by taking $L^2$ normalized witnesses, weak $H^1$ and strong $L^2$ limits, with the closed superlevels and disks as in D. Thus
\[
         P_*\ge 5c_0 R,\qquad S\ge c R,\qquad p_0>0 .                \tag{T4}
\]
The first inequality is useful even if $p_0$ is small. The tilt gives both an open incident cone of increase, $P(v)\ge c$ whenever $|v+e_3|\le c'$ and $|v|=1$, and a strictly increasing transverse direction on a neighborhood of the backward pole.

### 2.1. Control above the plane

If $P(y)-P_*\ge a D$ for any fixed $a>0$, $D\ge H$, then
\[
 \|w\|_{H^1(B_3(y))}+|\beta|(B_1(y))
  \le C e^{R^{.01}}(1+|y-x_*|+D)^{P_0} (1+D)^2
                     \left(\frac{C J R^{.47}}{D}\right)^J .        \tag{T5}
\]
One may change the fixed ball radii. To see this, inside a ball of radius $a'D$ with sufficiently small $a'$ about $y$, every point $r\omega$ has $r\ge c_0R$ and is ineligible as a center at that radius. On each slice of a test supported in the smaller ball, cover its angular support by radius-$H$ disks centered on the support with smooth cutoffs having bounded overlap, squares summing to at least one there and physical gradients at most $C/H$. By ineligibility a product of the cut-off room with any such cutoff has angular Rayleigh quotient at least $R^{-.94}$, since the room support lies in $\{b_*\ge r\}$. The cutoff cost $C H^{-2}$ is absorbed by this lower bound. Thus for $\psi$ supported inside that ball the angular part of
\[
 \int\!\left(|(\psi u)_r|^2-(1-1/R)|\psi u|^2+
                           r^{-2}|\nabla_\omega(\psi u)|^2\right)dr\,d\omega
     =\int(R^{-1}\psi^2+|\nabla_x\psi|^2)|u|^2\,dr\,d\omega          \tag{T6}
\]
bounds $cR^{-.94}\|\psi u\|_2^2$ from below. The radial difference is nonnegative by the interval inequality. In (T6) the $R^{-1}$ term is absorbed as well. Use $J$ nested cutoffs of derivatives at most $C J/D$ between radii comparable with $a'D$. The norm, not the square, contracts by $C J R^{.47}/D$ at each step. Use (T3) for the initial mass and a fixed unit-cutoff test for the final gradient, then D(2) for variation. This proves (T5).

The displayed ratio is at most $C R^{-.01}$ when $D\ge H$. If there is a height gain $aD$ on a dyadic shell of distances $d$ from a sampling center within $R^2$ of $x_*$, with $D\ge H$ and $D$ comparable to $d$ or to $d R^{-.10}$, the shell pressure there can be discarded with total error $\mathcal E$ even summed to infinity, when the kernel is bounded. In fact there are $O((1+d)^3)$ unit balls in a cover, and the $J$th power in (T5) decreases geometrically to order $J$ in the dyadic scale. For $d$ up to any fixed power of $R$ use directly the uniform $\mathcal E$ gain. This reasoning also handles room masses, gradients and any additional fixed polynomial weights in $d$.

### 2.2. A single nearly full disk

Put $D_0=R^{.40}$. There is an angular disk of physical radius $cD_0$ at $S$ with center $\xi$ satisfying $S|\xi-\omega_0|\le C H$, missing $\{b_*\ge S\}$ on at most a fraction $\mathcal E$. Indeed cover the winning disk by planar squares of side $D_0$ with bounded overlap in uniformly comparable conformal coordinates. Choose one with positive mass and Rayleigh quotient $\le C R^{-.94}$. Rescale it to unit size and normalize the witness. Its gradient norm is at most $CR^{-.07}$ and the mean has modulus at least $1/2$. For the deviation from the mean on a square $\|f\|_p\le C\sqrt p\,\|\nabla f\|_2$ for $p\ge2$ as in D, §7.1 (the gradient convolution with $|x|^{-1}$ and Young's inequality). Take $p=J$. The missing fraction in this square, hence also in an inscribed disk up to a constant, is bounded by $(C R^{-.07}\sqrt J)^J=\mathcal E$. Every small ball of radius $c'D_0$ about $s\xi$ with $s/S=1-o(1)$ and $s\le S-D_0$ then lies in $O$ except for a volume fraction $\mathcal E$ if $c'$ is sufficiently small. Indeed project onto this same disk and use the radial length at most $2c'D_0$ in polar integration.

## 3. The sampled Green kernel at unrestricted distances

We will use two kinds of tests. Write $\mathcal P:\mathbb R^m\to\mathbb R^3$ for a linear isometry, $\lambda\in\mathbb R^m$, and
\[
     f(t)=T^{-m}\chi((t-t_0)/T),\qquad
     K(y)=\int f(t)e^{i\lambda\cdot t} G(y-x_c-\mathcal P t)\,dt .
\]
Here $\chi$ is a fixed smooth compact profile, of derivative bounds $C^{n+1}(n!)^2$ in order $n$ as in D, §7, with $|t_0|\le C J T$, $R^{.40}\le T\le R^{.86}$, $|x_c-x_*|\le R^2$. All integrals are bilinear. In our cases $m=3,\mathcal P=I,\lambda=-e_3$ or $m=1,\mathcal P t=t\omega,\lambda=1$. We give a rule for the part $d=|y-x_c|>R^{10}$. Let $v=(y-x_c)/d$. Suppose that in this range either
* $P(y)-P_*\ge c d R^{-.10}$, or
* $|\mathcal P^t v-\lambda|\ge c R^{-.20}$.

Then, uniformly for these tests,
\[
 \int f(t)e^{i\lambda\cdot t} F^s(x_c+\mathcal P t)\,dt
            =-\int_{d\le R^{10}} K(y)\,d\beta(y)+\mathcal E .      \tag{T7}
\]
The substitution of the full physical field is exact before estimation. A uniform bound on $K$ times the total pressure outside $R^{10}$ would not prove this assertion.

### 3.1. A frequency cutoff with many moments

With Fourier convention $e^{-it\cdot\xi}$ put $\delta=c' R^{-.20}$ with $c'$ sufficiently small. Filter $f$ by multiplying its Fourier transform by a fixed smooth cutoff rescaled to be one on $|\xi|\le\delta/2$, zero on $|\xi|\ge\delta$, with the same order-two Gevrey bounds. Denote the result by $\tilde f$ in the spatial variable. We need
\[
 \begin{split}
    &\int (1+|t|)^B|\tilde f(t)-f(t)|\,dt=\mathcal E
                              &&\text{for every fixed }B,\\
    &\int |t|^J|\tilde f(t)|\,dt\le (C R)^J .                       \tag{T8}
 \end{split}
\]
For the first line, the transform of $f$ is $e^{-it_0\cdot\xi}\widehat\chi(T\xi)$. Off the inner frequency ball, integration by parts $J$ times in a direction of size at least $c''|\xi|$ gives $C^{J+1}(J!)^2(T|\xi|)^{-J}$, also for fixed frequency derivatives up to polynomial costs. For those derivatives differentiate the profile by fixed monomial factors before the integrations and account for the translation. Since $T\delta\gtrsim R^{.20}$ while $(J!)^2\le R^{.02J}$, the required fixed weighted norms follow by Fourier inversion with sufficiently many fixed derivatives and integration of the decaying frequency bound. For the second line convolve with the inverse transform of the rescaled cutoff. The unscaled inverse transform is bounded by $C e^{-c''\sqrt{|t|}}$, by $n$ integrations by parts and optimization with $n$ a small constant times $\sqrt{|t|}$. Its rescaling has $J$th absolute moment at most $(C J^2/\delta)^J$ by direct integration. The compact profile has moment at most $(C J T)^J$. The triangle inequality for the convolution with absolute values proves (T8).

Replacing $f$ by $\tilde f$ in the field pairing costs $\mathcal E$ by (T3). Apply the exact outgoing layer formula and Fubini, legitimate at each fixed geometry by the local Newton bound and compactness of the charge. For sources with $d\le R^{10}$ put back $f$ using (T8): the absolute potential of this portion is uniformly bounded by $e^{R^{.01}}$ times a fixed polynomial in $R$ by a unit-ball cover and (T3).

### 3.2. The remaining shells

On a dyadic shell $d\asymp D$ above $R^{10}$, the tested portion with $|t|\ge c_2\sqrt D$ costs at most
\[
           C e^{R^{.01}}D^{C(P_0+1)}
                         (C R/\sqrt D)^J
\]
by the unit-ball bounds, including at the Newton singularity, and (T8). The same estimate holds for restoring these tails of polynomial moments of orders $l<J$ with coefficients bounded by $C^l D^{-l/2}$, allowing an additional factor $C^J$. These bounds sum to $\mathcal E$. On $|t|\le c_2\sqrt D$ the absolute kernel is bounded by $C/D$. The first alternative above is handled by (T5). In the other case expand
\[
   \frac d{|y-x_c-\mathcal P t|}
        \exp i\big(|y-x_c-\mathcal P t|-d+v\cdot\mathcal P t\big)
\]
to order $J-1$ in $t$. This function extends holomorphically and is uniformly bounded on a complex polydisk of radius $c_3\sqrt D$, by the bilinear distance formula and the bound $O(|t|^2/D)$ for the remainder after the linear term. With $c_2$ sufficiently small its Taylor error is at most $(C|t|/\sqrt D)^J$ and the degree $l$ coefficients are at most $C^{l+1}D^{-l/2}$. Each polynomial term integrates to zero against $\tilde f(t)e^{i(\lambda-\mathcal P^t v)\cdot t}$ over the whole space by the frequency support. Equations (T8) and the restored-tail estimate therefore prove a summable $\mathcal E$ bound also in this case. This proves (T7). In particular no global spherical area factor can occur in (T7).

## 4. Packing forces a useful radial component

Consider centers $x_c=s\xi$ on the ray in §2.2 with $|S-s|\le R^{.8}$, $s\le S-D_0$ and $P(x_c)\ge P_*-C_0 H$. Here $C_0$ is any fixed constant. Use the three-dimensional test with $T=D_0,t_0=0$ and a nonnegative profile of integral one supported in the small ball from §2.2. By (T3) and the missing fraction, the field pairing in (T7) is $-e^{i(x_c)_3}+\mathcal E$. The far-shell alternatives hold since in a fixed small cone about $-e_3$ we have $P(v)\ge c$, and off the cone $|v+e_3|\ge c'$. In the remaining range $C_3 H<d\le R^{10}$, take $C_3$ sufficiently large depending on $C_0$. Inside that cone $P(y)-P_*\ge c''d$ so (T5) applies. Outside it the phase gradient in $t$ is separated from zero on the bump by the fixed angular gap and $D_0/d=o(1)$. On the scaled bump a directional first derivative is bounded below by $c D_0$, with the relative analytic bounds of D, §7.2, by differentiating the distance formula. The $J$ integrations (25) give $\mathcal E$, since even the crude cost $C^{J+1}((2J)!)^2$ is at most $\exp(.04J\log R+O(J))$. Variation in this finite region costs only $C e^{R^{.01}} R^{C(P_0+1)}$. We have proved
\[
                   \int_{|y-x_c|\le C_3 H}
                                      |K(y)|\,d|\beta|(y)\ge1/2 ,
                   \qquad \sup|K|\le C/D_0 .                     \tag{T9}
\]
The kernel bound is direct integration of $|x|^{-1}$ against the scaled three-dimensional bump.

We claim
\[
                              p_0>R^{-.10}.                        \tag{T10}
\]
Otherwise use $\lfloor R^{.08}\rfloor$ successive centers $x_j=s_j\xi$, $s_j=S-j A H$, with a fixed $A\ge10$ to be chosen. Their scores are at least $P_*-C_0 H$ since $P(\xi)\le R^{-.10}+C H/S$, $S|\xi-\omega_0|\le CH$ and $A R^{.08-.10}=o(1)$. Thus $C_0$ and then $C_3$ can be fixed before taking $A$ large, with only the threshold in $R$ changing. Every center gives (T9).

For each $j$ there must be a radius $r_j$ with $|r_j-s_j|\le(C_3+4)H$ such that the sphere at radius $r_j$ has area at least $R^{.94}$ in the set
\[
       \{\omega:a_*<r_j<b_*,\quad|r_j\omega-x_j|<(C_3+4)H\}.       \tag{T11}
\]
Indeed if almost all these slices had smaller area, a zero-extended $H^1$ test $g$ supported on each such slice would have
$\int |g|^2\le C R^{.94}\int |\nabla_{\rm sphere}g|^2$ in the physical sphere metric. Use a uniformly comparable planar chart on this disk of diameter $O(H)=o(r_j)$, or at each tested slice radius in place of $r_j$. For a compactly supported planar function, integration along horizontal and vertical lines gives $\int|g|^2\le\|\partial_1 g\|_1\|\partial_2 g\|_1$; the derivatives vanish almost everywhere off its support in the measure sense, so Cauchy–Schwarz gives the claim. The cutoffs used here are inside the chart. Consequently (T6) with $J$ nested cutoffs between radii $(C_3+3)H$ and $(C_3+1)H$ about $x_j$ contracts the squared mass by $C R^{.94} J^2/H^2\le C R^{-.02}$ per step, after absorption. By (T3) the initial mass costs only $\exp(C R^{.01})$. This gives $\mathcal E$ pressure variation in the ball of (T9) by D(2), contrary to (T9).

Fix $A>4(C_3+4)+10$. The radii in (T11) are pairwise separated by more than four. The corresponding angular sets are disjoint by the single radial interval. They all lie in the same disk of physical radius $C H$ at $S$ by $r_j|\omega-\xi|\le2(C_3+4)H$ and $r_j/S=1-o(1)$. Measuring all areas there would require
\[
                     \lfloor R^{.08}\rfloor R^{.94}
                                  \le C H^2=C R^{.98},
\]
which is impossible. This proves (T10). We keep (T9) at the single center $(S-10D_0)\xi$ for the final contradiction.

## 5. Local comparison after radial separation

Use the patch $S|\omega-\omega_0|\le10 R^{.59}$ and the notation of D, §8, with $X=R$ and the same choices there:
\[
\begin{array}{c|cccc}
 &T&\zeta_0&H_0=T R^{\zeta_0}&\rho\\ \hline
 u_0=|\omega_0+e_3|\ge R^{-.40}
    &R^{.86}&.015&R^{.875}&R^{-.01}\\
 u_0<R^{-.40}
    &R^{.57}&.030&R^{.600}&R^{-.11}
\end{array}
\]
In the oblique case $|\omega+e_3|\ge R^{-.40}/2$ on the patch, and in the axial case $|\omega+e_3|\le2R^{-.40}$, since $R^{.59}/S=O(R^{-.41})$. In the oblique case $P(\omega)\ge R^{-.10}/2$ by (T10). In the axial case $P(\omega)\ge1/2$. For $r'\ge S$ and angles in the patch,
\[
        P(r'\omega')-P_*\ge (r'-S)P(\omega')-C R^{.59}.
\]
Consequently
\[
 \begin{array}{c|cc}
             &r'-S\text{ at least}
                      &\text{score gain at least}\\ \hline
       \text{oblique}&R^{.75}& c(r'-S)R^{-.10}\\
       \text{axial}&R^{.595}& c(r'-S)
 \end{array}                                                        \tag{T12}
\]
uniformly, also after any fixed physical enlargement with adjusted constants at the thresholds. Both thresholds are $o(H_0)$. These replace D(27).

In all scaled disks of fixed radius in this patch the regions (T12) contribute only $\mathcal E$ to the room mass, gradient and pressure, also with fixed powers of $r'/S$ in volume integrals. Apply (T5) and cover by unit balls: at a radial distance $d'=r'-S$ the number for a unit slab is at most a fixed polynomial in $R$ and $1+d'$, since the physical width is $C\sqrt R\,r'/S$, with $r'/S\le1+C d'/R$. The distance to $x_*$ has the same kind of bound. Summation is as after (T5). This does not use any global upper bound on the room energy. The angular norm $\int|\nabla_Q w|^2dr\,dQ$ is bounded by the unscaled physical gradient integral there. Here $dQ=S^2d\omega/R$ and $\nabla_Q=(\sqrt R/S)\nabla_\omega$ as in D.

Recall the local definitions, $1\le j\le C_0J$ for any fixed $C_0$,
\[
 \begin{split}
  &\eta_j(r)=T^{-1}\eta((S-r)/T-j-3),\qquad
      A_j(\omega)=\int\eta_j(r)e^{ir}F^s(r\omega)\,dr,\\
  &m_j=\|\theta_j w\|_{L^2(dr)},\qquad
      P_j=\pi^{-1}\int e^{ir}\theta_jw\,dr,\qquad
      M_{m,j}^2=\int_{\mathbb D_m}\int_{r\ge S-jT}|w|^2\,dr\,dQ .
 \end{split}
\]
The bump $\eta$ is normalized, supported in $(0,1)$ and has the fixed derivative bounds of §3. The smooth radial $\theta_j$ rises from zero at $S-(j+1)T$ to one at $S-jT$ with $|\theta_j'|\le C/T$. The disk $\mathbb D_m$ has fixed scaled radius $m$. The notation $M_+$ increases $m,j$ by fixed constants, keeping the required enlargement inside the patch.

We verify that the following estimates from D(28)–(29) remain valid:
\[
 \begin{split}
  &\|m_j\|_{H^1_Q}+\|P_j\|_{H^1_Q}+\|m_j\|_\infty\le C M_++\mathcal E,\\
  &\|\,|P_j|-m_j/\sqrt{2\pi}\,\|_2+
        \|P_j-\theta_j(b_*)P_{j+2}\|_2
                                 \le C R^{-1/2}M_++\mathcal E,\\
  &\left|\int g(A_j+P_{j+2})\,dQ\right|
                    \le(C\rho M_++\mathcal E)\|g\|_{H^1_Q}.
 \end{split}                                                       \tag{T13}
\]
The angular test $g$ is supported in the disk and zero almost everywhere where $b_*<S-(j+1)T$. The main changes concern the distant sources, including an angular area factor in a spherical mean that cannot be bounded by a power of $R$ on the entire sphere.

### 5.1. Room norms

D(30) follows exactly from (T6) with a fixed angular enlargement and a fixed index increase, using the tail (T12) in place of D(27). The actual radial deficit on a whole active interval is controlled by comparing $\int |(rw)_r|^2=\int r^2|w_r|^2$ and $|r^2/b_*^2-1|\le C/S$ on that interval. The angular term of (T6) gives the gradient in the scaled coordinates and the radial deficit is nonnegative on every cut-off interval. This proves the first two parts of (T13) by the first-sine and Hilbert-norm calculations of D, §8.1. For the supremum argument there, the $L^2_Q$ bound of $\int_{r>2S}(r/S)^2 |w|^2 dr$ follows here by $H^1_Q$ control of the radial norm of $(r/S)w$ from the summable tail just proved, and the local $H^1$ to $L^4$ inequality. The local angular subharmonic inequality and logarithmic potential proof then apply unchanged.

### 5.2. The remote part of the radial test

For each $\omega$ in the testing disk apply (T7) at $x_c=S\omega$ with $\mathcal P t=t\omega$, $\lambda=1$ and $f(t)=\eta_j(S+t)$, accounting for the constant factor $e^{iS}$. For $v$ within $cR^{-.10}$ of $\omega$ in the oblique case, or within a small fixed $c$ of it in the axial case, $P(v)\ge c'R^{-.10}$ or $c'$ respectively. Since $P(S\omega)-P_*\ge-C R^{.59}$, the first alternative in (T7) holds for $d>R^{10}$. The other directions have $1-v\cdot\omega=|v-\omega|^2/2$ at least $c''R^{-.20}$. Hence (T7) applies uniformly.

For $H_0\le d=|y-S\omega|\le R^{10}$ use the same cones. The gain in the first cone is at least $c d R^{-.10}$ for the oblique case since $.875-.10>.59$. In the axial cone the gain is at least $c d$ since $.600>.59$. Thus (T5) discards these terms. In the other directions, $|t|/d\le C JT/H_0=o(1)$ on the averaging support. The new direction $n=(d v-t\omega)/|d v-t\omega|$ satisfies
\[
                 1-n\cdot\omega\ge c'(1-v\cdot\omega).
\]
For $v\cdot\omega\le1/2$ this is direct; otherwise use the transverse component $d\sqrt{1-(v\cdot\omega)^2}/|dv-t\omega|$. Writing $d_1=|y-r\omega|$, the derivative $D_1=1-n\cdot\omega$ of the phase $r+d_1$ obeys $D_1'=D_1(1+n\cdot\omega)/d_1$. As in D, §8.2, the analytic distance formula gives derivative estimates on scale $d$ relative to $D_1$ itself. Thus the nonstationarity on scale $T$ is at least $c T R^{-.20}$, and the $J$ integrations in D(25) give $\mathcal E$. This is before pairing with the pressure, whose variation in the finite range costs at most $C e^{R^{.01}}R^{C(P_0+1)}$ by (T3). We may discard the entire range $d>H_0$ with this error, also if bounded source cutoffs are inserted **in the range $d\le R^{10}$**. The part $d>R^{10}$ used (T7) itself, with no alteration to the compact test after filtering except the justified restoration there.

As in D use a cutoff $\chi(r')$ equal to one for $|r'-S|\le H_0$, zero outside $2H_0$, multiplied by a lower cutoff one for $r'\ge S-(j+6)T$ and zero below $S-(j+7)T$. In the lower discarded band $r'<S-(j+6)T$, $d_1\ge2T$ and $D_1\ge1$, so D(25) again gives $\mathcal E$. We take **also**
\[
                       v_0=S|\omega-\omega'|\le10H_0              \tag{T14}
\]
in the retained kernel, where $y=r'\omega'$. In fact when $d\le H_0$, $r'\sim S$ and $v_0\le 2H_0$ by the distance identity. Conversely the cutoff band with (T14) has $d\le C H_0<R^{10}$. All retained and transition regions of this representation thus have only polynomial physical diameter and lie within a polynomial distance of $x_*$. This applies for each $\omega$ before integrating against $g$ with $\|g\|_{H^1_Q}=1$, which has bounded $L^1_Q$ norm on the fixed disk.

### 5.3. A truncated spherical mean

On (T14) the kernel
\[
              K_j(\omega,y)=\int\eta_j(r)
                         \frac{e^{i(r+|r\omega-y|)}}{4\pi |r\omega-y|}\,dr
\]
satisfies D(31) with exactly its proof on $v_0\le10H_0$. In particular its nonnegative majorant $k_0$ up to $\mathcal E$ has support radius $\sqrt T R^{\zeta_0+.025}=o(\sqrt R)$, and
\[
        \int v^{1+i} k_0(v)\,dv
           \le C T^{i/2}R^{(2+i)\zeta_0}(\log R)^2,\quad i=0,1 .
\]
The nonstationary part uses a parameter at least $c R^{.05}$ past the support, beating the $J$-step factorial loss $.04$ in the exponent. In using the difference majorant of D, §8.3, we integrate only over (T14). Its $r'^2d\omega$ area at fixed $\omega'$ is at most $C H_0^2$, so the error $\mathcal E$ costs only a fixed power of $R$ there. Also $r'^2\int |g|\,d\omega\le C R$ for normalized $g$ in the cutoff band. Hence the error is $\mathcal E(1+|g(\omega')|)$ supported in a polynomial-size angular enlargement in physical length. The term without $|g|$ now costs at most a polynomial times $e^{R^{.01}}$ in variation by (T3); the term with $|g|$ uses D(33). There is no factor $S^2$ multiplying a uniform error over the complete sphere.

For the constant part the exact change of variables in D, §8.3, with this truncation gives
\[
 r'^2\int_{\{v_0\le10H_0\}} K_j\,d\omega
       =\int\eta_j(r)e^{ir}\frac{r'}{2ir}
                   \left(e^{iD_c(r)}-e^{i|r-r'|}\right)dr,\quad
       D_c(r)^2=(r-r')^2+100H_0^2 rr'/S^2 .
\]
Here $|r-r'|\le(2+o(1))H_0$ and $r,r'\sim S$ throughout the radial integration. More precisely the ratios to $S$ tend to one uniformly. Thus $D_c\ge (10-o(1))H_0$, $1+D_c'\ge1/2$ and $|D_c''|\le C/H_0$. One integration by parts makes the upper endpoint term $O(T^{-1})$. The lower endpoint is the same as in D. The result is
\[
                       \frac i2 e^{ir'}\int_{r<r'}\eta_j(r)\,dr
                                   +O(H_0/S+T^{-1}).
\]
Only the angular cutoff of the outer endpoint changed; the sign and cumulative integral are unaltered.

Now D(32) follows with its rotation proof since the radial majorant and chordal cutoff are invariant under simultaneous rotations. D(33) uses only the local bounds of §5.1, the pressure inequality, the lower cutoff and the interval length. This proves D(34) with the exponents of its table. In particular $R^{3\zeta_0}\sqrt{T/R}$ has powers $-.025,-.125$ respectively and $H_0/S$ costs at most powers $-.125,-.400$, better than the required $-.01,-.11$. In the conormal extraction D, §8.4, the rapidly small upper tail is justified by (T12) on $r'>S+H_0/2$ and on whole intervals meeting this set with margins of four. For tails paired with $|g|$, D(2) uses the same local gradient bound from (T5) and (T12), without an unavailable pointwise bound for $g$. The quotient estimates D(35) are unchanged. In particular use the enlarged denominator norm as in D to dominate raw errors before division. The signed upper derivative still contributes $-2i P_{j+2}$ after radial testing against $e^{ir}$. This proves the last part of (T13).

## 6. Propagation along the fixed transverse direction

The steps of D, §9, now apply with two geometric changes. We give the margins and the final contradiction. Where $m_j>0$, the averaging interval lies inside $O$, so D(37) gives $A_j=\mathcal E$ in the oblique case and $A_j=-e^{i\Phi}+O(R^{-.22})$, $\Phi=S(1+\omega_3)$, $|\nabla_Q\Phi|\le C R^{.10}$ in the axial case. Indeed the oblique parameter $T(1+\omega_3)$ is at least $c R^{.06}$ and in the axial case $(j+4)T|\omega+e_3|^2\le C R^{-.22}$. These estimates use the patch radii stated here, not closeness to a displaced pole.

Test (T13) with $\zeta^2\bar P_j$ for a fixed disk taper $\zeta$ to obtain D(38):
\[
       M_{m,j}^2\le
         \begin{cases}
         C R^{-.01}M_+^2+\mathcal E&\text{oblique},\\
         C_m+C R^{-.11}M_+^2+\mathcal E&\text{axial}.
         \end{cases}
\]
This uses $\Re(\bar P_j P_{j+2})$ integrated with the taper, the nonnegativity of $\theta_j(1-\theta_j)$ in the replacement of (T13) and absorption of half the leading square in the axial case. Iterating with the supremum of squared unit disk norms, the fixed enlargements cost only $O(R^{.51})$ in physical angular distance and $O(J)$ indices. The terminal squared norm costs $\exp(C R^{.01})$ by (T3) on slabs up to (T12), with their upper tails controlled by (T5). The last multiplier is at most $(C R^{-.01})^J$. The additive errors sum geometrically. We obtain $\mathcal E$ in the oblique case and bounded norms in the axial case on the patch of size $8R^{.59}$. The same bounds apply to $m_j,|P_j|$ in supremum by (T13).

In the axial case work in stereographic coordinates centered at $-e_3$ with first coordinate increasing in the $e_1$ direction and with metric factor one at the pole. The factor is uniformly $1+o(1)$ on this patch. The proof of D(39)–(41) for squares of side four in the scaled coordinates uses only the preceding bounds and (T13). Specifically the test $\zeta\min(1,m_j/\delta)\overline{(P_{j+2}-e^{i\Phi})}$ has norm $\le C R^{.10}/\delta$, so $\{m_j>\delta,\ m_{j+2}\le\sqrt{2\pi}/2\}$ has uniformly vanishing area for each fixed $\delta>0$. With $n=m_j$, $m=m_{j+2}$, $c_*=\sqrt{2\pi}$ and $s_1=n^2/\max(m,c_*/8)^2$, the derivative on $m>c_*/4$ is bounded by $C(Tm)^{-1}\|\nabla_Q w\|_{L^2(r\ge S-(j+3)T)}$ because the ratio on $n>0$ averages $\theta_j^2$ over a length at most four. The local angular energy bound D(30) has been verified in §5.1. Thus the horizontal and vertical line argument of D(41) propagates a fixed positive area above $m\ge c_*/2,\ s_1\ge v_0>0$ from any starting square to an adjacent one, with loss $C/T$ only in the ratio threshold. This argument never needs a label symmetry.

If $M_{m,j}$ failed to tend uniformly to zero in fixed disks centered within $2R^{.53}$ of the winner, such a starting square would exist there up to a fixed enlargement by the uniform supremum and the small exceptional areas. Move the square now in the **positive first coordinate**, a total scaled distance $R^{.585}/\sqrt R$. The chain takes $O(R^{.085})=o(T)$ steps, with no change of $j$, and lies in the patch where the bounds were proved. Thus the threshold stays at least $v_0/2$. Near $-e_3$ the derivative of $P(\omega)=-\omega_3+\omega_1/2$ in the first stereographic coordinate of the unit sphere is $1/2+o(1)$, including if the chain crosses the pole. Hence on the final square
\[
             S(P(\omega)-p_0)\ge c R^{.585}.
\]
The initial offset costs $O(R^{.53})$ and the square diameter $O(\sqrt R)$ in these physical units. For $r\ge S-(j+3)T$ the score gain is at least $c' R^{.585}+c'(r-S)_+$ since $(j+3)T=O(R^{.58})$ and $P(\omega)\ge1/2$. Applying (T5) and summing as in (T12) makes the entire final slab norm $\mathcal E$, contrary to the propagated area. This proves the uniform small norms, including at all indices up to any fixed multiple of $J$ with the indicated enlargements.

Finally as in D, §9.2, $m_{j+2},|P_{j+2}|=o(1)$ locally in supremum. The test $\zeta m_j e^{-i\Phi}$ in (T13) has norm at most $C R^{.10}(M_++\mathcal E)$. The negative real part on the left before absolute value controls $\frac12\int\zeta m_j$, hence a fixed multiple of $M_{1,j}^2$ by the uniform supremum. Thus $M_{1,j}^2\le C R^{-.01}M_+^2+\mathcal E$. Another $J$-step iteration gives $\mathcal E$ for the first slab on the patch of physical angular size $R^{.525}$, as already obtained for the oblique case.

The pressure ball of (T9) centered at $(S-10D_0)\xi$ has radius $C_3 H$, so with fixed margins it fits in this patch and in the slab $r\ge S-T$ for either case. Conversion to physical volume costs only a fixed power of $R$ since $r/S=1+o(1)$ in this ball and $dx=R(r/S)^2dr\,dQ$. D(2) gives $\mathcal E$ variation there, contradicting (T9). This proves the violation of (T2), and (T1).

The dependencies on D are on its explicit mathematical inequalities and proofs. No verdict on that manuscript is used here. The local result concerns true equal pairs; neither approximate equality nor a large but prescribed auxiliary field gives the pressure identities, the one-interval energy inequality and the coefficient-one interior test used together above.

## 7. Two improvements to the dependency and to the growth conclusion

### 7.1. A way to start with only the first concentration scale

The use of the second pass of D for (12) is dispensable. Here is a separate bootstrap, retaining the local calculations of D(25), (28)–(41) but **not** the global exclusion of D(19). It follows the preliminary scale observation also used in [pressure-back-allradial.md](pressure-back-allradial.md).

First work with $X=\sqrt R$ in D(11)–(14). Indeed $\mathcal V_*\ge cR$ by D, §3, so (11) holds with this $X$. Run §§2–6 above replacing every **estimation scale** $R$ by $X$. The plane, the material pair, the value of $W$ and $\lambda_0=\pi^2/W^2=1-1/R$ are unchanged. The initial angular input is (12), (14) at this $X$. In (T6) the right-hand coefficient $1/R$ is bounded above by $1/X$, while the left radial coefficient remains $\lambda_0$. The variation $W-\pi=O(1/R)$ is also $O(1/X)$. These are all occurrences of the true spectral parameter in the local estimates. This proves (T1) first with exponent $X^{.01}$.

To return to the full scale, $M=\int |u|^2dr\,d\omega\le2N$ by D, §4. The local mean inequality for the zero-extended room gives $\sup|w|\le C\sqrt N$ (use the harmonic lift on the room or a weak zero-trace test). By D(12), $\mathcal V\le C N$. The interval bound and Hölder give $\int_{\rm room}|x|^{-1}dx\le C\mathcal V^{1/3}$ exactly as in the calculation for D(20). Hence D(2) with a cutoff one on the source yields $\|\beta\|_{\rm TV}\le C N^{2/3}$, and D(1),(3) give $\sup|F^s|\le C(\sqrt N+N^{2/3})$. Each total in its exterior is either a room value or the common total. Thus the first-scale amplitude estimate implies $N\ge \exp(c R^{.005})$ for large $R$. This verifies D(11) at $X=R$. Now D(12),(14) at the full scale hold without using D, §10, and §§2–6 here prove the claimed (T1) and (T2).

### 7.2. A distance exponent growing with the gap parameter

There is in fact a numerical $\delta_*>0$ such that, at every winning point of §2, for large $R$ at least one total satisfies
\[
                  |U_{D'}(x)|>
                        (R+|x-x_*|)^{\delta_* R^{.01}}
                          \quad\text{at some }x\in G_{D'}.          \tag{T15}
\]
This gives a lower bound $c\exp(\delta_* R^{.01}\log R)$ on the largest local norm in (T1). The proof does not require an explicit value of $\delta_*$.

Otherwise take a sequence $R\to\infty$ and winning points for which both totals satisfy the reversed weak inequality with exponent $B_R=o(J)$, $B_R\ge1$. In (T3) and thereafter the cost is now bounded by $C^{1+B_R}(R+|y-x_*|)^{B_R}$, also for unit-ball pressure. In regions at distance bounded by a fixed power of $R$ this is $\exp(o(J\log R))$, absorbed by every $\mathcal E$ estimate. In (T5) replace the initial factor by $C^{1+B_R}(R+|y-x_*|+D)^{B_R}$. The dyadic shell sums there and in (T12) retain decay by a fixed positive fraction of $J$ in the shell index, since $B_R=o(J)$. All terminal disk norms in the repeated comparisons cost only $\exp(o(J\log R))$. The contractions with fixed multipliers $C R^{-.01}$ to the power $J$ still dominate these norms. There is no factor $\exp(o(J\log R))$ inserted in each contraction.

The only Fourier detail not immediate from the preceding fixed-power argument is the first bound in (T8) with a growing spatial weight. In its proof keep first the bound on $\|\tilde f-f\|_1=\mathcal E$ with **fixed** constants by the same cutoff and $J$ integrations. On $|t|\le R^4$ this suffices after multiplication by any $(R^2+|t|)^{B_R}C^{1+B_R}$. On the complement use the second bound of (T8), also valid for $f$, so that the weighted integral is at most
\[
             C^{1+B_R}(R^4)^{B_R-J}(C R)^J=\mathcal E.
\]
This verifies the replacement and restoration for the field and the sources through $R^{10}$. At greater distances in §3.2, the polynomial shell factor is at most $C^{1+B_R}D^{O(1)+B_R}$ by the unit-ball cover and $D\ge R^{10}$. Multiplication by $(C R/\sqrt D)^J$ is still summably $\mathcal E$. The rest of the proof is unchanged. This contradiction proves (T15).

For example if in addition the maximum radius is $L$, then for large $R$ the violating point in (T15) may be taken within $(1+L)^{C R^{-.01}}$ of the supporting point. Indeed the preceding bound by $N$ and $N\lesssim\mathcal V\lesssim L^3$ from D(12) yield $\max\sup |U_{D'}|\le C(1+L)^2$. Compare logarithms in (T15). This localization still allows very large absolute distances and amplitudes when the radius itself grows sufficiently fast.

### 7.3. A stronger distance weight and localization to a power of the logarithm

The distance in the last consequence can be reduced further. In fact for some numerical $c_*>0$ one has at every support as above
\[
   \exists D'\in\{A,B\},\ x\in G_{D'}:\qquad
   \log |U_{D'}(x)|>
           c_* R^{.01}\log R+\left(\frac{|x-x_*|}{R^2}\right)^{.15}.
                                                                    \tag{T16}
\]
In particular,
\[
                           |x-x_*|\le C R^2(\log(2+L))^{20/3} .     \tag{T17}
\]
This uses the same upper bound $C(1+L)^2$ as above. This conclusion concerns the position of at least one large physical response for each support; it is not a pointwise pressure lower bound on that wall patch itself.

For the proof assume failure along a sequence with the first summand on the right of (T16) replaced by $o(J\log R)$. Thus for the purposes of (T3), including its local pressure bounds, the growth allowed at $y$ is
\[
            C\exp\left(o(J\log R)+C(|y-x_*|/R^2)^{.15}\right).
                                                                    \tag{T18}
\]
The fixed constant $C$ in the distance term may be increased a finite number of times. Replace the splitting radius $R^{10}$ in §3, §4 and §5 by $R^2$. The statements involving this radius still have all the needed geometric slack: the centers are within $O(R)$ of $x_*$, $J T\le R^{.87}$, the retained cutoffs have physical size at most $C R^{.875}$ and every finite range of diameter $O(R^2)$ costs only $\exp(o(J\log R))$. This change requires checks for the upper cone tails and the discarded frequency tails. We give them here.

**Upper cone and radial tails.** When $d>R^2$ and the score excess at a source is at least $a d R^{-.10}$, in the proof of (T5) take $\lfloor d^{.20}\rfloor$ nested cutoffs in place of $J$. The contraction ratio for the norm is at most
\[
             C d^{.20} R^{.47+.10}/d
                                      \le C d^{-.515}.
\]
The initial mass cost involves (T18) and a polynomial in $d$, so after integration on dyadic shells the terms are bounded by $\exp(-c d^{.20}\log d)$ up to a constant. This also applies to the sums in (T12) with $d'=r'-S>R^2$ since $|y-x_*|\le C d'$ there. For smaller distances use (T5) with the original $J$ and the allowed local amplification in (T18). In particular all tail norms and the required kernel singularity estimates remain controlled.

**Filtered tests.** Keep the same cutoff radius $\delta=c'R^{-.20}$ in frequency. The proof of (T8) gives for every positive integer $n$, with a constant independent of $n$,
\[
                 \int |t|^n |\tilde f(t)|\,dt
                       \le [C(JT+n^2R^{.20})]^n .                  \tag{T19}
\]
Indeed take the absolute convolution and use the absolute moment of the rescaled cutoff, bounded by $(C n^2/\delta)^n$ by its stretched exponential spatial decay. Also, outside $|t|\ge R^2$ the filtered bump itself is bounded by $C e^{-c(\delta |t|)^{1/2}}$ by convolving that decay with the original compact profile. This beats the weight $\exp(C(|t|/R^2)^{.15})$, including after integration, since $\delta |t|\gtrsim |t|^{.9}$ there. On $|t|\le R^2$ use the original $L^1$ error (T8). Hence the replacement against the physical field and the restoration for sources of distance $\le R^2$ are valid with $\mathcal E$ errors.

**Remaining source shells.** Take a shell $d\asymp D\ge R^2$. For $|t|\ge c_2\sqrt D$, the absolute potential of this whole shell, including the Newton singularity, is bounded uniformly in sampled $t$ by a fixed power of $D$ times
\[
                  \exp(o(J\log R)+C(D/R^2)^{.15})
\]
by (T18) and the unit-ball cover. Use (T19) with $n=\lfloor D^{.17}\rfloor$. In the estimates for this shell in §3.2 replace all Taylor and moment orders $J$ by this $n$. The relevant ratio is
\[
           \frac{C(JT+n^2R^{.20})}{\sqrt D}
                         \le C(D^{.435}+D^{.44})/\sqrt D
                         \le C' D^{-.06}.                          \tag{T20}
\]
Thus the restored tails and the Taylor remainder in the nonstationary angular range, including all order-dependent exponential constants from Cauchy estimates, cost at most $\exp(-c D^{.17}\log D)$ after the shell variation factor above. Polynomial terms through order $n-1$ still vanish identically under the exact frequency cutoff. The other angular range has the upper cone estimate just proved. Summing from $D=R^2$ to infinity costs $\mathcal E$. This proves (T7) with the new splitting distance.

All later estimates on bounded windows and the two local iterations use only a fixed number of positive powers of errors and terminal costs $\exp(o(J\log R))$. Therefore the same packing and comparison give the final contradiction, proving (T16). In particular, since $\log(2+L)\ge c R^{.01}$ follows already from (T1) and the polynomial global bound, the right side of (T17) is at most a fixed power of $\log(2+L)$.
