from llm_sdk import Small_LLM_Model

model = Small_LLM_Model()
ids: list[int] = model.encode("The capital of France is").tolist()[0]
print("input ids:", ids)

for _ in range(15):
    logits = model.get_logits_from_input_ids(ids)
    next_id = max(range(len(logits)), key=lambda i: logits[i])  # greedy
    ids.append(next_id)
    print(repr(model.decode([next_id])), end=" ", flush=True)

print("\n---\n", model.decode(ids))