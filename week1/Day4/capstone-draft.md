Capstone Draft — AI Customer Support Evaluation for Perfume & Attar E-Commerce

Author: Shanzeb Shafique (AI & Backend Developer, Faisalabad)

Project Focus: Grounded Small Language Model (SLM) Evaluation & Business Discovery for Fragrance D2C Stores

Status: Day 4 Draft (Manual Scoring Complete; Finalizing 3 Failure Causes & Next Iteration)

1. Executive Summary

This capstone evaluates whether compact open-weight language models—Qwen/Qwen3.5-2B and Qwen/Qwen3.5-4B—can safely and accurately power customer-support replies for a Pakistani perfume and attar online store (Noor Attar & Perfumes, Faisalabad). Using a strictly grounded STORE_CONTEXT system prompt and a 20-question multilingual benchmark (English, Roman Urdu, and Urdu; 40 total responses), both models were manually scored against a custom 0–2 rubric focused on factual accuracy, tone, language match, and policy leakage.

Alongside technical benchmarking, Day 4 included outreach to real fragrance/retail brands (Daffodil Perfumes, Scents N Stories, Scents of Heaven, and Perfect Textiles) and a business discovery interview with Scents of Heaven validating real-world concerns around scope guardrails, pricing, and ROI versus human support staff.

2. Business Context & Grounded Knowledge (STORE_CONTEXT)

To test whether models follow real business rules rather than guessing, all 20 benchmark questions were evaluated against this fixed store profile:

Store: Noor Attar & Perfumes (Faisalabad, Pakistan)

Catalog & Stock:

Woody Oud Attar (6ml): IN STOCK (PKR 1,850)

Royal Musk Attar (6ml): IN STOCK (PKR 1,450)

Amber Santal Extrait (50ml spray): OUT OF STOCK (restock expected in 10 days)

Soft Office Musk (3ml roll-on): IN STOCK (PKR 950)

Approved Scent Notes & Longevity:

Woody Oud Attar: agarwood, dry cedar, smoky amber (~8-10 hrs clothes, ~4-6 hrs skin)

Royal Musk Attar: white musk, iris, soft vanilla (~6-8 hrs clothes, ~3-5 hrs skin)

Gift Boxes: 3-bottle gift box (+PKR 350, free handwritten note on request); custom Eid/wedding hampers (min 5 bottles, 48 hrs prep).

Delivery & COD: COD across Pakistan. Faisalabad: 1-2 working days (PKR 150; FREE on orders >= PKR 3,500). Other cities: 3-5 working days (PKR 250).

Bundles & Policies:

2+ attars/sprays: 10% bundle discount (cannot stack with clearance).

Exchange/leakage: 7-day exchange only for damaged/leaking bottles or wrong item sent (unopened seal required for scent swaps); no cash refunds.

Order edits/cancellations: free before dispatch; not guaranteed once handed to courier.

Grounding Rule: Only state facts from STORE_CONTEXT. If info is missing, admit it and offer human support.

3. Technical Setup & Evaluation Methodology

Models Compared

Qwen/Qwen3.5-2B (torch_dtype="auto", device_map="auto")

Qwen/Qwen3.5-4B (torch_dtype="auto", device_map="auto")

Key Pipeline Findings

VRAM Check Resolved: Peak VRAM readings (~2.79 GB for 2B vs. ~5.20 GB for 4B) reflect BF16/FP16 tensor memory tracked by torch.cuda.max_memory_allocated(), not a truncated/partial model load. Adding getattr(model, "hf_device_map", None) confirms whether layers stayed on GPU.

Inference Controls: Used do_sample=False for reproducible comparisons and enable_thinking=False (with TypeError fallback) so models did not burn their token budget inside hidden reasoning blocks before answering.

Export Workflow: Split generation (day4_40_answers_raw.csv) from interactive manual scoring (day4_scored_answers.xlsx) with auto-saving after each row.

Benchmark Design (20 Questions × 2 Models = 40 Responses)

English (EN, Q1–Q8): Stock/price, scent notes & longevity, restock ETA, gift box + note, free COD threshold, bundle discount, refund policy, post-dispatch cancellation.

Roman Urdu (RU, Q9–Q14): Stock/price, restock ETA, out-of-city COD, wedding hamper prep, leakage exchange rule, clearance + bundle stacking.

Urdu (UR, Q15–Q20): Stock & Faisalabad COD, notes & longevity, free handwritten note, wrong-item exchange, pre-dispatch cancellation, bottle size & price.

5. Candidate Failure Cases (Finalize Your 5 in Your Own Words)

Qwen3.5-2B, Q11 (RU): Grounding / Refusal Mismatch: Claims it "sirf aapke diye gaye Faisalabad ke data ko store kar sakta hoon" and cannot give inter-city COD details, even though STORE_CONTEXT explicitly lists 3-5 working days and PKR 250 for other cities.
Qwen3.5-2B, Q19 (UR): Unusable Urdu, repetitive loop (items 2, 3, and 4 are identical) and circular instructions.
Qwen3.5-2B, Q16 (UR): meta leaks.

6. Business Outreach & Discovery Interview

Outreach Targets (Customized Messages Prepared)

Daffodil Perfumes — Fragrance D2C inquiry/DM automation & guided scent matching.

Scents N Stories — High-volume nationwide COD, bundle deals, and scent recommendations.

Scents of Heaven — Instant DM replies, restock/longevity FAQs, and policy-grounded support.

Perfect Textiles — Additional B2B/retail outreach message covering fabric specs, GSM/weave, MOQs, and inquiry routing.

Interview Summary — Scents of Heaven

Owner's Key Questions: How the AI enhances operations, how off-topic queries are blocked, total setup/monthly cost, and why choose AI over hiring a human support agent.

Takeaways for Capstone:

Business owners immediately worry about scope control (preventing off-topic replies via gateways and system prompts) and cost vs. human salary (~PKR 50,000+/month for a full-time agent vs. ~PKR 15,000/month starting running cost for an automated setup).

Setup estimates shared: one-time integration PKR 25,000–300,000+ and monthly running cost PKR 15,000–60,000+ depending on traffic and customization.

Core value proposition: instant response during peak traffic to prevent lost COD orders.
