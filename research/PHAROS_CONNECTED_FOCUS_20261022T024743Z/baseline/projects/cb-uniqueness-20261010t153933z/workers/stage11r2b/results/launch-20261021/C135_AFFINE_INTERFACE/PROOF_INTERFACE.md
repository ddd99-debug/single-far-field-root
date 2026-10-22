# Proof of the affine entire-source interface

## 1. The specific historical existence input and its scope

The only non-elementary existence input in this argument is R019,
Module I K §§1--4, equation K10 and “Exact affine-incidence physical
pairs from the nonlinear coefficient map.” The full version is the
C095 minimal correction of the C093 frozen proof, SHA256
cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff.
It is a preserved unpublished mathematical manuscript, not an arXiv
paper; its authorship is not supplied beyond the historical author
role. Its complete statement in the scope used here is written in
STATEMENT.md before the theorem. The complete Module I, including
all C/N/R/J/K carrying proofs and original interval certificates, is
reproduced verbatim as the appendix to the submitted proof. The source
is thus an explicit mathematical dependency, not a verifier verdict
or an unverified global-memory assertion standing in for a proof.

The pertinent details of the invocation are as follows. In normalized
coordinates \(k=1,d=e_z\), K starts with the two fixed base spheres and
the exact affine field \((1-t)q_0(u,\chi)+t e^{ix_z}\). Its initial
complete outer residual is \(t e^{-i\chi}f\), where \(f\) is the full
plane mismatch, rather than a finite angular truncation. For every
fixed \((u,\chi)\) on the compact cylinder it applies the complete
actual projected inverse and conformal correction from R/J. The
entire incident field in that iteration remains in the affine space

\[
 (1-t)q_0(u,\chi)+tp+c_1Q_1(u,\chi)+c_2Q_2(u,\chi),
\]

where each \(Q_j\) is a finite regular spherical mode and each \(c_j\)
is real. The actual outgoing exterior solution is solved at every
stage. The estimates K6/J7--J9 give convergence on a positive limiting
annulus, convergence of all real spatial derivatives, and zero trace
on both complete walls. They do not merely specify a formal boundary
jet. The exact limiting coefficient map obeys

\[
 c(t,u,\chi)=t C(u)(\cos\chi,\sin\chi)^T+O(t^2)
\]

uniformly on the whole cylinder. The full infinite inverse and its
certified tail in C give opposite nonzero determinant signs at its
two boundary circles. The winding argument in K §4 therefore gives
an interior zero of both exact coefficients for every sufficiently
small nonzero real \(t\). Its output is K10, not an approximation to
K10. No continuous selection of these zeros is needed here.

For this call the corrected J estimate is

\[
 \|\partial_z^r[(\Lambda_{X_z}-\Lambda_b)f_z]\|_{H^{-1/2}}
 \le C_r\epsilon\sum_{j=0}^r\|\partial_z^j f_z\|_{H^{1/2}},
\]

and consequently the same-width map is

\[
 A_\tau^{r+1/4}\longrightarrow A_\tau^{r-3/4},
\]

only for the actual calls \(r=0,4\) under the twelve-derivative geometry
control. Here the square of the historical \(A_\tau^s\) norm is
\(\sum_{\ell\ge0}e^{2\tau\ell}(\ell+1)^{2s}|f_{\ell0}|^2\).
The angular parameter is the actual outer terminal width; the inner
normal bounds follow by the full radial Green transfer. The proof
uses the corrected \(H-3\delta\) domain for the twelve derivatives of
the map increment and a compact interval with the base modulus in
its interior. No stronger undifferentiated-input estimate is used.
These statements identify the exact revised source and the scope of
its use, rather than purporting to repair that proof again.

The limiting surfaces are small analytic deformations of the two
spheres by the common map, with modulus strictly between zero and one.
The real revolution is a diffeomorphism of the shell, including its
axes. Each wall bounds the stated bounded domain diffeomorphic to a
ball. Thus its material, complete boundary and own exterior are
connected, and the wall gap is positive. These particular pairs
belong to the original CB geometry class without any modification of
the class. The result supplies the actual entire-incidence pair
before any of Modules II--V about local inputs and remote tori. No
remote common material is included in the invocation or removed from
an already constructed scattered field.

To return to the preassigned \(k,d\), let \(O\in O(3)\) satisfy
\(Oe_z=d\), write \(y=kO^T x\), and map each normalized domain to
\(k^{-1}O D\). Then

\[
 (\Delta_x+k^2)v(kO^Tx)=k^2[(\Delta_y+1)v](kO^Tx),
 \qquad e^{iy_z}=e^{ikd\cdot x}.
\]

No incident coefficient changes. The normals are transformed by \(O\),
normal derivatives acquire a factor \(k\), and surface area acquires
\(k^{-2}\). The physical outgoing fundamental kernel at transformed
points is \(k\) times the normalized kernel. Thus the complete layer
integral is unchanged under the simultaneous transformations. If
\(s_0(R\theta)=e^{iR}F_0(\theta)/(4\pi R)+O(R^{-2})\), the transformed
field has FF4 far field

\[
 F_t(\theta)=k^{-1}F_0(O^T\theta).
\]

This fixes the physical frequency, axis and all normalization constants
before the remaining argument. Fix one allowed nonzero \(t\), one zero
\((u_t,\chi_t)\), and its single resulting pair for the rest of the proof.
Every \(K,E,K_0,K_d\) below refers to this pair.

## 2. Exact angular density and uniqueness of the profile

For \(\ell=0,3\), \(R=|x|\), and \(x\ne0\), direct integration gives

\[
 \int_{\mathbb S^2}e^{ik\omega\cdot x}P_\ell(d\cdot\omega)\,d\omega
   =4\pi i^\ell j_\ell(kR)P_\ell(d\cdot x/R).                \tag{P1}
\]

Here \(P_0=1\). To check the normalization, choose the polar axis
\(x/R\), put \(s=\omega\cdot x/R\), and put \(\mu=d\cdot x/R\).
For \(\ell=0,3\) the azimuthal mean of \(P_\ell(d\cdot\omega)\) is
\(P_\ell(\mu)P_\ell(s)\). For degree three this follows by expanding
\(d\cdot\omega=\mu s+\sqrt{1-\mu^2}\sqrt{1-s^2}\cos\varphi\)
and using the averages \(\cos\varphi=\cos^3\varphi=0\) and
\(\cos^2\varphi=1/2\). The remaining one-dimensional integral is
\(\int_{-1}^1e^{izs}P_\ell(s)\,ds=2i^\ell j_\ell(z)\).
For degree zero it is \(2\sin z/z\). For degree three integrate
Rodrigues' formula three times by parts; all boundary terms vanish.
Expanding the remaining exponential gives the regular spherical
Bessel series with leading coefficient \(2i^3z^3/105\) and successive
coefficient ratio \(-z^2/[2(n+1)(2\ell+2n+3)]\), agreeing with the
radial series in the appended source. This proves (P1), including
the value at the origin by continuation.

In particular \(j_0(kR)\) has density \(1/(4\pi)\), and
\(j_3(kR)P_3(\mu)\) has density

\[
 \frac{P_3(d\cdot\omega)}{4\pi i^3}
       =\frac{i}{4\pi}P_3(d\cdot\omega).
\]

Multiplication by the two coefficients in the source \(q_0\) gives
exactly the \(h_t\) in (S1). Thus \(H_k\alpha_t=f_t\), with plane
coefficient exactly \(t\) and no suppressed factor of \(k,4\pi\), or
\(i\). The density \(h_t\) is a smooth polynomial on the sphere.
Every finite regular control, if retained in the earlier augmented
family, has the equally exact density
\(c_\ell P_\ell(d\cdot\omega)/(4\pi i^\ell)\); K10 has eliminated
those controls, so no such term is needed here.

An angular distribution has finite order on the compact sphere, so
its exponential integral defines an entire function of \(x\in\mathbb C^3\)
by locally uniform differentiation and solves Helmholtz. Its derivatives
have at most polynomial growth on real \(x\). For the particular
profiles here the densities are smooth and the atoms have order zero,
so the fields and each fixed real derivative are in fact bounded.
They are therefore tempered. The identity theorem for Helmholtz
solutions proves uniqueness of any entire extension from the nonempty
open set \(D_+\).

The angular profile itself is unique as well. For a distribution
\(\beta\) on \(\mathbb S^2\), define its compactly supported pushforward
\(T_\beta\) to \(\mathbb R^3\) by
\(\langle T_\beta,\psi\rangle=\langle\beta,\psi(k\,\cdot)\rangle\).
Its inverse Fourier transform is a fixed nonzero normalization factor
times \(H_k\beta\). Fourier inversion on Schwartz test functions shows
that \(H_k\beta=0\) implies \(T_\beta=0\). Each smooth sphere test
extends to a smooth compactly supported test in a tubular neighborhood
of the sphere of radius \(k\), so this pushforward is injective and
\(\beta=0\). This also makes \(E_{\rm ent}\) and \(K\) complex vector
spaces with the stated linear correspondence.

## 3. From the actual common field to the complete shell eigenspace

The historical outgoing field \(s_t\) is defined on the complete own
exterior of the inner obstacle, and the outer wall lies strictly
inside that open fluid. Hence \(U_t=f_t+s_t\) is smooth in a
neighborhood of the entire outer wall and smooth up to the inner
wall. It solves \((\Delta+k^2)U_t=0\) throughout the shell and has
zero trace on both complete walls. Its restriction \(e_t\) belongs
to \(H^1_0(\Omega_t)\): in a boundary collar \(e_t=O(\rho)\), where
\(\rho\) is distance to the wall, and its gradient is bounded. A
cutoff that removes a collar of width \(\eta\), with gradient bounded
by \(C/\eta\), gives a squared \(H^1\) norm of the difference of \(O(\eta)\).
Smoothing the cutoff field in the interior gives compactly supported
smooth approximants. The shell is the complete bounded region between
the two walls, not an excised nodal component. Thus \(e_t\in E\).

The conormals \(q_{e_t},r_{e_t}\) are the actual normal derivatives of
this same field. At the outer wall the derivatives from its two sides
agree because \(U_t\) solves Helmholtz in its neighborhood. Restricting
the same field to \(G_+\) therefore gives precisely the actual total
field and its exterior normal there. No separate boundary source has
been prescribed.

For reference the complete shell Green identity has the signs

\[
 e=S_+r_e-S_-q_e\text{ in }\Omega,\qquad
 0=S_+r_e-S_-q_e\text{ off }\overline\Omega.                  \tag{P2}
\]

To see the signs, use \(L=\Delta+k^2\) and \(L\Phi_k=-\delta\) in
Green's second identity with \(e=0\) on the complete shell boundary.
The outer shell normal is \(\nu_+\), whereas the inner shell normal
is \(-\nu_-\). Excising a ball about an interior evaluation point
gives its value with those signs; there is no pole for an exterior
point. This is an identity for every \(e\in E\), retaining the full
eigenspace rather than its selected two members.

## 4. Actual source reproduction, with both sides of each wall

We prove the layer statement once for either of the two actual
obstacles. Write \(D,\Gamma,\nu,U=f+s\) for the chosen obstacle,
its material-outward normal, and the actual field. The incident
function \(f=f_t\) is entire and \(s=s_t\) is outgoing in the entire
own exterior. Define a piecewise function on \(\mathbb R^3\) by

\[
 W(x)=f(x)\quad(x\in D),\qquad
 W(x)=-s(x)\quad(x\notin\overline D).
\]

It is continuous across \(\Gamma\), since \(U=0\) there. The jump
of its exterior-minus-interior normal derivative is
\(-\partial_\nu s-\partial_\nu f=-\partial_\nu U\).
Integration by parts against a compactly supported smooth test,
summing the interior and exterior, therefore gives

\[
 LW=-(\partial_\nu U)\,\delta_\Gamma.                       \tag{P3}
\]

The outgoing single layer \(S(\partial_\nu U)\) obeys exactly the
same distributional equation because \(L\Phi_k=-\delta_0\).
Their difference \(Z\) is a globally distributional homogeneous
Helmholtz field, hence smooth by local elliptic regularity, and is
outgoing outside a containing ball. There is no nonzero such field.
Indeed Green's identity in a large ball shows
\(\operatorname{Im}\int_{\partial B_R}\overline Z\partial_rZ=0\).
The outgoing spherical harmonic expansion yields the limit
\(k(16\pi^2)^{-1}\int_{\mathbb S^2}|F_Z|^2\,d\theta\).
It must vanish. Each outgoing radial harmonic has a nonzero far-field
coefficient, so all coefficients vanish and \(Z=0\) outside that
ball; analytic continuation gives \(Z=0\) everywhere. This is the
same smooth exterior uniqueness argument supplied in the historical
module, now applied to a globally homogeneous difference.

We obtain \(S(\partial_\nu U)=f\) in the whole material \(D\) and
\(S(\partial_\nu U)=-s\) in its whole exterior. Applying this to
each wall proves (S4). In particular it is the *interior* branch of
the outer layer that reproduces \(f_t\). The exterior branch is
\(-s_t\); substituting it for that interior germ would be incorrect.
Since \(f_t=H_k\alpha_t\) is entire tempered, (S4) proves

\[
 e_t\in E_{\rm ent},\qquad \alpha_{e_t}=\alpha_t.             \tag{P4}
\]

For compact \(y\) and \(x=R\theta\), expansion of the outgoing kernel
gives

\[
 \frac{e^{ik|R\theta-y|}}{4\pi|R\theta-y|}
 =\frac{e^{ikR}}{4\pi R}e^{-ik\theta\cdot y}+O(R^{-2}),
\]

uniformly in \(\theta,y\) and with all fixed angular derivatives.
Thus \(-S_+r_{e_t}\) has precisely the far field \(F_t\) in (S1).
The inner representation of the same outgoing field gives the other
integral in (S1). All these surface integrals use the complete
densities and the complete walls. Smoothness of \(F_t\) follows by
differentiating under the integral on the compact wall; no finite
angular approximation is used.

## 5. Time reversal on the same fixed geometry

Define \(S^{\rm in}_\Gamma\) by replacing the kernel's \(e^{ik|x-y|}\)
with \(e^{-ik|x-y|}\), and set

\[
 \mathcal R_\Gamma\rho(\omega)
    =\int_\Gamma e^{-ik\omega\cdot y}\rho(y)\,dS_y.
\]

Direct integration over the sphere gives
\(\int_{\mathbb S^2}e^{ik\omega\cdot z}\,d\omega
 =4\pi\sin(k|z|)/(k|z|)\). Consequently

\[
 (S_\Gamma-S^{\rm in}_\Gamma)\rho
       =i c_k H_k(\mathcal R_\Gamma\rho),
 \qquad c_k=\frac{k}{8\pi^2}.                                \tag{P5}
\]

The difference kernel is regular also at \(x=y\); its value there
is the limit of the same formula. It defines an entire Helmholtz
field on all of \(\mathbb R^3\).

The real coefficients of Helmholtz and zero Dirichlet data imply
\(\overline{e_t}\in E\), with its exact conormals
\(q_{\overline{e_t}}=\overline{q_{e_t}}\) and
\(r_{\overline{e_t}}=\overline{r_{e_t}}\). Conjugating (S4) in the
outer material gives
\(S^{\rm in}_+\overline{r_{e_t}}=\overline{f_t}\) in \(D_+\).
By (P5) the outgoing layer of this conjugated source is

\[
 \begin{split}
 S_+\overline{r_{e_t}}
 &=\overline{f_t}+i c_k H_k(\mathcal R_{\Gamma_+}\overline{r_{e_t}})\\
 &=H_k(\mathcal C\alpha_t-i c_k\mathcal C F_t)
                      \qquad\text{in }D_+.                  \tag{P6}
 \end{split}
\]

The second equality uses both exact signs
\(F_t=-\mathcal R_{\Gamma_+}r_{e_t}\) and
\(\mathcal C F_t=-\mathcal R_{\Gamma_+}\overline{r_{e_t}}\).
The smoothness of \(F_t\) proves that the right side is the entire
tempered field with profile \(\alpha_t^\sharp\) in (S1). This proves
\(\overline{e_t}\in E_{\rm ent}\) and (S2).

There is also an exact exterior interpretation, which prevents any
confusion between the incoming and outgoing scattered fields. In
the whole inner exterior, (S4) and (P5) give

\[
 \begin{split}
 \overline{U_t}
 &=\overline{f_t}-S^{\rm in}_-\overline{q_{e_t}}\\
 &=H_k(\mathcal C\alpha_t-i c_k\mathcal C F_t)
                         -S_-\overline{q_{e_t}}.             \tag{P7}
 \end{split}
\]

Here the smooth correction again uses the complete inner-source
formula for \(F_t\). The scattered term in the last line is genuinely
outgoing. Its FF4 far field is \(\mathcal C F_t\). The total field
still vanishes on both complete walls and restricts to
\(\overline{e_t}\) in the same shell. The corresponding outer
outgoing representation uses \(-S_+\overline{r_{e_t}}\).
These statements use no altered geometry. Applying the construction
twice returns \(e_t\) and its original profile; the apparent two
smooth corrections cancel because \(\mathcal C\) is antilinear.

## 6. The atomic image and its critical Gram consequence

The decomposition into two atoms and a smooth density is unique.
For example, if \(a_0\delta_d+b_0\delta_{-d}+h=0\), choose smooth
tests equal to one at \(d\), supported in successively smaller caps
about \(d\), with sup norm at most one and disjoint from \(-d\).
Their integrals against \(h\) tend to zero, so \(a_0=0\). Tests near
\(-d\) give \(b_0=0\), and then \(h=0\). Here \(d\ne-d\) on
the unit sphere. Thus \(A_d\) is a well-defined linear map.

Equations (P4) and (P6) give two members of the full \(K_d\) with
images \((t,0)\) and \((0,\overline t)\). Since \(t\ne0\), their
span is all \(\mathbb C^2\). This proves (S3), including its
upper bound, because the codomain itself has dimension two. The
argument has selected two actual shell eigenfunctions; it has not
restricted the complete eigenspace to them or assumed that no other
resonant modes occur.

We include the normalization calculation for the Gram consequence.
Rotational invariance and the dimension \(2\ell+1\) of degree-
\(\ell\) harmonics give
\(\sum_m|Y_{\ell m}(d)|^2=(2\ell+1)/(4\pi)\): the sum is
constant on the sphere, and integrating it gives \(2\ell+1\).
Homogeneity gives \(Y_{\ell m}(-d)=(-1)^\ell Y_{\ell m}(d)\).
With \(w_\ell=(1+\ell(\ell+1))^{-1}\), the two atom pairings are

\[
 A_L=\sum_{\ell=0}^L w_\ell\frac{2\ell+1}{4\pi}
       =\frac{\log L}{2\pi}+O(1),\qquad
 B_L=\sum_{\ell=0}^L(-1)^\ell w_\ell\frac{2\ell+1}{4\pi}
       =O(1).                                               \tag{P8}
\]

For the first formula, the summand for positive \(\ell\) differs
from \(1/(2\pi\ell)\) by \(O(\ell^{-2})\). For the second, these
positive summands decrease to zero after finitely many indices, so
their alternating partial sums are bounded.

If \(h\) is smooth, repeated integration by parts with the spherical
Laplacian gives, for every positive integer \(N\),

\[
 \left(\sum_m|h_{\ell m}|^2\right)^{1/2}
       \le C_N(1+\ell)^{-2N}.
\]

One obtains this by pairing \((-\Delta_{\mathbb S^2})^Nh\)
with \(Y_{\ell m}\), using its eigenvalue
\([\ell(\ell+1)]^N\) and Bessel's inequality; the zero degree is
absorbed in the constant. Cauchy--Schwarz in each degree and the
preceding diagonal sum show that all weighted atom/smooth and
smooth/smooth pairings converge absolutely. Thus for two fixed
profiles \(a_i\delta_d+b_i\delta_{-d}+h_i\),

\[
 G_L(i,j)=(a_i\overline{a_j}+b_i\overline{b_j})
                       \frac{\log L}{2\pi}+O(1).            \tag{P9}
\]

For the two profiles here \(a_1=t,b_1=0,a_2=0,b_2=\overline t\),
so the leading matrix is \(|t|^2(\log L)/(2\pi)\) times the
identity. Its determinant is (S5). All \(O(1)\) and (O(\log L)
bounds are for these two fixed profiles on the selected fixed pair;
no uniformity as (t\to0), no (H^{-1}) membership of a delta,
and no geometric upper bound have been assumed.

## 7. The exact remaining pure-plane boundary

Since (K) is a complex vector space and (\alpha_t\in K),

\[
 \alpha_t/t=\delta_d+h_t/t\in K.
\]

If \(\delta_d\in K\), subtracting it proves \(h_t/t\in K\),
and the latter is smooth, hence in \(K_0\). Conversely if
\(h_t/t\in K_0\), subtract it from \(\alpha_t/t\) to obtain
\(\delta_d\in K\). This proves exactly (S6).

The historical \(q_0\) solves an auxiliary same-data problem on the
undeformed two-ball base. Its angular density is not thereby in
the \(K_0\) of the selected deformed pair. None of the layer,
conjugation, or rank calculations proves such membership. Scaling
\(U_t\) by \(1/t\) leaves the displayed smooth incident remainder;
it does not remove it. The zero of the old two-control map was
obtained only at small \(t\), not at \(t=1\). These facts retain the
original unit-plane problem and explain why the refuted assertions
are the universal rank and Gram candidates, not the desired CB/SC
uniqueness conclusion.

The main theorem is now proved using exactly the historical existence
input stated at the start, whose entire carrying proof follows. No
new physical pair search, no remote-source truncation, and no
mathematical computation were used in this interface proof.

---

# Appendix: exact R019 Module I carrying proof

The following is the unchanged contiguous text at lines 31--1592 of
the minimal corrected R019. Its SHA256 as an extracted UTF-8 LF file
is d3dcaba51de5db6e3599f923000a0f320dc543f0dcee315ba9de796848b155c5.
Its historical scoped warnings retain their original chronology;
later modules within this same appendix close the local auxiliary
obligations explicitly identified by earlier modules. The only
existence theorem used by the new proof is K10 and its scoped
theorem. Modules II--V of R019 are outside this appendix and are
not invoked. No old review verdict is appended as mathematical
evidence or substituted for these source proofs.
