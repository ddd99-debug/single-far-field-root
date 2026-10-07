# A007 — actual whole-system follow-through and author formula check

This is a same-role author comparison requested by the lead, not an independent nonauthor review. No peer file is modified. No service, new model request or descendant is used. Source bytes checked are listed in the supplementary read record.

## 1. What the improved physical center estimate pays in the WHOLE pencil

At a fixed output frame write S_ell=I+ell N_c, N_c x=t0^-1 ell_c(h_A)e_chi. It satisfies N_c^2=0. Since ALL FOUR explicit source columns are frozen on this exact identified slice, JP e_chi=0, and therefore JP N_c=0. Thus

    (J0+ell JP)S_ell=J0+ell(JP+J0 N_c).                   (W1)

This explains why the correctly centered pencil is still affine: no hidden ell^2 center term survives. The extra term is in the original phase column and has no new independent range. It changes the finite coordinate representation, not the actual kernel/cokernel up to the exact shear. This is not a free cancellation of the genuinely infinite signed plane block.

For the uncentered first cyclic trial x_trial=beta ell x0, with J0 x0=-(P0 fP,0), take the CENTERED identified trial S_ell^-1 x_trial. Exactly,

    J_center(S_ell^-1 x_trial)+(P0 beta ell fP,0)
                    =beta ell^2 JP x0,                 (W2)

in the SAME fixed output identification. Its physical input satisfies

    ||D_t^-1 S_ell^-1 x_trial||
            <=(2+2||ell_c||) beta |ell| ||x0||.         (W3)

The original meridian realization, actual source input, true center recovery, output R_t and nonlinear budgets remain. Formula (W3) is a real improvement over charging the identified shear norm alone. Formula (W2) also proves exactly what it does NOT improve: the uncentered defect JP x0, its high/low/core content, and its genuine Hessian forcing are unchanged. No estimate for their signed norm or cancellation follows. In particular the center calculation cannot turn C004's deficient majorant into a favorable actual bound.

The full output phase/projection qualification in A004 remains: either formulate both sides in the same fixed frame, or pay the scalar constant coefficient for changing the dropped direction. Equations (W1)–(W3) do not assert that this extra coefficient is nonzero on a new region.

## 2. C004: core identities independently recomputed

Read the full actual C/SOURCE_CYCLIC_FOLLOWTHROUGH_004.md again after the steering. Let R(x,t)=(1-t)A(x)+t B(x) in its stated uncentered chart, with B(x*)=fP and A(x*)=-t0 fP/(1-t0). The zero graph gives R_x v0=-fP/(1-t0) and

    R_x a0+R_xx[v0,v0]+2R_tx v0=0.

Eliminating DA from R_x=(1-t0)DA+t0 DB yields

    R_tx v0=DB[v0]/(1-t0)+fP/(1-t0)^2.

Using DB[v0]=Kgeom-i chi' fP and K0=(1-t0)Kgeom gives exactly C4.4, including BOTH the -fP term and the -((1-t0)^2/2)H0 term. Its C4.5 also checks by applying J0 e_chi=-i t0 fP and J0 x0=-fP. The outgoing boundary formulas C4.6–C4.9 retain the right field and source cross terms. I find no sign/algebra repair required in these equations at their stated smooth/chart scope. The field Z in C4.1 has nonzero Eulerian inner trace -aP xA; the zero quantity is the MATERIAL derivative of the plane field on its moving inner zero wall.

## 3. C004: concrete scope repairs for the nonlinear step

### C4.13 requires the actual linear chart identification

Let L_* be the ANCHOR differential mapping physical normal/source speeds to the chosen state-chart tangent, including both Laurent means/modulus and the selected frame. Set

    Delta_lin=L_* D_t^-1 x_trial

for the uncentered convention, or use L_* D_t^-1 S_ell^-1 x_trial and the corresponding centered chart. The exact derivative identification is R_x(x*,t)Delta_lin=B_ell x_trial (with the matching frame). If the finite update is defined literally by adding this chart increment, Delta=Delta_lin, then the displayed C4.13 Taylor formula is correct.

If instead a nonlinear reconstruction gives Delta=Delta_lin+r_chart, the exact formula is

    R(x*+Delta,t)=beta ell^2 K0+R_x(x*,t)r_chart
       +integral_0^1(1-s)R_xx(x*+s Delta,t)[Delta,Delta]ds. (W4)

Merely replacing Delta_lin by the actual Delta inside the Hessian integral does NOT absorb R_x r_chart. Consequently C004's sentence that any nonlinear coordinate-reconstruction remainder belongs in that second term is too broad as written. Repair it either by explicitly choosing the literal linear Laurent/state-chart update, or by keeping and estimating the extra term in (W4). This is a concrete exact Taylor bookkeeping issue, not an asserted failure of the actual physical continuation. No such extra term is needed if the intended update is explicitly Delta_lin.

### C4.12 is a linearized-defect test, not a necessary nonlinear test

For the exact LINEARIZED defect beta ell^2 K0 versus the old residual beta ell fP, the condition |ell|||K0||<||fP|| is indeed equivalent to strict improvement when beta>0 and ell!=0. It is not necessary for the actual nonlinear residual in C4.13/W4: the genuine Hessian or chart term could cancel part of the linearized defect. Thus the wording 'necessary test ... to reduce the full raw trace norm' must explicitly say the linearized trace defect. A bound on the sum of the actual terms is a sufficient nonlinear condition, not a theorem prohibiting nonlinear cancellation.

The claim that C4.11's specific triangle majorant cannot certify the strict linearized condition at ell=1 is correct, and A005 eliminates its fP=0 exception at the actual anchor. This is still only failure of that majorant.

## 4. B's signed principal: checked algebra and conditional boundary

Read B/UNELIMINATED_PRINCIPAL_003.md in full again and compared it with B002/B004. The exact source columns and ordered uneliminated blocks agree with A002/A004. In the CONDITIONAL representation B3.3, recovering E from K gives the stated leading Q M_1(mu_H)^(-1/2)M_Q(mu_sigma)^(1/2). The Legendre/Chebyshev conversion factors for D_A give the ratio

    sqrt((1-e^(-2H)z^-2)/(1-e^(-2sigma)z^-2)),

and the sin/Hilbert convention gives d_H=(e^(-H)z^-1-e^H z)/2. These signs and the factor2 from the csch term agree with the exact coefficient identities. Direct expansion of the two by two matrix gives

    -e[a,b]+ell e dB[a,f]+ell dA[f,b],

with the transport-transport term zero because [f,f]=0. The remaining ell^2 coefficient in B3.6 is correctly retained. No concrete algebraic error was found in that conditional symbol/determinant.

This is not a new proof of its full principal/remainder theorem at the actual widths. B3.3's complete forward one-order remainder remains an explicit extra premise outside packet002's optional principal scope. Its row normalizations, shift-by-three and finite low completion must be included before assigning an index or comparing an actual complete inverse. The present shear affects that finite completion but not the infinite leading symbol. No actual contour separation or finite-head lower bound has been supplied. The unweighted real-point wedge and periodic-L2 estimate cannot replace the weighted analytic test. These are acknowledged missing premises/estimates, not mathematical errors in the displayed determinant algebra.

## Remaining researched boundary

The actual physical center-coordinate cost is now uniformly paid as (P1)/(W3), subject to the actual finite geometry functional norm. The full signed pencil/core, source-cyclic K0 and Hessian retain their prior missing favorable bounds. No new inverse, nonlinear segment, exact state, enlarged old coverage, VP nonvanishing or original-p result is claimed. The first open arrow is unchanged.
