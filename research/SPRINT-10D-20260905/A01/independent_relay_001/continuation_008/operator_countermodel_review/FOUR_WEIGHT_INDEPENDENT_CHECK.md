# Independent check of the four-weight operator construction

This is a full independent derivation of the formula specification sent
by the root on 2026-09-08 UTC. A separate source-comparison record will
bind the completed author manuscript. No physical realization is
asserted: the spaces, kernels and matching columns below are abstract
operators on the sphere.

## 1. Definitions and the elementary finite-rank transformation

On L^2(S^2) use ordinary area measure. Set d=(0,0,1), write x,y,t for
the three coordinate functions, c=1/(4pi), and fix theta=pi/6. Put
C=cos(theta), S=sin(theta), z=exp(i theta)-1. Define

    P_0 g=c integral g, H=I+z P_0,
    ell(g)=(C-1) integral g+iS integral t g,
    P=I+c ell.

The formulas extend to all distributions on the compact sphere by
evaluation on the indicated smooth functions. Since ell(c)=C-1,

    P c=Cc, P^(-1)=I-c ell/C.

In the orthonormal basis e_0=1/sqrt(4pi), e_1=sqrt(3/(4pi))t, the
nontrivial block of P and its inverse are

    P=[[C,iS/sqrt(3)],[0,1]],
    P^(-1)=[[1/C,-i tan(theta)/sqrt(3)],[0,1]].

It is the identity on the orthogonal complement. Hence
||P^(-1)||<=sec(theta)+tan(theta)/sqrt(3)<2. Its inverse and the
inverse of its adjoint are also identity plus finite-rank operators
with analytic kernels, and are bijections on distributions as well
as on L^2. H is unitary and H^(-1)=H^dagger.

For Jg(omega)=conj(g(-omega)), one has

    P J=J P, J H J=H^dagger,
    P delta_d=H delta_d=delta_d+z c,
    P delta_(-d)=H^dagger delta_(-d)=delta_(-d)+conj(z)c.

The first commutation follows by conjugating the mass moment and
negating the t moment. It is valid on distributions. The same
commutation holds for P^dagger and both inverses.

## 2. Positive smoothing operator and its distribution kernel

Let A=exp(Delta_(S^2)). In orthonormal spherical harmonics its positive
eigenvalues are exp(-l(l+1)); its L^2 norm is one. The kernel is

    sum_(l>=0) (2l+1)/(4pi) exp(-l(l+1)) P_l(omega dot eta).

The finite Legendre formula bounds each polynomial on any fixed
complex compact set by a geometric factor in l. The Gaussian spectral
factor therefore proves locally uniform convergence of all derivatives
and a joint holomorphic extension in the two angular variables. In
particular A has a real analytic, real and antipodally invariant
kernel, commutes with J, and maps every distribution to an analytic
function. It is injective on distributions because no spectral
multiplier is zero.

Fix k>0, put s=q-k, epsilon=1/100 and u=1-t^2. Define

    w_1=x, w_2=y, w_3=u+s, w_4=s,
    K_0(q)=epsilon/(1+s^2) sum_(j=1)^4 M_(w_j) A M_(w_j),
    K(q)=P^(-dagger)K_0(q)P^(-1).

For real q the w_j are real. K_0 and K are positive selfadjoint compact
operators. For a distribution g, the positive quadratic expression is

    epsilon/(1+s^2) sum_j sum_(l,m)
             exp(-l(l+1)) |(w_j g)_(l,m)|^2.         (1)

Distributional harmonic coefficients have polynomial growth, so this
series is absolutely convergent. The smooth-distribution pairing of
K_0g with g equals (1), as follows by spectral truncation or the
absolutely convergent kernel expansion. If K_0g=0, (1) is zero and
every coefficient of every w_jg is zero. Conversely, w_jg=0 for all
j gives K_0g=0. This establishes the positivity argument on the full
distribution space, rather than only on L^2.

When s!=0, the fourth weight forces g=0. When s=0, the first two
force xg=yg=0. They localize g to the two poles. Near either pole x,y
are smooth local coordinates; a distribution supported at that point
is a finite sum of coordinate derivatives of delta. Multiplication
by both coordinates kills only its zeroth-order term. Equivalently,
the two equations eliminate every positive derivative order. Thus

    ker_(distributions) K_0(k)=span_C{delta_d,delta_(-d)},
    ker_(distributions) K_0(q)={0}, q!=k.            (2)

The remaining weights vanish at the poles and impose no further
restriction there. Congruence by P gives
ker K(q)=P ker K_0(q). Every nonzero element of the latter space has
an atomic singularity, even after the smooth rank-one additions. Hence
K has trivial L^2 kernel also at q=k.

For all real s,

    sum_j ||w_j||_infinity^2
       <=2+(1+|s|)^2+s^2 <=4(1+s^2).

Consequently ||K_0(q)||<=4epsilon and
||K(q)||<16epsilon=0.16<1, uniformly for every real q. The bound does
not require treating multiplication as commuting with A.

## 3. Analyticity, the exponential and reciprocity

Set

    S_1=H^2, S_2(q)=H exp(iK(q))H.

Both are unitary on L^2 for real q. K(q) has an analytic smoothing
kernel, analytic in q near every real point. Its only possible
nonreal poles from the displayed definition occur at q=k+i,k-i;
no entire-frequency or physical upper-half-plane analyticity claim
is warranted. For q>0 the normalized operators

    F_j(q)=(2pi)/(iq)(S_j(q)-I)

are real analytic in q and have jointly analytic angular kernels.

Here are details for the exponential kernel. The first term K is
already analytic smoothing. For n>=2 write K^n=K K^(n-2) K. On fixed
complex compact sets of its two angular variables, the L^2 norms of
the two end kernels are uniformly bounded; the middle factor has norm
at most ||K||^(n-2). The factorial in the exponential makes the sum
locally uniformly convergent. The same argument holds in a complex
neighborhood of any fixed real q. Thus exp(iK)-I, S_j-I and the
normalized far-field kernels have the asserted analyticity. It also
justifies their action on distributions and parameter differentiation
in any fixed smooth output norm.

For the four weights their antipodal parities are odd, odd, even,
even. Since A commutes with J, J K_0 J=K_0. Congruence by P preserves
this relation, so J K J=K. Anti-linearity then gives

    J S_j J=S_j^dagger.

In kernel notation this is the ordinary reciprocal symmetry
F_j(omega,e;q)=F_j(-e,-omega;q). The same conclusion follows for the
identity-plus-smoothing kernels before normalization. No conjugation
or sign is lost by the imaginary scalar 2pi/(iq).

On real frequencies define the bounded spectral function

    Phi(lambda)=(exp(i lambda)-1)/lambda, Phi(0)=i.

It has no zeros on [0,0.16], so Phi(K) is bounded and invertible on
L^2. For every distribution g, the series gives exactly

    (exp(iK)-I)g=Phi(K)(K g).                       (3)

Here Kg is smooth and therefore in L^2. Injectivity of Phi(K) on L^2
proves ker(exp(iK)-I)=ker K on distributions. No inverse of the compact
operator K, and no spectral theorem on the distribution space, is used.

## 4. Exact matching set and common column

Write Delta S=S_2-S_1. Formula (3) gives

    Delta S(q)delta_e=0 iff K(q)H delta_e=0.

For q!=k, (2) makes this impossible. For q=k it is equivalent to
H delta_e belonging to P span{delta_d,delta_(-d)}. Comparison of the
atomic singular parts forces e to be one of the two poles, and fixes
its atomic coefficient to one with the other coefficient zero.
The positive pole matches by Section 1. At the negative pole,

    H delta_(-d)-P delta_(-d)=2i sin(theta)c !=0.

Therefore the complete matching-event set is exactly {(k,d)}.
No unseen linear combination of the two poles supplies another Dirac
direction: their atomic parts have disjoint support.

At (k,d) the common normalized column is the nonzero constant function

    (2pi)/(ik)(H^2-I)delta_d
        =(exp(2i theta)-1)/(2ik).

The full distribution null space of Delta S at k has dimension two,
namely H^(-1)P span{delta_d,delta_(-d)}, but its intersection with L^2
is zero. It contains only one unit Dirac direction. These distinct
assertions about distributions, L^2 inputs and individual incident
directions must not be conflated.

## 5. Frequency, direction and joint first derivatives

For a tangent vector v=(v_x,v_y,0), let
delta'_v(phi)=d/dh phi(e(h))|0 for e(0)=d,e'(0)=v. Then

    x delta'_v=v_x delta_d, y delta'_v=v_y delta_d,
    u delta'_v=0,
    H delta'_v=P^(-1)delta'_v=delta'_v.

The last identities use the zero mass derivative and the fact that
the tangential derivative of t at d is zero. Direct differentiation
of the four-weight operator gives

    K_0'(k)delta_d=epsilon u A delta_d,
    K_0(k)delta'_v=epsilon(v_x x+v_y y)A delta_d.     (4)

Let g=H delta_d=P delta_d. Since K(k)g=0, differentiating the
exponential series leaves only the summand with no K to the right of
K'; all other summands kill g. Hence

    d/dq exp(iK(q))g|k=Phi(K(k))K'(k)g.             (5)

The same series argument is valid for this fixed distribution because
K' g is smooth and all the remaining factors act boundedly on L^2.

Combining (3)–(5), the joint derivative of the normalized difference
in frequency speed alpha and tangent vector v is

    (2pi epsilon)/(ik)
       H Phi(K(k)) P^(-dagger)
          [alpha u+v_x x+v_y y] A delta_d.          (6)

The derivative of the scalar 1/q multiplies a zero column and therefore
does not contribute. Reversing the difference convention changes only
the sign of (6).

The analytic function A delta_d is nonzero: its constant harmonic
coefficient is nonzero. It is nonzero on an open patch. If the product
in (6) vanished, the real analytic polynomial restricted to the sphere
would vanish on that patch and hence on the whole sphere. The three
functions 1-t^2, x and y are linearly independent; evaluating at
(1,0,0),(-1,0,0),(0,1,0) proves alpha=v_x=v_y=0. All exterior factors
in (6) are injective on their smooth arguments. Thus the joint real
derivative has rank three; in particular each nonzero frequency or
tangent direction has nonzero first derivative.

Use the local direction coordinates e=(v_x,v_y,sqrt(1-v_x^2-v_y^2)).
The analytic kernel, not an analyticity claim about e->delta_e in the
distribution topology, gives a C(S^2)-valued Taylor expansion of the
matching-column difference. In fact delta_e is only known to vary
smoothly when tested against arbitrary smooth functions. The angular
analytic kernel supplies the stronger dependence needed here.

The derivative (6) is an injective map from a three-dimensional real
space into C(S^2). Its norm has a strictly positive minimum on the
unit sphere of that finite-dimensional space. A quadratic Taylor
remainder therefore gives a positive linear lower bound for the norm
of the column difference in a neighborhood of (k,d). Local coordinate
norms are equivalent to the product distance in (q,e). The radius of
that neighborhood can be chosen with q>0. No uniformity over arbitrary
operator families is asserted.

## 6. Limits of the model

The initial three-weight design is preserved in the separate record.
It had individually nonzero frequency and tangent derivatives but a
nonzero joint first-order null direction. The present four-weight
version removes precisely that limitation while retaining the full
distribution and reciprocity calculation.

This proves consistency of the specified analytic, reciprocal,
unitary, isolated-matching and derivative properties at the operator
level. It does not supply an obstacle, a Helmholtz exterior boundary
value problem, a physical normal trace, a bounded geometric region,
the zero-frequency scattering law, or a physical upper-half-plane
resolvent. It is not a counterexample to the original coefficient-one
plane-wave uniqueness problem. Any sufficiency argument must still
use an additional actually physical boundary/PDE property.
