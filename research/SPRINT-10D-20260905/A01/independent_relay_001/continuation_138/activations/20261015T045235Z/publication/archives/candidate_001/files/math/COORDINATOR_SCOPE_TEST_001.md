# Directed scope and mechanism tests (author research, not accepted)

The exact C059 sphere formula and its complete derivative-tail proof are the mathematical inputs. The C137 estimate is recorded as historical scope only; no local C4 threshold is used to solve T_sph.

## Literature scope check

Rainer Kress, *Uniqueness in inverse obstacle scattering for electromagnetic waves*, https://num.math.uni-goettingen.de/~rkress/ursi.pdf, was downloaded and extracted locally. Its acoustic discussion says the Liu result compares two sound-soft balls. Its electromagnetic Theorem 2 proof also uses both geometries being balls to rotate one incident datum to all directions. That inference is unavailable for an arbitrary axisymmetric inner D. The source is context, not a carrying theorem for T_sph. Full downloaded text is in data/c138.refs/literature/kress_uniqueness_survey.txt; exact download binding is alongside it. Hu–Liu's 2014 point-source ball/polyhedron preprint is also only context and has a different illumination. Neither paper is imported as a solution of the present target. No novelty priority assertion is made.

## Exact modal phase interface

With t=kr and A=ka, write

    R_l(t,A)=j_l(t)y_l(A)-j_l(A)y_l(t),
    U_a/e^(ikd·c)=sum_l gamma_l(A) R_l(t,A)P_l(mu),
    gamma_l(A)=(2l+1)i^(l+1)/h_l^(1)(A).

Every R_l is real on the real punctured radius interval. The whole spherical radial current integrates to zero by orthogonality, since each diagonal modal product R_l R_l' is real. Thus a bare integrated flux argument cannot provide a new contradiction. Pointwise interference between distinct degrees must be retained.

For a complex field u, J=Im(conjugate(u) grad u) is divergence free in real fluid. In axisymmetric cylindrical variables (rho,z), a stream function can be defined locally by dPsi=rho J_z d rho-rho J_rho dz. A full zero wall has J=0 there and Psi constant. This is only an exploratory interface: no global sign, no nonvanishing, and no closed-wall exclusion has been proved. General positivity of Psi cannot be assumed. Any useful test must be established for this actual complete modal field, including all low degrees and phase interference.

Two stronger shortcuts are presently unsupported: |scattered field|>1 throughout 0<r<a, and nonvanishing of the full complex field on the positive axis. Neither is a premise. Even a successful axis test would require all k,a and all interior radii, not samples or one K.

No new theorem is accepted in this note. It records concrete tests and a scope limitation for the continuing native author.
