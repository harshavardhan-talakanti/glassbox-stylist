import re
from google import genai
from frames import FRAME_RULES, suggest_frames

MODEL = "gemini-3.6-flash"


def build_prompt(shape, m):
    frames = suggest_frames(shape)
    return (
        f"The face shape is {shape}. "
        f"Length to width is {m['length_to_width']} and jaw to width is {m['jaw_to_width']}. "
        f"Recommend glasses using ONLY these frame styles: {', '.join(frames)}. "
        "Do not mention any other frame style. "
        "In 2 or 3 short friendly sentences, say why they suit this face shape."
    )


def ask_stylist(shape, m):
    # genai.Client() picks up GEMINI_API_KEY on its own, so no key in the code
    client = genai.Client()
    reply = client.models.generate_content(model=MODEL, contents=build_prompt(shape, m))
    return reply.text


def self_check(advice, shape):
    """did the AI stick to my frame list and get the shape right?"""
    text = advice.lower()
    allowed = suggest_frames(shape)
    used = [a for a in allowed if re.search(rf"\b{a}s?\b", text)]

    # take out the allowed styles, then look for any other style left over
    leftover = text
    for a in allowed:
        leftover = leftover.replace(a, "")
    every_style = {s for styles in FRAME_RULES.values() for s in styles}
    # skip the shape word itself since "oval" is a face and a frame
    extra = [s for s in every_style if s != shape and re.search(rf"\b{s}s?\b", leftover)]

    return {
        "passed": shape in text and bool(used) and not extra,
        "used": used,
        "not_allowed": sorted(extra),
    }


if __name__ == "__main__":
    m = {"length_to_width": 1.31, "jaw_to_width": 0.81}
    advice = ask_stylist("oval", m)
    print(advice)
    print(self_check(advice, "oval"))