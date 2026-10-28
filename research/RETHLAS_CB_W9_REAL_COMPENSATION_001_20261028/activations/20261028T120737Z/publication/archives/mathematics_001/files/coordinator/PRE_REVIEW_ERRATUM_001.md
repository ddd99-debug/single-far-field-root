# W9 pre-review erratum 001 — two separate C^m upper bounds

Status: coordinator AUTHOR_RESEARCH correction before the sole independent
review. Original author files remain unchanged.

Location: author_001/drafts/pre_self_check/RANGE_AND_BUDGET.md, display (1.4).
The author independently corrected this display during its own pre-freeze
self-check. The FINAL author_001/RANGE_AND_BUDGET.md already states the two
separate upper bounds. This record explains the preserved original error;
its min formulation below is equivalent to the corrected final display.

The displayed chain
    ||X||_Cm <= sum_(j=0)^m x_j^b
              <= |xi_*| (sum_alpha ||X_alpha||_Cm^2)^(1/2)
is not justified: the partition majorant need not be smaller than the
separate triangle/Cauchy–Schwarz majorant. The parenthetical prose already
says to use either bound, but it does not repair the displayed chain.

The correction to that original display is equivalently
    ||X||_Cm <= min{
        sum_(j=0)^m x_j^b,
        |xi_*| (sum_alpha ||X_alpha||_Cm^2)^(1/2)
    }.

Proof: the inverse/composition partitions establish each derivative
bound ||D^j X|| <= x_j^b, so summing bounds the summed C^m norm by the
first quantity. Independently X=sum_alpha xi_alpha X_alpha, triangle
inequality in the SAME summed C^m norm and Euclidean Cauchy–Schwarz
bound it by the second. No ordering between the two upper bounds is
needed or asserted.

This correction does not create a budget-paying response estimate,
change the physical direction or enlarge the geometric range.
The whole packet, including this correction, remains unreviewed until
the one independent public report. Old frozen W7/W8 evidence is untouched.

