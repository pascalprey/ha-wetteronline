"""Check the symbol -> HA condition mapping against WetterOnline's symbol list.

https://expert-2.weatheronline.de/daten/symbole/vorhersagen/standard/symbole_vorhersagen_standard.htm
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "custom_components" / "wetteronline"))

import api  # noqa: E402

SKY = {
    "so": "sunny", "ms": "partlycloudy", "wb": "partlycloudy",
    "bw": "cloudy", "bd": "cloudy", "nb": "fog", "ns": "fog",
    "mo": "clear-night", "mm": "partlycloudy", "mb": "partlycloudy",
    "mw": "cloudy", "md": "cloudy", "nm": "fog",
}

PRECIP = {
    "r1": "rainy", "r2": "rainy", "r3": "pouring",
    "s1": "rainy", "s2": "rainy", "s3": "pouring",
    "sr1": "snowy-rainy", "sr2": "snowy-rainy", "sr3": "snowy-rainy",
    "srs1": "snowy-rainy", "srs2": "snowy-rainy", "srs3": "snowy-rainy",
    "sn1": "snowy", "sn2": "snowy", "sn3": "snowy",
    "sns1": "snowy", "sns2": "snowy", "sns3": "snowy",
    "sg": "lightning-rainy",
    "g1": "lightning-rainy", "g2": "lightning-rainy", "g3": "lightning-rainy",
    "gr1": "snowy-rainy", "gr2": "snowy-rainy",
}


def test_sky_only():
    for sky, expected in SKY.items():
        assert api._condition(sky.ljust(6, "_")) == expected, sky


def test_precipitation():
    for sky in ("bd", "bw", "wb", "md", "mw", "mb"):
        for precip, expected in PRECIP.items():
            code = (sky + precip).ljust(6, "_")
            assert api._condition(code) == expected, code


def test_missing_and_unknown():
    assert api._condition(None) is None
    assert api._condition("") is None
    assert api._condition("xx____") == "partlycloudy"


def test_image_takes_precedence():
    assert api._condition("bd____", "sunny") == "sunny"
    assert api._condition("md____", "overcast_night") == "cloudy"  # unmapped image


if __name__ == "__main__":
    test_sky_only()
    test_precipitation()
    test_missing_and_unknown()
    test_image_takes_precedence()
    print("OK: assertions passed.")
