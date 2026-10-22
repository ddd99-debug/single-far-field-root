# max15 timely interior-flux derivation

2026-10-11, same stage20261011T061631Z. AUTHOR / UNVERIFIED.
No fact_submit authorization or call. This file preserves the working
argument before the complete statement and audit.

The current route is stronger than the rank-two chart calculation and
does not assume its charts cover the nodal set. Let U be the ACTUAL
analytic Helmholtz field on a compact interior cube, let
v_h=-integral_Gamma- h(y)q(y)P(X,y)dS_y, and put omega=U/|U| off Z={U=0}.

Writing U=u+iw and S=u^2+w^2, its normalized components satisfy

 partial_i omega_1=-w(u partial_i w-w partial_i u)/S^(3/2),
 partial_i omega_2= u(u partial_i w-w partial_i u)/S^(3/2).

For each derivative, its positive and negative numerator sets in a
fixed compactly contained open cube are relatively compact semianalytic
sets. Bierstone--Milman (1988), Theorem3.14, bounds the numbers of
connected components of every coordinate-line fiber uniformly. Each
such component is an interval on which omega_j is monotone, and its
variation is at most2. Fubini therefore gives integral|grad omega|<infinity.
This is the classical derivative off Z, not a claim omega belongs to W1,1
through a real nodal sheet. The original theorem, its definitions and
proof were read; no theorem-name inference is being used.

The complete variation vector has the denominator-free expression

 V_f=f(omega)W_h
       +f'(omega) Im(v_h bar omega) Im(bar omega grad U),
 W_h=Im(bar U grad v_h-v_h grad bar U).

Hence |V_f|<=C_f(|U||grad v_h|+|v_h||grad U|), and on the fixed
interior cube |grad V_f|<=C_f ||h||_L2(1+|grad omega|).
In particular its off-zero divergence ell_f is integrable uniformly
on the actual source ball, with a fixed integrable dominating function.

A compatible analytic stratification of Z and Zcrit={U=0,grad U=0}
comes from original BM Proposition2.10/Corollary2.11. Z has dimension
at most2. Zcrit cannot have a two-dimensional analytic stratum:
U and its normal derivative would vanish there, and the analytic Fermi
Helmholtz Taylor recursion would kill all normal jets and then U itself.
Thus all two-dimensional strata are regular real sheets; their
complement is a relatively closed finite union of strata of dimension
at most1 and has H^2 measure zero.

Local H^2 finiteness of the sheets can be proved with the SAME BM3.14:
split regular scalar nodal patches among coordinate projections where
the appropriate unit normal component has modulus at least1/sqrt(3).
The analytic projection has uniformly bounded discrete fibers.
Change of variables on its local graph pieces bounds sheet area by
sqrt(3) times that fiber bound times projected area. Six choices
(Re/Im U and one of three coordinate directions) cover the regular
complex-zero sheets.

For a compact H^2-zero exceptional set, finite ball covers with
sum r_j^2 arbitrarily small give a smooth cutoff eta with
integral|grad eta| arbitrarily small and support shrinking to the set.
The boundedness of V_f then removes all exceptional-set flux. This
uses integrated capacity, not just the fact that V_f tends to zero
at a critical zero.

The proposed resulting distribution is

 div V_f=1_{U!=0} ell_f dX
   +[f(arg a)-f(arg a+pi)] [-Im(v_h bar a)] dH^2|R,

where R is the regular real-sheet part and a=partial_n U for any
local unit normal. The product is invariant when n is reversed.
The source coefficient is exactly

 -Im(v_h bar a)=integral_Gamma- h(y)Im[q(y)P(X,y)bar a]dS_y.

For one component C the weight is instead
iota_C^+ f(arg a)-iota_C^- f(arg a+pi), with both side memberships
retained. No finite global component count or wall control is used.
The remaining work is to assemble all local-to-global steps carefully,
write the uniform source-ball epsilon limit, and audit the measure,
orientation and source-domain statements. Nothing here claims the
remaining real-sheet source moment vanishes on Hcal_0, and no
equal-data path or general N/X/CB/SC exclusion follows.

Original external source:
Edward Bierstone and Pierre D. Milman, Semianalytic and subanalytic sets,
Publ. Math. IHES67 (1988),5--42, DOI10.1007/BF02699126.
Original PDF: https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf .
Local original PDF and one text extraction are in this worker's downloads.
BM3.14 printedp21; BM2.10/2.11 printedp14. Matlas grounded the fiber
statement as2110.02397 Proposition3.9 and the stratification statement
as math/0608300 Theorem3.1; neither secondary paper is a carrying premise.
