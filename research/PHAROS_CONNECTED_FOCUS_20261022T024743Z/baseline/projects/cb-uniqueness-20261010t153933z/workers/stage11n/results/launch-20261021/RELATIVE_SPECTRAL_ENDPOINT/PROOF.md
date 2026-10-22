# Proof and precise failure of the inside--outside transfer

Execution backend: PHAROS. AUTHOR_UNVERIFIED.
All definitions and quantifiers are in STATEMENT.md. This file is the
whole proof of the conditional criterion there, not a proof of Q.

## 1. Verified inputs and the parameter-dependent exterior problem

Fact 2abf707933a28273 is used at its exact complete-pair scope. At each
positive real frequency it gives
\[
 F_+=-T A T^*,\quad
 \Delta F=F_--F_+=TBT^*,\quad
 C=S_+^*\Delta F=TB_cT^*,\quad
 R=I+ic_\kappa C ,
 \tag{9}
\]
where \(T\) is injective and compact, \(B_c=I+\text{compact}\), all
adjoints use the \(J\) inner product, and both complete walls and every
real-frequency kernel are retained. Its unitarity normalization is
exactly \(c_\kappa=\kappa/(8\pi^2)\). In particular its factor \(T^*\)
is not assumed to be the outgoing physical conormal.

Fact 80586ba8c9e84cbe supplies the checked layer signs, FF4 convention,
and the same-pair affine/time-reversal scope that the present result
must allow. We prove the extension to general finite-order angular
distributions below rather than silently enlarging that fact's
affine-source hypotheses. Fact e069ec44db95bf21 supplies the original
CB entrance when this fixed nested pair comes from a hypothetical
counterexample to the original problem. Its geometric alternative is
not needed for the functional-analytic proof on an already fixed pair.

For clarity, the only additional analytic input is the following
specialization of Chandler-Wilde, Graham, Langdon and Spence,
Numerical-asymptotic boundary integral methods in high-frequency acoustic
scattering, Acta Numerica 21 (2012), DOI 10.1017/S0962492912000037:
Theorem 2.27, Corollary 2.28, and Theorem 2.46, printed pp.126--127 and
140--141, with the potential mapping properties in Theorem 2.15.
For a bounded Lipschitz obstacle with connected exterior and
\(\kappa>0\), the boundary operator
\[
 \mathcal A'_{\kappa,\eta}
       =\tfrac12 I+K'_\kappa-i\eta\Lambda_\kappa
 \tag{10}
\]
is a bounded isomorphism on \(H^{-1/2}(\Gamma)\) when the constant
\(\eta\) has nonzero real part. Here \(K'_\kappa\) is the adjoint
double-layer boundary operator, with normal pointing out of the
material. For a smooth entire incident Helmholtz field \(f\), the
actual outgoing total conormal \(q\) satisfies
\[
 \mathcal A'_{\kappa,\eta}q
             =(\partial_\nu-i\eta)f|_\Gamma .
 \tag{11}
\]
The corresponding exterior solution is unique, its local \(H^1\)
norm depends boundedly on its \(H^{1/2}\) Dirichlet data, and its
weak conormal is in \(H^{-1/2}\).
These statements do not require internal nonresonance. Our smooth
complete walls satisfy all the hypotheses. The symbols \(K'\),
\(\Lambda\) and \(\mathcal A'\) here are boundary operators, not
the angular scattering operator \(S_+\).

Here is the parameter argument needed in addition to these fixed
frequency statements. Fix \(\eta=1\) and a compact interval about
\(k_0\) in \((0,\infty)\). The kernel
\(e^{i\kappa|x-y|}/(4\pi|x-y|)\) and its normal derivative have
continuous parameter dependence in their stated boundary-operator
norms. This follows also directly by differentiating in \(\kappa\):
the derivative of the single-layer kernel is
\(i e^{i\kappa|x-y|}/(4\pi)\); normal differentiation of this derivative
does not introduce a singularity stronger than that of the original
weakly singular operator. In smooth surface charts the resulting
uniform weak-singular bounds give the same Sobolev maps, and their
differences tend to zero. Higher parameter derivatives only improve
the radial singularity.

At \(k_0\), invertibility of (10) and the identity
\[
 (\mathcal A'_{\kappa,1})^{-1}
  =\left[I+(\mathcal A'_{k_0,1})^{-1}
          (\mathcal A'_{\kappa,1}-\mathcal A'_{k_0,1})\right]^{-1}
          (\mathcal A'_{k_0,1})^{-1}
 \tag{12}
\]
give norm continuity and a uniform bound near \(k_0\), by the
convergent Neumann series in the square brackets. This is an inverse
of a combined exterior equation, never an inverse of a resonant
single layer.

The map \(\beta\mapsto(\partial_\nu-i)H_\kappa\beta\) has a smooth
kernel in the angular variable, into every fixed boundary Sobolev
space. It is compact from any fixed \(H^{-s}(\mathbb S^2)\) into
\(H^{-1/2}(\Gamma)\), and depends continuously on \(\kappa\)
in that operator norm. One can factor it through a larger boundary
Sobolev space and then its compact embedding, or use finite angular
harmonic truncations of its smooth kernel. Equations (11)--(12)
therefore prove compactness and norm continuity of the actual
source map \(Q_\kappa:H^{-s}\to X\).

The same exterior estimates, layer representation, and smooth-wall
elliptic regularity used in the proof/addendum of fact
2abf707933a28273 give higher local and boundary norms. Concretely,
subtract the smooth incident lift near the wall, localize to a
bounded smooth truncation, and apply the zero-Dirichlet estimate
\(\|z\|_{H^{j+2}}\le C(\|\Delta z\|_{H^j}+\|z\|_2)\)
successively. Its complete source and applicability are already
recorded in that fact's regularity addendum. For differences of
fields at \(\kappa_n\) and \(k_0\), the additional right side is
\((k_0^2-\kappa_n^2)z_n\). The bounded interval of frequencies and
the preceding lower-norm bounds allow the same induction. This
explains both uniformity and higher-norm convergence used later.

## 2. Distribution domain and exact FF4 signs

A distribution on the compact sphere has finite order. Its pairing
with the plane exponential defines an entire holomorphic function of
\(x\in\mathbb C^3\), with all real derivatives polynomially bounded.
It solves \((\Delta+\kappa^2)H_\kappa\beta=0\). Its boundary values
are smooth, so the exterior solutions and sources in the statement
exist for every such \(\beta\).

Both angular variables in \(F_\pm(\kappa)\) have a smooth joint
kernel. For the incident variable this follows by differentiating
the smooth boundary incident data and using (11). For the
observation variable use the far-field integral of the complete
source, differentiating the plane exponential on the compact wall.
The same argument gives parameter continuity in all the finite
kernel norms that are needed.

The accepted \(L^2\) identities \(S^*S=SS^*=I\) extend to
\(\mathcal D'\). Indeed \(S=I+\text{smoothing}\) and
\(S^*=I+\text{smoothing}\); their product is defined on all
distributions, and the residual smooth-kernel operator is zero
on smooth functions by the \(L^2\) identity, hence has zero
kernel. This establishes the extension and its inverse without
ascribing a Hilbert norm or a unitary pairing to distributions.
All the products in (9) have this meaning.

For later sign checks, write \(\mathscr S^{\rm out}_\kappa\) and
\(\mathscr S^{\rm in}_\kappa\) for volume single-layer potentials,
and
\[
 \mathscr R_\kappa q(\theta)
       =\int_{\Gamma_+}e^{-i\kappa\theta\cdot y}q(y)\,dS_y .
\]
The direct spherical integral
\(\int_{\mathbb S^2}e^{i\kappa\theta\cdot z}d\theta
 =4\pi\sin(\kappa|z|)/(\kappa|z|)\) yields
\[
 (\mathscr S^{\rm out}_\kappa-\mathscr S^{\rm in}_\kappa)q
                  =ic_\kappa H_\kappa\mathscr R_\kappa q .
 \tag{13}
\]
This fixes the factor \(8\pi^2\) and the sign independently of a
scattering-matrix convention.

For any \(\beta\), put \(f=H_\kappa\beta\), \(s=s_+(\kappa;\beta)\),
and \(q=Q_\kappa\beta\). The complete layer identities are
\[
 \mathscr S^{\rm out}_\kappa q=f\text{ in }D_+,\qquad
 \mathscr S^{\rm out}_\kappa q=-s\text{ in }G_+,\qquad
 F_+(\kappa)\beta=-\mathscr R_\kappa q .
 \tag{14}
\]
To verify (14) without an interior inverse, assemble \(f\) in
\(D_+\) and \(-s\) in \(G_+\). The traces coincide; the
exterior-minus-interior normal derivative is \(-q\).
The assembled distribution solves
\((\Delta+\kappa^2)w=-q\delta_{\Gamma_+}\), as does the single
layer. Their difference is globally homogeneous and outgoing
outside a ball, so is zero. For this last uniqueness assertion,
expand an entire homogeneous solution in spherical harmonics.
Its regular radial solutions are multiples of \(j_\ell(\kappa r)\);
each has a nonzero incoming component unless its coefficient is
zero. The outgoing condition eliminates every coefficient.
This is the same direct argument, with all signs fixed, in the
proof of fact 80586ba8c9e84cbe. The far-field expansion of the layer
then gives the last equality of (14).

If \(Q_\kappa\beta=0\), (14) gives \(H_\kappa\beta=0\) on the
nonempty open \(D_+\). Analytic continuation gives zero on
\(\mathbb R^3\). Fourier uniqueness makes \(\beta=0\): push it
to the radius-\(\kappa\) sphere in Fourier space; its inverse
Fourier transform is \((2\pi)^{-3}H_\kappa\beta\), and every
smooth test on the sphere extends to a compactly supported smooth
ambient test. This proves distributional injectivity of \(Q_\kappa\).

## 3. Adjoint source versus actual outgoing conormal

Let \(N_{\rm out}\) and \(N_{\rm in}\) be the exterior Dirichlet-to-
Neumann maps with outgoing and incoming radiation respectively,
both using the material-outward normal. Their dual adjoints
satisfy \(N_{\rm out}^\dagger=N_{\rm in}\).
For an explicit check, apply Green's identity to the outgoing
solution with datum \(f\) and the conjugate of the incoming
solution with datum \(h\), in a truncated exterior. The two fields
in this bilinear Green expression are outgoing, so their Wronskian
integral at infinity tends to zero. The wall identity is exactly
\(\langle N_{\rm out}f,h\rangle
 =\overline{\langle N_{\rm in}h,f\rangle}\).

The FF4 exterior representation gives
\[
 (G_\kappa f)(\theta)
  =\int_{\Gamma_+}
       [\,f\,\partial_\nu e^{-i\kappa\theta\cdot y}
             -(N_{\rm out}f)e^{-i\kappa\theta\cdot y}\,]\,dS_y .
\]
Taking its dual adjoint, first on smooth angular inputs and then
by distribution continuity, yields
\[
 L_\kappa\beta
 =\partial_\nu H_\kappa\beta-N_{\rm in}
                                  (H_\kappa\beta|_{\Gamma_+}).
 \tag{15}
\]
Thus \(L_\kappa\) is the actual incoming total conormal, rather
than the outgoing one. In particular it is defined on every
angular distribution.

Let \(q=Q_\kappa\beta\). By (13)--(14),
\[
 H_\kappa S_+(\kappa)\beta
       =H_\kappa\beta-ic_\kappa H_\kappa\mathscr R_\kappa q,
 \qquad
 U_+(\kappa;\beta)
       =H_\kappa S_+(\kappa)\beta-\mathscr S^{\rm in}_\kappa q .
 \tag{16}
\]
The last field has the complete zero boundary condition and
incoming scattered part for its displayed incident field. Its
normal derivative is the original \(q\). Uniqueness of the incoming
exterior problem and (15) show \(Q_\kappa=L_\kappa S_+(\kappa)\).
Consequently \(L_\kappa=Q_\kappa S_+(\kappa)^*\); it is injective
on distributions and compact \(H^{-s}\to X\), with the required
parameter continuity.

Using \(F_+=-T_\kappa A_\kappa T_\kappa^*\) in this identity gives
\[
 Q_\kappa
   =(I-ic_\kappa T_\kappa^*T_\kappa A_\kappa)L_\kappa
   =M_\kappa L_\kappa .
 \tag{17}
\]
There is no hidden interior inverse in this conversion. Set
\(M'_\kappa=I+ic_\kappa T_\kappa^*T_\kappa A_\kappa^*\).
On \(L^2\) inputs,
\[
 M_\kappa T_\kappa^*=T_\kappa^*S_+,\qquad
 M'_\kappa T_\kappa^*=T_\kappa^*S_+^* .
\]
Therefore \(M_\kappa M'_\kappa T_\kappa^*
 =M'_\kappa M_\kappa T_\kappa^*=T_\kappa^*\).
The range of \(T_\kappa^*\) is dense in \(X\), since \(T_\kappa\)
is injective. Boundedness extends these identities to all of \(X\),
proving the inverse in (1). Norm continuity of all factors gives
local uniform bounds for \(M_\kappa\) and \(M_\kappa^{-1}\).
It also proves that either source convergence in (2) implies the
other. All source vectors, including middle zero modes, remain present.

## 4. The distribution/source equivalence

We give the compactness argument in both directions, including
the part that an angular \(L^2\) normalization cannot replace.

Suppose \(g_n\to\alpha\) distributionally. Pointwise boundedness
of the functionals \(g_n\) on the Fréchet space \(C^\infty\)
implies a common finite-order bound
\[
 |\langle g_n,\varphi\rangle|\le C\|\varphi\|_{C^N}
                      \quad(n\ge1).
 \tag{18}
\]
For completeness this is the Baire uniform-boundedness argument:
the closed sets where \(\sup_n|\langle g_n,\varphi\rangle|\le j\)
cover \(C^\infty\); one has interior, and subtracting two points
in that interior gives a bound on a neighborhood of zero.
Such a neighborhood contains a ball for finitely many of the
increasing \(C^N\) seminorms. Homogeneity gives (18).
The chartwise Fourier Cauchy--Schwarz estimate embeds \(H^s\)
in \(C^N\) when \(s>N+1\) on this two-dimensional compact sphere.
Thus \(\sup_n\|g_n\|_{-s}<\infty\) for one finite \(s\).

For any \(\epsilon>0\), bounded sets in \(H^{-s}\) are relatively
compact in \(H^{-s-\epsilon}\). This can be seen without an
unspecified distribution compactness theorem: truncate the
spherical-harmonic series at degree \(L\); on the tail the squared
\(H^{-s-\epsilon}\) norm is at most
\((1+L(L+1))^{-\epsilon}\) times the squared \(H^{-s}\) bound.
The finite initial coefficient vectors are precompact.
Distributional uniqueness of all coefficient limits consequently
gives \(g_n\to\alpha\) strongly in \(H^{-s-\epsilon}\).
Norm continuity of \(L_\kappa:H^{-s-\epsilon}\to X\) now proves
the source convergence in (2).

Conversely suppose the second line of (2). Every subsequence has
a further subsequence converging strongly in \(H^{-s-\epsilon}\)
to some \(\beta\). Operator-norm continuity gives
\[
             L_{k_0}\beta=\lim_n L_{\kappa_n}g_n
                           =L_{k_0}\alpha .
 \tag{19}
\]
Injectivity proved in Section 3 gives \(\beta=\alpha\).
If the entire sequence failed to converge distributionally to
\(\alpha\), a test function and a subsequence would stay a fixed
distance from its value on \(\alpha\); the convergent
subsubsequence contradicts that assertion. This proves (2),
and also strong convergence in every \(H^{-t}\) with \(t>s\).

Here is the full field conclusion, rather than just a weak shell
limit. For a compact spatial set and a fixed number of spatial
derivatives, the functions of \(\theta\)
\[
 \partial_x^\gamma e^{i\kappa_n\theta\cdot x}
\]
converge uniformly in every finite angular Sobolev norm to their
\(k_0\) versions and form a compact family in that norm as \(x\)
varies. Pairing with the preceding strongly convergent angular
distributions proves uniform convergence of every fixed spatial
derivative of \(H_{\kappa_n}g_n\). The corresponding smooth
boundary data converge. Section 1 supplies convergence of the
scattered solutions in local \(H^1\), then by its boundary/interior
regularity induction in every finite local Sobolev norm and of
all conormals. This includes the complete inner boundary and all
of the outer wall, which is separated from the inner obstacle.

If \(R(k_0)\alpha=\alpha\), then (9) and invertibility of
\(S_+^*\) imply \((F_--F_+)\alpha=0\).
Rellich uniqueness on the connected \(G_+\) gives
\(s_-(k_0;\alpha)=s_+(k_0;\alpha)\) there. Consequently
\(U_-(k_0;\alpha)\) has zero trace on both complete shell walls.
Smoothness and the collar cutoff approximation put its restriction
in \(H^1_0(\Omega)\), hence in the full \(E\).
If it were zero, continuation in the connected \(G_-\) would give
\(H_{k_0}\alpha=-s_-(k_0;\alpha)\) there; an entire outgoing
Helmholtz field is zero by the argument in Section 2, and Fourier
uniqueness would give \(\alpha=0\). This proves nonzero membership
and (3). In particular \(\alpha\mapsto e_\alpha\) is injective, but
this dimension statement does not prove Q.

The matched middle vector is also explicit:
\[
 q_\alpha\ne0,\qquad Bq_\alpha=B_cq_\alpha
                    =B_c^*q_\alpha=(\operatorname{Re}B_c)q_\alpha=0 .
 \tag{20}
\]
Indeed \(C^*=R^*C\) follows from \(R=I+ic_\kappa C\).
Both \(C\alpha\) and \(C^*\alpha\) vanish, and injectivity of \(T\)
in their factorizations gives (20). This extends the precise
zero-mode reasoning of fact 2abf707933a28273 to the present
profile. It does not remove this mode as a finite error.

## 5. The finite-channel angular cost and phase payment

Eigenvectors with eigenvalue different from one are smooth:
\[
 v=(\lambda-1)^{-1}(R(\kappa)-I)v ,
\]
and the operator on the right is smoothing. Unitarity allows an
orthonormal independent list, including within repeated
eigenspaces. Starting with a dependent list in Q, remove redundant
vectors and pass to a subsequence with fixed rank; this cannot
increase the number of channels.

For the chosen list the definitions give, exactly,
\[
 \|V_nz\|_{-s}^2=z^*A_{n,s}z,\qquad
 \|L_{\kappa_n}V_nz-q_\alpha\|_J^2
       =z^*B_nz-2\operatorname{Re}(z^*b_n)+\|q_\alpha\|_J^2 .
 \tag{21}
\]
Independence and injectivity make both matrices positive definite.
The coefficient ellipsoid in (4) is compact for each \(n\), so
the minimum is attained. If (5) holds, take minimizers in (4);
(21) and Section 4 give the required distributional recovery in
these very channels. Conversely a recovering sequence has the
finite Sobolev bound from (18), and its sources converge.
Its coefficients are admissible in (4), so \(d_n(s,C)\to0\).
This proves the necessary-and-sufficient criterion, with no
uniform \(L^2\) bound, basis replacement, or additional channels.

For (6), project \(q_\alpha\) orthogonally in \(X\) onto the finite
space \(L_{\kappa_n}W_n\), and let \(w_n\in W_n\) be its unique
preimage. Then \(\|L_{\kappa_n}w_n\|_J\le\|q_\alpha\|_J\), the
source residual tends to zero, and the assumed inverse bound gives
a common \(H^{-s}\) bound. Apply (2). Equation (21) shows that
the inverse bound is precisely the indicated matrix inequality.

This condition contains more than choosing a basis in \(E\).
For example, suppose a proposed source-normalized basis
\(w_{n,1},\ldots,w_{n,r}\) of \(W_n\) has
\(L_{\kappa_n}w_{n,j}\to q_j\) in \(X\), where the \(q_j\)
are independent. Let \(q_\alpha=\sum_j y_jq_j\).
The limiting positive definite source Gram matrix shows that
source convergence of \(\sum_j z_{n,j}w_{n,j}\) forces
\(z_n\to y\): least-squares coefficient recovery is uniformly
bounded in this finite source basis. Angular recovery still
requires a choice \(z_n\to y\) with bounded
\(z_n^*A^{w}_{n,s}z_n\). Convergence of the source Gram matrix
does not bound this angular quadratic form. Conversely such a
choice completes the recovery by (2). Allowing \(z_n-y\to0\)
is essential, since small coefficient changes can cancel large
angular tails. The exact ellipsoid criterion retains that freedom.

Finally, any successful recovery has
\((R(\kappa_n)-I)g_n\to(R(k_0)-I)\alpha=0\) in \(C^\infty\),
by smooth-kernel continuity and the common finite-order bound.
Orthonormality of the chosen eigenvectors gives
\[
 \|(R(\kappa_n)-I)g_n\|_2^2
    =\sum_l|\lambda_{n,l}-1|^2|z_{n,l}|^2\to0 .
 \tag{22}
\]
Equivalently, the exact two-obstacle identity is
\[
 (F_--F_+)(\kappa_n)g_n
  ={1\over ic_{\kappa_n}}S_+(\kappa_n)V_n
                  \operatorname{diag}(\lambda_{n,l}-1)z_n .
 \tag{23}
\]
This also shows why multiplying an unspecified diverging
normalization by a vanishing phase is not a valid limit argument.
Small far field in (23) alone cannot be inverted into small
outer-wall trace: the exterior Dirichlet-to-far-field map is compact.

## 6. Atomic threshold and the minimal inverse test

The addition formula and antipodal parity give
\[
 \sum_j|Y_{\ell j}(d)|^2={2\ell+1\over4\pi},\qquad
 Y_{\ell j}(-d)=(-1)^\ell Y_{\ell j}(d).
 \tag{24}
\]
For \(\alpha=a\delta_d+b\delta_{-d}+h\), smoothness of \(h\)
makes its harmonic coefficients decay faster than every inverse
power. Its contributions and atom/smooth cross contributions to
the \(H^{-1}\) truncated square sum are bounded. The atomic part is
\[
 \sum_{\ell\le L}{2\ell+1\over4\pi[1+\ell(\ell+1)]}
                   |a+(-1)^\ell b|^2
   ={\,|a|^2+|b|^2\over2\pi}\log L+O(1).
 \tag{25}
\]
The alternating cross sum is bounded, and the nonalternating
coefficient differs from \(1/(2\pi\ell)\) by a summable sequence.
Thus every nonzero atomic branch is outside \(H^{-1}\), and it
belongs to \(H^{-s}\) for every \(s>1\). This calculation is also
consistent with the complete two-profile Gram conclusion of fact
80586ba8c9e84cbe.

If a recovering sequence had a bounded subsequence in \(H^{-1}\),
Hilbert weak compactness would give an \(H^{-1}\) limit; its
distributional limit must be \(\alpha\), a contradiction.
It follows that its \(H^{-1}\) norms tend to infinity, and so do
its \(L^2\) norms. A bound with \(s<1\) would imply an
\(H^{-1}\) bound. This proves the atomic assertions without
excluding atoms from the target or from the allowed weaker norms.

To test the tempting source-to-angle estimate, fix any finite
\(s\) and frequency. If (8) held on smooth functions, density
and continuity would extend it to all of \(H^{-s}\).
Compactness of \(L_\kappa:H^{-s}\to X\) would then make the unit
ball of \(H^{-s}\) precompact: from a source-Cauchy subsequence,
the proposed lower bound makes the original sequence Cauchy.
The unit ball of an infinite-dimensional Hilbert space is not
precompact, as an orthonormal sequence shows. This is a complete
logical refutation of (8). It uses no new obstacle, physical pair,
radial root, donor, or scattering construction, and makes no
claim that arbitrary source test vectors are eigenvectors of \(R\).

## 7. What the two inspected inside--outside proofs do and do not give

Lechleiter and Peters, Analytical Characterization and Numerical
Approximation of Interior Eigenvalues for Impenetrable Scatterers
from Far Fields, author manuscript dated 4 February 2014,
insideOutsideObstacle-v5.pdf, Section 2, was read through the
proofs of Lemmas 6--7, Theorem 8 and Remark 9.
Their \(S(k)\) is a single boundary layer for one obstacle, not
our angular scattering operator. Lemma 6 differentiates its
quadratic form on its interior-source kernel. Theorem 8's
converse normalizes boundary densities in \(H^{-1/2}\), extracts
a weakly convergent subsequence, and uses radiation, compactness,
and a contradiction under assumed interior nonresonance.
Remark 9 states a phase/multiplicity correspondence for that
single obstacle. None of these steps produces the bound in (4)
on inverse angular densities, nor prescribes their limit.

The comparison with (9) has two distinct missing steps:
one must establish the appropriate relative spectral/source
statement while retaining \(B,B_c,T\) and all of (20); even if
one grants a count of \(m\) channels and strong convergence of
their normalized sources, one must still establish (5).
The first statement is not imported from the single obstacle;
the second does not follow from the first, as Sections 5--6
make precise. We do not resubmit an ordinary positive crossing
derivative or repeat a general spectral-flow claim as a new result.

A further exact paper was inspected to test whether stronger
known eigenfunction convergence pays this second step:
Audibert, Chesnel and Haddar, Inside-outside duality with
artificial backgrounds, arXiv:1904.05195v1, Theorem 7.1 and its
complete proof, together with Sections 2 and 4 defining its
operators. This concerns penetrable real-index media and a
sign-definite contrast relative to an artificial background.
Its relative scattering operator has the same adjoint-corrected
architecture. Its normalized generalized incident fields
\(H(k_j)g_j/\|H(k_j)g_j\|_{L^2(\Omega_b)}\) have a subsequence
converging strongly to a nonzero transmission eigenfunction.
The normalization is in a physical volume, not angular
\(H^{-s}\), and the limit is an unspecified eigenfunction.
The proof uses contrast coercivity to upgrade physical weak
convergence to strong convergence. It does not bound the
angular inverse or identify a prescribed \(\alpha\).
Its material assumptions are not hypotheses for the obstacle
pair, so its theorem is a method comparison, not a black-box
premise. Even granting its stronger physical conclusion in
our setting would leave (5) unpaid.

The minimal inverse test does not decide whether the actual
spectral subspaces enjoy a special bound absent from the full
angular space. That is precisely the remaining possible
mechanism. The conclusion of this probe is the explicit
source/angle condition (4)--(6), together with automatic
convergence of the correct full fields once it is met.
The truth or falsity of Q itself remains unresolved.
