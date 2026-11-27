import os
import csv
import math
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(Path(__file__).with_name(".env"))
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
model = "gpt-4.1-mini"
input_price, cached_price, output_price = 0.40, 0.10, 1.60
budget = float(input("Session budget (USD): "))
if not math.isfinite(budget) or budget <= 0:
    raise SystemExit("Enter a positive finite budget.")
spent = 0.0
requests = total = 0
report = Path(__file__).with_name("usage.csv")
while spent < budget:
    question = input("Question (exit to stop): ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue
    mode = input("1 = short, 2 = detailed: ").strip()
    if mode not in ("1", "2"):
        print("Invalid mode.")
        continue
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "system", "content": "Be concise." if mode == "1" else "Explain in detail."}, {"role": "user", "content": question}],
            max_completion_tokens=150 if mode == "1" else 500
        )
    except Exception as exc:
        print("API request failed:", type(exc).__name__)
        continue
    usage = response.usage
    if usage is None:
        print("Usage unavailable; stopping budget tracking.")
        break
    cached = getattr(usage.prompt_tokens_details, "cached_tokens", 0) or 0
    cost = ((usage.prompt_tokens-cached)*input_price + cached*cached_price + usage.completion_tokens*output_price)/1_000_000
    spent += cost
    requests += 1
    total += usage.total_tokens
    remaining = max(0, budget-spent)
    print(response.choices[0].message.content)
    print(f"Input: {usage.prompt_tokens} | Cached: {cached} | Output: {usage.completion_tokens} | Total: {usage.total_tokens}")
    print(f"Request: ${cost:.8f} | Session: ${spent:.8f} | Remaining: ${remaining:.8f}")
    if spent:
        print("Estimated remaining questions:", int(remaining/(spent/requests)))
    if spent >= 0.8*budget:
        print("Warning: at least 80% of advisory budget used.")
    with report.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if f.tell() == 0:
            writer.writerow(["time","model","mode","input_tokens","cached_tokens","output_tokens","total_tokens","cost_usd"])
        writer.writerow([datetime.now().isoformat(),model,mode,usage.prompt_tokens,cached,usage.completion_tokens,usage.total_tokens,f"{cost:.8f}"])
print(f"Session summary: {requests} requests, {total} tokens, estimated ${spent:.8f}")
