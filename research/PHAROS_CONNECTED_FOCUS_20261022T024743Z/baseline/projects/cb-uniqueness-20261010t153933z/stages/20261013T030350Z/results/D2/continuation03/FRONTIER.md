# D2 continuation03 — componentwise PDE/source handoff

AUTHOR/UNVERIFIED; no native submission or acceptance. Same sub20/Stage08, old wall clock canceled. This is the recovered assignment's substantive proof boundary, not a stage-stop request. The unchanged C2 partial body is copied as CARRIED_C2_PROOF.md with SHA256 ca2ee2f02baf75c2c5db40658e6d21e5c0a00e12e842357e7a34788d97fa5120.

**Actual cross-source now evaluated.** On every bounded common-fluid component C, w=U1-U2 has trace -U2 on the wall-1 face and U1 on the wall-2 face. With Vj=Sj qj, Uj=p-Vj and inner products linear in the first entry,

\[
A_C=\int_{B_1}q_1(\bar p-\bar V_2)=\int_{B_2}(p-V_1)\bar q_2=-Q_C(U_1,U_2).
\]

For tau>0 (take tau=k), s=k^2+tau^2, choose the distinct forced test z=R_tau w, R_tau=(A_C^D+tau^2)^-1. Its ENTIRE source is Lz=sz-w. The lift v=w-sz carries the full actual quotient trace. Its complete signed Green work and positive component value are

\[
\mathfrak b_C(w)=\langle Lz,w\rangle=\sum_n\frac{k^2-\lambda_n}{\lambda_n+\tau^2}|w_n|^2,
\quad Q_C(w)=\mathcal E_\tau(v)+s\mathfrak b_C(w),
\]
\[
\mathcal E_\tau(w)=\mathcal E_\tau(v)
+s^2\sum_{\lambda_n\ne k^2}\frac{\lambda_n+\tau^2}{(\lambda_n-k^2)^2}|v_n|^2
+s\|\Pi_Cw\|^2.
\]

Every resonant compatibility is Pi_C v=0, equivalently N_C(e)[v]=0 for every Dirichlet k-eigenfunction. All homogeneous solutions are v+sR'_C v+a; the full original conormal equation C3.33 retains a=Pi_C f. No arbitrary nonresonant inverse or zero-kernel choice.

For the two original lifts vj=Uj-sR_tau Uj, the scalar E1 can substitute into is

\[
\boxed{A_C=-a_\tau(v_1,v_2)+s\langle v_1,v_2\rangle
+s^2\sum_{\lambda_n\ne k^2}\frac{(v_1)_n\overline{(v_2)_n}}{\lambda_n-k^2}.}
\]

All material pieces are summed in C3.42–C3.44:
E_tau(h)=E_tau,M1(U1)+E_tau,M2(U2)+sum_C E_tau,C(w)=s(N1+N2-2Re P_H)+2Re sum_C A_C. At tau=k, sum_C|A_C|<=2k^2 sqrt(N1 N2); no uniform component spectral gap is assumed.

**Whole higher mixed load retained and bounded.** For the existing P=K^2T, m=p-(V1+V2)/2, w=V2-V1, the hidden term is exactly
I_H=-integral_H grad chi dot[bar(Pm)grad w-w grad bar(Pm)+bar(Pw)grad m-m grad bar(Pw)]. C3.19 includes both exclusive and the shared differentiated-wall flux. C3.21 includes the complete cutoff body AND its nonzero trace term. The concrete gap-free bound is

\[
|I_H|\le\frac{\|\nabla\chi\|_\infty}{\tau}
\left[\sqrt{E_{\tau,H}(w)E_{\tau,H}(Pm)}+
\sqrt{E_{\tau,H}(m)E_{\tau,H}(Pw)}\right].
\]

C3.47 adds both material terms, each with sqrt(E_tau,Mj(Uj) E_tau,Mj(PUj)), giving the whole original-wall load. Every field remains an explicit function of unit p and original qj.

**Geometry paid in the author derivation.** Boundary(C) is contained in the two compact smooth walls; their O(epsilon) tubular volume bounds the variation of distance cutoffs of 1_C. Thus C has finite perimeter. Reduced face incidence is proved using exclusive-wall halfspaces, same-side tangent graph maxima, and zero-density opposite-side tangencies. No corner Gauss–Green or general H1 face-trace theorem is assumed. Rough spectral conormals use H1/H_0^1 throughout.

**First unpaid implication.** These exact values and finite bounds do not constrain the combined signed original source strongly enough to separate the walls. The evaluated b_C has both spectral signs, and material real-frequency energies also remain. Equal far fields do not force the positive norm E_tau(h) to vanish.

**Concrete next input.** E1's full actual q1,q2 Cauchy relation should be substituted in the boxed cross-scalar (PROOF C3.40), retaining resonant conormals C3.33 and the material sum C3.42/C3.44. For P use the complete consumer C3.22 and bound C3.47. No cross-interface layer-matrix derivation was duplicated here. N/X/CB/SC remain OPEN.
