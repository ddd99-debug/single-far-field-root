# Complete actual-source classification and its exact time-reversal consumer

Stage11 A03. Execution backend: PHAROS. AUTHOR_UNVERIFIED.
One complete proposed object; no native submission is authorized or made.
The statement and PROOF.md belong together. The source classification
consolidates A02; the all-field entire-input reconstruction and the full
time-reversal/flux audit are the additional A03 work.

## 1. Original objects and the finite geometric hypothesis

Fix k>0 and d in the unit sphere S^2 before choosing two nonempty bounded
open obstacles D_j in R^3, j=1,2. Each material is path connected, each
complete boundary Gamma_j is connected, compact, embedded, one-sided and
C-infinity, and each own exterior G_j=R^3 minus closure(D_j) is connected.
Write nu_j for the normal from material to its own fluid, and E for the
unbounded component of G_1 intersect G_2. The original coefficient-one
plane is p(x)=exp(ik d.x). Its complete sound-soft responses are
U_j=p+s_j, with U_j=0 on the whole Gamma_j and s_j outgoing. Use FF4:

    s_j(R omega)=exp(ikR)F_j(omega)/(4 pi R)+O(R^-2).

For the finite geometric conclusions only, impose the exact hypotheses
of accepted fact aa913544e84338bb, as follows. There is an exposed smooth
closed curve gamma in Gamma_1 intersect Gamma_2 intersect boundary E
with orthogonal normals. Orient arclength s modulo L by T=nu_1 cross nu_2,
put e_1=nu_2, e_2=nu_1, and define x,y,tau by

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

The twist tau is nowhere zero. In the tube gamma(s)+X e_1+Y e_2 the
complete original wall germs are (t,f_1(s,t)) and (-f_2(s,t),t), where
f_i and all their coefficients are real smooth periodic and begin in
degree two. Set delta=[t^3](f_1+f_2), psi(s)=integral_0^s delta/tau,
assume psi(L)=0, and set

    w=exp(2 psi),
    h_n=sqrt(|tau(0)|/|tau(s)|) exp(-(n+1)psi),
    c_n=n(n+2)tau/(n+1)  (n positive even).

Let J_form be the real space of all smooth periodic formal transverse
towers W=sum W_l(s,X,Y) satisfying both complete wall substitutions and

    [Delta_perp+D((1-rho)^(-2)D)+k^2
     +(x^2+y^2)/(4(1-rho)^2)+(D beta)/(2(1-rho)^3)
     +5 beta^2/(4(1-rho)^4)]W=0,

where rho=xX+yY, D=partial_s-tau(-Y partial_X+X partial_Y), beta=D rho,
and W_l is a real homogeneous polynomial of degree l. No convergence is
part of this definition. Retain the accepted D0 hypothesis: the complete
first transport period O_n^(1) in aa913544e84338bb(S3)--(S6) vanishes for
every positive even n. These periods use both full walls and the
harmonic-free inverse

    I(zeta^a zetabar^b)=zeta^(a+1)zetabar^(b+1)/(4(a+1)(b+1)),
    zeta=X+iY.

The exact second period D_n and its real polynomial P are those of
aa913544e84338bb(S7), namely

    D_n=n(n+5)/(n+4) P(n)/[(n+1)(n+3)(n+5)].

Assume P is not identically zero. Let r be the number of its positive
even roots. Let M be the exact r-by-r matrix in that fact(S11)--(S12):
in the complete marked-interval recursion for the even harmonic
constants b_n, eliminate every nonroot using its nonzero D_n, retain
every root and its full constraint, and retain all zero rows. All
forced descendants and their derivatives enter this definition. Put

    N=r-rank M=dim_R J_form,       0<=N<=r<=8.

The equality is the accepted conclusion, not an additional assumption
of this object. No matrix truncated to the two physical phases is used.

## 2. Fields, inputs, sources, and transformations

Let C be the complex vector space of pairs V=(V_1,V_2) of smooth
Helmholtz solutions on the complete respective G_j, smooth up to their
whole walls, with V_j=0 on Gamma_j and V_1=V_2 on E. There is no growth
or radiation requirement on V. Let C_R be its real subspace.

Let A be the space of all entire complex Helmholtz functions on R^3.
For a in A let V_j[a]=a+s_j[a] be the outgoing sound-soft response and
q_j[a]=partial_nu_j V_j[a]. Let I_com={a in A:V_1[a]=V_2[a] on E}.
These comparison inputs are mathematical functions; no equality for
unmeasured incident data is assumed. Write F_j[a] for their FF4 far
fields. Define the complete layer operators

    S_j^+q(x)=integral_Gamma_j exp(ik|x-y|)q(y)/(4pi|x-y|)dS_y,
    S_j^-q(x)=integral_Gamma_j exp(-ik|x-y|)q(y)/(4pi|x-y|)dS_y.

On angular distributions T in D'(S^2) the pairing is complex linear
without conjugation, and

    H_T(x)=<T(omega),exp(ik omega.x)>,
    (Pg)(omega)=g(-omega),   (Jg)(omega)=conjugate(g(-omega)),
    <PT,phi>=<T,phi(-.)>,
    <conjugate(T),phi>=conjugate(<T,conjugate(phi)>),
    <JT,phi>=conjugate(<T,conjugate(phi(-.))>),
    c=k/(8pi^2),
    Fcal_j T=F_j[H_T],  Scal_j=I+i c Fcal_j,
    Rcal_j=J Scal_j.

P is complex linear and J is antilinear. The use of the letter P for
angular parity in these operator formulas is distinguished by its
argument from the scalar polynomial P(n). Fcal_j has a smooth angular
kernel. It sends distributions to smooth functions; the added identity
in Scal_j acts on distributions. On L^2 the area inner product is
<f,g>_2=integral f conjugate(g), linear in the first entry. Adjoints
below refer to this Hilbert space and their smooth-kernel extensions.

## 3. Conclusions

1. On arbitrary original smooth obstacles, with no finite geometric
hypothesis needed, the map a -> (V_1[a],V_2[a]) is an isomorphism
I_com -> C. Its inverse is the complete-source construction

    a=Vtilde_j+S_j^+q_j,    q_j=partial_nu_j V_j,

where Vtilde_j equals V_j in G_j and zero in D_j. The same entire a
is obtained from both walls. In particular

    V_j[a]=a-S_j^+q_j[a] in G_j,
    S_j^+q_j[a]=a throughout D_j.

Under the finite geometric hypothesis the common-jet map is injective,
and

    dim_C I_com=dim_C C=dim_R C_R <= N.

2. The physical time reversal on entire inputs is the antilinear map

    R_j a=conjugate(a)-i c H_(J F_j[a]),
    V_j[R_j a]=conjugate(V_j[a]),     R_j^2=I.

It maps I_com into itself with R_1=R_2 there. On angular distributions
it is exactly Rcal_j. Reciprocity and the full Green form give

    Fcal_j^*=J Fcal_j J,
    Scal_j^* Scal_j=Scal_j Scal_j^*=I,
    J Scal_j J=Scal_j^*.

The last two assertions are Hilbert-space statements with the stated
smooth extensions; no product of two singular distributions is used.
With K=Fcal_1-Fcal_2 one has

    Rcal_1(ker_D' K)=Rcal_2(ker_D' K)=ker_D' K.

These claims do not require finite N. They do not assert that the two
far-field operators commute or that K is normal.

3. Suppose Sigma is a finite set of s distinct directions whose full
outgoing responses actually match for this same pair. Put
W=span_C{exp(ik e.x):e in Sigma} and bar W={conjugate(a):a in W}.
The complex linear map

    L(a,b)_j=V_j[a]+conjugate(V_j[conjugate(b)]),
           (a,b) in W direct-sum bar W,

has the exact kernel

    {(a,-a):a in W intersect bar W, a|Gamma_1=0}.

The displayed trace condition is equivalent here to vanishing on both
complete walls. Thus dim image L=2s-dim Z, where Z is that complete
non-scattering space. A nonzero sum on at most three antipodal frequency
pairs cannot vanish on a whole bounded wall. Consequently Z=0 for
s<=7 and 2s<=N under the finite hypothesis. As N<=8, the full set of
matched unit-plane directions has cardinality at most floor(N/2).
No matched direction beyond the originally supplied one is presumed.

4. Suppose the original prescribed far fields match, and N=2. Let F
be their common far field, q_j their whole sources, and

    t_1=delta_d,
    t_2=delta_(-d)-i c (JF) domega,
    a_1=p,  a_2=H_(t_2).

Then F is nonzero and the complete spaces are exactly

    C=span_C{(U_1,U_2),(conjugate(U_1),conjugate(U_2))},
    C_R=span_R{(Re U_1,Re U_2),(Im U_1,Im U_2)},
    I_com=span_C{a_1,a_2},
    ker_D' K=span_C{t_1,t_2}.

For a=alpha a_1+beta a_2 the full source on wall j is
alpha q_j+beta conjugate(q_j), and its outgoing far field is
alpha F+beta JF. Reversal sends (alpha,beta) to
(conjugate(beta),conjugate(alpha)). The angular common kernel has
zero intersection with L^2. The only matched unit plane is p_d,
including exclusion of the bare opposite plane. These assertions
need N=2, not r=2. The finite-dimensional bounds in 1 and 3 need
only finite N; time reversal in 2 needs neither.

5. For any original matching plane, the whole-wall Green pairings
of its two independent phases retain the complete scattered response
and close on the two displayed derived inputs. These matrix identities
need no finite geometric hypothesis; at N=2 they exhaust the common
space. In the basis t_1,t_2 set Q=integral|F|^2 and
B=integral F(omega)F(-omega).
With f_1=F,f_2=JF, their exact sesquilinear evaluation matrix is

    D_ab=<conjugate(t_a),f_b>,
    D=[[F(d),conjugate(F(-d))],
       [F(-d)+i c B,conjugate(F(d))+i c Q]],
    G_ab=integral conjugate(f_a)f_b
      =[[Q,conjugate(B)],[B,Q]],
    D-D*=i c G.

Their bilinear reciprocity matrix is

    E_ab=<t_a,P f_b>,
    E=[[F(-d),conjugate(F(d))],
       [F(d)-i c Q,conjugate(F(-d))-i c conjugate(B)]],
    E=E^T.

Both conditions reduce to 2 Im F(d)=c Q. This is an exact calculation
on the full linked span, not the deletion of a scattered term. Possible
zero eigenvalues of G remain. The proof gives the incident/outgoing/
incoming decompositions and both original own-domain Green identities.

For a,b in I_com define the complete cross-source pairings

    C_jl(a,b)=integral_Gamma_j conjugate(q_j[a]) S_l^+q_l[b].

They obey

    C_12(a,b)-conjugate(C_21(b,a))
         =i c integral F_b conjugate(F_a).

For w_a=Vtilde_1[a]-Vtilde_2[a], a compact H^1 field, the retained
Hermitian difference-source form is exactly

    C_11-C_12-C_21+C_22
       =integral_R3(grad w_b.grad conjugate(w_a)-k^2 w_b conjugate(w_a))
       =integral_Gamma_1 conjugate(q_1[a]) Vtilde_2[b]
          +integral_Gamma_2 conjugate(q_2[a]) Vtilde_1[b].

Each term has arguments (a,b). Hidden-fluid traces on the last line
are retained. This real Helmholtz form is not asserted to have a sign.
Its radiative part is zero for the complete nonradiating source
difference, without removing that source or an interior resonance.

## 4. Status and exact first gap

The source classification and rank consumer are necessary conditions.
They give scoped exclusions when their explicit dimension tests fail.
The nonsymmetric N=2 flux calculation supplies a limitation: standard
unitarity, reciprocity and physical time reversal close on the linked
span. A separate algebraic audit in ANGULAR_IDENTITY_AUDIT.md constructs
unitary reciprocal smoothing operators with exactly that distributional
kernel and no regular common input. It is an operator test, not a pair
of physical obstacles or a predecessor of the physical assertions.

The new physical requirement still unpaid is a sign or nondegeneracy
for the retained complete cross-source form, or another equation that
forces a third actual common input. In particular

    K F=[Fcal_1,Fcal_2]delta_d

is an exact residual and is not proved zero. At N=2 the
source classification requires K F!=0, since F is a nonzero smooth
density; a physical equation forcing its vanishing would give the
missing contradiction. No symmetry of the original pair, extra
illumination, interior continuation of a physical
field, or equality on hidden fluid is inserted. General N/X/CB/SC
remain OPEN. P identically zero is outside the finite hypothesis here
and is examined only in the separate A03 probe.
