# C3 source card — torus sectors, full scattering intertwining, and Dirichlet transfer

2026-10-22 Asia/Hong_Kong · sub57 · ADVICE_ONLY.

**Source.** Carolyn Gordon and Peter Perry, *Continuous Families of Isophasal Scattering Manifolds*, Mathematical Research Letters 13 (2006), 631–651, [published PDF](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1806605538462953474-1806605538462953474-e903cd64cfbb6c0ffbdb8c9381face81.pdf), DOI 10.4310/MRL.2006.v13.n4.a12. Associated [arXiv:math/0211039](https://arxiv.org/abs/math/0211039) history lists only v1 (2002). Native theorem search returns Theorem 3.4 of that preprint; this card uses **Theorem 3.7 of the published version**. These numbering/version records are not interchangeable.

**Exact files/read.** [PDF](../papers/Gordon_Perry_2006_MRL_13_631_651.pdf), [text](../papers/Gordon_Perry_2006_MRL_13_631_651.txt), SHA256 `ae61775f02198e64d5c1a387428ed93dc740c5520efe33aac964502a23ec0902`. Read published introductory Theorem 1.1 and surrounding scope, §2 through the scattering definition, complete §3, and §4 through Proposition 4.6. Text extraction emitted PDF graphics-state warnings; printed pp.637–639 were rendered and actually viewed to verify Proposition 3.3, Theorem 3.7 and the conjugacy proof. The images are `literature/papers/Gordon_Perry_2006_read-07.png` through `-09.png`. Did not read/reprove the later nonisometry classification, heat-invariant calculation, or the earlier compact-manifold papers. No targeted-search corrigendum was located; not an exhaustive assertion.

## Exact scope, in mathematical paraphrase

Published Theorem 3.7 assumes an effective orthogonal torus action on R^n, two invariant smooth metrics equal to the Euclidean metric off a compact set, and common Lebesgue volume. For every subtorus K of codimension zero or one, an orthogonal map F_K commuting with the torus must induce an isometry of the two principal-orbit K-quotients. The scattering phases coincide. The proof establishes the stronger identity S_2=Q_boundary S_1 Q_boundary^(-1), where Q is assembled from F_K pullbacks on character subspaces; it commutes with free scattering and transforms both incoming and outgoing asymptotics. The constructed examples are metrics, with pairs in dimension six and continuous families in dimensions at least eight.

The hypotheses include equality of quotient **metrics**, not merely quotient spectra. The theorem is not an exterior Dirichlet-obstacle theorem. The prose about later obstacle constructions is a research intention, not a theorem in this article.

## An exact selected-plane feature really exists in this medium mechanism

The following is a direct C3 calculation from Definition 4.3, not a claimed result quoted from the paper. Rename the paper's torus dimension q to avoid confusion with our fixed frequency k. Write R^(m+2q) with coordinates (x,u). Its metric makes

    E_i = partial_(x_i) + V_i,
    V_i = psi(x,u) [x,e_i]^*_u,
    E_(m+alpha) = partial_(u_alpha)

an orthonormal frame. Here psi depends on |x|^2 and |u|^2, and the starred field is an infinitesimal torus rotation in the u variables. The triangular frame has volume density one. Each E_i has divergence zero: rotation fields are divergence-free and annihilate psi. Thus, with the physical sign convention,

    Delta_g f = sum_i E_i^2 f + sum_alpha partial_(u_alpha)^2 f.

For a torus-invariant scalar f, V_i f=0 and V_i partial_(x_i)f=0, so Delta_g f=Delta_0 f. In particular, for a unit vector d lying in the fixed x-subspace and ANY prescribed k>0,

    p(x,u)=exp(ik d·x),  (Delta_g+k^2)p=0.

The actual scattered field is zero. This is an exact coefficient-one plane, not a rescaled auxiliary port profile. It explains why one should not dismiss all sector mechanisms merely by saying that the input is wrong.

It does **not** create an obstacle example. There is no material boundary in this medium. Inserting a nonempty Dirichlet wall while keeping this solution would require p=0 on that wall, whereas |p|=1 everywhere. Replacing the smooth metric by a sound-soft body is therefore a new, failed step for this explicit solution. No singular-metric or potential limit is licensed by the source.

## Independent three-dimensional geometric screens

An effective orthogonal torus in R^3 has dimension at most one: commuting nonzero infinitesimal rotations have the same axis. For rank one, K={identity} is among the codimension-one subgroups in Theorem 3.7. Its quotient is the entire principal-orbit set. The required F_K therefore already gives a global isometry (by continuity across the omitted axis). The character-by-character freedom that creates nonisometric metrics in higher dimension disappears. If one tries to impose the same data on Euclidean exterior Dirichlet domains, the boundary-preserving K={identity} map is already a rigid congruence. This is a test of the proposed extension's hypotheses, not an application of the published theorem to manifolds with boundary.

A narrower attempt is to retain ONLY the plane's invariant sector. For an axisymmetric Euclidean domain with axis d, its meridional operator and measure are

    L_0 = partial_r^2 + r^(-1) partial_r + partial_z^2,
    dmu = r dr dz,   r>0.

A quotient-metric isometry preserving this measure has r'=r and z'=epsilon z+c, epsilon=+1 or -1. Indeed a connected planar Euclidean local isometry is rigid; equality of weighted areas forces r'=r, and orthogonality gives the stated z'. A pure pullback fixing exp(ikz) rules out epsilon=-1 and requires exp(ikc)=1. Even allowing the exact unit-incidence normalization from physical translation covariance, the remaining axial translation multiplies FF4 by exp(ikc(1-theta·d)). Since a nonempty sound-soft obstacle has nonzero far field on an open angular set, this equals the old complete far field only for c=0. Thus this specific quotient-isometry route reduces to the identical domain. Nonlocal intertwiners at one frequency and nonaxisymmetric nodal-wall constructions are outside this screen.

**Decision.** Full exact transplantation and a true selected-plane invariant sector are real method inputs. Smooth Euclidean three-dimensional Dirichlet-domain realization is absent, and the direct rank-one and quotient-isometry implementations collapse as above. No original CB architecture with a remaining small independent repair theorem was obtained. A worker should not be assigned “convert these metrics into obstacles” without a new concrete construction that pays that change of operator and boundary.

**Search / do-not-cite check.** Checked current GUIDANCE. Searches included torus action, conjugate scattering matrices, isophasal obstacles, and the paper's named proposed extension. No directly usable smooth three-dimensional obstacle transplant was located in this bounded search; no claim about the whole literature follows. Primary theorem and proof, rather than a survey's phase/pole summary, support the scope recorded here.
