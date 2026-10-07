# A006 — full resonance/variational-selection follow-through

AUTHOR_RESEARCH, same author continuation after the reported 16:46:22Z driver interruption. No new role, batch, model request, baseline audit or physical object. This note settles the central follow-through queued after A005. It supplies no mature new physical carrying theorem.

## 1. Exact question tested

Can the corrected actual-source action J of M003/A005 produce a genuinely nonzero shell field and an off-diagonal critical geometry by a variational selection on its FULL resonant kernel? The rejected unforced action is not used here. All real/imaginary parts, zeros, phase periods, original-p sources, full tails and both complete walls remain.

M004 agrees with A005's signs and normalization. M005 and MECHANISM_COMPARISON_001 were read FULL after resumption. Their diagonal example is recognized as OLD calibration, not repeated or claimed by this author. The comparison's printed 16:47Z heading is only drafting metadata; the current human message reports actual save/send completion by16:45:44Z. No mathematical implication is drawn from those timestamps.

## 2. A direct minimization of the full complex action cannot select the field

At fixed lawful geometry, put

    B_Omega(z,w)=integral_Omega (grad z.grad w-k^2 z w),

with bilinear, not conjugate, products. The chamber contribution is B(v,v)/2. The two actual exterior-response terms are independent of a chamber-field variation. For any real nonzero smooth bump w supported in a ball strictly inside Omega, rescaling it into a sufficiently small ball gives B(w,w)>0: in three dimensions the gradient contribution scales as epsilon and the k^2 mass contribution as epsilon^3. This is an exact scaling calculation, not a numerical or finite-mode approximation.

For a fixed real projection Re(exp(-i alpha)J), choose delta v=exp(i alpha/2)w and delta v=i exp(i alpha/2)w. Its two second directional derivatives are respectively B(w,w) and -B(w,w). At a field critical point the first variations vanish. Hence every putative critical point has both ascent and descent field directions, even while the entire geometry, each actual exterior solution, and its original-p forcing are held fixed. Arbitrarily many disjoint small interior supports give arbitrarily many independent positive and negative directions.

This rules out a local minimum or maximum of a fixed real projection of the UNREDUCED action on its full field space. It does NOT rule out strongly indefinite saddle-point methods. No claim that an indefinite finite matrix is a physical counterexample is made; these are exact permissible variations in the full chamber function space.

## 3. Restriction to the complete resonance fiber removes that test but also removes amplitude selection

Let E=ker(-Delta_Omega-k^2) with complete zero Dirichlet conditions. E is the full real eigenspace, not selected low modes. Its finite dimension r follows from the compact resolvent of the Dirichlet Laplacian on a bounded smooth domain. All other spectral components remain part of the unrestricted field equation; no inverse is applied at k^2.

For every v,w in its complexification, integration by parts gives B(v,w)=0. Thus J at fixed geometry is exactly the same backward-response scalar for ALL v in E_C. This includes zero, arbitrarily rescaled fields, and every pair of real phases. There is no source-dependent coefficient selection in that value.

At a hypothetical actual pair, with v=U1 in Omega, replacing v by c v keeps the exact PDE, every zero wall, every resonance and the scalar action value, but changes the full shape residuals to

    inner: (c^2-1) q1^2,
    outer: (1-c^2) q2^2.                              (6.1)

Since each actual qj is nonzero on some open patch, complete stationarity survives only for c=+1 or c=-1. This is a conditional countertest of a proposed selection rule, not existence evidence for the hypothetical base. It demonstrates exactly why a scalar critical value or minimization over eigenfield amplitudes does not identify the actual source.

## 4. Attempted resonance-constraint repair, with the missing condition retained

One possible repair is to impose the real geometric equations keeping k^2 in the full shell spectrum, then seek a constrained critical point of the backward-response scalar. This attempt was screened, not assumed successful.

In an orthonormal basis psi_a of the ENTIRE E, write the complete boundary normal vectors B1(x)=(partial_nu1 psi_a(x)) and B2(x)=(partial_nu2 psi_a(x)). The first-order geometric spectral form is

    Q_ab[h] = integral_Gamma1 h1 B1_a B1_b
              -integral_Gamma2 h2 B2_a B2_b.            (6.2)

For any differentiable stationary eigenfield branch, the Fredholm compatibility equation against each psi_a is the corresponding contraction of (6.2). Formula (6.2) follows by differentiating the zero wall values and applying Green's identity with psi_a; it retains every member of E, not just one eigenvalue branch. Multiple eigenvalues need not stay simple or preserve a chosen basis under geometry change.

A single complex chamber field v=sum c_a psi_a produces the particular work tensor c c^T. Generic Lagrange multipliers for spectral constraints would instead be a complex symmetric tensor M. Even if a valid constrained-critical-point theorem were available, it would have to deliver a tensor whose COMPLETE boundary products agree with those of some single c c^T:

    B1^T(M-c c^T)B1=0 on all Gamma1,
    B2^T(M-c c^T)B2=0 on all Gamma2.                    (6.3)

The actual source matching further requires

    (B1.c)^2=q1^2 on all Gamma1,
    (B2.c)^2=q2^2 on all Gamma2.                        (6.4)

No injectivity of the boundary-product map is assumed: M need not literally have rank one if its difference from c c^T lies in that map's kernel. Declaring a generic matrix indefinite or high rank would therefore NOT be a valid physical obstruction. Equations (6.3)-(6.4), rather than a rank count, are the unpaid factorization/source-identification condition.

No constrained critical geometry, complete spectral-constraint regularity theorem, source-specific multiplier, or factorization (6.3) was obtained. This is MISSING EVIDENCE, not a false-claim verdict about an actual pair. Replacing the single field by a sum of products would relax the physical equations. Writing qj from the desired unknown pair into a multiplier would assume the result.

## 5. Consequence for this finite attempt

The unforced template was rejected in A004; correcting its inner source work removes that rejection. The corrected action retains the exact problem. It fails the tested direct-minimization selection and has no amplitude information on its full resonant fiber. The attempted constrained-resonance rescue reaches (6.3)-(6.4), with no estimate or existence argument paying them. The whole Cauchy system is not a new solution mechanism merely because it now appears as stationarity.

There is no new same-plane pair, controlled near-root, protected physical range, source-specific real correction estimate, or nonautomatic physical nonexistence result. No proof-service submission, new review gate, or acceptance is warranted.

ONE first unpaid condition: produce a nonzero v in the complete shell kernel and a lawful, positively separated, off-diagonal geometry for which (6.4) holds with the ACTUAL original-p qj; equivalently obtain the full complex critical point of the corrected action. The preceding calculations neither prove this condition nor make it impossible.

Recommended decision for A's mechanism: stop automatic scalar-action/resonance-multiplier reformulation at this tested boundary; retain the corrected full system for M's adjudication. This is not a request for a new prompt or automatic next batch.

## Reproducibility and dependency scope

Check the bump scaling, bilinear integration by parts, (6.1), and the two oriented boundary terms of (6.2). The compact-resolvent fact is used only to describe the ENTIRE kernel: H1_0 embeds compactly into L2 on this bounded smooth domain, so the self-adjoint Dirichlet Laplacian has finite-dimensional eigenspaces. Neither the exclusion calculation in section2 nor the physical criterion in A005 assumes a finite approximation. This note imports no uninspected paper theorem, old verdict, numerical output or hidden input. All claims are author-level method diagnostics; the original CB/SC target remains unresolved.
