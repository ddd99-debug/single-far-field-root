# Exact equatorial sign certificate for the complete K40 sphere field

The mathematical object below includes its exact executable arithmetic. The complete recorded mathematical certificate is preserved by byte-exact text parts under certificates/. No historical correctness label is a premise.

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
The supplied primary-source files are four NIST equation TeX extracts in `sources/`. The complete formulas and conventions actually used are printed and derived here. Downloaded HTML pages remain separate stage provenance; they are not asserted to be present in this frozen packet.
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
the separately preserved stage repair ledger for exact edits and version hashes. This mathematical object uses only the printed V3 code.

Using the existing Node runtime, replace PACKET by this exact submission directory and NEW_REVIEW_OUTPUT.jsonl by a new path under the reviewer-owned directory:

```powershell
node PACKET/code/equator_certificate.cjs NEW_REVIEW_OUTPUT.jsonl
node PACKET/code/check_coverage.cjs NEW_REVIEW_OUTPUT.jsonl
```

The output path must be new: `wx` prevents overwriting an earlier
certificate. The first command reconstructs all enclosures from the
fixed source, not from the old log. The second checks ledger coverage
and signs; it is not a substitute for the first command or the
mathematical proof of (10), (12), (13). No packages, network access,
floating special-function calls or model calls are needed to reproduce.

The carrying V3 certificate SHA256 is
`d505e1dfe3af9695e56a9c7c46a3db392fbb979b4de67d0b0dfe8cd88bf72145`.
`CHECKSUMS.sha256` and `BINDING.json` bind the remaining files.


## 6A. Full source and physical matching derivation

# Source normalization, radiation and exact physical implication

This appendix supplies derivations used to identify the sign-tested field with the specified original response. It introduces no adjustable load, mode or phase. Throughout the physical frequency is k>0; dimensionless radial variables are t=k|x| and K=40.

## The full positive Hankel modulus identity

The finite formula h_l(t)=(-i)^(l+1)e^(it)t^(-1) sum_(m=0)^l (l+m)!/[2^m m!(l-m)!] (i/t)^m follows by induction from h_0=-i e^(it)/t, h_1=-(1+i/t)e^(it)/t and the spherical order recurrence. Its squared modulus is a finite even polynomial in1/t times t^-2: terms with odd total power cancel against their conjugates. Write

    H(t)=j_l(t)^2+y_l(t)^2=sum_(m=0)^l s_m t^(-2m-2), s_0=1.

For any two real solutions of f''+p f'+q f=0, direct differentiation of their squared sum gives

    H'''+3p H''+(p'+4q+2p^2)H'+(2q'+4pq)H=0.

Here p=2/t and q=1-l(l+1)/t^2. Matching the coefficient of t^(-2m-5) yields

    s_(m+1)=[(2m+1)(l-m)(l+m+1)/(2(m+1))] s_m.

Induction from s_0=1 gives

    s_m=(2m)!(l+m)!/[2^(2m)(m!)^2(l-m)!].

All coefficients are nonnegative and s_l=[(2l-1)!!]^2, proving the denominator bound used in every angular tail estimate. This derives the cited DLMF10.49.17--18 identity in the exact real-positive convention, rather than appealing to an asymptotic inverse estimate.

## Coefficient-one plane and the full source

Rodrigues' formula for P_l and l integrations by parts give its Legendre coefficient in exp(it mu):

    (2l+1)/2 integral_(-1)^1 exp(it mu) P_l(mu) dmu
      =(2l+1)(it)^l/[2^(l+1)l!] integral_(-1)^1 exp(it mu)(1-mu^2)^l dmu
      =(2l+1)i^l j_l(t).

For the second equality, expand the exponential and integrate each even monomial; the elementary beta integral (obtainable by integration by parts) yields exactly the j_l power series printed in the proof. The factorial bound proves uniform convergence of the resulting Legendre series for bounded t and |mu|<=1. Thus the incident term is the one plane p=exp(ik d.x) with coefficient one, not a finite angular approximation.

At t=40, every complete radial bracket j_l(t)-j_l(40)h_l(t)/h_l(40) vanishes. The full field therefore has zero trace on the original sphere, with all derivatives justified by compact annular convergence. Its scattered part is

    u^s=-sum_l (2l+1)i^l [j_l(40)/h_l(40)] h_l(t) P_l(mu).

It is outgoing. To check this without a nonuniform large-radius limit, fix t0>0 and write h_l(t)=e^(it)t^-1 times its finite polynomial in1/t. For t>=t0, the absolute polynomial and any fixed number of its derivatives are bounded by their positive coefficient sums evaluated at t0, times polynomial factors in l. Multiplication by |j_l(40)/h_l(40)| leaves a summable factorial majorant from the proof. Dominated convergence yields the usual e^(it)/t far-field expansion uniformly in direction and t(partial_t-i)u^s ->0. The incident field itself is not outgoing, and no outgoing positivity argument is applied to the total field.

The radial ODE and angular Legendre equation give (Delta+k^2)U=0 on punctured space. Standard real-analytic regularity for the constant-coefficient Helmholtz equation, or the locally convergent differentiated series, gives its analytic continuation there. On the exterior of B_(40/k), the zero trace, coefficient-one incidence and outgoing condition identify U as the actual sound-soft sphere response by exterior Dirichlet uniqueness.

## Exactly what a complete inner wall would mean

Let E be a smooth bounded material containing0, compactly contained in the original ball, with connected exterior. If the complete continuation vanishes on all of boundary(E), its restriction to the exterior of E solves the homogeneous Helmholtz equation, has that entire zero material wall, has the same coefficient-one p and the same outgoing scattered remainder. Exterior sound-soft uniqueness identifies it with the actual U_E. No trace or wall is omitted; no free Green load is introduced.

Conversely, if E and the original sphere have equal complex far-field patterns for this same p and k, Rellich's lemma makes their scattered fields equal outside the original ball. Both U_E and the separately defined continuation U solve Helmholtz in the connected exterior of E, which avoids0, so analytic unique continuation gives U_E=U throughout that exterior. Smooth boundary regularity then gives U=0 on boundary(E). These are the ordinary exact uniqueness statements: a radiating Helmholtz solution with zero far field vanishes in the connected exterior, and a solution vanishing on an open set vanishes on its connected domain. They do not supply stability from a small residual.

The equatorial sign proof excludes that entire zero wall. The same conclusion applies to the task's smooth embedded ball interior, whose exterior is connected. Its topology is an assumption on the candidate, not inferred from the sphere's symmetry. The geometric ray contradiction actually needs only a bounded open E containing0 and strictly inside the ball with zero U on its entire boundary. Hence a putative nonspherical or nonstarshaped wall cannot evade the obstruction.

This is a source-specific exclusion, not a general uniqueness theorem for CB or SC. The pole-order argument, old exposed-wall C033 theorem, old C096 contact theorem, C095 realization/inverse/degree, a simple shell spectrum, and any uniform inverse are not used in this carrying mechanism.


## 6B. Complete exact certificate source

The code below is byte-bound to code/equator_certificate.cjs, SHA256 bba3ec2e3a693a2a08e677e01343554c576df046f310c14f43c98bf555da7045. Every acceptance operation is an outward BigInt enclosure. It must be read together with the analytic inequalities above.

```javascript
// Exact outward fixed-point interval certificate for a finite upper bound
// on the COMPLETE K=40 equatorial real field. No external packages.
// All arithmetic used for acceptance is BigInt; Number only counts loops.
'use strict';
const fs=require('fs');
const DIGITS=100,S=10n**BigInt(DIGITS),N=40,M=180;
const down=(a,b)=>{if(b<0n){a=-a;b=-b;}let q=a/b;if(a<0n&&a%b)q--;return q;};
const up=(a,b)=>-down(-a,b), min=a=>a.reduce((x,y)=>x<y?x:y),max=a=>a.reduce((x,y)=>x>y?x:y);
const I=n=>[BigInt(n)*S,BigInt(n)*S], Z=I(0),ONE=I(1);
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>{const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [down(min(p),S),up(max(p),S)];};
const div=(a,b)=>{if(b[0]<=0n&&b[1]>=0n)throw Error('division through zero');const p=[ [a[0]*S,b[0]],[a[0]*S,b[1]],[a[1]*S,b[0]],[a[1]*S,b[1]] ];return [min(p.map(([x,y])=>down(x,y))),max(p.map(([x,y])=>up(x,y)))];};
const imul=(a,n)=>mul(a,I(n)),idiv=(a,n)=>div(a,I(n)),rat=(n,d)=>div(I(n),I(d));
const abs=a=>[0n,max([a[0]<0n?-a[0]:a[0],a[1]<0n?-a[1]:a[1]])];
const mag=a=>abs(a)[1],point=x=>[x,x];
const pow=(a,n)=>{let b=ONE;while(n){if(n%2)b=mul(b,a);a=mul(a,a);n=Math.floor(n/2);}return b;};
const format=a=>{let v=a.toString(),s='';if(v[0]==='-'){s='-';v=v.slice(1);}v=v.padStart(DIGITS+1,'0');return s+v.slice(0,-DIGITS)+'.'+v.slice(-DIGITS);};
const dump=a=>a.map(format);
function trig(x){ // Taylor terms through m=M; rigorous geometric tail.
 let st=x,ct=ONE,s=x,c=ONE,xx=mul(x,x);
 for(let m=1;m<=M;m++){ct=neg(idiv(mul(ct,xx),(2*m-1)*(2*m)));st=neg(idiv(mul(st,xx),2*m*(2*m+1)));c=add(c,ct);s=add(s,st);}
 const nc=idiv(mul(abs(ct),xx),(2*M+1)*(2*M+2));
 const ns=idiv(mul(abs(st),xx),(2*M+2)*(2*M+3));
 // For |x|<=40 all subsequent absolute term ratios <=1600/(361*362)<1/2.
 if(mag(x)>40n*S)throw Error('trig range');
 const ec=2n*mag(nc),es=2n*mag(ns);
 return {s:add(s,[-es,es]),c:add(c,[-ec,ec])};
}
function bessel(x,n=N+1){const {s,c}=trig(x),xx=mul(x,x);
 const j=[div(s,x),sub(div(s,xx),div(c,x))],y=[neg(div(c,x)),neg(add(div(c,xx),div(s,x)))];
 for(let l=2;l<=n;l++){j[l]=sub(div(imul(j[l-1],2*l-1),x),j[l-2]);y[l]=sub(div(imul(y[l-1],2*l-1),x),y[l-2]);}
 return {j,y};
}
const K=I(40),B=bessel(K),C=[],a=[],den=[];
let cc=ONE;
for(let l=0;l<=N;l+=2){if(l)cc=idiv(imul(cc,l-1),l);C[l]=cc;den[l]=add(mul(B.j[l],B.j[l]),mul(B.y[l],B.y[l]));a[l]=div(mul(imul(cc,2*l+1),B.y[l]),den[l]);}
const sumAbsA=a.filter(Boolean).reduce((v,q)=>add(v,abs(q)),Z);
function finite(c){const T=bessel(c);let V=Z,items=[];
 for(let l=0;l<=N;l+=2){const w=sub(mul(T.j[l],B.y[l]),mul(B.j[l],T.y[l]));
 const jp=l?sub(T.j[l-1],div(imul(T.j[l],l+1),c)):neg(T.j[1]);
 const yp=l?sub(T.y[l-1],div(imul(T.y[l],l+1),c)):neg(T.y[1]);
 const wp=sub(mul(jp,B.y[l]),mul(B.j[l],yp));
 const g=mul(c,w),gp=add(w,mul(c,wp));V=add(V,mul(a[l],g));items.push({l,g,gp});}
 return {V,items};
}
function cell(lo,hi){
 const c0=(lo+hi)/2n,h0=max([c0-lo,hi-c0]);
 const c=point(c0),h=point(h0),v=add(ONE,div(I(N+1),point(lo))),vh=mul(v,h);
 if(vh[1]>=S)return null;
 const f=finite(c);let bound=Z;
 for(const q of f.items)bound=add(bound,mul(abs(a[q.l]),add(abs(q.gp),mul(v,abs(q.g)))));
 const error=div(mul(h,bound),sub(ONE,vh)),upper=f.V[1]+error[1];
 return {ok:upper<0n,upper,center_upper:f.V[1],error:error[1],c:c0,h:h0};
}
const logPath=process.argv[2]||'results/c018_topology/T003/authors/B/raw/equator_certificate_v3.jsonl';
const fd=fs.openSync(logPath,'wx');const log=o=>fs.writeSync(fd,JSON.stringify(o)+'\n');
function assert(b,message,data={}){log({check:message,pass:!!b,...data});if(!b)throw Error(message);}
log({type:'exact_interval_certificate',utc:new Date().toISOString(),digits:DIGITS,angular_upper_bound_N:N,trig_terms:M,scale:S.toString(),all_acceptance_arithmetic:'BigInt directed rational fixed-point intervals'});
log({type:'source_coefficients',K:dump(K),coefficients:a.map((value,l)=>value?{l,interval:dump(value)}:null).filter(Boolean)});
assert(B.y[40][1]<0n,'y40 negative',{interval:dump(B.y[40])});
assert(sub(B.y[41],B.y[40])[1]<0n,'y41 less than y40',{interval:dump(sub(B.y[41],B.y[40]))});
assert(B.j[40][0]>0n,'j40 positive',{interval:dump(B.j[40])});
// Small endpoint t in (0,1/10]. Bound t^41 times the finite upper sum.
const eps=rat(1,10);let df=1n,dfac=[];for(let l=0;l<=41;l++){if(l)df*=BigInt(2*l-1);dfac[l]=df;}
let small=Z;
for(let l=0;l<=38;l+=2){let regular=idiv(imul(pow(eps,l+41),2*(2*l+1)),dfac[l+1]);let singular=imul(pow(eps,40-l),2n*BigInt(2*l+1)*dfac[l]);small=add(small,add(regular,singular));}
small=add(small,div(mul(mul(imul(abs(a[40]),2),abs(B.y[40])),pow(eps,81)),I(dfac[41])));
const negative=mul(mul(mul(rat(3,4),neg(a[40])),B.j[40]),I(dfac[40]));
assert(sub(small,negative)[1]<0n,'small endpoint upper bound negative',{epsilon:dump(eps),scaled_upper:dump(sub(small,negative))});
// Outer endpoint, derivative V'>0 on [40-delta,40].
const delta=rat(1,100),lower=sub(K,delta),v=add(ONE,div(I(N+1),lower));
const d0=neg(div(a.filter(Boolean).reduce(add,Z),K));
assert(mul(v,delta)[1]<S,'outer majorant denominator positive');
const derr=div(mul(mul(sumAbsA,pow(delta,2)),pow(v,2)),mul(K,sub(ONE,mul(v,delta))));
assert(sub(d0,derr)[0]>0n,'outer endpoint derivative positive',{delta:dump(delta),derivative_lower:dump(sub(d0,derr)),d0:dump(d0),error:dump(derr)});
// Exhaustive finite subdivision, no sampling inference. All cells are enclosures.
let accepted=0,visited=0,maxDepth=0;const stack=[[eps[0],lower[1],0]];
while(stack.length){const [lo,hi,depth]=stack.pop();if(++visited>200000)throw Error('finite cell budget exceeded');maxDepth=Math.max(maxDepth,depth);const q=cell(lo,hi);
 if(q&&q.ok){accepted++;log({cell:accepted,lo:format(lo),hi:format(hi),center:format(q.c),radius:format(q.h),upper:format(q.upper),center_upper:format(q.center_upper),variation_bound:format(q.error),depth});}
 else {if(depth>=32||hi-lo<4n)throw Error('unresolved cell '+format(lo)+' '+format(hi));const mid=(lo+hi)/2n;stack.push([mid,hi,depth+1],[lo,mid,depth+1]);}
 if(visited%2000===0)console.log(JSON.stringify({progress:true,visited,accepted,pending:stack.length,maxDepth}));
}
log({finished:true,utc:new Date().toISOString(),accepted,visited,maxDepth,coverage:['0<t<=1/10 analytic inequality','1/10<=t<=3999/100 exact interval cells','3999/100<=t<40 derivative inequality'],conclusion:'Re U_40(t,0)<0 for every 0<t<40, conditional on proof of signed infinite tail and stated enclosure lemmas'});fs.closeSync(fd);console.log(JSON.stringify({finished:true,accepted,visited,maxDepth,logPath}));
```

## 6C. Complete interval-cover checker

This checker verifies ledger coverage and signs; it does not replace the arithmetic executable or the analytical argument.

```javascript
// Independent ledger-level validation of the interval cover and asserted signs.
// Does not replace the arithmetic/theorem audit of equator_certificate.cjs.
'use strict';const fs=require('fs'),crypto=require('crypto');
const file=process.argv[2]||'results/c018_topology/T003/authors/B/raw/equator_certificate_v3.jsonl';
const bytes=fs.readFileSync(file),rows=bytes.toString('utf8').trim().split(/\r?\n/).map(JSON.parse),digits=rows[0].digits,S=10n**BigInt(digits);
function parse(s){let neg=s[0]==='-';if(neg)s=s.slice(1);let [whole,frac='']=s.split('.');if(frac.length!==digits)throw Error('noncanonical decimal');let n=BigInt(whole)*S+BigInt(frac);return neg?-n:n;}
let end=S/10n,n=0,maxUpper=null,maxDepth=0;
const names=['y40 negative','y41 less than y40','j40 positive','small endpoint upper bound negative','outer majorant denominator positive','outer endpoint derivative positive'];
for(const name of names){let r=rows.find(r=>r.check===name);if(!r||r.pass!==true)throw Error('missing/failed '+name);}
for(const r of rows){if(!r.cell)continue;n++;if(r.cell!==n)throw Error('cell ordering');const lo=parse(r.lo),hi=parse(r.hi),u=parse(r.upper),cu=parse(r.center_upper),e=parse(r.variation_bound);
 if(lo!==end||hi<=lo)throw Error('gap, overlap or inverted cell');if(u>=0n||e<0n||u!==cu+e)throw Error('bad sign or upper-bound addition');const c=parse(r.center),h=parse(r.radius);if(c<lo||c>hi||h<0n||c-h>lo||c+h<hi)throw Error('whole-cell coverage failure');const expected=(c-lo>hi-c)?c-lo:hi-c;if(h!==expected||c!==(lo+hi)/2n)throw Error('wrong midpoint/radius construction');end=hi;if(maxUpper===null||u>maxUpper)maxUpper=u;maxDepth=Math.max(maxDepth,r.depth);}
if(end!==3999n*S/100n)throw Error('wrong right endpoint');const last=rows.at(-1);if(last.finished!==true||last.accepted!==n||last.maxDepth!==maxDepth)throw Error('inconsistent completion');
console.log(JSON.stringify({check:'interval_cover_and_sign_ledger',pass:true,cells:n,coverage:'[1/10,3999/100]',maxDepth,largest_upper_scaled_integer:maxUpper.toString(),scale:S.toString(),certificate_sha256:crypto.createHash('sha256').update(bytes).digest('hex'),limits:'Checks exact ledger coverage/sign/addition only; mathematical enclosures require the accompanying proof and certificate code.'}));
```

## 7. Theorem: complete fixed-source exclusion

### Statement

# K40 equatorial negativity and exclusion of an enclosing inner zero wall



Fix any real k>0 and unit vector d in R^3. Keep the coefficient-one incident
plane p(x)=exp(ik d·x), put R=40/k, and use the complete actual sound-soft
sphere response, continued mathematically to R^3 minus {0}:

\[
U_R(x)=\sum_{\ell=0}^{\infty}(2\ell+1)i^\ell
\left[j_\ell(k|x|)-\frac{j_\ell(40)}{h_\ell^{(1)}(40)}
h_\ell^{(1)}(k|x|)\right]P_\ell\!\left(\frac{d\cdot x}{|x|}\right).
\]

Here j_l and y_l are the standard real spherical Bessel functions,
h_l^(1)=j_l+i y_l, and P_l(1)=1. No angular order is discarded.

**Theorem.** For every x with d·x=0 and 0<k|x|<40,

\[
\operatorname{Re}U_R(x)<0.
\]

Consequently there is no bounded open set E with 0 in E and
closure(E) compactly contained in B_R(0) for which U_R vanishes on all
of boundary(E). In particular there is no smooth embedded ball interior
with the inner common zero wall specified in T003. This conclusion allows
nonspherical and nonstarshaped E; the ray argument does not require
axisymmetry or boundary regularity.

The quantitative proof uses an exact interval certificate for a finite
**upper bound** on the real field, together with a proof that all omitted
even orders have negative real contribution. It is not a truncated-field
zero test. The center and r=R endpoints are controlled analytically.

For every smooth bounded material E as above with connected exterior, its actual sound-soft far field for this same p and k therefore differs from that of B_R. This physical conclusion is an exact equality exclusion, not a stability estimate.

Scope: this excludes the fixed K=40 centered-sphere seed. It does not
prove general CB or SC uniqueness, and does not change the original
incident direction, amplitude, phase, wavenumber, or far-field data.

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

For the stated smooth connected-exterior physical corollary, equality of far fields would force the entire continued field to have zero trace on boundary(E), by Section6A. The proved ray contradiction excludes this.
