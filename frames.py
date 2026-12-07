# basic style advice: frames that balance each face shape
FRAME_RULES = {
    "oval": ["rectangle", "wayfarer", "aviator"],
    "round": ["rectangle", "square", "wayfarer"],
    "square": ["round", "oval", "aviator"],
    "heart": ["aviator", "round", "rimless"],
    "oblong": ["oversized square", "wayfarer", "round"],
}


def suggest_frames(shape):
    """returns frame styles for a face shape, or a safe default"""
    return FRAME_RULES.get(shape, ["wayfarer"])