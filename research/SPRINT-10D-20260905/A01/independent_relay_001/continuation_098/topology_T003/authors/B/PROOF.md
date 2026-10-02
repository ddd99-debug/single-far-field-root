# Exact equatorial sign certificate for the complete K40 sphere field

This is an author-side standalone candidate proof. Its executable component
is `code/equator_certificate.cjs` (V3), with the fresh output
`raw/equator_certificate_v3.jsonl`. No old verdict is a premise.

## 1. Definitions and exact source identities

Set t=kr and K=40. All functions below have real positive arguments.
Write h_l=j_l+i y_l, D_l=(2l-1)!!, with D_0=1. The spherical Bessel
normalization is fixed by

\[
j_0(t)=\frac{\sin t}{t},\quad
j_1(t)=\frac{\sin t}{t^2}-\frac{\cos t}{t},\quad
y_0(t)=-\frac{\cos t}{t},\quad
y_1(t)=-\frac{\cos t}{t^2}-\frac{\sin t}{t},
\]

and f_(l+1)=(2l+1)f_l/t-f_(l-1) for f=j,y. These definitions imply
the differential equation

\[
(t^2 f_l')'=[l(l+1)-t^2]f_l,
\quad j_l y_l'-j_l' y_l=t^{-2},
\quad f_l'=f_{l-1}-(l+1)f_l/t\ (l\ge1),
\]

with j_0'=-j_1 and y_0'=-y_1. For example the Wronskian at l=0 is
verified from sin/cos; the recurrence preserves it. The ODE and derivative
relations follow by differentiating the same recurrence. Thus h_l(t) never
vanishes on the positive real axis.

The following complete special-function identities, for integer l>=0,
are the only external formula content used. They are also obtainable by
induction from the displayed normalization and recurrence:

\[
j_l(t)=t^l\sum_{m=0}^\infty
\frac{(-t^2/2)^m}{m!(2l+2m+1)!!},                                      \tag{1}
\]
\[
h_l(t)=\frac{(-i)^{l+1}e^{it}}t
\sum_{m=0}^l\frac{(l+m)!}{m!(l-m)!}\left(\frac{i}{2t}\right)^m,          \tag{2}
\]
\[
|h_l(t)|^2=\sum_{m=0}^l
\frac{(2m)!(l+m)!}{2^{2m}(m!)^2(l-m)!}\,t^{-2m-2}.                     \tag{3}
\]

Source identifiers: paper_id=`DLMF-Ch10`; theorem_id/equation identifiers
`10.53.1`, `10.49.1/10.49.6`, `10.49.17/10.49.18`; arXiv id not applicable.
The exact NIST pages and equation TeX are downloaded under `downloads/`.
These identities are used only at positive real t and integer l, with
h_l^(1)=j_l+i y_l; no cylindrical-function or incoming-Hankel convention
is substituted. Formula (3) follows by multiplying the finite polynomial
in (2) by its conjugate and collecting terms, equivalently by its order
recurrence. Its last coefficient is D_l^2 and all coefficients are positive.

Useful consequences, derived rather than imported, are

\[
|j_l(t)|\le\frac{t^l}{(2l+1)!!}
  \exp\!\left(\frac{t^2}{2(2l+3)}\right),\quad
|h_l(t)|\le D_l t^{-l-1}e^t,\quad
|h_l(t)|\ge D_l t^{-l-1}.                                           \tag{4}
\]

The first inequality bounds each denominator factor in (1) by 2l+3.
For the second, reverse the sum in (2) about its last term. The relative
absolute coefficient of degree j in t is

\[
\frac{(2t)^j}{j!}\prod_{q=0}^{j-1}\frac{l-q}{2l-q}
\le \frac{t^j}{j!},\qquad 0\le j\le l.
\]

The last inequality in (4) is the last term of (3).

These bounds justify the full series defining U on every compact punctured
annulus. In particular the l-th scattered summand is bounded there by a
fixed constant times

\[
\frac{(2l+1)40^{2l+1}}{(2l+1)!!\,t^{l+1}},
\]

which is summable for any positive lower bound on t. The incident series
is bounded by the first estimate in (4). Radial/angular differentiation
adds at most polynomial factors in l on any slightly smaller compact
annulus, using (2) and the derivative recurrence. Hence convergence holds
with every derivative. This makes every comparison below a comparison of
the complete actual-source continuation; nothing is inferred by exchanging
a limit at t=0 with an infinite sum.

## 2. Exact equatorial decomposition and the signed infinite tail

Define the real standing radial solution

\[
w_l(t)=j_l(t)y_l(40)-j_l(40)y_l(t).
\]

Direct algebra gives j_l(t)-j_l(40)h_l(t)/h_l(40)=i w_l(t)/h_l(40).
For l=2n, P_l(0)=(-1)^n binom(2n,n)/4^n. Set

\[
c_{2n}=\binom{2n}{n}/4^n>0,\qquad
a_l=(2l+1)c_l\frac{y_l(40)}{j_l(40)^2+y_l(40)^2}\quad(l\text{ even}).
\]

Odd orders vanish at the equator, and the two alternating factors for
even orders cancel. Thus, exactly,

\[
\operatorname{Re}U(t,0)=\sum_{l\text{ even}} a_l w_l(t).                \tag{5}
\]

The fresh exact interval execution in Section 6 establishes

\[
-0.051<y_{40}(40)<-0.050,\quad
-0.014<y_{41}(40)-y_{40}(40)<-0.013,\quad
0.022<j_{40}(40)<0.023.                                               \tag{6}
\]

Here (6) is a coarse rational consequence of the much tighter logged
outward intervals, not a floating evaluation. If z_l=-y_l(40), (6) gives
z_41>z_40>0. The recurrence gives, for l>=41,

\[
z_{l+1}=\frac{2l+1}{40}z_l-z_{l-1}
>\left(\frac{2l+1}{40}-1\right)z_l>z_l>0.
\]

Induction proves y_l(40)<0 for every l>=40.

Also w_l(40)=0 and w_l'(40)=-1/1600. For l>=40,
l(l+1)>1600. The derivative gives w_l>0 immediately to the left of 40.
If it had any other zero a in (0,40), multiply
(t^2 w_l')'=[l(l+1)-t^2]w_l by w_l and integrate over [a,40]. This yields

\[
\int_a^{40}t^2(w_l')^2\,dt+
\int_a^{40}[l(l+1)-t^2]w_l^2\,dt=0,
\]

which contradicts the nonzero derivative. Therefore w_l(t)>0 throughout
(0,40), and a_l w_l(t)<0 for every even l>=40.

Put

\[
S(t)=\sum_{l=0,2,\ldots,40}a_lw_l(t),\quad V(t)=tS(t).
\]

The convergent tail in (5) over every even l>=42 is strictly negative.
Consequently

\[
\operatorname{Re}U(t,0)<S(t),\qquad 0<t<40.                            \tag{7}
\]

The remaining finite problem is to prove S(t)<0 on its entire open
interval. This is an upper-bound method, not finite angular truncation
of the source or a search for a small residual.

## 3. Analytic control of the singular endpoint: 0<t<=1/10

For t<=1/10, (4) gives

\[
|j_l(t)|\le2t^l/(2l+1)!!,\qquad |h_l(t)|\le2D_l t^{-l-1}.              \tag{8}
\]

The constants 2 follow from e^x<=1/(1-x) for 0<=x<1.
For l<=38 even, the original complex summand and |j_l(40)/h_l(40)|<=1
give an upper bound on its real part by

\[
(2l+1)\left[2t^l/(2l+1)!!+2D_l t^{-l-1}\right],                       \tag{9}
\]

where c_l<=1 was used. No sign of these low modes is assumed.

Reversing (2) also gives

\[
|h_l(t)+iD_l t^{-l-1}|\le D_l t^{-l-1}(e^{2t}-1).
\]

Indeed the reversed polynomial has constant coefficient 1, absolute
sum <=e^t, and nonconstant absolute sum <=e^t-1; combine this with
|e^(it)-1|<=e^t-1. Since e^(2t)<=1/(1-2t)<=5/4 here,

\[
-y_{40}(t)\ge\tfrac34D_{40}t^{-41}.
\]

By j_40(40)>0 and y_40(40)<0 from (6),

\[
w_{40}(t)\ge\tfrac34j_{40}(40)D_{40}t^{-41}
-2|y_{40}(40)|t^{40}/81!!.
\]

Since a_40<0, multiply this inequality by a_40 and combine with (9).
After multiplication by t^41>0, the resulting upper bound is

\[
\begin{split}
B(t)={}&\sum_{l=0,2,\ldots,38}2(2l+1)
\left[\frac{t^{l+41}}{(2l+1)!!}+D_l t^{40-l}\right]\\
&+\frac{2|a_{40}||y_{40}(40)|t^{81}}{81!!}
-\tfrac34|a_{40}|j_{40}(40)D_{40}.
\end{split}                                                         \tag{10}
\]

All t-dependent coefficients are nonnegative and all their powers are
positive. Thus t^41 S(t)=t^40 V(t)<=B(t)<=B(1/10). In particular the
scaled quantity in (10) is t^41 S, not t^41 V. The exact interval evaluation
in the fresh certificate gives B(1/10)<-10^59 (the upper endpoint is
approximately -2.24197×10^59; the decimal approximation is not needed
for the comparison). Hence S(t)<0 for the entire endpoint interval.
This treats arbitrarily small t without any finite maximum singular
order claim about the full field.

## 4. A real ODE enclosure for a complete finite interval

For each even l<=40 let g_l(t)=t w_l(t). Then

\[
g_l''(t)=A_l(t)g_l(t),\qquad A_l(t)=l(l+1)/t^2-1.                     \tag{11}
\]

Fix a cell [a,b] with 0<a<b, choose any c in [a,b], and take
h>=max(c-a,b-c). Set v=1+41/a. On the whole cell,
|A_l(t)|<=1+1640/a^2<v^2. For a path from c towards either endpoint,
the upper derivative of the norm |g_l'|+v|g_l| is bounded by v times
that norm. The scalar integral inequality (or its iterated exponential
series) therefore gives

\[
|g_l'(t)|\le \bigl(|g_l'(c)|+v|g_l(c)|\bigr)e^{v|t-c|}.
\]

If vh<1, integration and e^(vh)<=1/(1-vh) yield the convenient bound

\[
|g_l(t)-g_l(c)|\le
\frac{h}{1-vh}\bigl(|g_l'(c)|+v|g_l(c)|\bigr).
\]

Consequently the following is a whole-cell upper bound:

\[
V(t)\le V(c)+\frac{h}{1-vh}
\sum_{l=0,2,\ldots,40}|a_l|
\bigl(|g_l'(c)|+v|g_l(c)|\bigr),\qquad t\in[a,b].                     \tag{12}
\]

The certificate evaluates the right-hand side with outward intervals.
Its midpoints are rational grid points; it does not assume that field
values at sample points imply signs between them. A cell is accepted
only if the computed upper endpoint in (12) is strictly negative.

The initial closed interval is [1/10,3999/100]. The V3 execution accepts
1,221 cells after 2,441 visits, with maximum binary subdivision depth 18.
All cell endpoints, centers, radii, center upper bounds and variation
bounds are logged exactly. Their union is the entire initial interval,
with touching endpoints and no gaps. `code/check_coverage.cjs` separately
checks this union, every upper-bound addition, all signs and the explicit
whole-cell center/radius containment. The largest logged upper bound in
(12) is less than -1/10000. Therefore V, and hence S, is strictly negative
throughout [1/10,3999/100].

## 5. Analytic control of the original wall: 3999/100<=t<40

Here use g_l(40)=0 and g_l'(40)=-1/40 exactly. Put
delta=1/100 and v=1+41/(40-delta). Then v delta<1. The same norm estimate
on [40-delta,40] gives

\[
|g_l(t)|\le\frac{\delta}{40(1-v\delta)},\qquad
|g_l'(t)-g_l'(40)|\le
\frac{\delta^2v^2}{40(1-v\delta)}.
\]

Thus if d_0=-(1/40)sum_(l even<=40) a_l,

\[
V'(t)\ge d_0-
\frac{\delta^2v^2}{40(1-v\delta)}
\sum_{l=0,2,\ldots,40}|a_l|.                                         \tag{13}
\]

The exact outward computation gives a lower endpoint greater than
684/1000 for (13). For orientation, d_0 is about 0.716863 and the
subtracted bound is less than 0.032745; these approximations do not
replace the rational interval inequalities. Since V(40)=0 exactly,
V(t)=-integral_t^40 V'(s) ds<0 whenever 40-delta<=t<40.
No evaluation of a zero-over-zero quotient or extrapolation through
the original zero wall is used.

## 6. Exact executable arithmetic and certificate reconstruction

All acceptance arithmetic in `code/equator_certificate.cjs` uses BigInt
integers with scale S_*=10^100. An interval [L,H] represents the closed
real interval [L/S_*,H/S_*]. Additions and subtractions are exact.
For multiplication, take all four integer endpoint products, divide the
minimum downward and maximum upward by S_*. For division, if the
denominator excludes zero, take the minimum of the four quotients with
downward rounding and the maximum with upward rounding after multiplying
the numerator endpoint by S_*. Extremes are attained at endpoints.

`down(a,b)` first makes b positive. BigInt `/` truncates towards zero;
when a<0 and the remainder is nonzero, subtracting 1 therefore gives
floor(a/b). `up(a,b)=-down(-a,b)` gives the ceiling. Thus every operation
contains the exact rational result. The absolute-value operation uses
[0,max(|L|,|H|)], a possibly wider but valid interval. Powers use repeated
interval multiplication. Integer loop counters and output formatting
never enter a floating-point acceptance calculation. All integer loop
products supplied to BigInt are below 2^53, hence represented exactly.

For any positive grid point x<=40, sin x and cos x are enclosed using
their Taylor terms m=0,...,180. The respective term recurrences are

\[
s_{m+1}=-s_m x^2/[(2m+2)(2m+3)],\quad
c_{m+1}=-c_m x^2/[(2m+1)(2m+2)].
\]

Each term and partial sum is enclosed by the operations above. Compute
an upper bound on the first omitted absolute term. All following
absolute term ratios are at most 1600/(361·362)<1/2, so twice that bound
encloses the whole remaining tail. Add the symmetric tail interval to
the partial sum. This accounts for every transcendental remainder and
every arithmetic rounding; sin/cos are not obtained from `Math.sin`
or an unchecked library.

At an exact point x, the initial formulas in Section 1 and the exact
order recurrence enclose j_l(x),y_l(x) through order 41. Recurrence
rounding is retained even where forward j recurrence is poorly
conditioned; no numerical stability assumption is made. At c the code
then evaluates

\[
\begin{split}
w_l(c)&=j_l(c)y_l(40)-j_l(40)y_l(c),\\
w_l'(c)&=j_l'(c)y_l(40)-j_l(40)y_l'(c),\\
g_l(c)&=cw_l(c),\quad g_l'(c)=w_l(c)+cw_l'(c),
\end{split}
\]

using the exact derivative recurrence. Coefficients c_l are enclosed
from c_0=1 and c_l=c_(l-2)(l-1)/l. The denominators of a_l are enclosed
and nonzero; the code fails if any division could include zero.

V3 constructs a cell center on the integer grid by C=floor((L+H)/2)
and radius J=max(C-L,H-C), then uses c=C/S_* and h=J/S_*.
Therefore [a,b] is always contained in [c-h,c+h], even for odd-width
integer cells. The estimate only needs its coefficient bound on [a,b]
and the path from c to a point of that cell; it does not presume a
larger symmetric interval is within [a,b]. Each subdivision uses the
same integer midpoint and creates [L,C] and [C,H], preserving exact
coverage. Depth and visit caps cause failure, never acceptance, if
exhaustiveness is not reached.

Initial V1 used floor half-width without explicitly protecting odd
widths. The root identified that implementation issue. Its code and
output remain preserved. V2 added exact divisibility assertions and
was run separately. V3 uses the stronger construction above and was
executed from scratch. Only V3 is a carrying output here; see
`evidence/REPAIR_DIFF.json` for the exact edits and all version hashes.

From the generation workspace, using the existing Node runtime:

```powershell
node results/c018_topology/T003/authors/B/code/equator_certificate.cjs results/c018_topology/T003/authors/B/raw/reproduction_fresh.jsonl
node results/c018_topology/T003/authors/B/code/check_coverage.cjs results/c018_topology/T003/authors/B/raw/reproduction_fresh.jsonl
```

The output path must be new: `wx` prevents overwriting an earlier
certificate. The first command reconstructs all enclosures from the
fixed source, not from the old log. The second checks ledger coverage
and signs; it is not a substitute for the first command or the
mathematical proof of (10), (12), (13). No packages, network access,
floating special-function calls or model calls are needed to reproduce.

The carrying V3 certificate SHA256 is
`d505e1dfe3af9695e56a9c7c46a3db392fbb979b4de67d0b0dfe8cd88bf72145`.
`CHECKSUMS.sha256` and `BYTE_BINDING.json` bind the remaining files.

## 7. Theorem: actual-source equatorial negativity and wall exclusion

### Statement

For every fixed k>0 and unit vector d, let R=40/k and let U_R be the
complete coefficient-one plane-wave sound-soft sphere field displayed
in `STATEMENT.md`, mathematically continued to R^3 minus {0}. Then
Re U_R(x)<0 whenever d·x=0 and 0<k|x|<40. Consequently no bounded open
E containing 0 with closure(E) compactly contained in B_R can have
U_R=0 on its entire boundary, in particular no smooth embedded ball
interior allowed by T003 can do so.

### Proof

Sections 3, 4 and 5 prove S(t)<0 on overlapping intervals covering
all of (0,40). The signed infinite-tail comparison (7) proves
Re U_R(x)<0 on the entire punctured equatorial disk. This is a property
of the fixed source with every angular order retained.

Choose any unit e perpendicular to d. Since 0 is interior to E, the
ray r e starts in E. Since closure(E) is compactly inside B_R, it must
leave E before r=R. More explicitly, let r_* be the supremum of the
radii a for which r e lies in E for every 0<=r<a. Then 0<r_*<R;
points below r_* approach r_*e from E, and openness would extend the
initial interval if r_*e were in E. Thus r_*e is in boundary(E).
The asserted whole zero boundary would give Re U_R(r_*e)=0, contrary
to strict negativity. This uses only an initial ray segment and does
not assert global star-shapedness or a unique intersection.

The contradiction is within the mathematical continuation on r>0.
It does not identify this continuation with a physical field inside
the original solid. If an E with the required zero wall existed, its
restriction outside E would retain the original incident plane and
outgoing scattered part, so exterior uniqueness would indeed make it
E's actual field; the present theorem excludes precisely that proposed
construction. No general CB/SC uniqueness is concluded. QED.
