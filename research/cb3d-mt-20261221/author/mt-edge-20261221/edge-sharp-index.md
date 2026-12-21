# Guide to the true-mirror author notes on critical tails and full seams

These files are original mathematical author notes in the native task **cb3d/mt-edge-20261221**. They are not an independent review, and no note here decides the unrestricted matching problem. The original three-dimensional experiment uses a coefficient-one plane, one fixed frequency, sound-soft complete smooth walls, their connected own exteriors and complete complex far fields. In particular no local model or analytic comparison field is asserted to supply a global illumination.

## A. Full-pressure circular seam

The most useful files for the later profile construction are **four**, **log**, **moving**, and **logrange**. All shortened names in this guide denote `edge-sharp-<name>.md` in this directory. The numbering within each file is local.

1. **four** §1 gives a real fourth-order equation on the two own fluids near an actual match, including hidden arms. §§2–4 give the meridian Riemann kernel, the pair of Schwarz-function identifications and the unequal angular potentials. For a flat first variation in the **analytic reference** sector all nonconstant angular displacements vanish. This is a linearization theorem only. Its proof does not need a path of matches. The nonlinear files use the kernel identity from §2.
2. **log** treats the true domain, including the hidden side. It allows arbitrary smooth perturbations bounded on each fixed derivative by $\exp(-d_0\log^2|s|)$ times separate polynomial factors. Assuming all true seam jets agree with the comparison $\mathcal T=e^{i\theta}V/\sqrt\rho$ and an actual match, each fixed nonzero angular frequency on the positive side has to be smaller than that rate times every power. The proof extends smooth fields only in the boundary gaps and controls the residuals. The jump in the two half-disks is the actual difference of the two coupled angular trace coefficients. Its input from **four** is the construction of §2 and the Schwarz coordinates. 
3. **moving** eliminates any prescribed flatness rate, including any weighted bounds on derivatives of the graph. It works with the analytic zero-curvature meridian reference such as (AR3a). In (V2) let $M_N$ be the two-sided maximum of $|H|/|s|^N$ and $R_N=M_N^{-\eta/N}$ for $1/2<\eta<1$. Then (V3) requires $|H_n(s)|\le C_L M_N s^{N+L}$ simultaneously for $0<s\le cR_N$ and $0<|n|\le c/R_N$, for every fixed $L$ and large $N$. This uses **log** §§2–5 for the constructions, **four** §2 and the physical normal-sector argument of **smooth** §2, itself from **sparse** §3 after (A6). Nonvanishing of the positive-side germ is required. It follows for the connected single seam and nonzero winding by **pole** §4. There is no such assumption needed for the identically zero graph to obey the inequalities formally.
4. **logrange** uses the actual elliptic equation at the primary wall to keep the logarithmic-square coefficient of the height in a real-fluid field estimate. This widens the window under (L1) to $|n|s\le c\sqrt{\log(1/s)}$. It uses **four** §2, **log** §§2–5 and the coupled notation (V7) of **moving** §3. The proof in **logrange** §§1–3 is separate from (V3). §§4–5 test moving high spectra invisible to the fixed-frequency test. The first profile there requires the modified weight of §5. Using (L1) unchanged for it would be unjustified.
5. **checks** §2 constructs a local even Helmholtz solution with all the comparison jets and both true local zero sheets changed by a nonzero flat amount. The displacement is rotational, so it tests the missing mean of the angular conclusion. Its single angular character contradicts the prescribed incident term if continued to the whole physical exterior. It is not a legal global example.

The comparison, analytic charts, finite profile basis and smoothing formulas (AR3a),(AR4),(AR13),(AR21),(AR24) are in **../mt-20261221/airy-collar.md**, **airy-return.md**, **airy-glue.md**. The elementary normalization in **four** uses $\rho e^{i\theta}=z+iy$, with polar axis $x$ and mirror changing $x$. All-order comparison is a strictly stronger premise than any one of the finite-order calibrations of those files.

## B. Which actual shapes are tested

* **arc** §1 gives an elementary exclusion using a single analytic curve on a connected exposed face lying beyond a supporting plane of its seam. §§2–4 show how this reaches the actual heat profiles of the full-seam receivers in **../mt-cost-20261221/**, including **cost12-symbol.md** and **cost12-real.md**. This does not require a formal-to-actual step for the chosen meridian curve.
* **band** §§1–3 separate a true lower cutoff, a rate of flat contact, and a general smooth flat perturbation. **pole** §§1–3,5 additionally exclude a finite angular spectrum on each positive slice under the meridian continuation hypotheses, even when each fixed coefficient lacks an open gap. The analytic coordinate extension in **pole** §5 is needed there. For a true zero interval in each frequency **band** needs only a local chart.
* **smooth** §§2–5 exclude the finite dilation dictionary even after averaging the entire embedding by (S3) at any fixed positive exponent, with no additional term. It needs the nonvanishing true pressure slope. For the rotational-patch conclusion, **pole** §4 gives the short obstruction when that slope winds. An alternative without winding uses HT **../ht-20261220/one-patch.md**, §2 nonaxial part and the sufficient direction of the original R193 on the smooth realizer, as detailed in **smooth** §1. These two terminal options are separate. The auxiliary envelope is not treated as a smooth obstacle.
* **addon** covers the concrete free term of (AR24) with its logarithmic multiplier and a projected angular mode. It needs (T1), which can be imposed when choosing the profiles without changing any of the finite duality equations. Its proof uses **smooth** §§2,4 and **log**, not a preassigned discrepancy on a plate. Arbitrary smooth flat extra terms are not covered.
* **closed** uses **sparse** §§2–4 and **arc** to treat formal heat expansions with unknown tangential coefficients on a closed analytic seam, including the periodic differential equation and exceptional spectral parameters. **heat** is the related infinite-curve version with local input series. These are statements under the specified one-point remainder and structural hypotheses, not under unrestricted smooth contact.

## C. Earlier local and exterior constraints

* **sparse** proves the physical infinite-rank exclusion away from a zero-density set of transverse degrees when the formal seam follows an unbounded analytic curve and the single-point remainder (A2) holds. §§2–4 supply the actual normal sector, including multiple leading roots. **checks** §1 supplies the divergent critical graph example mentioned at the end of **sparse**.
* **rays** and **columns** give density and independence obstructions for orders of actual phases in escaping directions. **rays** uses the indicated HT **spectrum-germ.md** constructions. Their conclusion is about total or scattered fields and specified derivative combinations, not a generic nonvanishing of the mirror derivative on the visible patch.
* **escape**, **resonance**, **scale** address the infinite high rows of **../mt-20261221/sharp-close.md** and **sharp-high.md**. They use **../mt-spectrum-20261221/sp7-exact-sharp.md**, §§2–5. The analytic-ball argument requires the regular germ to exist in a larger ball than the support being tested, and the exterior contradiction requires the stated continuation and trace assumptions. The scale computation uses **../mt-cost-20261221/cost9-start.md**, **cost9-ring.md**, **cost9-close.md**. None of these notes identifies a wholly unrestricted smooth true field with an analytic error representative.

## D. Open issue

The two-sided maximum in (V2) need not be attained on the exposed side, and (V3) leaves both an angular mean and higher frequencies. Even (W1) has a restricted range and the extra rate (L1). The first missing implication for this approach is a bound on the remaining physical displacements or fields strong enough to force an actual rotational patch or an equivalent global contradiction. In particular no bound on a fixed number of pressure derivatives supplies all the physical comparison jets. There has been no independent review submission from this author.

## SHA-256 of the original notes

~~~text
ba588b17e5c00550d06e740d18055237e13ae68df3ea14a7c30eb2153e0c7601  edge-sharp-addon.md
9a9bb22a309163c0cea20629f0d7d7ef168c6b0fec24be9aa49c6e3241f6ee6d  edge-sharp-arc.md
0b948f1cb9f7f6828ca95f5b6c9887903f3774be3d31890a210f1ec4c300076d  edge-sharp-band.md
e9bcf554bbe825a40166d40b6dfb459e96d2fda7455ba84e91e46d72bb9295fa  edge-sharp-checks.md
b5790570e2c1e5fe7f167c589e2cb9dd22166eecd361f9632dd6966d795e3d34  edge-sharp-closed.md
9356966d88f7d3e4202dd63eab195cd657a613531e85aa2803f04c95930435f1  edge-sharp-columns.md
2d808d7c9f83396d8aa85c7dadd4267885831eef41e50fa8d5581b93952a4ff1  edge-sharp-escape.md
7ccf6c7cc9899317cedcd6919db279d8d86b01c9c0c90725251197ae49112aea  edge-sharp-four.md
ff0997457a31c2c2a3abef4b1d9b50e2fd32ee33a9431b1ad25b81e42e7fa8c0  edge-sharp-heat.md
13f246a026326ff6439116a6c5aa0a99a5f20844cbc38329d4c7b02063b36a18  edge-sharp-log.md
66a651d7d62c1808a8c0fee2f4f32e0cd1447d82b442350896e0152e0942bc85  edge-sharp-logrange.md
8a9024316f4bdd6cb9ad3a0ca09e18c49ac453235b6d4c8bc34606fe2ddf471d  edge-sharp-moving.md
3f82fdba010e61f08f220209983bab771d759aa8a68b3818ebfa2480f812c863  edge-sharp-pole.md
d3c845576a2bd229cce527e938c0754c66f88ff259e12559c82d8f2897141c40  edge-sharp-rays.md
14885af3a0731eec3f648be5393c2fe694eb0d292283f1fdaab4c5efaef6564b  edge-sharp-resonance.md
971f61d3711a4bdb08d4a65a7810bd66e7073d92bff487a497497c1fccf92e48  edge-sharp-scale.md
5473400dd36cbd3f9a85010d16e2bf7a432c4da1bfe56f6934dd19648ae2c8c2  edge-sharp-smooth.md
d28fb52acdfbfdf1db46be2ffd366e5ad0fec658e8b3d2d7500aca0899467ece  edge-sharp-sparse.md
~~~
