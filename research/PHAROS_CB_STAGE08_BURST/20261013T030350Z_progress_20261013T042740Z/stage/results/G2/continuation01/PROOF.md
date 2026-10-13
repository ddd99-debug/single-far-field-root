# G2 continuation01 — full tensor and pressure-moment relaxation

AUTHOR CANDIDATE / UNVERIFIED. Same Stage08, original time cutoff cancelled
by the direct human relay. No native submission or descendant. The original
fixed coefficient-one incident plane, complete original walls, connected own
exteriors, hidden fluid and every resonant kernel are retained.

## First formula and precise relaxation variables

On each original wall independently put w=|q|^2, delta=d.nu,
j=Im(conjugate(q) grad_Gamma q), and

    j0=j-k(d-delta nu)w,
    M=int_Gamma w, Q=int_Gamma nu w,
    N=int_Gamma nu tensor nu w,
    P3=int_Gamma delta nu tensor nu w.

The full measured derivative tensor and original optical first moment give

    R=k^3/(16pi^2) int_S2 (d-omega) tensor (d-omega)|F|^2,
    Q=-k^2/(8pi^2) int_S2 (d-omega)|F|^2,
    H:=int_Gamma sym(nu tensor j0)=R+k P3.                 (G2c.1)

Here sym(a tensor b)=(a tensor b+b tensor a)/2. Tangency is retained
pointwise: nu.j0=0. In particular

    tr H=0, tr R=k Fwd, tr P3=d.Q=-Fwd,
    d.H.d=E_D+k int_Gamma delta^3 w.                     (G2c.2)

The continuation will solve the explicitly stated moment relaxation;
its relaxed normals and currents are never asserted to be physical wall
sources. Equal far fields fix R and Q, not N, P3, q, or j0. The complete
forced-source Green consumer is retained below, after the matrix proof.

Source entrance: accepted edce6d1507222d53, statement parts1–3 and proof
Sections0 and2; arbitrary constant derivative polarization is reconstructed
in the original G2 proof equations11–18. A2 continuation01 Section6 and
C2 continuation01 equations41–44 were read as UNVERIFIED exposed advice.
