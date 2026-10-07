# Multiplication by a nonzero entire function of order less than one

New root author candidate, not fresh-verified and not submitted in M97R.
This is an elementary estimate for a mixed product, not a lower bound for
the complete signed mismatch and not an obstacle uniqueness theorem.

## Complete statement

For an entire function F set M_F(R)=max_{|z|=R}|F(z)| and
tau(F)=limsup_{R->infinity} log(max(1,M_F(R)))/R.
Let G be a nonzero entire function for which, for some 0<p<1 and C>0,

    log(max(1,M_G(R))) <= C(1+R^p)  for every R>=0.       (1)

There are constants C1 and R1, depending only on G,p,C, such that for each
R>=R1 one can choose r in [R,R+1] with

    min_{|z|=r}|G(z)| >= exp(-C1 R^p log R).             (2)

Consequently, for every entire F of finite exponential type,

    tau(FG)=tau(F).                                    (3)

In particular a nonzero entire factor of order strictly less than one
does not reduce or increase the radial exponential type of a product.
The conclusion includes polynomials and nonzero constant factors. There is
no assertion about the type of a sum or difference of several products.

## Proof of the minimum-modulus estimate

Remove the zero at the origin: write G(z)=z^m G0(z), with G0(0)!=0 and
m>=0. On circles of radius at least one, the growth bound (1) also bounds
G0, after increasing constants to cover a fixed compact disk. All zeros
below refer to G0, and are counted with multiplicity.

First, the number N(5R) of its zeros in |z|<=5R satisfies

    N(5R) log 2 <= log M_G0(10R) - log |G0(0)|
               <= C2 R^p                              (R large). (4)

Here is a direct proof, so no factorization theorem is needed. Form the
finite Blaschke product in the disk of radius 10R with precisely those
zeros. Its factors may be taken as

    b_a(z) = 10R (z-a) / ((10R)^2 - conjugate(a) z).

They have modulus one on the boundary and modulus |a|/(10R)<=1/2
at zero. The quotient of G0 by this finite product is holomorphic on the
closed disk: all apparent poles at the selected zeros are removable and
the denominators of the factors do not vanish there. The maximum-modulus
principle applied to the quotient at zero gives (4).

Choose R0 in [4R,5R] whose circle contains no zero. This is possible since
there are only finitely many zeros in the compact disk. Let B be the finite
Blaschke product for ALL zeros in |z|<R0, now with factors

    b_a(z)=R0(z-a)/(R0^2-conjugate(a)z).

Set H=G0/B after removing the apparent singularities. H is holomorphic and
nonvanishing on a neighborhood of the closed R0 disk, and |H|=|G0| on its
boundary. Let

    L=log(max(1,M_G0(5R)))+1,
    u(z)=L-log|H(z)|.

The maximum-modulus principle shows u>=1 in this disk. The function u is
harmonic, and

    u(0)=L-log|G0(0)|+log|B(0)| <= L-log|G0(0)|.

The Poisson formula for a positive harmonic function gives, for |z|<=2R,

    u(z) <= (R0+|z|)/(R0-|z|) u(0) <= 3u(0).

Indeed this follows immediately by bounding the Poisson kernel relative
to its value at the center; here R0>=4R. Thus, uniformly in |z|<=2R,

    log|H(z)| >= -2L+3log|G0(0)| >= -C3 R^p.            (5)

Put delta=R^(-2). Exclude, from the interval [R,R+1], the open intervals
of radius delta about the moduli of all zeros of B. By (4) their total
length is at most 2 C2 R^(p-2)/log 2, which is less than one for large R.
Choose r outside their union. On |z|=r, every zero a of B then satisfies
|z-a|>=|r-|a||>=delta, and |z|<=2R. Hence

    |b_a(z)| >= delta/(R0+2R) >= delta/(7R).

There are at most C4 R^p factors. Therefore

    log|B(z)| >= -C4 R^p log(7R/delta)
               >= -C5 R^p log R.                      (6)

Equations (5),(6) give the stated estimate for G0. Multiplying by z^m
does not weaken the lower bound on a circle r>=1. This proves (2).

## Proof of exact product type

The growth assumption gives tau(G)=0. The elementary inequality
M_FG(R)<=M_F(R)M_G(R) therefore gives tau(FG)<=tau(F).

For the other direction, take r from (2) for each large R. Pointwise on
its circle, |F|<=exp(C1 R^p log R)|FG|. By the maximum-modulus principle,

    max(1,M_F(R))
       <= exp(C1 R^p log R) max(1,M_FG(r)).              (7)

Since r/R->1 and R^p log R=o(R), division by R and the limsup show
tau(F)<=tau(FG). This also covers F identically zero under the stated
max(1,M) convention. Equation (3) follows.

## Counterattacks and application boundary

The strict growth hypothesis matters: F(z)=exp(z), G(z)=exp(-z) both have
positive type, whereas FG=1 has type zero. Nonzero G is also essential.

One cannot replace (2) by a lower bound on every sufficiently large
circle: a nonzero entire function of order below one may have arbitrarily
large zeros. The selected radii in intervals of length one are the part of
the proof that avoids this error.

There is no analogous conclusion for subtraction. For example with
F1=F2=exp(z) and G1=G2=1, both products have type one but their difference
is zero. The theorem is therefore not a signed-sum lower bound.

For the ongoing source calculation, application to any particular mixed
term requires its first factor's actual exponential type and the second
factor's nonzero property and global bound (1). An input factorial-cubed
bound can supply order at most one third for an appropriate entire
transform, but it cannot by itself make that transform's product with a
positive-type field negligible. This theorem makes that limitation
quantitative; it does not decide cancellations among the full source's
four products or between its two radial images. No unproved property of
the actual M02 coefficients is a premise of this abstract theorem.

Only elementary holomorphic zero removal, the maximum-modulus principle
and the Poisson formula were used. The root inspected the public DLMF
1.10 page while considering a factorization approach; no factorization
result from that page is invoked. The proof above replaces that approach
with a finite-product argument. No numerical computation or Lean build
is claimed. Original fixed-k,d coefficient-one obstacle target UNRESOLVED.
