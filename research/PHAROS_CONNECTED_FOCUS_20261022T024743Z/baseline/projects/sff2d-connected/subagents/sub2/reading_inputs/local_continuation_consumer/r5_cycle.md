# R005 C010: complete jump insertion into the original-plane cycle period

Status: AUTHOR_RESEARCH / exact calculation and failed cancellation. This continues C008 by actually inserting the full N2b jump, including its moving endpoint and its monodromy on a compact mixed cycle. It changes neither the original density nor the original incident field. No new reviewer report is read.

## Statement and conditional cycle

Assume the C1 compact degree-one z-source mixed cycle of C008, with actual closed fluid lifts approximating it. Write b(t)=gamma(t), c(t)=phi(gamma(t)), t from 0 to T. The source coordinate traverses Gamma counterclockwise once and c traverses a loop in G* of winding -1. The full arriving ee sheet returns to itself. The cycle period is

    I=integral_0^T 2 h(t) U_z^ee(b(t),c(t)) tau(t)dt
     =-i F(d),
    h(t)=p(b(t),c(t))^{-1}.                           (1)

In particular Re I=||F||_2^2/(8pi)>0. The question is whether the complete interior/source jump makes the left side vanish or have an opposite sign. The calculation below shows that a direct integration-by-parts cancellation does neither.

## Full branch and source-cut bookkeeping

Choose one source cut and unwrap t through one complete source turn. Put

    A(t;z,w)=integral_t^T J((z-gamma(s))(w-conj(gamma(s))))q(s)ds.

All evaluations below use z=b(t),w=c(t); derivatives A_z,A_w hold the source endpoint t fixed. Let f(t)=U^ie(b(t),c(t)) on the mixed branch whose jump matches the ACTUAL ee branch. The complete zero equation is

    U^ee=U^ie-(i/2)A=0, hence f=(i/2)A.              (2)

If the starting actual deck requires a fixed full-wall correction, it is included in the chosen ie branch before (2) is written. There is no subsequent adjustment of the arrival integer.

Across the cut, A has endpoint increment

    A(T)-A(0)=H(b(0),c(0)),                           (3)

because A(0) is the full J source integral -H and A(T)=0. The ie branch has z in the simply connected material side while its w path winds -1, so the genuine deck law gives

    f(T)-f(0)=(i/2)H(b(0),c(0)).                     (4)

These are one-sided cut limits when the basepoint is the chosen source cut; equivalently start just after the cut and take the endpoint limit. They agree with (2). The ee field and h return to themselves, but f and A separately need not. Omitting (3)-(4) would be a false periodicity assumption.

## Exact period expansion

The full N2b derivative jumps are

    U_z^ee=U_z^ie+i q/(2tau)-(i/2)A_z,
    U_w^ee=U_w^ie-(i/2)A_w.                           (5)

Insert the first formula into (1):

    I=2 integral h tau U_z^ie dt
        +i integral h q dt-i integral h tau A_z dt.   (6)

The moving source endpoint must be differentiated. Along the actual cycle,

    f'=tau U_z^ie+c' U_w^ie,
    A'=-q+tau A_z+c' A_w.                             (7)

Substituting (7) into (6) and integrating by parts gives exactly

    I=2[h f]_0^T-i[h A]_0^T
        +integral h'(-2f+iA)dt
        -2 integral h c'(U_w^ie-(i/2)A_w)dt.          (8)

The displayed local q terms cancel only AFTER the -q in (7) is retained. The endpoint terms in (8) cancel because of the matching increments (3)-(4), not because either f or A is periodic. The h' term vanishes by the complete equation (2). Therefore

    I=-2 integral h U_w^ee dc.                        (9)

This is precisely the tangential identity U_z db+U_w dc=0 on the same actual common-zero graph. It is compatible with the nonzero source period (1). The calculation has not produced a new independent equation and has not made the period vanish.

The reflected companion follows with q replaced by conj(q), H by H#, U^ie by U#;ie and h by p. Its period is -i conj(F(d)). Reflection exchanges the two source faces; it does not identify the two weighted forms on this one mixed cycle with an absolute square.

## Why the remaining Hardy step is substantive

The first term in (6) is a boundary value of U_z^ie(z,phi(z)) multiplied by h(z), but phi is known only on the exterior annulus. The fact that U^ie is holomorphic in its interior z variable does not make this COMPOSITION holomorphic on D. The source variable w=phi(z) has not been continued through the original material. Thus an interior Cauchy theorem cannot erase that integral.

Likewise the arc integral A is not an arbitrary density antiderivative: its J_z and J_w terms and its full-wall increment are fixed by q and the actual winding. A Hardy projection acting only on the visible Cauchy singularity would lose exactly the remaining terms in (8).

The first unpaid line of this attempted period closure is a bound or sign for the COMPLETE composition term together with its nonlocal arc remainder, beyond the equality (2). Smooth one-sided coefficients do not supply the missing holomorphic continuation.

## Local PDE check of what the curve alone can determine

On a regular zero graph w=phi(z), write U=(w-phi(z))a and U#=(w-phi(z))b in a local analytic chart. The Helmholtz equation restricted to the graph gives

    a_z-phi' a_w=0, b_z-phi' b_w=0.

These relations determine the transverse first derivatives from the tangential derivatives when phi'!=0; they do not require the ratio a/b to be constant or to have modulus one at a mixed source endpoint. The fixed physical oval gives modulus one on its real slice, but not on the inner mixed cycle. Therefore assigning the physical q/conj(q) phase ratio to the mixed graph gradient is another unsupported local shortcut. The original incident condition at infinity is still needed to constrain this local Cauchy freedom.

## Scope and reproducibility

This is a paid failure of a specific proposed cancellation, not a proof that no different global source correlation can work. It shows that the nonzero original-plane cycle period of C008 survives the FULL jump insertion. A next source-period attempt must estimate the remaining composition/arc correlation rather than repeat integration by parts.

Bearing bodies N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001 and R004 B/MIXED_CAUCHY_REMAINDER_002 were reread in full and logged. Reproduce the deck increments at the cut, both derivative jumps, the -q moving endpoint, (8), and the local factor PDE. No resonant kernel, regular remainder, density constraint or physical hidden-fluid issue is removed. First open arrow for M remains the actual source exclusion of positive mixed mass.
