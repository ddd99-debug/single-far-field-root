# Operational finalizer failure and exact repair

The first actual command `node results/c018_topology/T011/finalize_stage.cjs` returned exit1 in tool chunk ca3e8e. It failed at line3 before any finalizer write:

```text
const root=process.cwd(),stage=path.resolve('results/c018_topology/T011');
           ^
ReferenceError: Cannot access 'process' before initialization
    at Object.<anonymous> (.../results/c018_topology/T011/finalize_stage.cjs:3:12)
Node.js v24.21.0
```

Cause: a later local `const process` shadowed Node's `process` binding throughout the module. The successful syntax-only checks did not execute this name lookup and were not runtime verification. The complete failed script bytes are preserved in FINALIZER_FAILED_001.cjs. Repair: rename only that local metadata object and its three uses to stageProcess. The global process.cwd call remains unchanged. No mathematical proof, packet, review, source, argument or service return was edited; no installation/configuration change occurred. This is a metadata tool error, not a mathematical or verifier rejection. The repaired command and its actual return are recorded separately.
