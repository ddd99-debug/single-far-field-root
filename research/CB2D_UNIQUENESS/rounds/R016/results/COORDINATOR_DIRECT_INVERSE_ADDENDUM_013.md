# Direct quadratic derivation of the same continuous inverse budget

2026-10-21, original R016 activation. COORDINATOR AUTHOR_RESEARCH. This new addendum leaves notes 009/010 unchanged and is not yet independently reviewed. It avoids reliance on the extracted square-root layout of the printed CW--Monk Theorem 4.3. It does not assert a typo in that paper or preempt R004's inspection of its printed formulas. R004's first report was frozen at 03:38:21Z before this addendum; this addendum was not among its original supplied inputs.

All geometry and operators are exactly those of note 009. Let A=.5I+K'-iV with k=eta=1 and use the ORIGINAL outward material normal. If A phi=r and u=S phi is the full single-layer potential, its interior trace satisfies n_- - i u=r, while phi=n_- - n_+. Denote g=||r||_2. Imaginary interior Green gives Im integral conjugate(u)n_-=0, hence ||u||_2<=g and ||n_-||_2<=g. The stronger sum-of-squares identity is available but is not needed below.

The two full interior/exterior Rellich estimates in CW--Monk Section 4, proof of Lemma 4.5, equations (4.24)--(4.25), before the subsequent applications of Young's inequality, give for T=||grad_T u||_2/g and N=||n_+||_2/g when g>0:

    delta_- T^2 <= 2 delta_+ +2 delta_* T,
    delta_- N^2 <= delta_+ T^2 +(1+2 R0+2 delta_* T)N.   (1)

The exterior estimate includes the entire outgoing flux at infinity, via their radiation estimate and the exterior imaginary Green identity; no interior resonant mode is omitted. Smoothness of the present analytic boundary permits their regularity/limit argument. g=0 is handled by the already established exact continuous injectivity. These are continuous L2 arclength inequalities, not discrete matrix estimates.

Using note 009's uniform exact geometry bounds delta_->4.6, delta_+<8.621, delta_*<4.85 and R0<8.621, the first quadratic in (1) implies T<3.26, since

    4.6*(3.26)^2-9.7*3.26-2*8.621=.02296>0.

The quadratic has only one positive root, so no separate monotonicity assumption on T is needed. Insert that bound into the second inequality. Its positive root is below 12.5 because

    4.6*(12.5)^2
      -(1+2*8.621+9.7*3.26)*12.5
      -8.621*(3.26)^2=3.8294604>0.

Thus ||phi||_2<=||n_-||_2+||n_+||_2<13.5||r||_2<14||r||_2. The same full inverse budget used in note 010 follows directly. This derivation uses the undoubled spatial potential, so g=r rather than an untracked factor-two right-hand side. It avoids treating extracted formula typography as an independently checked inequality.

The two displayed scalar differences are checked exactly in COORDINATOR_DIRECT_INVERSE_ADDENDUM_013.json. This supporting standard estimate does not pay a continuous residual, certify a source zero, provide an original counterpair or establish any general branch. Any discrepancy found by R004 in note 009 or its printed external source must still be recorded and not erased by this alternative derivation.
