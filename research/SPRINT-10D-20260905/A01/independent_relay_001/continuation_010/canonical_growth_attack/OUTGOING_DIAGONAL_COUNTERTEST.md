# A finite highest-channel singularity can come entirely from the outgoing part

This is an exact countertest of a proposed inference, not an example
of the canonical two-boundary field and not an obstacle counterexample.
It shows why a singularity of the total scaled channel must first be
separated from its outgoing contribution.

## 1. Actual analytic outgoing family

Let v=(1,i,0), so v dot v=0 in the complex bilinear product, and put
x_+=x_1+i x_2. On real r=|x|>r_0>0, for complex |epsilon|<r_0/4 define

    R_epsilon(x)=sqrt(r^2-2 epsilon x_+),
    F_epsilon(x)=exp(i R_epsilon(x))/R_epsilon(x),
    S_epsilon(x)=(v dot grad_x)F_epsilon(x).

Choose the branch R_0=r. Since |x_+|<=r on real space,
|2 epsilon x_+/r^2|<1/2 throughout this exterior, so the branch is
holomorphic and nonzero on one common parameter disk. It is the
complex translated fundamental solution with center epsilon v.
Direct differentiation gives (Delta+1)F_epsilon=0 there and therefore
the same equation for S_epsilon. All fields and their fixed spatial
derivatives are holomorphic in epsilon on each compact exterior set.

At infinity,

    R_epsilon=r-epsilon(theta_x+i theta_y)+O(r^(-1)),

with uniformly differentiable remainders on compact parameter disks.
The explicit formula below then shows the outgoing Sommerfeld condition
and a smooth far field. Thus this is an actual common-domain outgoing
family, not merely a formal sum of radial multipoles. Its incident
field can be identically zero for every parameter.

As v dot v=0,

    v dot grad R_epsilon=x_+/R_epsilon,
    S_epsilon=x_+ exp(i R_epsilon)(i R_epsilon-1)/R_epsilon^3.    (1.1)

In particular S_epsilon is O(1/r) at infinity and
(partial_r-i)S_epsilon=O(1/r^2) uniformly in direction.

## 2. Exact jets and their factorial normalization

For any radial function g(r), the null identity v dot v=0 gives

    (v dot grad)^l g(r)=x_+^l [(1/r)d/dr]^l g(r).

This follows inductively: differentiating x_+ introduces v dot v=0,
and differentiating the radial factor introduces x_+/r. With
g(r)=exp(ir)/r=i h_0(r), the spherical Hankel derivative formula is

    [(1/r)d/dr]^l h_0(r)=(-1)^l h_l(r)/r^l.

It follows either inductively from h_l'=h_(l-1)-(l+1)h_l/r and the
three-term recurrence, or directly from the finite Hankel polynomial.
Taylor expansion of the translated field therefore gives

    S_epsilon=sum_(n>=0) epsilon^n S_n,
    S_n(r,theta)= -i Psi^(n+1) h_(n+1)(r)/n!,
    Psi=theta_x+i theta_y.                                   (2.1)

All jets have exactly the highest azimuthal order m=n+1. In a normalized
complex harmonic basis write Y_ll=c_l Psi^l, where

    |c_l|=sqrt((2l+1)/(4 pi (2l)!)) (2l-1)!!.

The phase sign depends on the Condon--Shortley convention and is
irrelevant to the exact magnitude argument. The unique outgoing
coefficient at l=m=n+1 is d_n=-i/[n! c_(n+1)]. Its j/y standing
decomposition has alpha_n=d_n, beta_n=i d_n, and hence incident
coefficient alpha_n-d_n=0 EXACTLY.

Let E_l=(2l+1)!!. The central-binomial estimate, or the elementary
factorial bounds, shows c_l and 1/c_l grow at most polynomially. Thus

    |alpha_n/E_(n+1)| <= C(n+1)^p/[n! E_(n+1)],
    limsup_n |alpha_n/E_(n+1)|^(1/n)=0.                         (2.2)

For an elementary sufficient bound, E_(n+1)>=(n+2)! and
|c_l|^2=(2l+1)binom(2l,l)/(4 pi 4^l), which lies between a positive
constant and C(l+1). Then (2.2) follows immediately. In particular
for every T>0, the corresponding highest-channel C_n(T) has zero
nth-root limsup. There is no incident-radius obstruction at all.

## 3. Yet its exact scaled channel has a finite genuine singularity

Fix u=theta_z in (-1,1), s=sqrt(1-u^2)>0, and set

    theta_x+i theta_y=s z,
    theta_x-i theta_y=s/z,
    z=w/epsilon.

These formulas parametrize a complex latitude of the bilinear sphere.
Equation (1.1) gives the exact expression, independent of epsilon,

    z^(-1)S_epsilon(r,theta(u,z))
      = r s exp(i sqrt(r^2-2 r s w))
             [i sqrt(r^2-2 r s w)-1]/(r^2-2 r s w)^(3/2).       (3.1)

At w_*=r/(2s), the denominator vanishes. As its square-root argument
tends to zero, the numerator tends to -r s, which is nonzero.
Thus (3.1) has a genuine singularity; no estimate or finite truncation
is being used to infer it. Its Taylor series in w has finite radius
|w_*|. This agrees with the complete sum of (2.1), since the n-th
coefficient after dividing by z is

    -i s^(n+1) h_(n+1)(r)/n!.

The factorially large irregular radial factor cancels the factorial
normalization in precisely the way that creates the finite radius.
The regular standing diagonal instead obeys (2.2) and is entire in w;
its outgoing regular completion cancels it exactly in the incident.

Therefore the following implication is false:

    actual total highest-channel diagonal has a finite complex
    singularity => no common globally entire incident radius.

Even an actual analytic outgoing family with the exact azimuthal slope
m=n+1 can exhibit that singularity. The corrected sufficient test must
show the singularity lies within a certified analytic disk of the
outgoing diagonal, or work directly with the irregular-test regular
coefficients and prove their noncancellation.

This family does not have the canonical base j_1 Psi, the canonical
first field, or two zero boundary components. It is not used to infer
anything negative about the particular canonical coefficients. Its
sole role is to refute the stated intermediate implication exactly.
