# Main13 — a uniform margin in B's new complete cubic-wall coefficient

AUTHOR_UNVERIFIED personal synthesis. Main read B03 DERIVATION Sections1--10 and the entire COEFFICIENT_DIAGNOSTIC.md, including the six full-source coefficient entries and both complete lower states. Their all-n calculation is author mathematics, not an accepted predecessor. This note derives a concrete next test from that full coefficient; it does not extrapolate a linear coefficient to the full geometry.

## 1. The coefficient has a definite all-origin slope

For the actual local coefficient specialization x=y=0, tau=t, delta=-1/6, P=1 and opposite cubic variations b1=-1/12-eta t, b2=-1/12+eta t, B's displayed complete coefficient is

    f1(n)=[eta]C_n
      =-k^2(311n^2+2488n+2312)
          /[864(n+1)(n+3)(n+5)(n+7)].                  (13.1)

This is outside the previous evaluated class with nonzero seventh-wall S. Let z=n+4 and y=z^2. Then

    f1(n)=-(k^2/864)(311z^2-2664)/[(z^2-9)(z^2-1)].

Direct differentiation gives

    f1'(n)=(k^2/864) 2z (311z^4-5328z^2+23841)
                     /[(z^2-9)^2(z^2-1)^2].           (13.2)

For n>=2 one has z>=6 and y>=36. The numerator polynomial Q(y)=311y^2-5328y+23841 obeys Q(36)=235089>0 and Q'(y)=622y-5328>0. Thus f1 is strictly increasing on the entire real interval n>=2, in particular on allowed origins2,8,14,... . It is negative and tends to zero. This conclusion retains the second rational denominator; that additional term did not destroy the reference-type monotonicity.

More precisely set g(n)=1/[(n+1)(n+7)]=1/(z^2-9). Then

    f1'(n)/[-g'(n)]
      =(k^2/864)[311-4706(y-5)/(y-1)^2].               (13.3)

The function (y-5)/(y-1)^2 decreases for y>=36, since its derivative is (9-y)/(y-1)^3. Consequently

    (k^2/864)(235089/1225) <= f1'(n)/[-g'(n)]
                              < (311k^2/864).           (13.4)

For every real m>n>=2, integration gives the explicit uniform comparison

    f1(m)-f1(n) >= (235089k^2/(864*1225))[g(n)-g(m)]>0. (13.5)

This is a quantitative margin at the same n^-3 derivative scale for all origins. It does not assume a finite maximum origin or claim that arbitrary geometric remainders share that scale.

## 2. What must still be computed, with the full eta dependence

The new executable question is the COMPLETE C_n(eta) for this same pure cubic-wall family, including every nonlinear eta term and both forced inverses. A statement about [eta] alone cannot exclude a fixed original geometry with eta!=0. The required next proof is either an exact full formula or a full remainder slope bound

    |partial_n(C_n(eta)-eta f1(n))|
       <= |eta| theta (235089k^2/(864*1225))[-g'(n)]

uniformly for n>=2, with an explicit theta<1 on a stated nonempty parameter condition. Then the complete C_n has strict sign slope of eta, and cannot vanish at two actual origins. No numerical sample, unspecified small eta, or discarded nonlinear source proves this bound.

There is a finite algebraic reduction worth checking against B's exact operator paths. All bulk atoms and both normalized inverses are independent of eta in this specialization. Each cubic wall factor contributes at most one eta and consumes relative normal advance2. B's four full eliminated word families have advances8,10,10,12, so degree in eta is at most6 before residue. Every bulk operator preserves parity of the Laurent t exponent; each eta factor changes it once; the residue extracts t^1. Thus only odd eta powers can survive.

A further proposed count excludes eta^5: five eta factors have t-degree5 and consume advance at least10. To reach t^1 requires a net loss of at least4, hence at least two bulk derivative edges, consuming another4. The maximum full-word advance is12, so no such word exists. Fixed inverse (t partial_t-l/3)^-1 preserves t exponents. If every wall/bulk path convention is confirmed, this would prove

    C_n(eta)=eta f1(n)+eta^3 f3(n),                     (13.6)

with no hidden higher power. This is a PROPOSED finite degree/power-count check, not a substitute for computing f3 or a claim that f3 has a favorable sign/decay. In particular geometric all-origin sign remains unpaid until the full source expression is controlled. B's explicit word paths make this a bounded concrete calculation, not a new uncontrolled all-order problem.

## 3. Scope

If a complete nonlinear margin were paid, it would give a genuinely different local geometric sufficient condition: the current diagnostic has no seventh-wall S, so it is not another labeling of the accepted Q=1 theorem or the frozen B03 finite-jet class. Its actual finite-jet consumer must still be reconstructed with all exact phase and geometry hypotheses. It would not cover general Q3, other Q, general N/X or CB.

No obstacle, physical same-data pair, root/radius/donor or new measured incidence has been constructed. The reference is solely a coefficient test of the original local necessary equations. No mathematical computation was performed by main; any exact symbolic collection belongs to the existing native author through pharos compute DEFAULT.
