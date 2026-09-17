# Executed downstream tests: normalization and actual attainment

AUTHOR_ONLY, outside req1. The fixed-incidence descent theorem is a proposed/independently reviewed standalone object in S/P; its verification does not transfer to this file. The purpose here is to test whether its action actually supplies a physical second wall.

## 1. Preserve a nonzero shell field instead of only decreasing its boundary norm

For the same actual A,O,C,D and U=U_D, let Omega=O minus closure(A), M=integral_Omega |U|^2. It is strictly positive: otherwise U vanishes on the nonempty open shell and hence on its connected physical exterior, contradicting p+O(1/r). Set R=J/M.

For a fixed remote center c the exact small-ball expansion in P also holds on the closed shell away from A in the needed L2 norm; it extends to its boundary by the same Green response. Thus the quotient derivative is

  R'=-8pi/M Re[U(c) Z_R(c)],
  Z_R(c)=integral_Sigma G_D(x,c) conjugate(U(x))dS_x
           -R integral_Omega G_D(x,c) conjugate(U(x))dx.     (N1)

The second term is a genuine volume source and cannot be dropped. Its distributional equation is

  L_k Z_R=-conjugate(f)delta_Sigma+R conjugate(U)1_Omega.    (N2)

Both terms are outgoing and vanish on all old obstacle boundaries by the background Green kernel. If its far field vanishes, it is zero outside O union C, with zero trace on Sigma and jump implying inner normal derivative conjugate(f). Inside Omega it now solves L_k Z_R=R conjugate(U), not the homogeneous equation. The same exact bilinear Green calculation that forced J=0 for the unnormalized residual now gives

  R M=J,                                                   (N3)

which is an identity, not a contradiction. This is the first unsupported line in trying to export req1's nonradiation argument to a norm-preserving quotient. It does not prove that the ACTUAL Z_R is nonradiating for some original field, nor that normalized descent is impossible. It identifies a real additional spectral/source condition needing proof. No arbitrary load or auxiliary-incidence field is presented as a fixed-plane counterexample.

## 2. Exact free-background sign/normalization check

Take the actual empty background U=p and O=B_b(0), A=empty. Then J=4pi b^2, M=4pi b^3/3 and R=3/b. At t=kb|theta+d|, direct spherical integration gives

  Z^infinity(theta)=b^2 j0(t),
  Z_R^infinity(theta)=b^2[j0(t)-3j1(t)/t]=-b^2 j2(t).

The volume integral formula follows by integrating r^2 j0(kr|theta+d|); the last identity follows by differentiating sin(t)/t, equivalently the elementary spherical-Bessel recurrence. Its removable values at t=0 are kept. Neither far field is identically zero, since j0(0)=1 and j2(t)=t^2/15+O(t^4) near0. Thus the normalized route works in this particular actual initial case, but that calculation cannot prove it for an arbitrary reached obstacle/background. In particular (N3) is not repaired by this example.

## 3. The first concrete endpoint choice is itself hostile

Before assuming that a convenient known round auxiliary base can be physicalized merely by adding common obstacles, test EXACT fixed concentric balls A=B_a(o), O=B_b(o), 0<a<b, with arbitrary smooth common C outside O. The separate full argument N.md shows that no such background can make J=0 for the original plane. Its radial energy bound retains all degrees, and its unique-continuation step takes place in the actual connected exterior of A union C. This is a physical original-incidence test, not an arbitrary-load or auxiliary countermodel. It means that unnormalized residual descent alone cannot solve the task on this fixed round-wall design, even if the shell eigenvalue has high multiplicity. Adding common components cannot replace necessary geometric changes of those walls.

N's status is separate: it is prepared for inclusion in a complete extended fresh request and is not accepted by association with req1. It uses elementary spectral/continuation facts, and the intended contribution is its concrete application to this proposed remote-background construction, not re-counting shell spectral theory or phase035's polynomial method.

## 4. What an executed repair would still have to establish

At any reached finite admissible C with J>0, the actual descent action gives another finite admissible background. Repeating it a finite number of times is legitimate and retains the original plane. It supplies no lower bound on the sum of future decreases: the chosen centers can go to infinity, the allowable ball radii and derivative size depend on the full current Green inverse, and the shell norm can change. No uniform compact support, bound on the number of components, separation, smoothness, resolvent, or nonvanishing shell mass follows from the sign calculation.

One cannot conclude inf J=0 or attainment by taking an unspecified minimizing sequence. If a globally minimizing sequence were actually precompact in an admissible topology with forward-field continuity, its limit would be an attained minimum and req1 would force zero. Those hypotheses are not supplied. For the fixed concentric design N precludes exactly that endpoint, so at least one of those asserted convergence properties would fail; no particular degeneration of an actual generated sequence has been proved.

The first open physical arrow for this route is an ACTUAL attained J=0 at a nonround admissible A,O,C (or a finite exact construction), with the complete fixed-plane field and all traces, rather than only a succession of decreases. A useful next test would control the ACTUAL normalized source Z_R while permitting both target walls to move, so as not to remain in the round-wall obstruction. No such coupled control or zero is assumed here. Other original uniqueness or counterpair mechanisms remain available.
