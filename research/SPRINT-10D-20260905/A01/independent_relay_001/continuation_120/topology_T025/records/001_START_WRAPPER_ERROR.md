# Current wrapper error, no author request issued

The first dispatch wrapper wrote STATIC_OBJECT_AND_ORIGINAL_SOURCE.md and records/000_START.md, then failed with `failed to serialize JavaScript value: expected value at line 1 column 1` while attempting to reuse an unavailable cross-turn functions store value for the workspace root. No spawn/send call had executed. The correction uses the explicit current workspace path supplied by the user/environment. This is a tool-state serialization error, not a permission denial or mathematical failure; no denied capability is retried.
