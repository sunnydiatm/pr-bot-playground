from src.notifications import notify_user


def test_notify_user_trims_name():
    assert notify_user("  Bob  ", "Your order shipped") == (
        "Notification for Bob: Your order shipped"
    )


def test_notify_user_handles_missing_name():
    assert notify_user(None, "System maintenance") == (
        "Notification: System maintenance"
    )


def test_notify_user_handles_whitespace():
    assert notify_user("   ", "Hello") == "Notification: Hello"
