# A004 — short seed diagnostic; not the role's main result

Ancestry: C095 complete radial/real inverse; C101 author-A GEOMETRY_VS_GAUGE_COST (read through the C107 bound original) already gave a source-independent nonzero seed geometry-cost witness. C104's actual-source radiative cost test is also prior. This sharpened two-row calculation is only a diagnostic. It gives no upper bound, new state or continuation obstruction.

For u in [.08,.09], let h be the actual full seed inner normal velocity for the fixed-label augmented family. Write B_l=b^l/(2l-1)!!. For l>=32 the alternating regular series and full outgoing radial bound give

    (3/5)B_l < (2l+1)j_l(b) <= B_l,
    |(2l+1)E_l j_l(a)| <=12 qbar^(2l+1)B_l <10^-40 B_l.

In shifted rows n=32,33, the four P3 inputs are n,n+2,n+4,n+6. Their latter three B amplitudes sum to <B_n/87; M_(n+3,n)>=5/16. Hence their alternating REAL sum S_n exceeds (1/2)M_(n+3,n)B_n. The dominant phase factors are -u sin chi-v cos chi and u cos chi-v sin chi. Their squared sum is u^2+v^2; at least one has modulus>0.07. The alpha f_(n+3) contribution and all inner-source errors together are <.001 beta M_(n+3,n)B_n. Thus one of these two actual scalar forcing rows has modulus >.03 beta M_(n+3,n)B_n/|gamma|.

The actual normalization denominator is at most 1.01 v beta M_(n+3,n) Re E_n. Use |gamma|<2.1, Re E_n<=6 qbar^(n+1), and the COMPLETE tail row norm<1.04, including its backward entries. One obtains

    max_(29<=j<=42)|h_j| > min_(n=32,33)
      (125/6552)(6.9)^n(1000/101)^(n+1)/(2n-1)!! >10^12.

These rows are equations of the complete infinite solve, not a truncated solve. The seed Q columns have zero high forcing, so real controls do not change this conclusion. It also survives subtracting the actual seed translation (degree1 only). It is confined to the seed/original u interval; it is not asserted for every changed state or for a label outside that interval. A large derivative does not rule out continuation, bound its integrated displacement below, or shrink the whole old C105 domain.

The exact rational inequalities and two fixed lower expressions are checked by 002B_FIXED_RATIONAL_CHECK.js. All 12 returned comparisons are true; the integer floors of the final bounds are 85273954609951 and 89625329293018. No Bessel sampling, floating scattering, finite response solve or parameter sweep was performed. The analytic infinite-tail premises remain those of C095, not outputs of this arithmetic.

Actual tool record: `python results/c018_topology/T022/authors/A/002_FIXED_RATIONAL_CHECK.py` returned exit_code=1 with empty stdout/stderr in the exec response. Reason UNKNOWN; no Python result file was produced and none is claimed. No permission/service/install action followed. The same elementary rational calculation was instead executed using JavaScript BigInt in functions.exec, and its exact source/result were saved as the 002B files. This is local arithmetic, not a denied native-math-service retry. The original failed Python source remains unchanged.
