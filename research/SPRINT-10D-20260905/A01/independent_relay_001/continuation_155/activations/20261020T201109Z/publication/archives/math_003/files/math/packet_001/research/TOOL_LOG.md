# Ordinary tool record

- Native memory_init returned memory/c155 in the exact current workspace;
  path checked before any mathematical derivation.
- python -I results/c155/scripts/input_audit.py returned exit 1 with empty
  stdout/stderr. Get-Command identified python as the WindowsApps launcher.
  No installation or permission change attempted. The same read-only audit
  was implemented using the already installed Node v24.21.0.
- On-disk .codex/config.toml records the requested gpt-6-astra/ultra but
  contains base multi-agent settings. It is not the effective invocation
  configuration. The user's current task states invocation-local overrides
  disable both multi_agent features and agents.enabled. This author has
  made no model-containing subprocess, CLI, subagent, verifier or Horizon
  invocation. Provider backend/priority attestation is unobserved.
- The theorem-search implementation inside mcp/server.py was inspected:
  search_arxiv_theorems posts retrieval queries to leansearch.net/thm/search.
  No verifier helper was invoked. Searches are grounding, not proof oracles.
