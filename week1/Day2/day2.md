# Day 2 Report: How an LLM Reads Text
**Date:** Tuesday, 29 December 2026

## 1. Prediction (Task 1)
Before running the tokenizers, I predicted that **Urdu** would require the most tokens, **Roman Urdu** would be in the middle, and **English** would use the fewest—because most LLM tokenizers are trained heavily on English text.

## 2. Token Counts: English vs. Roman Urdu vs. Urdu (Tasks 2, 3 & 5)
Measured across 10 wool-scarf customer support sentences in all three forms (`my_token_counts.csv`):

| Language | `cl100k_base` Avg | `cl100k_base` Sum | `gpt2` Avg | `gpt2` Sum |
| :--- | :---: | :---: | :---: | :---: |
| English (EN) | 8.8 | 88 | 8.9 | 89 |
| Roman Urdu (RU) | 12.7 | 127 | 14.6 | 146 |
| Urdu (UR) | 35.7 | 357 | 50.1 | 501 |

**Takeaway:** Urdu script uses **~4.1×** more tokens than English on `cl100k_base` and **~5.6×** more on `gpt2`, directly increasing API cost and latency.

## 3. Spelling Comparison Table (Task 4)
| Word | Spelling | `cl100k_base` | `gpt2` |
| :--- | :--- | :---: | :---: |
| price | `price` | 1 | 1 |
| price | `pryce` | 3 | 2 |
| price | `p r i c e` | 5 | 5 |
| delivery | `delivery` | 1 | 2 |
| delivery | `delivry` | 3 | 3 |
| delivery | `dlvry` | 3 | 3 |
| discount | `discount` | 1 | 2 |
| discount | `disount` | 2 | 2 |
| discount | `discont` | 2 | 2 |
| scarf | `scarf` | 2 | 2 |
| scarf | `skarf` | 2 | 2 |
| scarf | `scarff` | 2 | 2 |

**Takeaway:** Misspellings and extra spacing break dictionary tokens into multiple subwords, inflating token counts.

## 4. Next-Word Prediction Results (Task 6)
```text
Loading weights: 100%|█████████████████████████████████████████████████████████| 148/148 [00:00<00:00, 148.07it/s]

Prompt: 'Customer: Do you have this wool scarf in'
1. ' your'         (54.70%)
2. ' stock'        (20.18%)
3. ' the'          (5.84%)
4. ' mind'         (1.87%)
5. ' a'            (1.22%)

Prompt: 'Thank you for your order! Your package will'
1. ' arrive'       (54.26%)
2. ' be'           (29.41%)
3. ' ship'         (6.52%)
4. ' go'           (1.02%)
5. ' include'      (0.63%)

Prompt: 'To get a discount, please enter the'
1. ' code'         (38.63%)
2. ' promo'        (10.11%)
3. ' coupon'       (5.86%)
4. ' discount'     (4.89%)
5. ' number'       (3.66%)