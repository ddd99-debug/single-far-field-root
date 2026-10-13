# Fixed original-direction energy: first complete cross term

Stage11 N04. Execution backend PHAROS. AUTHOR_UNVERIFIED. No submission
is authorized. This is a calculation inside the assigned whole object,
not a separately promoted lemma or a uniqueness claim.

Fix the original k>0 and d in S² and the original strictly nested smooth
CB walls. Write Omega=D_+\closure(D_-), with material-outward normals
nu_±. Let e belong to the ENTIRE complex Dirichlet eigenspace of
Delta+k² on Omega. Put q=partial_nu- e, r=partial_nu+ e,
v=S_-^+q, psi=S_+^+r and D_d=grad-ikd. The full layer identity gives
psi=e+v in Omega and psi=v in D_-. No mode or material is discarded.

The equal-eigenvalue coordinate commutator gives

    integral_Omega conjugate(f) partial_l e=0  for all e,f in E,
    ||D_d e||²_Omega=2k²||e||²_Omega.

The commutator conclusion is already covered, more generally, by accepted
fact 4cd51a75ed22d09d, part 1 and proof §2. The smooth-shell proof will
be included internally; this is not a new mean-momentum discovery.

Define the COMPLETE correlated cross term

    I=integral_Omega D_d e dot conjugate(D_d v).

Because e vanishes on BOTH complete walls and v solves Helmholtz in the
shell, integrating derivatives off e gives

    I=2k² integral_Omega e conjugate(v)
                   -2ik integral_Omega e partial_d conjugate(v).   (1)

For t=d.x, Green applied to t conjugate(v) and x.grad conjugate(v)
gives, with b_e=partial_n e on the full shell boundary,

    2 integral e partial_d conjugate(v)
          =-integral_boundary(Omega) t b_e conjugate(v),
    2k² integral e conjugate(v)
          = integral_boundary(Omega) b_e x.grad conjugate(v).

Thus the exact two-wall source expression is

    I=integral_Gamma+ r x.dot conjugate(D_d v)
                -integral_Gamma- q x.dot conjugate(D_d v)|shell.   (2)

For j=± let x_T,j=x-(x.nu_j)nu_j and d_T,j=d-(d.nu_j)nu_j.
Every integrand x.dot conjugate(D_d v) in (2) is explicitly

    (x.nu_j)[partial_nu_j conjugate(v)+ik(d.nu_j)conjugate(v)]
        +x_T,j.dot[grad_Gamma_j conjugate(v)+ik d_T,j conjugate(v)].

The derivative at the inner wall is its SHELL derivative. Since psi is
smooth in the whole D_+, it equals partial_nu- psi-q there. At the
outer wall partial_nu+ v=partial_nu+ psi-r. Consequently

    I=integral_Gamma+ r x.dot conjugate(D_d psi)
       -integral_Gamma- q x.dot conjugate(D_d psi)
       -[integral_Gamma+ (x.nu_+)|r|²
                    -integral_Gamma- (x.nu_-)|q|²].                (3)

The bracket is the COMPLETE Dirichlet Rellich quantity
2k²||e||², with both walls and every shell component present.

In particular the physical endpoint psi=p throughout D_+ makes
I=-2k²||e||². Also D_d v=-D_d e in Omega and D_d v=0 in D_-, so

    ||D_d v||²_D+=2k²||e||²,
    ||D_d psi||²_D+
       =2k²||e||²+||D_d v||²_D++2 Re I=0.

This is an exact same-source cancellation through the Rellich identity,
not an independent lower bound. The shell-side inner derivative and
the corresponding -q jump are essential. A next test must retain the
nonconstant-weight/commutator remainder instead of assigning a sign to
the last two terms by moving them across this identity.
