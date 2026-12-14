import numpy as np
from llm_sdk import Small_LLM_Model
from .parser import Prompt, FunctionDef

def _build_prompt(functions: list[FunctionDef], question: str) -> str:
    """Wrap the task in Qwen's chat template, with thinking disabled."""
    system = (
        "You are a function-calling assistant. Given these functions:\n"
        "You are provided with function signatures within <tools></tools> XML tags:\n"
        f"<tools>\n{'[' + ','.join(f.model_dump_json() for f in functions) + ']'}</tools>\n"
        'Answer ONLY with JSON: {"name": ..., "parameters": {...}}'
    )
    return (
        f"<|im_start|>system\n{system}<|im_end|>\n"
        f"<|im_start|>user\n{question}<|im_end|>\n"
        
        "<|im_start|>assistant\n<think>\n\n</think>\n\n"
    )


def generate(prompts: list[Prompt], func_defs: list[FunctionDef]) -> None:
    model: Small_LLM_Model = Small_LLM_Model()
    print("-- RESPONSE --")
    end: int = model.encode("<|im_end|>")[0].tolist()[0]
    for p in prompts:
        ids: list[int] = model.encode(_build_prompt(func_defs, p.prompt))[0].tolist()
        print("----")
        for _ in range(80):
            logits: list[float | int] = model.get_logits_from_input_ids(ids)
            next_id: int = int(np.argmax(logits))
            if next_id == end:
                print("STOPPED")
                break
            ids.append(next_id)
            print(model.decode([next_id]), end="")
        print("\n----")
    print("\n-- --")