# Actual tool failures

2026-09-27: the explicitly permitted installed Python interpreter executed, but imports reported no numpy, scipy, mpmath or sympy. No packages or replacement interpreter were installed.

The already installed MATLAB R2024b executable was called once with -batch real_geometry_test. It exited before any script execution: `License checkout failed. License Manager Error -8. The license file in use is invalid. Licensing error: -8,523. ERROR: MATLAB error Exit Status: 0x00000001.` No license, configuration, activation or service action was taken. This is a tooling failure, not mathematical evidence.

The preserved MATLAB source is unexecuted. Only the separately named pure-stdlib diagnostic may produce numerical evidence.
