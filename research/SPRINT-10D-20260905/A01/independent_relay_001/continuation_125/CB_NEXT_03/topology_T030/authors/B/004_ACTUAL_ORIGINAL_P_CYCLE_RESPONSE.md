# B004 — the actual original-p E/H response, with an evaluated coercivity cost

AUTHOR_RESEARCH. Continuation requested by M after the first geometry checkpoint. The geometry stays EXACTLY B001: no radius, angle, source or incidence variant is introduced. The actual two forward fields are now treated without assuming equal data, since B002 rejects that possibility at this scale.

This is a substantive fixed-geometry response calculation, but its carrying inequality is still the OLD size mechanism. The full operator equations alone are preparation. No new general CB relation or physical monodromy is claimed.

## 1. Complete actual exterior traces and source

Use the physical G_j, the filled auxiliary K, E, the bounded TRUE-fluid Omega_j including H, and the aperture Sigma_j from B002. Let U_j be the ACTUAL coefficient-one p response of D_j, and U_K the actual p response of K. Write

    g_j=gamma_Sigma_j U_j,
    I_j g_j=the full trace on boundary K equal to g_j on Sigma_j
            and zero on the exposed own-wall part.

The zero extension I_j is in H^{1/2}(boundary K), because this is the actual compatible trace, including the seam. Abstract aperture data are taken in the common compatible trace space X_j on which both the Omega_j lifting and this zero extension are legitimate. The quotient norm below uses Omega_j. Each g_j is a complete complex value trace; there is no finite modal cutoff.

Let P_E be the outgoing exterior Dirichlet lifting on E and Lambda_E its full outgoing normal map. The exact actual identities are

    U_j|E=U_K+P_E(I_j g_j),
    partial_nuK U_j=q_K+Lambda_E(I_j g_j),
    q_K=partial_nuK p-Lambda_E(p|boundary K).       (B4.1)

The incident coefficient is ONE in both fields. The common source q_K is fixed by that original p and the whole K exterior; it is not an available control. On an enclosing sphere all fields retain (partial_r-Lambda_out)U=(partial_r-Lambda_out)p, with the entire DtN.

## 2. Exact whole inner response and both actual normal datasets

B002 proves the ENTIRE Dirichlet kernels at k^2 vanish on these Omega_j. This conclusion is derived, not assumed simplicity. Let P_j g be the unique Helmholtz solution on Omega_j with value g on Sigma_j and zero on all remaining original own wall. Let D_j g be its outward n_Omega_j flux on Sigma_j in X_j'. Retain the whole map, not selected eigenmodes.

Physical continuity and the complete original boundary condition give

    (D_j - restriction_Sigma_j Lambda_E I_j)g_j
         =restriction_Sigma_j q_K.                (B4.2)

The rest of the actual source normal is also fixed, rather than discarded:

    on exposed own wall: q_j=q_K+Lambda_E I_j g_j;
    on hidden/buried own wall:
        q_j=-partial_nOmega_j(P_j g_j).           (B4.3)

The minus sign is n_Omega_j=-nu_j on its original solid boundary. At an opponent inner interface inside Omega_j, P_j g_j has ordinary matching value AND normal from both sides; that interface has not been turned into a fake zero wall. The full source equation for mathematical W_j still has q_j delta_Gamma_j on the entire original Gamma_j.

The E/H difference is therefore

    delta_E=P_E(I_+g_+-I_-g_-),
    delta_H=(P_+g_+)|H-(P_-g_-)|H.                (B4.4)

The exterior trace of delta_E equals g_+ on Sigma_+ and -g_- on Sigma_-, since the apertures are disjoint. Equations B4.1–B4.4 use two actual complete p responses and their entire normals. They assert no global physical field on the loop and no equality in H.

## 3. A paid bound, beyond simply writing the port equation

Use the scaled norm

    ||v||_{1,k,Omega}^2=||grad v||_L2^2+k^2||v||_L2^2.

For v in H1_0(Omega_j), B002's exact geometry estimate is

    ||grad v||^2 >= (36/25)k^2||v||^2.

Consequently the REAL part of the full Helmholtz form satisfies

    a(v,v)=||grad v||^2-k^2||v||^2
       >= (11/61)||v||_{1,k,Omega_j}^2.           (B4.5)

This uses no symmetry decomposition. Also |a(v,w)|<=||v||_{1,k}||w||_{1,k}. Define ||g||_{X_j} to be the infimum of ||L||_{1,k,Omega_j} over all H1 liftings with trace g on Sigma_j and zero on the remaining boundary. The closed trace kernel in this Hilbert space supplies a minimum-norm lifting.

For that lifting L, z=P_jg-L is in H1_0 and a(z,v)=-a(L,v). By B4.5,

    ||z||_{1,k} <= (61/11)||L||_{1,k},
    ||P_jg||_{1,k,Omega_j} <= (72/11)||g||_{X_j}. (B4.6)

This bounds the complete response, including its full infinite spectrum and hidden fluid. No weak-radiation-to-strong-trace inference is used.

Define the actual whole-aperture mismatch norm and actual hidden mass

    M_E=(||g_+||_{X_+}^2+||g_-||_{X_-}^2)^(1/2),
    A_H=(||U_+||_{1,k,H}^2+||U_-||_{1,k,H}^2)^(1/2).

Applying B4.6 to the actual responses and restricting to H gives

    M_E >= (11/72) A_H > 0,                     (B4.7)
    ||delta_H||_{1,k,H} <= (72 sqrt(2)/11) M_E.   (B4.8)

The strict positivity is source-specific nontriviality: either actual U_j vanishing on open H would vanish on connected G_j by unique continuation, contradicting its fixed plane plus an outgoing O(1/r) scattered field. No pointwise lower bound for q_j is inferred. A_H has not been numerically evaluated or uniformly lower-bounded across geometries; it is the actual same-p response quantity, not an independently specified density.

Thus the loop has no hidden homogeneous mode at this fixed scale. Full exterior equality would set BOTH actual aperture values to zero and force both hidden actual fields to zero, which the original plane forbids. This is an actual physical response rejection, with the exact coercivity cost paid, rather than an assumption of hidden equality from connectedness.

## 4. What fails outside the proved cost

Without B4.5, replacing P_j by a single inverse may delete the entire kernel. B002's general complete Cauchy formulation then has all eigenfield coefficients, and delta_H may contain their difference. One cannot extend B4.7 merely because the whole original Gamma_j is connected. The source inclusions must be resolved with those coefficients still tied to q_K[p].

The OLD nested complete-pair source reconstruction in required alias 05 already warns that a full fixed-geometry inverse returns the original actual trace; it does not make the trace zero or construct a new wall. C088 R2 (FULL read, blob 5be43f584a38bdfa6849d9447d4a3fdb64c8b926) likewise retains bounded hidden components in its exact trace annihilator and identifies actual substitution with the original matching problem. B4.1–B4.4 gain no novelty credit over those interfaces.

B4.5–B4.8 are an explicit application of the elementary size bound on the SAME diagnostic geometry. No novel protected class is claimed. The example remains a topology stress object, now with its actual physical exclusion checked. General non-small/noncoercive comparison domains remain open.

## Dependencies, first open arrow and reproduction

Dependencies are B001's exact geometry, B002's full gluing and proved radial Poincare estimate, actual exterior Dirichlet uniqueness, and the elementary Hilbert-space lifting argument printed above. Neither prior author status nor any historical verifier is a premise.

First open arrow for the main task: a nonautomatic same-p restriction on the COMPLETE resonant legal completions, beyond the old size condition, or a construction of both completions. This calculation does not pay that arrow.

Reproduce B4.1 by subtracting U_K from each actual exterior field, B4.2–B4.3 by the physical normal orientations, and B4.5–B4.8 by the displayed two exact constants. No computation service, numerical scattering, phase truncation, geometry continuation, field-through-solid value, new role, or source change is used.
