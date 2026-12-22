from src.name_utils import normalize_name


def test_normalize_name_trims_whitespace():
    assert normalize_name("  Alice  ") == "Alice"


def test_normalize_name_handles_non_string():
    assert normalize_name(123) == ""


def test_normalize_name_handles_whitespace_only():
    assert normalize_name("   ") == ""
