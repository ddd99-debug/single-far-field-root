# Physical incoming adjoint tests at the exact nonconstant-phase ball seed

AUTHOR_DERIVATION; not independently audited or service-verified. This is a complete scoped proof and failed-mechanism record, not a solution of CB/SC. The actual affine positive-t problem is not assumed solved. Definitions and supporting calculations precede the final scoped theorem.

## 1. Actual state, original data and forcing

Normalize k=1,d=e3 only by similarity. Set
\[
T_*=\frac{-15+\sqrt{160\pi^2-375}}4,\quad
a=-\pi+\sqrt{\pi^2+T_*},\quad b=a+2\pi,\quad Q=a/b.
\]
Thus \(ab=T_*\) and \(2T_*^2+15T_*+75=20\pi^2\).
Let \(H_l=j_l+i y_l\),
\(\phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a)\), and \(E_l=H_l(b)/H_l(a)\).
Take \(v=1/10\), \(u\in[2/25,9/100]\), \(\zeta=u+iv\), and real \(\chi\). For a completely fixed example take \(u=17/200,\chi=0\).

The two materials are \(A=B_a(0)\), \(B=B_b(0)\). Their entire boundaries, connected exteriors and the whole connected fluid shell \(a<r<b\) are retained. Their exact total field, regular incidence and outgoing part are
\[
U=e^{i\chi}(\phi_0+\zeta\phi_3P_3),\quad
q_0=e^{i\chi}[-iH_0(a)j_0-i\zeta H_3(a)j_3P_3],
\quad
s_0=e^{i\chi}[ij_0(a)H_0+i\zeta j_3(a)H_3P_3].
\]
They satisfy \(U=q_0+s_0=0\) on both walls. This is precisely an AUXILIARY \(t=0,z=0,\alpha_j=0\) state, not a positive-t affine state and not the original plane incidence. The outgoing part has its only singular center inside both solids, so it is admissible in both actual exteriors.

Put
\[
\gamma=-a^{-2},\quad\alpha=-(ab)^{-1},\quad
\beta=-1/(b^2 E_3)>0,\quad B_0=\alpha+\beta\zeta P_3.
\]
Actual material-outward normals of this same field are
\[
A_n=\gamma e^{i\chi}(1+\zeta P_3),\qquad B_n=e^{i\chi}B_0.
\]
Both are nonzero on the real spheres: their imaginary parts force \(P_3=0\) at a zero, and their nonzero real constants then contradict a zero. No division by a normal trace is used.

The exact seed identities are rederived in section 2. Their provenance is C095 infinite_inverse.tex, seed-data/seed, and C100 GLOBAL_RETURN_OR_OBSTRUCTION section 1. The numerical enclosure/certificate and old infinite inverse are not premises here.

For general boundary data the actual exterior Poisson operator is
\[
P_A[f](r,\omega)=\sum_{l,m} f_{lm}\frac{H_l(r)}{H_l(a)}Y_{lm}(\omega).
\]
Here \(Y_{lm}\) is any orthonormal real spherical-harmonic basis in \(L^2(S^2,d\omega)\), and \(Y_{l0}=\sqrt{(2l+1)/(4\pi)}P_l\). The restriction \(E=\gamma_b P_A\) has ALL multipliers \(E_l\), including resonances. Let \(M f=f|_b-E(f|_a)\). Real wall velocities have
\[
L(h_A,h_B)=-E(A_n h_A)+B_n h_B.
\]
All \(l,m\) geometry modes are allowed.

For the true task's affine derivative at this state,
\[
e=M(q_0-p)=-Mp=-f,\qquad p=e^{ix_3},
\]
where the complete plane mismatch coefficients are
\[
f_{l0}=\sqrt{4\pi(2l+1)}\,i^l[j_l(b)-E_lj_l(a)],\qquad f_{lm}=0\ (m\ne0). \tag{1}
\]
Only \(f_{00},f_{30}\) vanish by resonance. No positive-t formula involving division by t is used at t=0.

## 2. All radial resonances, without a historical certificate premise

The elementary recurrence \(z_{l+1}=(2l+1)z_l/r-z_{l-1}\) starts with \(j_0=\sin r/r\), \(y_0=-\cos r/r\). Write
\[
r^{l+1}j_l=J_l(r)\sin r+K_l(r)\cos r,\quad
r^{l+1}y_l=-J_l(r)\cos r+K_l(r)\sin r.
\]
Then \(J_0=J_1=1,\ K_0=0,\ K_1=-r\), and both polynomial sequences satisfy
\(Z_{l+1}=(2l+1)Z_l-r^2 Z_{l-1}\).
The resulting pairs through degree six are
\[
\begin{array}{c|l|l}
l&J_l&K_l\\
2&3-r^2&-3r\\
3&15-6r^2&r^3-15r\\
4&105-45r^2+r^4&10r^3-105r\\
5&945-420r^2+15r^4&-r^5+105r^3-945r\\
6&10395-4725r^2+210r^4-r^6&-21r^5+1260r^3-10395r .
\end{array}
\]
Since \(b-a=2\pi\),
\[
\phi_l(b)=\frac{J_l(b)K_l(a)-K_l(b)J_l(a)}{a^{l+1}b^{l+1}}
=\frac{b-a}{a^{l+1}b^{l+1}}S_l(T_*).
\]
Use \(a+b\) squared \(=(2T_*^2+35T_*+75)/5\) to obtain the following exact polynomials:
\[
\begin{split}
S_1&=1,\qquad S_2=9+3T,\qquad S_3=0,\\
S_4&=-4725-3150T-600T^2-32T^3,\\
S_5&=-382725-255150T-48195T^2-2457T^3-\tfrac95T^4,\\
S_6&=-39293100-23856525T-3206385T^2
       +163863T^3+\tfrac{189126}5T^4+\tfrac{5901}5T^5.
\end{split} \tag{2}
\]
These identities follow directly by substituting the displayed recurrence polynomials; the accompanying BigInt rational script independently reproduces them. Its output is finite algebra only.

The elementary \(3<\pi<22/7\) gives \(4<T_*<5\): substitute 4 and 5 into the strictly increasing quadratic for T. Moreover
\[
b=\pi+\sqrt{\pi^2+T_*}<22/7+27/7=7.
\]
The first two \(S_l\) are positive; \(S_4,S_5\) are negative. For \(4<T<5\), the positive terms of \(S_6\) are less than
\(164000(125)+38000(625)+1200(3125)=48000000\);
just the first two negative terms have absolute sum greater than
\(39293100+4(23856525)=134719200\). Hence \(S_6<0\).

For \(l\ge7\), two zero endpoints of a nonzero \(\phi_l\) would imply, after multiplying its radial ODE by \(r^2\phi_l\) and integrating,
\[
0=\int_a^b\{r^2(\phi'_l)^2+[l(l+1)-r^2]\phi_l^2\}\,dr>0,
\]
because \(l(l+1)\ge56>b^2\). Thus the COMPLETE resonant set is exactly \(\{0,3\}\). No simplicity assumption on the full shell eigenspace is made; all seven m modes at l=3 remain.

The Wronskian \(j_l y'_l-j'_l y_l=r^{-2}\) follows from the radial ODE and its elementary initial modes. It yields
\[
\phi'_l(a)=-a^{-2},\quad
E_0=Q,\quad E_3=Q^4\frac{15-6b^2}{15-6a^2}<0,\quad
\phi'_l(b)=-1/(b^2 E_l)\quad(l=0,3). \tag{3}
\]
Indeed \(a=T_*/b<5/6\), and \(b>6\), proving the sign of \(E_3\). Also
\[
\alpha E_0=\beta E_3=-b^{-2},\qquad
\operatorname{Im}E_l=-\phi_l(b)/|H_l(a)|^2. \tag{4}
\]
These prove the seed and normal assertions in section 1.

## 3. Correct analytic dual and genuine centered controls

Fix \(\sigma>0,\ s=1/4,\ T=\sigma+\log(b/a)\). On S2 set
\[
\|h\|_{H_\rho^s}^2=\sum_{l,m} e^{2\rho l}(l+1)^{2s}|h_{lm}|^2.
\]
Use the REAL Hilbert input
\(X=(H_\sigma^s(\mathbb R)\cap\ker\ell)\oplus H_T^s(\mathbb R)\oplus\mathbb R^5\)
and realification \(Y=H_T^s(\mathbb C)\).
The five finite coordinates are z-speed, u-speed, chi-speed and the two real Q-control speeds at the zero-control base. None is a physical phase knob.
The true barycenter derivative is
\[
\ell(h_A)=\frac3{4\pi}\int_{S^2}\mu h_A\,d\omega,\quad\ell(\mu)=1.
\]
Thus only the inner \(l=1,m=0\) coefficient is removed. The geometry pullbacks are the exact sphere maps \(a\omega,b\omega\); their physical Jacobians are \(a^2,b^2\).

Let \(W_\rho\) have diagonal \(e^{\rho l}(l+1)^s\). A smooth physical density \(\psi\) on \(r=b\) defines
\[
\Lambda_\psi(F)=b^2\operatorname{Re}\int_{S^2}\bar\psi F\,d\omega.
\]
Its analytic Riesz vector is \(b^2W_T^{-2}\psi\), and its dual norm is
\(b^2\|W_T^{-1}\psi\|_2\). It is NOT \(\psi\) with the unweighted L2 norm.

With \(\bar E\) denoting the diagonal conjugate multiplier, the physical coefficients of its two geometry functionals, relative to unit-sphere measure, are
\[
d_\psi=-b^2\operatorname{Re}(\bar A_n\bar E\psi),\qquad
o_\psi=b^2\operatorname{Re}(\bar B_n\psi). \tag{5}
\]
The squared geometry dual norm is
\[
\|W_\sigma^{-1}P_{\ker\ell}d_\psi\|_2^2+
\|W_T^{-1}o_\psi\|_2^2. \tag{6}
\]
The finite-coordinate part adds the squares of the actual full response pairings. For the physical surface-measure adjoint \(E_{\rm surf}^*=(b^2/a^2)\bar E\); formula (5) already includes the a2 input integration, hence the b2 factor. This distinction fixes the possible Jacobian error.

Multiplication by a fixed spherical polynomial is bounded at every fixed positive width: it shifts l by at most its degree, preserves m up to finitely many shifts, and its blocks are bounded by its L2 multiplier norm. Fixed-radius \(E_l=Q^{l+1}(1+o(1))\) makes \(E:H_\sigma^s\to H_T^s\) bounded. The finitely many lower multipliers are exact. This is a bounded full operator, not a finite-rank approximation.

## 4. Incoming Green realization with exact jumps and radiation

For any finite harmonic density \(\psi=\sum\psi_{lm}Y_{lm}\), define
\[
Z_\psi(r,\omega)=
\begin{cases}
-b^2\sum\overline{E_l}\phi_l(r)\psi_{lm}Y_{lm},&a<r<b,\\
-b^2\sum\phi_l(b)\dfrac{\overline{H_l(r)}}{\overline{H_l(a)}}\psi_{lm}Y_{lm},&r>b .
\end{cases} \tag{7}
\]
It solves Helmholtz off the source sphere, vanishes at a, is continuous at b, and is incoming outside. Since
\(\phi_l\overline{H'_l}-\phi'_l\overline{H_l}=\overline{H_l(a)}/r^2\),
\[
\partial_rZ|_{b+}-\partial_rZ|_{b-}=-\psi,\qquad
\partial_rZ|_a=(b^2/a^2)\bar E\psi. \tag{8}
\]
Thus it is the actual incoming Dirichlet-Green layer with source
\((\Delta+1)Z=-\psi\delta_{r=b}\), not a separately chosen two-phase field. Uniqueness follows mode by mode for this finite construction; the usual incoming exterior uniqueness also gives the same Green realization for smooth or L2 densities.

In the convention \(Z(r\theta)=e^{-ir}F_\psi^-(\theta)/(4\pi r)+O(r^{-2})\), its individual far-field coefficients are
\[
(F_\psi^-)_{lm}=-4\pi b^2\phi_l(b)\frac{i^{l+1}}{\overline{H_l(a)}}\psi_{lm}. \tag{9}
\]
At l=0,3 these vanish for EVERY source density. At every other l the multiplier is nonzero.

Green's identity then gives, with the actual source sign in (8),
\[
\int_{\partial B}\bar\psi\,Mf\,dS
=\int_{S_R}[\bar Z\partial_r f-f\partial_r\bar Z]\,dS.
\]
For the original unit plane this equals \(\overline{F_\psi^-(-e_3)}\). This is consistent with the direct finite coefficient pairing of (1), and carries every angular mode.

## 5. Complete finite-angular rigidity, including nonzonal controls

Suppose \(\psi\) is a finite spherical-harmonic density and satisfies BOTH real adjoint equations
\[
\operatorname{Re}(\bar B_n\psi)=0,\qquad
\operatorname{Re}(\bar A_n\bar E\psi)=0. \tag{10}
\]
Write \(e^{-i\chi}\psi=X+iY\) with real spherical polynomials. Put
\(C=\alpha+\beta uP_3,\ D=\beta vP_3\). The first equation is \(CX+DY=0\).

In the real polynomial coordinate ring of S2 this implies
\(\alpha X=-\beta P_3(uX+vY)\), so \(X=P_3R\) for a real spherical polynomial R. Substitution and cancellation of the nonzero polynomial P3 give \(Y=-CR/(\beta v)\). Therefore
\[
\psi=i B_n V
\]
for a REAL spherical polynomial V. This is an algebraic consequence of (10), not division through possible complex zeros of B0.

Let N be the highest harmonic degree of a nonconstant V and let \(V_N\ne0\). The highest-degree part of the inner real defect is at degree N+6, and equals a nonzero real scalar times
\[
\operatorname{Im}E_{N+3}\,
\Pi_{N+6}\big[P_3\,\Pi_{N+3}(P_3V_N)\big]. \tag{11}
\]
The scalar is \(-b^2\gamma\beta|\zeta|^2\). Other terms have degree at most N+3, or cannot reach N+6.

Both indicated highest-degree multiplication maps are injective. To check this, use solid homogeneous harmonic representatives. If the top harmonic of the product of a nonzero harmonic of degree N and the nonzero degree-three solid harmonic vanished, the product would be divisible by \(x_1^2+x_2^2+x_3^2\), by harmonic decomposition. That rank-three quadratic is irreducible over C, hence prime in the polynomial ring; neither nonzero harmonic factor is divisible by it. This contradiction proves injectivity.

By (2)-(4), \(N+3\ge4\) is nonresonant, so (11) cannot vanish. Thus N=0 and
\[
\psi=i c B_n,\qquad c\in\mathbb R. \tag{12}
\]
Conversely (4) verifies (10) for (12). Its field is \(Z=i cU\) in the shell and zero outside; it is the nonradiating current mode. All genuine incident variation pairings with it vanish.

There is a useful equivalent physical conclusion. If a smooth/L2 real boundary annihilator has a finite spherical-harmonic incoming FAR FIELD, (9) and the complete resonance classification force its density to have finite support as well. Hence its far field is zero and its density is (12).

In particular, at this actual seed a nonzero P0-P6 far-field proposal is impossible even before imposing both real constraints: its degree-zero coefficient conflicts with (9). A finite-angular proposal avoiding l=0,3 still cannot satisfy the two real boundary conditions unless its far field vanishes. This is scoped to the seed. It is not an assertion about an unconstructed positive-t or endpoint state.

## 6. Actual radiating tests and every admitted parameter column

For \(N\ge8\), set
\[
\psi_N=iB_nY_{N0}. \tag{13}
\]
This is a physical smooth density with the incoming realization (7). It is radiating: its degree-N density coefficient is \(i e^{i\chi}\alpha\ne0\), and degree N is nonresonant. Its outer real constraint vanishes pointwise EXACTLY. Let \(d_N=d_{\psi_N}\).

The full defect has support \(N-6\le l\le N+6,m=0\). Thus its inner centering projection does nothing. Nonaxisymmetric geometry controls are not discarded: their pairing is exactly zero by axial symmetry of this particular functional and the complete operator.

At this base, \(M\partial_uq_0=M\partial_\chi q_0=0\), since the exact seed has the same two walls for every u,chi. The actual source-center column is \(MR\), \(R=(\partial_3-i)q_0\). The identity
\[
\partial_3(j_lP_l)=\frac l{2l+1}j_{l-1}P_{l-1}
-\frac{l+1}{2l+1}j_{l+1}P_{l+1}
\]
shows that after resonance cancellation its mismatch has only degrees 1,2,4. The old controls have actual mismatches
\[
MQ_j=e^{i\chi}\gamma\zeta P_j/(\alpha v),\quad j=1,2.
\]
They are legitimate regular modes: their nonzero denominators follow from \(\phi_1(b),\phi_2(b)\) in (2), not the old finite certificate. Since the density in (13) has degrees N and N±1,N±3, its MINIMUM degree is N-3≥5. Consequently it annihilates every admitted finite column as a full complex pairing, in particular as a real pairing.

This accounts for all derivatives in the augmented source at the chosen state: \(\epsilon=1,\alpha_j=0,z=0\), so terms multiplying alpha_j in its lambda and z derivatives vanish there. Away from this state they must be reinstated. Along any later path s requires the actual equation \(\dot z=s/(1-t)\); the present calculation supplies no such path.

Let \(m_{kN}=\int_{S^2}Y_{k0}P_3Y_{N0}\). It is real, symmetric and supported on k=N±1,N±3. The top coefficient \(m_{N+3,N}>0\) tends to 5/16, as follows by applying the Legendre three-term recurrence three times. Directly from (5),
\[
(d_N)_{N+3,0}
=b^2\gamma m_{N+3,N}
\{v[\beta\operatorname{Re}E_{N+3}-\alpha\operatorname{Re}E_N]
-u[\beta\operatorname{Im}E_{N+3}+\alpha\operatorname{Im}E_N]\}. \tag{14}
\]
This is an exact surviving physical defect. The double P3 term has even degree shift and cannot contribute to this odd shift. In particular this term must not be deleted by invoking the old common-phase calibration.

## 7. Analytic normalization and measurement of the TRUE forcing

Only fixed-argument radial asymptotics are imported here:
\[
j_l(x)\sim x^l/(2l+1)!!,\qquad
y_l(x)\sim-(2l-1)!!x^{-l-1}\quad(l\to\infty,\ x>0\ \text{fixed}). \tag{15}
\]
Source identifier: NIST-DLMF-Ch10; arXiv id not applicable; equation/theorem ids 10.19.1-2 and spherical definitions 10.47.3-4. The complete cylindrical statements are, for fixed nonzero positive x and real nu→infinity,
\(J_\nu(x)\sim(2\pi\nu)^{-1/2}(ex/(2\nu))^\nu\) and
\(Y_\nu(x)\sim-\sqrt{2/(\pi\nu)}(ex/(2\nu))^{-\nu}\);
\(j_l=\sqrt{\pi/(2x)}J_{l+1/2}\), \(y_l=\sqrt{\pi/(2x)}Y_{l+1/2}\).
Stirling's formula gives (15). The j estimate is also immediate from its entire series with absolute remainder bounded by
\(\exp(x^2/[2(2l+3)])-1\). These are fixed-radius estimates, not bounds uniform over unknown moving geometries.
Primary pages: https://dlmf.nist.gov/10.19 and https://dlmf.nist.gov/10.47.
Relevant equations and their precise fixed-argument hypothesis were downloaded and read under B/downloads, LOCAL_ONLY.

It follows that
\[
\operatorname{Re}E_l\sim Q^{l+1}>0,\qquad
\operatorname{Im}E_l=o(Q^{l+1}),\qquad |E_l|=O(Q^{l+1}). \tag{16}
\]
Because \(\beta>0,\alpha<0,v>0\), the first bracket in (14) has two terms of the SAME positive sign. The imaginary correction is lower order, uniformly for the compact u range. Therefore
\[
cQ^N\le |(d_N)_{N+3,0}|\le CQ^N
\]
for all sufficiently large N, with fixed positive c,C. Every other coefficient is bounded by CQ^N and lies in the stated finite band.

Consequently the exact formula (6), with all finite-column components zero, gives
\[
c e^{-TN}N^{-s}\le\|L_{\rm centered,aug}^*\Lambda_{\psi_N}\|
\le C e^{-TN}N^{-s}. \tag{17}
\]
Here the notation means the adjoint evaluated on the analytic Riesz vector of the functional. Similarly, the exact coefficient \(i e^{i\chi}\alpha\) at degree N and the finite support give
\[
c e^{-TN}N^{-s}\le\|\Lambda_{\psi_N}\|_{Y^*}
\le C e^{-TN}N^{-s}. \tag{18}
\]
Thus NORMALIZED functionals have adjoint norms bounded above and below by positive constants. This explicitly rejects (13) as an analytic near-annihilator sequence. Its unweighted small defect is insufficient and, on this scale, misleading.

The numerator is not replaced by an arbitrary source. From (1) and (13) the actual signed forcing pairing is exactly
\[
\eta_N:=\Lambda_{\psi_N}(e)
=-b^2\operatorname{Im}\left\{
e^{-i\chi}\left[\alpha f_{N0}
+\beta\bar\zeta\sum_{k=N\pm1,N\pm3}m_{kN}f_{k0}\right]\right\}. \tag{19}
\]
All coefficients in this finite functional are coefficients of the COMPLETE plane mismatch. From the j series and (16),
\[
|f_{l0}|\le C\sqrt{l+1}\frac{b^l}{(2l+1)!!}
\]
for large l. Hence
\[
\frac{|\eta_N|}{\|L_{\rm centered,aug}^*\Lambda_{\psi_N}\|}
\le C N^{s+1/2}e^{TN}\frac{b^{N-3}}{(2N-5)!!}\longrightarrow0. \tag{20}
\]
Fixed exponential width cannot defeat this factorial decay.

The actual numerator need not vanish. At chi=0 and u=17/200, along even N, the k=N-3 term dominates the sum and
\[
|\eta_N|\sim b^2\beta u\,m_{N-3,N}
\sqrt{4\pi(2N-5)}\,\frac{b^{N-3}}{(2N-5)!!}>0. \tag{21}
\]
To verify dominance, (16) makes \(E_l j_l(a)/j_l(b)=O(Q^{2l+1})\); successive same-parity regular coefficients have ratio O(l^-2). The degree N-3 coefficient has phase \(i^{N-3}=\pm i\), and \(\operatorname{Im}(\bar\zeta(\pm i))=\pm u\ne0\). All higher terms are lower order. This measures the true forcing, including its nonzero signal, rather than concluding from a singular value alone.

These formulas concern purely geometric cost: every finite auxiliary column pairs to zero. They yield no divergence of the necessary inner geometry cost. They also supply no upper bound for solving the complete forcing. A bounded ratio on this one family is not a bound on all analytic duals.

## 8. Final scoped theorem and the first open arrow

**Scoped theorem.** At the exact nonconstant-phase auxiliary seed specified in section 1:

1. Every real boundary annihilator with a finite spherical-harmonic density, or with a finite spherical-harmonic incoming far field and a smooth/L2 boundary density, is the nonradiating mode \(i cB_n\). This includes all nonzonal real geometry controls.
2. The genuine radiating densities \(iB_nY_{N0}\), \(N\ge8\), have incoming realization (7), satisfy the outer real constraint pointwise, and annihilate all the actual z,lambda,Q columns. Their complete inner defect and correct analytic-dual norm satisfy (14),(17),(18).
3. They do not form normalized analytic near-annihilators, and their true affine-forcing cost ratios tend to zero by (19)-(21).

**Proof.** Sections 1-7 establish all three assertions from the exact two-wall state, complete harmonic transfer, physical jumps, finite rational algebra and the stated fixed-radius radial asymptotics.

**Scope limitations.** No original-plane matching pair, positive-t affine state, general exclusion, full radiating-kernel classification, new right inverse or nonlinear continuation is proved. No old SECTION or certificate acceptance is inherited. The finite-polynomial restriction and this explicit family cannot represent all infinite-angular analytic duals. The result is a rigorously derived rejection of two candidate adjoint mechanisms, not a new terminal bridge.

**First open arrow.** Produce a source-specific analytic range/cost estimate, or a realized obstructing dual, for the complete affine forcing at an actual positive-t centered state beyond the previously controlled local section.

For original fixed k,d, choose Oe3=d and y=kO^T x. Materials scale by 1/k and rotate by O; gradients scale by k, surface measure by k^-2 and normal velocities by 1/k for the corresponding dimensionless deformation. Both walls, all modes and all zero/nonzero conclusions survive this fixed similarity. k is never a control.

**Reproduction.** Check the displayed J,K recurrence and determinant reduction (2), the Wronskian in (8), finite harmonic supports and coefficient (14), then apply the precise fixed-radius asymptotics to (17)-(21). evidence/radial_exact_polynomials.js uses only BigInt rational polynomial operations; its output checks (2) only. No scattering computation, collocation, optimization, large interval search or service verdict is involved.

