import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# Try these models in order until one works.
# You can add/remove models from this list if needed.
CANDIDATE_MODELS = [
    "mistralai/mistral-7b-instruct:free",
    "gryphe/mythomist-7b:free",
    "nousresearch/nous-capybara-7b:free",
]

_ACTIVE_MODEL = None  # will be set after first successful call


# -------------------------------
#  Dummy model fallback (always safe)
# -------------------------------
def _dummy_model(prompt: str) -> str:
    """
    Local fallback generator used when the real API is unavailable.
    Keeps the app functional and returns reasonable text.
    """
    p = prompt.lower()

    if "summary" in p:
        return "The user is sharing feedback about their experience in a mostly positive tone."
    if "recommended" in p:
        return (
            "Monitor similar feedback, improve consistency in service quality, "
            "and follow up with the customer if appropriate."
        )
    if "customer support agent" in p or "user-facing reply" in p:
        return (
            "Thank you so much for sharing your feedback! "
            "We really appreciate your time and will use your input to keep improving."
        )

    return "Thank you for your feedback! We appreciate you taking the time to help us improve."


# -------------------------------
#  Choose a working OpenRouter model
# -------------------------------
def _get_active_model() -> str | None:
    """
    Determine which model from CANDIDATE_MODELS works for this API key.
    We test them one by one the first time we need them.
    """
    global _ACTIVE_MODEL

    if _ACTIVE_MODEL is not None:
        return _ACTIVE_MODEL

    if not OPENROUTER_API_KEY:
        print("⚠️ OPENROUTER_API_KEY not set. Using dummy model only.")
        return None

    print("🔍 Detecting a working OpenRouter model...")
    for model_name in CANDIDATE_MODELS:
        try:
            headers = {
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://localhost",  # replace with deployed URL later
                "X-Title": "Fynd Feedback Demo",
            }
            payload = {
                "model": model_name,
                "messages": [
                    {"role": "user", "content": "Say 'OK' in one word."}
                ],
            }
            resp = requests.post(
                OPENROUTER_URL,
                json=payload,
                headers=headers,
                timeout=15,
            )
            if resp.status_code == 200:
                data = resp.json()
                text = (
                    data.get("choices", [{}])[0]
                    .get("message", {})
                    .get("content", "")
                )
                if text:
                    _ACTIVE_MODEL = model_name
                    print(f"✅ Selected OpenRouter model: {model_name}")
                    return _ACTIVE_MODEL
            else:
                # 404 / 401 / etc, try next
                print(f"⚠️ Model '{model_name}' not available (status {resp.status_code}). Trying next...")
        except Exception as e:
            print(f"⚠️ Error probing model '{model_name}': {e}. Trying next...")

    print("❌ No working OpenRouter models found. Falling back to dummy model.")
    return None


# -------------------------------
#  OpenRouter call helper
# -------------------------------
def _call_openrouter(prompt: str) -> str:
    """
    Calls OpenRouter's /chat/completions endpoint with the detected model.
    If there's any issue (no key, model not found, network, etc.),
    it falls back to the dummy model.
    """
    model_name = _get_active_model()
    if model_name is None:
        return _dummy_model(prompt)

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://localhost",
        "X-Title": "Fynd Feedback Demo",
    }

    payload = {
        "model": model_name,
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant inside a customer feedback dashboard.",
            },
            {"role": "user", "content": prompt},
        ],
    }

    try:
        resp = requests.post(
            OPENROUTER_URL,
            json=payload,
            headers=headers,
            timeout=25,
        )
        resp.raise_for_status()
        data = resp.json()

        content = (
            data.get("choices", [{}])[0]
            .get("message", {})
            .get("content", "")
        )

        if not content:
            print("⚠️ OpenRouter returned empty content, using dummy.")
            return _dummy_model(prompt)

        return content.strip()
    except Exception as e:
        print(f"❌ OpenRouter call failed, using dummy model. Error: {e}")
        return _dummy_model(prompt)


# -------------------------------
#  Public generation functions
# -------------------------------
def generate_user_response(rating: int, review_text: str) -> str:
    """
    Generate a short, friendly, user-facing reply for the customer.
    """
    prompt = f"""
Act as a polite customer support agent for an e-commerce / digital product.

Rating: {rating} stars
Review: "{review_text}"

Write a short, friendly, user-facing reply (2–3 sentences).
Be natural and empathetic. Don't mention that you are an AI.
"""
    return _call_openrouter(prompt)


def generate_summary(review_text: str) -> str:
    """
    Generate a 1–2 sentence summary of the review.
    """
    prompt = f"""
You are an AI analyst. Read the following customer review and write a concise 1–2 sentence summary.

Review: "{review_text}"

Return only the summary.
"""
    return _call_openrouter(prompt)


def generate_recommended_action(rating: int, review_text: str) -> str:
    """
    Suggest 1–2 actionable next steps for the business, based on rating + review.
    """
    prompt = f"""
You are a customer experience manager analyzing feedback.

Rating: {rating} stars
Review: "{review_text}"

Suggest 1–2 concrete, actionable recommendations for the business
to improve or maintain quality. Keep it concise (plain text, no bullet symbols).
"""
    return _call_openrouter(prompt)
