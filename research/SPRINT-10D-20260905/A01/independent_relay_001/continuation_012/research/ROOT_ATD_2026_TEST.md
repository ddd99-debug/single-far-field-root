# Root's independent current-paper test

This is a newly tested local mechanism, not an original scattering pair
or a claim that a published global uniqueness theorem is false. The
primary paper is Diao, Liu and Tao, arXiv:2604.12835v1 (2026-04-14),
https://arxiv.org/abs/2604.12835. It was found through actual fresh public
queries for recent single-wave Schiffer/obstacle results. Unrelated search
matches were not used. The abstract's polytope restriction is not a proof
about arbitrary smooth obstacles.

Root directly read the complete setup in Section 6.1, the displayed
direction/normal conventions (6.7), (6.19)--(6.26), Step II (6.35)--(6.42),
and all of Appendix B. The original PDF renderings of printed pages 46
and 58 were also actually viewed. This is targeted reading, not a claim
to have read all 61 pages. The bounded reviewer is independently checking
the complete surrounding mechanism and source binding.

Let C be the positive octant, S1 its x3=0 face, with outward normal -e3.
Use

    rho=-tau(1,1,1)/sqrt(3)
          + i sqrt(tau^2+k^2)(1,-1,0)/sqrt(2),
    u0=exp(rho dot x),        P1=b dot x.

Then rho dot rho=-k^2 and all three real components are negative. These
are the paper's admissible angles phi0=pi/2, psi2=5pi/4,
psi1=arccos(-1/sqrt(3)). Every integral below is absolutely convergent.
Green's second identity on truncated cones, with the large-radius cap
tending to zero exponentially, gives exactly

    F := eta a0 integral_S1 u0
         +integral_boundary(C) P1 partial_nu u0
         -integral_(S2 union S3) partial_nu P1 u0
       = (eta a0-b3) integral_S1 u0-k^2 integral_C P1 u0
       = (eta a0-b3)/(rho1 rho2)
          -k^2[b1/(rho1^2 rho2 rho3)
               +b2/(rho1 rho2^2 rho3)
               +b3/(rho1 rho2 rho3^2)].

Thus the tau^-2 coefficient of the precise expression (6.37) depends
only on its constant Robin residual eta a0-b3. Tangential linear terms
have order tau^-4, including when their separate face integrals have
terms of order tau^-2 that cancel on assembly. Varying a fixed admissible
cone or phase does not restore such a tangential leading term: the same
full-cone Green identity applies.

An exact entire local test at eta=1 is

    v=cos(k x3)+sin(k x3)/k+sin(k x1)/k.

It solves Helmholtz, has v(0)=1 and P1=x1+x3, so eta a0-b3=0 while the
tangential coefficient is nonzero. In the paper's normalization (6.25)
and (6.26), its coefficients are

    a_0^0=1/(2 sqrt(pi)),
    a_1^0=-i sqrt(3)/(2 k sqrt(pi)),
    a_1^1= i sqrt(3/(8pi))/k,
    a_1^-1=-i sqrt(3/(8pi))/k.

The first Robin combination in (6.41) cancels, while the sum of the two
tangential moduli is strictly positive. Yet lim tau^2 F=0. This tests
the asserted local coefficient extraction; v has not been realized as a
fixed-plane scattering field of an admissible physical obstacle.

For the printed B.2, keep all its outward-cone normals. Write v=u',
P=P_N and r=v-P, with E=S1 union S2 union S3, and retain the printed
tail and cap terms. Direct Green rearrangement yields its left side as

    +integral_S1 u0 partial_nu v
     -integral_E r partial_nu u0
     +integral_(S2 union S3) u0 partial_nu r
     +tails+cap.

The printed B.2 instead has, in its first line,
integral_S1(v-u)partial_nu u0 - integral_S1 u0 partial_nu v.
The prime on the last v was visually checked and is not silently dropped.
For u=v=sin(kx3)/k these expressions differ by twice a nonzero face
integral. The bounded reviewer is preparing a complete exact comparison
of every remaining term, rather than declaring the whole paper refuted.

A possible exact Dirichlet repair uses the different combination

    L_D=integral_(S2 union S3) P partial_nu u0
          -integral_boundary(C) partial_nu P u0
       =-k^2 integral_C P u0-integral_S1 P partial_nu u0

for a harmonic leading P. Its boundary quantity is the trace of P,
which matches Dirichlet data. This is not yet the missing quantitative
recursion, nor a proof of smooth-obstacle uniqueness.

The direct curvature diagnostic also survives complete local checking.
For a zero graph x3=h(x1,x2) with h(0)=0 and grad h(0)=0, set q=U3(0).
Twice differentiating the zero trace gives Uij(0)=-q hij(0) for i,j<=2.
Helmholtz then gives U33(0)=q Delta' h(0). The flat odd-reflection jet
therefore acquires an even normal term when that curvature contraction
does not vanish. This does not exclude all curved methods; it identifies
a term an actual proposed flattening/reflection argument must handle.

Current status: complete root-side independent calculations awaiting
the bounded author's final statement and any warranted fresh check.
No conclusion here replaces the original coefficient-one plane-wave
problem by a polytope, Robin, local-jet or standing-wave problem.

Subsequent checkpoint: the final author's entire 3544-byte statement and
17159-byte proof include the complete (D) repair and were actually copied
byte-exact before submission. Fresh M73 began 2026-09-09T06:17:26 UTC,
request SHA259d90b7f3c910a01486e65334420656443530e29eaa66e89e1b6ae593a65eff,
actual exec handle46204. No verdict is yet asserted. Earlier directory
listings observed smaller files while the author was still adding (D);
the actually submitted SHA654480d8e9182e1524c69734616e6cbaf9fec8863bb9dce0f9f9e72a0d7cb623
matches the entire final proof, not that earlier size observation.
