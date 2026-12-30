## Entry 2 — Day 3: Slow/Interrupted Generation & Thinking-Block Truncation (2026-12-30)
- **Symptom 1:** `model_2b.generate()` in Task 6 stalled/timed out with a `KeyboardInterrupt` when running 6 generations back-to-back at `max_new_tokens=150`.
- **Symptom 2:** In Task 2, `Qwen3.5-4B` spent all 120 tokens inside its `Thinking Process:` block without outputting the final customer reply.
- **Root Cause:** `causal_conv1d` and `flash-linear-attention` were not installed in the Kaggle environment (falling back to slower reference PyTorch), and `Qwen3.5` enables thinking tokens by default unless turned off.
- **Fix:** Passed `enable_thinking=False` to `apply_chat_template()` for direct, comparable replies, reduced `max_new_tokens=80` for Task 6 temperature sweeps, and added `flush=True` timing prints to monitor progress per generation.
- **Verification:** All 6 temperature comparison generations completed in ~5.4–5.5s each and saved cleanly to `day3_temperature_comparison.csv`.