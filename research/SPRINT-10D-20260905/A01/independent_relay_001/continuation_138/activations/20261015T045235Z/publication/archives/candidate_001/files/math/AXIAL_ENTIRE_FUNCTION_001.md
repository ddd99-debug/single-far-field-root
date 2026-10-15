# An exact entire-function form of the positive-axis obstruction

Status: AUTHOR_RESEARCH. This is an exact all-mode reformulation and a targeted obstruction test; zero-freeness is not asserted.

## Definitions

Fix A=ka>0. Define the finite Bessel polynomial

    Q_l(z)=sum_(m=0)^l (l+m)!/[m!(l-m)!] (z/2)^m,
    a_l=(2l+1)j_l(A)/h_l(A),
    F_A(z)=1+i z sum_(l>=0) a_l Q_l(i z).              (1)

Then for the exact positive-axis sphere field,

    f_A(t)=V(t,1)=exp(it) F_A(1/t), t>0.              (2)

This follows from h_l(t)=(-i)^(l+1)exp(it)Q_l(i/t)/t and i^l(-i)^(l+1)=-i. The incident term is exactly exp(it), with coefficient one.

## Entire convergence, with every mode retained

For every fixed R>0, the positive-coefficient finite polynomial satisfies

    max_(|z|<=R)|Q_l(i z)|
      <=(2l-1)!! R^l exp(2/R).

To verify it, divide the term m=l-p by the term m=l. The quotient is

    [2^p/(R^p p!)] product_(j=0)^(p-1)(l-j)/(2l-j)
       <=(2/R)^p/p!.

C059 gives, after increasing a fixed constant to include low degrees,

    |a_l| <= C_A (2l+1) A^(2l+1)/[(2l+1)!!(2l-1)!!].

Thus (1) and all its finite z derivatives converge uniformly on every compact complex disk; the resulting majorant is a polynomial in l times (A^2 R)^l/(2l-1)!!. Consequently F_A is entire. No omitted tail or high-mode cutoff is used.

The exact outer boundary identity gives F_A(1/A)=0. It can also be checked directly: Q_l(i/A)=A i^(l+1) exp(-iA)h_l(A), and the full plane expansion at mu=1 sums to exp(iA).

The removable quotient

    G_A(z)=F_A(z)/(1-Az)

is therefore entire. Explicitly,

    G_A(z)=1-(i z/A) sum_l a_l
                 [Q_l(i z)-Q_l(i/A)]/[z-1/A].         (3)

The divided differences are polynomials and the same compact-disk bounds justify the series, including its removable value at z=1/A.

## Exact translation of endpoint jets

Let z0=1/t0>A^(-1), and suppose F_A has zero order m there. Using (2), the axial zero order is the same m. Expanding z=1/(t0+h)=z0-z0^2 h+z0^3 h^2+... gives

    f_A^(m+1)(t0)/f_A^(m)(t0)
       =(m+1)(i-m z0)-z0^2 F_A^(m+1)(z0)/F_A^(m)(z0).                (4)

Hence a smooth rotational zero wall at that axis point requires m odd and

    Im[F_A^(m+1)(z0)/F_A^(m)(z0)]=(m+1)/z0^2.          (5)

For m=1 this is Im(F_A''/F_A')=2/z0^2. Equation (5) retains the outgoing exp(it) contribution; deleting it would incorrectly replace the nonzero right side by zero.

## Targeted next arrow and countertest boundary

T_sph would follow from excluding real z0>1/A satisfying F_A(z0)=0 together with all the smooth-wall conditions, beginning with odd m and (5). It would also follow from the stronger but presently unproved real zero-freeness of G_A on that interval.

Entire convergence and exponential-type estimates alone cannot imply this. For example (1-Az)(1-Bz)exp(i Lz), with positive A,B,L and B<A, is entire, has the known first real zero 1/A and an additional one 1/B>1/A, while having a one-sided exponential indicator. This example does not have the exact coefficients (1) and is not a sphere-field counterexample; it rejects an attempted inference from growth class alone.

No all-A zero exclusion or complete wall contradiction has yet been proved for the exact F_A. Its coefficient correlation is the unresolved content, not its construction or convergence.
