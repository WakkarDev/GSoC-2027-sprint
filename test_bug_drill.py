from bug_drill import get_average

def test_normal_scores():
    assert get_average([80, 90, 100]) == 90.0

def test_empty_list():
    assert get_average([]) == 0