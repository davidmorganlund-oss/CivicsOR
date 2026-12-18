"""Oregon-only readers: legislators and Capitol phone numbers. The calendar
connectors are tested in the shared engine."""

import sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pipeline"))
import build  # noqa: E402

TZ = ZoneInfo("America/Los_Angeles")


def test_officials_parsers():
    import officials
    text = ("id,name,current_party,current_district,current_chamber,email,links,capitol_voice,district_voice\n"
            "x1,Sam Sample,Democratic,8,upper,sen@example.org,https://x.org,503-986-1708,\n"
            "x2,Bea Seat,Republican,16,lower,,,,503-555-0102\n"
            "x3,Al Seat,Democratic,15,lower,al@example.org,,503-986-1415,\n"
            "x4,No District,Republican,,lower,,,,\n")
    leg = officials.parse_legislators(text)
    assert leg["senate"] == {"8": [{"name": "Sam Sample", "party": "Democrat", "phone": "503-986-1708",
                                    "email": "sen@example.org"}]}
    assert sorted(leg["house"]) == ["15", "16"] and leg["house"]["16"][0]["phone"] == "503-555-0102"
    rows = [{"name": {"official_full": "A Senator"}, "terms": [{"type": "sen", "state": "OR", "party": "Democrat"}]},
            {"name": {"first": "B", "last": "Rep"}, "terms": [{"type": "rep", "state": "OR", "district": 2}]},
            {"name": {"official_full": "Other"}, "terms": [{"type": "rep", "state": "ID", "district": 1}]}]
    c = officials.parse_congress(rows)
    assert c["senators"][0]["name"] == "A Senator" and c["house"]["2"]["name"] == "B Rep" and len(c["house"]) == 1



def test_capitol_phones_from_olis():
    import officials
    assert officials.current_session([{"SessionKey": "2026R1", "DefaultSession": False},
                                      {"SessionKey": "2025I1", "DefaultSession": True}]) == "2025I1"
    assert officials.format_phone("503-986-1419") == "(503) 986-1419" and officials.format_phone("n/a") == ""
    leg = {"senate": {"8": [{"name": "Sam Sample", "phone": ""}], "7": [{"name": "James Manning", "phone": ""}]},
           "house": {"15": [{"name": "Shelly Davis", "phone": ""}],
                     "52": [{"name": "New Member", "phone": ""}]}}
    rows = [{"Chamber": "S", "DistrictNumber": "8", "LastName": "Sample", "CapitolPhone": "503-986-1708"},
            {"Chamber": "H", "DistrictNumber": "15", "LastName": "Boshart Davis", "CapitolPhone": "503-986-1415"},
            {"Chamber": "S", "DistrictNumber": "7", "LastName": "Manning Jr.", "CapitolPhone": "503-986-1707"},
            # The seat changed hands: the old member's number must not carry over.
            {"Chamber": "H", "DistrictNumber": "52", "LastName": "Helfrich", "CapitolPhone": "503-986-1452"}]
    assert officials.add_capitol_phones(leg, rows) == 3
    assert leg["senate"]["7"][0]["phone"] == "(503) 986-1707"
    assert leg["senate"]["8"][0]["phone"] == "(503) 986-1708"
    assert leg["house"]["15"][0]["phone"] == "(503) 986-1415"
    assert leg["house"]["52"][0]["phone"] == ""
