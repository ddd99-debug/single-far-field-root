# Primary-source convention check

P. A. Martin, On the far-field computation of acoustic radiation forces, JASA 142 (2017), 2094–2100, DOI 10.1121/1.5007721. Author source: https://inside.mines.edu/~pamartin/ref-paps/R139_JASAw.pdf.

Actual retrieval on 2026-09-08: direct web opening timed out; a targeted web search of the author's PDF returned the complete Appendix text on printed page 2099. The controller independently repeated the helper's query and inspected equations A1–A8 and their surrounding conventions. No local downloaded PDF is claimed.

A3 uses the coefficient f in exp(ikr) f/(ikr), hence f=ikF in our exp(ikr) F/r convention. A6, for an axial plane wave and axisymmetric field, gives the integral over polar angle of |f| squared, plus twice the real part of its forward value, equal to k I_ab/(2 pi). With zero absorption, multiplying by 2 pi yields Im F(d)=k ||F||²/(4 pi). This is a convention check only: M6 establishes that exact scalar equality directly by its explicit integral formulas, and does not infer local losslessness or a physical scattering operator from it.

The article's proof uses Green's identity and an asymptotic evaluation of the incident/scattered cross term. Its stated lossless examples include zero Dirichlet or zero Neumann trace. Our auxiliary field has neither condition asserted. Thus the sufficient boundary premises of the physical optical theorem are not imported into the auxiliary model.
