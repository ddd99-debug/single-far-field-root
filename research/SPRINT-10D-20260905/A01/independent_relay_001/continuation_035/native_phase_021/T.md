# Removing position escape for the actual finite-incidence family

This is a complete proposed application of G, with its full proof supplied as a dependency. It does not assert the global physical sequence exists. No translated source is discarded and the prescribed plane keeps coefficient EXACTLY one.

## 1. Uniform entire bounds for the actual auxiliary incidence

Use normalized base radii a,b and H_l(a) from the carrying construction and the original fixed k,d. For u in I=[.08,.09], chi modulo2pi, zeta=u+i/10, write
q0(u,chi)(x)=e^(i chi)[A0 j0(k|x|)+A3 j3(k|x|)P3(d dot x/|x|)],
A0=-iH0(a), A3=-i zeta H3(a).
This is the SAME actual auxiliary incidence, not a changed angular approximation. The exact identity
int_(S2) exp(ik x dot omega)P_l(d dot omega)dOmega
       =4pi i^l j_l(k|x|)P_l(d dot x/|x|)
gives q0(x)=int exp(ik x dot omega)rho_(u,chi)(omega)dOmega, where
rho=e^(i chi)[A0/(4pi)+A3 P3(d dot omega)/(4pi i^3)].
The identity follows by projecting the plane's full harmonic expansion: Rodrigues' formula gives int_-1^1 exp(ikr s)P_l(s)ds=2 i^l j_l(kr), and the spherical addition formula supplies the rotated zonal factor. Both sides extend to C3 by their normally convergent entire series. This is a finite smooth density only for q0; the traveling plane remains its distinct coefficient-one atom.

The exact bound |P3|<=1 on [-1,1] gives
||rho_(u,chi)||_L1 <= |H0(a)|+sup_(u in I)|zeta||H3(a)|=:C0<infinity. (T1)
For any multi-index alpha and x in C3,
|partial^alpha q0(x)|<=k^|alpha| C0 exp(k|Im x|).       (T2)
The differentiations are justified by the bounded sphere integral. The constants are uniform in u,chi and ALL real translations of x. The explicit degree1,2 controls have the same property, with other finite constants, because their coefficients vary continuously over the compact parameter cylinder and their fixed radial denominators are nonzero. No source-moment cutoff is used.

## 2. Exact translation and phase normalization

Suppose actual control-free pairs have incidence
q_n=(1-t_n)q0(u_n,chi_n)+t_n p, 0<t_n<1, t_n->1.
First divide both actual total and outgoing fields by t_n. This leaves both whole zero walls unchanged and gives the exact incidence
p+epsilon_n q0(u_n,chi_n), epsilon_n=(1-t_n)/t_n->0.    (T3)
Let z_n be ANY real axial translation. Translate BOTH obstacles by -z_n d and set
q'_n(x)=exp(-ik z_n)[p(x+z_n d)+epsilon_n q0(u_n,chi_n)(x+z_n d)],
s'_n(x)=exp(-ik z_n)s_n(x+z_n d)/t_n.                 (T4)
Here s_n denotes the original scattered field before division. The plane term in q'_n is exactly p(x), because exp(-ik z_n)exp(ik(x dot d+z_n))=p(x). The remaining density is
epsilon_n exp(ik z_n(omega dot d-1))rho_(u_n,chi_n)(omega).
Its L1 norm is at most epsilon_n C0. Therefore T2 proves q'_n->p with all derivatives UNIFORMLY on each fixed complex compact set, even if |z_n|->infinity. Arbitrary entire incidences with only local real convergence would not justify this step; the actual finite-incidence bound is essential.

Both whole boundary traces in T4 are zero. The scattered fields are outgoing in the translated exteriors. Their full far fields acquire the same factor
 t_n^-1 exp(ik z_n(hat x dot d-1)),
so equality is preserved exactly. Every physical source is translated with its obstacle; none remains in the exterior. The incidence coefficient-one normalization has not changed k or d.

## 3. Recenter the actual meridian maps and apply G

Assume the physical pairs in T3 admit meridian maps Phi_n and moduli Q_n with the SAME geometric conditions as G, EXCEPT that no absolute bound on |Phi_n| is assumed. Thus for one eta>0, Phi_n is holomorphic and real-conjugation symmetric on Q_n exp(-eta)<|w|<exp(eta), its first and second derivatives are bounded by M, its physical meridian difference quotient has uniform lower bound m and upper bound M, and it has the specified positive-imaginary orientation. No bound on Q_n away from0 or1, no outgoing-field bound and no spatial location bound are imposed.

Choose z_n=Phi_n(1), which is real, and set Psi_n(w)=Phi_n(w)-z_n. This is precisely the axial translation T4. Derivatives, difference quotients and orientation are unchanged. For any w in the complex annulus, join1 to w first radially on the positive axis and then by an arc of angular length at most pi. This path stays in the annulus and has length at most (2+pi)exp(eta). The derivative bound therefore gives

       |Psi_n(w)| <= (2+pi)exp(eta) M.                (T5)

After enlarging M once, these translated maps satisfy EVERY geometric hypothesis of G. The translated actual incidences satisfy its convergence hypothesis by T2--T4. Apply the COMPLETE actual-field proof of G: Q_n cannot approach either endpoint; a subsequence of translated walls converges with all derivatives to two distinct analytic admissible whole zero walls; and the corresponding actual outgoing fields converge to a common nonzero scattered field for the SAME coefficient-one plane p. Thus the limit is an exact original physical pair if the sequence and derivative/injectivity/width bounds exist.

The conclusion also holds for a controlled sequence if, after division by t_n, the finite auxiliary/control coefficients tend0 and their densities have uniformly bounded L1 norms before multiplication by those coefficients. That is an additional condition on an ACTUAL sequence. The local c=O(t^2) formula near t=0 gives no such endpoint estimate.

## 4. Net use and first remaining condition

For this actual incidence family, spatial drift is not an independent obstruction to the compactness route. Neither modulus collapse nor disappearance of the common scattering needs to be ruled out by an extra normalization assumption: G derives those facts from the actual physical fields. What remains to prove is an actual sequence of coefficient-free pairs with t_n->1 and uniform meridian analytic width, first/second derivative bounds and a positive physical difference-quotient lower bound. The current local winding theorem supplies pairs only for small t. No unbounded-lambda continuation or these uniform geometric bounds has been obtained.

This is a sufficient special counterpair route, not a uniqueness theorem under added geometric restrictions. No original completion or final nonauthor audit is claimed. The fixed-base phase020 W family and all earlier unexcluded routes remain preserved.
