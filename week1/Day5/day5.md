# Day 5 — Where AI Was Used and For What

**Author:** Shanzeb Shafique  
**Project:** Ansak Attar & Perfumes — Local AI Customer Support Capstone (`Qwen3.5-2B` vs. `Qwen3.5-4B`)

Below is a transparent log of where I used AI assistance during this project and what remained strictly human-owned.

## 1. Benchmark & Notebook Code
- **What AI helped with:**
  - Updating Hugging Face generation cells to align `STORE_CONTEXT`, `max_new_tokens=250`, and `temperature=0.2` (`do_sample=True`) across both models.
  - Adding per-question CUDA memory tracking (`torch.cuda.reset_peak_memory_stats()`, `max_memory_allocated()` summed across all visible GPUs) and `tokens_per_sec` logging.
  - Writing the Kaggle-ready pandas script to read `day4_40_answers_raw_with_scores.csv` (handling `cp1252`/`utf-8-sig` encoding fallbacks) and generate `task2_comparison_table.csv`.
  - Suggesting checkpointed CSV saving so long runs do not lose progress on disconnect.

## 2. Business Outreach & Interview Formatting
- **What AI helped with:**
  - Drafting tailored outreach messages for local fragrance and textile brands (**Perfect Textiles**, **Scents N Stories**, and **Scents of Heaven**).
  - Reformatting raw Roman Urdu/English discovery interview notes with **Scents of Heaven** into a clean Markdown Q&A format for `interview.md`.

## 3. Reporting, Writing & Presentation Prep
- **What AI helped with:**
  - Structuring `day4_capstone_draft.md`, the one-page Task 3 recommendation, and the Task 4 5-minute presentation script and Q&A prep.
  - Generating `README.md` and this `day5.md` AI usage log.

## 4. What Remained Human-Owned
- Defining the real business context (`STORE_CONTEXT`), pricing tiers, and Pakistani COD/exchange policies.
- Executing the GPU benchmark runs in Kaggle and saving the raw outputs.
- **Manually scoring all 40 responses** (`0–2` rubric) and writing the failure reasons in the score sheet.
- Conducting the live business discovery conversation with **Scents of Heaven**.
- Making the final model selection (**`Qwen/Qwen3.5-4B`**) based on the quality vs. latency/VRAM trade-off.