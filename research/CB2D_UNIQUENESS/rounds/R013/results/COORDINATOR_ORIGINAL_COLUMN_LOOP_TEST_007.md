# R013 — an exact original-column loop-area test

2026-10-20. Coordinator author calculation, not an independent review.
This tests one precise proposed inference about B_002's retained area.
It does not construct different equal-data obstacles or run a physical
matching search. All fields below use the same pre-fixed \(k,d\) and
the coefficient-one incident \(p=e^{ikd\cdot x}\).

## 1. The inference being tested

B_002 §4 proves, along a legitimately supplied smooth geometric path,
\[
 \dot f_t(d)-\frac{i}{4\pi}(\dot f_t,f_t)
       =-Q_t,\qquad
 Q_t=\int_{\Gamma_t}h_t|q_t|^2,
 \quad (u,v)=\int_{S^1}u\overline v\,d\theta .
\]
At equal endpoints the retained term is
\[
 \int Q_t\,dt=\frac{i}{4\pi}\int(\dot f_t,f_t)\,dt .
 \tag{1}
\]

The claim tested here is: *the original one-sided coefficient-one
incident wave and equality of endpoint columns alone force the area
integral on the right to vanish*. This is a weaker hypothesis than a
particular monotone-nesting exclusion theorem. The calculation below
does not assert or refute such a monotone theorem.

## 2. An exact two-parameter original family

Let \(D_{a,b}\) be the disk of radius \(a>0\) centered at \(bd\). Denote
the full original far field for the centered disk by \(f_a(\theta)\).
Translation covariance of the actual original forward problem gives
\[
 f_{a,b}(\theta)
   =e^{ikb(1-d\cdot\theta)}f_a(\theta).
 \tag{2}
\]
Indeed \(e^{ikb}U_{a,0}(x-bd)\) has incident part exactly \(p(x)\),
the correct translated full zero wall, and an outgoing scattered
part. Exterior uniqueness and the original far-field convention give
(2). No additional column is observed or asserted equal.

Put
\[
 I(a)=\int_{S^1}(1-d\cdot\theta)|f_a(\theta)|^2\,d\theta,
 \qquad C(a)=\frac{k}{4\pi}I(a).
 \tag{3}
\]
For every \(a>0\), \(C(a)>0\). A nonempty sound-soft disk cannot have
zero original far field: Rellich would give zero scattered field,
contradicting the nonzero \(p\) on its full wall. The smooth nonzero far
field cannot be supported only at the one direction where the weight
in (3) is zero.

Also \(C(a)\to0\) as \(a\downarrow0\), at the same fixed \(k,d\).
This can be checked from the full original disk series already read
in B_002 §8,
\[
 f_a(\theta)=4i\sum_{n\in\mathbb Z}
       \frac{J_n(ka)}{H_n^{(1)}(ka)}
       e^{in(\arg\theta-\arg d)}.
 \tag{4}
\]
The zeroth term is \(O(1/|\log(ka)|)\); the complete sum of nonzero
integer modes is \(O((ka)^2)\) uniformly in angle by the factorial
Bessel estimates in that full proof. Thus \(f_a\to0\) uniformly, proving
the limit in (3). No mode truncation or numerical fitting is used.
In particular, there exist \(0<a_0<a_1\) with \(C(a_0)\ne C(a_1)\):
fix any \(a_1>0\), then use the limit to choose a sufficiently small
\(a_0\). This is an analytic choice, not an optimization.

## 3. Compute the area directly, without an endpoint norm shortcut

From (2), since the translation factor has modulus one,
\[
 (df_{a,b},f_{a,b})
   =(\partial_a f_a,f_a)\,da+ik I(a)\,db.
 \tag{5}
\]
Take the closed rectangular parameter path
\[
 (a_0,0)\to(a_1,0)\to(a_1,B)\to(a_0,B)\to(a_0,0),
 \qquad B>0 .
 \tag{6}
\]
The radius contributions in (5) cancel exactly, with opposite
orientations and the same integrand independent of \(b\). The two
translation contributions give
\[
 \oint (df,f)=ikB\,[I(a_1)-I(a_0)],
 \qquad
 \boxed{\frac{i}{4\pi}\oint(df,f)
       =B\,[C(a_0)-C(a_1)]\ne0.}
 \tag{7}
\]
Both the starting and ending material, and hence its entire original
column, are identical. Equation (7) is therefore a direct exact test
of endpoint equality for the original single plane wave, not the
nonoriginal antipodal-plus-smooth example.

Piecewise smooth time dependence suffices to integrate (5) and (1)
on the four pieces. If globally smooth time dependence is required,
parametrize each side by a smooth monotone function flat to every
order at its endpoints. Their concatenation is smooth in time, has
exactly the same oriented line integrals, and preserves \(a>0\).
A compactly supported smooth ambient extension of each boundary
velocity exists on a common disk containing the family. Thus this is
a legitimate smooth family of original legal obstacles.

## 4. Check the complete actual source form

For translation in direction \(d\), (2) gives
\(\partial_b f(d)=0\) and
\[
 (\partial_b f,f)=ikI(a).
\]
Substituting in B_002's normalized boundary identity yields
\[
 \int_{\Gamma_{a,b}}(d\cdot\nu)|q_{a,b}|^2
       =-\frac{k}{4\pi}I(a)=-C(a).
 \tag{8}
\]
The original normal source transforms by the same constant phase
under translation, so its squared modulus is unchanged in translated
coordinates. For changing radius, the normal speed is one and
\[
 Q^{\mathrm{radius}}(a)
      =\int_{\Gamma_{a,0}}|q_{a,0}|^2
\]
is independent of \(b\). The two radial side integrals cancel.
The two translation side integrals are
\(-BC(a_1)+BC(a_0)\). This reproduces (7) from the complete actual
wall source, including all integer modes and all normal zeros.

This calculation also identifies why a purported exact potential
for the source-work one-form fails: its translation coefficient
\(-C(a)\) varies with radius, whereas its radius coefficient is
translation invariant. The resulting area is a genuine retained
term, not a missing endpoint norm.

## 5. Exact conclusion and limitation

Endpoint equality and the original one-sided incident wave alone do
**not** imply zero smooth-loop area. That particular general inference
has an exact original-input test already within the legal disk family.
The argument uses no auxiliary illumination, no free density, no
physically different matched endpoint pair and no numerical search.

The path (6) contains shrinking and translation; its normal velocity
is not positive everywhere. Consequently it does not exhibit a
strictly increasing path between different original equal-data
obstacles, and it does not refute an as-yet unproved theorem using that
additional geometric hypothesis. On such a hypothetical monotone
path, B_002's source-work formula still demands a particular nonzero
area. An independent restriction incompatible with that area remains
unproved.

Finite original far-field fibers are compatible with (6): the
intermediate columns vary, and the loop ends at the same material.
Finiteness at one fixed column therefore cannot by itself erase this
area. This sharpens the scope of the failed endpoint-area shortcut,
but supplies **zero new distinct-pair exclusions** and closes none of
M, X0, N2, X2 or CB2D. Its present status is an exact coordinator
author diagnostic awaiting any separate check if made load-bearing.
