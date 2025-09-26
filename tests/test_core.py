from sepion_alameda_plant.core import get_project_welcome


def test_get_project_welcome():
    assert get_project_welcome("Ada") == "Welcome to Sepion Alameda Plant, Ada!"
