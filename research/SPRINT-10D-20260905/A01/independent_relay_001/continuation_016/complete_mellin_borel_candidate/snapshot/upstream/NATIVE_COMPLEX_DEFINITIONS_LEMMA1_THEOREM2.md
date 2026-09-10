## Definitions and dependency boundary

The physical variables remain r=k|x| and t=x dot d/|x|; the incident wave is
exp(irt) with coefficient one. Let a<b be the first two positive roots of
j_1, A_r=j_1'(r), alpha=a/b, c=alpha^2, beta=b^2/a, gamma_r=b^2/r.
These are auxiliary radii, not a pair of physical obstacles.

The native first assessment was saved before matching references were read.
All source paths in this proof are matching staged copies under
data/relay001/continuation_016_complex_order.refs/. No embedded author
acceptance is a premise. Fresh exact finite M02 arithmetic is in
logs/relay001/continuation_016_complex_order/block_02_certificate.json.
The copied certificate source was changed only in its output destination;
both byte versions and the precise diff are archived.

Throughout, an entire function belongs to F_p if its Taylor coefficients
satisfy |f_n|<=C K^n/(n!)^p for some finite C,K. F_3 functions have order
at most 1/3 and have zero exponential type. Finite polynomials are included.
A sequence has the corresponding bound when this inequality holds in its
degree index. Constants may depend on a,b and a fixed polynomial weight.

# lemma 1: exact complex-order normalization and an elementary Gamma bound

## statement

For positive real r, set nu=z+1/2 and define
\[
 j_z(r)=\sqrt{\pi/(2r)}J_\nu(r),\quad
 y_z(r)=\sqrt{\pi/(2r)}Y_\nu(r),\quad
 h_z^\pm(r)=\sqrt{\pi/(2r)}(J_\nu(r)\pm iY_\nu(r)).
\]
Use the real logarithm of r/2, the positive square root, and the principal
logarithm on Re nu>0. These functions match the prescribed integer-degree
radial functions; h_l^+=h_l and h_l^-=conj(h_l).

Write x=Re nu, y=Im nu, u=r^2/4, and
\[
 A(\nu,r)=\Gamma(\nu)(r/2)^{-\nu}/\pi,\qquad
 P(\nu,r)=\sum_{k\ge0}\frac{(-u)^k}{k!(\nu+1)_k},
\]
\[
 E(\nu,r)=\frac{\pi(r/2)^{2\nu}}{\Gamma(\nu)\Gamma(\nu+1)}P(\nu,r).
\]
For nu not an integer put
\[
 S(\nu,r)=\sum_{k\ge0}
       \frac{u^k}{k!\prod_{s=1}^k(\nu-s)}.
\]
Empty products equal one. Exactly,
\[
 \frac{J_\nu}{A}=E,\quad
 B^Y:=-\frac{Y_\nu}{A}=S-\cot(\pi\nu)E,
\]
\[
 B^+:=\frac{H_\nu^{(1)}}{-iA}=S+(i-\cot(\pi\nu))E,\quad
 B^-:=\frac{H_\nu^{(2)}}{iA}=S+(-i-\cot(\pi\nu))E.                 (1)
\]
The B functions, unlike the separate S and cotangent terms, are holomorphic
through every positive integer nu.

For x>=1, |y|<=2x, and 0<r<=8,
\[
 |P|\le e^{16/x},\quad
 |E|\le B(x)e^{16/x},\qquad
 B(x)=\pi x^{1-2x}\exp((6+\log16)x+6).                            (2)
\]

## dependencies and primary definitions

The defining series is
J_nu(r)=(r/2)^nu sum_{k>=0}(-r^2/4)^k/[k!Gamma(nu+k+1)].
The connection identity is
Y_nu(r)=[cos(pi nu)J_nu(r)-J_{-nu}(r)]/sin(pi nu), with its removable
limits at integer nu. H^(1)=J+iY and H^(2)=J-iY.
Source: paper_id=NIST-DLMF-Ch10; theorem_id=10.2.2, 10.2.3, 10.4.3;
arXiv id=not applicable; https://dlmf.nist.gov/10.2 and
https://dlmf.nist.gov/10.4. Spherical normalization is DLMF 10.47.3--6:
https://dlmf.nist.gov/10.47. The arguments are positive real, so no
argument-plane cut is crossed. The DLMF spherical formulas are stated at
integer degree; the displayed complex-degree definition is ours, with its
integer agreement checked below.

Gamma reflection is Gamma(nu)Gamma(1-nu)=pi/sin(pi nu) for noninteger nu
(paper_id=NIST-DLMF-Ch5; theorem_id=5.5.3; no arXiv id;
https://dlmf.nist.gov/5.5#E3). Gamma's Euler integral is
Gamma(v)=integral_0^infinity t^(v-1)e^(-t)dt for Re v>0
(DLMF 5.9.1 specialized to mu=1 and its exponential coefficient equal to
one; https://dlmf.nist.gov/5.9). These identities, not an external
large-order theorem, are used. Relevant pages were downloaded and extracted
in matching refs/retrieval before use. DLMF 10.19 was read and expressly
not used for a complex-order estimate: its fixed-argument leading formulas
assume positive real order.

## proof

The J series converges locally normally in degree, because reciprocal Gamma
is entire and its shifted denominators give factorial decay in the summation
index on compact degree sets. At integer N>=0, shifting the series for
J_{-N} past its first N zero reciprocal-Gamma terms gives
J_{-N}=(-1)^N J_N. This removes the apparent singularity of the Y connection
formula at every integer; negative integers are treated identically.
For degree zero and one, the half-integer J and Y series give the specified
sine/cosine formulas. Their three-term recurrence follows by subtracting
adjacent J series and using Gamma(v+1)=v Gamma(v), then applying the same
identity to Y. After multiplication by sqrt(pi/(2r)) this is precisely
the spherical recurrence in the staged definitions. Thus integer agreement
is literal, for all degrees, not asymptotic.

Reflection can also be checked without a large-order result: the product
of the two Euler integrals, followed by their beta-variable substitution,
gives integral_0^infinity t^(nu-1)/(1+t)dt when 0<Re nu<1. A keyhole
contour with the same branch gives pi/sin(pi nu); meromorphic continuation
proves the stated reflection identity. Combining it with the J_{-nu}
series uses
Gamma(k+1-nu)=Gamma(1-nu) product_{s=1}^k(s-nu).
The two factors (-1)^k cancel, proving (1). The Gamma normalizer is nonzero
in the right half-plane.

Here is a direct quantitative Gamma estimate, avoiding a sector version of
Stirling. Integrating the beta integral by parts N times gives
\[
 \int_0^1 t^{v-1}(1-t)^Ndt
   =\frac{N!}{v(v+1)\cdots(v+N)}.
\]
After the substitution t=s/N, dominated convergence, with dominating
function s^(Re v-1)e^(-s), gives Euler's limit for Gamma(v).
Taking its modulus relative to the same limit at x proves
\[
 \frac{|\Gamma(x+iy)|}{\Gamma(x)}
   =\prod_{k\ge0}\left(1+\frac{y^2}{(x+k)^2}\right)^{-1/2}.
\]
This product is positive; use log(1+t)<=t and
sum_{k>=0}(x+k)^(-2)<=x^(-2)+x^(-1). Also integration on [x,x+1]
alone gives Gamma(x)>=x^(x-1)e^(-x-1), for x>=1. Therefore
\[
 |\Gamma(x+iy)|\ge x^{x-1}
       \exp(-x-1-y^2/(2x^2)-y^2/(2x)).
\]
Since Gamma(nu+1)=nu Gamma(nu), |nu|>=x, |y|<=2x and r/2<=4,
this gives
\[
 \left|\frac{\pi(r/2)^{2\nu}}{\Gamma(\nu)\Gamma(\nu+1)}\right|
 \le \pi x^{1-2x}e^{6x+6}16^x=B(x).
\]
Finally |nu+s|>=x for s>=1 bounds the absolute P series by e^(16/x).
All operations above are on absolutely convergent integrals, products or
series on their stated domains. This proves (2).

## scope limitations and first unsupported extension

No assumption that S alone is holomorphic at integer order is made.
No interpolation of the forced M02 solution follows from this radial
normalization alone. Reproducibility: inspect the downloaded definitions
and the exact algebra above; no numerical premise is used.

# theorem 2: growing truncation through the real-order crossings

## statement

Let x=Re nu>=1024, |Im nu|<=2x, 0<r<=8, and t=x-1/2. For every integer
128<=N<=t/2 define the finite rational-order expression
\[
 S_N(\nu,r)=\sum_{k=0}^{N-1}
       \frac{(r^2/4)^k}{k!\prod_{s=1}^k(\nu-s)} .
\]
Its displayed denominators are nonzero on this domain. For each
bullet in {Y,+,-},
\[
 |B^\bullet(\nu,r)-S_N(\nu,r)|
 \le {\cal R}_N(x):=
       2\frac{(32/t)^N}{N!}+5B(t)e^{16/t}.                         (3)
\]
In particular
\[
 |B^\bullet(\nu,r)-1|<1/16.                                     (4)
\]
Choosing N=floor(t/2) makes the right side of (3)
at most exp(-x log x+O(x)), uniformly in this cone and r.
It is a growing falling-factorial truncation, not a claim of a convergent
ordinary power series in 1/nu.

## proof

First exclude open radius-1/4 disks about positive integers. On their
complement, |nu-s|>=1/4 for every positive integer s. For k<=N,
|nu-k|>=x/2. Thus the k=N term of S has magnitude at most
(32/x)^N/N!. For k>=N the next-term ratio is at most
16/[(k+1)/4]=64/(k+1)<1/2. The entire remaining infinite series is
therefore bounded by twice its first term. This proves
|S-S_N|<=2(32/x)^N/N!.

On the same excluded-disk domain, |cot(pi nu)|<4. To check this
elementarily, if |Im nu|>=1/8, use |cot(pi nu)|<=coth(pi/8)
<=1+8/pi<4. Otherwise the real part is at distance at least
sqrt(3)/8>1/5 from an integer. The identity
|sin(pi nu)|^2=sin^2(pi Re nu)+sinh^2(pi Im nu), together with
sin(pi s)>=2s for 0<=s<=1/2, then gives |cot|<3.
Insert these bounds and (2) in the three exact identities (1).
This proves (3) off the disks, even with x in place of t.

Now fix a point inside one of the deleted disks centered at an integer L.
Throughout that disk the real part is at least x-1/2=t. The poles of
S_N lie only among 1,...,N-1, far outside this disk because N<=t/2.
The actual normalized B functions are holomorphic there by Lemma 1.
Apply the maximum-modulus principle to B^\bullet-S_N on the closed
disk. Its boundary remains in the cone |Im nu|<=2Re nu, and is at
distance >=1/4 from every positive integer. On that boundary the
previous estimate applies with the same N. The functions
(32/s)^N and e^(16/s) decrease with s, and B(s) decreases for s>=1023:
its logarithmic derivative is -2log s+4+log16+1/s<0 there.
Replacing the boundary real part by t proves (3) inside the disk as well.
This explicitly keeps the pole-cancelling connection terms until after
their cancellation.

For (4) choose N=128, which is always allowed. The absolute partial sum
minus one is bounded by e^(32/t)-1<=32/(t-32). At t>=1023 this is
at most 32/991. Also
\[
 B(1023)
 < 4\,3^6\,1023\left(\frac{16\,3^6}{1023^2}\right)^{1023}
 <2^{-6500},
\]
using pi<4 and e<3. The first remainder term is less than 2^(-511).
Since e^(16/t)<2, their sum together with 32/991 is less than 1/16.
The two nontrivial rational comparisons are reproduced exactly in
radial_interval_tests.py; alternatively clear their integer denominators.
For the growing choice N=floor(t/2), the elementary bound
log N!=N log N-N+O(log N) in the first term of (3), and the explicit
formula for B, give exp(-x log x+O(x)). This proves the theorem.

## quantitative scope

Both radii a,b lie in (0,8), so the constants are common to them.
Every shift nu+2s, s>=0, remains in the cone and has a larger real part;
the estimates are uniform over all such shifts, not sampled shifts.
The theorem includes the real axis and the boundaries |Im nu|=2Re nu.
It asserts no zero-free region in the finite part Re nu<1024 and no
extension to a Stokes boundary Re nu=0. There is no extrapolation from a
positive-real-order asymptotic.

