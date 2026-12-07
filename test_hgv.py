from datetime import datetime

import pytest

from hgv import HGV


@pytest.fixture
def hgv():
    return HGV(
        plate="ab12",
        rrp=150.0,
        manufacture_date=datetime(2025, 1, 1),
        engine_power=350000.0,
        drag_coefficient=0.8,
        cross_section=9.5,
    )


def test_plate_uppercase(hgv):
    assert hgv.plate == "AB12"


@pytest.mark.parametrize(
    "plate",
    ["123", "12345", "AB-1", "A 12"],
)
def test_invalid_plate(hgv, plate):
    with pytest.raises(ValueError):
        HGV(
            plate=plate,
            rrp=hgv.rrp,
            manufacture_date=hgv.manufacture_date,
            engine_power=hgv.engine_power,
            drag_coefficient=hgv.drag_coefficient,
            cross_section=hgv.cross_section,
        )


@pytest.mark.parametrize("cross_section", [8.9, 10.1])
def test_invalid_cross_section(hgv, cross_section):
    with pytest.raises(ValueError):
        HGV(
            plate=hgv.plate,
            rrp=hgv.rrp,
            manufacture_date=hgv.manufacture_date,
            engine_power=hgv.engine_power,
            drag_coefficient=hgv.drag_coefficient,
            cross_section=cross_section,
        )


def test_top_speed(hgv):
    assert hgv.top_speed == pytest.approx(
        94.414, abs=0.01
    )


def test_initial_value(hgv):
    assert hgv.value_on(
        datetime(2025, 1, 1)
    ) == pytest.approx(150.0)


def test_value_after_one_year(hgv):
    assert hgv.value_on(
        datetime(2026, 1, 1)
    ) == pytest.approx(50.0)


def test_value_after_two_years(hgv):
    assert hgv.value_on(
        datetime(2027, 1, 1)
    ) == pytest.approx(150.0 / 9.0)