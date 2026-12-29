import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("gpt2")
model = AutoModelForCausalLM.from_pretrained("gpt2")
model.eval()

prompts = [
    "Customer: Do you have this wool scarf in",
    "Thank you for your order! Your package will",
    "To get a discount, please enter the",
]

for prompt in prompts:
    inputs = tokenizer(prompt, return_tensors="pt")
    with torch.no_grad():
        logits = model(**inputs).logits[0, -1, :]
    probs = torch.softmax(logits, dim=-1)
    top_probs, top_ids = torch.topk(probs, 5)
    print(f"\nPrompt: {prompt!r}")
    for rank, (p, idx) in enumerate(zip(top_probs, top_ids), start=1):
        token_str = tokenizer.decode([idx.item()])
        print(f"  {rank}. {token_str!r:<15} ({p.item() * 100:.2f}%)")