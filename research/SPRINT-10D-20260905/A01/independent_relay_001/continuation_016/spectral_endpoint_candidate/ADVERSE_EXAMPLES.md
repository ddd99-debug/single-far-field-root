# Exact adverse checks and scope limits

1. The leading approximation is not an exact identity. Low modes give
P_t(w^2)=t^4w^2+(t^4-t^2)/5, so the true operator is not t^2f(tw).
The full correction is bounded by the complete Beta formula, not removed.

2. Even a fixed translation-convolution shortcut is false. Suppose
P_tf(w)/t^2=integral f(tw+h)dmu(h) for every polynomial and one fixed
complex measure with the relevant moments. Constants and linear inputs
force mu_0=1, mu_1=0; the quadratic input forces mu_2=(t^2-1)/5.
The cubic input would then have linear coefficient3t(t^2-1)/5.
But the exact spectral action is
P_t(w^3)/t^2=t^3w^3+(3/7)t(t^2-1)w, which disagrees for0<t<1.
Thus the complete Beta integral is not replaced by such a fixed additive
noise model. This is an exact polynomial contradiction, not fitted data.

3. A common good radius for every t in a fixed positive-length interval
is generally unavailable. Choose an integer d>=3 and
G(z)=product_(n>=1)(1-z/n^d). The reciprocal-zero series converges, so the
product defines a nonzero entire function. Its maximum modulus obeys

 log M_G(R)<=sum_(n>=1)log(1+R/n^d)
            <=integral_0^infinity log(1+R/x^d)dx=C_d R^(1/d).

The integral is finite: near zero the logarithmic singularity is integrable,
and at infinity its integrand is O(x^(-d)). The inequality follows because
the integrand is decreasing and positive. The zeros include every n^d.
For fixed0<t_0<t_1<1 and every sufficiently large r, take
n=ceil((t_0r)^(1/d)). Then n^d/(t_0r)->1, uniformly in this choice as r grows,
so n^d belongs to[t_0r,t_1r]. For t=n^d/r in[t_0,t_1], G(tr)=0.
Hence no r makes all these scaled circles zero-free. This attacks only
the common-zero-free-radius assertion, not some different absolute bound
at zeros. The proved shrinking-window version avoids this obstruction.

4. The full scalar remainder cannot be dropped. In T3 take c=0,k=0 and
epsilon_l=exp(-Tl). Then Q=exp(T)P_(alpha exp(-T)), exactly. On the present
nonzero F it has type gamma alpha exp(-T), not gamma alpha. The nonzero
constant/germ hypothesis is necessary for the latter endpoint conclusion.
This also proves that an exponentially small remainder need not vanish.

5. Good radii and zero-free local neighborhoods are necessary for the stated
relative proof. No ratio at a zero of G(tr) is assigned a value. Constants
are allowed to depend on G, its normalization and fixed t. The theorem
does not take t to0 or infinity or p to1/2 through uncontrolled constants.

6. No noncancellation between separate actual blocks follows. Even exact
nonzero scalar symbols1 and-1 acting on the same F annihilate in their
sum. The actual C_b-QC_a is not identified with the single QF in T3.
The prior simultaneous-carrier counterexample also does not rule out a
direct total-source or multi-amplitude endpoint representation.

7. The fixed Cauchy-radius bound controls every j simultaneously. Bounds
proved only for each fixed j would not justify the full derivative sum.
Likewise the near-endpoint estimate is paired with the complete far-tail
bound exp(-cR^q+K R^p log R); no truncated integral substitutes for it.

8. Opposite argument is bounded from the exact entire formula, using
exp(-gamma tur), and the full remainder's strict type gap. No assumed
positivity, Borel continuation or largest-term estimate enters the even
coefficient conclusion. Low l=1 is included by exact epsilon extension.
