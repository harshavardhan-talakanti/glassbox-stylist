import math

# mediapipe point numbers I use
LEFT_CHEEK = 234
RIGHT_CHEEK = 454
FOREHEAD_TOP = 10
CHIN = 152
LEFT_JAW = 172
RIGHT_JAW = 397
LEFT_FOREHEAD = 54     # upper corners of the forehead
RIGHT_FOREHEAD = 284
LEFT_CHIN_SIDE = 148   # the two points right next to the chin tip
RIGHT_CHIN_SIDE = 377


def distance(a, b):
    return math.dist(a, b)


def chin_angle(points):
    """angle at the tip of the chin between the two jaw points.
    small angle = pointy chin, big angle = flat, square chin"""
    cx, cy = points[CHIN]
    ax, ay = points[LEFT_JAW][0] - cx, points[LEFT_JAW][1] - cy
    bx, by = points[RIGHT_JAW][0] - cx, points[RIGHT_JAW][1] - cy
    angle = abs(math.degrees(math.atan2(ay, ax) - math.atan2(by, bx)))
    if angle > 180:
        angle = 360 - angle
    return angle


def measure_face(points):
    """points = list of (x, y) pixel positions from mediapipe.
    everything is divided by the cheek width, so it doesn't matter how close I sit to the camera"""
    width = distance(points[LEFT_CHEEK], points[RIGHT_CHEEK])
    return {
        "length_to_width": round(distance(points[FOREHEAD_TOP], points[CHIN]) / width, 3),
        "jaw_to_width": round(distance(points[LEFT_JAW], points[RIGHT_JAW]) / width, 3),
        "forehead_to_width": round(distance(points[LEFT_FOREHEAD], points[RIGHT_FOREHEAD]) / width, 3),
        "chin_to_width": round(distance(points[LEFT_CHIN_SIDE], points[RIGHT_CHIN_SIDE]) / width, 3),
        "chin_angle": round(chin_angle(points), 1),
    }


def guess_shape(m):
    """a small decision tree: a chain of yes/no questions about my face numbers.
    I did NOT pick these numbers by hand. A tiny scikit-learn tree found them on about 4,000
    labeled photos (heart / oblong / oval / round / square). Labels are subjective, so it is
    right a bit over half the time on photos it hasn't seen, not 100%"""
    if m["length_to_width"] <= 1.236:
        if m["chin_angle"] <= 113.725:
            if m["chin_angle"] <= 109.674:
                return "heart"
            else:
                if m["length_to_width"] <= 1.133:
                    return "round"
                else:
                    return "oval"
        else:
            if m["jaw_to_width"] <= 0.804:
                if m["length_to_width"] <= 1.156:
                    return "round"
                else:
                    return "oval"
            else:
                return "square"
    else:
        if m["length_to_width"] <= 1.261:
            if m["chin_angle"] <= 102.581:
                return "oblong"
            else:
                if m["forehead_to_width"] <= 0.848:
                    return "oblong"
                else:
                    return "oval"
        else:
            if m["forehead_to_width"] <= 0.86:
                if m["chin_to_width"] <= 0.166:
                    return "oval"
                else:
                    return "oblong"
            else:
                return "oblong"