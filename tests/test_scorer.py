from bowling.scorer import calculate_score


def test_all_open_frames():
    assert calculate_score("9-9-9-9-9-9-9-9-9-9-") == 90


def test_perfect_game():
    assert calculate_score("XXXXXXXXXXXX") == 300


def test_all_spares():
    assert calculate_score("5/5/5/5/5/5/5/5/5/5/5") == 150
