from dataclasses import dataclass
from datetime import datetime


MS_TO_MPH = 2.23694
AIR_DENSITY = 1.225


@dataclass
class HGV:
    """Represent a single heavy goods vehicle.

    Attributes
    ----------
    plate : str
        The four-character vehicle license plate.
    rrp : float
        Recommended retail price in thousands of pounds.
    manufacture_date : datetime
        The date on which the vehicle was manufactured.
    engine_power : float
        Engine power in watts.
    drag_coefficient : float
        Dimensionless drag coefficient.
    cross_section : float
        Front-facing cross-sectional area in square metres.
    """

    plate: str
    rrp: float
    manufacture_date: datetime
    engine_power: float
    drag_coefficient: float
    cross_section: float

    def __post_init__(self) -> None:
        """Process and validate the vehicle specifications."""

        self.plate = str(self.plate).upper()

        if not self.plate.isalnum():
            raise ValueError(
                f"Plate is non-alphanumeric: {self.plate}"
            )

        if len(self.plate) != 4:
            raise ValueError(
                f"HGV plate is not 4 characters long: {self.plate}"
            )

        if not (9.0 <= self.cross_section <= 10.0):
            raise ValueError(
                f"Cross section outside acceptable range: "
                f"{self.cross_section}"
            )

    @property
    def top_speed(self) -> float:
        """Return the theoretical top speed in mph."""

        return MS_TO_MPH * (
            2.0 * self.engine_power
            / AIR_DENSITY
            / self.drag_coefficient
            / self.cross_section
        ) ** (1.0 / 3.0)

    def value_on(self, date: datetime) -> float:
        """Return the estimated value on a given date in £1000."""

        td = date - self.manufacture_date
        yrs = td.total_seconds() / (60 * 60 * 24 * 365)

        return self.rrp / (1.0 + 2.0 * yrs**2)