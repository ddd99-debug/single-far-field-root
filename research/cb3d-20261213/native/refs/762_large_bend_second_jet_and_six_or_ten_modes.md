# The quadratic incident-angle jet and a lateral second-order state forced by true three-dimensional bent-ring matches

## Statement

Take distinct fixed smooth bounded Jordan materials \(P,Q\) in their common meridian plane \((x,z)\). Their translated sections rotated about the axis are genuine smooth three-dimensional CB solids \(P_R,Q_R\), with connected material, whole boundary and exterior. Assume equality of the complete complex far fields of these two bodies at radii \(R_n\to\infty\) and wavenumbers \(k_n\to k>0\), using just the unit axial plane at each index. Neither nesting nor connected common fluid is required. Write \(p_z=e^{ikz},\ p_x=e^{ikx}\) in the planar comparison problem and define the planar incidents
\[
 b_z=xp_z/2,\quad c_z=(-x^2/8-iz/(8k))p_z,\quad
 h_x=(-x+ik z^2)p_x/4,\quad b_x=z p_x .
\]
These are entire free Helmholtz solutions. In particular \(c_z\) is the second incidence-angle derivative of the physical planar unit plane at the axial direction, divided by \(8k^2\). Let
\(\mathcal J_x=\operatorname{span}_{\mathbb C}\{p_x,b_x,h_x\}\).
Call a planar incident matched when the true two-dimensional outgoing Dirichlet problems of \(P,Q\) have identical complete planar far fields for that incident at \(k\).

In addition to the exactly matched incidents \(p_z,b_z\), some \(c_z+B\), \(B\in\mathcal J_x\), must be matched. Furthermore let \(a\) be the common planar far-field coefficient at observation \(-e_x\) for \(p_z\), in the scale of the combined potential below. If \(a\ne0\), then \(p_x\) and some \(a h_x+u b_x+v p_x\) are matched for complex scalars \(u,v\). In this case \(B\) in the preceding assertion may be chosen a multiple of \(b_x\). Even when \(a=0\), the proof gives the precise other lateral state and the possible mixture \(B\) along each phase-convergent subsequence.

Consequently every nonempty private planar component \(W\) of either own fluid minus the closure of the unbounded planar common fluid has Dirichlet multiplicity at least **six** at \(k^2\), counted over the reals, and at least **ten** if \(a\ne0\). Some such component exists. Thus throughout a compact positive band, every sufficiently large three-dimensional bend distinguishes \(P_R,Q_R\) if any one fixed such \(W\) has all multiplicities in the squared band \(\le5\). Bound nine suffices if the lateral coefficient of \(P\) does not vanish at the candidate eigenfrequencies with multiplicity 6 through 9. These conclusions permit frequency retuning throughout the band. The planar incidents are deductions about the fixed sections, with no change to the original three-dimensional experiments.

## Proof

We give the second-order calculation and include the complete first-order kernel construction in an appendix. Put \(t=1/R\) and \(\kappa=k_n\) at the actual indices. On the fixed bounded planar component \(W\), meridian conjugation gives the potential \(-1/[4(R+x)^2]\) and an actual eigenfunction with eigenvalue \(\kappa^2\). Uniformly on \(W\) this potential equals \(-t^2/4+O(t^3)\). Min-max and isolation of the limiting eigenvalue (details in the appendix) sharpen the retuning rate to
\[
                 \kappa^2=k^2-t^2/4+O(t^3).                        \tag{1}
\]
In particular this argument requires no analytically chosen branch of frequencies. It follows by Taylor expansion on compacts that the scaled axial incident is
\[
            \sqrt{1+tx}\,e^{i\kappa z}=p_z+t b_z+t^2 c_z+O(t^3).    \tag{2}
\]

**The complete second-order kernel.** In the notation of the appendix \(b=|X-Y|\), \(T=2\sqrt{(R+x)(R+x')}\). The near angular part of the gauge-symmetric Green kernel has expansion
\[
 G_{2,\kappa}(b)+T^{-2}\partial_{\kappa^2}G_{2,\kappa}(b)
                       + O_{C^1}(T^{-4}(1+\log T)),                \tag{3}
\]
on fixed bounded meridian sets, where \(G_{2,\kappa}=iH_0^{(1)}(\kappa b)/4\). The remainder is \(C^1\) across the diagonal. To verify it, take the same smooth cutoff \(\chi(s/T)\) as in the appendix. In its difference multiplier subtract the extra term \(s^2/(2T^2)\), integrating the resulting full-line polynomial moments as outgoing oscillatory integrals. The Fourier reduction in the longitudinal variable gives
\[
 \frac1{2\pi}\int_0^\infty
 \frac{e^{i\kappa\sqrt{s^2+b^2}}}{\sqrt{s^2+b^2}}\cos(us)\,ds
                 =G_{2,\sqrt{\kappa^2-u^2}}(b),\qquad |u|<\kappa .
\]
For example Fourier transform the outgoing three-dimensional Green equation at a longitudinal frequency \(u\), first with strictly positive absorption; the two-dimensional outgoing/decaying solution is unique. Taking the real limiting absorption gives the identity, analytic near \(u=0\). With absorption, differentiation twice at zero is justified, and convergence of the differentiated expressions also follows from the nonstationary integrations below or from the analytic Hankel expression. The added \(s^2/(2T^2)\) term thus contributes exactly \(T^{-2}\partial_{\kappa^2}G_{2,\kappa}\).

For the remainder multiplier \(B(s)=\chi(s/T)(1-(s/T)^2)^{-1/2}-1-s^2/(2T^2)\), on \(0<s<T\), its \(j\)-th \(s\)-derivative through \(j=4\) is \(O(s^{4-j}/T^4)\) by Taylor expansion near zero and scaling on the cutoff transition. On \(s\ge T\) it is \(-1-s^2/(2T^2)\). For \(s\le2\) integration of the difference and its first \(X-Y\) derivatives is \(O(T^{-4})\) as in the appendix. On \(s\ge1\) cut off smoothly and integrate four times by parts against \(e^{i\kappa\sqrt{s^2+b^2}}\); its phase derivative is bounded away from zero there, with successive differentiated inverse factors \(O(s^{-j})\). Thus the last amplitude is bounded by \(C/(sT^4)\) for \(2\le s\le T\), and by \(C(s^{-5}+T^{-2}s^{-3})\) for \(s>T\). Integration and the fixed cutoff transition give the bound (3). The oscillatory integrations may be defined by smooth large-radius cutoffs; derivatives on a terminal cutoff at scale \(S\to\infty\) give vanishing errors after these four integrations for fixed \(T\). They agree with absorption, obtainable by the same integration by parts with the complex phase \((\kappa+i\epsilon)\sqrt{s^2+b^2}\), followed by dominated convergence after the integrations. A first \(b\)-vector derivative on \(s\ge1\) introduces a bounded symbol of order \(-1\) as in the appendix; a first \(T\)-derivative has at least the same decay since differentiated multiplier estimates cost another \(T^{-1}\). This proves the claimed first derivatives. On compact \(b\)-sets \(\partial_{\kappa^2}G_{2,\kappa}\) and its next frequency derivative are bounded in \(C^1\), since the frequency-independent leading logarithmic singularity cancels and \(b^2\log b\) has a bounded first derivative. Now \(T^{-2}=t^2/4+O(t^3)\) with first spatial derivatives of the error also \(O(t^3)\); using (1), (3) is \(G_{2,k}+O_{C^1}(t^3)\) after its singular term.

For the other angular part write
\[
   D=\sqrt{(2R+x+x')^2+(z-z')^2}=\sqrt{T^2+b^2},\qquad
   \gamma=\frac{e^{-i\pi/4}}{4\sqrt{\pi\kappa R}}\,e^{2i\kappa R}.
\]
Stationary phase at the opposite azimuth produces
\[
 \frac{e^{-i\pi/4}e^{i\kappa D}}{\sqrt{8\pi\kappa D}}
                  [1+C(\kappa)/T+O(T^{-2})] .                     \tag{4}
\]
The \(C^1\) residual after multiplying by the leading factor is \(O(T^{-5/2})\). In detail the phase divided by \(T\) and the amplitude about \(\phi=\pi\) depend only on \(b^2/T^2\) and \(\kappa\), smoothly on a compact parameter range. The exact leading stationary coefficient is as displayed from the second derivative \(-\kappa T/(4D)\) and the amplitude \(T/(8\pi D)\). The next relative coefficient divided by \(T\) is a smooth function of \(b^2/T^2,\kappa\), so replacing it by its value \(C(\kappa)\) at \(b=0\) costs \(O(T^{-3})\). Standard one-dimensional stationary phase through two terms has uniform remainder also for parameter derivatives. For the radial derivative one may first factor out \(e^{i\kappa D}\), make the smooth quadratic coordinate in the phase divided by \(T\) at its nondegenerate maximum, and apply the Taylor stationary expansion; differentiating in \(T\) there inserts a vanishing quadratic factor in the integral plus smooth parameter derivatives. Away from the maximum arbitrary inverse powers follow by nonstationary integration. This proves the asserted \(C^1\) bound for (4).

Expanding the distance as \(D=2R+x+x'+t(z-z')^2/4+O(t^2)\), with smooth first derivatives, (1) and (4) imply that the full meridian kernel is
\[
 K_R=G_{2,k}+\gamma [K_0+tK_1]+o_{C^1}(t^2),                    \tag{5}
\]
where \(K_0=p_x(X)p_x(Y)\), and, with a scalar \(c\) depending only on \(k\),
\[
 K_1=h_x(X)p_x(Y)+p_x(X)h_x(Y)
       -\tfrac{ik}{2}b_x(X)b_x(Y)+c\,p_x(X)p_x(Y).                \tag{6}
\]
Indeed the relative linear coefficient in (4) is \(c-(x+x')/4+ik(z-z')^2/4\), while changing \(\kappa\) to \(k\) in its bounded-coordinate plane factors costs \(O(t^2)\). The phase in \(\gamma\) is kept at its actual \(\kappa\). Formulas (5),(6) refer to a \(C^1\) remainder after subtraction of the indicated singular kernel.

**Recursion for the actual matched analytic states.** Work with the same scaled combined trace \(\partial_{\nu_Y}-i\eta\) and the ordinary planar density \(\varphi_g\) at \(k\) for any planar incident \(g\), as in the appendix. Define the two known maps on incident waves, separately for each \(D=P,Q\),
\[
         (T_j^Dg)(X)=\int_{\partial D}
                 (\partial_{\nu_Y}-i\eta)K_j(X,Y)\varphi_g(Y)\,ds_Y,
                           \qquad j=0,1.
\]
They give entire waves, \(T_0^Dg=a_D(g)p_x\) and \(T_1^Dg\in\mathcal J_x\). If \(g\) matches, then the two \(T_0g\)'s agree and the two \(T_1g\)'s agree as entire functions. To see the latter, the generating test \(e^{-ik\theta\cdot Y}\) at \(\theta=-e_x\) and its first two observation-angle derivatives span \(p_x(Y),b_x(Y),h_x(Y)\): take \(\theta(\alpha)=(-\cos\alpha,-\sin\alpha)\) and differentiate \(e^{ik(x'\cos\alpha+z'\sin\alpha)}\). In particular \(h_x\) is a constant multiple of its second derivative. The independence of the prefactor from observation direction and the combined-layer formula mean that the test integrals are the corresponding full far-field derivatives. This uses the response to the same incident \(g\), not an extra equality premise.

For each \(D\), suppress its index temporarily. To error \(o(t^2)\) in the true scaled total on every fixed exterior compact, the total is \(U_D[g_{\rm eff}]\) for the following ordinary planar incident:
\[
 g_{\rm eff}=
  (I-\gamma T_0-\gamma t T_1)^{-1}(p_z+t b_z+t^2c_z).             \tag{7}
\]
For instance restrict all the operators to the finite span of the listed axial and lateral polynomials times their planes, on which their norms are bounded. The geometric inverse exists for large \(R\). Insert the planar density \(\varphi_{g_{\rm eff}}\) in the actual scaled boundary equation. By (2),(5) its residual is \(o(t^2)\), since its free incident differs from the physical incident by exactly \((\gamma T_0+\gamma tT_1)g_{\rm eff}\) to that error. Boundedness of the actual inverse, established in the appendix, gives the same error for the density. Field evaluation off the wall and (5) prove (7).

Let \(g=p_z,\ b=b_z,\ q=c_z\). Through total order two, taking \(\gamma=O(\sqrt t)\), (7) expands as
\[
\begin{split}
g_{\rm eff}={}&g+\gamma T_0g+t b+\gamma^2T_0^2g\\
 &+\gamma t (T_1g+T_0 b)+\gamma^3T_0^3g\\
 &+t^2q+\gamma^2 t (T_1T_0g+T_0T_1g+T_0^2 b)+\gamma^4T_0^4g+o(t^2).
\end{split}                                                       \tag{8}
\]
Compare the two genuine total fields on every compact in the unbounded planar common fluid. As in the first-order proof, \(g\) is matched, \(A=T_0g=a p_x\) is common and matched (including zero), and \(b\) is matched. All \(T_0^jg\) in (8), \(j\ge1\), are common matched functions: if \(a=0\) they vanish, and otherwise the far fields for \(p_x\) coincide, so repeated applications give common multiples of \(p_x\).

The first new term is \(\gamma t H\), where \(H=T_1g+T_0 b\) is common because \(g,b\) match. All earlier terms including \(\gamma^3T_0^3g\) cancel exactly. Since \(|\gamma|\asymp\sqrt t\), division by \(\gamma t\) and passage to the limit show \(H\) is matched. Formula (6) gives \(H=a h_x+u b_x+v p_x\) with some scalars for the specified pair. The remaining mixed term has common incident \(L=T_1A+T_0H\in\mathcal J_x\), since both \(A,H\) match. The \(\gamma^4\) term again cancels. Extract any subsequence for which \(\gamma^2/t\to\xi\) (its modulus tends to \(1/(16\pi k)\)). Dividing the difference by \(t^2\) yields that \(q+\xi L\) is matched. If \(a\ne0\), \(p_x,H\) are already matched and \(H\) contains a nonzero \(h_x\) coefficient; subtracting their multiples leaves a matched \(q+\tilde c b_x\). This proves the exact jet conclusions. This cancellation never divides by an unproved nonzero sideways coefficient.

Each matched incident gives two real planar Dirichlet states at \(k^2\) on every \(W\) as in the appendix. Independence is determined by the incident labels at infinity. Without any extra condition there are at least three complex labels with leading distinct axial orders \(0,1,2\) in \(p_z,b_z,c_z+B\), where \(B\) has only the lateral label. With \(a\ne0\) add two lateral labels \(p_x,H\) of distinct orders 0 and 2. A real linear dependence would make the real part of the corresponding complex exponential polynomial \(O(|(x,z)|^{-1/2})\) at infinity; each genuinely scattered part has this decay. Such a polynomial must vanish identically. To verify the fact, restrict to a ray from the origin whose direction makes the scalar frequencies from \(\pm e_x,\pm e_z\) distinct and does not annihilate the top homogeneous polynomial of any nonzero coefficient, excluding finitely many directions on the circle. Divide by the largest power of distance and average its squared modulus along the ray to isolate the top coefficients, then descend in degree. Distinct ordered highest axial polynomials rule out dependence across the three axial labels, followed by the independent lateral ones. Thus all six or ten real states are independent, also on every \(W\) by own-fluid continuation. Compactness and (1) imply the eventual band exclusions.

### Appendix. Complete first-order physical reduction

# A large circular bend forces two complete planar incident states and, at nonzero lateral scattering, a third

## Statement

Let \(P,Q\) be distinct fixed bounded smooth Jordan materials in a plane with coordinates \((x,z)\), with their complete boundaries. Revolve each translated section \((R+x,z)\) around the \(z\)-axis, obtaining solid rings \(P_R,Q_R\) when \(R\) is large. At each comparison use one original three-dimensional incident plane of coefficient one, with \(d=e_z\), at any \(k_R>0\), and the complete complex far field. A common rigid rotation realizes any preassigned incidence; incidence in the opposite axial orientation can likewise be incorporated by changing \(z\). Both finite materials, entire smooth boundaries and own exteriors are connected. The sections may cross or nest and there may be hidden common fluid.

Suppose there is an unbounded sequence \(R_n\to\infty\) with exact matching columns at \(k_n\) in a compact positive band. At **each** subsequential limiting \(k>0\) the actual ordinary two-dimensional outgoing sound-soft scattering problems for \(P,Q\) have the same complete planar far field for both of the independent Helmholtz incident waves
\[
                      p_z=e^{ikz},\qquad x e^{ikz}.                 \tag{1}
\]
The second means equality of the **first derivative with respect to incidence angle** of the complete planar plane-wave far fields at the axial direction. If their common planar far field for \(p_z\) is nonzero at observation \(-e_x\), they also match exactly for the orthogonal unit plane \(p_x=e^{ikx}\).

Let \(E\) be the unbounded planar common fluid. On either side \(j\) take any nonempty bounded component \(W\) of its own planar fluid minus \(\bar E\). Each such Dirichlet eigenspace at \(k^2\) has real dimension at least four, or at least six when the lateral coefficient is nonzero. At least one \(W\) exists. Thus if even one such chamber has planar multiplicity at most three at every eigenvalue in the given squared band, the two genuine three-dimensional columns differ throughout the band at every sufficiently large major radius. Dimension at most five suffices if the indicated lateral coefficient of \(P\) is nonzero at all candidate eigenfrequencies of dimension four or five. No simplicity or moment splitting of planar eigenvalues is required for these exclusions. The angle derivative and orthogonal plane in (1) and its consequence are deduced in the planar limit from the original sequence; no auxiliary three-dimensional illumination is measured.

## Proof

**The retuning rate is required.** Rellich and continuation give equality of the real three-dimensional totals on the outer common fluid. By rotation invariance of both geometries and the axial plane all totals are independent of azimuth. Every compact path of the unbounded planar common fluid going to a fixed large outer circle can be lifted in the meridian half-plane \(R+x>0\) for large \(R\). In fact the whole common exterior section there is the unbounded planar component intersected with that half-plane: excursions of a path beyond the axis can be bypassed in the free vertical strip left of both compact sections. Rotations give no new paths between distinct meridian-fluid components. All bounded \(W\) in the statement are in a fixed bounded planar box and away from the axis for large \(R\). Some such component exists because distinct regular-open materials differ on an open patch outside the other's closure.

For any genuine three-dimensional match, \(\sqrt{1+x/R}\,U_{j,R}\) solves on \(W\)
\[
 [-\Delta_{x,z}-(4(R+x)^2)^{-1}]v=k_R^2 v
\]
with zero Dirichlet trace. At the side's own wall this is its physical condition; at a boundary point in its own fluid it follows by continuation from \(E\) to the other wall's trace. There are no matching assumptions in a bounded joint-fluid pocket. Truncation of each continuous real phase away from zero followed by smoothing inside \(W\) gives \(H^1_0(W)\); the gradients are bounded on each compact housing up to the true smooth wall. Unique continuation excludes vanishing of the total on \(W\). The potential differs from zero by \(O(R^{-2})\) on the fixed box. By min-max the corresponding ordinary planar Dirichlet entry differs from \(k_R^2\) by at most \(C/R^2\). Compact Sobolev embedding on zero extensions holds irrespective of the boundary of \(W\). On a subsequence \(k_n\to k>0\), local finiteness of the planar spectrum now implies
\[
                         |k_n-k|\le C/R_n^2.                       \tag{2}
\]
This rate will separate a term of size \(R^{-1}\) from possible motion of the actual frequency.

**The rotational Green kernel to smaller error than the reciprocal bend radius.** For target \(X=(x,z)\), source \(Y=(x',z')\) in any fixed compact meridian sets, set \(\rho=R+x,\ \rho'=R+x',\ b=|X-Y|,\ T=2\sqrt{\rho\rho'}\). Use the outgoing three-dimensional Green function \(\Phi_3(r)=e^{i\kappa r}/(4\pi r)\), \(\kappa\) in a fixed compact positive band. Its angular average with both square-root weights is
\[
 K_R(X,Y)=\sqrt{\rho\rho'}\int_{-\pi}^{\pi}
 \Phi_3\!\left(\sqrt{b^2+T^2\sin^2(\phi/2)}\right)d\phi .
\]
For \(\Phi_2(b)=iH_0^{(1)}(\kappa b)/4\) this kernel has the expansion
\[
 \begin{split}
 K_R(X,Y)&=\Phi_2(b)+\gamma_R e^{i\kappa x}e^{i\kappa x'}+\mathcal E_R(X,Y),\\
 \gamma_R&=\frac{e^{-i\pi/4}}{4\sqrt{\pi\kappa R}}\,e^{2i\kappa R},
 \qquad \|\mathcal E_R\|_{C^1}=O(R^{-3/2}+R^{-2}\log R).          \tag{3}
 \end{split}
\]
The difference extends in \(C^1\) across the diagonal on these fixed compact sets. The kernel and both first spatial derivatives before subtraction are understood away from the diagonal.

Here are details of the error bound. In the near half of the angular integral use \(s=T|\sin(\phi/2)|\) and cut off with a smooth function \(\chi(s/T)\) which is one up to \(1/4\) and zero beyond \(1/2\). The term being subtracted is
\[
       \frac1{2\pi}\int_0^\infty
       \frac{e^{i\kappa\sqrt{s^2+b^2}}}{\sqrt{s^2+b^2}}\,ds
                    =\Phi_2(b)\quad (b>0).
\]
For example substitute \(s=b\sinh u\) in Hankel's integral, first with absorption and then its outgoing limit. [NIST DLMF 10.9.10](https://dlmf.nist.gov/10.9.E10)
The difference has the same oscillatory integral with multiplier
\[
 B_T(s)=\chi(s/T)(1-(s/T)^2)^{-1/2}-1
\]
where the first term is extended by zero beyond its cutoff. For \(s\le T\), \(|B_T|\le C s^2/T^2,\ |\partial_s B_T|\le Cs/T^2,\ |\partial_s^2 B_T|\le C/T^2\); for \(s\ge T\) it is exactly \(-1\). On \(s\le2\) the difference and its first spatial derivatives are \(O(T^{-2})\) after integration. For instance the potentially worst \(b\) derivative has integrand bounded by \(CT^{-2}s^2 b/(s^2+b^2)^{3/2}\) plus a bounded lower-order integral. It tends to zero at \(b=0\) by dominated convergence. The \(T\)-derivative of the multiplier costs an extra \(T^{-1}\).

On \(s\ge1\) insert a fixed complementary smooth cutoff \(\psi(s)\). Integrate twice by parts using the phase derivative \(\kappa s/\sqrt{s^2+b^2}\). After the first integration the amplitude is, up to a constant, \((B_T\psi/s)'\); after the second it is the derivative of \(\sqrt{s^2+b^2}(B_T\psi/s)'/s\). The latter has integral of its absolute value \(O((1+\log T)/T^2)\): from 2 to \(T\) use \(C/(sT^2)\), from \(T\) to infinity use \(C/s^3\), with the fixed cutoff transition \(O(T^{-2})\). No endpoint at infinity survives; alternatively use a smooth cutoff and pass to the limit. The same estimates hold after a first \(T\) derivative by the multiplier bounds and its first two \(s\)-derivatives. A first vector derivative in \(X-Y\) through \(b\) multiplies the original integrand on \(s\ge1\) by a bounded smooth factor \((i\kappa-1/\sqrt{s^2+b^2})(X-Y)_j/\sqrt{s^2+b^2}\) with its \(s\)-derivatives costing successive \(1/s\) factors. Thus the two integrations have the same or better estimates.

On the other angular portion, separated from \(\phi=0\), the phase divided by \(T\) is \(\kappa\sqrt{(b/T)^2+\sin^2(\phi/2)}\), smooth with a single nondegenerate stationary point at \(\pi\) on the periodic circle. At \(\pi\) the original amplitude is \(T/(8\pi\sqrt{T^2+b^2})\); the second derivative of the phase divided by \(T\) is \(-\kappa T/(4\sqrt{T^2+b^2})\). One-dimensional stationary phase gives
\[
        \frac{e^{-i\pi/4}}{\sqrt{8\pi\kappa T}}
                          e^{i\kappa T}+O(T^{-3/2})
\]
uniformly on our compact sets. Indeed replacing \(\sqrt{T^2+b^2}\) by \(T\) in the phase costs \(O(T^{-3/2})\) after the leading prefactor. Uniform stationary phase follows by a smooth quadratic coordinate at \(\pi\), Taylor expansion of the amplitude and integration by parts off this point. It applies also to a first \(b\) or \(T\) derivative of the integral by differentiating under the angular integral; the differentiated phase yields bounded smooth amplitudes with the same uniform derivative bounds. At the stationary point these agree with derivatives of the leading coefficient and phase to \(O(T^{-3/2})\). Finally \(T=2R+x+x'+O(R^{-1})\) with identical order for the first spatial derivative of the error. These estimates give (3).

**The first two single-passage terms and the returning field.** For either fixed section \(D=P,Q\), use a physical combined potential on its rotated wall with source kernel \(\partial_{\nu_{3,Y}}\Phi_3+[\nu_x'(Y)/(2\rho')-i\eta]\Phi_3\), for fixed real \(\eta>0\). Multiply the target total by \(\sqrt{\rho/R}\) and its axisymmetric physical density by \(\sqrt{\rho'/R}\). The resulting meridian potential \(L_R\) on the scaled density has kernel **exactly**
\[
                         (\partial_{\nu_Y}-i\eta) K_R(X,Y).
\]
Indeed differentiation of the factor \(\sqrt{\rho'}\) in \(K_R\) supplies \(+\nu_x'/(2\rho')\), while the physical surface element is \(\rho'\,d\phi\,ds_Y\). The exterior jump of the double layer is \(+I/2\) with the material-outward normal and \(\Phi\) chosen above. The small real single-layer addition only selects a representation of the same homogeneous-fluid Dirichlet scatterer.

Write \(L_D\) for the ordinary planar combined potential and \(A_D=I/2+\mathcal K_D-i\eta\mathcal S_D\) for its exterior trace on the smooth curve \(\partial D\). This is invertible on continuous boundary data, uniformly on the compact positive band. For completeness the double layer has compact boundary part on smooth curves, the single layer has an integrable logarithmic kernel and is compact, and a homogeneous kernel solution has zero exterior potential by outgoing uniqueness. Interior jump relations then give the homogeneous impedance problem with nonzero imaginary coupling. Its imaginary Green identity kills the trace, hence the conormal, giving zero interior solution and zero density. Invertibility and norm continuity in positive \(\kappa\) give uniform bounds. The same combined field is treated in [Kress, *Boundary integral equations in time-harmonic acoustic scattering*](https://users.flatironinstitute.org/~ahb/m126w12/public_html/Kress1991MCM_BIE_acoustic_scatt_numerics_review.pdf).

For any entire incident \(g\) let \(\varphi_g=-A_D^{-1}g|_{\partial D}\), so \(U_D[g]=g+L_D\varphi_g\). Define
\[
  \Lambda_D(\varphi)=\int_{\partial D}(\partial_{\nu_Y}-i\eta)e^{i\kappa x'}\varphi(Y)\,ds_Y,
                  \qquad a_D(g)=\Lambda_D(\varphi_g).
\]
This is the planar far-field amplitude at observation \(-e_x\) for \(g\), with the universal nonzero two-dimensional Green asymptotic prefactor divided out. Consequently full planar response equality implies equality of the corresponding \(a_D(g)\). With \(t=1/R\), (3) gives in boundary operator norm and in the field on every fixed exterior compact
\[
             L_R=L_D+\gamma_R p_x\Lambda_D+o(t) .
\]
For the boundary operator this compares the principal compact parts and includes the identical jumps in the full trace. The error follows directly by integrating the continuous first-derivative remainder on the fixed smooth curve. The boundary trace to solve is thus invertible for large \(R\) by small perturbation. Lifting its solution gives a true outgoing three-dimensional field with the required boundary condition, which by exterior uniqueness is exactly the physical field.

The scaled actual incident is \(p_z+(t/2)xp_z+O(t^2)\) on compacts, with gradients when needed. Here \(p_x,p_z\) temporarily use the running wavenumber \(\kappa\). Solving the preceding boundary equation to second order in \(\gamma_R=O(\sqrt t)\) and substituting into the evaluation gives
\[
 \begin{split}
 \sqrt{1+tx}\,U_{D_R}
  ={}& U_D[p_z]+\gamma_R a_D(p_z)U_D[p_x]
    +\gamma_R^2 a_D(p_z)a_D(p_x)U_D[p_x]\\
    &\quad+\frac t2\,U_D[xp_z]+o(t).                              \tag{4}
 \end{split}
\]
Explicitly the scaled density is
\(\varphi_{p_z}+\gamma_R a_D(p_z)\varphi_{p_x}
 +\gamma_R^2 a_D(p_z)a_D(p_x)\varphi_{p_x}+(t/2)\varphi_{xp_z}+o(t)\).
Multiplication by the actual exterior-trace operator gives minus the scaled incident with residual \(o(t)\); its uniformly bounded inverse proves this expansion. The potential term \(\gamma_R p_x\Lambda_D\) then supplies the missing incident part of each \(U_D[p_x]\) in (4). The errors are uniform on compact positive frequency bands and on each fixed compact subset of the true planar exterior. The planar totals and their \(a_D\) depend smoothly on the real \(\kappa>0\) there by analytic dependence of the combined equation. In particular on the matching subsequence (2) allows evaluation of all planar quantities in (4) at their fixed limiting \(k\) with error \(O(t^2)=o(t)\). Keep \(\gamma_R\) at the actual \(\kappa=k_n\); its magnitude is bounded above and below by constants times \(\sqrt t\).

On each compact subset of \(E\) the left sides for \(P,Q\) coincide for all large \(n\), by the meridian path property. Passing to the limit in (4) gives equality of their total fields for \(p_z\) throughout \(E\), in particular equality of complete planar far fields and \(a_P(p_z)=a_Q(p_z)=a\). Subtract this leading equality, divide by \(\gamma_R\) and take the limit to obtain \(a(U_P[p_x]-U_Q[p_x])=0\) there. If \(a\ne0\), equality for this incident again gives \(a_P(p_x)=a_Q(p_x)\). Hence the terms of orders \(\gamma_R\) and \(\gamma_R^2\) in the difference (4) vanish identically at the limiting \(k\): when \(a=0\) both terms vanish on both sides, and when \(a\ne0\) both planar responses just identified coincide. Dividing by \(t\) now yields equality for \(x p_z\) throughout \(E\). Since \((\partial_\alpha e^{ik(z\cos\alpha+x\sin\alpha)})_{\alpha=0}=ikx e^{ikz}\), linearity and the differentiable planar far-field map give precisely the angular derivative assertion.

Finally on every \(W\) of the statement, the two real quadratures from each of these planar solutions vanish on the entire boundary by the same own-trace and common-exterior argument. They lie in \(H^1_0(W)\), and are real planar Dirichlet eigenfunctions. They are independent over the reals. Any real linear dependence would continue in the connected own planar fluid to infinity. Its incident part is \(\Re[(A+Bx)e^{ikz}+C e^{ikx}]\), with \(C=0\) if only the first two incidents are used. Its scattered part is \(O(|(x,z)|^{-1/2})\), since each is a radiating field with compact boundary source even for the polynomially weighted incident. Fix \(z\) with \(\Re(Be^{ikz})\ne0\) if \(B\ne0\) and let \(x\to+\infty\), which is impossible, so \(B=0\). The remaining distinct plane directions \(\pm e_z,\pm e_x\) are linearly independent modulo decaying fields, for example by taking growing-disk averages of the squared modulus. This gives \(A=C=0\). Compactness of the frequency band proves the stated eventual exclusions by contradiction and subsequence extraction.

The earlier bending-fixed-meridians-spectral-flow.md supplied a planar spectral multiplicity and compressed first-moment test but no matched planar scattering states beyond the limiting eigenfunctions. The C095 circle operator and continuation 106/T011 studied an \(O(R^{-1/2})\) three-dimensional-to-disk limit and specific remote controllers. Here the coherent return at the opposite point of the full circle and the reciprocal-radius term of the actual scaled plane determine the added exact two-dimensional scattering identities. They do not decide a single unrestricted three-dimensional pair.
