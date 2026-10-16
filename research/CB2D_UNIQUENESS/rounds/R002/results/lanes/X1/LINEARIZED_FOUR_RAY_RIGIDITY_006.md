# Positive-wavenumber rigidity of flat linearized four-ray matching

Round R002, role X1, RH_MODE=RETHLAS_ONLY. Author derivation of a restricted local lemma, pending independent review. This is not the nonlinear endpoint theorem and not X2 exclusion.

## Statement

Fix k>0 and set c=k^2/4. In the sector

    S_R={0<|z|<R, -pi/2<arg z<pi},

let a,b be real Helmholtz solutions, smooth up to both bounding rays and the vertex, with every Cartesian derivative flat at the vertex, uniformly on the closed sector. Thus for every derivative and every N its absolute value is O(|z|^N).

Define the entire functions

    A_m(t)=sum_{j>=0} (-c t)^j m!/[j!(m+j)!],

and the analytic background solutions

    u_0(z)=Im(z^2) A_2(|z|^2),
    v_0(z)=Im(z^4) A_4(|z|^2).

Take R small enough that A_2 has no relevant zero. Suppose on ALL FOUR axis rays, including the two boundary rays of S_R,

    b(z)=2 z^2 A_4(|z|^2)/A_2(|z|^2) a(z).                 (1)

The coefficient in (1) is real on those rays. Then a=b=0 in a smaller sector, hence throughout S_R by unique continuation.

Condition (1) is precisely the infinitesimal common-zero-curve condition for perturbations u_0+epsilon a and v_0+epsilon b: differentiating the two zero traces under the same normal displacement eta gives a+eta partial_n u_0=0 and b+eta partial_n v_0=0. The quotient of these normal derivatives is the coefficient in (1). The lemma concerns flat first variations about this particular pair and this right-angle geometry. It makes no claim that an actual switch can be reduced to this setting.

## Dependencies

The proof below supplies the radial transmutation and its inverse on flat sector functions, the elementary reflection argument, and the operator estimate. It uses no retrieved theorem as a black box. Native search request and actual return are saved as input/search_007.json and raw/search_007.json; that search yielded no applicable result.

## Lemma 1: radial transmutation on flat sector functions

For a smooth flat function H on the sector, define B_0 H=H and, for j>=1,

    B_j H(x)=|x|^(2j)/(j-1)! integral_0^1 (1-t)^(j-1) H(tx) dt.

Set V H=sum_{j>=0} (-c)^j B_j H/j!. This maps smooth flat functions to smooth flat functions. It has an inverse of the same regularity on a sufficiently small sector. If V H solves (Delta+4c)V H=0, then H is harmonic.

### Proof

The integral and its Cartesian derivatives converge uniformly on each truncated closed sector; flatness absorbs arbitrary powers introduced by differentiating radial factors. The j-th term increases vanishing order by 2j, and the factorials give convergence in each derivative seminorm.

On a fixed ray x=r theta, V=I+J is a one-dimensional Volterra operator:

    (JH)(r theta)=integral_0^r K(r,s) H(s theta) ds,
    K(r,s)=sum_{j>=1} (-c)^j r^j (r-s)^(j-1)/[j!(j-1)!].

K is smooth, indeed analytic, in r,s near 0. Iterating J gives ordered integrals over 0<s_n<...<s_1<r, hence the usual factorial bound for the resolvent series sum_{n>=0}(-J)^n. This proves invertibility. Differentiating that resolvent formula and using flatness proves that the inverse preserves all smooth flat seminorms, including at the vertex. This is a Volterra inversion argument, not elliptic Cauchy existence.

Let B_j^(2) have the same formula as B_j with an extra factor t^2 in the integral, and B_0^(2)=I. Differentiation followed by integration by parts in t gives

    Delta B_j H=B_j^(2) Delta H+4j B_(j-1) H,  j>=1.

For example, at j=1 the extra term is 4 integral_0^1 d[t H(tx)]/dt dt=4H(x). The general identity follows by the same integration by parts with (1-t)^(j-1); the endpoint at t=0 vanishes. Therefore

    (Delta+4c)V H=V^(2) Delta H,
    V^(2)=sum_{j>=0} (-c)^j B_j^(2)/j!.

On a sufficiently small sector V^(2)-I has C^0 operator norm less than one, because its kernel is O(c r). Thus V^(2) Delta H=0 implies Delta H=0. This proves the lemma.

For a real harmonic flat H on this simply connected sector, a harmonic conjugate can be chosen flat: integrate the closed form H_y dx-H_x dy from the vertex along radial paths, using its flatness. Consequently H=Im f for a holomorphic flat f. For such f, repeated primitives I^j f, based at the vertex, give

    V H=Im T f,
    T f=sum_{j>=0} (-c)^j bar z^j I^j f(z)/j!.

Indeed I^j f=z^j/(j-1)! integral_0^1 (1-t)^(j-1) f(tz)dt. Applying the inverse just proved to a and b therefore gives holomorphic flat f,g with a=Im T f and b=Im T g.

## Lemma 2: the four rays give two exact holomorphic Volterra equations

For sigma=+1 or -1, define

    T_sigma f=sum_{j>=0} (-c sigma)^j z^j I^j f(z)/j!,
    R_sigma(z)=2 z^2 A_4(sigma z^2)/A_2(sigma z^2).

Then (1) implies

    T_+ g=R_+ T_+ f,       T_- g=R_- T_- f.              (2)

### Proof

On the real axis bar z=z, so T restricts to T_+. The first boundary relation says that the holomorphic flat function H_+=T_+g-R_+T_+f has real trace on the entire real diameter. Restrict H_+ to the upper half-disc, which lies in S_R. Reflection by H_+(bar z)=overline(H_+(z)) extends it holomorphically through that diameter: continuity and Morera's theorem verify the extension at the diameter. At zero the extension is flat, so its Taylor series vanishes and it is identically zero. The identity theorem then gives H_+=0 throughout the sector.

On the imaginary axis bar z=-z, so T restricts to T_-. The coefficient is R_- there. Apply the same argument to the right half-disc and reflection across the imaginary diameter. This gives H_-=0 and proves (2). The use of both complete diameters is essential; two positive rays alone do not justify either flat Schwarz extension.

## Lemma 3: the two equations have no nonzero flat solution when c>0

For N>=0 and a small r, write

    ||f||_(N,r)=sup_{z in S_r} |f(z)|/|z|^N.

Flat functions have finite such norms. Let P f=z I f. Uniformly on this normed space, with operators classified by their gain in vanishing order,

    T_sigma=I-c sigma P+O(c^2; gain 4),
    R_sigma=2z^2+(4c sigma/15)z^4+O(c^2; gain 6).        (3)

The notation means, for example, that the remainder in the first line maps order N to order N+4 with norm at most C_N c^2, uniformly for all sufficiently small r. It is justified directly by

    |I^j f(z)| <= ||f||_(N,r) |z|^(N+j)/[(N+1)...(N+j)],

and by the convergent series for A_2,A_4. The first equation in (2), using the bounded inverse of T_+, yields

    g=2z^2 f+c K f+O(c^2; gain 6) f,

where

    K f=z I(2z^2 f)-2z^3 I f+(4/15)z^4 f.

Substitute this into the second equation in (2). The result is the exact equality

    0=2c K f+E f,                                    (4)

where ||E f||_(N+6,r)<=C_N c^2 ||f||_(N,r). This is a controlled remainder for fixed c on a small sector, not an assumption of analyticity in k or a formal small-k argument.

The leading operator has the explicit integral form

    z^(-4) K f=(4/15)f(z)-2 integral_0^1 (1-t^2) f(tz)dt.

Consequently

    ||z^(-4)K f||_(N,r)
      >= [4/15-4/((N+1)(N+3))] ||f||_(N,r).            (5)

Take N=3. The bracket is 1/10. Equations (4)--(5), with c>0, imply

    (1/10)||f||_(3,r) <= (C_3 c r^2/2)||f||_(3,r).

Choose r so that C_3 c r^2/2<1/10. It follows that f=0, and then the first equation in (2) gives g=0. Thus a=b=0, proving the stated lemma.

## Why the positive wavenumber matters

At c=0, T_+=T_-=I and R_+=R_-=2z^2. Equation (2) reduces to g=2z^2 f, allowing arbitrary holomorphic flat f on the wide sector. The obstruction above is exactly the nonzero first c term; division by c is explicitly used. No Laplace construction has been transferred to positive k.

## Scope limitations and first unpaid arrow

This lemma uses two complete straight reference walls and the exact normal-derivative quotient of the special orders-two/four Bessel pair. It excludes flat infinitesimal deformations about that reference pair; it neither proves nonlinear rigidity nor covers general rational angles, other orders, arbitrary analytic jets, or curved original walls. An actual equal-data pair is not assumed to belong to a differentiable family through this reference pair.

The first unpaid arrow for applying this mechanism to X2 is: derive a corresponding coupled compatibility equation, with a coercive flat remainder estimate, for the nonlinear actual two-wall/two-phase germ at an arbitrary exposed switch. Convergence of any formal analytic reference germ and legal continuation around the remaining graph would still have to be supplied. No whole-problem proof-verification service is appropriate for this isolated lemma.

## Reproduction

Check A_2=1-c t/3+O(c^2t^2) and A_4=1-c t/5+O(c^2t^2), hence A_4/A_2=1+2ct/15+O(c^2t^2). Expand the two operator equations through their first c term while retaining a norm bound on the remainder. The exact scalar integral 2 integral_0^1(1-t^2)t^N dt=4/[(N+1)(N+3)] gives the gap 1/10 at N=3. All computations are symbolic identities and inequalities, with no numerical residual.
