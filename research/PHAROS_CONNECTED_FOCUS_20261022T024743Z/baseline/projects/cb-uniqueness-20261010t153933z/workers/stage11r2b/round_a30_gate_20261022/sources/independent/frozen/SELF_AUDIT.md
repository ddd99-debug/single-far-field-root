# Self-audit of the complete finite-j packet

execution_backend: PHAROS. AUTHOR_UNVERIFIED. This is an author audit,
not an independent review or verifier verdict.

1. **Reference positivity is paid before reduction.** P Section 1
   derives Re tau_l<=-1/L from a positive coefficient recurrence for
   z^2|h_l|^2. Hence q>=H1^2 on the fixed ambient space. It does not
   call the physical Helmholtz form coercive.
2. **The entire window is retained.** All real q eigenvectors with
   lambda<=2(k^2+1), including every multiplicity and the endpoint,
   remain. Ambient min-max bounds their count independently of B_j.
   The whole complement has real part >=q/2. No uniform physical
   inverse, limiting inverse, eigenbasis continuity or simple mode
   is assumed.
3. **Domain membership is actual.** Lifts lie in phi+W on V_Bj;
   backgrounds lie in W; u_Dj belongs to V_Bj because of nesting.
   The moment constraints are real, so conjugates stay admissible.
   These facts pay every symmetry and mixed-volume cancellation.
4. **Both finite-j phases survive.** The actual shell has two
   independent real eigenfunctions from the plane wave. M_j is
   injective on their span because their q Rayleigh value is K,
   while W_j has value >=2K. Thus rank_R[Re c_j,Im c_j]=2;
   no uniform phase-angle bound or independent limiting phases is
   claimed.
5. **The full source is not a formal modal ansatz.** P Section 3
   proves -L_k z=Phi Z and L_k v_bg=Phi b on actual fluid, with the
   correct outgoing/affine sphere conditions. Their material-zero
   sources include the true wall conormals. No artificial sphere
   delta appears. Volume terms cancel only after Z alpha=b.
6. **FF4 normalization and signs.** eta=k/(16pi^2), S=I+2i eta F.
   The exterior representation gives b=F_z(-d), the flux gives
   -Im_H Z=eta C^*C, and the mixed Wronskian gives
   (S_bg)^*C=Rev C. The ambient sign is L_k Phi_k=-delta, so a source
   S produces outgoing field -Phi_k*S. The relative equation is
   a(w,psi)=<T_D,psi>, whereas <L_k w,psi>=-<T_D,psi> for an
   admissible compact test. These signs agree in (6.1),(6.2).
7. **Gram reality is a conclusion.** It follows from the symmetric
   Z and its full anti-Hermitian identity. Cross terms are retained.
   G need not be invertible; Z is invertible by actual homogeneous
   uniqueness plus the moment normalization, not by an asserted
   leakage lower bound.
8. **Original plane and background are linked.** b is the evaluation
   of these exact columns. v_bg is the response to this same unit
   plane in the full constrained space. Background unitarity and
   mixed reciprocity are proved with the actual volume sources.
   The residual f=b-Z beta is exactly <T_D,z> on the same geometry.
9. **Exact matching does not mean a nonradiating correction.** The
   retained field is g=v_bg-u_D+z beta, with radiation
   H=F_bg-F_D+C beta. The equation is C c=-H. Both diagnostics have
   a nonzero background difference in the resonant radiation span;
   discarding it would destroy the example and the physical equation.
10. **All reaction tests remain.** R_g=L_k g-Phi f is uniformly
    bounded as an ambient H^-1 source and supported on both actual
    walls. L_k(w/t)=R_g/t+R_B(c/t) is valid on all ambient tests,
    not just a relaxed energy domain. Radiation of R_B alone is
    not confused with radiation of R_B-Phi Z.
11. **Constants precede the unknown response.** The spectral count,
    full complement, lifts, background, source and g bounds depend
    on k,L,R and the known-side bound in (S1). None uses Z^-1,
    an inverse Gram, a minimum leakage, or the desired bound for t.
12. **The quantitative conclusion is necessary only.** An unbounded
    branch gives nonvanishing y=c/t with ||Cy||=O(1/t),
    ||Ay||=O(1/t) and imaginary energy exactly eta||H||^2/t^2.
    No o(1/t) recovery rate, absolute t bound, off-core source
    smallness or exclusion of a29 is inferred.
13. **Abstract countertest is scoped.** P 8A checks every matrix,
    load, loss, phase and full-channel identity by explicit formulas.
    P 8B fixes even an actual known-side target S_*, uses its
    antiunitary real structure to choose two real-independent
    evaluation directions, and proves exact cancellation. The
    fixed-space evaluation rank proof separates antipodal point
    evaluation from a smooth kernel; no geometry is claimed.
    The positive infinite complement remains an abstract block.
14. **Physical realization is still missing.** Neither diagnostic
    supplies a common V_B, the actual u_D moment, the wall-supported
    T_D and its complementary solution, or two complete legal zero
    walls. Therefore neither is an original equal-data pair. They
    refute only a deduction from channel reciprocity/passivity,
    even with a prescribed physical target column.
15. **Review priority.** A later authorized reader should check the
    finite-j weak domain identities (3.2)-(3.3), the mixed flux
    normalization (4.3), the known-source shift (5.1)-(6.2), and
    the prescribed-target diagnostic (8.3)-(8.7). No verifier was
    called, and no author conclusion here is an accepted fact.

The source-scale question has a meaningful negative answer at this
level: the reduction is exact and uniformly controls its complement,
but the remaining physical source/domain coupling is not closed by
standard reciprocity and passivity. Route recommendation: uncertain;
retain the reduction, avoid repeating the excluded algebraic inference,
and require a concrete original-domain input before another probe.
