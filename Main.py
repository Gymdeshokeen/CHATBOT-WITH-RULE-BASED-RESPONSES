import re
import random
from datetime import datetime

def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower())

def any_kw(text: str, kws):
    return any(k in text for k in kws)

def match_regex(text: str, patterns):
    return any(re.search(p, text) for p in patterns)

def time_now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def intent_greet_match(t):
    return any_kw(t, ["hello", "hi", "hey", "yo", "namaste", "namaskar", "pranam", "salam"]) or \
           match_regex(t, [r"\b(hi|hey|hello)\b"])

def intent_greet_handle(_):
    replies = [
        "Hello! Kaise ho? 🙂",
        "Namaste! How can I help today?",
        "Hey! Batao, kya kaam hai?"
    ]
    return random.choice(replies)

def intent_bye_match(t):
    return any_kw(t, ["bye", "goodbye", "alvida", "chalta hun", "see you", "quit", "exit"])

def intent_bye_handle(_):
    replies = [
        "Bye! Milte hain phir 👋",
        "See ya! Productive raho 💪",
        "Alvida! Apna dhyan rakhna."
    ]
    return random.choice(replies)

def intent_thanks_match(t):
    return any_kw(t, ["thanks", "thank you", "shukriya", "dhanyavaad", "thx", "ty"])

def intent_thanks_handle(_):
    return "Always! Kuch aur chahiye toh bol do. 🙌"

def intent_who_match(t):
    return any_kw(t, ["who are you", "tum kaun ho", "kya ho tum", "about you"]) or \
           match_regex(t, [r"\b(who\s+are\s+you|who\s+r u)\b"])

def intent_who_handle(_):
    return "Main ek rule-based chatbot hoon: regex + keyword intents + fallback suggestions. ⚙️"

def intent_time_match(t):
    return any_kw(t, ["time", "samay", "waqt", "current time", "abhi kitna bje"])

def intent_time_handle(_):
    return f"Abhi ka time: {time_now()} ⏰"

def intent_date_match(t):
    return any_kw(t, ["date", "aaj ki tareekh", "today's date"])

def intent_date_handle(_):
    return f"Aaj ki tareekh: {datetime.now().strftime('%Y-%m-%d')} 📅"

def intent_help_match(t):
    return any_kw(t, ["help", "madad", "assist", "kya kar sakte ho"]) or \
           match_regex(t, [r"\b(help|assist|support)\b"])

def intent_help_handle(_):
    return (
        "Main yeh kar sakta hoon:\n"
        "- Greetings, small talk, time/date\n"
        "- Simple FAQs (name, capabilities)\n"
        "- Pattern-based Q&A (weather? [demo], calc, echo)\n"
        "Try: 'time', 'who are you', 'calc 12*7', 'echo hello', 'date'"
    )

def intent_calc_match(t):
    return match_regex(t, [r"\bcalc\s+([0-9\.\+\-\*\/\(\)\s]+)$", r"^([0-9\.\+\-\*\/\(\)\s]+)=$"])

def intent_calc_handle(t):
    m = re.search(r"\bcalc\s+([0-9\.\+\-\*\/\(\)\s]+)$", t)
    if not m:
        m = re.search(r"^([0-9\.\+\-\*\/\(\)\s]+)=$", t)
    expr = m.group(1) if m else ""
    try:
        if not re.fullmatch(r"[0-9\.\+\-\*\/\(\)\s]+", expr):
            return "Expression me invalid characters hain."
        result = eval(expr, {"__builtins__": {}})
        return f"Result: {result}"
    except Exception as e:
        return f"Calculate nahi ho paya: {e}"

def intent_echo_match(t):
    return match_regex(t, [r"^echo\s+(.+)$"])

def intent_echo_handle(t):
    msg = re.search(r"^echo\s+(.+)$", t).group(1)
    return f"Echo: {msg}"

def intent_weather_demo_match(t):
    return any_kw(t, ["weather", "mausam", "barish", "garmi", "thand"]) and not any_kw(t, ["api", "code"])

def intent_weather_demo_handle(_):
    return "Weather API integrated nahi hai. Demo ke liye bolo: 'weather api code' ya location ke sath."

def intent_weather_code_match(t):
    return any_kw(t, ["weather api code", "mausam api", "openweather code"])

def intent_weather_code_handle(_):
    return (
        "OpenWeatherMap ke liye sample (Python):\n"
        "pip install requests\n\n"
        "import requests\n"
        "API='YOUR_KEY'\n"
        "city='Delhi'\n"
        "r=requests.get(\n"
        "  'https://api.openweathermap.org/data/2.5/weather',\n"
        "  params={'q':city,'appid':API,'units':'metric'}\n"
        ")\n"
        "print(r.json())"
    )

def intent_offense_match(t):
    return any_kw(t, ["chutiya", "madarchod", "bsdk", "bc", "mc", "mc/", "tum bewakoof", "idiot"])

def intent_offense_handle(_):
    replies = [
        "Shant raho, kaam karte hain. Kya chahiye exactly? 🙂",
        "Thoda civil raho. Batao requirement kya hai, main help karta hoon.",
        "Gaali se kaam slow hota hai. Clear bolo, speed se banwa dete hain."
    ]
    return random.choice(replies)

INTENTS = [
    (intent_offense_match, intent_offense_handle),
    (intent_greet_match, intent_greet_handle),
    (intent_bye_match, intent_bye_handle),
    (intent_thanks_match, intent_thanks_handle),
    (intent_help_match, intent_help_handle),
    (intent_who_match, intent_who_handle),
    (intent_time_match, intent_time_handle),
    (intent_date_match, intent_date_handle),
    (intent_calc_match, intent_calc_handle),
    (intent_echo_match, intent_echo_handle),
    (intent_weather_code_match, intent_weather_code_handle),
    (intent_weather_demo_match, intent_weather_demo_handle),
]

SUGGESTIONS = [
    "Try: 'help' to see capabilities.",
    "Examples: 'time', 'date', 'who are you', 'calc 12*7', 'echo hello'",
    "Weather demo: 'weather api code'"
]

def fallback_response(user_input):
    if "name" in user_input:
        return "Mera koi fixed naam nahi. Tum mujhe 'RuleBot' bula sakte ho. 😄"
    if "joke" in user_input or "funny" in user_input:
        return "Developer bola: 'It works on my machine.' Sab hans diye. 😂"
    hint = random.choice(SUGGESTIONS)
    return f"Samajh nahi aaya. {hint}"

def chatbot_response(user_input):
    t = normalize(user_input)
    for matcher, handler in INTENTS:
        try:
            if matcher(t):
                return handler(t)
        except Exception:
            continue
    return fallback_response(t)

if __name__ == "__main__":
    print("🤖 RuleBot ready. Type 'exit' to quit.")
    while True:
        try:
            msg = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nRuleBot: Bye! 👋")
            break
        if normalize(msg) in ("exit", "quit"):
            print("RuleBot: Bye! 👋")
            break
        print("RuleBot:", chatbot_response(msg))
