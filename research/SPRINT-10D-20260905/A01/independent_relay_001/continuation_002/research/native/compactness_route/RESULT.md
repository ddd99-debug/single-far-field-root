# Continuation 002 compactness route

Terminal verdict: **CHECKPOINT**.

RH_MODE=RETHLAS_ONLY; Astra/ultra retained. No subagent, native verifier,
runtime change, B contact, control edit, or frozen-file modification.

The geometry-only packing inference fails. The exact smooth construction
in `COMPACTNESS_ROUTE.md` gives two shell obstacles, each with connected
exterior, whose different narrow escape caps are disjoint. Their union
closes the same B_1 chamber while

- symmetric-difference volume is at most (14*pi/3) epsilon^2;
- Hausdorff distances of both closures and boundaries are at most
  6 epsilon;
- each filled mismatch has volume at least 4*pi/3.

No informal smoothing step is used: the complete regular defining
function and its nonvanishing boundary gradient are supplied. These
are auxiliary geometric objects, not equal-data physical obstacles.

A separate sequence of finite unions of ellipsoids lies in one fixed
ball, has smooth boundary and connected exterior, and has pairwise
symmetric-difference volume at least pi/6. Thus ball containment gives
no L^1 total boundedness. Hausdorff total boundedness of compact subsets
does hold, but connected-exterior admissibility may be lost in the limit
and the required filled-volume modulus is false.

Honest conditional finiteness is proved from total boundedness plus a
uniform filled-mismatch modulus. Smooth radial graphs with a common
positive lower radius, upper radius, and Lipschitz bound satisfy these
extra conditions. The exact Stefanov--Uhlmann Proposition 1 assumptions,
source, and proof dependency are recorded.

The single first open arrow is: **the original equal-data physical
condition rules out the demonstrated degeneration strongly enough to
give finite packing in a totally bounded shape metric**. It is not
proved here. Neither original alternative A nor alternative B is solved.

All new outputs are confined to this folder and append-only memory.
The proof is symbolic; no numerical evidence is used. See the checksum
manifest and source audit for reproducibility.
