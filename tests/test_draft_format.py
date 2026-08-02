from tapestry_manager.formats.draft import is_opaque_hex


def test_six_digit_rgb_hex_is_opaque() -> None:
    assert is_opaque_hex("#006B3C")


def test_alpha_hex_is_not_opaque() -> None:
    assert not is_opaque_hex("#006B3C80")
