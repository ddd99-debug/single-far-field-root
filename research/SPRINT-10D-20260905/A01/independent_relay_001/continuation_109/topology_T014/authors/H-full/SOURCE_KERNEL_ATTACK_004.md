# Bounded whole-source-kernel attack and its limitation

AUTHOR_RESEARCH. This was explored to go beyond C108 H006's test of only the guaranteed null-source span. It is not the main stage output. No new actual state or control estimate resulted.

## The exact additional structure

At the actual nested zero state let g=t p_++epsilon q_z and w be its actual outgoing scattered field. In an enclosing-sphere normalized real zonal harmonic expansion,

    w=sum_l c_l H_l^+(r)Y_l0,
    J_w=2 sum_l conjugate(c_l)j_l(r)Y_l0,
    g_tilde=conjugate(g)+J_w,
    w_tilde=conjugate(w)-J_w.

All harmonics are retained. The complete outgoing far field is smooth and square-integrable, so the c_l are square summable up to unit phases. Consequently J_w is an entire L2-Herglotz wave: j_l(r)Y_l0 has the standard entire integral representation, and its density coefficients differ from 2conjugate(c_l)/(4pi i^l) only by the fixed harmonic convention. Cauchy–Schwarz controls all fixed complex compacts.

Because H_l^-=2j_l-H_l^+, w_tilde is outgoing outside the enclosing sphere. It solves Helmholtz on the entire exterior of A as the difference of conjugate(w) and an entire wave; its radiation there is therefore the actual outgoing branch. The total g_tilde+w_tilde=conjugate(U) vanishes on both whole walls. Thus M g_tilde=0. This is actual total-field time reversal, not free incidence replay.

As distributions of incident directions, g has the atom t delta_(+e3), whereas g_tilde has the atom t delta_(-e3); their other densities are L2. For t>0 these two incidences are complex-linearly independent. This atom distinction is exact: an L2 density cannot cancel a point mass. The map from finite measures/densities to entire Herglotz waves is injective, since its regular harmonic Taylor coefficients give every spherical harmonic moment and polynomials determine a finite measure (or distribution here).

For ANY entire axisymmetric incidence f with M f=0, its physical total field restricts to a Dirichlet eigenfunction at eigenvalue 1 of the actual shell B\A. This restriction map is injective: if its total field vanishes in the shell, unique continuation makes it zero in the connected exterior of A; then the entire f equals a negative outgoing field there and is itself outgoing. Green flux for an entire homogeneous field forces zero far field, and unique continuation forces f=0. Therefore

    dim_C ker(M on entire axisymmetric incidences)
         <= dim_C E_1^axis(B\A).                              (K1)

The shell eigenspace is finite dimensional. A direct proof uses compactness of H0^1 -> L2 and the energy identity ||grad v||²=||v||²: an infinite orthonormal eigenfamily would be bounded in H0^1 and have a convergent L2 subsequence, a contradiction. This argument retains the complete shell spectrum and does not assume simple eigenvalues.

If the ACTUAL shell eigenspace were exactly two dimensional, (K1) and the two independent incidences would yield

    ker M=span_C{g,g_tilde}.                                (K2)

In that special case an entire null source containing only the +e3 atom and an L2 density must be a multiple of g. Applying this to the exact allowed first source f_true reproduces the H006 coefficient test, now for the whole source kernel: degree >=5 first fixes its scalar multiple, degree 4 forces z_dot=0, degree 0 forces chi_dot=t_dot=0, and degree 3 forces u_dot=0. Here v!=0 makes the degree-3 coefficient nonzero, and the regular-wave recurrence gives its nonzero degree-4 derivative. It rules out a fixed-wall advancing source direction under the explicit spectral hypothesis (K2), not a moving-wall correction.

## Why this does not give the requested new estimate

The frozen S0 definition carries its old real shape inverse, not an explicit isolated rank-two shell spectral projector. The seed has exactly the two AXISYMMETRIC radial resonances 0 and 3 by C095 infinite_inverse, but a claim about the selected positive S0 needs an actual deformation/spectral-gap bound. We have not extracted such a bound for that fixed S0. Silently shrinking or replacing S0 would violate the assignment; merely citing proximity would hide an additional quantitative condition. For general non-small geometry new eigenspaces are explicitly allowed and (K2) must not be assumed.

Even if (K2) were verified, its conclusion only removes a geometry-free shortcut. The required motion has real h_A,h_B with the complete inner source -a_A h_A; time reversal supplies no inverse estimate for that physical correction or the quadratic load of file003. It does not separate the two-width symbol. This path therefore stops before a new protection or exclusion claim.

## Exact predecessor comparison

The targeted LOCAL_ONLY C107 index identified C011 first_pass/PROOF.md, blob b4ae7a65c5f8ba4d0e3ef8359e5a18e8129dfe6a, SHA256 879818e27273998571d7ce143579ba81985674ba15e5cba2a0ce5aba1889f5a1, earliest indexed commit cbc31110bc4738c0203b4244ccc22937d6f030b0. Its complete 227-line proof was read. Lemmas 1–3 and Theorem 5 already prove physical time reversal on plane-plus-smooth incident measures and an exactly two-dimensional GUARANTEED family, explicitly not a classification of the full common-data kernel. Its operation is the same as the harmonic formula above. This part is old coverage.

The shell injection (K1) is a direct finite-dimensional bound written above; no firstness is asserted. The missing actual spectral equality prevents its proposed upgrade (K2) at S0 from becoming a result. Neither a verdict nor an unread external paper is used. Public searches returned no applicable new theorem; no public source was imported, and no private source/proof was uploaded.

Reproduction: use H^- =2j-H^+, all harmonic coefficients and exterior uniqueness; test the singular support of the two incident measures; apply the actual shell energy compactness argument. No floating computation, spectral scan, optimization or certificate replay was performed.
