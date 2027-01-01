### 1. Business Problem (0:45)

> "For **Ansak Attar & Perfumes** in Faisalabad, late or inaccurate replies on WhatsApp, Instagram, and web chats cost COD orders. Customers ask about stock and prices, like Woody Oud Attar, Royal Musk Attar, Soft Office Musk, and Amber Santal restocks—plus scent notes, gift boxes, Faisalabad vs. inter-city COD fees, bundle discounts, and 7-day exchange or cancellation rules across **English, Roman Urdu, and Urdu**."

### 2. Comparison Table (1:00)

> "We benchmarked **Qwen3.5-2B** and **Qwen3.5-4B** across 20 multilingual prompts each (40 total) using the same `STORE_CONTEXT`, `max_new_tokens=250`, and `temperature=0.5` (`do_sample=True`)."

| Model | Total Score | Avg EN (0–2) | Avg RU (0–2) | Avg UR (0–2) | Avg Time (s) | Tokens/sec (overall) | Tokens/sec (mean row) | Peak GPU Memory (GB) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Qwen3.5-2B** | 31 / 40 | 1.75 | 1.50 | 1.33 | 7.25 | 14.16 | 13.36 | 3.662 |
| **Qwen3.5-4B** | 38 / 40 | 2.00 | 2.00 | 1.67 | 9.18 | 9.47 | 8.90 | 8.147 |

### 3. Two Failures & Adjustments (1:15)

> "Two failure patterns shaped our run setup:
> 1. **Incomplete replies:** Short generation caps cut off explanations, so we raised `max_new_tokens` to **250** for both models.
> 2. **Temperature / sampling:** We switched on sampling with **`temperature=0.5`** (`do_sample=True`) to avoid overly rigid outputs while keeping grounding tight—though even at `0.5`, Urdu generation still needs stricter repetition guardrails."
> 
> 

### 4. Good vs. Bad Answer From the Notebook (1:00)

* **Good Answer — Qwen3.5-4B, Q1 (EN, Score: `2/2`):**
*Question:* *"Do you have Woody Oud Attar in stock for COD in Faisalabad, and what is the price?"*
*Answer:* Confirms Woody Oud Attar (6ml) is in stock for COD in Faisalabad at **PKR 1,850**, with **1–2 working days** delivery, **PKR 150** fee, and **free delivery at PKR 3,500+**.
* **Bad Answer — Qwen3.5-4B, Q19 (UR, Score: `0/2`):**
*Question:* Post-dispatch order cancellation/edit question in Urdu.
*Answer:* Incomplete guidance that degenerated into severe Urdu repetition/collapse (and note: re-exporting CSVs as `utf-8-sig` without Excel `cp1252` saves will keep the Urdu script intact on screen).

### 5. Decision (1:00)

> "I choose **Qwen3.5-4B** because it leads on quality—**38/40 vs. 31/40**, **2.00** in English, **2.00** in Roman Urdu, and **1.67** in Urdu. Its trade-offs are clear and documented in our weaknesses: **8.147 GB** peak GPU memory vs. **3.662 GB**, **9.18s** average time vs. **7.25s** (**9.47** vs. **14.16** overall tok/s), and the **Q19 (UR)** collapse. Next, I'd test repetition penalties/length caps on Urdu and quantization/caching to cut VRAM and latency."