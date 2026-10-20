# Explicit joint-wall dual approximants and their exact limitation

AUTHOR_RESEARCH. This constructs the tests in (D), with an infinite-tail
bound. It does not prove (DC), W, or a physical exclusion. No inverse,
moving spectrum, free low block, or surrogate physical density is used.

## 1. One fixed actual observation operator

Set s_min=rho r_*, S=rho Rmax, a=s_min/2, B=B_a(0), and
delta=(1-rho)r_*>0. Convexity and B_(r_*) subset K give
rho K+B_delta subset K; hence dist(Gamma,Sigma)>=delta.
Define, with the original outgoing kernel,

    T:L2(Gamma)->Y=L2(B,dy) direct-sum L2(Sigma,dS),
    Tf=(S_Gamma f|B, S_Gamma f|Sigma).

The full kernel is retained. Under collision the same actual gamma obeys
T gamma=y=(p|B,p|Sigma). The ball is only an observation region for the
already known interior identity. No ball Dirichlet inverse or artificial
eigenvalue exclusion is involved.

T is Hilbert--Schmidt, with

    ||T||^2 <= C0 := |Gamma|/(16 pi^2) *
                  (|B|/(s_min-a)^2 + |Sigma|/delta^2).

T is injective. If Tf=0, the single layer is zero in B, then throughout D
by analytic unique continuation. Its zero interior trace is also its
exterior Dirichlet trace. Exterior radiating uniqueness makes it zero
outside D; the normal jump gives f=0. This works for L2 densities in weak
trace spaces, including at every interior Dirichlet eigenfrequency.

Choose the explicit positive number C=1+C0 and Q=I-T* T/C on L2(Gamma).
Inner products are linear in their first variable. Q is positive with
||Q||=1. The equality follows because T* T is compact on the infinite
dimensional space. In particular strict wall separation does NOT produce
an ordinary uniform contraction factor for Q. Nevertheless Q^L tends
strongly to zero: each positive eigenvalue lambda of T* T gives the
factor (1-lambda/C)^L, and injectivity removes a zero eigenspace.
Dominated convergence in the complete spectral expansion proves the claim.
This is not a truncation of the actual low or high spectrum.

## 2. Explicit polynomial tests

For tau_lm=conjugate(t^+_lm) and an integer L>=1 define

    h_(L,lm) = C^-1 sum_(j=0)^(L-1) T Q^j tau_lm.

All operations are finite powers of one specified integral operator;
T* uses the conjugated kernel. Telescoping gives the exact Hilbert identity

    tau_lm = T* h_(L,lm) + Q^L tau_lm.

On conjugating it, the dual kernels have the required nonconjugated Phi.
Write beta_in=conjugate(h_in), beta_out=conjugate(h_out). The identity is

    t^+_lm(xi) = integral_B beta_in(y) Phi(y-xi)dy
               + integral_Sigma beta_out(x) Phi(x-xi)dS_x
               + conjugate(Q^L tau_lm)(xi).

All these coefficients depend only on the original geometry and k and
the prescribed target test, not on a freely chosen replacement gamma.

For any finite row of m, ||(Q^L tau_lm)_m||_(L2 row) tends to zero.
Also

    ||h_(L,lm)||_Y <= sqrt(L/C) ||tau_lm||_2.

Indeed the scalar filter is (1-(1-lambda/C)^L)/sqrt(lambda), bounded by
sqrt(L/C) using 1-(1-t)^L<=min(Lt,1) for 0<=t<=1.
This bound allows growth with L; it is not an exponential angular estimate.

## 3. Finite inner Hankel coefficients and the full discarded tail

For every n,nu define the explicit coefficient

    a_(lm,nnu) = (2n-1)!!/k^n *
        integral_B beta_in(y) j_n(k|y|) Y_nnu(yhat)dy.

The value at y=0 is interpreted by continuity, a measure-zero issue.
The spherical addition theorem, with |y|<=a<s_min<=|xi|, gives
the inner volume potential as sum a_(lm,nnu)t^-_nnu(xi).
For a finite cutoff N take I_l={(n,nu):0<=n<=N, |nu|<=n}; the entire
tail remains in e_lm, together with conjugate(Q^L tau_lm).

Here is a uniform bound that pays that infinite tail. The Bessel series
and the exact finite Hankel polynomial give, for positive r<=a, s<=S,

    |j_n(kr)| <= (kr)^n/(2n+1)!! * exp((ka)^2/6),
    |H_n(ks)| <= exp(kS).

For the second inequality, the coefficient of (-it)^j in exp(-it)H_n(t)
is b_nj=(1/j!)*product_(h=0)^(j-1) 2(n-h)/(2n-h), between zero and 1/j!.
This includes n=0. The harmonic addition bound is
|sum_nu Y_nnu(omega) conjugate(Y_nnu(theta))|<=(2n+1)/(4pi).
Therefore, putting E=exp((ka)^2/6+kS), the kernel tail after degree N is

    sup_(y in B, xi in Gamma) |tail_N Phi(y-xi)|
        <= E/(4pi s_min) * (a/s_min)^(N+1)/(1-a/s_min)
        = E/(4pi s_min) * 2^(-N).

Its contribution to the complete row of residuals is at most

    |Gamma|^(1/2)|B|^(1/2) E/(4pi s_min) * 2^(-N)
       * ||(h_(L,lm),in)_m||_(Y row).

This is a bound on every omitted degree and every multiplicity, not a
finite fit. The two-phase Hankel/Bessel definitions are unchanged.

For any chosen r0>0 and fixed l one can first choose L large enough that
the Q^L residual row is <=r0^l/2, then choose N by the displayed explicit
geometric bound to make its tail <=r0^l/2. Thus the residual part of (D)
can be made this small. No useful all-order cost or bound on A follows.
There is no claim that the resulting L_l is polynomial or exponential in l.

## 4. Actual correlation and first unpaid estimate

Pairing the finite identity with the actual gamma gives exactly

    M_lm = A_lm + integral_Gamma gamma e_lm,
    A_lm = sum_(n<=N,nu) a_(lm,nnu)c_n conjugate(Y_nnu(d))
           + integral_Sigma beta_out p.

Without truncating the inner potential, its combined known value is

    A_full,lm = <y,h_(L,lm)>_Y.

The equality follows from the full plane expansion on B: multiplication
of the displayed a coefficient by c_n cancels both double factorials
and powers of k, giving the coefficient 4pi i^n j_n. It retains the same
original direction and coefficient in both terms. The finite A differs
by the explicit inner plane-series tail; no sign is dropped.

The first unpaid bound for this construction is, for a joint selection
L_l,N_l that pays the residual bound,

    ||(A_lm)_m|| <= C1 (1+l)^q r0^l,  with r0<r_c.       (OPEN-D)

The elementary estimate gives only
||A_full,l||<=||y|| sqrt(L_l/C)||tau_l||_(L2 row), whose unfiltered root
is S=rho Rmax. Under the collision assumption one can instead use
<T gamma,h>=<gamma,(I-Q^L)tau>, but that yields the same ordinary radius.
It does not exploit or prove the required cancellation. Thus this is a
concrete dual construction with a certified representation tail, not DC.

At rho=1 the separation estimate and outer Hilbert--Schmidt construction
degenerate. For every strict rho<1 they are finite, but ||Q|| remains one.
This pinpoints why strict geometric separation alone does not pay OPEN-D.

## Dependencies and scope

The physical layer conventions/UCP/exterior uniqueness are reconstructed
in the fully read C154 carrying foundation. Spherical addition and finite
Hankel polynomials use DLMF 10.47, 10.49 and 10.50, with the explicit
normalizations and bounds above. The compact positive spectral theorem
is applied to the specified full T* T; all eigenvectors are retained.
No numerical scattering, scan, optimization, or model verification occurs.
The generic atomic-incidence countermodel in c154_diagnostics is not
excluded: density-range approximation alone says nothing about its A row.
