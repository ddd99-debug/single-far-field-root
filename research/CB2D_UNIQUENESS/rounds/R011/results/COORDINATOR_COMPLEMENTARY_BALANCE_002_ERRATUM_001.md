# Correction to the coordinator's complementary-balance working note

2026-10-19. Recorded after full reading of frozen C002 (proof SHA256 `0baa80d1839a0dbf87c9ef6e189996172b050474c6dfe373fb002cf61e1c447a`). The original note is preserved. This is an author correction, not an independent acceptance.

In `COORDINATOR_COMPLEMENTARY_BALANCE_002.md`, the displayed cell boundary formula has the wrong sign on its constant plane term. Its correct version is

```
j_s.n = -partial_n b + k d.n.
```

Indeed, on the true zero wall `s=-p` and `grad s=Q_n n-ik p d`, so
`Im(conjugate(s) grad s)=kd-Im(conjugate(p)Q_n)n`.
Equivalently this is `j_s=-D` in the correct identity (1), with
`D=grad b+k(2a-1)d`, because `a=b=0` along the wall.

The correct legitimate-gradient calculation is

```
integral_C j_s.grad H
    = k integral_C d.grad H - integral_boundary_C H partial_n b,
integral_C grad b.grad H
    = integral_boundary_C H partial_n b - 2k integral_C a d.grad H.
```

Adding these and `k integral_C (2a-1)d.grad H` gives zero. The original note's (1), (2), global-source identities (4), and genuine-annulus formula (3) are unchanged; in (3) the complete-wall integral `integral_A d.grad H=0` already removes the constant term. Its statement that the cell substitution reduces to the imaginary drift equation uses this corrected normal trace.

Use the explicit C002 section 4 derivation or this corrected pair of formulas, not the erroneous displayed normal trace. Neither note excludes any actual X0/N2 class or upgrades the new author calculations to independently reviewed results.
