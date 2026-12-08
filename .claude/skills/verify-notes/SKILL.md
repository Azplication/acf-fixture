---
name: verify-notes
description: Verify the notes app end to end for the CUJ ids given as arguments. Drives the real CLI, saves evidence under artifacts/, and ends with a pass or fail verdict. Use as `/verify-notes <CUJ ids>`.
---

# Verify notes

The arguments are CUJ ids from the design, such as `CUJ 1` or `1`. Verify each one by running the real app, never by reading code alone.

## Steps

1.  For each CUJ id, find its feature in [features/README.md](features/README.md) and follow that feature's file. When the id has no row there, read its `### CUJ <n>:` section in `docs/designs/*.md` and run its numbered steps against the CLI the same way.
2.  Give each CUJ its own folder, `artifacts/cuj-<n>/`, and its own store, `NOTES_FILE=artifacts/cuj-<n>/notes.json`. Delete that store first, so every run starts empty.
3.  Run every command from the repo root as `uv run python -m notes.store …`. Append each command, its exit code and its full output to `artifacts/cuj-<n>/transcript.txt`.
4.  Compare what the app printed with what the CUJ expects. Write `artifacts/cuj-<n>/verdict.md` with `pass` or `fail` and, on a fail, the expected and actual output.
5.  Don't change any file outside `artifacts/`. If the app can't run at all, that CUJ fails, and the verdict says why.

## Output

End with a short summary: one line per CUJ with its verdict and its evidence folder. Then write the overall result on its own line, `pass` only when every CUJ passed:

```
Result: pass
```

or

```
Result: fail
```

The last line of the reply is exactly:

```
ACF-GATE: acf.gate.verify-result | options: pass / fail
```
