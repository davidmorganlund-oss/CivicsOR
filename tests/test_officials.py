import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))
import officials  # noqa: E402


def roster():
    return {"senate": {"1": [{"name": "David Smith"}]},
            "house": {"11": [{"name": "Shelly Davis"}], "47": [{"name": "Daniel Nguyen"}], "36": [{"name": "Em Levy"}],
                      "8": [{"name": "Someone New"}]}}


ROWS = [
    {"Chamber": "S", "DistrictNumber": "1", "FirstName": "David Brock", "LastName": "Smith", "CapitolPhone": "503-986-1701"},
    {"Chamber": "H", "DistrictNumber": "11", "FirstName": "Shelly", "LastName": "Boshart Davis", "CapitolPhone": "503-986-1415"},
    {"Chamber": "H", "DistrictNumber": "47", "FirstName": "Daniel", "LastName": "Nguyễn", "CapitolPhone": ""},
    {"Chamber": "H", "DistrictNumber": "36", "FirstName": "Emerson", "LastName": "Levy", "CapitolPhone": "503-986-1436"},
    {"Chamber": "H", "DistrictNumber": "8", "FirstName": "Paul", "LastName": "Holvey", "CapitolPhone": "503-986-1408"},
]


def test_names_follow_the_legislature_when_the_seat_and_surname_match():
    leg = roster()
    assert officials.add_capitol_phones(leg, ROWS) == 4
    assert leg["senate"]["1"][0] == {"name": "David Brock Smith", "phone": "(503) 986-1701"}
    assert leg["house"]["11"][0]["name"] == "Shelly Boshart Davis"
    assert leg["house"]["47"][0] == {"name": "Daniel Nguyễn"}  # no phone listed, name still fixed
    assert leg["house"]["36"][0]["name"] == "Emerson Levy"


def test_a_seat_that_changed_hands_keeps_its_own_name_and_no_phone():
    leg = roster()
    officials.add_capitol_phones(leg, ROWS)
    assert leg["house"]["8"][0] == {"name": "Someone New"}
