# A09 original-source audit and applicability

This audit is part of the complete submitted proof. The primary references below are retained even when an analytic assertion enters through an accepted predecessor. Exact source records are saved under sources/. Earlier author/checker claims of reading are not this round's reading.

## Compact Riesz representation: direct input

Terence Tao, 245B Notes 12: Continuous functions on locally compact Hausdorff spaces, 2 March 2009, Definition 8, Theorem 24 and Section 2 compact-case proof. Source:
https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/

Used statement: if K is compact metric and I:C(K;R)->R is positive and linear, a unique finite positive Radon measure represents I. Here Radon means finite on compact sets and inner/outer Borel regular. K is a fixed closed Euclidean ball containing all supports. The uniform mass estimate extends the smooth-test limit by uniform approximation; positivity and linearity survive. Uniqueness and that same estimate give the full continuous-test limit. This pays the exact hypotheses; no monotonicity of regularized densities is assumed.

Definition 8, the theorem, uniqueness and the complete compact-case proof were read from the original page in this round. The arXiv search returned 1510.06386 Theorem 3 and 1908.03774 Theorem 3.15; those are search hits, not cited dependencies or read papers. The lecture notes have no arXiv ID attributed here.

## Exterior source representation: inherited via edce and e134

S. N. Chandler-Wilde, I. G. Graham, S. Langdon, E. A. Spence, Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering, Acta Numerica 21 (2012), 89--305; DOI 10.1017/S0962492912000037.
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf

For a bounded Lipschitz material with connected Lipschitz exterior, (2.12)/Theorem 2.10 give the unique outgoing locally-H^1 exterior Helmholtz solution for complete H^(1/2) Dirichlet data. Theorems 2.20--2.21 give S(partial_n u)-D(trace u)=u in material/zero outside, and D(trace u)-S(partial_n u)=u outside/zero in material. Here n points from material into fluid and S,D use Phi=exp(ik|x-y|)/(4pi|x-y|) and its n_y derivative. Sommerfeld is partial_r u-iku=o(r^-1), uniformly. Lemmas 2.5--2.7 give the smooth far field and zero-far-field uniqueness.

Locations: (1.2) printed p.92; (2.9), pp.104--105; Lemmas 2.5--2.7 and Theorem 2.10, pp.105--106; Theorems 2.20--2.21, pp.116--117; existence argument Theorem 2.27/Corollary 2.28(i), pp.126--127. A09 read the original local paper text at lines 150--215, 730--860, 1295--1345, 1742--1804 and 8998--9026. The last passage defines domain as connected. Its PDF was hashed, not newly visually read. The source hypotheses hold for each original smooth complete wall and connected own exterior, never for a fictitious common wall. FF4 is 4pi times the paper's far-field coefficient. No real-frequency interior inverse is used.

## Analyticity and boundary regularity: inherited via edce/e134

John K. Hunter, Notes on Partial Differential Equations, revised 18 June 2014 (title page checked).
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf

Theorem 2.10 and Corollary 2.11, printed pp.24--25: C^2 harmonic functions are real analytic; equal full jets on a connected open set imply equality. The lift exp(kt)u(x) applies this to Helmholtz components in actual connected fluid only.

Theorems 4.28, 4.30--4.31, printed pp.114--116, with (4.34)--(4.35), pp.110--111: for uniformly elliptic divergence-form coefficients of class C^(j+1), an H_0^1 weak solution on a bounded C^(j+2) open set with H^j right side lies in H^(j+2), with an estimate including its L^2 norm; the interior analogue is local. The actual leading matrix is Id. Cutoff truncation near the original zero wall and bootstrap give own-wall smoothness, without a nonresonance hypothesis.

A09 read those statements, the analyticity/open-and-closed proof, and boundary flattening/tangential/normal derivative argument in the original PDF text. No full-book or ancestral textbook reading is claimed.

## Scope and access limits

The literature theorem query for the PDE sources returned unrelated regularity papers; no theorem from those hits is used. The exact primary references above provide the grounding. No arXiv identifier is fabricated for them. The compact Riesz theorem is the only newly imported functional-analytic theorem. Interior finite boundary order is supplied by the accepted internal proof of e134, whose Section 5 was read, not by an unlisted external unique-continuation theorem.

The saved local CWGLS PDF SHA256 is bacd7d051e87345c6a5f84da0956976417b857fbe82fa388f0bc2766a56e3d32; text SHA256 is d58b630a3207385f4d410eb1a54a3f120129f0f87747b531ec128b1ca7d7d1c8. Hunter was read through web-returned text, with no new local-PDF acquisition claim. Tao was read from the original web page. All web returns and theorem searches are archived. The checker source audit's p.90 location for CWGLS (1.2) is corrected here to the actual displayed p.92; this is a bibliographic correction only.

No Kato, coarea, finite-perimeter or BV-chain theorem is imported. The withdrawn Liu arXiv:1610.03237v8 warning was checked in expert guidance; v7 is not used as a uniqueness dependency. No statement in this object relies on it.
