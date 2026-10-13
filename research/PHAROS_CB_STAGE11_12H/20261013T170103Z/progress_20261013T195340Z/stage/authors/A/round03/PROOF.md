# Proof of the complete actual-source classification and flux consumer

Stage11 A03. AUTHOR_UNVERIFIED. Execution backend: PHAROS.
This proof uses accepted facts aa913544e84338bb, 2c98210dc59fde04 and
edce6d1507222d53 at the exact scopes recorded in DEPENDENCIES.md.
A02 author drafts are navigation, not accepted premises. All new steps
are proved here in this single object. There is no native release.

## 1. Whole fields and entire inputs are equivalent

We first work without the finite geometric hypothesis. For an entire
Helmholtz function a, the complete outgoing Dirichlet problem for trace
-a has a unique solution s_j[a]. Smoothness up to the complete wall,
linearity, outgoing uniqueness and the source convention are supplied
by edce6d1507222d53, proof Sections 0--2. Its Green calculation applies
to a general entire input without a growth hypothesis: only the input's
smooth values on the bounded material are used. With
q_j[a]=partial_nu_j(a+s_j[a]) it gives

    s_j[a]=-S_j^+q_j[a] in G_j,
    S_j^+q_j[a]=a in D_j.                              (1.1)

For clarity, inserting the outgoing traces -a and
q_j[a]-partial_nu_j a into the exterior double-minus-single formula
leaves -S_j^+q_j[a] plus the interior Green representation of a.
That interior representation is zero in G_j and a in D_j. No
real-frequency single-layer trace operator is inverted. Therefore
every material component and every resonant nullspace is retained.

Conversely, take any V in C, not necessarily bounded or radiating.
Let q_j be its full own-fluid normal derivative. Extend V_j by zero
inside D_j. The zero Dirichlet trace makes Vtilde_j locally H^1.
For a compact smooth test function, two integrations by parts with
the fluid inner normal -nu_j give

    (Delta+k^2)Vtilde_j=q_j delta_Gamma_j.              (1.2)

The layer satisfies (Delta+k^2)S_j^+q_j=-q_j delta_Gamma_j.
Thus a_j=Vtilde_j+S_j^+q_j solves the homogeneous equation on all of
R^3 in distributions. It is locally H^1; interior elliptic regularity
and the separated-kernel Green argument from edce6d1507222d53(0)
make it smooth and real analytic. Hence a_j is an entire input.

On E, where V_1=V_2, their difference a_1-a_2 is
S_1^+q_1-S_2^+q_2. In particular this entire difference is outgoing
outside a ball enclosing both walls. An entire outgoing Helmholtz
function is zero: its Green flux across any enclosing sphere has
zero imaginary part by the whole-ball identity; its outgoing limiting
flux is k||F||^2/(16pi^2), so its far field is zero. The convergent
outer expansion and continuation argument in the same accepted fact
then make it zero everywhere. Thus a_1=a_2=:a.

Equation (1.1) and outgoing uniqueness identify V_j with V_j[a].
Conversely, an a in I_com gives a pair in C. If the pair is zero,
then both q_j are zero, and (1.1) gives a=0. This proves the claimed
isomorphism, including all smooth common fields of arbitrary growth.

## 2. The complete common-jet injection

Now impose the geometric hypotheses in the statement. The exposed
transverse common-fluid sector at gamma belongs to E. Equality of
the two smooth own-fluid fields there identifies their one-sided
derivatives of every order at the curve. For each real component,
conjugate by the positive real factor (1-rho)^(1/2). Its transverse
Taylor coefficients form a smooth periodic tower. The actual
Helmholtz equation and both original wall zeros supply every finite
coefficient equation defining J_form. No assertion of convergence
of this tower is made and no physical PDE is continued into material.

Every coefficient in that formal system is real, so its complex
solution space is J_form tensor_R C. Accepted aa913544e84338bb gives
its complex dimension N=r-rank M, using the complete delayed
elimination and all the forced columns in its statement.

Suppose a common pair has zero tower. Then all transverse derivatives
vanish at every point of gamma, as do their s derivatives. Consequently
the full ordinary boundary jet of each real component is zero at a
point of gamma. The local assertion proved in Section 2 of accepted
2c98210dc59fde04 says that a nonzero real smooth Dirichlet Helmholtz
solution on a smooth one-sided domain cannot have a flat full boundary
jet. That proof first treats a general harmonic function by shifted-
center doubling, and then applies the lift exp(kz)v to a general real
Helmholtz function. Its use here does not enlarge a conclusion that
was limited to plane waves. Its required hypotheses are exactly the
own-fluid smoothness, homogeneous wall trace, and connected interior
continuation present here.

Thus the real components vanish on their connected own exteriors.
The jet map is injective. Since the actual PDE, traces and matching
conditions are real, C=C_R tensor_R C. Combining this with Section 1
proves all the dimension equalities and the bound in conclusion 1.

The original Re U and Im U are independent real common pairs. Indeed
a nonzero real combination has a nonzero combination of cos(kd.x)
and sin(kd.x), plus O(|x|^-1), at infinity. Along suitable sequences
on the ray R d it cannot vanish. Interior continuation gives the same
conclusion on each own exterior. Their complex equivalents U,bar U
are independent over C. This retains the fixed input coefficient one;
real phase projections are mathematical components of this one field.

## 3. Full physical time reversal

Define angular conjugate parity J as in the statement. The elementary
sphere integral gives, including its removable value at x=y,

    [exp(ik|x-y|)-exp(-ik|x-y|)]/(4pi|x-y|)
       =i c integral_S2 exp(ik omega.(x-y)) domega.      (3.1)

Its constant is checked from
integral_S2 exp(ik omega.z)=4pi sin(k|z|)/(k|z|).
The full FF4 source transform is

    F_j[a](omega)=-integral_Gamma_j exp(-ik omega.y)q_j[a](y)dS_y.

Conjugating (1.1) and using (3.1) gives

    conjugate(V_j[a])
      =conjugate(a)-S_j^-conjugate(q_j[a])
      =[conjugate(a)-i c H_(J F_j[a])]
                              -S_j^+conjugate(q_j[a]). (3.2)

The bracket is entire. The final term is outgoing and the total has
zero trace on the whole original wall. Outgoing uniqueness therefore
identifies the bracket as the incident input R_j a and gives

    q_j[R_j a]=conjugate(q_j[a]),
    F_j[R_j a]=J F_j[a].                               (3.3)

Applying (3.2) twice and using injectivity of input-to-total-field
proves R_j^2=I. If a is common, its far fields coincide, so both
brackets coincide and both conjugate total fields agree on E. Thus
R_1 a=R_2 a belongs to I_com. This is the complete-source reason for
invariance, not an inference from a bare opposite incident plane.

For a distribution T, differentiation under its pairing shows H_T is
an entire Helmholtz function. Complex conjugation gives H_(JT)=bar H_T.
Consequently (3.2) is precisely

    Rcal_j T=JT-i c J(Fcal_j T)=J(I+i c Fcal_j)T.        (3.4)

All normal sources in these equations are actual whole-wall responses.
Smooth dependence of the outgoing Dirichlet problem on a smooth
incident parameter, followed by its compact-source far-field formula,
gives a smooth kernel for Fcal_j. One can justify this directly by
difference quotients of the smooth boundary functions exp(ik e.y):
the bounded trace-to-solution and regularity estimates in
edce6d1507222d53(0) pass each parameter derivative through the solution,
and the separated far-field kernel passes all observation derivatives.
Thus (3.4) is defined on all D'(S^2), as well as on smooth densities.

## 4. Distributional injectivity and the N=2 classification

The map T -> H_T is injective. If H_T=0, differentiation at x=0
annihilates all coordinate monomials in omega. To see that these test
all distributions, set

    K_m(omega,eta)=(m+1)/(4pi)((1+omega.eta)/2)^m.

It is nonnegative with unit omega integral. For every fixed epsilon>0
its mass outside |omega-eta|<epsilon tends uniformly to zero, since
the base there is at most 1-epsilon^2/4. Hence K_m f -> f uniformly
for every continuous f. Rotation invariance makes K_m commute with
all rotation vector fields and their products. Those vector fields
span the tangent directions, so on a finite chart cover these products
control every fixed C^l seminorm. Therefore K_m f -> f in C-infinity
for every smooth f. Each K_m f is a polynomial in eta. Since T
annihilates those polynomials, distributional continuity gives T=0.

Suppose now the prescribed plane is common and N=2. Section 2 shows
that the entire common-field space is filled by U and bar U. In (3.2)
with a=p, put t_2=delta_-d-i c JF domega. Its outgoing response is
bar U, with full source bar q_j and far field JF. Section 1 then
identifies every common entire input with exactly one combination
alpha p+beta H_(t_2), and its sources and far fields with the same
coefficients. Distributional injectivity gives the exact kernel of K.
Equation (3.3) or R^2=I makes reversal exchange the two generators
antilinearly, as stated.

F cannot be zero: otherwise outgoing zero-far-field uniqueness would
give s_j=0 in G_j, whereas the plane p, of modulus one at each real
wall point, cannot have zero trace. Thus JF is a nonzero smooth
correction. An L^2 density cannot equal alpha delta_d+beta delta_-d
-i c beta JF domega unless alpha=beta=0, since d and -d are distinct
points and absolutely continuous measures have no point mass. For a
single unit plane delta_e, the same atomic comparison forces e=d or
e=-d. At e=-d the smooth correction would have to vanish, contradicting
F!=0. This proves the full source classification and its regular-input
restriction. It is independent of how many roots produced N=2.

## 5. The exact non-scattering kernel and the whole-wall range

Let Sigma and W be as in the statement. Both terms of L(a,b) match
on E; conjugation has not discarded their complete responses.
If L(a,b)=0, its exterior asymptotics give a+b=O(|x|^-1). A finite
sum of distinct plane waves with this decay is zero. Indeed its
squared modulus averaged over B_R has limit the sum of the squared
coefficients, because for xi!=0

    integral_B_R exp(i xi.x)dx
       =4pi[sin(|xi|R)-|xi|R cos(|xi|R)]/|xi|^3.

The decay instead gives mean tending to zero (the inner fixed ball
contributes O(R^-3), the exterior contributes O(R^-2)). Thus b=-a
and a belongs to W intersect bar W. The remaining equality says that
the scattered field s_1[a] is both outgoing and incoming. Its incoming
condition applied to its outgoing FF4 expansion gives zero far field,
and outgoing uniqueness gives s_1[a]=0. Its complete trace is -a,
so a=0 on Gamma_1.

Conversely such an a has zero scattered response on obstacle 1 for
both a and bar a. Hence L(a,-a)_1=0. Matching on E and continuation
in G_2 make the second component zero as well. Matching of V_2[a]
with the entire a outside a ball separately gives s_2[a]=0, so the
trace also vanishes on Gamma_2. This proves the exact kernel before
any attempt to eliminate its non-scattering part.

Distinct plane-wave independence gives

    W intersect bar W=span{p_e:e in Sigma intersect(-Sigma)}. (5.1)

Here is the required whole-wall lemma. A nonzero complex sum of at
most three antipodal frequency pairs cannot vanish on the complete
boundary of a nonempty bounded open D. If the active real direction
span has dimension at most two, choose a line direction perpendicular
to that span. The sum is constant on each such line. It is nonzero
at some interior point, because a nonzero analytic sum cannot vanish
on an open set. The finite endpoint of the line segment through that
point in D is a boundary point with the same nonzero value, a
contradiction.

Otherwise exactly three independent directions occur. Multiply the
sum by a fixed phase and take a real projection positive somewhere
in D. It has form u=sum_(j=1)^3 r_j cos(k omega_j.x+theta_j), r_j>=0.
Zero amplitudes return to the line case. For positive amplitudes the
three phase coordinates are invertible affine coordinates. On the
bounded transformed domain u has a positive interior maximum. At
that point each first coordinate derivative is zero and each second
coordinate derivative is nonpositive, so every cosine is one. Put
S=sum r_j and choose r_i<=S/3. Varying only that phase coordinate
gives u>=S-2r_i>=S/3>0 along the entire line. Its finite exit point
contradicts the zero boundary trace. This uses the exact finite sum;
it is not a maximum principle for a general Helmholtz function.

For s<=7, (5.1) involves at most three complete antipodal pairs.
The lemma kills exactly the kernel just identified, so dim image L=2s.
Section 2 gives 2s<=N. If there were at least five matched directions,
choosing five would give 10<=N<=8. There are therefore at most four,
and applying the same inequality to the entire matched set proves
the stated floor(N/2) bound. No extra data have been assumed.

## 6. Full Green form, reciprocity, and angular amplitudes

Fix one original obstacle and suppress its index temporarily. Let
a,b be entire inputs with full responses a+s_a,b+s_b and full sources
q_a,q_b. On G intersect B_R Green's identities have zero complete
wall term because both total traces vanish. Entire-entire Green
flux across S_R is zero by the whole-ball identity. Using (1.1),
the mixed sesquilinear sphere fluxes are exactly

    integral_S_R[bar a partial_r s_b-s_b partial_r bar a]
          =integral_Gamma bar a q_b,
    integral_S_R[bar s_a partial_r b-b partial_r bar s_a]
          =-integral_Gamma b bar q_a.                   (6.1)

For example the first equality is Green's formula on the whole ball
for the layer s_b=-S^+q_b, whose distributional source is q_b delta.
The outgoing-outgoing sesquilinear flux tends to
i c integral F_b bar F_a. Consequently

    integral_Gamma(bar a q_b-b bar q_a)
                  +i c integral F_b bar F_a=0.         (6.2)

The bilinear outgoing-outgoing flux tends to zero. Its other two
terms give the full reciprocity equation

    integral_Gamma a q_b=integral_Gamma b q_a.          (6.3)

For a=H_T,b=H_V these wall integrals equal, respectively,

    integral_Gamma bar a q_b=-<bar T,Fcal V>,
    integral_Gamma a q_b=-<T,P Fcal V>.                (6.4)

Thus every distribution is paired only against a smooth function;
no square or product of angular point masses enters. For smooth
densities (6.3) means Fcal^*=J Fcal J, and (6.2) means
Fcal-Fcal^*=i c Fcal^* Fcal. Hence Scal^*Scal=I. Independently
(3.4) and Rcal^2=I give J Scal J=Scal^-1; reciprocity makes this
inverse Scal^*, giving both sides of unitarity. Extension of these
identities to distributions uses the smooth kernels of all terms
other than the identity. Equality K T=0 is equivalent to common
responses by outgoing uniqueness on E, so (3.2) proves kernel
invariance. It gives K^* Scal_1 T=0 as well, but not K Scal_1 T=0.

The actual outgoing/incoming radial decomposition for a smooth
density g is useful for checking constants. Direct polar integration
gives

    H_g(R theta)=2pi/(ikR)
       [exp(ikR)g(theta)-exp(-ikR)g(-theta)]+O(R^-2).

Here is an elementary derivation including the endpoint regularity.
Choose the polar axis theta and write
G_theta(t)=integral_0^(2pi) g(t theta+sqrt(1-t^2)e(phi))dphi,
where e(phi) runs around the unit circle perpendicular to theta.
The circle average is smooth up to t=1 and -1: in a smooth tangent
chart at either pole, Taylor expansion followed by circle averaging
kills odd transverse monomials, so the expansion has integer powers
of 1-t^2; the Taylor remainder gives the same conclusion to every
fixed order. These bounds are uniform in theta on the compact sphere.
Moreover G_theta(1)=2pi g(theta), G_theta(-1)=2pi g(-theta), and
H_g(R theta)=integral_(-1)^1 exp(ikRt)G_theta(t)dt. Two integrations
by parts give the displayed expansion with uniform O(R^-2) remainder.
Applying the same calculation to ik t G_theta(t) gives its radial
derivative expansion. Thus no singular-density stationary-phase rule
has been assumed. The FF4 coefficients of the TOTAL response are

    A_g=-i Scal g/c (outgoing),     B_g=i Pg/c (incoming). (6.5)

Complex conjugation exchanges them with bar B_g and bar A_g.
Equation Scal J Scal=J makes (6.5) for Rcal g exactly that exchange.
The full limiting Green form is

    i c[<A_h,A_g>_2-<B_h,B_g>_2].                     (6.6)

For smooth densities (6.6) is zero by unitarity. Formula (6.5) is
not used pointwise for delta inputs. For those inputs the exact
finite-radius identities (6.1)--(6.4) are the valid calculation.

For the original pair the two independent real fields have complete
incoming/outgoing decompositions

    Re U=(p+bar p)/2+(s+bar s)/2,
    Im U=(p-bar p)/(2i)+(s-bar s)/(2i).                 (6.7)

Here s=-S^+q is outgoing and bar s=-S^-bar q is incoming. Their
outgoing incident representations, retaining the full correction,
are

    a_R=(p+bar p-i c H_(JF))/2,
    a_I=(p-bar p+i c H_(JF))/(2i),
    q_R=(q+bar q)/2,  q_I=(q-bar q)/(2i),
    f_R=(F+JF)/2,     f_I=(F-JF)/(2i).                 (6.8)

Their outgoing scattered terms are -S^+q_R and -S^+q_I. Equations
(6.7) and (6.8) are equal by (3.1). Both actual real fields have
zero self flux; all their mixed whole-wall forms are obtained by
the explicit invertible change of basis from U,bar U. Every equation
above is applied separately on G_1 and G_2 with its own source and
entire wall. Agreement of the outer data identifies their values,
not their values in hidden common-fluid components.

## 7. Evaluation on the saturated two-generator space

For any original matching plane let t_1,t_2 and f_1,f_2 be those in
the statement. At N=2 these columns exhaust the common space; the
following matrix calculation itself needs no finite dimension. Put
Q=integral|F|^2 and B=integral F(omega)F(-omega). Since
bar t_2=delta_-d+i c (PF)domega, direct application of (6.4) gives

    D_11=F(d),                       D_12=bar F(-d),
    D_21=F(-d)+i c B,                D_22=bar F(d)+i c Q.

The full outgoing radiation Gram matrix has diagonal Q and
off-diagonal entries bar B,B. Therefore (6.2) becomes exactly
D-D*=i c G. Its (1,1) entry is 2 Im F(d)=c Q; the (2,2) entry is
the same equation. Its (1,2) entry reads i c bar B=i c bar B,
and its conjugate entry supplies no new equation. This explicitly
retains the cross incident/scattered contributions of both phases.

Similarly the four values of (6.3) are the displayed matrix E in
the statement. Its off-diagonal symmetry is
bar F(d)=F(d)-i c Q, again the same optical equation; diagonal
symmetry is an identity. The change of basis (6.8) gives all own-wall
pairings of the actual real phases, so none has been omitted.

Positivity yields Q>=|B|, with possible equality retained. It does
not justify deleting a linear combination with zero outgoing far
field: that combination's entire incident function includes its
smooth correction and can lie in a complete-wall non-scattering
kernel. The finite-plane lemma of Section 5 does not apply to such
an input. This is why the full radiation Gram form, rather than a
strict positivity assertion, is carried through the calculation.

Subtracting the common t_2 equations yields

    K delta_-d=i c K(JF).                              (7.1)

It is not K delta_-d=0. The adjoint relation instead gives

    K^* delta_-d=0,
    K^*(delta_d+i c F)=0.                             (7.2)

At N=2 the common smooth kernel is zero, so in fact K(JF)!=0 and
the bare opposite-plane residual in (7.1) is nonzero. No conclusion
about K F follows from (7.1)--(7.2). Using Fcal_j delta_d=F gives
the exact expression K F=[Fcal_1,Fcal_2]delta_d. Replacing the
adjoint kernel in (7.2) by the original kernel would assume the
unpaid extra operator relation. The two operators are individually
normal by their own flux identities; this gives no normality or
commutation statement for their difference.

The stronger source classification separately says K F!=0 at N=2,
because F is a nonzero smooth density and the smooth common kernel
is zero. Thus an additional physical proof of K F=0 would supply
the desired contradiction. The angular identities have supplied no
such proof; their explicit model in the separate audit also has
K F!=0 by its zero regular kernel.

## 8. A different pairing: the two complete wall sources

We now keep the entire cross-wall kernel, not just its angular
radiation form. For common entire a,b put

    C_jl(a,b)=integral_Gamma_j bar q_j[a](x)
                  integral_Gamma_l Phi_k(x-y)q_l[b](y)dS_y dS_x.

The weak singularity is integrable even where the smooth walls
intersect; the source traces are smooth. Equivalently these are
the continuous single-layer traces on each wall, which avoids any
choice of intersection coordinates. Symmetry of |x-y| and (3.1)
give

    C_jl(a,b)-conjugate(C_lj(b,a))
       =i c integral F_b conjugate(F_a)               (8.1)

for every j,l, since both complete source transforms of a common
input have the same far field. Thus the anti-Hermitian part of the
full two-wall block matrix is i c times the radiation Gram matrix
repeated in all four blocks. The diagonal source difference stays
in its zero radiative subspace; this is not deletion of that source.

The source reconstruction in Section 1 gives everywhere

    S_l^+q_l[b]=b-Vtilde_l[b].                         (8.2)

At wall j, Vtilde_j=0, so (8.2) yields

    C_11-C_12=integral_Gamma_1 bar q_1[a] Vtilde_2[b],
    C_22-C_21=integral_Gamma_2 bar q_2[a] Vtilde_1[b]. (8.3)

In these equations each C has arguments (a,b). The traces in (8.3)
are zero inside the other material and on exposed common-fluid wall
patches. They need not be zero on walls of bounded common-fluid
components. All such traces are explicitly retained.

Let w_a=Vtilde_1[a]-Vtilde_2[a] and
mu_a=q_1[a]delta_Gamma_1-q_2[a]delta_Gamma_2. The pair agrees outside
a ball, so w_a is compactly supported and locally H^1, hence H^1.
Equations (1.2) and (8.2) give

    (Delta+k^2)w_a=mu_a,        S^+mu_a=-w_a.          (8.4)

The complete source difference is therefore nonradiating. Its
sesquilinear layer form is

    <bar mu_a,S^+mu_b>=C_11-C_12-C_21+C_22.

Testing (8.4) weakly against w_b, with a compact cutoff equal to
one on both supports, gives precisely

    <bar mu_a,S^+mu_b>
       =integral(grad w_b.grad bar w_a-k^2 w_b bar w_a). (8.5)

This proves the last equality with (8.3) and all its signs. The
right side is Hermitian because the Helmholtz operator is real
self-adjoint on compact tests. Its definition supplies no positivity
on the actual source span; the full negative mass term remains.
Zero radiation only states
that its anti-Hermitian part is zero. At N=2, w_a is the same linear
combination of w_U and bar w_U as the actual sources. Equations
(8.1)--(8.5) do not generate another common input or a sign of this
remaining form. If the hidden traces happen to vanish, the form is
zero; interior Dirichlet eigenfields are still allowed and have not
been projected out.

Thus this genuinely different full cross-source test locates the
unpaid information in an explicit whole-space Helmholtz energy and
the complete hidden-fluid wall traces. A comparison implying a
strict sign on the actual source span would be additional work.
No such comparison is included in the present conclusions.

## 9. Scope of the obstruction

Sections 6--7 prove exact redundancy of the stated angular identities
on the saturated physical span. The separate algebraic test in
ANGULAR_IDENTITY_AUDIT.md shows that all these angular identities,
even on their full infinite-dimensional distribution domains, can
hold with precisely two linked common generators and no regular
common input. It makes no claim to realize physical walls and is
not used to prove the physical statements above.

The original nonsymmetric source problem therefore still needs a
physical equation beyond this closed angular algebra: for example a
source-sensitive sign in (8.5), or a proved vanishing of the actual
commutator residual. The exact actual-field dimension is useful
because such a third input would give a contradiction at N=2; it
does not supply that input. All general uniqueness branches named
in the statement remain open.
