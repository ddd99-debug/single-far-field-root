# Main11 — the physical shell conormal occupies the adjoint middle kernel

AUTHOR_UNVERIFIED personal derivation, Stage11. This is a comparison for the existing N03 probe, not a new assignment or an accepted fact. Accepted2abf707933a28273 statement and its full carrying proof Sections1--5 were freshly read from native fact_get. The old unitarity correction and its finite-dimensional logical counterexample were found before this calculation; they are not new here. N03 FIRST_FORMULA already targets ker B*. The argument below supplies a direct whole-shell Green realization of that target for comparison; overlapping derivations are one mechanism.

## 1. Exact original objects and duality

Fix the SAME hypothetical original strictly nested pair, original k,d and unit plane p. Let Omega=D_+ minus closure(D_-), U its common physical field in the inner own exterior, and e=U|Omega. Then e=0 on both complete walls. Put q=partial_(nu_-)e on Gamma_-, r=partial_(nu_+)e on Gamma_+, with material-outward normals. Thus the shell normal is -nu_- on its inner wall. Keep the entire shell eigenspace, not a selected mode.

Use accepted2abf notation: Lambda_j is the outgoing real-frequency single layer boundary map X_j=H^(-1/2) to Y_j=H^(1/2), dagger its dual adjoint, J=Lambda_(+,i), T=G_+J, T*=G_+^dagger, and

    B=J^-1(Lambda_+^dagger-P Lambda_-^dagger P^dagger).

P takes the full outgoing inner-wall Dirichlet solution to its outer-wall trace. The dual pairing is linear in density and conjugate linear in trace, extending integral q conjugate(f). The J inner product is (q,r)_J=<q,Jr>. No real-frequency layer is inverted.

## 2. Full shell Green identity supplies P^dagger r=q

Take ANY f in Y_- and its complete outgoing solution w_f outside D_-. It solves the real Helmholtz equation throughout Omega, is f on Gamma_-, and Pf on Gamma_+. Green's second identity for e and conjugate(w_f) has zero volume integrand. Because e=0 on both complete walls, its boundary terms give

    integral_(Gamma_+) r conjugate(Pf)
        - integral_(Gamma_-) q conjugate(f)=0.

The minus sign is the actual inner shell normal. Initially one may use smooth f and then extend by the accepted continuous exterior maps and the boundary duality. Thus

    P^dagger r=q.                                            (11.1)

This holds for every shell eigenfunction with its full conormals, not only the matched physical source. It is not a statement about independent replacement sources. It uses both whole original walls; a patch pairing would not give the same adjoint identity.

## 3. The same full Green relation gives B* r=0

For a full Dirichlet shell eigenfunction, its complete layer representation is e=S_+r-S_-q on Omega and S_+r=S_-q on G_+. The exterior outgoing field S_-q therefore has outer trace Lambda_+r. Its inner trace is Lambda_-q, so outgoing uniqueness in the actual inner exterior gives

    P Lambda_- q=Lambda_+ r.

Together with (11.1),

    (Lambda_+-P Lambda_-P^dagger)r=0.                        (11.2)

Dual adjunction in the fixed J norm gives EXACTLY

    B*=J^-1(Lambda_+-P Lambda_-P^dagger).

For example, writing L=Lambda_+^dagger-P Lambda_-^dagger P^dagger, one has
(Bq,r)_J=<J^-1 Lq,Jr>=overline(<r,Lq>)=<q,L^dagger r>,
which identifies the displayed Hilbert adjoint. Hence

    r in ker B*.                                            (11.3)

The map e -> r is injective on the full shell eigenspace: r=0 and e=0 on the complete outer wall give zero Cauchy data; the usual local zero extension and interior unique continuation yield e=0 in each connected shell component reached from that wall. For general shells one must check that every component reaches Gamma_+ before claiming full injectivity. This note DOES NOT use an injective dimension count, so it does not silently assume that extra topological point. Equations(11.1)--(11.3) require none of that assertion. In the stated strictly nested connected-boundary CB setting connectedness may be proved separately if needed.

## 4. The physical r and the incident source q_d are distinct

For the matching ORIGINAL source, the stronger interior identity S_+r=p on the whole D_+ gives Lambda_+r=p|Gamma_+. Accepted2abf gives a different source

    q_d=T*delta_d,  Lambda_+^dagger q_d=p|Gamma_+,
    Bq_d=0, q_d!=0.                                        (11.4)

Thus (11.3) and (11.4) give opposite adjoint kernels, not membership of r in ker B or of q_d in ker B*. In fact r=q_d is impossible for the physical nonempty sound-soft obstacle. If they were equal, (Lambda_+-Lambda_+^dagger)r=0. For smooth r, the sine-kernel identity, using ordinary sphere area, gives

    Im <r,Lambda_+ r>
      =-k/(16 pi^2) integral_(S^2)
           |integral_(Gamma_+) exp(-ik omega.y)r(y)dS_y|^2 d omega.

This is obtained directly from sin(k|x-y|)/(4pi|x-y|)
=k/(16pi^2) integral_(S^2)exp(ik omega.(x-y))d omega and the specified pairing. Therefore Lambda_+r=Lambda_+^dagger r forces the complete outgoing layer farfield to vanish. For the physical source this is -F, the original scattered farfield, so F=0. Outgoing uniqueness then makes U=p in the own exterior, contradicting p!=0 on the nonempty complete sound-soft wall. Consequently

    r!=q_d.                                                 (11.5)

This difference is the retained incoming/outgoing response, not a new contradiction to the original pair. A nonnormal B can have different right and left zero modes. The already accepted corrected operator B_c was introduced precisely because the bare adjoint inference is not automatic.

## 5. Relation to the running N03 calculation and first unpaid arrow

N03 FIRST_FORMULA proposes r=q_d+i alpha T*F, alpha=k/(8pi^2), obtained from the full incoming response, not an inverse real layer. If its complete response identification is checked, (11.3)--(11.5) yield

    B*(q_d+i alpha T*F)=0,
    B(T*F)=B r/(i alpha),
    T*F!=0.

The last inequality then follows from r!=q_d. It does NOT imply Br=0 or Delta F=0. The accepted angular identity Delta*(delta_d+i alpha F)=0 is the corresponding adjoint-side relation; it is already in2abf proof Section3, so no new adjoint column is obtained by repeating it.

The question for N remains whether the physical connection between these distinct kernel sources gives an independent restriction on Br (or on the full incoming-transfer defect) incompatible with the original unit plane. Simply finding the correct left kernel identifies where the source lives; it does not estimate the missing quantity or exclude the pair. No general N/X/CB/SC assertion and no native submission is proposed by this note.

No mathematical computation, wall deformation, extra measured incidence, new physical pair, resonance deletion or material PDE continuation was used.
