# C085 R2: an actual common-ball backscatter separation theorem

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Author role gpt-6-astra/ultra; effective backend identity UNVERIFIED. No independent-verifier acceptance is claimed.

## Hypotheses and normalization

Fix the original k>0, d in S^2 and coefficient-one p_d(x)=exp(ik x dot d). Let D1,D2 be distinct original admissible bounded open obstacles: their complete boundaries are one-sided C-infinity and their exteriors are connected. All original components and topology are permitted. Suppose their complete complex far fields for this p_d are equal. Let E be their unbounded common exterior, and U the actual common total field on E.

Use scattered far fields normalized by s(r theta)=exp(ikr) f(theta)/r+O(r^-2). For each COMPLETE Dj, including every retained common component C, let G_j(x,z) be its outgoing Dirichlet Green function with (Delta_x+k^2)G_j=-delta_z, and let

    Phi(x-z)=exp(ik|x-z|)/(4pi|x-z|),
    H_j(x,z)=G_j(x,z)-Phi(x-z),
    R_j(z)=H_j(z,z).

These are actual responses of the complete original obstacles, not freely chosen effective incident fields or sources.

## Selected scoped theorem

1. The function R2-R1 is real analytic on E and is not identically zero on any nonempty open subset of E. More specifically, after swapping labels if necessary, there is a strict exposed wall point x* in boundary(D2) intersect G1 whose fluid half-neighborhood belongs to E, and

       lim_(z->x*, z in E) Im(R1(z)-R2(z))
          = k ||G_1^infinity(.,x*)||_(L2(S2))^2 > 0.

   The limit is along the local exposed fluid half-neighborhood.

2. For every compact set Z contained in E, uniformly for z in Z and sufficiently small a>0, the actual fields of Dj union B_a(z), for the unchanged original p_d, satisfy

       f_(j,a,z)(-d)
         = f_j(-d) - a U(z)^2
           + a^2 [ik+4pi R_j(z)] U(z)^2 + O_Z(a^3).

   In particular,

       f_(2,a,z)(-d)-f_(1,a,z)(-d)
         = 4pi a^2 U(z)^2 [R2(z)-R1(z)] + O_Z(a^3).

   There is no conjugation on U(z)^2. These are complex backscatter amplitudes, not intensities. The actual small-ball density is solved self-consistently, and its complete nonlinear response enters the remainder estimate.

3. In every prescribed nonempty open set O contained in E there exists z with U(z)[R2(z)-R1(z)] nonzero, and numbers a0,c>0 such that for every 0<a<a0 the two complete obstacles Dj union B_a(z) are admissible and distinct and

       |f_(2,a,z)(-d)-f_(1,a,z)(-d)| >= c a^2 > 0.

   Thus a common arbitrarily small physical sound-soft ball can separate the original ambiguous pair using the original incidence and even the single observation -d. All original common background material is retained. Only the newly added ball changes the background.

## Scope and first original gap

This theorem is conditional on a hypothetical original equal-data pair. It proves a nonlinear failure of stability under a specified common-background addition; it neither constructs such a pair nor excludes it for the original fixed background. The first open original arrow is: turn this controllable change of background into an obstruction at the unchanged original background, or construct an exact admissible pair there. No such arrow is asserted.

