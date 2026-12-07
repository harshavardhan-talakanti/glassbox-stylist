import math

# mediapipe point numbers I use
LEFT_CHEEK = 234
RIGHT_CHEEK = 454
FOREHEAD_TOP = 10
CHIN = 152
LEFT_JAW = 172
RIGHT_JAW = 397


def distance(a, b):
    return math.dist(a, b)


def measure_face(points):
    """points = list of (x, y) pixel positions from mediapipe"""
    width = distance(points[LEFT_CHEEK], points[RIGHT_CHEEK])
    length = distance(points[FOREHEAD_TOP], points[CHIN])
    jaw = distance(points[LEFT_JAW], points[RIGHT_JAW])
    return {
        "length_to_width": round(length / width, 2),
        "jaw_to_width": round(jaw / width, 2),
    }


def guess_shape(m):
    """simple rules I picked, not a trained model"""
    if m["length_to_width"] >= 1.45:
        return "oblong"
    if m["length_to_width"] < 1.2:
        return "square" if m["jaw_to_width"] >= 0.85 else "round"
    if m["jaw_to_width"] < 0.75:
        return "heart"
    return "oval"