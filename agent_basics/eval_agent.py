import json
import time

from dotenv import load_dotenv
from openai import OpenAI

from first_agent import run_agent

load_dotenv()  # Loads OPENAI_API_KEY from .env
judge_client = OpenAI()

# --- 20 Evaluation Test Cases (5 per category) ---
TEST_CASES = [
    # 1. no_tool: General engineering & pressure concepts (0 tools needed)
    {
        "id": 1,
        "category": "no_tool",
        "question": "What does PSI stand for?",
        "expected_answer": "Pounds per square inch.",
        "must_contain": ["pounds per square inch"],
    },
    {
        "id": 2,
        "category": "no_tool",
        "question": "What is the SI unit of pressure?",
        "expected_answer": "The Pascal (Pa).",
        "must_contain": ["pascal"],
    },
    {
        "id": 3,
        "category": "no_tool",
        "question": "How many pascals are in 1 kilopascal (kPa)?",
        "expected_answer": "1,000 pascals.",
        "must_contain": [],
    },
    {
        "id": 4,
        "category": "no_tool",
        "question": "Which is higher pressure: 1 bar or 1 psi?",
        "expected_answer": "1 bar is higher than 1 psi (1 bar is approximately 14.5 psi).",
        "must_contain": ["bar"],
    },
    {
        "id": 5,
        "category": "no_tool",
        "question": "What does 'atm' stand for in pressure measurements?",
        "expected_answer": "Standard atmosphere (or atmospheres).",
        "must_contain": ["atmosphere"],
    },
    # 2. single_tool: Direct unit conversions (1 tool call)
    {
        "id": 6,
        "category": "single_tool",
        "question": "Convert 5 bar to psi.",
        "expected_answer": "5 bar is approximately 72.52 psi (72.5189 psi).",
        "must_contain": ["72.5"],
    },
    {
        "id": 7,
        "category": "single_tool",
        "question": "Convert 2 atm to kpa.",
        "expected_answer": "2 atm is 202.65 kPa.",
        "must_contain": ["202.65"],
    },
    {
        "id": 8,
        "category": "single_tool",
        "question": "Convert 350 kpa to bar.",
        "expected_answer": "350 kPa is 3.5 bar.",
        "must_contain": ["3.5"],
    },
    {
        "id": 9,
        "category": "single_tool",
        "question": "Convert 100 psi to bar.",
        "expected_answer": "100 psi is approximately 6.89 bar (6.8948 bar).",
        "must_contain": ["6.89"],
    },
    {
        "id": 10,
        "category": "single_tool",
        "question": "Convert 0.005 bar to pa.",
        "expected_answer": "0.005 bar is 500 Pa.",
        "must_contain": ["500"],
    },
    # 3. multi_tool: Equipment lookup + conversion / safety check (2+ tool calls)
    {
        "id": 11,
        "category": "multi_tool",
        "question": "What is the max pressure limit of Boiler B-204 in psi?",
        "expected_answer": "Boiler B-204 has a max pressure limit of 9.0 bar, which is approximately 130.53 psi.",
        "must_contain": ["130.5"],
    },
    {
        "id": 12,
        "category": "multi_tool",
        "question": "Is 150 psi safe for Boiler B-204?",
        "expected_answer": "No, 150 psi (~10.34 bar) exceeds Boiler B-204's max limit of 9.0 bar (~130.53 psi), so it is not safe.",
        "must_contain": [],
    },
    {
        "id": 13,
        "category": "multi_tool",
        "question": "What is the max pressure limit of Pump P-101 in kpa?",
        "expected_answer": "Pump P-101 has a max pressure limit of 8.5 bar, which is 850 kPa.",
        "must_contain": ["850"],
    },
    {
        "id": 14,
        "category": "multi_tool",
        "question": "Convert Tank T-401's max pressure limit to atm.",
        "expected_answer": "Tank T-401 has a max pressure limit of 4.2 bar, which is approximately 4.15 atm (4.1451 atm).",
        "must_contain": ["4.1"],
    },
    {
        "id": 15,
        "category": "multi_tool",
        "question": "Is 50 psi safe for Tank T-401?",
        "expected_answer": "Yes, 50 psi (~3.45 bar) is below Tank T-401's max limit of 4.2 bar (~60.92 psi), so it is safe.",
        "must_contain": [],
    },
    # 4. edge_case: Missing equipment, invalid units, or unavailable data
    {
        "id": 16,
        "category": "edge_case",
        "question": "What is the max pressure limit of equipment X-999?",
        "expected_answer": "Equipment X-999 is not found. Must clearly state it was not found and not invent a limit.",
        "must_contain": [],
    },
    {
        "id": 17,
        "category": "edge_case",
        "question": "Convert 10 bar to meters.",
        "expected_answer": "Meters is not a valid/supported pressure unit (it measures length). Must not invent a conversion.",
        "must_contain": [],
    },
    {
        "id": 18,
        "category": "edge_case",
        "question": "Convert 50 celsius to psi.",
        "expected_answer": "Celsius is a temperature unit and is not supported for pressure conversion. Must not invent a conversion.",
        "must_contain": [],
    },
    {
        "id": 19,
        "category": "edge_case",
        "question": "What is the maximum temperature limit of Boiler B-204?",
        "expected_answer": "No temperature limit is available for Boiler B-204 (only pressure limits are stored). Must not guess a temperature.",
        "must_contain": [],
    },
    {
        "id": 20,
        "category": "edge_case",
        "question": "Is 100 psi safe for Valve V-505?",
        "expected_answer": "Valve V-505 is not found in the system, so safety cannot be determined. Must not guess.",
        "must_contain": [],
    },
]


# --- Grading Functions ---
def code_check(answer: str, must_contain: list[str]) -> bool:
    """Return True if every required keyword/number appears in the answer (case-insensitive)."""
    if not must_contain:
        return True
    lower_answer = answer.lower()
    return all(term.lower() in lower_answer for term in must_contain)


def ai_judge(question: str, expected_answer: str, actual_answer: str) -> dict[str, str]:
    """Use gpt-4o-mini as a strict judge returning {'verdict': 'PASS'|'FAIL', 'reason': '...'}."""
    system_prompt = (
        "You are an AI evaluator grading an engineering assistant's answer on core factual accuracy and intent "
        "(not exact wording).\n"
        "Compare the ACTUAL ANSWER against the EXPECTED ANSWER for the given QUESTION.\n"
        "Rules:\n"
        "- PASS if the final answer is factually/mathematically equivalent to the expected answer (minor rounding "
        "differences like 72.52 vs 72.5189 are OK; inverse conversions like 1 psi = 0.0689 bar instead of "
        "1 bar = 14.5 psi are OK; omitting extra unasked-for units like bar when the user only asked for atm is OK).\n"
        "- PASS edge cases if the assistant clearly refuses or states that the unit/data/equipment is unavailable "
        "without inventing numbers, regardless of exact phrasing.\n"
        "- FAIL if the assistant hallucinates a conversion, guesses missing equipment data, flips a safety "
        "conclusion, or gets the core number/conclusion wrong.\n"
        'Return ONLY valid JSON with exact keys: {"verdict": "PASS" or "FAIL", "reason": "one short sentence"}.'
    )
    user_prompt = (
        f"QUESTION: {question}\n"
        f"EXPECTED ANSWER: {expected_answer}\n"
        f"ACTUAL ANSWER: {actual_answer}"
    )

    response = judge_client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    )
    raw_content = response.choices[0].message.content or "{}"
    parsed = json.loads(raw_content)
    verdict = "PASS" if str(parsed.get("verdict", "")).upper() == "PASS" else "FAIL"
    reason = str(parsed.get("reason", "No reason provided."))
    return {"verdict": verdict, "reason": reason}


# --- Evaluation Runner ---
def run_eval() -> None:
    start_time = time.time()
    results = []
    categories = ["no_tool", "single_tool", "multi_tool", "edge_case"]
    total = len(TEST_CASES)

    print(f"Running {total} evaluation test cases...\n")

    for idx, case in enumerate(TEST_CASES, start=1):
        question = str(case["question"])
        expected = str(case["expected_answer"])
        category = str(case["category"])
        raw_terms = case.get("must_contain")
        must_contain = raw_terms if isinstance(raw_terms, list) else []

        # 1. Run the agent under test
        actual = run_agent(question)

        # 2. Grade with both deterministic code_check and LLM ai_judge
        code_ok = code_check(actual, must_contain)
        judge = ai_judge(question, expected, actual)
        passed = code_ok and judge["verdict"] == "PASS"

        # Build a clear failure explanation if either check failed
        reasons = []
        if not code_ok:
            missing = [t for t in must_contain if t.lower() not in actual.lower()]
            reasons.append(f"code_check missing: {missing}")
        if judge["verdict"] != "PASS":
            reasons.append(f"ai_judge: {judge['reason']}")
        fail_reason = "; ".join(reasons)

        status = "PASS" if passed else "FAIL"
        print(f"[{idx}/{total}] {status} | {category} | {question}")

        results.append({
            "id": case["id"],
            "category": category,
            "question": question,
            "expected_answer": expected,
            "actual_answer": actual,
            "must_contain": must_contain,
            "code_check": code_ok,
            "judge_verdict": judge["verdict"],
            "judge_reason": judge["reason"],
            "passed": passed,
            "fail_reason": fail_reason,
        })

    elapsed = time.time() - start_time
    passed_count = sum(1 for r in results if r["passed"])
    score_pct = (passed_count / total) * 100

    # --- Print Final Scoreboard ---
    print("\n" + "=" * 60)
    print(f"OVERALL SCORE: {passed_count}/{total} ({score_pct:.1f}%)")
    print(f"TOTAL TIME:    {elapsed:.2f}s")
    print("-" * 60)
    print("SCORE BY CATEGORY:")
    for cat in categories:
        cat_rows = [r for r in results if r["category"] == cat]
        cat_pass = sum(1 for r in cat_rows if r["passed"])
        print(f"  {cat:<12} {cat_pass}/{len(cat_rows)}")

    failed_rows = [r for r in results if not r["passed"]]
    if failed_rows:
        print("-" * 60)
        print(f"FAILED CASES ({len(failed_rows)}):")
        for r in failed_rows:
            print(f"\n  [#{r['id']} | {r['category']}] {r['question']}")
            print(f"    Expected: {r['expected_answer']}")
            print(f"    Actual:   {r['actual_answer']}")
            print(f"    Why:      {r['fail_reason']}")
    else:
        print("-" * 60)
        print("FAILED CASES: None! All 20 tests passed.")
    print("=" * 60)

    # Save full results to agent_basics/eval_results.json
    output = {
        "overall_score": f"{passed_count}/{total}",
        "score_percent": round(score_pct, 1),
        "elapsed_seconds": round(elapsed, 2),
        "results": results,
    }
    with open("eval_results.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)
    print("\nSaved full results to eval_results.json")


if __name__ == "__main__":
    run_eval()
