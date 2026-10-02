# Endpoint attack: exact radiation difference and failed coefficient shortcut

This is an exploratory source-specific derivation. It does not prove either
ray nonzero for all sufficiently small positive t.

## Exact physical coefficient splitting

Write j=j_l(40), y=y_l(40), and m=j^2+y^2>0. The radial factor in the actual
field equals A_l(t)+i B_l(t), where

    A_l=(y^2 j_l(t)-jy y_l(t))/m,
    B_l=(jy j_l(t)-j^2 y_l(t))/m.                   (E1)

Both are real for t>0. Therefore, after the complete angular sum,

    I(t):=(F_+(t)-conjugate(F_-(t)))/(2i)
         =sum_(l>=0)(2l+1)i^l B_l(t).              (E2)

This is an identity between the TWO actual axis values, not a free choice
of real phases. It is particularly useful computationally because its
singular multipole coefficients contain j_l(40)^2.

Using Section2's normalized J_l(K),H_l(t), and writing J_l(t) for the same
normalized regular Bessel function at t, set

    T_l(t)=40*(1600*t)^l/[(2l+1)((2l-1)!!)^2],
    V_l(t)=(1600/t)*(2560000/t)^l/
                               [(2l+1)((2l-1)!!)^3].

Then the actual coefficient (2l+1)B_l(t) is exactly

 T_l(t) J_l(40)J_l(t) Im H_l(40)/|H_l(40)|^2
 -V_l(t) J_l(40)^2 Im H_l(t)/|H_l(40)|^2.          (E3)

The ratios are

    T_(l+1)/T_l=1600*t/[(2l+3)(2l+1)],
    V_(l+1)/V_l=2560000/[t(2l+3)(2l+1)^2].         (E4)

For t in[a,b], the two absolute tails after L satisfy geometric bounds
with first terms T_L(b)exp(40) and V_L(a)exp(b), respectively, and ratios
given by(E4) at b and a. This follows from |J_l(real)|<=1,
|H_l(40)|>=1, and |Im H_l(t)|<=exp(t). Thus E2 is a genuinely summed
identity with a stronger cubic-factorial singular tail, not a finite-mode
Ansatz. It does not yet bound the separate F_+ or F_- from below.

At t=1 the direct800-decimal sum gives approximately

    F_+=-1.41034297e70+1.96511282e70i,
    F_-= 4.57363900e54-6.89202191e54i.

Thus the radiation difference is much larger than F_- here. Equation(E3)
allows investigation of this actual cancellation with far fewer lost
digits. Merely replacing F_+ by2iI would still require a bound on F_-;
it is not justified by its smaller sampled size.

## A scale suggested by the exact coefficients, not a theorem

Ignoring lower-order normalized factors in the V-series suggests a
generalized hypergeometric saddle of cubic-factorial scale. Its formal
exponential scale is

    3*sqrt(3)*40^(4/3)/(4*t^(1/3)).                 (E5)

This is a diagnostic hypothesis only. The leading coefficient replacement
is not uniformly valid after oscillatory summation, the actual saddle
and all contributing sectors are not controlled, and the relation between
F_+ and2iI also needs a bound on F_-. No asymptotic lower bound is claimed.
The source-specific first missing line on this endpoint attempt is a
uniform summed lower bound from(E3), together with a strict bound on the
opposite-axis cancellation in(E2).

## Exact counterexample to the tempting coefficientwise shortcut

Let S(z)=sum z^l/(2l-1)!!=1+z integral_0^1 exp[z(1-u^2)/2]du.
Modify the coefficient at each l>=1 by the relative factor1+(-i/e)^l.
The relative errors are exponentially small and thus smaller than every
inverse power of l. The new entire function is

    S(z)+S(-iz/e)-1.

On z=iX, |S(iX)|<=1+X. But for X>=1,

    S(X/e)-1 >=sqrt(X)/e * exp[(X-1)/(2e)],

by restricting the positive integral to0<=u<=1/sqrt(X). Thus a beyond-all-
powers relative coefficient perturbation can dominate the summed function
on the imaginary ray. The displayed lower bound diverges exponentially
relative to1+X. This is a counterexample to a method, not to K40 nonvanishing.

## Evidence limit

Both actual axis functions have complex essential singularities at0 by
DERIVATIONS.md Section4. That is a summed analytic classification, not a
statement about their real-ray zeros. Existing compact certificates and
point diagnostics cannot close the endpoint. No complete asymptotic
theorem from a public abstract or a Regge-pole heuristic is imported.
