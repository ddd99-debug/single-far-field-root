# F2 frontier — 2026-10-13T03:15 UTC

**Actual finite quantity.** With the fixed axis and center of the exact X
model, K=(a_axis cross (x-o)) dot grad. For every finite polynomial P,
W=P(K)U is defined on the ACTUAL exterior and satisfies

    (Delta+k^2)W=0,
    (partial_R-Lambda_out)W=P(K)(partial_R-Lambda_out)p.

This uses the entire U=p+s, not a Fourier-projected germ continued through
material. No symmetry of the whole obstacle is assumed. On the local first
wall B_1 W=0, but on the second wall the first commutator is

    B_2 K U=-g' t^5 B_2 N_2 U,  N_2=w_2 dot grad_(X,Y).

For the same existing field, let its first nonzero conjugated coefficient
be V_n=F(theta)H_n, F=c_+e^(im theta)+c_-e^(-im theta), m=mu(n).
All lower jets are retained; n is the ACTUAL first order, not a new root.
Since angular differentiation commutes with first-wall synthesis, the
first nonzero second-wall commutator at degree n+4 is

    [t^(n+4)]B_2 P(K)U
       =-n cos(n alpha)[P(partial_theta),g]F.

In particular W=(K^2+m^2)U kills the leading carrier jet but has forcing

    [t^(n+4)]B_2 W
       =-n cos(n alpha)(g''F+2g'F'),

which is nonzero when F!=0 under the accepted strict slope m>r. Thus a
finite differential realization of the carrier projection propagates
legitimately but explicitly loses the second homogeneous wall.

**Next finite Cauchy coupling.** On any original smooth wall with outward
material normal nu, q=partial_nu U, a=K dot nu and K_T=K-a nu,

    (W_1,partial_nu W_1)=(a q, K_T dot grad_Gamma q-H_Gamma a q),
    W_1=KU,  H_Gamma=div_Gamma nu.

The intended next step is the whole Green identity, keeping both original
walls and all outer response terms. No short-arc bound is used.

**First unpaid arrow.** No signed estimate or source-annihilation result
shows these explicitly FORCED Cauchy data incompatible with the whole
coefficient-one p and outgoing s. This is a concrete remaining functional,
not a proof that the actual analytic kernel is zero. General X/CB stay open.

Dependencies: exact analytic entrance and first carrier from
24e75b775030b033; full first-wall reconstruction from 652aba28e912217b.
The finite commutators above are new author derivations, unverified advice.
No native submission, descendants, computation, or sibling-draft exposure.

**03:25 whole-consumer update.** The principal proof now evaluates the
complete original-exterior response, not only the local commutator:

    int_Gamma(K dot nu)|q|^2
      =2 Re{bar A(KF_o)(d)}+(k/8pi^2) Im int bar F_o KF_o,

and, for real finite P and Q(z)=P(-z)P(z),

    Im int_Gamma bar b_P q_P
       =-Im{bar A[Q(K)F_o](d)}+(k/16pi^2)||P(K)F_o||_2^2.

The entire original-wall Cauchy pair is explicitly
(b_P,q_P)=P(C_K)(0,q), with

    C_K=[[V dot grad,a],[-div(a grad)-k^2 a,V dot grad-Ha]],
    a=K dot nu, V=K-a nu.

All normal/meridional coupling and full walls remain. For P=K^2+m^2,
the outer source has nonzero spherical mean m^2 A exp(-ikL)/L, including
axial incidence. The first unpaid arrow is a bound on the complete signed
wall and forward terms; the displayed radiation square alone does not
pay it. See PROOF F2.12–F2.25. All new material remains unverified advice.
