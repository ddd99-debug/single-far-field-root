# Translation kernels and analytic differential germs

Status: AUTHOR_CANDIDATE_NOT_FRESH_VERIFIED. This is a complete abstract
operator candidate and independent attack, not an identification of the
actual acoustic Q/source operator with a translation kernel.

For a fixed 0<p<1, let E_p be the vector space of entire functions F for
which |F(z)|<=A exp(B|z|^p) for some fixed A,B>0. This includes zero,
polynomials and all the functions satisfying the root's stated fixed-p
bound log M_F(R)<=C(1+R^p).

1. If a complex Borel measure mu on C has
M_a(mu)=integral exp(a|h|)d|mu|(h)<infinity for some a>0, then

    T_mu F(z)=integral F(z+h)dmu(h)

exists absolutely, defines an entire function in E_p, and has analytic
symbol psi_mu(w)=integral exp(wh)dmu(h) for |w|<a.
On E_p, T_mu=psi_mu(D), with the series interpreted as in item 2.
For two such measures, T_mu T_nu=T_(mu*nu), with all relevant integrals
and expansions absolutely convergent on compact sets.

2. Every analytic germ psi(w)=sum_(j>=0)a_j w^j at zero acts on E_p by

    psi(D)F=sum_(j>=0)a_j F^(j).

The series converges absolutely and uniformly on every compact set;
its sum lies in E_p. For any two germs, the complete differentiated
double series is absolutely locally uniformly convergent and

    psi(D)phi(D)F=(psi phi)(D)F.

If psi(0) is nonzero, its reciprocal analytic germ yields a two-sided
inverse. If psi is nonzero and its zero at zero has finite order ell,
the kernel of psi(D) on E_p is exactly the polynomials of degree less
than ell. For ell=0 this means only the zero function. The identically
zero germ is a separate exception: its kernel is all of E_p.
Consequently, mu(C)!=0 implies T_mu F is nonzero whenever F is nonzero.
This nonannihilation assertion holds for every fixed 0<p<1.

3. Fix an analytic representative of psi on a disk of radius greater
than epsilon>0. Define mu_psi,epsilon as the pushforward to C of

    (1/(2pi)) psi(epsilon exp(i theta)) exp(-t) dtheta dt,
    0<=theta<2pi, t>=0,
    under h=t/(epsilon exp(i theta)).

This is a finite complex measure and has an exponential moment for
every 0<a<epsilon. Its total mass is psi(0), and on E_p

    psi(D)F(z)
     = integral_0^infinity exp(-t)
          [(1/(2pi i)) integral_|w|=epsilon
                         psi(w) F(z+t/w) dw/w] dt.

All integrals and the full Taylor/derivative interchange are justified
absolutely. Its analytic symbol agrees with psi on |w|<epsilon.
The resulting operator is independent of the chosen epsilon.

4. For the good-circle ratio assertion, restrict further to 0<p<1/2,
fix p<q<1-p, and let G in E_p be nonzero. Use the complete accompanying
good-radii lemma: for every sufficiently large R there are radii
r in [R,2R] such that on |z|=r,

    inf |G(z)| >= exp(-K R^p log R),
    sup_(|h|<=R^q) |G(z+h)/G(z)-1|
                      <=K R^(p+q-1)log R.

The full proof of that lemma is retained as an explicit author
dependency. On those same circles, uniformly in z,

    T_mu G(z)/G(z)
      =mu(C)+O(R^(p+q-1)log R)
          +O(exp(K'R^p log R-a R^q/2))
      =mu(C)+o(1).

The first O term includes the fixed total variation of mu. Constants
may depend on the fixed function, measure, p,q and exponential moment;
they do not depend on R or the selected good radius. No limiting
uniformity as p,q or the measure vary is asserted.

No assertion here supplies a representation of the actual acoustic
source, Q multiplier, its two-wall mixed products or its signed sum as
one of these operators. No signed lower bound, QTAIL/QTAIL4 result,
physical counterexample or original obstacle uniqueness follows.
