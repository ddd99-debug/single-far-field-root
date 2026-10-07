# Author proof of the conditional support proposition

Evidence: AUTHOR_RESEARCH / NOT_SUBMITTED. The exact proposed statement is STATEMENT.md. The original unrestricted CB/SC target remains unresolved.

## Dependency: finite boundary vanishing order

We use the following exact lemma, whose COMPLETE direct proof is in dependencies/C033_COMPLETE_SOURCE.md (source SHA256afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c): a nonzero real Helmholtz solution on one side of a smooth graph, smooth up to and zero on the graph, has a finite nonzero boundary jet at every graph point. The source proves it by the harmonic lift exp(kt)u, a signed boundary-frequency identity and a power lower bound. No old verdict or analytic-boundary hypothesis is imported. The full source is part of this local dependency packet.

The ordinary own-side smooth regularity and interior analyticity of the actual fields are used in their stated constant-coefficient, smooth-wall scopes. Nontriviality of Re Uj on every open subset of Gj follows by interior continuation and Re Uj((2*pi*N/k)d)=1+O(1/N) for large N.

## Lemma1: an accumulating tangent second zero sheet is impossible

Suppose a real nonzero Helmholtz solution u is smooth and zero on z=f(s), with its true fluid z>f(s). Let g be a second smooth graph with the same value and tangent plane at0. Suppose an open set A accumulating at0 has g>f and u(s,g(s))=0. Choose a smooth extension u_tilde through f only for its boundary jets, and set

    F(s)=integral_0^1 partial_z u_tilde(s,f(s)+t(g(s)-f(s))) dt.

On A the entire segment is in the true fluid, so F=0. Every derivative of F is consequently zero at0, by openness of A and continuity of the derivatives. The first nonzero boundary Taylor polynomial P_m of u exists by the complete dependency above, is harmonic, and vanishes on z=0. Since f,g=O(|s|^2), the degree m-1 term of F is partial_z P_m(s,0); hence that derivative also vanishes. In P_m=sum z^a p_a(s), p0=p1=0 and harmonicity gives (a+2)(a+1)p_(a+2)=-Delta_s p_a, forcing P_m=0, contradiction. No comparison cusp regularity or nonzero normal derivative was assumed.

## Lemma2: common-patch rigidity in a specified equality component

Let J be ANY connected component of G1 intersect G2 on which the actual fields have already been proved equal. Define C_J to comprise common wall points with local coincidence, the same material side, and common fluid collar in J. It is relatively open in both original boundaries.

For a sequence of such points tending to x on Gamma1, x belongs to Gamma2 and boundary(J), and the limiting outward normals agree. Write local materials as z<f1(s), z<f2(s), with tangent graphs at0. The local common exterior above max(f1,f2) is connected by vertical paths to a fixed common upper height. It meets J, so all of it lies in J. If {f2>f1} accumulates at0, equality there and U2's zero wall trace make Re U1 zero on the upper graph over that accumulating open set, contrary to Lemma1. Interchanging indices excludes the other sign. Therefore the graphs coincide near0 with the same side and common collar in J. This proves closedness in Gamma1, and the symmetric proof gives closedness in Gamma2.

If C_J is nonempty, entire-boundary connectedness gives Gamma1=Gamma2. The complement of this common surface is Dj union Gj, whose two pieces are connected; their unbounded piece is Gj for both. Hence D1=D2. No equality on a hidden J has been inferred from far fields in this lemma: equality on J is a separate, explicit premise.

## Lemma3: individual source nonvanishing and whole-wall non-silence

The actual own-material zero extension is continuous, belongs to H1_loc, and has LWj=qj delta_Gammaj. Integrating by parts on its fluid side gives the sign: the fluid domain's inner outward normal is -nuj, and zero value trace removes a double layer. If qj vanished on an open original patch, that local extension would solve homogeneous Helmholtz across the patch and vanish on the material half-ball. Interior regularity and analyticity would force Uj=0 on its fluid side, and then throughout Gj, contradicting the actual plane. Thus qj is not identically zero on any nonempty open original patch.

Suppose V vanished on an ambient ball about x in Gamma1. In that ball LV=q1 delta_Gamma1-q2 delta_Gamma2=0. If a Gamma1 point there were outside Gamma2, a smaller ball avoiding Gamma2 would contradict the preceding individual-source nonvanishing. Thus a smaller Gamma1 patch lies on Gamma2; as smooth embedded surfaces they coincide locally.

If their material sides are opposite, the true G1 side lies in D2 and V=U1 there. The assumed zero V contradicts actual-plane nontriviality. If their sides agree, V=0 gives U1=U2 on their actual common fluid collar, and hence on its connected common-fluid component J by interior continuation. Lemma2 then gives D1=D2, contrary to the hypothesis. This proves Gamma1 subset support(V), and exchanging indices proves the entire claimed wall inclusion. No statement about support(LV) was used.

## Lemma4: a compact field cannot have a complete actual single-wall source

Suppose a compact H1 function Z satisfied LZ=qj delta_Gammaj. Define globally sigmaj=Wj-p. It is H1_loc, equals actual sj on Gj and -p inside Dj, has L sigmaj=qj delta_Gammaj, and is outgoing at infinity. Thus Z-sigmaj is an entire homogeneous outgoing solution. Elliptic regularity makes it smooth; the imaginary Green flux on expanding balls gives zero full far field, and Rellich plus continuation makes it zero. Alternatively every regular spherical mode has an incoming Hankel part unless its coefficient is zero. No angular mode is removed in either argument.

Hence Z=sigmaj, so actual sj vanishes outside a containing ball and then throughout its connected OWN exterior Gj. The complete original Dirichlet wall would require p=0 on Gammaj, impossible. The same argument works after any nonzero constant scaling or source sign. This statement is about the COMPLETE actual original source. It is not valid for an arbitrary selected source component with unchanged background removed.

## Lemma5: the compact support is connected

Equality of full complex far fields gives U1=U2 outside a containing sphere by the complete outgoing harmonic expansion, then only on the connected unbounded common fluid E by continuation. Thus V is compact. Let S=support(V). It is nonempty: if V=0 everywhere, any strict open material difference would make an actual Uj vanish in its own exterior; regular openness of smooth one-sided materials implies such a difference whenever the materials differ.

If S were disconnected, choose a clopen partition S=A disjoint-union B into two nonempty compact sets. Their distance is positive. A smooth compact cutoff chi can equal1 near A and0 near B. The compact H1 pieces V_A=chi V and V_B=(1-chi)V are nonzero. Their product commutators vanish because all transition derivatives of chi lie in the open zero region outside S. Therefore LV_A=chi LV and LV_B=(1-chi)LV.

By Lemma3 each connected WHOLE original wall is contained in S, and hence assigned entirely to A or to B. If both walls are on one side, the other nonzero piece is a compact homogeneous Helmholtz field, impossible by analyticity. Otherwise the two sides carry exactly q1 delta_Gamma1 and -q2 delta_Gamma2, respectively, contradicting Lemma4. Thus S is connected. This does not require a positive gap between arbitrary individual components of S; the positive gap follows from the binary compact separation of the entire disconnected S.

## Lemma6: the same-side hidden open-patch source consequence

On a same-side common open patch P with common material-to-fluid normal nu, the actual local data are V=0 on the material side, V=U1-U2 on the fluid side, zero value trace and normal jump q1-q2. If that difference vanished identically on a nonempty open subpatch, V would solve homogeneous Helmholtz in a smaller ambient ball and vanish on its open material side. It would vanish throughout that ball. This supplies equality in the actual fluid collar and, by continuation, its component J. Lemma2 forces equal materials, contradiction.

For opposite material sides, with nu1=partial_t and nu2=-partial_t, V=U1 for t>0 and V=-U2 for t<0. The derivative jump is again q1-q2, but neither side is a known open zero set. Source cancellation there consequently does not justify the same conclusion. No such cancellation is asserted to be realized, and no full source-support equality follows.

## Main conditional proposition

Under ALL hypotheses in STATEMENT.md, every original wall point belongs to support(V), that compact closed support is connected, and on any common same-oriented original-wall patch the actual difference q1-q2 is not identically zero on any open subpatch, including a hidden one. Lemmas3,5,6 prove these assertions. The complete actual plane, both own fluid domains, all original walls and both source orientations remain throughout.

The first unproved terminal implication is that these structural restrictions exclude or realize the connected nonzero original-p discrepancy. They do not furnish that implication, connected support interior, a positive neck width, legal new geometry or full CB/SC uniqueness. Reproduce Lemmas1–6 with the full finite-order dependency and the exact global sigma notation; no numerical or formal verification is claimed.
