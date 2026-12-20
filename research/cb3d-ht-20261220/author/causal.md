# Does the full complex column of one prescribed plane determine all legal three-dimensional sound-soft materials?

## Restoring the missing sign in the ordered pressure estimate

The negative example in [ordered-pressure.md](ordered-pressure.md) uses the small imaginary part of a **compact** one-sided sampler. Here is an exact one-sided sign correction, followed by the obstruction to localizing it at the high-amplitude site of [tilted-integrated.md](tilted-integrated.md) (42). Use the same outward orientation for the last coordinate, $k=1$ and $G(X)=e^{i|X|}/(4\pi |X|)$. The field in this note is $B=G*\beta$, equal to $-F^s$ for the true upper pressure.

### 1. A sampler with a nonnegative real multiplier on the propagating band

Write the frequency as $(\xi,\zeta)\in\mathbb R^2\times\mathbb R$, dual to $(x,z)$. Use $\widehat f(\xi,\zeta)=\int e^{-i(x\cdot\xi+z\zeta)} f(x,z)\,dx\,dz$. Let $\rho\ge0$ be smooth and compactly supported in $1<q<\infty$, with
\[
           \int\frac{\rho(q)}{q-1}\,dq=1.
\]
Put
\[
        a(t)=i\mathbf1_{t>0}\int \rho(q)e^{-iqt}\,dq,\qquad
        (AB)(x,z)=\int_0^\infty a(t)B(x,z-t)\,dt .
\]
This preserves $e^{-iz}$ exactly. It has the multiplier
\[
        m(\zeta)=\int_0^\infty a(t)e^{-i\zeta t}\,dt
          ={\rm pv}\int\frac{\rho(q)}{q+\zeta}\,dq+i\pi\rho(-\zeta)
\]
by inserting $e^{-\alpha t}$ and sending $\alpha\downarrow0$. In particular $m(-1)=1$ and $m>0$ everywhere on the real band $[-1,1]$.

For every complex smooth compactly supported volume density, and also for finite bounded densities on compact piecewise smooth Lipschitz graph panels (in particular the bounded physical pressure at a fixed geometry in §2 of the integrated proof), one has
\[
\begin{split}
 \Im\int (AB)\,d\bar\beta
   =\frac{\pi}{(2\pi)^3}\bigg\{&
       \frac12\int_{S^2} m(\omega_3)|\widehat\beta(\omega)|^2\,d\omega\\
     &+\int \rho(q)\int_{\mathbb R^2}
            \frac{|\widehat\beta(\xi,-q)|^2}{|\xi|^2+q^2-1}\,d\xi\,dq
                                      \bigg\}.                     \tag{300}
\end{split}
\]
Both terms have the **same nonnegative sign**. The factor $1/2$ is from $\delta(|\omega|^2-1)$. No spectral truncation occurs. In the second term the frequencies are beyond the propagating sphere. Dropping these terms before proving a sign is unsafe.

For smooth data this follows from the Fourier multiplier
$(|\xi|^2+\zeta^2-1-i0)^{-1}$ of $G$, obtained by taking a positive imaginary part of the wavenumber first. In distributions its imaginary part is $\pi\delta(|\xi|^2+\zeta^2-1)$ by the same one-dimensional limit in the radial variable. On the support of $\rho(-\zeta)$ its real part is the ordinary positive reciprocal. These two separated supports give (300) by Fourier inversion. For the indicated measures mollify by normalized nonnegative smooth compactly supported functions. At a fixed geometry the measures of radius-$h$ balls are bounded by $Ch^2$ for small $h$, so the Newton singularity has integral $O(h)$ there uniformly in the center, also for mollifications by averaging. Consequently the potentials are continuous and uniformly bounded, and converge uniformly by translation. The $a$-integral is absolutely convergent because of rapid decay. The left side thus converges. Fatou first gives finiteness of the second term, then dominated convergence by the multiplier bound of one for mollification gives equality.

If $\rho$ is Gevrey of order two, $|a(t)|\le C e^{-c\sqrt t}$ by integration by parts as in §7.2 of the integrated proof. Truncating at $t=T$ costs at most $C e^{-c'\sqrt T}\|\beta\|_{\rm TV}\sup|B|$. At normal incidence the product of the causal measurement and the outward phase is one as claimed. No nonzero compactly supported $L^1$ one-sided filter has real multiplier on a nonempty interval: analyticity and reflection would make the multiplier real on the line, hence $a(t)=\bar a(-t)$ almost everywhere by Fourier uniqueness. Positive-time support then makes it zero. The noncompact tail addresses a real obstruction in (299).

### 2. Coercivity on the separated pressure array

Take the exact arrays of (297)–(299), fixing $\rho$ before taking limits. For each $q$ in its compact support, the second line of (300) has in its numerator the squared transform of
$\sum_j e^{iq z_j} a_j q_L(\cdot-x_j)$. The four packets in §3 of [ordered-pressure.md](ordered-pressure.md) each see the same bounded weight $(p_1^2+q^2-1)^{-1}$ in the limit. Off-diagonal terms tend to zero by the Riemann–Lebesgue lemma since the transverse separations divided by $L$ tend to infinity. Equivalently replace the multiplier on all four packets by its common limit, with $o_n(1)$ cost by packet truncation, and use disjoint supports. Thus (300) gives
\[
       \liminf_{b\to\infty}\Im\int(AB)\,d\bar\beta
              \ \ge\ \frac n2\int\frac{\rho(q)}{p_1^2+q^2-1}\,dq>0. \tag{301}
\]
This controls the whole diagonal norm of those arrays independently of the number $n$ in the stated iterated limit and for every choice of their phases. It is not just a cancellation of the specific negative example.

### 3. Why the correction does not yet control a supporting point

For a pressure pairing localized near an upper point one needs to bound a different expression, with a receiver weight $\chi$ large at an upper layer relative to a deeper layer:
\[
                  Q_\chi=\Im\int\chi (AB)\,d\bar\beta .
\]
It is the receiver alone that is multiplied by $\chi$. Multiplying the source also would destroy the substitution of $B=p$ inside the real material. For every $0<s<1$,
\[
                m(s)\ \ge\ \frac{1-s}{1+s}\, m(-s)>0 .             \tag{302}
\]
Indeed this is the ratio bound for $(q+s)^{-1}$ versus $(q-s)^{-1}$ for each $q>1$. Thus this positive class of samplers cannot completely remove the contribution from below at any nongrazing frequency with a nonzero transverse part.

Take just the bottom layer 0 and upper layer 1 of the separated rooms. Keep the definition of $D$ and write $\lambda_0=e^{iD/s_0}=i$. Let $\chi$ have values $1/K$ and one respectively, and use $a_0=\sqrt K$, $|a_1|=1$. Scaling a whole room by $\sqrt K$ preserves the two-phase and resonance properties. For fixed $K$ the limiting value of the weighted expression as $L\to\infty$ is
\[
          \frac{m(-s_0)}{s_0}
       +\frac{1}{8s_0}\Re\left(
                   K^{-1/2}a_1\lambda_0 m(-s_0)
                     +K^{1/2}\bar a_1\lambda_0 m(s_0)\right).       \tag{303}
\]
Indeed §3 of the previous note applies with the causal weight $a(t)$ in place of $\eta(t)e^{-it}$, with the extra factor $1/2$ from the current normalization. For $t$ beyond half the separation one may first discard the corresponding tail: for bounded profiles of size $O_K(1/L)$ supported in disks of radius $O(L)$ the Newton bound of each sheet is $O_K(1)$ and the receiver variation is $O_K(L)$. Alternatively in the Fourier integrals $|e^{is|z_i-t-z_j|}|\le1$, so a tail past a fixed cutoff contributes at most its $L^1$ norm times a constant depending on $K$ by the uniform $1/|s|$ estimate there. At fixed cutoff the signed real-part calculation is (298), and then the cutoff can go to infinity. This proves (303).

Choose $a_1=-\lambda_0$. The last large term is negative by (302) and the sum of the weighted diagonal norms is two. In particular $Q_\chi$ has no lower bound by a fixed negative multiple of that weighted mass as $K\to\infty$. The same failure applies to weights whose ratios tend to infinity along these two layers as $L\to\infty$: use the convergence of each individual normalized matrix entry before multiplying by $K^{\pm1/2}$. In a weight tied to the full Euclidean distance, the constant-weight computation applies as stated only when the weight is constant on each footprint, or with errors proved negligible. The following gives that check for a useful range.

Let $\chi(X)=e^{-((1+|X-X_*|^2)^{1/2}/B_0)^\alpha}$, with $0<\alpha<1/3$, $B_0>0$ fixed, and take $X_*$ a vertical distance $D$ above the center of the upper footprint. Divide by the value at that center. The center values are one and $1/K$, where $K\to\infty$. The relative variation on either footprint is $O_{B_0}(L D^{\alpha-1})=o(1)$. For a weighted error one must check the singular circle bound and cannot use only uniform variation. After removing the center factor, the error multiplier on each scaled square has sup norm and both first partial derivatives in the scaled variables $o(1)$. The squared transform of each multiplied packet has total mass $o(1)$ by Plancherel. On $|\xi_i|\ge1/2$ integrate by parts once in that physical coordinate after splitting off its carrier. At fixed $\xi_i$ this leaves an integral in the other coordinate. For clarity, after removing both carriers and scaling to the unit square, all partial derivatives of the relative variation through one derivative in **each** coordinate, including the mixed derivative, are $o(1)$ by the formula for $\chi$ and $LD^{\alpha-1}=o(1)$. The bounded sine profiles remaining after removal of the fast carriers preserve these bounds. Integrate by parts in each variable on the square, retaining possible edge terms. Thus the packet transform is bounded by $o(1)$ times
\[
              C L\prod_{i=1}^2(1+L|\xi_i-\xi_{*,i}|)^{-1}.
\]
The same circle calculation as in §3 of the previous note gives $o(1)$ in the squared norm with measure $d\xi/|s|$. Cauchy–Schwarz therefore changes each **normalized** matrix entry by $o(1)$. This verifies the loss for a distance weight with the power $.15$ of (42), even with arbitrarily slow fixed weight decay. Here $X_*$ is a center used to test the operator. There is no assertion that it is an eligible maximizing point of a physical match.

Consequently (300) restores a global sign, but using it to control the two sides of a tilted patch still requires an independent bound on illumination from below or a further relation between the conormal and the common exterior. In the actual star geometry one must also justify using a fixed direction in place of the ray and estimating the sampler outside the known interior segment. The signed computation has made no such replacement for a physical pair.
