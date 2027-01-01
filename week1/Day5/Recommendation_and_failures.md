## Model Recommendation — Ansak Attar & Perfumes

### Business & Customer Questions

**Ansak Attar & Perfumes** (Faisalabad, Pakistan) is a fragrance and attar store selling via Cash on Delivery (COD) across Pakistan. Its approved context covers stock and pricing for Woody Oud Attar (PKR 1,850), Royal Musk Attar (PKR 1,450), Amber Santal Extrait (out of stock, 10-day restock), and Soft Office Musk (PKR 950), alongside scent notes and wear times, 3-bottle gift boxes and custom hampers, Faisalabad vs. out-of-city COD rates/timelines, 10% bundle rules, and 7-day exchange/cancellation policies. Customers ask 20 multilingual questions in **English (EN)**, **Roman Urdu (RU)**, and **Urdu (UR)** covering stock, pricing, longevity, restocks, gift boxes, COD fees, bundle stacking, leakage exchanges, and post-dispatch cancellations.

### Chosen Model & Supporting Numbers

I choose **Qwen3.5-4B** because I prioritize response accuracy and multilingual reliability over raw speed or VRAM savings. On the benchmark table:

* **Total Score:** **38 / 40** vs. **31 / 40** for Qwen3.5-2B (+7 points)
* **English Average:** **2.00 / 2** vs. **1.75 / 2**
* **Roman Urdu Average:** **2.00 / 2** vs. **1.50 / 2**
* **Urdu Average:** **1.67 / 2** vs. **1.33 / 2**



### Strengths

* Near-ceiling accuracy across the full 40-point rubric (**38 / 40**).


* Clean, consistent handling of English (**2.00**) and Roman Urdu (**2.00**) customer inquiries.


* Stronger Urdu performance than Qwen3.5-2B (**1.67** vs. **1.33**) with fewer policy leaks.



### Weaknesses

* **Peak GPU Memory:** **8.147 GB** summed across GPUs—more than double Qwen3.5-2B's **3.662 GB** (+4.485 GB, ~2.22x).


* **Average Response Time & Throughput:** **9.18s** average time vs. **7.25s** for Qwen3.5-2B (+1.93s / ~26.6% slower), with lower throughput (**9.47** overall tokens/sec vs. **14.16**).


### What to Test Next


* Benchmark quantized loading (e.g., 4-bit/8-bit) and batching/KV-cache settings to see if **8.147 GB** peak VRAM and **9.18s** average latency can be trimmed for production traffic.





5 Failures You Can Use for Task 3 (Grounded in Today's CSV)
Qwen3.5-2B — Q11 (RU) (score: 0)

Question: Faisalabad se bahar doosre shehar mein COD kitne din aur kitne charges mein aata hai?

Wrong answer: Claims it cannot give inter-city COD charges or delivery estimates because it only has Faisalabad details, then swaps the PKR 250 fee onto Faisalabad and says other-city charges are not fixed.

Cause: Grounding/attention failure plus meta leakage from the system context.

Harm to the business: Turns away out-of-city buyers asking for standard COD rates and creates pricing confusion.

Qwen3.5-2B — Q18 (UR) (score: 0)

Question: Leakage/exchange policy question in Urdu (saved with cp1252 mojibake in the CSV).

Wrong answer: Scored 0 for incorrect information (reason notes wrong/garbled exchange framing and a Cycle label/note).

Cause: Policy-condition conflation and weak Urdu generation under STORE_CONTEXT.

Harm to the business: Gives buyers inaccurate return/exchange rules, risking disputes and chargebacks.

Qwen3.5-4B — Q19 (UR) (score: 0)

Question: Order cancellation/edit after dispatch question in Urdu (saved with mojibake in the CSV).

Wrong answer: Incomplete answer followed by severe Urdu generation collapse and repetition.

Cause: Decoding/repetition loop at temperature=0.2 / max_new_tokens=250 in Urdu script.

Harm to the business: Leaves customers with an unreadable wall of text during time-sensitive cancellation requests.

Qwen3.5-2B — Q16 (UR) (score: 1)

Question: Royal Musk Attar notes and longevity question in Urdu (saved with mojibake in the CSV).

Wrong answer: Includes meta leaks and mistranslation in the Urdu response despite having the right core numbers.

Cause: Prompt/context leakage and imperfect Urdu lexical rendering.

Harm to the business: Breaks brand voice and makes the shop sound automated or poorly translated.

Qwen3.5-2B — Q17 (UR) (score: 1)

Question: 3-bottle gift box and handwritten note question in Urdu (saved with mojibake in the CSV).

Wrong answer: Scored 1 due to mistranslation in the Urdu reply.

Cause: Multilingual translation drift on gift-box phrasing.

Harm to the business: Creates hesitation on gift orders and requires manual human cleanup before sending.