# A001 — continuous axial-source construction, original plane fixed

Status: active AUTHOR_RESEARCH; no matched state assumed. Requested role gpt-6-astra/ultra, fork_context=false; actual backend UNKNOWN. RH_MODE=RETHLAS_ONLY; history-aware targeted reads. This role owns only this A directory and has no descendants.

## Chosen object for B/C/lead to test

Normalize k=1,d=e3 without changing the coefficient-one source p=exp(iz). Choose L>0 and an unknown genuinely complex density h in L2(-L,L). Use the COMPLETE field

    U(rho,z)=exp(iz)+int_{-L}^L h(t) exp(i sqrt(rho^2+(z-t)^2))
                                      /sqrt(rho^2+(z-t)^2) dt.       (A1)

The Green normalization 1/(4pi) is absorbed in h. No finite source sum, angular truncation, or reality restriction on h is imposed. The segment S={(0,0,t): |t|<=L} must lie strictly inside A. Both unknown real smooth positive radial graphs a(omega)<b(omega) must lie outside a sphere r=r0>L. Their COMPLETE complex traces in (A1) must vanish. This last sphere-margin restriction belongs only to this sufficient construction ansatz, not the shared full radial class.

The field, rather than an arbitrary pair of geometries and a presumed inverse, is the construction variable. Zero-wall germs and possible global walls are to be generated from it. There is no claimed pair yet. The complex density is not a freely specified actual physical response; only successful whole-wall closure allows that identification.

## Early nonautomatic calculation

For z>L write mu(t)=exp(-it)h(t),

    F(z)=int mu(t)/(z-t) dt,  f(z)=U(0,z)=exp(iz)(1+F(z)).

At a north pole z=c>L of a regular real axisymmetric zero wall, f(c)=0 and f'(c) != 0. Writing its local graph z=c+alpha rho^2+O(rho^4), the axisymmetric Helmholtz equation gives

    alpha = f''(c)/(4 f'(c)) in R.

Put Mn(c)=int mu(t)/(c-t)^n dt. Then

    M1=-1, M2 != 0,  Im(M3/M2)=1.                   (A2)

Consequently the apparently natural phase-locked choice mu real cannot produce even one regular real north cap: M3/M2 would be real. This uses the entire density and exact PDE, with no mode cutoff. Complex density is therefore indispensable in this structure. It does NOT exclude (A1) with general complex h or the shared physical class.

The next calculation will keep general complex h, derive the full north/south jet systems at all four poles, and obtain an explicit complete outgoing tail bound. A finite jet match will not be called a zero wall.

## Scope and first open arrow

The real wall jets must all be compatible with one common h and extend to TWO disjoint closed positive radial graphs on which the complete U vanishes. This is open. Exterior uniqueness may only be used after this step. A continuous axial source is a selected sufficient construction class; arbitrary physical scattered fields need not admit it.

## Inputs and persistence boundary

Read first in full: current USER_TASK, USER_AUTHORIZATION, shared STATIC_OBJECT_AND_ORIGINAL_SOURCE, and root BOUNDARY_C120. The attempted refs/BOUNDARY_C120 path did not exist; actual root inventory resolved it. INPUT_MANIFEST_C120 was parsed; its initial full display was truncated and does not count as a semantic full read. Mandatory C119 recovery/strategy files were fully read. Their old dynamic route is frozen and supplies no premise here.

Local obtain-immediate-conclusions and construct-counterexamples skills are used for analytical screening. Known denied memory/search/fresh calls are not retried; append-only numbered files here record the derivation. No Goal/Git/config/service/account/DB/install/model tests or numerical scattering were made.
