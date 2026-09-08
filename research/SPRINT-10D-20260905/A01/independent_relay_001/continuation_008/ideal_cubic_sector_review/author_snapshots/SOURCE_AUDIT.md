# Source and dependency audit

All endpoint asymptotics, whole angular estimates, and Mellin correction
are proved in IDEAL_CUBIC_SECTOR_WATSON.md. No quoted hypergeometric
asymptotic theorem or native verdict supplies a remainder bound.

Official primary source checks performed with web.open in this task:

- https://dlmf.nist.gov/16.2.E1 : its containing HTML page displays the
  generalized hypergeometric series definition and states convergence
  for p<=q. This identifies the explicitly defined F as 0F2.
- https://dlmf.nist.gov/18.9.E19 : the containing HTML page at line 497
  displays d C_n^(lambda)/dx=2lambda C_(n-1)^(lambda+1).
  Applied twice at lambda=1/2, it agrees with P_(n+2)''=3C_n^(5/2).
  The proof also derives the integral identity from its full generating
  function and moments; the source is a normalization check.
- https://dlmf.nist.gov/18.5.E11 was queried but is not used as a
  premise. The two direct .tex URLs for 18.9.E19 and 18.5.E11 returned
  unsupported application/x-tex errors in the web tool. Subsequent
  containing-page HTML access succeeded. No PDF or broad lookup output
  is copied into this packet.

Elementary analytic tools used: beta and gamma integrals (with the
normalization derived), compact Taylor remainder estimates, Tonelli or
uniform convergence for finite measures, and the Cauchy derivative
estimate on disks contained in a larger sector. No boundary regularity,
PDE, scattering, or formalization theorem is required for Sections 1-7.

The inputs directory records the complete motivation and two complete
symbol/Born dependency texts. Those latter results are required only
for applying the abstract localized-symbol consequence to actual W.
The theorem does not use the unfrozen WORKING_ACTUAL_CONTRAST claims
as premises. An actual combined contrast application must include its
complete angular and completed-product transfer proofs separately.
