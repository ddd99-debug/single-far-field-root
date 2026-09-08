# Exact standing DtN symbol from a spherical recurrence

Independent supplementary proof, final_scope_audit, GPT-6 Astra/ultra.
This discharges the mu-symbol premise in the angular-closure proof
without differentiating a localized asymptotic remainder in radius.
It does not change any frozen source or supply an obstacle theorem.

Fix a real R>0 and wavenumber one. Let y_l be the spherical Neumann
function and define D_l=(2l-1)!! and

    U_l(R)=-R^(l+1)y_l(R)/D_l.

Use the complete actual Bessel-symbol result: the sequence U_l belongs
to the real localized Laplace class M with limiting constant one.
Here membership means that one real-entire density rho gives, for
every fixed L>0,

    z_l=c+integral_0^L rho(y)e^(-ly)dy+O_L(e^(-Ll)).

The supplied complete class proof establishes closure under fixed
shifts, products, and inverses when c is nonzero, with the full integer
remainder and a consistent density on every finite interval. The
following argument uses precisely these operations, not a formal
coefficient expansion. Since U_l tends to one, y_l(R) is nonzero for
all sufficiently large l.

For that tail define mu_l=y_l'(R)/y_l(R). The exact spherical recurrence
and the ratio of the two normalizations give

    y_l'(R)=y_(l-1)(R)-(l+1)y_l(R)/R,
    mu_l+(l+1)/R=y_(l-1)(R)/y_l(R)
       = [D_(l-1)/D_l] R U_(l-1)(R)/U_l(R)
       = R/(2l-1) U_(l-1)(R)/U_l(R).                    (1)

The minus signs in both normalized y functions cancel; there is no
extra minus sign or power of R. The recurrence also follows directly
from differentiating the usual spherical finite formula; equivalently
it is the y instance of the standard spherical derivative recurrence
[DLMF 10.51.2](https://dlmf.nist.gov/10.51.E2), whose containing HTML
page was opened and the displayed formula and n>=1 range checked in
this review. The tail here lies within that range.

The ratio U_(l-1)/U_l is in M and has constant one. The rational factor
R/(2l-1) has zero constant and exact density

    rho_R(y)=(R/2)exp(y/2),

because its full Laplace integral equals R/[2(l-1/2)] for l>1/2.
Restricting that integral to [0,L] leaves exactly an O_L(e^(-Ll))
remainder. Product closure therefore shows

    M_l:=mu_l+(l+1)/R is in M,
    its atom is zero, and its density at zero is R/2.    (2)

Indeed the density of the product is rho_R plus the convolution of
rho_R with the zero-constant part of the ratio; that convolution
vanishes at zero. No information about a radial derivative of the
original U density is needed.

For any fixed integer j, shifting M_l to M_(l+j) multiplies its
density by exp(-jy). Its value at zero remains R/2. Consequently for
fixed j,k the difference M_(l+j)-M_(l+k) has zero atom and density
value zero, together with the full local representation. In particular

    mu_l-mu_(l+2)=2/R + (M_l-M_(l+2)),

and the bracket has zero atom and first density zero. Multiplication
by 2/(2l+3) therefore gives zero atom and first density 2/R. This is
exactly the h=0 D-commutator value used in the angular proof. Statements
about larger shifts in its summed tails use the same shift formula,
whose complex-disk norm costs exp(|j|L), as recorded there.

All assertions concern the eventually nonzero tail. Fixed finite
exceptions are assigned the real conventions already specified in the
standing model. Such alterations do not affect M membership, and a
finite alteration of the diagonal mu changes the associated angular
functions by finite polynomials. No division is made at a finite
zero of y_l, and no extra nonresonance assumption has been introduced.

The complete dependency for M and U is ACTUAL_BESSEL_SYMBOLS_v3.md,
SHA256 9a448911dc743c859db28158b2dd1c2f57b93148ec1c3ec35baa762aa7e40968.
The recurrence and normalization yield all new assertions (1)-(2)
above; no native verdict, numerical truncation, or additional
formalization is used.
