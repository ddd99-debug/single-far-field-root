# Actual request settings and observation limit

No model test or shared configuration edit was performed. The continuing native client launch has process-only model=gpt-6-astra and model_reasoning_effort=max. Its supported turn/start request explicitly sets model=gpt-6-astra and effort=max. The same original native thread is resumed only for context loading, with allowProviderModelFallback=false; this is not a Goal resume.

Each of the three new authors and two new nonauthor contexts was created with actual spawn arguments model=gpt-6-astra, reasoning_effort=max and fork_context=false. These saved arguments are request evidence. A role's own description of its identity is not backend evidence.

Same-context follow-through/clarification messages preserve their actual tool arguments, including target, message and interrupt=false where exposed. Those message operations do not expose separate model/effort override arguments. The text repeats the requested Astra/max setting, but that text is not a separately observed model execution parameter. The requests continue in the contexts initially configured above; server execution identity, hidden overrides/global queue and any unexposed fallback remain UNKNOWN. No extra model request was sent to resolve that uncertainty.

This qualification applies to the actual saved continuation messages, including R1/R2_CLARIFICATION002_ARGS.json. The new bytes were submitted for a bounded independent clarification check, not accepted by inheritance from the first reports. There is no fresh-verification-service or Lean request in this phase.
