# NSY. A compulsory loss of the first absolute moment for two distinct macroscopic offsets

This note concerns only the single-puncture alternative of NRS-9, with the
original two physical entries of R2243 (N5). Use the notation and proofs of
N135, N137, N139 and N140. The two signs are the prescribed plane and its
continued conjugate. The two starting heights below must be in a common
fiber of the actual simultaneous curve over the same opposite coordinate
\(b\). No claim that they are supplied by the two walls is made here.

## NSY-01. Interior level flags and small displacements

Take a sequence of N137 starts on the scale \(s\), with
\[
   a_j(0)/s\longrightarrow x_j\in\mathbb R\setminus\{0\},\qquad j=1,2 .
\]
Both initial full derivative profiles obey the subexponential conditions
of N137. They give the same condition for the initial profiles themselves
by integration from the first root. Run both lifts over the same planar
Brownian motion in \(b\). Stop them at \(\theta\), the first departure by
either from
\[
        ds<|a_j|<Ls,\qquad |\Im a_j|<Hs ,
 \qquad 0<d<\min|x_j|\le\max|x_j|<L,\quad H>0 .
\]
All constants in this note are fixed while \(s\to\infty\). By N137 this is
a finite legitimate stop almost surely and the stopped coordinates are
bounded martingales. Before this stop
\[
  \sup_{u\le\theta}|(a_1-a_2)(u)-(a_1-a_2)(0)|/s=o_{\Pr}(1).             \tag{1}
\]
In fact this holds for this *fixed* band: without the extra band stop,
N137 couples the two lifts up to the imaginary line with probability
tending to one, and the present motion is only an initial portion thereof.

Use the full cone \(R<|t|<Ks\) of N140, taking \(K>L+1\) and \(R\) beyond
the initial cutoff. Choose the cap \(\delta_s\) of N140 larger than
\(\sup_{D,\ |a|\ge ds}|b|\), tending to zero by R2243. Let
\[
  J_s(b)=\max_\sigma
       \left(s^{-2}\int_{R<|t|<Ks}|G_\sigma(t,b)|^4\,dA(t)\right)^{1/4}
\]
on the double cover and \(\tau_n\) the first exit from the punctured
cap with \(J_s<e^n\). For each fixed \(h>0\) choose \(n\) independently
of the motion, uniformly among the integers with
\[
                h\le h_n:=2n/(ks)\le 5h/4 .
\]
Only use ranges with \(5h/4<H\). All flags are the times
\(\lambda_n=\tau_n\wedge\theta\). Any fixed finite number of independent
level choices may be used in the initial filtration. Statements about
a successful flag below mean that the probability of failure intersected
with \(\{\tau_n<\theta\}\) tends to zero.

At a successful flag put \(a_j=a_j(\tau_n)\) and
\(\Delta=a_1-a_2\). For any maximizing sign \(\sigma\) in \(J_s\), N140 gives
\[
 \frac{\Im a_1}{s}=-\sigma h_n+o_{\Pr}(1),\qquad
 \Im\Delta=\frac{\sigma}{k}\log |a_1/a_2|+o_{\Pr}(1).                 \tag{2}
\]
In particular the sign of the first height at the flag determines the
opposite maximizing sign. The small cap cannot be reached earlier by
any such lift. Before the flag, and up to equality on either kind of stop,
\[
                   |\Im a_j|/s\le h_n+O((1+\log s)/s).              \tag{3}
\]
Indeed \(J_s\le e^n\) up to that time. Area mean on a disk of radius a
fixed fraction of \(s\) about each actual height gives
\(|G_\sigma(a_j,b)|\le C e^n\). At the two heights this is the actual
weighted plane modulus \(|a_j-b|^{1/2}\exp(-\sigma k\Im(a_j+b)/2)\);
use both signs. This proof of (3) works without discarding any bad levels.

There is also a finer phase formula when \(|\Delta|/s=o_{\Pr}(1)\),
for instance if \(x_1=x_2\). On a common local determination the N140
estimate \(s\|\partial_tG_\sigma\|_s/e^n=o_{\Pr}(1)\) gives
\[
 |G_\sigma(a_1,b)-G_\sigma(a_2,b)|
                  \le o_{\Pr}(1) e^n |\Delta|/s .                    \tag{4}
\]
Integrate the area-mean bound on the straight segment in a local lifted
disk of radius comparable to \(s\). If the second height is initially
given on the opposite determination, one must account for the difference
between the two scattered values there. On the full cone the uniform
flatness of \(G_\sigma\) from N140 alone is only \(o_{\Pr}(e^n)\).
In fact for opposite determinations a sharper bound holds:
\[
             |G_\sigma(t,b)-G_\sigma(t^{\rm opp},b)|
                              \le \exp(o(s))\quad(ds\le |t|\le Ls).  \tag{5}
\]
Here \(t^{\rm opp}\) denotes the other mark of the same first height.
In the unweighted scattered field the *sum* of the two radial
determinations is the entire regular field obtained by replacing the
outgoing fundamental solution by its difference with the incoming
fundamental solution. To see the bound directly, use Green's
representation on any fixed small real sphere about the puncture,
of radius \(\epsilon>0\), for the continued outgoing field. At a complex
point \(x\), each boundary-source kernel is
\(e^{ik\sqrt{Q}}/(4\pi\sqrt{Q})\), \(Q=(x-\xi)^2\); the other
determination contributes \(-e^{-ik\sqrt Q}/(4\pi\sqrt Q)\).
For the conjugate reverse the signs. The sum is entire in \(Q\).
This identity holds first for bounded complex angular argument and
sufficiently large complex radius, where all square roots have the
corresponding radial marks, then everywhere on the common radial cover
by analytic identity. The source derivatives satisfy the same bound by
differentiation, or by Cauchy estimates on the entire kernel as a function
of \(Q\). On the heights at issue \(|x|\le C s,\ |x^2|=|tb|=o(s)\), so
\(|Q|\le C_\epsilon s\). Each entire kernel costs
\(O_\epsilon((1+s)^C\exp(C_\epsilon\sqrt{s}))\) including these
derivatives. The weighted square root changes sign with the mark.
This proves (5). The argument is valid at arbitrary growth at the
puncture, using a fixed sphere and the actual outgoing end.

Since at a flag the common leading constant has modulus comparable to
\(e^n\), the two plane values satisfy
\[
 \frac{\sqrt{a_1-b}}{\sqrt{a_2-b}}\exp(\sigma ik\Delta/2)
        =1+o_{\Pr}(1)|\Delta|/s+O(e^{-c_hs}) .                        \tag{6}
\]
Here \(c_h>0\) depends only on the chosen level interval and \(k\).
Before dividing by \(\Delta\) one must exclude its collapse to zero.
For opposite marks (6) itself excludes \(\Delta\to0\) since the ratio
of the square roots would tend to \(-1\). On the same mark the
exponential error in (6) is exactly absent. Expansion there or taking
the local logarithm rules out \(0<|\Delta|<c_k\) for a sufficiently small
fixed \(c_k>0\) with probability tending to one. For two distinct lifts,
exact coincidence on a common mark would require a singular or branch
point of the reduced curve, or identical regular lifts. The first
possibility is polar under the base Brownian motion and the last is
excluded by local invertibility and path uniqueness. These arguments
interpret the estimates on the events in question, without assuming
convergence of every pointwise quantity.

Consequently for two distinct lifts the smaller error in (6) is absorbed
into the first one. Squaring, using the logarithm near 1 and then
expanding \(\log(1+\Delta/(a_2-b))\), gives a nonzero integer \(m\),
possibly random and depending on \(s\), for which
\[
 \Delta=\frac{2\pi m}{k}
      +\frac{i\sigma}{k}\frac{\Delta}{a_2-b}
      +o_{\Pr}(|\Delta|/s).                                          \tag{7}
\]
The integer is even on the same local mark and odd on opposite local
marks, by the unsquared equation. In particular a bounded gap is tested
to order \(o_{\Pr}(1/s)\), and not only modulo an \(o_{\Pr}(1)\) error.

## NSY-02. An unbounded terminal first moment is compulsory

Suppose \(|x_1|\ne |x_2|\). For **every** fixed band and horizontal cap
as above,
\[
        \lim_{s\to\infty}{\bf E}\left|
                \Im(a_1-a_2)(\theta)\right|=+\infty.                 \tag{8}
\]
This also holds on replacing the terminal time by the earlier minimum
of it and any fixed higher positive level \(n_*= \lfloor c_*s\rfloor\),
with \(c_*>0\) independent of \(s\). In particular a bounded first
moment, without any uniform integrability assumption, is already
incompatible with these two macroscopic starting radii.

### Probability of sign changes

Put \(Y=\Im(a_1-a_2)\). Fix \(h_*>0\) small. For each adjacent pair
of disjoint intervals with left endpoints \(h,4h\le h_*\), use the flags
of NSY-01. For \(h_*\) sufficiently small independently of \(h\), the
probability that both flags succeed and that \(Y\) has opposite signs
and magnitude at least
\[
                   q=\frac{1}{3k}\big|\log|x_1/x_2|\big|>0
\]
at the two flags is bounded from below by an absolute positive constant
in the limit \(s\to\infty\), for every such fixed pair.

Here are details. In the first height clock the scaled displacement of
\(a_1/s\) is a standard planar Brownian motion, extended independently
after the band stop. The scaled initial imaginary coordinate tends to
zero. By (1), while its displacement is less than \(r\), the other height
has the same scaled displacement up to \(o_{\Pr}(1)\). Take \(r>0\)
so small that displacements of at most \(2r\) stay strictly in the band
and keep the logarithm in (2) of fixed sign and magnitude \(>2kq\).
A Brownian path up to reaching either imaginary level \(\pm 6h_*\)
has probability tending to one of staying inside this displacement
radius as \(h_*\downarrow0\), by Brownian scaling and finite exit.
Take \(6h_*<H\); for the additional stopping assertion take also
\(5k h_*<c_*\). With this choice (3) forces successful level exits on
that event except with vanishing probability, since otherwise the height
would be stopped before that imaginary level or would violate (3).

At each successful flag the scaled imaginary Brownian position is within
\(o_{\Pr}(1)\) of the appropriate line by (2). Its sign agrees in
probability with the sign at the first hit of the exact pair of lines
\(\pm h_n\). Indeed for each fixed small \(\epsilon>0\), the flag lies
between the first hits in absolute value of \(h_n-\epsilon\) and
\(h_n+\epsilon\), except with probability tending to zero, by (2)–(3).
Starting at the smaller hit, the chance to reach zero before the larger
hit on the same side is \(2\epsilon/(h_n+\epsilon)\). Send \(\epsilon\)
to zero at fixed \(h\). This argument applies with the independent
random levels by conditioning on them for the Brownian comparison.

From the smaller exact line, the probability of exiting on the opposite
side of the larger pair is \((1-h_n/h_{n'})/2\), where \(n'\) is the
larger level. It is at least \((1-5/16)/2\). Choose \(h_*\) small enough
that losses from the displacement restriction are less than \(1/10\)
and use (2). This proves the asserted lower bound, for instance \(1/8\)
as a lower limit. The proof does not require simultaneous success for
an unbounded number of flags.

### Martingale argument

For any two successive flags \(\lambda\le\lambda'\), boundedness at
fixed \(s\) and optional stopping give
\[
 {\bf E}|Y_{\lambda'}|-{\bf E}|Y_\lambda|
 ={\bf E}\{\,|Y_{\lambda'}|-\operatorname{sgn}(Y_\lambda)
                                      Y_{\lambda'}\,\}.
\]
Use \(\operatorname{sgn}0=0\). The integrand is nonnegative and at
least \(2q\) on the preceding sign change event. Use \(m+1\) successive
intervals with left endpoints \(4^{-m}h_*,\ldots,h_*\), where \(m\) is
arbitrary but fixed as \(s\) tends to infinity. Summation and
submartingale monotonicity up to the terminal stop give the lower limit
\(mq/4\). Sending \(m\) to infinity proves (8).

The same reasoning shows that even at a fixed independent random
positive level interval, stopped also at the band, the expectation
diverges: take all the tests below that interval. Yet for such an
interval and on successful flags, (2) bounds \(|Y|\) uniformly outside
an event of vanishing probability. Thus if there are two unequal
macroscopic radii, a rare-event contribution (including possible band
failure) cannot be discarded when taking first moments. The conclusion
uses the signs of the actual unit plane, including its radial factor;
a smooth incident correction changes the test, as in R998.

## NSY-03. Moving an opposite pair of starting radii

If \(x_1=-x_2\ne0\), a sequence of common horizontal starts with
**unequal** limiting radii can be obtained from these starts. Pick a
fixed real \(v\ne0\) small enough that both closed segments
\(x_j+[0,v]\) stay away from zero. Use a fixed band containing the
segments in its interior. In the first height clock there is a fixed
positive probability, for each fixed \(\epsilon>0\), to trace the
segment with error \(<\epsilon s\) and end within that distance of
\(s(x_1+v)\) at time \(s^2\). This is the ordinary positive tube
probability of planar Brownian motion under rescaling. N137 ensures
that except with vanishing probability the second height also travels
the translated segment with error at most \(2\epsilon s+o(s)\), with
neither lift leaving the band or the enclosing imaginary strip.
N135 simultaneously bounds the two full profiles up to each prescribed
fixed scaled outer radius by
\(\exp(C\epsilon s+o_{\Pr}(s))\), using the initial bounds and both
running imaginary records. Choose a successful regular endpoint,
avoiding the polar values for both projections. Take a diagonal sequence
with \(\epsilon\downarrow0\), including successively larger fixed outer
radii in the finite list of estimates. These endpoints meet the N137
initial hypotheses and have limiting starts \(x_1+v,x_2+v\) of unequal
modulus. Therefore (8) applies at these new starts. This changes the
points on the same simultaneous analytic set, never the incident wave,
frequency or physical body.

## NSY-04. Distinct lifts at coinciding macroscopic starts

Suppose \(x_1=x_2=x\ne0\) and the two lifts are distinct. With \(\Delta\)
denoting the difference process, one necessarily has
\[
 \lim_{s\to\infty}{\bf E}\big(
       |\Re\Delta(\theta)|+s|\Im\Delta(\theta)|\big)=+\infty .          \tag{9}
\]
The same conclusion holds with the optional higher level stop of
NSY-02. By (1) the gap is \(o_{\Pr}(s)\) throughout the band. At a
successful flag (7) implies
\[
 \Im\Delta=\frac{\sigma}{k}\Re\frac{\Delta}{a_2-b}
                                +o_{\Pr}(|\Delta|/s).
\]
In particular \(|\Im\Delta|\le C|\Delta|/s\) except with vanishing
probability. The separation in NSY-01 now gives
\(|\Re\Delta|\ge c>0\), and on the small-displacement event of NSY-02,
chosen to keep \(a_2/s\) near \(x\),
\[
 \frac{s\Im\Delta}{\Re\Delta}
       =\frac{\sigma}{k}\Re\frac{s}{a_2-b}+o_{\Pr}(1).
\]
The right side has sign \(\sigma\operatorname{sgn}x\) and magnitude
bounded away from zero except with vanishing probability. For successive
flags of opposite maximizing sign, either \(\Re\Delta\) changes sign or
\(s\Im\Delta\) does, and their absolute values at the second flag are
both bounded below by a positive constant. Add the two martingale
absolute-moment identities of NSY-02 and sum over the same finite lists
of levels. This proves (9) without a bound on the integer in (7).
If \(x_1\ne x_2\), (9) itself is immediate even from the initial real
gap, whereas (8) was a separate bound involving only the imaginary part.

## Remaining obstruction

The two real walls have not supplied any comparable second starting
height at the horizontal lifts of NDS-04. Nor is a bounded first moment
of the terminal imaginary difference a consequence of N137 or N140:
\(o_{\Pr}(s)\) and an \(o_{\Pr}(1)\) error on typical level exits do not
provide it. In particular one cannot use optional stopping to interpolate
the two opposite signs of (2) throughout the strip without first
controlling the exceptional contribution. No outcome on the full N
problem follows here.
