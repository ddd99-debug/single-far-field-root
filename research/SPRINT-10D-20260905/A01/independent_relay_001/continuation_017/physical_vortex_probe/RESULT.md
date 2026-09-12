# Bounded physical sphere probe

Status: HEURISTIC_ONLY; neither an existence certificate nor a zero exclusion.

The code evaluates the actual coefficient-one plane-wave scattering series for a sound-soft ball at k=1, truncated at 64 outgoing spherical harmonics. It uses only the existing Python standard library. The test searched meridional complex roots outside balls of radii 1, 2, 3, 5 and 8, with 323 initial guesses per radius. No candidate root passed the Newton test. Thus the probe supplied no physical vortex counterexample and no extra zero boundary. It does not prove any nonvanishing statement; Newton failure, grid coverage and floating-point cutoffs cannot do so.

The purpose was to test whether the general phase-lift shortcut could be refuted by a simple genuinely physical field, rather than only by an auxiliary standing wave. The negative search result closes no general implication. No larger scan or interval certificate was manufactured from it. Original uniqueness remains unresolved.

Actual command: installed Rethlas Python, -X utf8 -B, probe.py. Tool receipt d84c6f returned exit 0; OUTPUT.json contains all five raw result rows. NumPy, SciPy and SymPy were checked and found absent in that interpreter; none was installed. No assertion relies on their absence.
