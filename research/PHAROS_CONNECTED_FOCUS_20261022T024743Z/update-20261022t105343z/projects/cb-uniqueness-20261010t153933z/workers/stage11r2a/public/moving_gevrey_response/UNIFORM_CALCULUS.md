## P.8. A finite uniform construction of the COMPLETE actual DtN

P.0–P.7 are internal steps of this R2A18 proof. They carry the R16
norm correction: an m-component pair gives m A(1-Br)^(-d); the inverse
pair gives C_Z=8 A_Z; every two-coordinate vector/matrix conversion
gives 4m_i A_i. The R16 whole verdict was wrong/one critical/zero gaps.
It is not a predecessor. Repeat the scalar recurrence with order s_+
when needed: (23) also holds at s_+ because (n!)^s<=(n!)^(s_+).
No moving wall is required to be analytic.

This section supplies the uniformity absent from fixed-body native
91c17995419db195. Its repaired 6c–6e calculation needs a finite list:
localized ell derivatives |alpha|<=1,|beta|<=3 of order one; ell_0
derivatives |alpha|<=1,|beta|<=2 of order zero; separated-kernel input
C2; radiative-kernel input C2; metric/density/cutoff C8; noncritical
phase gaps; and observer-test C8. We construct all of these.

### 8.1. Finite physical data, without a symbol hypothesis

Transport one fixed finite smooth atlas and cutoffs of Gamma_* by
Phi_f. Add the actual q chart x_f on the protected patch. For every
finite j there is a common bound G_j for derivatives through j of
the embeddings, normals, densities, inverse metrics and transitions,
their positive lower bounds and reciprocal support/collar separations.
This is an input recipe: use the fixed reference C^(j+3) chart bounds;
the graph bounds delta rho^-l(l!)^s, l<=j+3; normal cross products and
positive divisions; and the finite sums m_i A_i sum_(l<=j+3)B_i^l(l!)^s
from the corrected pairs (69),(71)–(73) in the q charts. Apply (17)
to transitions and their inverses. No DtN symbol norm enters G_j.
The remote wall contributes only fixed finite smooth derivatives.

There are also common COMPLETE finite-order estimates

  ||Lambda_(f,±)b||_C^j <= T_j ||b pulled to Gamma_*||_C^(j+3), (76)

where T_j depends only on G_(j+6), fixed collar gaps, k, the trace
lift and 2K_*. To derive this, (49) gives the full H1 entrance from
the entire H1/2 trace. On the finite wall atlas subtract local
normal-constant smooth lifts. Their forcing has at most two trace
derivatives. Tangential differentiation has exactly commutator (33);
apply the finite estimate (29) successively on j+4 nested collars
and recover every normal derivative from (24). This gives H^(j+3)
of the solution from trace C^(j+3) and the retained H1 entrance.
The conormal is in H^(j+3/2), which embeds in C^j on a surface.
All constants are finite products/sums from j+3 such steps. Incoming
solutions are complex conjugates and obey the same bounds. With a
Fourier trace lift the same finite proof gives the H^(j+3)->H^(j+2)
DtN bounds used later. These are full operators, with full K_*.
Applying this finite zero-trace proof to the fixed original-plane
load also bounds the actual q_f in every requested finite global
C^j norm, by a constant times 2K_*||ell_p||. These bounds pay the
q factors in kernels with output outside the protected patch.

### 8.2. Finite calculus, its sources, and an explicit dependence rule

Use D=-i partial, the Fourier phase exp(i(x-y)·xi), and define

  [a]_(m,r)=max_(|alpha|+|beta|<=r) sup <xi>^(-m+|beta|)
                                  |partial_x^alpha partial_xi^beta a|. (77)

An S^m_(1,0) symbol has these bounds for every finite r. A classical
symbol also has the successive homogeneous expansion at large xi.
Each individual smooth surface has that calculus; the point here is
to bound only the named finite seminorms uniformly over the family.

Grubb, Distributions and Operators, author Chapter 7, paper_id
Grubb-dist7n, Theorem 7.5 gives compact-double-symbol H^t->H^(t-m)
boundedness, with a finite symbol bound; (7.20) permits derivative
count 2(max(|m-t|,|t|)+n+2), rounded upward. Theorem 7.13(1),(3)
gives finite amplitude reduction/composition with order drop J after
J terms. The finite geometric series in Theorem 7.18 is used below.
The source is https://web.math.ku.dk/~grubb/dist7n.pdf, personally
read with proofs on printed pp.169–171,178–181,184–187. We adjust its
printed D convention; its infinite asymptotic sum is not used here.

For clarity derive a quantitative finite composition bound. When b
has x support in a fixed compact set, the exact product symbol is

  (a#b)(x,xi)=(2pi)^-2 integral exp(ix·eta)
                              a(x,xi+eta)b_hat(eta,xi)deta.  (78)

Fourier integration of (1-Delta_x)^L bounds the xi derivatives of
b_hat by C[b]_(n,2L+r)<eta>^(-2L)<xi>^(n-|beta|). Taylor-expand
a in xi to degree J-1, with the integral remainder; for J=0 use a
itself. Peetre's inequality gives, for 0<=t<=1,

  <xi+t eta>^h <= 2^(|h|/2)<xi>^h<eta>^|h|.

After up to r x,xi derivatives, the eta power is at most
J+2r+|m-J|. Hence choose

  L=J+2r+ceil(|m-J|)+4,
  d(m,r,J)=max(r+J,r+2L).                                  (79)

The remainder's order-(m+n-J) seminorm r is bounded by a finite
constant times [a]_(m,d)[b]_(n,d). The constant includes the support
volume and the convergent integral of
<eta>^(-2L+J+2r+|m-J|). The polynomial terms use fewer derivatives.
This covers low xi and exact composition at J=0. Localizations are
finite products; operators with separated supports have the kernel
bounds obtained by integrating their symbols in xi by parts.

Pay moving chart conversion too. For a transition F on a small
diagonal neighborhood set

  F^-1(w)-F^-1(v)=M(w,v)(w-v),
  M(w,v)=integral_0^1 DF^-1(v+t(w-v))dt.

The G_j bounds and inverse-Jacobian lower bound give a common
neighborhood where M is invertible. Changing xi to M^(-T)theta
in the kernel gives the EXACT double amplitude

  a(F^-1(w),M^(-T)theta)|det DF^-1(v)|/|det M(w,v)|.          (80)

At v=w the determinants cancel and the principal symbol has its
cotangent transform. Taylor-expand in v at w and integrate by parts
in theta, as in the proof of Grubb 7.13(1). After J terms the
remaining double amplitude has order m-J. To request order-m
symbol seminorm r, set q=2r+2ceil(|m|)+16 and
J=ceil(|m|)+q+4. The remainder kernel then has a common C^q bound:
its differentiated integral is bounded by the integral of
<theta>^(m-J+q), whose exponent is below -2. Its localized Fourier
symbol has the requested finite order-m seminorm r, by integrating
in v more than r+|m|+2 times, including the powers (w-v)^beta.
The chosen q pays these integrations and r output derivatives.
The first J Taylor terms are explicit derivatives of (80) at v=w;
each has its indicated symbol degree and finite bounds. A sufficient
finite derivative request on a,F,F^-1 and cutoffs is 2J+2q+4,
including all derivatives of the inverse matrix M. Off the diagonal
the same q-kernel bound follows by integrating more than m+2+q
times in theta and retaining its positive gap. This argument uses
only finite Taylor sums and an absolutely bounded kernel tail.

Thus there is a FINITE dependence algorithm: at each composition
node of left order m, output request r and truncation J, request
the input seminorm d(m,r,J); at each coordinate conversion request
the derivatives in (80). Stop at layer kernels, principal inverse
symbols and fixed cutoffs. This determines finitely many G_j before
any f or frequency. It does not ask for a desired family-symbol bound.

### 8.3. Uniform expansions of the actual complete layers

Let Phi_±(z)=exp(±ik|z|)/(4pi|z|). On Gamma_f define the full
single layer S_± and integrable boundary double layer C_± using
Phi_± and partial_nu_y Phi_±, with physical area. Taylor, The
Dirichlet-to-Neumann Map and Fractal Variants, paper_id Taylor-dton,
§2.2 (2.2.1)–(2.2.9), printed pp.12–13, supplies the smooth Laplace
layer mechanism, personally read at
https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf.
Its positive interior DtN is not substituted for our outgoing map.
The following calculation fixes the free-kernel sign and normal.

In an actual chart X, with g=DX^T DX, mu=sqrt(det g), w=x-y,
the leading single-layer kernel and symbol are

  mu(x)/(4pi sqrt(w^T g(x)w)),
  sigma_(-1)(S_±)=1/(2|xi|_g).                              (81)

The Fourier transform is obtained from the Gaussian representation
of 1/|w|; the change g^(1/2) cancels mu. For a complete finite
expansion put w=r theta and write the chord as
r integral_0^1 DX(x-tr theta)theta dt. Its length divided by r is
uniformly positive. Expand this positive square root, the density,
normal and exp(±ik r times that length) in r to any fixed finite
order, with integral remainders. Every differentiated remainder is
bounded by a finite G_j and the positive metric bound. For C_±,
nu(X(y))·(X(x)-X(y)) is O(r²), while the differentiated free kernel
has leading degree -3; hence this layer also starts at degree -1.

A remainder R_M obeying
|partial_x^alpha partial_w^gamma R_M|<=C r^(M-|gamma|)
is split into r comparable to 2^-l. Rescaling w=2^-l z and
integrating by parts L times on a fixed z annulus gives

  |partial_x^alpha partial_xi^beta Rhat_(M,l)|
   <= C 2^(-l(M+2+|beta|))(1+2^-l|xi|)^(-L).                (82)

For L>M+2+|beta| sum before and after 2^-l|xi|=1 to get
<xi>^(-M-2-|beta|). The homogeneous terms have their corresponding
Fourier orders; the leading term is (81). Subtracting it leaves
order -2. All separated pieces use positive chord distances.
Choose M,L large enough for each requested finite r from (79).
This proves common order-minus-one layer seminorms and the common
order-minus-two remainder after (81), from input G_j alone.

### 8.4. Forty corrections, retaining the exact global remainder

Patch the cut-off principal inverses 2|xi|_g on the complete reference
atlas: sum chi_j=1, psi_j=1 near supp chi_j. Keep all separated terms.
This yields E_0 of order one. By (78)–(82), exactly

  R=I-E_0 S_+ is of order -1,
  E_40=sum_(j=0)^39 R^j E_0,
  E_40 S_+=I-R^40.                                        (83)

There is no small-norm assumption on R. The last formula is finite
operator algebra. Request order-one seminorm 40 of E_40, order-minus-
forty seminorm 28 of R^40, the finite J=1 principal remainders and
the chart conversions (80). Trace these finitely many products back
with (79); this constructs finite bounds in finitely many input G_j.
The resulting list can be large but neither its length nor indices
depend on f, N or a target. The independent Gevrey ball bounds it.
For the symbol of P=E_40(-I/2+C_+), include order-one seminorm 40
and the J=1 order-zero remainder in this same backward request
list. All changes of coordinates inside the reference atlas are
fixed; the additional q-chart change is paid by (80).

The kernel r_40 of R^40 has a common total C28 bound: differentiate
its Fourier kernel and integrate <xi>^(-40+28) in dimension two.
Separated pieces obey the same bound. The complete physical identities
from native91c §6b, at each individual body, are

  S_± Lambda_±=-I/2+C_±,
  Lambda_±^t=Lambda_±, bilinear transpose with physical dS_f. (84)

They follow from the +1/2 fluid-side double-layer jump and the vanishing
outgoing/outgoing or incoming/incoming Wronskian at infinity. No
single-layer inverse or interior nonresonance is required. Thus

  Lambda_+=P+R^40 Lambda_+,
  P=E_40(-I/2+C_+).                                       (85)

The last term's EXACT physical-area kernel is

  k_rem(x,y)=Lambda_(+,y)[r_40(x,·)](y).                    (86)

For a x derivatives and b y derivatives, a+b<=12, (76) requires at
most a+b+3<=15 derivatives of r_40, plus T_b. The C28 allowance
therefore gives a common C12 bound. These are complete boundary
traces: distant rough geometry, resonant amplification and radiation
are all retained through the actual Lambda and K_*. Smoothness for
each individual f justifies differentiation; (76) gives uniform bounds.

P has principal symbol -|xi|_g and a uniformly bounded finite order-
zero remainder. A compact C12 kernel has the needed symbol bounds by
integrating (1-Delta_y)^4, including (x-y)^beta for |beta|<=3; one x
derivative uses at most one further kernel derivative. Hence the
EXACT localized symbol of L_f=(Lambda_++Lambda_-)/2, in the actual
q chart, has the following COMMON finite bounds:

  ell_f=-vartheta(xi)|xi|_(g_f)+ell_(f,0),
  order-one derivatives |alpha|<=1,|beta|<=3,
  order-zero ell_(f,0) derivatives |alpha|<=1,|beta|<=2.      (87)

Vartheta is a fixed low-frequency cutoff. Formula (87) was constructed
from finite input derivatives, the full inverse and support gaps.
It is not a supremum postulated for an unspecified symbol family.
Repeat (83)–(86) for S_- and Lambda_-; conjugation of the full
physical problem gives the same inverse and finite constants. This
justifies taking the real operator L_f in (87).

### 8.5. Entire radiative part and all separated kernels

Delta S=S_+-S_- and Delta C=C_+-C_- have kernels formed from
sin(k|x-y|)/|x-y| and its normal derivative. Their power series are
smooth in |x-y|², including at the diagonal. Thus all requested
finite derivatives are bounded by G_j,k and the fixed diameter.
Subtract (84) and apply (83):

  Lambda_+-Lambda_-=E_40[Delta C-Delta S Lambda_-]
                                  +R^40(Lambda_+-Lambda_-). (88)

The Delta S Lambda_- kernel is Lambda_- applied in the second
variable by (84). Bound its finite derivatives using (76). Apply
E_40 in the first variable by the finite H15->H14 symbol bound and
H14->C12 on the surface; symbol seminorm 40 suffices by Grubb 7.5.
For mixed x,y derivatives request the corresponding extra derivatives
of the explicit smooth Delta S/Delta C kernels. Only finitely many
are needed and are provided by 8.1. The last two terms in (88) are
bounded by (86). Therefore

  K_f=(Lambda_+-Lambda_-)/(2i)

has a common total C12 kernel bound. This is the exact radiative
operator. For each f it is smooth to every order by repeating the
finite construction with larger J; only the stated finite bound is
needed here. L_f,K_f are real and bilinearly symmetric, and
Lambda_f=L_f+iK_f. Lambda_f itself is not declared real or Hermitian.

Separated kernels of L_f through input order two are also uniformly
bounded: integrate the order-one P symbol in xi by parts away from
the diagonal, with the fixed positive gap; (86) already has C12.
The area factors and total area are part of G_j. Finally P.6–P.7
give the C8 test families omega P_f/conj(q_f), omega K_f^FF/conj(q_f)
on the ENTIRE prescribed observer compacts, with division only on
the protected annulus. This completes every item in the native91c
finite seminorm list, including the moving real q-chart conversion.
