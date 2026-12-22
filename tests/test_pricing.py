import pytest

from shop.pricing import add_tag, apply_discount, get_page


@pytest.mark.parametrize(
    ("price", "percent", "expected"),
    [(100, 20, 80), (100, 0, 100), (100, 100, 0), (19.99, 10, 17.99)],
)
def test_apply_discount(price, percent, expected):
    assert apply_discount(price, percent) == expected


@pytest.mark.parametrize("percent", [-1, 101])
def test_apply_discount_rejects_invalid_percent(percent):
    with pytest.raises(ValueError):
        apply_discount(100, percent)


@pytest.mark.parametrize(
    ("page", "expected"), [(1, [1, 2]), (2, [3, 4]), (3, [5]), (4, [])]
)
def test_get_page(page, expected):
    assert get_page([1, 2, 3, 4, 5], page, 2) == expected


@pytest.mark.parametrize(("page", "size"), [(0, 2), (1, 0)])
def test_get_page_rejects_invalid_values(page, size):
    with pytest.raises(ValueError):
        get_page([1, 2, 3], page, size)


def test_add_tag_cleans_the_tag():
    assert add_tag("  Sale ", ["new"]) == ["new", "sale"]


def test_add_tag_starts_a_new_list_each_time():
    assert add_tag("first") == ["first"]
    assert add_tag("second") == ["second"]
