from face_shape import guess_shape
from frames import suggest_frames
from stylist_ai import self_check


# fake face numbers so I can test the decision tree without a camera
def face(length, jaw, forehead=0.86, chin=0.18, angle=110):
    return {"length_to_width": length, "jaw_to_width": jaw, "forehead_to_width": forehead,
            "chin_to_width": chin, "chin_angle": angle}


# face shape tree
def test_pointy_chin_is_heart():
    assert guess_shape(face(1.20, 0.80, angle=105)) == "heart"


def test_short_face_soft_chin_is_round():
    assert guess_shape(face(1.10, 0.80, angle=115)) == "round"


def test_medium_face_narrow_jaw_is_oval():
    assert guess_shape(face(1.20, 0.78, angle=115)) == "oval"


def test_flat_chin_wide_jaw_is_square():
    assert guess_shape(face(1.15, 0.85, angle=120)) == "square"


def test_long_face_is_oblong():
    assert guess_shape(face(1.35, 0.80, forehead=0.88)) == "oblong"


# frame suggestions
def test_oval_frames():
    assert suggest_frames("oval") == ["rectangle", "wayfarer", "aviator"]


def test_unknown_shape_gets_default():
    assert suggest_frames("triangle") == ["wayfarer"]


# self check, using made up AI text so no API call is needed
def test_check_passes_good_advice():
    advice = "Rectangle and aviator frames suit your oval face."
    assert self_check(advice, "oval")["passed"]


def test_check_catches_frame_not_on_my_list():
    advice = "Round frames would look great on your oval face."
    result = self_check(advice, "oval")
    assert not result["passed"]
    assert result["not_allowed"] == ["round"]


def test_check_catches_wrong_shape():
    advice = "Rectangle frames suit your round face."
    assert not self_check(advice, "oval")["passed"]