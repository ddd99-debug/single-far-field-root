# Seed failure classification: termwise error versus aggregate inequality

AUTHOR_RESEARCH, Attack-prior. Frozen files are untouched. This note independently checks the exact C108 failed draft and repair, rather than inheriting their verdict language.

The corrected coefficients in H005 are right, including the a_seed Q^3 contributions in both c4 and c6. The attempted termwise substitutions by multiples of Q^4 and Q^6 are unjustified. However, the aggregate majorant literally displayed in the failed draft is still a VALID upper bound on the stated parameter range. Therefore the wording that the displayed section-6 upper bound itself is wrong is too strong; the abandoned termwise justification was wrong.

Set A=21/800 and 0<Q<21/200. Ignoring the positive denominator and exp(-sigma) factors as H005 does, its corrected aggregate upper bound is

    Unew=(3/5)Q^2+(11/5)A Q^3+(3/5)Q^4+Q^6.

The preserved draft displayed

    Uold=(3/5)(1+A)Q^2+(3/5)(1+A)Q^4+(1+A)Q^6.

Their exact difference is

    Uold-Unew=A Q^2[(3/5)-(11/5)Q+(3/5)Q^2+Q^4].

The bracket is at least (3/5)-(11/5)(21/200)=369/1000>0. Thus the sum of the actual three positive coefficients is <=Unew<Uold. The slack in the z^-2 coefficient pays for the two invalid termwise assignments. This does not justify those assignments individually.

The repaired exact coefficients and conservative 7/1000 bound remain valid. There is no effect on the collar, symbol or source-core chain. This note narrows the mathematical failure classification while preserving the historical failed draft, repair request, computation failure, and BYTE_ACCOUNT exactly. No new acceptance is claimed.

Reproduction: expand Uold-Unew and use Q<21/200 and nonnegativity of Q^2,Q^4. Only rational polynomial algebra is used. No numerical solve or certificate rerun is involved.
