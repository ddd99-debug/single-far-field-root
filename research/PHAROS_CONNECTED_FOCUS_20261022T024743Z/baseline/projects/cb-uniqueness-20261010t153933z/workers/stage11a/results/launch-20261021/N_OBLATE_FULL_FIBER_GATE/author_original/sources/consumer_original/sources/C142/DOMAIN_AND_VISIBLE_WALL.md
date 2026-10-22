# C142 domains and infinity-accessible wall

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
This is a domain index to PROOF.md, not a substitute proof or acceptance.

| Object | Domain | Established treatment |
|---|---|---|
| Joint Y_j | Entire complex quadric Q | Full degree projections, all multiplicities, Lemmas 2.1-2.3 |
| Actual radial r_j before continuation | Real z>1 | Jost/Volterra, nonzero flux, actual fixed Dirichlet identity |
| z exp(-iqz)r_j | Common |z|>=16(1+z0), including infinity | Both actual Green layers and physical H^(1/2)/H^(-1/2) sources |
| Radial continuation | Omega=C\[-1,1] | Whole outgoing-germ generator fixed; arbitrary solutions' monodromy not asserted |
| W and full Wsharp | Omega x Q | Complete normal sums and all fixed mixed derivative tails |
| Physical reference continuation | R3\Sigma | Actual real analytic coordinate inverse |
| Actual equal-field comparison | O_infinity only | Unbounded component of G_D\Sigma; Rellich and continuation |
| Accessible wall A_acc | Subset of partial D\Sigma | Whole connected local exterior half-neighborhood belongs to O_infinity |
| Regular accessible wall | Dense open subset of A_acc | Actual nonzero Neumann trace and omega!=±d |
| Complex local wall | Two complex dimensional hypersurface | Both real wall parameters complexified; locally exactly {W=0}, also Wsharp=0 |
| Same-line curve | C_mu x Omega | Full W/Wsharp restricted to the same one of the two Q rulings |
| Curve compactification | Closure over each bounded mu disk | All added radial values in [-1,1], with nonzero coordinate end costs |

For 0<=alpha<1, Sigma is the closed ellipse disk
y3=0, y1^2/f^2+y2^2/[f^2(1-alpha)]<=1. At alpha=0 it is a circular
disk. Alpha=1 has the prolate focal segment. Sphere treatment uses only
the point c and its punctured continuation.

The logical order is essential:

1. A support ray in +e3 or -e3 proves A_acc is nonempty.
2. Connected one-sided exterior charts prove relative openness and
   closedness in partial D\Sigma. No disk-deletion connectivity is used.
3. Compare the actual fields only in O_infinity, then take accessible
   exterior traces. Dense regular points give the local common hypersurface.
4. Both rulings and the full growth bounds give a whole confocal zero wall.
   The complete current-coordinate energy identity fixes its radius to z0.
5. Only after A_acc subset partial E is proved, use the positive distance
   from partial E to Sigma to get closedness in the entire partial D.
6. The original boundary connectedness then gives A_acc=partial D, and
   surface inclusion and material components give D=E.

No equality was used in a hidden fluid component. No value of W was assigned
on the physical disk or the complex cut. The cut need not be the smallest
singular set of the summed field. Complex coordinate Jacobian zeros are
never divided out globally; the real diffeomorphism and local invertibility
at real wall points are sufficient.

The two phase corrections are q d2(sqrt(z^2-alpha)-z)omega2 and
q d3(sqrt(z^2-1)-z)omega3. Their sum is bounded by q||omega|| and retained.
Only the first vanishes identically at alpha=0.
