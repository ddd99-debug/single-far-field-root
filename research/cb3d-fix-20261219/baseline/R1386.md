# Proposition 173. A complete physical surface with exactly the scattered phase required of a second wall

## statement

For the prescribed \(p\) and \(k,d\), there is an admissible body \(C\) and a smooth enclosing sphere-type surface \(\Sigma\) a positive distance from it on which \(s_C/p\) is real, strictly negative and has modulus less than \(1/8\) everywhere. The conclusion fixes the phase at every point of one complete surface.

## proof

Use \(k=1\) and \(t=d\cdot\theta\). On the sphere of radius \(7\), take the Legendre polynomial combination
\[
 a=P_0-\tfrac{19}{10}P_1+\tfrac{29}{20}P_2-\tfrac{31}{50}P_3+\tfrac1{10}P_4 .
\]
Let \(s\) be the outgoing solution of boundary trace \(-pa\), let \(\Lambda\) denote the true sphere exterior Dirichlet-to-Neumann map, and write \(s\sim e^{ir} f(\theta)/r\). The rational Bernstein certificate in native record 71-PH1c gives
\[
 a>.029,\quad \Im(\bar p\Lambda(pa))-t a>.0029,\qquad
 .023<\lambda=\frac{\Im f(d)}{\int_{S^2}|f|^2/(4\pi)}<.0243.
\]
For reproducibility the certificate propagates the exact Hankel ratio by \(\rho_0=i\), \(\rho_{l+1}=((2l+1)/7-\rho_l)^{-1}\), truncates the exponential Taylor series at 50 with its differentiated spectral norm tail, and bounds the resulting real polynomials on the entire interval by their Bernstein coefficients. The rounded polynomial lower bound for the derivative expression exceeds .00302. The sum of the absolute Legendre coefficients of \(a\) is \(5.07\).

The target \(p+\lambda s\) has zero total current flux by the exact optical normalization. Its imaginary demodulated scattered trace vanishes simply across the entire sphere. Its exterior spherical expansion continues through every positive radius, since the incident spherical moments multiplied by a fixed-degree angular polynomial decay factorially. The housing of radius \(6.85\) contains three separated closed radius-\(\pi\) balls. The exterior-field version of the three-ground-room construction of reference 1040 in native record 71-WS1 approximates this optically admissible target in \(C^1\) on a whole annulus about radius 7 by actual fields of original bodies inside the housing. At a dependent trace on the housing, approximate by smooth independent real and imaginary traces and multiply the correction to the housing response by its real optical factor tending to one. A zero correction uses the housing itself or an arbitrarily small inward deformation. Uniform persistence of the simple imaginary zero gives a full radial graph. On it the scattered amplitude is between zero and \(1/8\), and the real demodulated trace is strictly negative. This is a finite construction using the original unit plane. Division of the positions by \(k\) restores the assigned frequency.

On any genuinely enclosing surface on which \(u=\bar p U_C\) is real the exact current identity is
\[
 \int_\Sigma u\,\big(\partial_\nu\Im(\bar p U_C)+k(d\cdot\nu)u\big)\,dS=0 .
\]
It follows by applying the divergence theorem to \(\Im(\bar U_C\nabla U_C)\) in the region between the two walls. In particular, if the displayed normal derivative has fixed strict sign and its minimum absolute value exceeds \(k\|u\|_\infty\), a one-signed \(u\) must vanish identically. The constructed surface does not give that vanishing.

# Proposition 174. Visible pressure work and the exact far-field discrepancy

## statement

For each face of \(\partial A\) in the own fluid of \(B\) put \(L_A=\Im(\overline{U_B}\,q_A)\) with the normal pointing out of \(A\). Define \(L_B\) by interchanging the bodies. The sum of their face integrals for each bounded common-fluid component is zero. For the unbounded common component it is
\[
 -\frac{k}{16\pi^2}\|F_A-F_B\|_{L^2(S^2)}^2 .
\]
The intersections of the walls can be arbitrary. Nonnegative work on every exposed face therefore forces equality of the original columns.

## proof

Use the divergence-free current \(V=\Im(\overline{U_A}\nabla U_B+\overline{U_B}\nabla U_A)\) on the common fluid. On the free side of an individual wall face its trace is \(L_j\nu_j\). To integrate in an arbitrary component, cut off the current at distance \(\epsilon\) from each closed material, using the product of two smooth increasing normal cutoff functions, and integrate the resulting current extended by zero to other components. The derivative of each cutoff is supported in its smooth wall tube. At a base point on the other wall both fields are \(O(\epsilon)\) along that normal tube whenever it lies in the common fluid. The gradients are bounded. Thus common-wall points contribute zero by dominated convergence in normalized normal coordinates. At a single free face the local free half-neighborhood belongs to a unique component. This gives precisely the two stated integrals even when the common-wall set has positive area. On an enclosing sphere \(V=j(U_A)+j(U_B)-j(U_A-U_B)\), where \(j(v)=\Im(\bar v\nabla v)\). Each total has zero flux by its own complete wall. Their difference is outgoing and its flux is the positive squared far-field difference with the indicated FF4 normalization.

Under strict nesting write \(t=U_A|_{\partial B}\) and \(P_Bt\) for its outgoing exterior Dirichlet extension. The formula becomes
\[
 \int_{\partial B}\Im(\bar t q_B)\,dS=-b\|D_Bt\|^2,\qquad b=k/(16\pi^2),
\]
where \(D_B t\) is the FF4 of \(P_Bt\). Thus even a spatially variable real proportionality of the two complete traces \(t,q_B\) would give an exact original match.

# Proposition 175. Localization and sharpness of the pressure work on a fixed outer wall

## statement

Let \(B\) be the sphere of radius \(7/k\) and \(K\) the concentric housing of radius \(6.85/k\). Given any finite signed real measure \(\mu\) of strictly negative total on \(\partial B\), every sufficiently small positive multiple of \(\mu\) is a weak-star limit of the pressure-work measures of actual smooth bodies strictly inside \(K\). For smooth densities the convergence can be uniform. The only continuous real weights whose weighted work is nonpositive for all such bodies are nonnegative constants.

For every arbitrarily small disk on \(\partial B\) there is a finite original inner body with strictly positive pressure work everywhere outside that disk and a far-field discrepancy bounded below by a positive number independent of the disk size.

## proof

At \(k=1\) the spherical Wronskian gives
\[
 7e^{7i}q_B=\sum_{l\ge0}(2l+1)i^l
    \frac{h_0^{(1)}(7)}{h_l^{(1)}(7)} P_l(d\cdot\theta).
\]
The rational recurrence of Proposition 173 yields a uniform lower bound \(|q_B|>.028\). Specifically, rounding coefficients through \(l=42\) to denominator \(2^{70}\) costs less than \(10^{-18}\) in sup norm. The remaining geometric tail is bounded by \(400|\rho_1\cdots\rho_{43}|\) with the real-plus-imaginary component bound \(2.1\cdot10^{-26}\). On the squared modulus of the resulting polynomial four binary Bernstein subdivisions suffice to give a rational lower bound greater than .04259. Native record 71-PH4c contains the complete exact computation.

Write \(m=\int d\mu<0\) and \(e=-i q_B|q_B|^{-2}\mu\). The far Poisson map \(D_B\) acts on measures by its smooth kernel. It is injective on sphere boundary distributions by its nonzero spherical Hankel multipliers. For every sufficiently small \(\lambda>0\) choose a positive real \(a\) with
\[
 b\|\lambda D_B e+aD_B(q_B\,dS)\|^2=-\lambda m .
\]
Indeed the left side starts below the right side and grows to infinity. The boundary measure \(t=\lambda e+a q_B\,dS\) has pressure work \(\lambda\mu\). The displayed equality is exactly the zero-flux condition on the proposed total \(U_B+P_Bt\).

Approximate \(t\) weak-star with uniformly bounded variation by finite spherical polynomials, uniformly for smooth densities. The smooth far kernel gives strong convergence of their far fields. Multiplication of each trace by the real ratio of minus its integrated work to its quadratic radiated power restores the optical equality and tends to one. Each finite mode extends past \(K\). Proposition 173's physical exterior-field lift now approximates each corrected target uniformly on \(\partial B\) to the chosen stage tolerance. The resulting true bodies satisfy the assertion and their FF4 differences tend to a pattern of squared norm \(-\lambda m/b>0\).

Test a universal weight against \(-\delta_x\) to find that it is nonnegative. Against \(\delta_x-(1+\epsilon)\delta_y\) and then interchanging \(x,y\), it must be constant. Conversely Proposition 174 applies. For the last assertion take the smooth work density \(1-c\chi\), where \(c=|\partial B|+1\) and \(\chi\) is a smooth nonnegative integral-one bump in the chosen disk. Its total is \(-1\) and its variation is uniformly bounded. One \(\lambda>0\) works for all disks by the smooth kernel bound. Uniform approximation within \(\lambda/2\) and far-field approximation within \(\sqrt{\lambda/b}/2\) give a single finite physical example for each disk, with material clearance at least \(.15/k\). No compactness of the sequence of outlet geometries is used. The proofs concern the traced pressure work. Its globally nonnegative endpoint for distinct finite bodies remains unresolved.

