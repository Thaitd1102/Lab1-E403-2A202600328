
import os
import time
from typing import Any, Callable
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv() 
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ---------------------------------------------------------------------------
# Estimated costs per 1K OUTPUT tokens (USD) — update if pricing changes
# ---------------------------------------------------------------------------
COST_PER_1K_OUTPUT_TOKENS = {
    "gpt-4o": 0.010,
    "gpt-4o-mini": 0.0006,
}

OPENAI_MODEL = "gpt-4o"
OPENAI_MINI_MODEL = "gpt-4o-mini"


# ---------------------------------------------------------------------------
# Task 1 — Call GPT-4o
# ---------------------------------------------------------------------------
def call_openai(
    prompt: str,
    model: str = OPENAI_MODEL,
    temperature: float = 0.7,
    top_p: float = 0.9,
    max_tokens: int = 256,
) -> tuple[str, float]:
    start_time = time.time()
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens,
    )
    latency = time.time() - start_time
    response_text = response.choices[0].message.content
    return response_text, latency
 
# ---------------------------------------------------------------------------
# Task 2 — Call GPT-4o-mini
# ---------------------------------------------------------------------------
def call_openai_mini(
    prompt: str,
    temperature: float = 0.7,
    top_p: float = 0.9,
    max_tokens: int = 256,
) -> tuple[str, float]:
    return call_openai(
        prompt=prompt,
        model=OPENAI_MINI_MODEL, # Biến này đã có sẵn ở đầu file template
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens)

# ---------------------------------------------------------------------------
# Task 3 — Compare GPT-4o vs GPT-4o-mini
# ---------------------------------------------------------------------------
def compare_models(prompt: str) -> dict:
    res_4o, lat_4o = call_openai(prompt)
    res_mini, lat_mini = call_openai_mini(prompt)
    word_count = len(res_4o.split())
    estimated_tokens = word_count / 0.75
    cost_4o = (estimated_tokens / 1000 ) * COST_PER_1K_OUTPUT_TOKENS["gpt-4o"]
    return {
        "gpt4o_response": res_4o,
        "mini_response": res_mini,
        "gpt4o_latency": lat_4o,
        "mini_latency": lat_mini,
        "gpt4o_cost_estimate": cost_4o
    } 
  
# ---------------------------------------------------------------------------
# Task 4 — Streaming chatbot with conversation history
# ---------------------------------------------------------------------------
def streaming_chatbot() -> None:
    history = []
    print("Chatbot sẵn sàng! Gõ 'quit' hoặc 'exit' để thoát")
    while True:
        user_input = input("\nBạn: ").strip()

        if user_input.lower() in ["quit", "exit"]:
            print("Tạm biệt")
            break
        history.append({"role": "user", "content": user_input})

        context = history[-6:]

        print("AI: ", end="", flush=True)

        stream = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=context,
            stream=True 
        )
   
        assistant_reply = ""
        for chunk in stream:
            
            delta = chunk.choices[0].delta.content or ""
            print(delta, end="", flush=True) 
            assistant_reply += delta
    
        history.append({"role": "assistant", "content": assistant_reply})
        print() 
 
# ---------------------------------------------------------------------------
# Bonus Task A — Retry with exponential backoff
# ---------------------------------------------------------------------------
def retry_with_backoff(fn: Callable, max_retries: int = 3, base_delay: float = 0.1) -> Any:
    for attempt in range(max_retries + 1):
        try:
            return fn()
        except Exception as e:
            if attempt == max_retries: raise e
            time.sleep(base_delay * (2 ** attempt))
# ---------------------------------------------------------------------------
# Bonus Task B — Batch compare
# ---------------------------------------------------------------------------
def batch_compare(prompts: list[str]) -> list[dict]:
    results = []
    for p in prompts:
        res = compare_models(p)
        res["prompt"] = p
        results.append(res)
    return results
# ---------------------------------------------------------------------------
# Bonus Task C — Format comparison table
# ---------------------------------------------------------------------------
def format_comparison_table(results: list[dict]) -> str:
    header = f"{'Prompt':<20} | {'GPT-4o Latency':<15} | {'Mini Latency':<15}"
    rows = [header, "-" * len(header)]
    for r in results:
        rows.append(f"{r['prompt'][:17]+'...':<20} | {r['gpt4o_latency']:<15.2f} | {r['mini_latency']:<15.2f}")
    return "\n".join(rows)
# ---------------------------------------------------------------------------
# Entry point for manual testing
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # 1. Test nhanh Task 1 & Task 3 (So sánh model)
    print("=== [TEST] TASK 1 & 3: COMPARING MODELS ===")
    test_prompt = "Explain the difference between temperature and top_p in one sentence."
    result = compare_models(test_prompt)
    
    # In kết quả so sánh đẹp mắt
    print(f"GPT-4o Latency: {result['gpt4o_latency']:.2f}s | Cost: ${result['gpt4o_cost_estimate']:.5f}")
    print(f"Mini Latency:  {result['mini_latency']:.2f}s")
    print(f"GPT-4o Response: {result['gpt4o_response'][:100]}...") # Cắt bớt cho gọn

    # 2. Chạy Chatbot tương tác (Task 4)
    print("\n" + "="*40)
    print(" STARTING STREAMING CHATBOT (TASK 4) ")
    print(" Gợi ý: Hãy giới thiệu tên để test trí nhớ của AI!")
    print("="*40)
    
    streaming_chatbot()