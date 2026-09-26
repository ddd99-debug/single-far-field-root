# C3 reproducibility

All commands run from the generation workspace. Use the authorized installed interpreter; no packages are required or installed.

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'tasks/C3/exact_geometry_test.py'
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'tasks/C3/finite_wave_diagnostic.py' --nt 12 --np 20 --eta 0.75 --out 'tasks/C3/response_12x20.json'
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'tasks/C3/finite_wave_diagnostic.py' --nt 20 --np 40 --eta 0.75 --out 'tasks/C3/response_20x40.json'
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'tasks/C3/finite_wave_diagnostic.py' --nt 20 --np 40 --eta 0.55 --out 'tasks/C3/response_20x40_eta055.json'
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'tasks/C3/finite_wave_diagnostic.py' --nt 28 --np 48 --eta 0.55 --out 'tasks/C3/response_28x48_eta055.json'
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'tasks/C3/finite_wave_diagnostic.py' --nt 32 --np 64 --eta 0.55 --out 'tasks/C3/response_32x64_eta055.json'
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'tasks/C3/radial_balance.py' 'tasks/C3/response_28x48_eta055_states.json' 'tasks/C3/radial_balance_28x48.json'
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'tasks/C3/smooth_wall_repair.py' 'tasks/C3/response_28x48_eta055_states.json' 'tasks/C3/smooth_repair_28x48.json'
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'tasks/C3/repaired_response.py' 'tasks/C3/response_28x48_eta055_states.json' 'tasks/C3/repaired_response_20x40.json'
```

The first three actual historical runs predated adding source-state serialization; their JSON is preserved exactly as produced. Rerunning the current script adds the corresponding states and a state-path field without changing the numerical method. Runtime values can differ. All floating-point results are diagnostic, with no validated continuum bound. The N=2048 run is substantially slower than the smaller grids.

The scripts encode the complete geometry, source positions, source depth, exact unit incident load, dense interaction kernel, pivoting solve, analytic field derivatives, far-field quadrature and off-grid validation. The MFS scattered field satisfies the PDE/radiation exactly mathematically, but finite precision and nonzero boundary error prevent identifying it with the exact physical solution without further estimates.

Do not overwrite these historical files when conducting a later independent check; use new output filenames. No verifier call was made by this lane.
