import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pipeline"))
from bluebook_officials import parse_body  # noqa: E402


def names(paragraph):
    body, members = parse_body(paragraph)
    return body, [(m["title"], m["name"], m["term_ends"]) for m in members]


def test_board_with_chair_stops_at_officers():
    assert names("Commissioners: Chair Jennifer Euwer (2029); Arthur Babitz (2029), Ed Weathers (2027); "
                 "Dist. Atty. Matthew Ellis (2029); Sheriff Matt English (2029); Assess./Clerk Brian Beebe") == (
        "Board of Commissioners",
        [("Chair", "Jennifer Euwer", "2029"), (None, "Arthur Babitz", "2029"), (None, "Ed Weathers", "2027")])


def test_county_court():
    assert names("County Court: Judge Jim Hamsher (2029); John A Rowell (2027), Mitchel Wilson (2029); Assess. X (2027)") == (
        "County Court",
        [("Judge", "Jim Hamsher", "2029"), (None, "John A Rowell", "2027"), (None, "Mitchel Wilson", "2029")])


def test_odd_punctuation_and_nicknames():
    _, m = names("Commissioners: Chair Anthony DeBone (2027); Patti Adair, (2027); Phil Chang (2029); Dist. Atty. Steve Gunnels (2027)")
    assert [x[1] for x in m] == ["Anthony DeBone", "Patti Adair", "Phil Chang"]
    _, m = names("Commissioners: Kit Johnston (2027), David (Bubba) King (2029), Mary Starrett (2027); Dist. Atty. Kate Lynch (2029)")
    assert [x[1] for x in m] == ["Kit Johnston", "David (Bubba) King", "Mary Starrett"]


def test_officer_in_same_segment_is_not_a_commissioner():
    _, m = names("Commissioners: Ron Smith (2029), Dist. Atty. Joshua J. Eastman (2029); Assess. Chris Parton (2029)")
    assert [x[1] for x in m] == ["Ron Smith"]


def board():
    return {"Multnomah": {"body": "Board of Commissioners", "source_url": "x", "members": [
        {"name": "Jessica Vega Pederson", "title": "Chair", "district": None, "term_ends": "2027"},
        {"name": "Meghan Moyer", "title": None, "district": None, "term_ends": "2029"},
        {"name": "Shannon Singleton", "title": None, "district": None, "term_ends": "2029"}]}}


def test_corrections_and_district_numbers():
    from bluebook_officials import apply_corrections, district_numbers
    counties = board()
    local = {"Multnomah": {"commissioner_districts": {"source": "s", "chair": {"name": "Jessica Vega Pederson"},
                                                      "1": [{"name": "Meghan Moyer"}], "2": [{"name": "Shannon Singleton"}]}}}
    fixes = {"Multnomah": {"source": "official", "members": {"Shannon Singleton": {"term_ends": "2027", "next": "Chair in January 2027"}},
                           "incoming": [{"name": "Bri Williams", "district": 2, "takes_office": "January 2027"}]}}
    out = apply_corrections(counties, fixes, district_numbers(local))
    assert out["problems"] == []
    m = {x["name"]: x for x in counties["Multnomah"]["members"]}
    assert m["Shannon Singleton"]["term_ends"] == "2027" and m["Shannon Singleton"]["district"] == "2"
    assert m["Meghan Moyer"]["district"] == "1" and m["Meghan Moyer"]["elected_by"] == "district" and m["Jessica Vega Pederson"]["district"] is None
    assert counties["Multnomah"]["incoming"] == [{"name": "Bri Williams", "district": "2", "takes_office": "January 2027"}]


def test_correction_for_unknown_member_is_skipped():
    from bluebook_officials import apply_corrections
    counties = board()
    out = apply_corrections(counties, {"Multnomah": {"members": {"Someone Else": {"term_ends": "2027"}}}}, {})
    assert "Someone Else" in out["problems"][0]
    assert all(x["name"] != "Someone Else" for x in counties["Multnomah"]["members"])


def test_corrections_file_matches_the_live_list():
    """Every correction that applied on the day the list was built names
    someone on it. (The day matters: a correction can start or end on a set
    day, and the nightly tests run before the Monday refresh.)"""
    import json
    from datetime import date
    from bluebook_officials import apply_corrections, load_corrections, COUNTY_OUT
    data = json.loads(COUNTY_OUT.read_text())
    built = date.fromisoformat(data["as_of"])
    assert apply_corrections(data["counties"], load_corrections(), {}, today=built)["problems"] == []


def test_refresh_is_held_from_november_to_the_second_monday_of_january():
    from datetime import date
    from bluebook_officials import held
    assert held(date(2026, 10, 31)) == ""
    assert held(date(2026, 11, 1)) and held(date(2026, 12, 21))
    assert held(date(2027, 1, 4)) and held(date(2027, 1, 10))   # first Monday is Jan 4
    assert held(date(2027, 1, 11)) == ""
    assert held(date(2027, 11, 15)) == ""                        # no county election in odd years
    assert held(date(2029, 1, 7)) and held(date(2029, 1, 14)) == ""  # first Monday Jan 1, 2029


def test_correction_with_until_stops_applying():
    from datetime import date
    from bluebook_officials import apply_corrections
    fixes = {"Multnomah": {"until": "2027-01-10", "members": {"Shannon Singleton": {"term_ends": "2027"}},
                           "incoming": [{"name": "Bri Williams", "district": "2"}]}}
    before = board()
    apply_corrections(before, fixes, {}, today=date(2027, 1, 10))
    assert before["Multnomah"]["members"][2]["term_ends"] == "2027" and before["Multnomah"]["incoming"]
    after = board()
    apply_corrections(after, fixes, {}, today=date(2027, 1, 11))
    assert after["Multnomah"]["members"][2]["term_ends"] == "2029" and "incoming" not in after["Multnomah"]


def test_correction_fixes_a_misspelled_name():
    from bluebook_officials import apply_corrections
    counties = {"Yamhill": {"body": "Board of Commissioners", "members": [
        {"name": "Kit Johntson", "title": None, "district": None, "term_ends": "2031"}]}}
    r = apply_corrections(counties, {"Yamhill": {"members": {"Kit Johntson": {"name": "Kit Johnston"}}}}, {})
    assert counties["Yamhill"]["members"][0]["name"] == "Kit Johnston" and not r["problems"]


def test_correction_with_starts_waits():
    from datetime import date
    from bluebook_officials import apply_corrections
    counties = {"Yamhill": {"body": "Board of Commissioners", "members": [
        {"name": "Kit Johnston", "title": None, "district": None, "term_ends": "2027"}]}}
    fix = {"Yamhill": {"starts": "2027-01-11", "members": {"Kit Johntson": {"name": "Kit Johnston"}}}}
    assert apply_corrections(counties, fix, {}, today=date(2026, 12, 21))["problems"] == []
    assert apply_corrections(counties, fix, {}, today=date(2027, 1, 11))["problems"]


def test_departed_member_is_dropped_and_titles_can_be_cleared():
    from bluebook_officials import apply_corrections
    counties = {"Washington": {"body": "Board of Commissioners", "members": [
        {"name": "Kathryn Harrington", "title": "Chair", "district": None, "term_ends": "2027"},
        {"name": "Jerry Willey", "title": None, "district": None, "term_ends": "2027"},
        {"name": "Pat Farr", "title": "Chair", "district": None, "term_ends": "2029"}]}}
    fix = {"Washington": {"members": {"Kathryn Harrington": {"departed": True},
                                      "Jerry Willey": {"title": "Vice Chair"}, "Pat Farr": {"title": None}}}}
    assert apply_corrections(counties, fix, {})["problems"] == []
    assert [(m["name"], m["title"]) for m in counties["Washington"]["members"]] == [("Jerry Willey", "Vice Chair"), ("Pat Farr", None)]
    assert apply_corrections(counties, fix, {})["problems"] == []   # applying twice is fine


def test_a_county_can_carry_a_list_of_corrections():
    from datetime import date
    from bluebook_officials import apply_corrections
    counties = board()
    name = counties["Multnomah"]["members"][0]["name"]
    fixes = {"Multnomah": [
        {"starts": "2027-01-11", "members": {name: {"name": "Later Spelling"}}},
        {"until": "2027-01-10", "incoming": [{"name": "New Member", "district": "2", "takes_office": "January 2027"}]},
    ]}
    out = apply_corrections(counties, fixes, {}, today=date(2026, 12, 19))
    assert out["problems"] == []
    assert counties["Multnomah"]["incoming"][0]["name"] == "New Member"
    assert counties["Multnomah"]["members"][0]["name"] == name
