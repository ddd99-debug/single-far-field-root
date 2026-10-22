# Fixed original pair: a source sign that would actually be consumed

max17, stage04. AUTHOR DERIVATION / UNVERIFIED. This is outside accepted N16 fact184062570f94c998. No additional fact_submit is authorized. The proposed physical sign estimate below is OPEN, not a claimed consequence of the PDE.

Fix the original strictly nested equal-data CB pair D_- compactly contained in D_+, fixed k>0,d, and coefficient-one p(X)=exp(ik d.X). Let Omega=D_+ minus closure(D_-), U=U_-, q=partial_nu- U, r=partial_nu+ U, with material-outward normals. Let C be any component of {U!=0} in Omega. Both complete original walls are zero walls for U by accepted ccec61f8b1a236b2. Accepted e1a550f65eb9c368 supplies a nonzero integer period of Im(dU/U) on EVERY such C, independently of its additional local divisor hypotheses. This is old C006 mathematics, not a new period theorem.

Let Phi_k(X-y)=exp(ik|X-y|)/(4pi|X-y|), and retain the COMPLETE physical sources

    L_-(X)=integral_Gamma- Phi_k(X-y) q(y) dS_y,
    L_+(X)=integral_Gamma+ Phi_k(X-y) r(y) dS_y.

The original Green representation gives U=p-L_- in G_- and L_+=p throughout D_+. Thus U=L_+-L_- in Omega. No partial source, auxiliary incident wave, freely prescribed density, or physical-source replacement enters. Put

    Psi=p^(-1)L_-,   F=p^(-1)U=1-Psi,
    A=Re Psi, B=Im Psi, T=(A-1)_+.

P(C) is the concrete fixed-field assertion

    There exists X in C with Psi(X) in (1,infinity), real.
    In particular T is nonzero and integral_C |grad T|^2>0.       (P)

Indeed F has the same nonzero period as U because p has a global argument. A closed nonzero complex curve with nonzero winding meets the negative real ray; otherwise its principal argument on the slit plane would give zero winding. Hence F(X)=-t for some t>0, so Psi(X)=1+t. C is bounded, F vanishes continuously on its whole boundary, and the fixed smooth actual U gives F,T in H_0^1(C); the rough-boundary cutoff is written in SOURCE_SIGN_SCREEN.md. R from N16 may be empty and is irrelevant to this argument.

The specifically proposed NEW physical two-wall estimate is the following signed inequality, for at least ONE entire actual nonzero component C:

    I_C := integral_C (Re[p^(-1)L_-]-Re[p^(-1)L_+])_+
                        partial_d Im[p^(-1)L_-] dX >= 0.        (TW)

Here partial_d=d.grad, and p^(-1)L_+=1 exactly. Written without an implicit response derivative, the second factor is

    Im{ p(X)^(-1) integral_Gamma- q(y)
                   [partial_d Phi_k(X-y)-ik Phi_k(X-y)] dS_y }.

All source points on both complete walls remain. TW is a new research target, not a positivity statement imported from N16 or an adjoint-range reformulation. It requires a genuinely new physical estimate using the original pair and source. The stronger pointwise comparison Re[p^(-1)L_-]<=1 on one whole C would also suffice, but is likewise unproved.

The exact consumer is elementary. The actual demodulated field obeys

    Delta Psi+2ik partial_d Psi=0,
    Delta A=2k partial_d B.

Testing the latter by T in H_0^1(C) gives the FULL signed identity

    integral_C |grad T|^2 = -2k I_C.                            (E)

Thus the original pair and old accepted period imply P and I_C<0. The same old premises plus the NEW physical inequality TW imply grad T=0, hence T=0, contradicting P. This would exclude the fixed original pair without constructing a nonrigid compatible h, an equal-data path, a global phase, or an H0 classification.

What has actually been paid: the source signs, the fixed-component P, the rough-domain test and the exact implication TW=>not P. What remains unpaid: TW itself. The gauged PDE produces (E); it does not supply the opposite sign. Outgoing positivity measures the common exterior radiation on both walls and cancels in their difference. The direct proof screens and the exact surviving signed load appear in SOURCE_SIGN_SCREEN.md. No claim of N uniqueness follows.

Historical scope: original C006 circulation proof and (P1)-(P3), and C081's full component proof sections1-8 were personally read. Their nonzero periods, strong-scattering overshoot, Haar pushforward and finite spectral index are reused, not recounted as new. The ray-crossing formulation is an elementary refinement of that old phase mechanism, not a claimed major novelty. The actual unpaid task is the full-source sign TW, not another count of facts.
