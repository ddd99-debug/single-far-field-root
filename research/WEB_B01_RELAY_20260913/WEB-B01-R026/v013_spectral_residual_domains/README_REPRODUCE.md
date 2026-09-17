# Replay

Python 3 standard library only. From this directory run:

    python verify_spectral_residual_domains.py --out /path/to/new-directory

The target raw file must not exist. INPUT.json lists four full source-byte identities.
Compare the resulting spectral_residual_domain_checks.json with run1/ and stdout with checks.txt.
The script checks only the listed exact algebra. It does not compute the spectral curve, a physical zero,
the actual pole locations, a tail cutoff, a low-row rank or the general proof.
No old solver is invoked. Publication and independent review are separate from this replay.
