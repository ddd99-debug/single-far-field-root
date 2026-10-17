# C / R005 / an exact conformal model and the actual-source test it fails

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH. This is an abstract test of the proposed implication that proper curve geometry, a compact physical oval and corner-only harmonic arrivals alone forbid logarithmic loss. It is not an obstacle field, does not solve Helmholtz, and is not a physical counterexample. The additional actual-source inequality is explicitly tested below and FAILS for this model.

## 1. Cylinder and exact functions

Fix L>0. Let S0={t=x+iy:0<y<L}/(t~t+2pi), and q0=exp(-2L). On its strip cover define

    A(t)=L+it+2L sum_(n>=1)
                  [exp(int)-q0^n exp(-int)]/(1-q0^n),
    B(t)=conjugate(A(conjugate(t)+iL)).                        (1)

The sums converge normally on strip compacts. A(t+2pi)=A(t)+2pi i and B(t+2pi)=B(t)-2pi i. Thus

    z=exp A,  w=exp B,  R=A+B                              (2)

are single-valued holomorphic functions on S0, with exp R=zw. The real involution is t -> conjugate(t)+iL and exchanges z with conjugate(w).

Writing u=Re A and v=Re B, Fourier expansion gives

    u(x,y)=L-y+2L sum_(n>=1)
               sinh(n(L-y))/sinh(nL) cos(nx),
    v(x,y)=u(x,L-y).                                      (3)

A useful directly positive version is the periodized strip Poisson kernel

    u(x,y)=pi sin(pi y/L) sum_(m in Z)
          1/[cosh(pi(x+2pi m)/L)-cos(pi y/L)].             (4)

To verify (4), integrate against exp(-inx) on one period; solving the one-dimensional harmonic Fourier ODE with bottom boundary mass 2pi L and zero top boundary gives exactly (3). Its mean is L-y. Thus u,v>0 and |z|,|w|>1. Their boundary values are zero away from the bottom point t=0 for u and the top point t=iL for v. These are unequal atomic harmonic losses.

## 2. A genuine compact physical Jordan oval and its periods

On the middle circle y=L/2, B=bar(A), so w=bar(z). Differentiate (4):

    u_y(x,L/2)=-(pi²/L) sum_(m in Z)
                    sech²(pi(x+2pi m)/L)<0.                 (5)

Cauchy--Riemann gives d_x Im A=-u_y>0. Its increase over a period is 2pi, so x -> z(x+iL/2) is a regular analytic polar Jordan curve, with one point in each direction and radius exp u>1. It encloses the closed unit disk. The characteristic windings are exactly (1,-1), while R has zero period. No finite-sheet bound has been imposed.

The map t -> (z,w) is proper into {|z|>1,|w|>1}. Indeed v tends uniformly to zero near the entire lower boundary, including t=0, and u does so near the upper boundary, including t=iL. Thus any sequence escaping compact subsets of the cylinder has at least one coordinate modulus tending to one; it cannot remain over a compact subset of that product.

For completeness this map identifies S0 with the normalization of its image. Its fibers are discrete, hence finite by properness. Locally a generic linear projection and the finitely many preimage neighborhoods give the finite analytic branches of the image. Its generic degree is one: from (4), u-v is strictly positive below y=L/2 and strictly negative above it (subtract the two denominators with opposite cosines). Therefore any preimage of a physical middle-circle point must also lie on the middle circle, where z is injective by (5). That preimage is regular, again by (5). A proper finite map has locally constant generic degree, so the degree is one and its domain is the normalization. This uses only local branch construction, not properness of either coordinate separately.

## 3. Corner-only arrivals and critical logarithmic tails

Use the disk universal cover of this finite annulus, based on its middle circle. Its angular exit law pushes to ordinary annular harmonic measure. The latter has a positive smooth density on each circular boundary component, as follows from the annular Poisson Fourier series. Each of the two exceptional boundary points has measure zero. At every other exit point, |z_b|=|w_b|=1 and R_b is finite and purely imaginary. Thus the model has corner-only arrivals and a strictly positive mean loss Re R(s0)>0.

The singularity is explicit. Expanding 1/(1-q0^n) geometrically in (1), the j=0 contribution is 2L exp(it)/(1-exp(it)); all other terms are analytic near t=0. The constants cancel, so

    A(t)=2Li/t+O(t),  B(t)=O(t) near t=0.                  (6)

At a regular boundary point x close to zero,

    Im R(x)=2L/x+O(x).

Hence the actual integer N=(R_b-Log(z_b w_b))/(2pi i) satisfies

    N(x)=L/(pi x)+O(1).                                   (7)

Positive smooth harmonic-measure density at x=0 gives a nonzero constant times 1/s for the mass of |N|>s; the top singularity contributes similarly. This is an exact harmonic model, not floating-point evidence or an arbitrarily assigned probability.

## 4. The full actual-source growth inequality excludes this model

Root M_ATOMIC_COORDINATE_BALANCE_001 derives from the original actual compact source, with all regular terms and the actual R retained,

    |Re(lambda z+eta w)|
      <= C sqrt((|z|+A0)(|w|+A0))
         +C log(1+(|z|+A0)(|w|+A0))+log(1+|R|)+C.         (8)

The proof of this bound, including source-log L1 control up to the smooth source wall, was read fully. It is an additional source condition that (1)--(7) do not supply.

For any original nonzero lambda=(ik/2)exp(-i alpha), choose beta=-arg lambda and

    t_y=iy+beta y²/(2L),  y down to zero.

Formula (6) gives A(t_y)=2L/y+i beta+O(y), B(t_y)=O(y). Consequently

    |z|=exp(2L/y+O(y)),  w ->1,  |R|=O(1/y),
    Re(lambda z+eta w)/|z| -> |lambda|>0.                  (9)

But the right side of (8) divided by |z| tends to zero. The square-root term is O(|z|^-1/2), the logarithmic polynomial term is O((1/y)/|z|), and the full actual-sheet term is O(log(1/y)/|z|). This is a contradiction. Therefore the model does NOT satisfy the actual-source condition. Its unequal atoms agree precisely with the root lemma's obstruction.

## Scope and first unpaid line

The geometry-only implication under test is false, while the stronger full-source implication survives this test and excludes this particular model. No statement about actual diffuse singular losses follows from the model. The next concrete task is to constrain unequal singular-continuous coordinate losses, which the actual corner-only situation is forced to retain by CORNER_DIFFUSE_LOSS_002. No arbitrary physical source was optimized or substituted.

Reproduce the Fourier/Poisson equality, derivative (5), pole (6), actual integer (7), and growth comparison (9). No numerical source code is needed because every calculation is exact and displayed.
