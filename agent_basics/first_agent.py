import json

from dotenv import load_dotenv
from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam, ChatCompletionToolUnionParam

load_dotenv()  # Loads OPENAI_API_KEY from .env
client = OpenAI()

# --- Local Tool Functions ---
EQUIPMENT_LIMITS = {"B-204": 9.0, "P-101": 8.5, "T-401": 4.2}
TO_PA = {"pa": 1.0, "kpa": 1_000.0, "bar": 100_000.0, "psi": 6_894.757293168, "atm": 101_325.0}


def get_equipment_limit(equipment_id: str) -> str:
    key = equipment_id.strip().upper()
    if key not in EQUIPMENT_LIMITS:
        return f"Equipment '{equipment_id}' not found."
    return f"{key} max pressure limit: {EQUIPMENT_LIMITS[key]} bar"


def convert_pressure(value: float, from_unit: str, to_unit: str) -> str:
    f, t = from_unit.lower(), to_unit.lower()
    if f not in TO_PA or t not in TO_PA:
        return f"Unsupported unit. Valid units: {list(TO_PA)}"
    result = value * TO_PA[f] / TO_PA[t]
    return f"{value} {f} = {result:.4f} {t}"


# --- Tool Registry & OpenAI JSON Schemas ---
TOOL_MAP = {"get_equipment_limit": get_equipment_limit, "convert_pressure": convert_pressure}
UNITS = list(TO_PA)

TOOLS: list[ChatCompletionToolUnionParam] = [
    {
        "type": "function",
        "function": {
            "name": "get_equipment_limit",
            "description": "Look up the max pressure limit (in bar) for an equipment ID (e.g., B-204, P-101, T-401).",
            "parameters": {
                "type": "object",
                "properties": {"equipment_id": {"type": "string", "description": "Equipment ID like B-204"}},
                "required": ["equipment_id"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "convert_pressure",
            "description": "Convert a pressure value between pa, kpa, bar, psi, and atm.",
            "parameters": {
                "type": "object",
                "properties": {
                    "value": {"type": "number"},
                    "from_unit": {"type": "string", "enum": UNITS},
                    "to_unit": {"type": "string", "enum": UNITS},
                },
                "required": ["value", "from_unit", "to_unit"],
                "additionalProperties": False,
            },
        },
    },
]


# --- Think-Act-Observe Agent Loop ---
def run_agent(user_query: str, max_steps: int = 5) -> str:
    messages: list[ChatCompletionMessageParam] = [
        {
            "role": "system",
            "content": (
                "You are a concise engineering assistant. Use tools when needed. "
                "Only convert valid pressure units (pa, kpa, bar, psi, atm). "
                "If the user asks to convert an unsupported or non-pressure unit (like meters or celsius), "
                "clearly refuse and state it is not a supported pressure unit — NEVER substitute another unit like Pa. "
                "If an equipment ID is not found or a requested metric (like temperature) is unavailable, "
                "clearly state that you don't have that data and cannot determine the answer or safety."
            ),
        },
        {"role": "user", "content": user_query},
    ]
    total_tokens = 0

    for step in range(1, max_steps + 1):
        # 1. THINK: Send conversation history + tool schemas to the LLM.
        response = client.chat.completions.create(
            model="gpt-4o-mini", temperature=0, messages=messages, tools=TOOLS
        )
        total_tokens += response.usage.total_tokens if response.usage else 0
        msg = response.choices[0].message

        # Exit condition: no tool calls means the model produced a final answer.
        if not msg.tool_calls:
            print(f"[Done] Total tokens: {total_tokens}")
            return msg.content or ""

        # Append the assistant's tool-call message so history stays valid for the API.
        messages.append(msg)  # type: ignore[arg-type]

        # 2. ACT & OBSERVE: Run each requested Python tool and append its result.
        for call in msg.tool_calls:
            if call.type != "function":
                continue
            name = call.function.name
            args = json.loads(call.function.arguments)
            result = TOOL_MAP[name](**args) if name in TOOL_MAP else f"Unknown tool: {name}"
            print(f"[Step {step}] {name}({args}) -> {result}")
            messages.append({"role": "tool", "tool_call_id": call.id, "content": str(result)})

    print(f"[Stopped] Reached max_steps={max_steps}. Total tokens: {total_tokens}")
    return "Stopped: maximum reasoning steps reached."


if __name__ == "__main__":
    queries = [
        "What does PSI stand for?",
        "Convert 5 bar to psi.",
        "What is the max pressure limit of Boiler B-204 in psi?",
    ]
    for q in queries:
        print(f"\nQ: {q}")
        print(f"A: {run_agent(q)}")
