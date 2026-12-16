# NCC. Cross-projection for the actual plane-frequency spaces

This note treats the real three-dimensional strict nesting problem at its prescribed fixed \(k,d\). The frequency families below are auxiliary probes on the same geometries, using the same direction \(d\) and unit coefficient. No agreement at any other frequency is presumed. The main statements do not require axial symmetry. In axial coordinates the full volume and wall weights are \(2\pi\rho\,d\rho\,dz\) and \(2\pi\rho\,d\ell\).

Use N92 and N94 with their proofs. Write \(G_D=\mathbb R^3\setminus\bar D\), \(z=d\cdot x\), \(p_s=e^{isz}\), \(P=-i\partial_z\), \(L_s=-\Delta+2sP\),
\[
 w_D(s)=1-p_s^{-1}U_D(s),\qquad h_D(s)=L_s w_D(s),\qquad
 C_D(s)=\int h_D(s),\qquad m_D(s)=-C_D(s)/s.
\]
The field is \(1\) in \(D\), and the pressure source is the demodulated actual conormal on the complete wall. The upper branch uses \(e^{isr}\) outgoing, the lower branch \(e^{-isr}\) incoming. On real frequencies write \(F_D^\pm(t)\) for the corresponding scattered patterns in the convention \(e^{\pm itr}F/(4\pi r)\). Let \(c_D=w_D(0)\) be the equilibrium potential with \(\gamma_D=\|\nabla c_D\|_2^2=\operatorname{cap}(D)\). Use the full gradient space (equivalently \(\dot H^1\) with its unique \(L^6\) representative). The cyclic isometries of N94 are written
\[
 {\cal U}_D:L^2(\mu_D)\longrightarrow {\cal C}_D,\qquad
 {\cal U}_D[(\cdot-s)^{-1}]=\nabla w_D(s)/s,\qquad
 d\mu_D=\gamma_D\delta_0+\sigma_D(t)\,dt,\quad
 \sigma_D=\|F_D^+\|^2/(16\pi^3).
\]
Inner products are conjugate-linear in their first variable. The orthogonal projection onto the range is \(P_D\); \(P_D^0\) denotes the projection onto its continuous part (orthogonal complement of \(\nabla c_D\) in the range). No compactness or commutation of these projections is assumed.

## NCC-01. The cross-projection already fails to commute on the static state

For the strictly nested pair,
\[
 P_B\nabla c_A=(\gamma_A/\gamma_B)\nabla c_B,\qquad
                 \nabla c_B\notin {\cal C}_A.                         \tag{1}
\]
The first statement follows since every element of \({\cal C}_B\) has constant potential on \(B\), and pairing either equilibrium potential with that element gives the same constant times its respective capacity, by the Newton flux formula. The constancy passes to energy limits by Sobolev embedding. Each equilibrium state belongs to its own cyclic space, either by the capacity atom or by taking \(s\to0\) on the imaginary axis.

For the second assertion let \(h=(-\partial_{\nu_B} c_B)dS_B\) and use the drifted Green operator \(T_s\) of N92 in the true background \(G_A\). Then \(T_0h=c_B-c_A=:v\) and
\(\|\nabla v\|^2=\gamma_B-\gamma_A\). The energy formula with a fixed load in N92 yields
\[
     \|\nabla v\|^2=
         \int_{\mathbb R}\frac{\|E_h(t)\|^2}{16\pi^3}\,dt,
\]
where \(E_h\) is the outgoing far coefficient of \(p_tT_th\). In fact \(s\langle h,T_sh\rangle\) has the stated absolutely continuous Herglotz density times \(t^2\) and no linear term by the N92 argument, and its derivative at zero is \(\langle h,T_0h\rangle\). This step needs a fixed load on \(B\), not a positive-frequency nonradiating condition.

In the projection formula the mass at zero is absent, since \(v\) vanishes on \(A\). For \(s\ne0\), test the static equation with \(w_A(s)-c_A\), which belongs to the zero-trace energy space of \(G_A\). Since \(\langle\nabla v,\nabla c_A\rangle=0\), the exact formula is
\[
       \langle\nabla v,\nabla w_A(s)/s\rangle
               =\langle h,w_A(s)-c_A\rangle/s .                        \tag{2}
\]
The jump of (2) on \(t\ne0\) is given by the same Green identity as in N94, with the real-frequency-independent subtraction dropping out. Thus the squared projection norm is \(\int\|\Pi_A(t)E_h(t)\|^2dt/(16\pi^3)\) with \(\Pi_A\) the projection onto the complex line of \(F_A^+(t)\).

The strict loss proof of N92 applies to this \(h\) as well. If \(E_h(t)\) were collinear with \(F_A^+(t)\) on an interval, real analyticity propagates the vanishing alternating product to low positive frequencies. Subtracting the corresponding multiple of \(p_t^{-1} U_A(t)\) from \(T_t h\) would make \(h\) proportional to the outer derivative of the shell solution \(\eta_t\) of \(L_t\eta_t=0,\ \eta_t|_A=0,\ \eta_t|_B=1\) on that interval. The scalar cannot vanish there since the small-frequency Dirichlet inverse is regular and \(h\ne0\). But the normalized derivative of that shell conormal has a nonzero height moment, as checked in NCC-02. The projection is therefore strict. This proves (1). Consequently the commutator on the capacity state has norm
\[
 \|(P_BP_A-P_AP_B)\nabla c_A\|
   =(\gamma_A/\gamma_B)\|(I-P_A)\nabla c_B\|>0.
\]

## NCC-02. No interval of collinear physical columns

Let
\[
    \lambda(t)=\frac{|\langle F_B^+(t),F_A^+(t)\rangle|^2}
                  {\|F_B^+(t)\|^2\|F_A^+(t)\|^2}.
\]
This is real analytic through every real \(t\), with \(\lambda(0)=1\). At zero the far amplitudes equal the respective negative capacities and are constant. At nonzero real frequencies nonvanishing follows from Rellich and the nonzero incident trace. Local analytic continuation of the actual fields follows by the layer inverses in N92. For every sufficiently small real \(t\ne0\),
\[
                         0<\lambda(t)<1.                              \tag{3}
\]
In particular collinearity is at most a discrete exception on the whole real axis.

Suppose instead the two patterns are collinear on some open interval. Analyticity propagates this to small positive \(t\). By Rellich,
\[
        w_A(t)=\beta(t)w_B(t)\quad\hbox{in }G_B,
       \qquad \beta(0)=\gamma_A/\gamma_B\in(0,1).
\]
Here and below these are the upper real branches. The quotient \(\beta\) is analytic near zero by one nonzero scalar component. Strict capacity increase follows also from \(\gamma_B-\gamma_A=\|\nabla(c_B-c_A)\|^2>0\), since \(c_A<1\) in \(G_A\). In the shell, the low-frequency Dirichlet inverse gives \(w_A(t)=1+(\beta-1)\eta_t\) with the notation of NCC-01. Matching the true derivatives across \(\Gamma_B\) implies
\[
               (1-\beta)\partial_\nu\eta_t=\beta h_B(t)
\]
as wall densities. We show that the height moments of these two densities after normalization by their respective integrals have opposite nonzero imaginary derivatives at \(0\).

On the shell let \(H=\eta_0\), \(V=\eta'_0\), and \(Z_{\rm in}\) harmonic with value \(0\) on \(A\) and \(z\) on \(B\). Then \(\Delta V=-2i\partial_z H\), with zero trace on both walls. Green gives
\[
 \int_{\Gamma_B}\partial_\nu V=-2i\int_\Omega H\partial_z H=0,\qquad
 \frac{1}{i}\int_{\Gamma_B} z\partial_\nu V
               =-2\int_\Omega Z_{\rm in}\partial_z H<0 .
\]
For the strict sign, \(\Delta(zH)=2\partial_zH\) gives twice the last volume integral before the minus sign as
\[
   |B|+\int_{\Gamma_B} z^2\partial_\nu H-\int_\Omega|\nabla Z_{\rm in}|^2
      \ \ge\ |B|-\int_\Omega H^2>0.
\]
Use \(zH\) as competitor and integrate the first two product-rule terms by the harmonic equation. The total mass of \(\partial_\nu H\) is positive by the shell energy.

On the exterior let \(c=c_B\), \(\sigma=-\partial_\nu c\), \(Z_{\rm out}\) the decaying harmonic extension of \(z|_{\Gamma_B}\), and \(m=\gamma_B/(4\pi)\). Direct differentiation gives
\[
       w'_B(0)/i= Z_{\rm out}-zc+m(1-c).
\]
Indeed \(p_t w_B(t)\) has trace \(p_t\), its first derivative at zero is harmonic with trace \(iz\), and the outgoing compact layer gives constant limit \(i m\) for that derivative at infinity. The latter follows by differentiating the outgoing kernel at zero: the derivative of its exponential contributes the coefficient \(i\) times the \(1/r\) coefficient of \(c\), and the differentiated density contributes a decaying harmonic term. It follows that
\[
        h'_B(0)/i= -\partial_\nu Z_{\rm out}+\nu_z-z\sigma-m\sigma.
\]
The first three terms sum to zero in integral by harmonic reciprocity with \(c,Z_{\rm out}\). Hence for the normalized density the derivative of the height moment divided by \(i\) is
\[
 \frac{1}{\gamma_B}\left(
  |B|+\int_{G_B}|\nabla Z_{\rm out}|^2-\int_{\Gamma_B}z^2\sigma
                    \right)
    =\frac{1}{\gamma_B}\left(
     |B|+\int_{G_B} c^2|\nabla(Z_{\rm out}/c)|^2\right)>0.
\]
For the last equality expand the square and integrate \(\operatorname{div}((Z_{\rm out}^2/c)\nabla c)\). The flux at infinity is zero by the harmonic expansions and \(c\sim m/r\). This proves the opposite sign, contradicting proportionality. Since \(\lambda(0)=1\) and the real analytic function \(1-\lambda\) is nonzero as a germ, (3) follows.

## NCC-03. The true cross-projection has the two physical angular symbols

Identify \(L^2(\sigma_D(t)dt)\) with the continuous part of \(L^2(\mu_D)\). Denote the corresponding isometry by \({\cal U}_D^0\) and set \(K=({\cal U}_B^0)^*{\cal U}_A^0\). Write \(M_T\) for multiplication by \(e^{-iTt}\) in either frequency space. There are strong limits
\[
   M_{-T} K M_T\longrightarrow
       \frac{\langle F_B^\pm(t),F_A^\pm(t)\rangle}
                       {\|F_B^\pm(t)\|^2}\quad
       \text{as }T\to\pm\infty,                                      \tag{4}
\]
with the right side acting by multiplication from the A space to the B space. The modulations of \(K^*\) converge strongly to the corresponding adjoints. This assertion goes beyond weak testing of translated pulses.

### A local Cauchy kernel and control of all other frequencies

Use \(e_D(s)=\nabla w_D(s)/s,\ g_s(\tau)=1/(\tau-s)\). For \(\operatorname{Im}u,\operatorname{Im}s\ne0\), write \(H_u(v)=\langle h_B(\bar u),v\rangle\), depending on the trace of \(v\) on \(B\). Testing both equations against each other gives
\[
       {\cal K}(u,s):=\langle e_B(\bar u),e_A(s)\rangle
            =\frac{H_u(w_A(s))/u+m_A(s)}{s-u}.                         \tag{5}
\]
Indeed with \(X=\langle\nabla w_B(\bar u),\nabla w_A(s)\rangle\) and \(Y=\langle w_B(\bar u),P w_A(s)\rangle\), the two equations are \(X+2sY=C_A(s)\) and \(X+2uY=H_u(w_A(s))\). Here the trace on the inner wall is exactly one, and the drift pairing follows by the decay estimates of N92, N94. Eliminate \(Y\) and divide by \(su\). When the two parameters have the same sign of imaginary part the quotient is removable along the diagonal, because the left side is holomorphic in both displayed parameters. The numerator extends locally in both parameters through the real axes on each of the four choices of continuation away from zero by the layer formula; in particular the same-side removability extends to the real diagonal. The evaluation of \(w_A(s)\) is on a wall strictly in the smooth fluid of A.

First work on a compact input interval \(I\) away from zero and inside a larger bounded open interval \(J\) away from zero. For \(\phi\in C_c^\infty(I^\circ)\),
\[
 {\cal U}_A^0\phi=\lim_{\epsilon\downarrow0}\frac1{2\pi i}
    \int \phi(s)\big(e_A(s+i\epsilon)-e_A(s-i\epsilon)\big)\,ds .
\]
This is a Poisson approximate identity in the spectral representation, with uniform integrable tails in squared norm by \(\int (1+t^2)^{-1}d\mu_A<\infty\). The same holds on the B side. Thus the pairing kernel on \(J\times I\), in Lebesgue variables, is obtained from (5) by the two jumps divided by \((2\pi i)^2\); conjugation in the first argument reverses both the parameter and the jump prefactor. One may let the two regularizations tend to zero together in the bilinear pairing. The same-side terms are smooth. The two opposite-side terms are smooth coefficients times \(1/(s-u\pm i0)\). This is a distributional assertion: in the regularized kernels the coefficients converge in every smooth norm on compact rectangles and the boundary-value distributions are bounded in the distribution topology there. Subtracting the coefficient at \(s=u\) leaves a smooth kernel, by smooth division, since \((s-u)/(s-u\pm i0)=1\).

The resulting operator between these intervals is therefore a sum of compact operators and smooth multipliers times restrictions of the two full-line Cauchy projections, with zero extension of the input. To convert to the output density one divides by \(\sigma_B(u)\), smooth and bounded away from zero on \(\bar J\). On the full line these projections are Fourier multipliers constant on each of the two frequency half-lines, up to normalization. This follows directly by integrating \(e^{i\xi s}/(s-u\pm i\epsilon)\) by residues and then taking the limit. Modulation conjugation has strong limits at both ends equal to the corresponding constant multipliers by Fourier Plancherel. The compact terms tend to zero strongly after conjugation, since \(M_T\phi\) tends weakly to zero. Thus (4) on the output interval \(J\) holds with as yet unidentified multiplication symbols.

For the remaining output frequencies the kernel is compact, and it is important not to suppose uniform angular or pressure bounds at arbitrarily large frequencies. For a smooth compact extension \(v\) of any B trace, denote by \(R(v)\) the whole-space Newton potential of \(Pv\), an energy function by the compact source. Then
\[
  H_u(v)/u=
    \langle e_B(\bar u),\nabla v\rangle+
       2u\langle e_B(\bar u),\nabla R(v)\rangle .
\]
Indeed integrate by parts on the full-space weak equation. Consequently \(H_u(v)/u\) is the sum of the Cauchy transform of \(b_v={\cal U}_B^*\nabla v\) and \(2u\) times that of \(d_v={\cal U}_B^*\nabla R(v)\), with respect to \(\mu_B\). For \(s\in I\) take
\[
        v_s=\chi\,[w_A^+(s)-w_A^-(s)]/(2\pi i)
\]
with \(\chi\) compact, equal to one near the full B wall and supported in \(G_A\). These extensions have bounded energy and bounded Newton-potential energy uniformly in \(s\) by local analytic regularity and compact support. The off-band jump in (5), now in the output measure representation and Lebesgue input, is therefore
\[
                   \frac{b_{v_s}(\tau)+2\tau d_{v_s}(\tau)}{s-\tau},
                   \qquad \tau\notin J .                              \tag{6}
\]
The term from \(m_A(s)\) has no output jump there. This formula may first be taken on compact subintervals separated from the input, by ordinary Stieltjes inversion against test functions, then exhausted. Both \(1/(s-\tau)\) and \(\tau/(s-\tau)\) are uniformly bounded on this product. It follows from the two energy bounds that (6) is Hilbert–Schmidt on the full remaining part, including the atom if retained. The adjoint off-band estimate with *bounded B input and unrestricted A output* requires the other pairing. Indeed (5) can also be evaluated using a compact **load** \(h_B(\bar u)\) acting on \(w_A(s)\): \(H_u(w_A(s))=s\langle\nabla(-\Delta)^{-1}h_B(\bar u),e_A(s)\rangle\). The Newton potentials of these B loads have uniformly bounded energy for the two continuations over a bounded input band away from zero, by the trace estimate for a smooth compact surface and the bounded smooth densities. The difference of the two loads divided by the bounded-away-from-zero variable \(u\) thus gives an \(L^2(\mu_A)\) density with factor \(s/(s-u)\), uniformly bounded off-band. In this order the \(m_A(s)\) term has no input jump in \(u\). The same Hilbert–Schmidt conclusion follows. No interchange of which body is inner was used. This proves existence of both strong modulation limits by density of compact inputs away from zero and the uniform contraction bound.

### Identification of the two symbols

For a smooth compact frequency input away from zero, use the above Poisson jump locally in space. On a fixed ball, modulated packets tend to zero strongly by the local smooth dependence and oscillatory integration. For large \(r=|x|\), set \(\omega=x/r,\ \mu=\omega\cdot d\). The leading expression for \({\cal U}_D^0 M_T\phi\) is
\[
 -\frac1{8\pi^2 r}\int \phi(t)\left[
  (\omega-d)F_D^+(t,\omega)e^{it(r(1-\mu)-T)}
   +(\omega+d)F_D^-(t,\omega)e^{-it(r(1+\mu)+T)}
                    \right]dt.
\]
The differentiated far-field expansion has remainder \(O(r^{-2})\) uniformly on the compact frequency band after division by \(t\); the integrated remainder tends to zero in exterior energy-vector norm by pointwise oscillation and square domination. For \(T\to+\infty\) the second term tends to zero in norm: \(|\omega+d|^2=2(1+\mu)\) supplies exactly the Jacobian for the change from \(r\) to \(r(1+\mu)+T\), and one takes an \(L^2\) tail. For the first term \(|\omega-d|^2=2(1-\mu)\) and the interval in \(r(1-\mu)-T\) exhausts the real line. The exceptional poles have zero angular area. Plancherel and polarization give the limiting packet pairing for B and A as
\[
  \int_{\mathbb R}\overline{\psi(t)}\,\phi(t)
               \frac{\langle F_B^+(t),F_A^+(t)\rangle}{16\pi^3}\,dt .
\]
At the other endpoint reverse the terms and use the minus patterns. Taking self-pairings shows \(\|F_D^-(t)\|=\|F_D^+(t)\|\) at all \(t\ne0\) by continuity. This proves (4) and identifies the adjoint limits. The use of the two opposite genuine radiation conditions is essential. In particular a smooth angular admixture does not give this Gram system by relabeling its input as the plane.

## NCC-04. The defect persists in continuous essential spectrum

It follows from (4) that on the A continuous frequency space \(M_{-T}K^*KM_T\) tends strongly as \(T\to+\infty\) to multiplication by \(\lambda(t)\). The spectrum in the Weyl essential sense of \(K^*K\) contains the closure of the range of \(\lambda\) on the positive real frequencies. For a value \(\lambda(t_0)\), take unit smooth packets in successively smaller intervals about \(t_0\). For each packet choose \(T\) so large that the conjugated operator differs on the packet from multiplication by \(\lambda\) by less than its prescribed error. The modulated unit vectors tend weakly to zero by their shrinking supports, and the residual for that fixed value tends to zero. Endpoint limits follow by choosing the center and width simultaneously. In particular, by (3), the essential spectrum contains a nontrivial interval ending at one.

On \({\cal C}_A^0\) the compression of \(P_B^0\) is unitarily equivalent to \(K^*K\). Were the two continuous projections commuting, this compression would itself be a projection. In fact even the commutator is not compact: the compression of the squared norm operator of the commutator is \(K^*K-(K^*K)^2\), with nonzero essential spectrum by the above Weyl sequences. The same noncompactness holds with the atoms restored, since this changes the projections by finite-rank terms.

This rules out a general commutation or compact-commutation argument for the physical cyclic test, including after removing the static potentials. A nested match requires only agreement at the one prescribed atom in the angular illumination and the one real frequency. Isolated values with \(\lambda(k)=1\) are consistent with the above essential-spectrum statement; no global exclusion of such values has been proved.

## NCC-05. Two radiation symbols at the actual matching point

Write \(\lambda_\pm\) for the squared absolute values of the normalized angular correlations in (4) (so \(\lambda_+=\lambda\)). Suppose the original pure upper columns match at \(k>0\), and let \(u_+\) be the shell total. Use the auxiliary incoming solution \(U_D^-(k)\) with the *same plane* and incoming scattered field. The following alternatives are forced.

* Either \(\lambda_-(k)<1\), or the complete lower columns also agree, including the scalar factor.
* In the latter case the shell totals \(u_+,u_-\) are independent. For the sign \(\sigma\) with larger shell mass (either in case of equality), one has
\[
      1-\lambda_\sigma(t)=c_\sigma(t-k)^2+O((t-k)^3),\qquad c_\sigma>0 .
\]
In particular simultaneous higher-order flatness of the two angular correlations at unity is impossible.

For the first assertion, if \(F_A^-(k)=\beta F_B^-(k)\), by incoming Rellich \(U_A^-\) is \((1-\beta)p_k\) on the outer wall. Green in the shell with \(\overline{u_+}\) yields
\((1-\beta)\int_{\Gamma_B} p_k\,\bar q_B^+=0\).
The integral is nonzero since its conjugate has strictly negative imaginary part by the actual outgoing optical identity. Hence \(\beta=1\). When both match, a proportionality relation between the two shell fields would extend to the entire connected inner exterior by unique continuation, first forcing proportionality factor one by their common plane, then vanishing of a field which is simultaneously incoming and outgoing, which contradicts the boundary condition.

For a matched sign abbreviate \(F_\sigma=F_B^\sigma(k)\),
\(v_\sigma=\partial_t(F_A^\sigma-F_B^\sigma)|_{k}\), and let \(Q_\sigma\) denote orthogonal projection in angular \(L^2\) onto the complement of \(F_\sigma\). The exact expression as the squared orthogonal remainder of \(F_A^\sigma(t)-F_B^\sigma(t)\) divided by \(\|F_A^\sigma(t)\|^2\), with the projection taken off \(F_B^\sigma(t)\), gives
\[
 c_\sigma=\|Q_\sigma v_\sigma\|^2/\|F_\sigma\|^2 .
\]
If this is zero, \(v_\sigma=\alpha_\sigma F_\sigma\). In the exterior of \(B\) the derivative of the difference of totals solves the homogeneous equation, since the difference vanishes at \(k\) throughout that exterior. It has the stipulated radiation condition and amplitude \(v_\sigma\), by differentiating a compact layer representation where the entire coefficient at \(k\) vanishes. Consequently \(\partial_t U_A^\sigma|_k\) takes value \(-\alpha_\sigma p_k\) on the outer wall and zero on the inner. In the shell its Helmholtz right side is \(-2k u_\sigma\). Green's identity gives the full modal obstruction
\[
     2k\langle e,u_\sigma\rangle_{L^2(\Omega)}
         =-\alpha_\sigma \int_{\Gamma_B} p_k\,\partial_\nu\bar e\,dS
                  \qquad (e\in E_k).                                 \tag{8}
\]
In particular \(2k\|u_\sigma\|^2=\alpha_\sigma\overline{F_\sigma(d)}\) by the pressure representation. The two complex linear functionals in \(u_\sigma\) would force dependence if (8) held for both signs. In fact the two forwarding evaluations \(F_+(d),F_-(d)\) have equal modulus by the conjugate symmetry of \(m_B\) in N94, since \(m_B^\pm(k)=F_B^\pm(k;d)/k\). Applying (8) to \(e=u_{-\sigma}\) and taking moduli would give
\[
          |\langle u_{-\sigma},u_\sigma\rangle|=\|u_\sigma\|^2 .
\]
Strict Cauchy–Schwarz forces \(\|u_{-\sigma}\|>\|u_\sigma\|\), proving the stated choice of sign.

Even without lower matching, (8) for the upper sign yields a test using only the original field. Taking \(e=\bar u_+\) gives
\[
     \frac{\int_\Omega u_+^2}{\int_\Omega |u_+|^2}
             =\frac{F_+(-d)}{\overline{F_+(d)}}
\]
whenever the upper angular defect is of order greater than two. Thus in that case the back amplitude is strictly smaller in modulus than the forward amplitude, since the plane and conjugate shell totals are independent by their opposite plane terms at infinity.

These restrictions use the two physical signs of the same pure test direction. A smooth added angular input need not obey the scalar pressure pairing in (8) with right side proportional to the prescribed plane, and the Gram system of N94 does not survive the substitution. The result still permits the isolated upper zero required by a hypothetical match.

## NCC-06. A physical countertest to an angle-only estimate, even on continuous packets

One cannot bound the actual squared projection defect on continuous packets by a fixed multiple of the two pointwise angular defects combined. This fails for **every** strictly nested pair. Explicitly there is no finite \(C\) such that
\[
 \|(I-P_B){\cal U}_A^0\phi\|^2
 \ \le C\int_{\mathbb R}(2-\lambda_+(t)-\lambda_-(t))|\phi(t)|^2
                                  \sigma_A(t)\,dt                        \tag{9}
\]
for all smooth packets supported off zero. The same holds after removing the B atom.

In fact let \(\psi\) be smooth with support in \((1,2)\) and integral one. Take \(\phi_\epsilon(t)=\epsilon^{-1}\psi(t/\epsilon)\), each supported strictly away from zero. Both patterns at zero are constant nonzero at either radiation sign. Thus \(1-\lambda_\pm(t)=O(t^2)\) by local real analyticity and the maximum value one at zero. The right side of (9) is \(O(\epsilon)\). On any compact subdomain \(K\Subset\Omega\), however, the true inverse spectral map has strong local limit
\[
 {\cal U}_A^0\phi_\epsilon\big|_K
    \ \longrightarrow\
     -\frac{\gamma_A}{4\pi^2}\nabla c_A\big|_K .
\]
Indeed the local jump kernel from NCC-03 is
\(\nabla(w_A^+(t)-w_A^-(t))/(2\pi i t)\). In the derivative formula of NCC-02 the outgoing \(m(1-c_A)\) term changes sign on the incoming branch, with \(m=\gamma_A/(4\pi)\); the two remaining terms do not. The analytic boundary expansions on \(K\) yield the stated nonzero limit. Every vector in the B cyclic space vanishes in \(K\). The squared projection defect consequently has a positive lower limit, since the equilibrium potential cannot be constant on any nonempty open piece of the connected exterior. No uniform bound on the unweighted norm of the packets is claimed or needed for the homogeneous estimate (9).

At any nonzero \(k\) with \(\lambda_+(k)=1\), the same test translated to \(k\) rules out a bound by just \(1-\lambda_+\) on arbitrarily small neighboring bands. The local limit on \(K\) is now
\(\nabla(w_A^+(k)-w_A^-(k))/(2\pi i k)\), which cannot vanish identically. Otherwise the demodulated difference would be constant on \(G_A\) by analyticity and zero on the wall by the identical trace. A common scattered field would then be both outgoing and incoming and hence zero, contradicting the incident trace. If both angular correlations equal one at \(k\), even their combined defect fails to control the local projection there.

This is an obstruction to replacing the physical operator by its two asymptotic multiplication symbols in a real-pole estimate. It does not claim that the angular correlations at the prescribed positive frequency attain unity.
