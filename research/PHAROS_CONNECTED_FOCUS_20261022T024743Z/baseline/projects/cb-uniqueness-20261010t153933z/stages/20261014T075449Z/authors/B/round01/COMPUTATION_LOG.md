# Narrow computation record

All four invocations used native pharos compute DEFAULT from the project
directory. No other mathematical computation backend ran.

| Sequence | Exact command | Outcome |
| --- | --- | --- |
| 1 | pharos compute computation/stage11r2b_zeroarc_alln_check.py | Exit 1 before algebra: IndexError from an empty SymPy symbol range. Initial bytes preserved in stage11r2b_zeroarc_alln_check_v1.py. |
| 2 | pharos compute computation/stage11r2b_zeroarc_alln_check.py | Exit 0, PASS after individual jet symbols replaced the range parser. Exact symbolic-n raw/collected difference 0. |
| 3 | pharos compute computation/stage11r2b_zeroarc_n2_direct.py | Exit 0, PASS. Independent monomial inverse and two-wall reconstruction at n=2. |
| 4 | pharos compute computation/stage11r2b_zeroarc_alln_check.py | Exit 0, PASS after adding the newly derived indicial identities and persistent output. Raw row, sign decomposition and straight factor differences all 0. |

The first error was:

    A,a,b,c,d1,e,g,d2w,x,y = [j[name][0] for name in names]
    IndexError: tuple index out of range

The fix creates each name_r symbol explicitly; it does not alter a
mathematical expression. Run 4 added checks for NEW written identities;
it was not an unrelated repeated test.

Full final outputs:

- computation/stage11r2b_zeroarc_alln_check.json
- computation/stage11r2b_zeroarc_n2_direct.json

The first final JSON includes the complete collected coefficients of
A,A',A''. The second records both normal-degree rows and the absence
of Z and all its derivatives at degree six.
These outputs are computational evidence only. The all-n proof, all
current formulas and the original physical consumers are written in
the whole manuscript and have not received native verification.
