# Tool record and limitations

- Native memory_init actually called for c018_original/C018_NATIVE_LEAD_001 before mathematical reasoning.
- Native memory_append and branch_update called for A1.
- Three actual search_arxiv_theorems calls are preserved in theorem_search_*.json. The first two returned off-topic results. The third returned small perturbation and other neighboring results with hypotheses/objects different from the new-sphere pressure lemma; none is imported as a carrying theorem.
- Public primary Martin 2019 PDF downloaded to sources/Martin2019.pdf and extracted using the already installed pdftotext executable. Its stress definitions and derivation were read. No software was installed.
- Actual installed-interpreter command:
  C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe -c "import sympy; print(sympy.__version__)"
  returned:
  Traceback (most recent call last):
    File "<string>", line 1, in <module>
  ModuleNotFoundError: No module named 'sympy'
- No alternate interpreter or package installation was attempted. check_exact_algebra.py was written using only fractions, math and json from the installed interpreter's standard library; exact_algebra_stdout.json is its actual output.
- The algebra script is not a PDE computation and does not certify any original far-field equality.
- No verifier call, Lean build, subagent, model launch, service action, external workspace read, Git operation or Goal change was performed.

