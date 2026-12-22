from src.onboarding import welcome_user


def test_welcome_user_trims_name():
    assert welcome_user("  Alice  ") == "Welcome, Alice!"


def test_welcome_user_handles_missing_name():
    assert welcome_user(None) == "Welcome!"


def test_welcome_user_handles_whitespace():
    assert welcome_user("   ") == "Welcome!"
