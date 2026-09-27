# Lead return test: a negative energy graph need not be a physical incident channel

Status AUTHOR_RESEARCH; original UNRESOLVED. This follows the actual relative-scattering identity being derived by D2; no prior verdict is assumed. Let A compactly contained in B be smooth bounded obstacles, Omega=B minus closure(A), connected. Let Lambda_B be the complete outgoing exterior Dirichlet-to-Neumann map of B with normals from B into exterior. On X={v in H1(Omega): trace_inner v=0}, define the Hermitian form

 Q(v,w)=integral_Omega(grad v dot grad conjugate(w)-k²v conjugate(w)) - <Re Lambda_B trace_outer v,trace_outer w>.

Let E be the COMPLETE Dirichlet k² eigenspace on Omega and Nphi=partial_nu_outer phi. For phi in E, ordinary complete Green integration gives

 Q(phi,w)=integral_outer Nphi conjugate(trace_outer w), Q(phi,phi)=0.

The map N on E is injective: if its whole trace vanishes, the zero Dirichlet trace and zero normal trace permit zero extension through an outer wall patch as a weak homogeneous Helmholtz field; analyticity forces zero on connected Omega. E is finite dimensional. Hence one can choose a finite-dimensional lift L:E->X with trace_outer Lphi=Nphi, and zero inner trace. The actual smooth shell gives such a collar lift. Write a=min_{||phi||=1}||Nphi||²>0 and b=max_{||phi||=1}|Q(Lphi,Lphi)|<infinity, norms on E fixed. Then

 Q(phi-epsilon Lphi,phi-epsilon Lphi) <= (-2epsilon a+epsilon²b)||phi||²<0

for 0<epsilon<2a/b when b>0 (any epsilon if b=0). Thus an abstract H1 form has at least dim(E) negative directions.

FIRST FAILED PHYSICAL RETURN: these graph directions are not admissible actual Helmholtz responses. Let S={w in X:(Delta+k²)w=0 in Omega}. Green against phi in E gives

 integral_outer Nphi conjugate(trace_outer w)=0 for EVERY w in S.

Consequently Q(phi,w)=0 on S; E is in the radical of Q restricted to the complete physical solution space. In particular Lphi cannot belong to S for any nonzero phi because its pairing would be ||Nphi||²>0. The same violation holds for phi-epsilon Lphi. One cannot identify the above negative graphs with Herglotz or original-plane channels, or claim Runge approximation in H1: S is closed in H1 by distributional continuity, whereas each graph lies outside S. Its L residual is nonzero and cannot disappear under H1 convergence by true solutions.

Thus a coercive-plus-compact energy representation does not itself return a negative direction to the unchanged physical scattering problem. For an actual nested same-data pair, the true field on Omega is a nonzero member of E; its quadratic energy and outer value trace vanish while its full outer normal data are indispensable. This is the precise old full-Cauchy distinction encountered in the new relative-scattering attempt, not a new nonexistence theorem. The first open arrow remains a constraint involving that full normal matching and the original unit plane, beyond the quadratic energy relation.

All integrations use both full shell boundaries. No physical field is extended through a solid except the explicitly justified zero-Cauchy extension for the injectivity proof. No extra incident measurement is asserted.
