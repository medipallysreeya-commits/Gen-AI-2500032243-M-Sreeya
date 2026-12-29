# Step 1: Import required libraries
import os
import json
import time
import random
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai import errors

# Step 2: Load API key from .env
base_path = Path(__file__).parent

load_dotenv(base_path / ".env")

api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
fallback_model = os.getenv("GEMINI_FALLBACK_MODEL")  # optional, e.g. another supported model

if not api_key:
    raise ValueError("Gemini API key not found")

client = genai.Client(api_key=api_key)

print("Gemini API key loaded successfully")
print(f"Primary model: {model_name}" + (f" | Fallback: {fallback_model}" if fallback_model else ""))

# Step 3: Load existing golden set
with open(
    base_path / "golden_set.json",
    "r",
    encoding="utf-8-sig"
) as file:
    golden_set = json.load(file)

print("Total questions:", len(golden_set))

# Step 4: Zero-shot prompting
def zero_shot(question):
    return f"""
    Answer the following question accurately
    in 1-3 sentences.

    Question: {question}
    """

# Step 5: Few-shot prompting
def few_shot(question):
    return f"""
    Answer the following question accurately
    in 1-3 sentences.

    Example 1:
    Question: What is supervised learning?
    Answer: Supervised learning is a machine
    learning method that uses labelled data.

    Example 2:
    Question: What is overfitting?
    Answer: Overfitting occurs when a model
    performs well on training data but poorly
    on unseen data.

    Question: {question}
    Answer:
    """

# Step 6: Role prompting
def role_prompt(question):
    return f"""
    You are an expert in Generative AI
    and Large Language Models.

    Answer the following question accurately
    in 1-3 sentences.

    Question: {question}
    """

# Step 7: Generate Gemini response with retry + optional fallback
def generate_answer(prompt, max_retries=6, base_delay=2.0):
    models_to_try = [model_name]
    if fallback_model and fallback_model != model_name:
        models_to_try.append(fallback_model)

    last_error = None

    for active_model in models_to_try:
        for attempt in range(max_retries):
            try:
                response = client.models.generate_content(
                    model=active_model,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=0
                    )
                )

                if not response.text:
                    raise RuntimeError("Gemini returned no text")

                return response.text.strip()

            except errors.ServerError as exc:
                last_error = exc
                if exc.code not in (500, 502, 503, 504) or attempt == max_retries - 1:
                    break
                sleep_for = min(60.0, base_delay * (2 ** attempt)) + random.uniform(0, 1.0)
                print(f"  [{active_model}] {exc.code} overload; retrying in {sleep_for:.1f}s (attempt {attempt + 1}/{max_retries})")
                time.sleep(sleep_for)

            except errors.ClientError as exc:
                last_error = exc
                if exc.code != 429 or attempt == max_retries - 1:
                    raise
                sleep_for = min(60.0, base_delay * (2 ** attempt)) + random.uniform(0, 1.0)
                print(f"  [{active_model}] 429 rate limit; retrying in {sleep_for:.1f}s (attempt {attempt + 1}/{max_retries})")
                time.sleep(sleep_for)

    raise RuntimeError(f"All retry/fallback attempts failed: {last_error}")

# Step 8: Calculate keyword coverage
def keyword_score(answer, keywords):
    if not keywords:
        return 0.0

    answer = answer.lower()

    matched = sum(
        1 for keyword in keywords
        if keyword.lower() in answer
    )

    return (matched / len(keywords)) * 100

# Step 9: Define prompting techniques
techniques = {
    "Zero-shot": zero_shot,
    "Few-shot": few_shot,
    "Role prompting": role_prompt
}

checkpoint_path = base_path / "prompt_evaluation_checkpoint.jsonl"
completed_records = {}

if checkpoint_path.exists():
    with open(checkpoint_path, "r", encoding="utf-8") as cp:
        for line in cp:
            if line.strip():
                rec = json.loads(line)
                if rec.get("Status") == "ok":
                    completed_records[(rec["Technique"], rec["Question ID"])] = rec

detailed_results = []
results = []

# Step 10: Evaluate all techniques with checkpointing
with open(checkpoint_path, "a", encoding="utf-8") as cp:
    for name, prompt_function in techniques.items():
        scores = []

        print("\nEvaluating:", name)

        for item in golden_set:
            qid = item["id"]
            question = item["question"]
            expected = item["expected_answer"]
            keywords = item["keywords"]

            key = (name, qid)
            if key in completed_records:
                rec = completed_records[key]
                detailed_results.append(rec)
                scores.append(rec["Keyword Score (%)"])
                print(qid, "Score (cached):", rec["Keyword Score (%)"])
                continue

            prompt = prompt_function(question)

            try:
                answer = generate_answer(prompt)
                score = round(keyword_score(answer, keywords), 2)
                rec = {
                    "Technique": name,
                    "Question ID": qid,
                    "Question": question,
                    "Expected Answer": expected,
                    "Generated Answer": answer,
                    "Keyword Score (%)": score,
                    "Status": "ok"
                }
            except Exception as exc:
                score = 0.0
                rec = {
                    "Technique": name,
                    "Question ID": qid,
                    "Question": question,
                    "Expected Answer": expected,
                    "Generated Answer": f"ERROR: {exc}",
                    "Keyword Score (%)": score,
                    "Status": "error"
                }

            cp.write(json.dumps(rec, ensure_ascii=False) + "\n")
            cp.flush()

            detailed_results.append(rec)
            scores.append(score)

            print(qid, "Score:", score, f"({rec['Status']})")
            time.sleep(0.5)

        average_score = sum(scores) / len(scores) if scores else 0.0

        results.append({
            "Technique": name,
            "Total Questions": len(golden_set),
            "Full Keyword Matches": sum(score == 100 for score in scores),
            "Average Score (%)": round(average_score, 2)
        })

# Step 11: Display comparison table
df = pd.DataFrame(results)

print("\nPERFORMANCE COMPARISON")
print(df.to_string(index=False))

# Step 12: Save CSV results
df.to_csv(
    base_path / "prompt_comparison_summary.csv",
    index=False
)

pd.DataFrame(detailed_results).to_csv(
    base_path / "prompt_evaluation_results.csv",
    index=False
)

# Step 13: Visualize performance
plt.figure(figsize=(8, 5))

plt.bar(
    df["Technique"],
    df["Average Score (%)"],
    color=["royalblue", "seagreen", "mediumpurple"]
)
plt.xlabel("Prompting Techniques")
plt.ylabel("Average Keyword Score (%)")
plt.title("Gemini Prompting Techniques Comparison")
plt.ylim(0, 110)

for i, score in enumerate(df["Average Score (%)"]):
    plt.text(i, score + 1.5, f"{score:.2f}%", ha="center")

plt.savefig(
    base_path / "prompt_comparison.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()
print("\nEvaluation completed successfully.")