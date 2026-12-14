from app import prix


def test_seuls_les_jours_termines_sont_gardes():
    bougies = [
        [1502928000000, "0", "0", "0", "4285.08", "0", 1503014399999],
        [1503014400000, "0", "0", "0", "1", "0", 9e15],
    ]
    assert prix.jours_termines(bougies, 1503100000000) == [("2017-08-17", 4285.08)]
