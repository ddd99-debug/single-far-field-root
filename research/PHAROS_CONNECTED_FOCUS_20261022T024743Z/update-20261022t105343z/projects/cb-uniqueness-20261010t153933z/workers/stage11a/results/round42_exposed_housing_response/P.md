# Proof and the exact stopping point

execution_backend: PHAROS. stage11a round42.
**AUTHOR_UNVERIFIED.** This proof is internal to the single S.md
object. No new lemma is a verified predecessor. The accepted
construction input is **be009316fe50f7a8**; the original-source and
outgoing uniqueness conventions are **edce6d1507222d53**, part 1.
The only use of **3079f11ab880c409** is the scalar compatibility
near the end. No N41 or N42 author estimate is assumed.

## 1. What is kept from the seed

The seed uses a fixed enclosing truncation sphere and its complete
outgoing DtN. The bilinear form, with no conjugation, is symmetric.
At the actual root its three moment-normalized lifts satisfy
\[
 -(\Delta+k^2)w_{h,j}=\sum_i(Z_h)_{ij}\sigma_{h,i},\qquad
 \ell_{h,i}(w_{h,j})=\delta_{ij}.
                                                               \tag{P1}
\]
Their sources lie in the cavity, away from P and \(\Gamma_C\).
The complete complementary space is the kernel of all three
moments, and its form inverse has a bound independent of small h
at the frozen design. It is not a projected three-mode replacement
for the exterior PDE. The complementary total field satisfies
\[
 -(\Delta+k^2)v_h=-\sum_i(b_h)_i\sigma_{h,i},\qquad
 \ell_h(v_h)=0 .
                                                               \tag{P2}
\]
It has the original incident plane outside the truncation sphere.
The full homogeneous total field is \(U_h=v_h+w_h\alpha_h\),
\(Z_h\alpha_h=b_h\). Its full radiation identity is
\[
 Z_h=\operatorname{Re}Z_h-ikF_h^*F_h,\qquad
 (b_h)_j=4\pi(F_h)_j(-d).                                     \tag{P3}
\]
Here \(F_h=w_h^\infty\). Thus
\(M_h=A_m-ik(F_h/t)^*(F_h/t)\), and \(M_h^{-1}\) is uniformly
bounded because the limiting full Gram G is positive.

The accepted aperture measures
\[
 d\mu_{h,j}=t^{-1}w_{h,j}|_{\Gamma_C}\,dS
\]
are supported on shrinking neighborhoods of the finite \(y_p\),
have uniformly bounded total variation, and have aperture masses
converging to \(r_{p,j}\). Their supports have diameter at most
\(C_mh\). On \(G_C\) one has the exact representation
\[
 H_{h,j}(x)=\int_{\Gamma_C}P_y(x)\,d\mu_{h,j}(y).                \tag{P4}
\]
Also
\[
 v_h-V=\mathcal P\tau_h,\quad
 \operatorname{supp}\tau_h\subset\{\hbox{apertures}\},\quad
 \|\tau_h\|_{L^1(\Gamma_C)}\le C_mh^3.                         \tag{P5}
\]
These identities include every aperture trace and every outgoing
angular component. They are stronger information than just
convergence on the distant observation collar.

## 2. Exposed conormals and their actual scale

Choose a slightly larger fixed patch around \(\overline P\), still
separated from all \(y_p\). On its product with small neighborhoods
of those points, the kernel
\[
 (x,y)\longmapsto
 \partial_{\nu_C,x}P_y(x),\qquad x\in\Gamma_C,
                                                               \tag{P6}
\]
is smooth, including every fixed tangential x and y derivative.
Here no value on the kernel diagonal is used. To justify this
from the fixed exterior problem, localize the source near a mouth.
The resulting field solves homogeneous Helmholtz with zero
Dirichlet data near P. Fixed-boundary local Dirichlet estimates,
applied on nested patches, bound all its normal and tangential
derivatives. The separated Green kernel has the same estimates
with y derivatives, since differentiating its separated source
is legitimate in the fixed exterior solver. This is the usual
off-diagonal consequence of the fixed solver and elliptic
estimates already used in the accepted seed, not an estimate on
a degenerating tube junction.

Differentiate (P4) in this fixed patch. For each fixed s, bounded
total variation, convergence of the finitely many masses, and
the mean-value estimate in the y variable give
\[
 \|K_h-K\|_{C^s(\overline P)}
 \le C_{m,s}\{e_{\rm mass,m}(h)+hM_{\rm TV,m}\}\longrightarrow0 .
                                                               \tag{P7}
\]
Apply (P6) to (P5) to get
\[
 \|\partial_{\nu_C}v_h-q_V\|_{C^s(\overline P)}
 \le C_{m,s}h^3.                                             \tag{P8}
\]
Finally \(q_h=\partial_{\nu_C}v_h+K_h^tc_h\) and \(c_h\to c\).
This proves (1). There is no division by t in the resulting q_h.
The factor t in each exposed lift conormal cancels the factor
\(t^{-1}\) in the actual resonant amplitude. The buried-cap
asymptotic is irrelevant on this patch.

## 3. Exact complementary decomposition for nonzero boundary data

Let \(a\) be any smooth complex boundary value supported in P.
Choose an ambient extension \(\mathcal L a\) in a fixed collar
of P, disjoint from all tubes and the cavity moments, with
\[
 \|\mathcal L a\|_{H^1}\le C_m\|a\|_{H^{1/2}(\Gamma_C)},\quad
 \ell_h(\mathcal L a)=0.
                                                               \tag{P9}
\]
A fixed smooth boundary has a bounded Sobolev extension in this
collar: in a flattened chart use the decaying Fourier extension
with a cutoff, then a finite partition of unity. This construction
has no h-dependent chart. Only the exterior restriction is used
as boundary data; its ambient extension permits the fixed
\(\Gamma_C\) trace estimate below.

Use the complete complementary inverse to subtract the unique
zero-wall, zero-moment solution whose form pairing cancels
that of \(\mathcal L a\) on every complementary test. Call the
result \(R_ha\). It has trace a on P, trace zero on the rest of
the material wall, zero moments, and
\[
 B_h(R_ha,t_0)=0\quad(t_0\hbox{ in the whole complement}),\qquad
 \|R_ha\|_{H^1}\le C_m\|a\|_{H^{1/2}}.                       \tag{P10}
\]
The bound refers to the ambient extension just constructed.
The far-field continuation is outgoing. The construction retains
the finite Lagrange volume source needed for its zero moments;
it does not pretend that \(R_ha\) is homogeneous in the cavity.
It is homogeneous on \(G_C\).

The difference between \(R_ha|_{\Gamma_C}\) and a is supported
only on the apertures. Their total area is \(O_m(h^2)\).
The fixed trace embedding \(H^1\to H^{1/2}(\Gamma_C)\to L^4\),
followed by Hölder, gives
\[
 \|R_ha|_{\Gamma_C}-a\|_{L^1}
 \le C_m h^{3/2}\|a\|_{H^{1/2}}.                            \tag{P11}
\]
The extension \(\mathcal L a\) is zero near those apertures, so
no artificial nonzero material trace enters this estimate.
The exact exterior Poisson representation and the seed's fixed
kernel-to-Y bound imply
\[
 \|R_ha-\mathcal P a\|_Y
 \le C_m h^{3/2}\|a\|_{H^{1/2}}.                            \tag{P12}
\]
This controls the same complex collar width and the entire FF4.
There is no real-to-complex propagation loss or new analytic width.

For the full homogeneous outgoing solution \(E_{D_h}^+a\),
put \(\eta_i=\ell_{h,i}(E_{D_h}^+a)\). Green's bilinear identity
between (P1) and \(E_{D_h}^+a\), on the complete own fluid up to
the outer sphere, gives
\[
 Z_h\eta=\int_P\kappa_h a\,dS.                              \tag{P13}
\]
For the sign, the fluid normal at the material wall is
\(-\nu_{D_h}\). The boundary term in
\(\int(w_j(-\Delta-k^2)E-E(-\Delta-k^2)w_j)\)
is \(-\int_P a\kappa_{h,j}\); its volume term is
\(-\sum_i(Z_h)_{ij}\eta_i\). The outer outgoing-outgoing
bilinear Wronskian is zero. Symmetry of Z gives (P13).
Subtracting \(w_h\eta\) leaves zero moments and the defining
complementary pairings of \(R_ha\). Thus exactly
\[
 E_{D_h}^+a=R_ha+w_hZ_h^{-1}\int_P\kappa_h a\,dS.              \tag{P14}
\]
This identity is valid on the entire own exterior, with the
sources of its two terms canceling. No prescribed amplitude has
been introduced.

## 4. Actual shape derivative and its full limit

For each positive h, extend \(f\nu_C\) to a real smooth compactly
supported vector field in the fixed P collar. Its flow is the
identity near the cavity, all mouths, and the outer sphere.
For a sufficiently small real flow parameter this is an ambient
diffeomorphism of the actual material and fluid; it preserves
the complete boundary, material, and own-exterior connectedness.
Thus f is an actual legal wall velocity, not an independently
specified Dirichlet illumination.
Pulling the complete variational problem to the base domain
gives a differentiable family of bounded forms. The full
positive-h outgoing inverse exists, so the resolvent identity
gives differentiability for sufficiently small flow parameter.
The derivative radius may depend on h; a finite nonlinear
radius uniform in h is not claimed.

Differentiating the zero boundary value gives
\(U'_h+f\partial_{\nu_C}U_h=0\) on P and zero derivative trace
on every other unchanged wall point. Away from the wall the
Eulerian derivative solves homogeneous Helmholtz, is outgoing
because the incident plane is fixed, and hence is exactly
\(\mathcal A_hf=E_{D_h}^+[-q_hf]\).

Apply (P14) with \(a=-q_hf\), use \(w_h=tH_h\),
\(\kappa_h=tK_h\), \(Z_h=t^2M_h\), and obtain
\[
 \mathcal A_hf=R_h[-q_hf]
                  -H_hM_h^{-1}\int_P fK_hq_h\,dS.            \tag{P15}
\]
The product \(q_hf\) has
\(\|q_hf\|_{H^{1/2}}\le C_m\|f\|_{C^2}\), by (1) and a
fixed chart product estimate. Formula (P12), the uniform
bounds for \(H_h,M_h^{-1},K_h,q_h\), and their convergences
prove (2)--(3). For example a modulus is a fixed constant times
\[
 h^{3/2}+\|K_h-K\|_{C^1}+\|q_h-q\|_{C^1}
       +\|H_h-H\|_{\mathbb C^3\to Y}
       +\|M_h-M\|.
                                                               \tag{P16}
\]
It tends to zero. No rate of aperture mass convergence has
been supplied or assumed.

## 5. Load, real reaction, and complete Gram derivatives

This section checks explicitly which finite changes (P15) contains.
The outer deformation is identity on the moment supports; its
Eulerian lift derivatives therefore have zero moments.
Differentiate lift orthogonality against every complementary
test. In the region where the deformation acts there is no
volume forcing. Differentiating the pulled-back energy yields
the divergence flux
\[
 V_f(\nabla w_i\cdot\nabla w_j-k^2w_iw_j)
 -(V_f\cdot\nabla w_i)\nabla w_j
 -(V_f\cdot\nabla w_j)\nabla w_i .
                                                               \tag{P17}
\]
At the fluid boundary its flux is
\(-(V_f\cdot n_{\rm fluid})\partial_nw_i\partial_nw_j
=f\kappa_{h,i}\kappa_{h,j}\).
The complement terms vanish by zero moments and orthogonality.
Consequently the exact, unretuned Schur derivative is
\[
 \dot Z_h=\int_Pf\kappa_h\kappa_h^t\,dS.                     \tag{P18}
\]
The lift derivative itself is \(R_h[-f\kappa_{h,j}]\):
it has the required trace and zero moments, and the differentiated
source has zero pairing against every complementary test.
Thus, using (P12),
\[
 t^{-1}\dot w_{h,j}|_{G_C}
       =R_h[-fK_{h,j}]
       \longrightarrow-\mathcal P(fK_j)
                                                               \tag{P19}
\]
uniformly for \(\|f\|_{C^2}\le1\).

The original load is not an independent parameter. One can either
differentiate its actual outer-sphere Wronskian, or differentiate
the complementary variational equation with its unchanged
incident functional. The latter gives
\[
 \dot b_{h,j}
       =-\int_Pf\kappa_{h,j}\partial_{\nu_C}v_h\,dS.           \tag{P20}
\]
For clarity in the variational calculation, the pullback lift
derivative is a zero-wall member of the moment complement.
The load functional on the unchanged outer sphere has zero
direct derivative. Pair the differentiated lift orthogonality
with the complementary v_h: the form derivative is the flux
\(\int f\kappa_{h,j}\partial_{\nu_C}v_h\), and the negative
of this flux is the derivative of \(L_p(w_{h,j})\).
All moment sources are supported away from \(V_f\), so there
is no additional volume transport term.

After division by t, (P20) converges to the \(\dot b\) in (4).
The alternative check uses the fixed-housing original-plane
reciprocity identity from the accepted seed,
\[
 4\pi(\mathcal P a)^\infty(-d)
                 =\int_{\Gamma_C}a q_V\,dS,
                                                               \tag{P21}
\]
valid also for complex smooth a. Applied to
\(a=-fK_j\), it gives the same limit
\(\dot b_j=4\pi\dot F_j(-d)\).

Differentiate (P3), retaining the full far-field map:
\[
 \operatorname{Im}\dot Z_h
       =-k(\dot F_h^*F_h+F_h^*\dot F_h).
                                                               \tag{P22}
\]
Using (P18)--(P19) and the complete far-field part of Y,
divide by \(t^2\) and pass to the limit. This gives exactly
\(\operatorname{Im}J_f=-k\dot G\), including all cross terms.
The real derivative is \(\operatorname{Re}J_f\).
Differentiating \(M_hc_h=b_h/t\) now gives (5).
The entire field derivative
\(\dot V+\dot Hc+H\dot c\) is (3), because
\(\dot V=-\mathcal P(q_Vf)\) and \(q=q_V+K^tc\).
This also checks that no induced load, real reaction, or Gram
term was lost in the direct decomposition (P15).

## 6. What actual six-control retuning costs

The seed's real derivative \(L_h=D_u\operatorname{Re}Z_h\) at
its root converges to its invertible quadratic-moment Gram map.
Both \(L_h\) and \(L_h^{-1}\) therefore have fixed-design
bounds. The six control profiles and ambient maps have fixed
smooth supports in the cavity, so physical wall \(C^2\) speed
is bounded by \(C_m|\dot u|\).

Use the seed's complete receiver estimate on the complex
control ball \(|u|\le c_mh^2\). Its aperture trace bound is
\(\|\operatorname{Tr}_{\Gamma_C}w_h\|_{L^1}\le C_mt\).
The actual root is \(O_m(h^3)\); Cauchy's estimate on a smaller
ball at that root and the fixed Poisson-to-Y bound give
\[
 \|D_uH_h\|_{\mathbb C^6\to Y}\le C_mh^{-2}.                 \tag{P23}
\]
The complete complementary inverse on a fixed small control
ball, differentiated by the resolvent identity, bounds
\(D_uv_h\) in ambient H^1. Its outer trace is confined to the
apertures, since the maps are identity on \(\Gamma_C\).
The fixed trace estimate and Poisson map in particular give
\[
 \|D_uv_h\|_{\mathbb C^6\to Y}\le C_m.                       \tag{P24}
\]
These estimates keep the full complement and do not presume
that control differentiation only changes a finite coefficient.

For the actual velocity \(\dot u=t^2L_h^{-1}S\),
\[
 \dot M_h=S-ik\,D_u[(F_h/t)^*(F_h/t)]\dot u,\quad
 \frac{\dot b_h}{t}=4\pi(D_uH_h^\infty\dot u)(-d).
                                                               \tag{P25}
\]
Every term except S on the right has norm at most
\(C_mt^2h^{-2}|S|\). The same bound holds for
\(\dot H_hc_h+\dot v_h\). Differentiating \(M_hc_h=b_h/t\)
and using its uniform inverse proves (7), without suppressing
these terms. Formula (7) is a linear bound for every finite S;
when S depends on h its right-hand side must still be charged.

For exposed motion, (P18) says the real reaction change is
\(\operatorname{Re}\int f\kappa_h\kappa_h^t\). There is exactly
one infinitesimal real six-vector (8) canceling it. By (1) its
size is \(O_m(t^2\|f\|_{C^2})\), and it corresponds in (6) to
\[
 S_h(f)=-\operatorname{Re}\int_P fK_hK_h^t\,dS
           \longrightarrow-\operatorname{Re}J_f .
                                                               \tag{P26}
\]
Combine (2), (7), and (P26) to get (9). This is an infinitesimal
retuning statement. It does not supply a fixed-size nonlinear
path, a contraction, or an iteration.

## 7. The actual target trace is nonzero on every untouched open patch

The accepted geometry has
\[
 R_0=32/k,\quad a=8/k,\quad b=a-\delta,\quad
 0<\delta\le 1/(2k).
 \]
The field W extends analytically to a neighborhood of the
complete \(\Gamma_C\), since it lies strictly inside the full
analytic collar already constructed for \(U_B\). Its trace g
is real analytic on the connected analytic torus \(\Gamma_C\).

Here is a direct check that \(g\not\equiv0\), rather than an
assumption about an arbitrary target. In the layer
\(\Omega=B\setminus\overline C\), use toroidal coordinates with
normal depth \(0<s<\delta\). Their volume factor is
\[
 J_s=(a-s)(R_0+(a-s)\cos\theta),\qquad
 J_{\min}/J_{\max}\ge21/40 .
 \]
For a function with zero trace on both walls, the one-dimensional
Dirichlet inequality on each normal segment gives
\[
 \int_\Omega|\nabla u|^2
 \ge (21/40)\pi^2\delta^{-2}\int_\Omega|u|^2
 > k^2\int_\Omega|u|^2.                                    \tag{P27}
\]
The discarded tangential energy is nonnegative. If g were zero,
W would have zero trace on both walls; its Helmholtz energy
identity and (P27) would give W=0 in the layer. Unique continuation
would make \(U_B=0\) outside B. This contradicts
\(U_B(td)=e^{ikt}+O(t^{-1})\) for large positive t.
Therefore g is nonzero. An analytic function on a connected
analytic manifold that vanishes on an open set vanishes
identically: expand in overlapping analytic charts and use
the power-series identity theorem along a finite chart chain.
Apply this separately to the real and imaginary parts.
It follows that \(g|_J\not\equiv0\), for every eligible J.

For small h, \(U_h|_J=0\), so \(e_h|_J=g|_J\).
The exact shape derivative \(\mathcal A_hf\) has zero trace on J.
Every actual cavity-control derivative also has zero trace there,
because its ambient map is the identity near J and the base
Dirichlet trace is zero there. Finally \(H_hz|_J=0\).
All these fields solve homogeneous Helmholtz on the connected
\(G_C\) and are outgoing when they are differences/derivatives.
Equality in Y implies equality of their complete far fields.
Rellich uniqueness in the exterior of a sphere and unique
continuation on \(G_C\) then imply equality up to J, contradicting
\(g|_J\not\equiv0\). This proves (10).

The same proof at the limit uses the zero trace of
\(\mathcal P(qf)\) on J and of each \(P_{y_p}\) on J, where
the source and trace patches are separated. In particular e
cannot be zero, so \(\varepsilon_m>0\). This argument is
source specific: it uses the actual g, its full continuation,
the thin-layer geometry, and the unchanged material patch.
It is not a claim about an arbitrary target or finite rank alone.

## 8. Bounded-shape cost on this target, including the exact scope of controls

We give the compactness step only after proving the actual
nonmembership in section 7. Fix \(R<\infty\), and close
\(\{f\in C_c^\infty(P;\mathbb R):\|f\|_{C^2}\le R\}\)
in \(C^1(\Gamma_C)\). This closure is compact: the values and
first derivatives are uniformly bounded and equicontinuous
in finitely many fixed charts, by the uniform second derivative
bound. A diagonal Arzela--Ascoli subsequence converges in C^1.
Its members are real and supported in \(\overline P\).
The map \(f\mapsto-\mathcal P(qf)\) is continuous from this
compact set to Y, because the fixed kernel has a bounded
source integral to Y and \(\|qf\|_{L^1}\) is continuous.

The finite-dimensional field map H is bounded below in Y.
Indeed, by the complete far-field part of its norm,
\[
 \|Hz\|_Y\ge 2\sqrt\pi\,\|Fz\|_{L^2(S^2)}
          \ge2\sqrt{\pi\lambda_{\min}G}\,|z|.                \tag{P28}
\]
For small h the same bound with \(\lambda_{\min}G/2\)
holds for \(H_h\). This is a full-radiation bound, not a
claim about the different outer-phase Gram of N42.

Suppose the distance from e to
\[
 \{-\mathcal P(qf)+Hz:\ f\hbox{ in this compact closure},
                            \ z\in\mathbb C^3\}
                                                               \tag{P29}
\]
were zero. A sequence approaching e has bounded z by (P28)
and boundedness of the compact Poisson image. Extract a
convergent z and f subsequence. Its limit represents e as a
member of (P29), contrary to section 7: its trace on J is
zero while e has trace g. Therefore that distance, denoted
\(d_m(R)\), is strictly positive.
Since the finite feedback in \(\mathcal A f\) lies in the
freely allowed range H, this is the required limiting
relaxed distance.

To check (11), a contradiction sequence with \(h_j\downarrow0\),
bounded \(f_j\), and errors approaching a value below \(d_m(R)\)
has bounded z_j by the uniform version of (P28), (2), and
boundedness of \(e_{h_j}\). Passing to subsequences, (2) and
the accepted \(e_h,H_h\) convergence give a limit in (P29).
This proves the displayed lower bound, including the liminf
over all freely allowed resonant coefficients.

The positivity here is not inferred solely from compactness:
compactness alone would allow e to be in the image. The
source-specific untouched-trace contradiction is the ingredient
that excludes that event. This proof supplies no numerical
modulus for d_m(R), no polynomial or exponential lower bound,
and no lower bound uniform over changing designs m.

If an approximation error tends to zero while the exposed
norm does not tend to infinity, there is a subsequence with
\(\|f_h\|_{C^2}\le R\), violating (11). This proves the cost
assertion. In particular, \(C_m\|e_h\|_Y\) remains bounded for
every fixed finite \(C_m\), since \(\|e_h\|_Y\to\varepsilon_m>0\).
It cannot be the exposed cost of such a correction sequence.

For actual controls (6), subtract their resonant part in (7),
which is already allowed in z. For small h, (11) implies
\[
 d_m(R)/2\le
 \|e_h-\mathcal A_hf-\mathcal C_hS-H_hz\|_Y
                   +C_mt^2h^{-2}|S|                       \tag{P30}
\]
whenever \(\|f\|_{C^2}\le R\).
This proves the stated validity for paid retuning and bounded
normalized S. If the approximation error tends to zero,
(P30) forces \(t^2h^{-2}|S|\ge c_m(R)>0\).
Since \(S=t^{-2}L_h\dot u\) and \(L_h\) is bounded,
\(|\dot u|\ge c'_m(R)h^2\). This is precisely (12).
An actual six-control velocity at that or a larger scale is
not excluded by (P30). It must not be replaced by a free
resonant coefficient with its remaining field deleted.
This qualification is necessary even though exact matching
is already impossible by the unchanged J at every finite h.

## 9. Why allowing real outer motion leaves a new equation

At positive h, put \(T_h=U_h|_\Sigma\) and
\(Q_h=\partial_NU_h|_\Sigma\). For arbitrary real supported
f, actual real cavity velocity \(\dot u\), and real \(\sigma\),
the complete linear wall equation is
\[
 T_h+\mathcal A_hf|_\Sigma+D_uU_h[\dot u]|_\Sigma
                                      +Q_h\sigma=0.          \tag{P31}
\]
Let \(Z_{\sigma,h}=E_B^+[Q_h\sigma]\) on \(G_B\). If (P31)
holds, outgoing Dirichlet uniqueness on \(G_B\) says that
\[
 Z_{\sigma,h}=e_h-\mathcal A_hf-D_uU_h[\dot u]
                           \quad\hbox{on }G_B.              \tag{P32}
\]
The right side is defined on all \(G_C\). Thus the very
same outgoing field must continue there. It has trace g
on every untouched patch J and trace \(g+q_hf\) on P.
This is where the fixed-outer-body contradiction stops:
the left side is no longer zero on J after continuation.
No bound on or existence of this continuation for an
arbitrary smooth \(\sigma\) has been supplied.

In the bounded normalized-control regime, (P31) converges
to (13) when the relevant controls converge. For any
candidate limiting f,S, uniqueness on \(G_B\) identifies
its required outgoing outer field as
\[
 Z_\sigma=\mathcal P(g+qf)-H
                    \big[c-M^{-1}\{I(f)+Sc\}\big],          \tag{P33}
\]
which is (14). The local trace on P is \(g+qf\), because
the H columns have zero trace away from their mouth
sources. On J it is g. The trace at each mouth includes
the point coefficient \(-r_p^t\zeta(f,S)\); it cannot be
changed independently at the individual mouths.
These distributional traces can equivalently be read by
applying the Poisson operator to the printed smooth
density plus the printed finite point measures.

The real condition on P is not just
\[
 \operatorname{Im}[(Z_\sigma|_P-g)\bar q]=0.                \tag{P34}
\]
One must require the numerator to be q times a single
real supported \(C^2\) function. At a zero of q this
includes vanishing and the required divisibility of all
derivatives for that regularity. The quotient must
also have the prescribed support, with no new boundary
control on J or near the mouths.
Likewise the outer phase condition
\[
 \operatorname{Im}(Z_\sigma|_\Sigma\,\bar Q)=0              \tag{P35}
\]
must be supplemented by a real smooth quotient through
every zero of Q. Away from those zeros the quotient is
forced to be \(\sigma=Z_\sigma|_\Sigma/Q\).
The trace and conormal of \(Z_\sigma\) are linked by
its full outgoing PDE, not two freely chosen Cauchy
data. In particular it is not legitimate to prescribe
the value g on J and then choose its conormal or
its outer phase independently.

The full finite-dimensional physical relation in (P33)
also remains. Replacing \(\zeta(f,S)\) by an arbitrary
complex three-vector is a conservative relaxation,
not actual realization by the six real tuning profiles.
For root-maintaining retuning one must set
\(S=-\operatorname{Re}J_f\).

Finally the actual positive-h scalar condition from
accepted **3079f11ab880c409**, with its physical inner
real velocities and \(r=0\), is
\[
 \int_\Sigma\sigma\,\delta_h\,dS
 =\mathcal P_B(T_h),\qquad
 \delta_h=\operatorname{Im}
             (\overline{Q_h}\Lambda_B^-T_h),\qquad
 \mathcal P_B(T_h)=
       \frac{k}{16\pi^2}\|F_{E_B^+T_h}\|_{L^2(S^2)}^2.
                                                               \tag{P36}
\]
The complete incoming DtN \(\Lambda_B^-\) and full FF4
are used. Any exact (P31) must obey (P36).
Neither passivity of M nor the linked b evaluates the
pointwise conditions (P34)--(P35) or their costs.

Two direct attempts do not decide this remaining step.
First, reusing the untouched-J argument would require
\(Z_\sigma|_J=0\); (P32) instead requires \(Z_\sigma|_J=g\),
so that attempted extension of the obstruction has a
specific false premise. Second, using the full passive
identity only gives an integrated real flux condition,
such as (P36); it supplies neither the supported real
quotient on P nor the outgoing continuation. The
continuous-density seed limit \(V+H^0(1,i,0)^t=W\)
is a useful scope check: in that different construction
the outer residual is already zero. It is not the
frozen finite design and is not a counterexample or
a solution of (13) here.

The remaining question is therefore the existence and
actual residual-scale cost of a real solution of
(P33)--(P35), with (P36) and the physical coefficient
relation retained. No such solution or nonexistence
proof has been found in this bounded probe. Producing
one would require a new two-wall input. It does not
follow from dense range, the seed's positive radiation
Gram, or the response calculation proved above.

## 10. Boundary of the result

This packet proves, at author level, a complete fixed-patch
forward response and a source-specific obstruction to
correcting its actual fixed-outer-body target at bounded
exposed cost, with the exact six-control remainder
restriction printed. It locates but does not pay the
independent real outer-wall compatibility.
The missing fixed-target trace on J is a nonzero smooth
function. Any change confined to finitely many point-mouth
coefficients still has zero trace there; replacing their
three-dimensional span by more finite point weights does
not repair this support mismatch. A field supplying that
trace on the untouched housing is an additional input.
It neither changes every mouth nor replaces the
finite source design by a continuous distribution.
No ports, modes, chambers, quadrature scans, numerical
experiments, generic Newton theorem, or nonlinear
closure are added. The original CB problem stays open.
