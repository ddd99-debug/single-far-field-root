Work at wave number one with the sole incident plane $e^{iz}$ of coefficient one in $\mathbb R^3$. A material is a nonempty bounded path-connected open set, with compact connected one-sided smoothly embedded ($C^\infty$) complete boundary and connected exterior $G_D=\mathbb R^3\setminus\bar D$. Write $U_D$ for its total Helmholtz field, zero on the whole boundary, with Sommerfeld outgoing scattered part of leading term $e^{ir}F_D(\widehat X)/(4\pi r)$. Use $M(x,y,z)=(-x,y,z)$ and a material $A$ with $B=MA$. Suppose there is a single transverse right-angle seam $\Gamma\subset\{x=0\}$, a smooth closed curve. The envelope $O=\mathrm{int}\,\overline{A\cup B}$ has connected exterior $E$, the whole common fluid. The connected chamber $Q=B\setminus\bar A\subset\{x<0\}$ has faces $\Sigma=\partial B\cap G_A\cap\partial E$ and $I=\partial A\cap B$, smooth up to their common edge $\Gamma$. The exposed faces $\Sigma,M\Sigma$ with that edge form $\partial O$, and $I,M\Sigma$ with that edge form $\partial A$. Use the ordinary transverse sectors, so both $E$ and $Q$ have angle $\pi/2$ there. Assume $Q$ nonempty.

Let $Z$ be the sound-soft total on $E$ for that same incidence, $\nu$ the outer normal of $Q$ and $g=(\Re q,\Im q)^t$ for $q=\partial_\nu Z$ from $E$ on $\Sigma$. Assume $\Sigma$ connected and the seam circular. Work on the stated scaled geometry and with the analytic and real bounds **as assumptions**, without any need to verify that particular separate constructions labelled U, Y or V have them. No original incidence replacement is permitted. Prove HC1–8 and HD1–6 under these hypotheses, including the shifted angular estimates, real costs, existence and approximation claims. Any reference to other chapters (e.g. to YC) is for context only, prove or check the mathematics needed here. Check propagation through the right angle and the conclusions about a true physical match. No construction of a match is claimed.
# Angular and meridional costs paid solely by the buried wall

## HC1. Fixed envelope and the readings

This result concerns the old physical discrepancies in the critical-density test YC. It is a necessary cost estimate. It supplies neither a paid interpolation procedure nor an assertion of physical matching. The two extra issues are simultaneous complex variation in the two face coordinates and the removal of all independent frame and spectral costs on the right. The angular rate obtained below reaches every fixed rate below one for the positive profiles of V. A narrow analytic positive profile gives the rate indicated in HC2.

Use the one-room reflected right-angle geometry with the sole incident wave of coefficient one. Fix the envelope $O$, including the connected open test face $\Sigma$. Scale lengths by the seam radius $b$, so the radius is one, the wave number is $b$, and the incident field in these coordinates is $e^{ibz_{\rm phys}}$. Put
$$
 \rho e^{i\theta}=z_{\rm phys}+iy_{\rm phys},\qquad
 u=(\rho-1-x)/\sqrt2,\qquad a=(\rho-1+x)/\sqrt2.
$$
In a seam collar $\Sigma$ has $a=H(u,\theta)$, $u>0$. The wall of $A$ there is $u=B(a,\theta)$ where $B(a,\theta)=H(a,\theta)$ for $a>0$. Assume $H=O(u^3)$, and use the physical parameter $s=u$ or a fixed positive reading chart
$$
          (u,a)=(U(s,\theta),A_+(s,\theta)),\quad
          U-s=O(s^3),\qquad A_+=H(U,\theta).
$$
The real functions are smooth up to the rim. All derivatives of the signed $B$ at zero are prescribed by the positive arm. No continuation of $B$ on the buried part is assumed.

Let $Z$ be the actual total for $O$ on the exterior $E$. For the connected bounded room $Q$ with faces $I,\Sigma$ use any real pair $v=(v_1,v_2)$ of Dirichlet solutions of $(\Delta+b^2)v=0$ there. Do not impose a norm, a basis, a spectral gap or even a bound on the multiplicity. Let $p_Q,p_E$ be the normal derivatives of $v,(\Re Z,\Im Z)$ on $\Sigma$ in the same direction into $E$. Use
$$
          F(s,\theta)=\frac{p_Q-p_E}{2s}.                        \tag{HC.1}
$$
One may multiply by the same nonvanishing analytic scalar on the face, in particular $\sqrt{\rho}$, and by a fixed nonsingular real matrix as in the Y reading. For this option the scalar and its inverse have the same bounded analytic charts and finite Taylor estimates used below. Each endpoint under consideration has ordinary smooth fields up to the corner on the two sides and $p_Q-p_E$ flat there. These conditions hold for the all-order solutions of U and Y by their actual field expansions. They also hold at a genuine match by smoothness up to the complete wall of $A$.

Work on any compact smooth family of buried walls in the fixed-envelope setting. We specify the compactness meant here. Use smooth fixed graph charts with the same complete rim, common collars and smooth controlled identifications of rooms, compact in all smooth norms with limits in the same legal setting. In a single graph neighborhood write $h$ for the buried graph data, including $B$ on the negative arm. Use the norm
$$
                    L_m(h,\tilde h)=\|h-\tilde h\|_{C^m}
$$
over these real buried charts. The identifications can be chosen with difference of order $j$ controlled by $C_j L_{j+1}$. Near the rim use the actual quadrant chart in HC4. Elsewhere one extends the normal displacements by a smooth transverse cutoff, interpolating to this chart in the collar. Equivalently use these controlled identifications in defining the compact family. The estimates apply locally in any such graph neighborhood, with uniform constants on a finite cover. No uniformity across a collapsing passage, a change of envelope or a failure of the indicated compactness is claimed.

## HC2. Bounds on new readings and a test from the starting readings

On the fixed collar assume the two positive chart functions $U-s,A_+$ are holomorphic on
$$
             \Re s>D_*|s|^2,\qquad |\Im\theta|<c_*\Re s
$$
near $s=0$, of order $O(|s|^3)$ there. On slightly smaller regions assume the ordinary Taylor estimates to each finite order, allowing any finite number of differentiated estimates. More precisely, for real angles the remainders after degree $N$ in $s$ are $O_N(|s|^{N+1})$, also with any fixed number of real angular derivatives. On the complex region we use the resulting simultaneous Taylor estimates about $(0,\theta_{\rm real})$ in $s,\theta-\theta_{\rm real}$. They follow on smaller regions by Taylor expansion first in the imaginary angular increment when all the fixed angular derivatives are bounded there, as we require. More terms may be taken first for $s$ derivatives by Cauchy estimates on disks of radius $c|s|^2$. V gives these hypotheses for every fixed $c_*>0$ by its wider sector and angular width of order $\sqrt{|s|}$. Indeed, for any fixed angular derivative its growth on that wider sector at real angles is at most polynomial by Cauchy. Subtract a long Taylor polynomial and apply the two-constants estimate on fixed annular sectors using the real remainder, as in YC3. This gives arbitrary powers on a sector still wider than a half-plane. On the smaller angular regions the same follows by angular Taylor expansion. In this last step one can use the wider strip to bound the angular derivative of order $j$ by $C_j |s|^{2-j/2}$ before multiplying by the angular increment to power $j$. For the new terms of Y the fixed smaller positive rates with the Y19 finite weighted bounds give the indicated hypotheses. The theorem below uses only finitely many of the stated orders for each fixed estimate.

Fix
$$
              0<\lambda<\min(1,c_*).
$$
For all sufficiently large $D$ let $\mathcal D_D=\{\Re s>D|s|^2\}$. For the readings at distinct $0<R_j<1/(4D)$ set
$$
  x_j=1/R_j-D,\qquad
  B_{j-1}(w)=\prod_{i<j}\frac{w-x_i}{w+x_i},\qquad
  b_j(D)=|B_{j-1}(x_j)|,\qquad
  \|f\|_{\nu}^2=\sum_{n\in\mathbb Z} e^{2\nu|n|}|f_n|^2 .
$$
All angular norms use both components. The same $D$ works for every finite order below.

**New reading.** For any fixed integer $q\ge0$ there are a finite $m$ and $C$ independent of the list, of its length and of the choice of modes such that
$$
 \begin{split}
   \|F(R_j)\|_{\lambda R_j}
     &\le C R_j^q b_j(D)
       &&\text{if } F(R_i)=0\text{ for }i<j,\\
   \|\Delta F(R_j)\|_{\lambda R_j}
     &\le C R_j^q b_j(D)\, L_m(h,\tilde h)
       &&\text{if } \Delta F(R_i)=0\text{ for }i<j.              \tag{HC.2}
 \end{split}
$$
Here $\Delta$ denotes a difference of endpoints, with the same $Z$ in both tests. The earlier equalities are on entire angular curves. In particular the old residual canceled in an actual step is bounded by the second line using the entire *buried* step alone. No corresponding spectral correction term is charged. For a V member one may take any $\lambda<1$. For any $d<\lambda$ this controls the norm of Y at $\chi(R_j)=dR_j+\sigma(R_j)$ after taking the radii small enough, since $\sigma$ is flat. Thus the estimate controls the full angular data, including indices far above $1/R_j$.

**Cumulative test.** There are two Hilbert-space valued readings to form at each $R_i$ from the given data,
$$
        G^\pm_i= R_i^{-q-1}\,F(R_i,\theta\pm i\lambda R_i).
$$
The fixed Hilbert space is the pair of these outputs in angular $L^2$ with normalized arc measure. The angular shifts are computed by Fourier coefficients. Define
$$
 e_j(w)=\frac{\sqrt{2x_j}}{w+x_j}B_{j-1}(w),\qquad
 c_j(F)=\frac{G_j-\sum_{l<j} e_l(x_j)c_l(F)}{e_j(x_j)}.           \tag{HC.3}
$$
Both signs are kept together. For any $N$,
$$
 \left(\sum_{j=1}^N\|c_j(F)-c_j(\tilde F)\|^2\right)^{1/2}
                   \le C L_m(h,\tilde h).                         \tag{HC.4}
$$
In particular if the final wall solves the first $N$ readings, the left side uses only the *starting* readings, with all $c_j(\tilde F)=0$. This bounds below the displacement to any such wall in the family, with no assumption on intervening steps. A true completion must pay this bound for every list. For $\sum R_j=\infty$ the infinite square sum equals a full Hardy norm specified in HC7. The constants in the test need not be known sharply. One also has for any successive endpoints $F^i$ satisfying the first $i$ readings,
$$
 \left(\sum_{j=1}^{N}
       \frac{2x_j\,\|F^{j-1}(R_j)\|_{\lambda R_j}^2}
                 {R_j^{2q+2} b_j(D)^2}\right)^{1/2}
       \le C\left(1+\sum_{i=1}^{N-1}L_m(h^{i-1},h^i)\right).       \tag{HC.5}
$$
The estimates are conditional on the all-order physical endpoints. They do not model the pressure by independently assignable channels.

# Testing old physical readings by flat defects on the buried face alone

## HD1. Definition and conclusions

Use the fixed positive geometry and scaled notation of HC1–HC2 in [flow-hardy.md](flow-hardy.md). Keep the actual exterior total $Z$ of the sole incident plane. We give a method of bounding the **individual old discrepancy**, including its Blaschke normalization and angular shifts, by real functions on the buried side alone. A singular Cauchy continuation has to be allowed to give infinite cost. The test does not assume that continuation is possible.

Choose a nonempty ball $V$ with closure in the distant exterior. Use finite real sums of
$$
                 K_y(X)=\frac{\cos(b|X-y|)}{4\pi |X-y|},
                             \qquad y\in V ,
$$
in each of the two components. These are comparison functions, never added to the incident wave. Call a sequence $W_j$ of pairs of such sums admissible for the **positive data** if
$$
      W_j\longrightarrow0,\qquad
      \partial_\nu W_j\longrightarrow p_E
                  \quad\text{in }C^\infty(\bar\Sigma).             \tag{HD.1}
$$
Here $p_E$ is the original pair of pressures before optional multiplication in HC1. Only the positive data are used for this approximation. Such sequences always exist when the positive pressure is smooth as assumed here.

For a candidate buried face $I$ write $d_j=W_j|_{\bar I}$. Every fixed jet of $d_j$ at the entire rim tends to zero, including with angular derivatives. One can subtract smooth $b_j^-$ on $\bar I$, tending to zero in every fixed real smooth norm, so that
$$
                         d_j^- = d_j-b_j^-
$$
is flat along the full rim, in every order. This operation is only a definition of the measured defect. It does not alter $W_j$ or either boundary value in (HD.1). For integers $m\ge1$ define
$$
         \mathfrak B_m(I)=
          \inf_{\text{sequences satisfying (HD.1)}}
              \liminf_{j\to\infty}\|d_j^-\|_{C^m(\bar I)} .        \tag{HD.2}
$$
Use the usual maximum of coordinate derivative suprema in fixed charts. The infimum is unchanged by using $d_j$ itself. This is a family of real buried costs defined without the chamber eigenmodes.

The following conclusions hold.

* Under just the positive smoothness and real geometry assumptions, $\mathfrak B_1(I)=0$ holds exactly at a true physical mirror match. If all $\mathfrak B_m(I)$ are finite, the actual Cauchy data of $Z$ on $\Sigma$ have a unique smooth Helmholtz continuation $W$ through the whole closed room, in the sense of a solution smooth up to its faces. In this case $\mathfrak B_m(I)=\|W|_I\|_{C^m}$ for every $m\ge1$. Conversely such a continuation suffices for all these costs to be finite. In its absence, for some finite $m$ **every** sequence (HD.1) has buried norm tending to infinity. The continuation need not vanish on $I$.
* Now use an actual all-order endpoint as in HC1, including both real chamber fields and the full seam equations. For each fixed $\lambda,D,q$ as in HC2 there are a finite $m$ and $C$ uniform on the compact buried family such that
$$
 \begin{split}
  \sup_{\substack{s\in\mathcal D_D\\ |\Im\vartheta|\le\lambda\Re s}}
       |s|^{-q-2}|F(s,\vartheta)|
      &\le C\mathfrak B_m(I),\\
  \left(\sum_{j=1}^{N}\|c_j(F)\|^2\right)^{1/2}
      &\le C\mathfrak B_m(I),\\
  \frac{\|F(R_j)\|_{\lambda R_j}}{R_j^q b_j(D)}
      &\le C\mathfrak B_m(I)
            \qquad\text{if }F(R_i)=0\text{ for }i<j .             \tag{HD.3}
 \end{split}
$$
Here $j$ in the pressure list is unrelated to the approximation sequence. The pressure $F$ and the coefficients $c_j$ are formed from the **physical** pair and the actual chamber modes, never from the comparison fields. The last two bounds have constants independent of the entire finite list. The same bounds hold using the liminf for any one prescribed admissible sequence. This last version allows a sequence depending on $O$ alone for simultaneous tests on different buried faces.
* For any $m\ge1$ and on the same class of all-order endpoints there is also the direct real estimate, with some finite $M$,
$$
                 \|F\|_{C^m(\text{real collar})}
                          \le C_m\mathfrak B_M(I).                 \tag{HD.4}
$$
On the rest of the face use the unscaled pressure difference. These estimates involve no bound on an auxiliary incident spectrum and no selection of an isolated group of eigenvalues.

