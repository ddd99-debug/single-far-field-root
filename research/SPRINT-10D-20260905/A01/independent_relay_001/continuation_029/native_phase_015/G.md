# General zero-free reference criterion: complete new candidate

Status: AUTHOR COMPLETE, awaiting inclusion in the next fresh verification request. This is not an original full-class solution.

## Statement and assumptions
Fix the original k>0,d and coefficient-one plane. Let D0 be a nonempty bounded open one-sided C-infinity obstacle with connected exterior. Suppose its actual total field U0 has no zero anywhere in G0. Then any original admissible D1 with the same full complex far field satisfies D1 subset D0. If in addition the SECOND Dirichlet eigenvalue lambda2(D0), counted with multiplicity over the whole possibly disconnected domain, is greater than k², then every such competitor is D0. No geometric or spectral restriction is placed on D1. No analytic continuation of U0 through D0 is assumed.

## Dependencies
Exterior Rellich uniqueness, analytic unique continuation for Helmholtz, one-sided boundary regularity of the physical solutions, the variational characterization of the second Dirichlet eigenvalue and the elementary H_0^1 zero-extension/truncation facts proved below. The two-real-field multiplicity mechanism matches the carrying argument already inspected in staged f009/f010; the entire argument is repeated here rather than importing its historical verdict. The new use is the zero-free common-exterior argument followed by an actual certified reference field.

## Proof: zero-free exterior forces actual inclusion
Let E be the unbounded component of G0 intersect G1. Far-field equality gives U0=U1 in E: outside a large sphere the outgoing difference has radial harmonic coefficients b_lm h_l(kr), whose far-field coefficients are nonzero constants times b_lm, so all vanish; analytic continuation propagates this equality only within E at this point.

E is a nonempty open subset of G0. Every relative boundary point q of E in G0 lies on boundary(D1). Indeed q cannot be in the interior of D1, since it is a limit of E points outside closure(D1). If q were in G1, a small connected ball around q contained in G0 intersect G1 and meeting E would be contained in the same component E, contrary to q being a boundary point of that open component. These alternatives exhaust points other than boundary(D1).

Approach q from E. U1 has its complete continuous Dirichlet trace zero, whereas U0 is analytic at q in G0. Equality in E forces U0(q)=0, violating the zero-free hypothesis. Hence E has no relative boundary in G0. As G0 is connected, E=G0. In particular G0 is contained in G1, so closure(D1) is contained in closure(D0). A one-sided smooth open domain satisfies D0=int(closure(D0)): an alleged boundary point interior to its closure contradicts the open exterior half-neighborhood in a local boundary chart. Since D1 is open, this gives D1 subset D0. Neither equality in a bounded overlap nor an unproved filled-hull identity was used.

## Proof: two independent real fields exclude a proper inner competitor
Suppose D1 is proper. The same regular-open fact ensures Omega=D0 minus closure(D1) is a nonempty bounded open set. U1 restricted to Omega solves Helmholtz and is continuous on its compact closure, with zero values on the whole boundary. On its own obstacle boundary this is the physical trace. At boundary(D0) in G1 it follows by approaching from E=G0 and using U0=0 on boundary(D0); shared boundary points are already covered. These are all boundary points of Omega. Smooth one-sided regularity and compactness give H^1(Omega), even if the boundary of Omega has contact singularities.

If v is either real component, the truncations sign(v)(|v|-epsilon)_+ have compact support in Omega and converge to v in H^1, by the Sobolev chain rule and dominated convergence; the gradient of v vanishes almost everywhere on {v=0}. Each truncation is approximated by interior smooth compactly supported functions. Thus both real components belong to H_0^1(Omega), and their zero extensions belong to H_0^1(D0). Their weak equations imply the bilinear energy identity

 integral grad v dot grad w=k² integral v w

for every two real linear combinations of the components. There is no removal of their normal-derivative surface sources from a global PDE: zero extension is used only in this form-domain comparison.

The two components are linearly independent on Omega. A real relation A Re U1+B Im U1=0 there analytically continues to the connected G1. For a fixed unit e perpendicular to d, the two exterior sequences x=t e and x=t e+pi d/(2k) have incident values1 and i, respectively. Their outgoing corrections tend to0. Letting t tend to infinity gives A=0 and B=0. This is where the exact traveling coefficient-one plane, rather than a standing auxiliary incidence, enters.

Their zero extensions therefore span a two-dimensional real subspace of H_0^1(D0) on which the Rayleigh quotient is exactly k². The min-max characterization gives lambda2(D0)<=k², contradicting the additional hypothesis. This proves the criterion. The second eigenvalue exists for a bounded open domain because H_0^1(D0) embeds compactly into L²(D0); here the domains are smooth, but no connectedness of D0 is needed for the variational statement.

## Scope and downstream test
The zero-free hypothesis is not asserted for arbitrary obstacles. Actual vortex fields from phase013 already prevent that inference, and no such older result is needed in this proof. The reference-spectrum condition concerns D0, not an arbitrary mismatch or competitor. The concrete downstream test is the full outgoing ball field at dimensionless radius4: a complete exterior nonvanishing certificate plus lambda2(B4)>1 would supply a genuine singleton fiber beyond the first-eigenvalue cutoff pi. The compactness/finiteness result of phase009 is not used.
