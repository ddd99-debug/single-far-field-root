# AUTHOR A — finite geometry / first equation / first gap

Status: AUTHOR_RESEARCH; independent of author B. RH_MODE=RETHLAS_ONLY. Requested gpt-6-astra / ultra; backend UNKNOWN; fork_context=false; no descendants.

Normalize only by x=Oy/k, Oe3=d, retaining p(y)=exp(i y3), coefficient one. Let a be a design axis (a=e3 is the symmetry-preserving endpoint; a not parallel e3 is a diagnostic parameter). Choose finite b>0,H>0,0<c<1,delta>0 and h>0. Put

R1(omega)=b+H exp(-((omega dot a)-c)^2/delta^2),
R2(omega)=R1(omega)+h,
D_j={r omega:0<=r<R_j(omega)}.

These are complete smooth star-shaped bodies, each diffeomorphic to a ball. Their boundaries and own exteriors are connected, and closure(D1) lies in D2. There are no shared walls. The long annular bulge around omega dot a=c is joined to the central body by a swept material web; the Gaussian profile specifies *all* transition walls. There are no separate tori, seams, caps or omitted connector walls. c>0 prevents reflection symmetry across the equatorial plane. This is an SC family, hence CB; it is not the tree-connected torus handlebody.

The actual physical unknown is U_j=p+s_j in G_j=R3 minus closure(D_j), with full zero trace on r=R_j(omega) and outgoing s_j. E_infinity=G2. The comparison shell S=D2 minus closure(D1) is actual fluid for U1 and solid for D2; U2 is never evaluated in S. Equal far fields would force U1=0 on both walls of S, with its outer Cauchy data inherited from the actual fixed-p exterior solution.

First nonautomatic step under examination: does the annular web's actual fixed-p response support the old local illumination/feedback bounds, despite passing through the old central analytic-input neighborhood? The old torus inverse and O(1/R) feedback do not apply to this new material. A proposed test uses the full azimuthal decomposition: for a tilted common axis, every azimuthal incident mode is present while a bounded comparison shell cannot support arbitrarily high azimuthal Dirichlet modes. This will be checked against primary literature before claiming any new scope.

First gap on the aligned endpoint a=e3: an exact source-specific full response estimate / port solver for this complete web body, including the newly changed central wall. No assertion of inherited degree, smallness from volume, or a root is made.
