import pytest
import colors.colors as color_module
from colors.colors import Color

@pytest.mark.parametrize(
    "hexa, expected, test_id",
    [
        ("#fff", Color(255, 255, 255), "hex_3_rgb_white"),
        ("#000", Color(0, 0, 0), "hex_3_rgb_black"),
        ("#f00", Color(255, 0, 0), "hex_3_rgb_red"),
        ("#ffff", Color(255, 255, 255, 255), "hex_4_rgba_white"),
        ("#000f", Color(0, 0, 0, 255), "hex_4_rgba_black"),
        ("#f00f", Color(255, 0, 0, 255), "hex_4_rgba_red"),
        ("#ff0000", Color(255, 0, 0), "hex_6_rrggbb_red"),
        ("#00ff00", Color(0, 255, 0), "hex_6_rrggbb_green"),
        ("#0000ff", Color(0, 0, 255), "hex_6_rrggbb_blue"),
        ("#ff0000ff", Color(255, 0, 0, 255), "hex_8_rrggbbaa_red"),
        ("#00ff00ff", Color(0, 255, 0, 255), "hex_8_rrggbbaa_green"),
        ("#0000ffff", Color(0, 0, 255, 255), "hex_8_rrggbbaa_blue"),
        ("fff", Color(255, 255, 255), "hex_3_rgb_white_nohash"),
        ("ff0000", Color(255, 0, 0), "hex_6_rrggbb_red_nohash"),
    ],
    ids=lambda p: p if isinstance(p, str) else None
)
def test_from_hex_happy(hexa, expected, test_id):
    # Act

    result = Color.from_hex(hexa)

    # Assert

    assert result == expected

@pytest.mark.parametrize(
    "hexa, error, test_id",
    [
        ("#ff", ValueError, "hex_too_short"),
        ("#ff000", ValueError, "hex_5_invalid"),
        ("#ff00000", ValueError, "hex_7_invalid"),
        ("#ff0000000", ValueError, "hex_9_invalid"),
        ("#ggg", ValueError, "hex_invalid_chars"),
        ("", ValueError, "hex_empty"),
    ],
    ids=["hex_too_short", "hex_5_invalid", "hex_7_invalid", "hex_9_invalid", "hex_invalid_chars", "hex_empty"]
)
def test_from_hex_errors(hexa, error, test_id):
    # Act & Assert

    with pytest.raises(error):
        Color.from_hex(hexa)

@pytest.mark.parametrize(
    "rgb, expected, test_id",
    [
        ("255,0,0", Color(255, 0, 0), "rgb_red"),
        ("0,255,0", Color(0, 255, 0), "rgb_green"),
        ("0,0,255", Color(0, 0, 255), "rgb_blue"),
        ("255,255,255", Color(255, 255, 255), "rgb_white"),
        ("0,0,0", Color(0, 0, 0), "rgb_black"),
        ("255,0,0,128", Color(255, 0, 0, 128), "rgba_red_halfalpha"),
        (" 255 , 0 , 0 ", Color(255, 0, 0), "rgb_spaces"),
        (" 255 , 0 , 0 , 128 ", Color(255, 0, 0, 128), "rgba_spaces"),
    ],
    ids=lambda p: p if isinstance(p, str) else None
)
def test_from_rgb_happy(rgb, expected, test_id):
    # Act

    result = Color.from_rgb(rgb)

    # Assert

    assert result == expected

@pytest.mark.parametrize(
    "rgb, error, test_id",
    [
        ("255,0", ValueError, "rgb_too_few"),
        ("255,0,0,0,0", ValueError, "rgb_too_many"),
        ("256,0,0", ValueError, "rgb_r_too_high"),
        ("-1,0,0", ValueError, "rgb_r_negative"),
        ("0,256,0", ValueError, "rgb_g_too_high"),
        ("0,-1,0", ValueError, "rgb_g_negative"),
        ("0,0,256", ValueError, "rgb_b_too_high"),
        ("0,0,-1", ValueError, "rgb_b_negative"),
        ("0,0,0,256", ValueError, "rgba_a_too_high"),
        ("0,0,0,-1", ValueError, "rgba_a_negative"),
        ("a,b,c", ValueError, "rgb_nonint"),
        ("255,0,0,a", ValueError, "rgba_nonint_alpha"),
    ],
    ids=lambda p: p if isinstance(p, str) else None
)
def test_from_rgb_errors(rgb, error, test_id):
    # Act & Assert

    with pytest.raises(error):
        Color.from_rgb(rgb)



def test_str_and_repr_methods():
    # Arrange

    c = Color(1, 2, 3, 4)

    # Act

    s = str(c)
    r = repr(c)

    # Assert

    assert s == "rgba(1, 2, 3, 4)"
    assert "Color(1 2 3 4)" in r
    assert "\033[38;2;1;2;3m" in r
    assert r.endswith("\033[0m")

def test_opposite():
    # Arrange

    c = Color(10, 20, 30, 40)

    # Act

    opp = c.opposite()

    # Assert

    assert opp == Color(245, 235, 225, 40)

def test_grayshade():
    # Arrange

    c = Color(100, 150, 200, 128)

    # Act

    gray = c.grayshade()

    # Assert

    expected_gray = round(0.299 * 100 + 0.587 * 150 + 0.114 * 200)
    assert gray == Color(expected_gray, expected_gray, expected_gray, 128)

@pytest.mark.parametrize(
    "color, expected, test_id",
    [
        (Color(201, 201, 56), Color(255, 255, 255, 255), "bw_white"),
        (Color(200, 200, 55), Color(255, 255, 255, 255), "bw_black_b55"),
        (Color(199, 201, 201), Color(0, 0, 0, 255), "bw_black_r199"),
        (Color(201, 199, 201), Color(0, 0, 0, 255), "bw_black_g199"),
        (Color(201, 201, 54), Color(0, 0, 0, 255), "bw_black_b54"),
    ],
    ids=["bw_white", "bw_black_b55", "bw_black_r199", "bw_black_g199", "bw_black_b54"]
)
def test_black_or_white(color, expected, test_id):
    # Act

    result = color.black_or_white()

    # Assert

    assert result == expected


def test_rgb_and_rgba_methods():
    # Arrange

    c = Color(1, 2, 3, 4)

    # Act

    rgb = str(c.rgb())

    # Assert

    assert rgb == "rgba(1, 2, 3, 4)"

def test_eq_and_ne():
    # Arrange

    c1 = Color(1, 2, 3, 4)
    c2 = Color(1, 2, 3, 4)
    c3 = Color(4, 3, 2, 1)

    # Act & Assert

    assert c1 == c2
    assert not (c1 != c2)
    assert c1 != c3
    assert not (c1 == c3)
    assert (c1 != "notacolor") is True
    assert (c1 == "notacolor") is False

def test_add_and_sub():
    # Arrange

    c1 = Color(10, 20, 30, 40)
    c2 = Color(5, 15, 25, 35)
    c3 = Color(250, 250, 250, 250)

    # Act

    add = c1 + c2
    sub = c1 - c2
    add_clamped = c1 + c3
    sub_clamped = c1 - c3

    # Assert

    assert add == Color(15, 35, 55, 75)
    assert sub == Color(5, 5, 5, 5)
    assert add_clamped == Color(255, 255, 255, 255)
    assert sub_clamped == Color(0, 0, 0, 0)
    with pytest.raises(TypeError):
        c1 + "notacolor"
    with pytest.raises(TypeError):
        c1 - "notacolor"

def test_hash():
    # Arrange

    c1 = Color(1, 2, 3, 4)
    c2 = Color(1, 2, 3, 4)
    c3 = Color(4, 3, 2, 1)

    # Act

    h1 = hash(c1)
    h2 = hash(c2)
    h3 = hash(c3)

    # Assert

    assert h1 == h2
    assert h1 != h3
    assert len({c1, c2, c3}) == 2


@pytest.mark.parametrize(
    "values, expected_string, expected_repr, expected_items",
    [
        (Color.RgbValues(1, 2, 3), "rgb(1, 2, 3)", "RgbValues(1, 2, 3, 255)", [1, 2, 3, 255]),
        (Color.RgbValues(1, 2, 3, 4), "rgba(1, 2, 3, 4)", "RgbValues(1, 2, 3, 4)", [1, 2, 3, 4]),
        (Color.HslValues(120, 0.5, 0.25), "hsl(120, 50.0%, 25.0%)", "HslValues(120, 0.5, 0.25, 1)", [120, 0.5, 0.25, 1]),
        (Color.HslValues(120, 0.5, 0.25, 0.5), "hsla(120, 50.0%, 25.0%, 0.5)", "HslValues(120, 0.5, 0.25, 0.5)", [120, 0.5, 0.25, 0.5]),
        (Color.OklchValues(0.5, 0.25, 120), "oklch(0.5, 0.25, 120)", "OklchValues(0.5, 0.25, 120, 1)", [0.5, 0.25, 120, 1]),
        (Color.OklchValues(0.5, 0.25, 120, 0.5), "oklch(0.5, 0.25, 120, 0.5)", "OklchValues(0.5, 0.25, 120, 0.5)", [0.5, 0.25, 120, 0.5]),
        (Color.CmykValues(0, 0.5, 1, 0.25), "cmyk(0%, 50.0%, 100%, 25.0%)", "CmykValues(0, 0.5, 1, 0.25, 1)", [0, 0.5, 1, 0.25, 1]),
        (Color.CmykValues(0, 0.5, 1, 0.25, 0.5), "cmyk(0%, 50.0%, 100%, 25.0%, 0.5)", "CmykValues(0, 0.5, 1, 0.25, 0.5)", [0, 0.5, 1, 0.25, 0.5]),
    ],
)
def test_color_value_objects(values, expected_string, expected_repr, expected_items):
    equal_values = type(values)(*expected_items[:-1], expected_items[-1])

    assert str(values) == expected_string
    assert repr(values) == expected_repr
    assert list(values) == expected_items
    assert hash(values) == hash(equal_values)


@pytest.mark.parametrize(
    "hue, expected",
    [
        (0, Color(255, 0, 0)),
        (60, Color(255, 255, 0)),
        (120, Color(0, 255, 0)),
        (180, Color(0, 255, 255)),
        (240, Color(0, 0, 255)),
        (300, Color(255, 0, 255)),
        (360, Color(255, 0, 0)),
    ],
)
def test_from_hsl_values_hue_sectors(hue, expected):
    assert Color.from_hsl_values(hue, 1, 0.5) == expected


def test_from_hsl_values_alpha_and_validation():
    assert Color.from_hsl_values(0, 1, 0.5, 0.5) == Color(255, 0, 0, 127)

    for values in [(-1, 1, 0.5), (361, 1, 0.5), (0, -0.1, 0.5), (0, 1.1, 0.5), (0, 1, -0.1), (0, 1, 1.1)]:
        with pytest.raises(ValueError):
            Color.from_hsl_values(*values)
    for alpha in (-0.1, 1.1):
        with pytest.raises(ValueError):
            Color.from_hsl_values(0, 1, 0.5, alpha)


@pytest.mark.parametrize(
    "hsl, expected",
    [
        ("0,100%,50%", Color(255, 0, 0)),
        ("120,100%,50%,0.5", Color(0, 255, 0, 127)),
    ],
)
def test_from_hsl_strings(hsl, expected):
    assert Color.from_hsl(hsl) == expected


@pytest.mark.parametrize("hsl", ["0,50", "0,50,50,1,extra"])
def test_from_hsl_invalid_component_count(hsl):
    with pytest.raises(ValueError):
        Color.from_hsl(hsl)


@pytest.mark.parametrize(
    "hue, expected",
    [
        (0, Color(140, 140, 114)),
        (60, Color(127, 140, 114)),
        (120, Color(114, 140, 102)),
        (180, Color(114, 89, 140)),
        (240, Color(101, 114, 140)),
        (300, Color(140, 114, 127)),
    ],
)
def test_from_oklch_values_hue_sectors(hue, expected):
    assert Color.from_oklch_values(0.5, 0.1, hue) == expected


@pytest.mark.parametrize(
    "oklch, expected",
    [
        ("0.5,0,0", Color(127, 127, 127)),
        ("0.5,0,0,0.5", Color(127, 127, 127, 127)),
    ],
)
def test_from_oklch_strings(oklch, expected):
    assert Color.from_oklch(oklch) == expected


@pytest.mark.parametrize(
    "oklch",
    [
        "0.5,0",
        "0.5,0,0,1,extra",
        "-0.1,0,0",
        "1.1,0,0",
        "0.5,-0.1,0",
        "0.5,1.1,0",
        "0.5,0,-1",
        "0.5,0,361",
        "0.5,0,0,-0.1",
        "0.5,0,0,1.1",
    ],
)
def test_from_oklch_invalid_values(oklch):
    with pytest.raises(ValueError):
        Color.from_oklch(oklch)


@pytest.mark.parametrize(
    "cmyk, expected",
    [
        ("0%,100%,100%,0%", Color(255, 0, 0)),
        ("100%,0%,0%,0%,0.5", Color(0, 255, 255, 127)),
        ("0,0,0,100", Color(0, 0, 0)),
    ],
)
def test_from_cmyk_strings(cmyk, expected):
    assert Color.from_cmyk(cmyk) == expected


@pytest.mark.parametrize(
    "cmyk",
    [
        "0,0,0",
        "0,0,0,0,1,extra",
        "-1,0,0,0",
        "101,0,0,0",
        "0,-1,0,0",
        "0,101,0,0",
        "0,0,-1,0",
        "0,0,101,0",
        "0,0,0,-1",
        "0,0,0,101",
        "0,0,0,0,-0.1",
        "0,0,0,0,1.1",
    ],
)
def test_from_cmyk_invalid_values(cmyk):
    with pytest.raises(ValueError):
        Color.from_cmyk(cmyk)


def test_from_name_and_nearest_name():
    assert Color.from_name("red") == Color(255, 0, 0)
    assert Color.from_name("RED") == Color(255, 0, 0)
    assert Color(254, 1, 1).name() == "red"

    with pytest.raises(ValueError):
        Color.from_name("not a color")


def test_name_exact_match_and_empty_name_list(monkeypatch):
    monkeypatch.setattr(color_module, "COLOR_NAMES", {"custom": "#010203"})
    assert Color(1, 2, 3).name() == "custom"

    monkeypatch.setattr(color_module, "COLOR_NAMES", {})
    with pytest.raises(ValueError, match="No nearest color name found"):
        Color(1, 2, 3).name()


@pytest.mark.parametrize(
    "color, expected",
    [
        (Color(0, 0, 0), 16),
        (Color(255, 0, 0), 196),
        (Color(0, 255, 255), 51),
        (Color(255, 255, 255), 231),
    ],
)
def test_ansi_color_code(color, expected):
    assert color.ansi() == expected


def test_hex_with_and_without_alpha():
    assert Color(1, 2, 3).hex() == "#010203"
    assert Color(1, 2, 3, 4).hex() == "#01020304"


@pytest.mark.parametrize(
    "color, expected_hsl",
    [
        (Color(255, 0, 0), Color.HslValues(0, 1, 0.5, 1)),
        (Color(255, 255, 0), Color.HslValues(60, 1, 0.5, 1)),
        (Color(0, 255, 0), Color.HslValues(120, 1, 0.5, 1)),
        (Color(0, 255, 255), Color.HslValues(180, 1, 0.5, 1)),
        (Color(0, 0, 255), Color.HslValues(240, 1, 0.5, 1)),
        (Color(255, 0, 255), Color.HslValues(300, 1, 0.5, 1)),
        (Color(128, 128, 128, 128), Color.HslValues(0, 0, 0.5, 0.5)),
    ],
)
def test_hsl_conversion_sectors(color, expected_hsl):
    result = color.hsl()
    assert list(result) == list(expected_hsl)


def test_oklch_and_cmyk_conversions():
    red = Color(255, 0, 0)
    assert repr(red.oklch()) == "OklchValues(0.74, 0.6, 0.4444444444444444, 1.0)"
    assert list(red.cmyk()) == [0.0, 1.0, 1.0, 0.0, 1.0]
    assert list(Color(0, 0, 0).cmyk()) == [0, 0, 0, 1.0, 1.0]


def test_complementary_analogous_and_monochromatic_palettes():
    red = Color(255, 0, 0)
    assert red.complementary() == Color(0, 255, 255)
    assert red.analogous(3, 180) == [
        Color(255, 0, 0),
        Color(0, 255, 255),
        Color(255, 0, 0),
    ]
    assert red.analogous(0) == []
    assert Color(0, 0, 0).monochromatic(3) == [
        Color(0, 0, 0),
        Color(0, 0, 0),
        Color(25, 25, 25),
    ]
    assert Color(255, 255, 255).monochromatic(3) == [
        Color(229, 229, 229),
        Color(255, 255, 255),
        Color(255, 255, 255),
    ]
    assert red.monochromatic(0) == []


def test_format_color_tokens():
    color = Color(128, 64, 32, 128)
    assert color.format("%r,%g,%b,%a;%R,%G,%B,%A") == "128,64,32,128;80,40,20,80"
    assert Color(1, 2, 3, 4).format("no tokens") == "no tokens"


def test_format_hsl_values():
    assert Color(128, 64, 32, 128).format("%h,%s,%l") == "20,60,31"


def test_format_oklch_values():
    assert Color(128, 64, 32, 128).format("%L,%C,%H,%T") == (
        "0.7,0.66,0.5777777777777777,0.5"
    )


def test_format_cmyk_values():
    assert Color(128, 64, 32, 128).format("%c,%m,%y,%k") == "0.0,0.5,0.75,0.5"


@pytest.mark.parametrize(
    "components",
    [
        (-1, 0, 0),
        (256, 0, 0),
        (0, -1, 0),
        (0, 256, 0),
        (0, 0, -1),
        (0, 0, 256),
        (0, 0, 0, -1),
        (0, 0, 0, 256),
    ],
)
def test_constructor_rejects_out_of_range_channels(components):
    with pytest.raises(ValueError):
        Color(*components)
