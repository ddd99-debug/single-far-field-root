# Phase034 failures and repairs

The first cert.py run (N80) stopped at the low-mode normal bound. B.size is complex l1, while 8 and 4 were Euclidean bounds. No inverse/root result was returned. cert1.py preserves that source and uses16,8 for low modes and88 instead of44 for the whole normal functional, consistently doubling its derivative-error bounds. This is a certificate-norm repair, not a physical failure.

cert1.py N80 stopped at uniform inverse: q0 about941244. The direct interval Taylor evaluation of exp(i c) loses dependency cancellation over the complex parameter disk. arith1.py evaluates its center with the same certified series and adds4r for its exact complex-parameter variation when |Im(center)|+r<.1; |exp(i(z+h))-exp(iz)|<=exp(|Im z|+|h|)|h|, and complex l1<=2 modulus, prove that addition. cert2.py retains the same disk and tests this analytic repair.

cert2.py improved uniform q0 to0.582319 but failed the chosen less-than1/2 contraction gate; this is not operator noninvertibility. cert3.py reduces the actual Cauchy radius from.01 to.005 and the intended real root square from1e-12 to1e-13, then reevaluates ALL corresponding errors. No quantifier exchange or unchanged evidence replay is involved.
