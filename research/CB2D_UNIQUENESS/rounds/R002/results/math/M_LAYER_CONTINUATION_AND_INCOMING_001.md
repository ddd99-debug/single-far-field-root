# M / R002 / layer continuation and the angular-regularity attack

RH_MODE=RETHLAS_ONLY. Author research, UNRESOLVED; not an original-target proof and not independently reviewed.

## 1. Exact scope and hypotheses

Fix the original preselected k>0, d in S^1 and p(x)=exp(ik d·x), coefficient one. Suppose, for diagnostic purposes, that D_- is compactly contained in D_+, both are legal original smooth Jordan materials, and the actual total field U for D_- vanishes also on Gamma_+. Put A=D_+\cl(D_-). The common exterior field is then the actual field for D_+ by exterior uniqueness. Normals nu_± point from the corresponding material into its exterior. Set q_±=partial_nu± U on Gamma_±. Both densities are actual, not independent controls.

Use Phi=(i/4)H_0^(1)(k|x-y|), L=Delta+k², L Phi=-delta, S_±q(x)=integral_Gamma± Phi(x-y)q(y)ds_y. These are R001 starting conventions, reused.

## 2. Exact continuation identities

Let W_± denote zero extension of the corresponding physical total field into D_±. Distributionally W_±=p-S_±q_±. Consequently:

- In the common exterior, S_+q_+=S_-q_-=p-U.
- In A, the original integral S_+q_+=p, whereas S_-q_-=p-U.
- In D_-, both original integrals equal p.
- Globally S_+q_+-S_-q_-=U 1_A as a locally integrable distribution.

In particular the analytic continuation of the EXTERIOR germ S_+q_+ through Gamma_+ into A, provided by p-U, equals S_-q_-. It is not the original INTERIOR branch of the integral S_+q_+, which equals p. Their difference is U. Since U=0 on the wall, their values agree there; their normal derivatives differ by q_+.

Proof: the zero-extension identities hold for each original scatterer. Subtract them, using actual exterior equality and the different physical support regions. Analyticity of p-U near Gamma_+ follows because Gamma_+ is strictly inside the fluid of D_-. No continuation through Gamma_- is assumed.

## 3. Primary-source audit, not a theorem import

Downloaded source: A. G. Ramm, “Uniqueness theorem for inverse obstacle scattering,” https://www.math.ksu.edu/~ramm/papers/697.pdf, three pages; local downloads/M/Ramm_697.pdf and extracted downloads/M/Ramm_697.txt. The entire proof and statement were read. The statement is for nested bounded three-dimensional Dirichlet obstacles and one fixed incident plane wave; it is not a two-dimensional theorem imported here.

Its equation (4) identifies the two single layers outside the outer obstacle. The subsequent continuation step identifies this equality with the original layer integrals throughout the smaller obstacle's exterior. Section 2 gives the precise omitted branch change. The argument therefore does not establish the claimed exclusion. This diagnoses that proof step only; it does not refute uniqueness or produce physical counterexamples. The same jump issue is dimension independent.

## 4. Incoming angular sequence

On a physical circle C_R(o) outside D_+, expand the incident field in regular waves:
p(o+r(cos theta,sin theta))=sum_{m in Z} a_m J_m(kr)e^{im theta},
a_m=exp(ik d·o)i^m exp(-im alpha), d=(cos alpha,sin alpha).

With the circular outgoing DtN eigenvalues k H_m'(kR)/H_m(kR), the actual boundary source b=(partial_r-T_out)p has
b_m=-2i exp(ik d·o)i^m exp(-im alpha)/(pi R H_m(kR)).
Thus a_m=(i pi R/2)H_m(kR)b_m, |a_m|=1, and a_{m+1}=i exp(-i alpha)a_m for ALL signed integers. Amplitude a_0=exp(ik d·o) is essential.

Equivalently, under g(x)=integral_{S^1} exp(ik x·theta) h(dtheta), the incident measure h is exactly delta_d (and the center phase is introduced by translation). It is not an L² angular density. These facts are being independently reconstructed by I; this section alone is not an approval of all weak-space dependencies.

## 5. Candidate global arrow and why elementary shortcuts do not pay it

Let E_k(A) be the FULL complex H¹_0(A) Dirichlet kernel. The double-wall condition identifies U|A with one of these eigenfunctions. It is finite dimensional. To exclude the fixed p by this route one would need a theorem such as:

Every member of E_k(A) which extends to the entire physical exterior of D_- with “entire incident wave plus outgoing” decomposition has incoming angular distribution in L²(S¹).

If established for the exact distribution class including delta_d, this would exclude p. Finite dimensionality of E_k(A), however, does not prove this regularity: a finite-dimensional distribution space can contain a Dirac mass. Smooth or analytic Schwartz kernels of a far-field operator likewise do not by themselves regularize its nullspace; zero eigenvalue cannot be inverted.

A possible stronger input is an elliptic or microlocal coercivity theorem for the specific nested scattering comparison operator acting on angular distributions. Such a theorem has not been proved here. Positivity, unitarity and a finite-dimensional distributional nullspace must be stress-tested before they are used for that purpose.

## 6. First unpaid line

Two physical zero walls plus the complete incoming source condition => angular regularity excluding the fixed Dirac atom.

Sections 2 and 4 are exact diagnostic identities, not this implication. This draft does not close N2 and says nothing that identifies hidden fluid fields in X2.

## 7. Reproduction

Read the full downloaded primary proof; recompute the four regional zero-extension identities with L Phi=-delta and the stated normals. Check the source coefficient using J_m' H_m-H_m' J_m=-2i/(pi kR). Keep negative integer orders and the nonzero a_0.

