# Append-only correction and computational record

B004 section2's coefficient proof says the ratio factor (l-m)(2m+1)/(2m+2) is 'less than l'. At l=m=0 it equals0. Use 'at most l' instead; 2l+3>l still proves A_m>0 for every l>=0. No other formula or conclusion changes. B004 original bytes remain preserved.

B005 uses v_eps both in an initial real basis label and as the final complex field. Its section4 explicitly disambiguates the real basis member as v_eps^(real); the complex field is u_eps-i tau v_eps^(real). No source is changed by this notational qualification.

Exact exploratory computation: one attempted `python -c` SymPy polynomial recurrence exited1 with no output. It is not a successful computation or a model test, and no installation/retry followed. A succeeding functions JavaScript calculation used exact BigInt polynomial dictionaries to expand P_l Q_(l+2)-Q_l P_(l+2) for l=0,...,4. It suggested the all-order monotonicity proof in B004. Those finite checks are not the proof or a numerical scattering claim. Raw source/output are saved in the computational record; the all-order analytical recurrence is the evidence used in B004.

Read-scope addition: C104/p002_PROOF.md first55 lines read explicitly, including COMPLETE section1, for B005's seed. C103/p002_PROOF.md first50 lines were a PARTIAL provenance check, not a complete read. No unrelated C104 dynamic result is imported. Root current-dispatch diagnostic001/002, A001/A002 and lead001 were fully read. C107 REUSE_AND_CORRECTIONS output truncated; it remains PARTIAL. Current steering that C002 can match arbitrary finite pole jets plus optical equality is recorded as a lead finding, not used as an independently reconstructed proof.
