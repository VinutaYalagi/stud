from studedetails import stud_details

def test_stud_details():
    result = stud_details("Rahul", 101, "KLE", "Hubli")

    expected = "Name:Rahul\nUSN:101\ncollege_name:KLE\ncity:Hubli"

    assert result == expected