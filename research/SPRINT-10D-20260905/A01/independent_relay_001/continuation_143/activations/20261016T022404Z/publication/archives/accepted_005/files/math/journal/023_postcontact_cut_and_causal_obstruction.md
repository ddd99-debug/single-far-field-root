# Post-contact source cuts and a failed finite-correction mechanism

AUTHOR_RESEARCH. Packet005 is in one coordinator-owned native review,
started2026-10-16T05:35:40Z, run20261016T053540Z_0963ee922f22,
request SHA256339695094f2c6b0fbd0b592f665ae7b9ce09ea2e37393800596d6228e19226f1.
There is no verdict at this save. All frozen005 and old journal bytes remain
unchanged. This entry is post-crossing research, not another review packet.

The attempted mechanism tested here is concrete: continue through the first
contact by the mixed construction, represent its correction by sources on a
bounded portion of the Wick wall, stop those sources after the original real
source incidences have ended, and use the physical tail. That implication
is not valid. The calculations below locate both the cut terms that it omits
and the causal obstruction to such a bounded correction.

## 1. The same path is spacelike, even though the wall is timelike

Use the packet005 orthogonal coordinates, Y(z)=(z,b(z),i b(z)),
b(z)^4=(z^4+z^2-1)/2. Its Wick representative is
Y_M(z)=(X(z),T(z))=((z,b(z)),b(z)). For ANY z2>z1>rho,

    |X(z2)-X(z1)|^2-[T(z2)-T(z1)]^2=(z2-z1)^2>0.       (P1)

Thus the later escape point is outside the causal future of the earlier
one. A local analytic germ can be continued along this spacelike path;
causal evolution from the value at one point is not that continuation.
The initial footprints of successive mixed constructions move in space.

More quantitatively, b/z=L<=89/100. If a spacetime source is in
|X_a|<=R, |T_a|<=R, then for large z,

    |X(z)-X_a|-[T(z)-T_a]
       >= sqrt(z^2+b^2)-b-2R
       = z^2/[sqrt(z^2+b^2)+b]-2R
       > (2/5)z-2R.                                  (P2)

Here sqrt(1+(89/100)^2)+89/100<5/2. In particular z>5R is
outside the future cone of EVERY source in that compact set. This is an
exact finite-propagation statement for the actual negative-mass Wick
operator; the lower-order mass does not change its causal cone.

Consequently a correction represented by a retarded volume/layer source
with compact spacetime support is zero on the sufficiently far escape
tail. If such corrections for BOTH full phases turned the principal
physical fields into a pair of continued zero-wall germs all the way to
that tail, packet002's actual two-phase estimate would give a contradiction.
This rules out that proposed compact-correction representation. It neither
constructs the representation nor excludes a new equal-data competitor.
The zero-wall continuation may require source contributions extending to
unbounded wall positions/times, or a different nonretarded representation.

In particular, a compact cutoff in the mixed wall condition is not innocent.
After its support, the principal actual trace would again have to vanish
on the escape wall if the desired zero germ were preserved. The pair of
principal traces cannot do so on the whole far tail. An identity theorem
cannot be applied across a merely smooth cutoff to repair that failure.

## 2. Exact cut jump of the original outgoing kernel

This calculation keeps the original frequency and phase. Put
y=(X,iT), v=(a,h), T>0, and let K_h(T,X-a) be the original outgoing
Phi_+(y-v) with the principal root for h!=0. Define the horizontal Fourier
transform by fhat(xi)=integral exp(-i xi.X)f(X)dX and set

    omega(xi)=sqrt(kappa^2-|xi|^2), Im omega>=0.

The outgoing real Helmholtz kernel has transform
i exp(i omega |h|)/(2 omega). This follows directly by solving
(partial_h^2+omega^2)Khat=-delta(h): its derivative jump is -1.
Continuation on the two h half-spaces gives

    Khat_h(T,xi)=i exp(i omega |h|)
                         exp(sign(h) omega T)/(2 omega).          (P3)

For |xi|>kappa the time exponent has modulus1; for |xi|<kappa it is
bounded by exp(kappa T). The threshold 1/omega is locally integrable.
These are tempered distributions, with uniform distribution bounds as
h tends to0 from either side on every compact T interval. Thus their
limits and the following derivatives are legitimate distributions.

Let R_kappa be the retarded Cauchy kernel with Fourier transform

    Rhat_kappa(T,xi)=sinh(omega T)/omega, T>=0.

It solves (partial_T^2-Delta_X-kappa^2)R=0 for T>0,
R(0)=0 and R_T(0)=delta. Direct differentiation of the radial expression
or the Fourier equation gives

    R_kappa(T,X)=1_(|X|<T)
       cosh(kappa sqrt(T^2-|X|^2))/(2pi sqrt(T^2-|X|^2)).           (P4)

The support and initial normalization can also be checked by integrating
the leading 1/(2pi sqrt(T^2-r^2)) over the radius-T disk; its integral is T.
All further terms in cosh give higher powers of T. In particular this is
the negative-mass kernel, not the positive-mass cosine kernel.

With [f]=f_(h=0+)-f_(h=0-), (P3) gives the EXACT two jumps

    [K]=i R_kappa,          [partial_h K]=-partial_T R_kappa.      (P5)

For example inside the cone the two pointwise kernel values are
i exp(kappa sqrt(T^2-r^2))/(4pi sqrt(T^2-r^2)) and
-i exp(-kappa sqrt(T^2-r^2))/(4pi sqrt(T^2-r^2)); their difference
is precisely i R. The source derivative jump in (P5) is essential.
As a distribution in the THREE real source coordinates,

    (Delta_v+kappa^2)K
       =-R_T(T,X-a)delta(h)+i R(T,X-a)delta'(h).                  (P6)

This is the defect of the deliberately cut kernel. It is not an actual
singularity theorem for the holomorphic exterior germ. The original
complex kernel is homogeneous off its divisor on each lifted sheet.

The full sharp is defined before this restriction. Its corresponding
formulas follow by conjugating the full field and reversing T; it has its
own incoming kernel and original plane p^- throughout. No new incident
direction is introduced by this operation.

## 3. The actual full Green plane term cannot be discarded after entry

For real exterior targets, the exact complete scattered-source formula is

    s_D=-D_+p-S_+gamma_D+S_+(partial_nu p).

Set C_D=-D_+p+S_+(partial_nu p). The WHOLE real-plane identity is
C_D=0 outside D and C_D=p inside D. Thus

    u_D=p-S_+gamma_D                                     (exterior)

uses C_D=0 on the exterior germ. Actual AS1 gives S_+gamma_D=p inside D,
so the real interior evaluation of p-S_+gamma_D is0, whereas the real
interior evaluation of p plus the full scattered Green integral is p.
Both written expressions agree at entry and have different interior
evaluations. Retaining C_D is therefore indispensable when a new cut or
source-cycle prescription is introduced. It is not a free density term.

There is an exact finite-truncation formula for this SAME known plane term
at a Wick target. Let A_h={a:(a,h) in D}. Choose epsilon>0 for which the
two horizontal sections of the smooth actual D are regular. Apply Green
separately to D intersect {h>epsilon} and D intersect {h<-epsilon}.
On each real volume the complex kernel has no zero and solves the source
Helmholtz equation. The outward normals on the new horizontal faces are
-e3 and +e3, respectively. With the actual source orientation retained,

 I_epsilon = integral_(Gamma_D intersect {|h|>epsilon})
                     (p partial_nu K-K partial_nu p)dS

   = integral_(A_epsilon)
                      (p partial_h K-K partial_h p)(a,epsilon)da
     -integral_(A_-epsilon)
                      (p partial_h K-K partial_h p)(a,-epsilon)da. (P7)

No source analyticity, analytic D, or density replacement is used here.
The two moving sections and both source traces are explicit and are NOT
silently replaced by a single section. For arbitrary smooth D one may
take regular epsilon values tending to0; the finite identities hold for
each of them, including multiple or degenerate limiting contacts.

Where the limiting lightcircle is separated from the boundary of A_0 and
the horizontal section is regular, the section limits can be taken against
the distributions (P5). The resulting cut prescription for -I is

    C_D^cut(T,X)
       = R_T * (p(.,0)1_(A_0))
                      + i R * ((partial_3 p)(.,0)1_(A_0)).        (P8)

Formula (P8) is a useful sign calibration: its initial value is p1_(A_0).
At a joint source/lightcircle contact, replacing (P7) by (P8) requires
control of the moving-section/distribution pairing. It has NOT been proved
here for all such contacts. In particular, derivative jumps, intersections
of the moving rims, and any resulting period terms cannot be omitted by
calling the cut artificial. Equation (P7), with its actual sections, is the
untruncated identity retained for that case.

This identifies a precise additional obligation for any post-contact reset:
it must match the SAME full Green lift, including the plane cut contribution
and the actual gamma_D term. A principal-root value glued separately on the
two source half-spaces is a chosen real Wick distribution, not automatically
the holomorphic continuation supplied by packet005. The existence of a
Klein-Gordon distribution with prescribed piecewise initial values does not
identify that distribution with the actual continued zero germ.

## 4. Hostile test of repeating the first-contact proof

Coordinator027 was read completely and its rational certificate checked.
At z=1, b=2^(-1/4), n=6, chi=20, put

    theta_- = -(3+sqrt(5))/(4b^3),
    v=(1+2b theta_-/(1+theta_-^2),2b/(1+theta_-^2),0).

The incidence-circle identity gives (Y-v)^2=0, and the quadratic for d
gives N.(v-Y)=0. Bounds21/25<b<17/20 and11/5<sqrt(5)<9/4 imply
-9/4<theta_-<-2, 0<v1<2/5 and0<v2<7/20. Therefore

    P(v)<4/25+16/625+49/400+2401/320000-1<0.            (P9)

Moreover b'=3/(4b^3), and q_z=-2v2(theta_-+b')>0.
The first-contact condition q_z<=0 excludes this configuration in005.
It cannot be dropped in a later iteration. The new point is neither an
actual equal-data competitor nor a counterexample to005. It shows exactly
why the forward ambient-source input cannot simply be reused at every
later glancing contact: a permitted later geometric source can lie in K,
where the original exterior reference source trace is unavailable.

## 5. Outcome and first unproved arrow

The compact causal correction route is refuted as a way to preserve BOTH
zero germs to the physical tail. The full Green kernel has the explicitly
computed cut jump (P5), and its actual plane component has the exact
moving-section identity (P7). These do not calculate the gamma_D source
period or produce a transported compact holomorphic cycle.

The first open arrow remains: the SAME continued zero-wall germ after005
-> a paid actual full source-cycle/branch law through the later incidence
region. The concrete next test is whether the actual gamma_D contribution
and the moving-section terms in (P7) cancel in a way fixed by AS1 and the
two-variable zero wall. Neither a causal cutoff nor repeated first-contact
geometry supplies that cancellation. T_Q1 and general CB remain unresolved.

Reproduction: Fourier-transform the horizontal Helmholtz equation for(P3),
take the two one-sided source traces for(P5), and use outward normals on the
two horizontal truncation faces for(P7). Only exact symbolic identities and
inequalities were used. There is no scan or numerical continuation claim.
