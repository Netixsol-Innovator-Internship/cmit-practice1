# Ansak Attar & Perfumes — Local AI Customer Support Benchmark

**Author:** Shanzeb Shafique (AI & Backend Developer, Faisalabad, Pakistan)  
**Models Evaluated:** `Qwen/Qwen3.5-2B` vs. `Qwen/Qwen3.5-4B`  
**Languages Tested:** English (`EN`), Roman Urdu (`RU`), Urdu (`UR`) — 20 questions per model (40 total responses)

## 1. Overview
This capstone evaluates whether compact open-weight language models can reliably answer customer support inquiries for **Ansak Attar & Perfumes** (a Pakistani fragrance & attar D2C store operating via Cash on Delivery). Both models were tested against a fixed `STORE_CONTEXT` covering:
- Product catalog, stock status, and pricing (Woody Oud Attar, Royal Musk Attar, Amber Santal Extrait restock ETA, Soft Office Musk)
- Approved scent notes and wear-time estimates
- 3-bottle gift boxes, free handwritten notes, and custom Eid/wedding hampers
- Faisalabad vs. inter-city COD fees and delivery timelines
- 10% bundle discount rules, 7-day leakage/wrong-item exchange policies, and order cancellation windows

## 2. Benchmark Results (Task 2)
Both models were run with the same `STORE_CONTEXT`, `max_new_tokens=250`, and `temperature=0.2` (`do_sample=True`).

| Model | Total Score | Avg EN (0–2) | Avg RU (0–2) | Avg UR (0–2) | Avg Time (s) | Tokens/sec (overall) | Tokens/sec (mean row) | Peak GPU Memory (GB) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Qwen3.5-2B** | 31 / 40 | 1.75 | 1.50 | 1.33 | 7.25 | 14.16 | 13.36 | 3.662 |
| **Qwen3.5-4B** | **38 / 40** | **2.00** | **2.00** | **1.67** | 9.18 | 9.47 | 8.90 | 8.147 |

*Peak GPU memory is the sum of `torch.cuda.max_memory_allocated()` across all visible GPUs during inference.*

## 3. Model Recommendation (Task 3)
**Chosen Model:** **`Qwen/Qwen3.5-4B`**
- **Strengths:** Outperforms `Qwen3.5-2B` by **+7 points** overall (`38/40` vs. `31/40`), achieving perfect `2.00` averages in English and Roman Urdu and stronger Urdu performance (`1.67` vs. `1.33`).
- **Weaknesses & Trade-offs:** Higher peak GPU memory (`8.147 GB` vs. `3.662 GB`), slower average response time (`9.18s` vs. `7.25s`, `9.47` vs. `14.16` overall tok/s), and one Urdu repetition collapse failure (**Q19 — UR**).
- **Next Steps:** Test repetition penalties and output-length guardrails on Urdu prompts, and benchmark quantized loading (4-bit/8-bit) to reduce VRAM and latency.

## 4. Repository Structure
- `day4_40_answers_raw_with_scores.csv` — Raw 40 responses with manual `0–2` quality scores, reasons, latency, tokens/sec, and per-question peak GPU memory.
- `task2_comparison_table.csv` — Final aggregated Task 2 comparison table.
- `interview.md` — Business discovery Q&A notes (Scents of Heaven).
- `day4_capstone_draft.md` — Full capstone evaluation draft and scoring rubric.
- `day5.md` — Log of where and how AI was used throughout this project.

## 5. How to Reproduce
1. Run the Kaggle notebook cells loading `Qwen/Qwen3.5-4B` and `Qwen/Qwen3.5-2B` with `STORE_CONTEXT`, `max_new_tokens=250`, and `temperature=0.2`.
2. Export responses using `encoding="utf-8-sig"` to preserve Urdu script without `cp1252` corruption.
3. Run the Task 2 aggregation script on `day4_40_answers_raw_with_scores.csv` to reproduce `task2_comparison_table.csv`.

