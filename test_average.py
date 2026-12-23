from grades import average


def test_average_of_three_marks():
    assert average([10, 20, 30]) == 20


def test_average_of_one_mark():
    assert average([50]) == 50
