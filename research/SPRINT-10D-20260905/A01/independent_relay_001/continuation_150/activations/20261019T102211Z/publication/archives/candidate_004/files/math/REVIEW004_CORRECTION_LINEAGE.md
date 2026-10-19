# Pre-freeze Schur weight correction

The author draft PHYSICAL_ALIGNED_STRICT_SCHUR.md initially displayed the reciprocal weights in the numerator test as

`t3^2/D_2+t2^2/D_3-1/D_1`.

The corrected display, already applied before freezing review_004, is

`t2^2/D_2+t3^2/D_3-1/D_1=(omega_t-omega_1)/lambda=-c/(3lambda)`.

Indeed D_l=t3^2 D_2+t2^2 D_3, so D_l/(D_2D_3)=t3^2/D_3+t2^2/D_2. The subsequent draft algebra used omega_t with these correct weights throughout. The correction changes this displayed line, not the subsequent definitions or completed-square proof. The coordinator independently identified the same typo and checked the sign and square algebra. This is author correction provenance, not an independent acceptance of review_004.

There was no frozen review_004 before this correction. No review001--003 bytes have been changed. No hash of a nonexistent earlier frozen version is asserted. The current corrected component and this lineage file are byte-bound by the review004 packet.
