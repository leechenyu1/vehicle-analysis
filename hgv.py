from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass
class HGV:
    """A heavy goods vehicle's manufacturing specifications.

    Attributes:
        plate: Four-character alphanumeric registration in uppercase.
        rrp: Recommended retail price in thousands of pounds.
        manufacture_date: Date when assembly was completed.
        engine_power: Engine power in watts.
        drag_coefficient: Dimensionless drag coefficient.
        cross_section: Front-facing cross-sectional area in square metres.
    """

    plate: str
    rrp: float
    manufacture_date: datetime
    engine_power: float
    drag_coefficient: float
    cross_section: float

    def __post_init__(self) -> None:
        self.plate = str(self.plate).upper()
        if not self.plate.isalnum():
            raise ValueError(f"Plate is non-alphanumeric: {self.plate}")
        if len(self.plate) != 4:
            raise ValueError(f"HGV plate must be 4 characters long: {self.plate}")
        if not 9.0 <= self.cross_section <= 10.0:
            raise ValueError(
                f"HGV cross section must be between 9.0 and 10.0 m²: {self.cross_section}"
            )

    @classmethod
    def from_csv_row(cls, row: Mapping[str, str]) -> "HGV":
        """Create an HGV from a row read with csv.DictReader."""
        drag_header = "Drag Coefficient" if "Drag Coefficient" in row else "c_drag"
        return cls(
            plate=row["Plate"],
            rrp=float(row["RRP"]),
            manufacture_date=datetime.fromisoformat(row["Manufacture Date"]),
            engine_power=float(row["Engine Power"]),
            drag_coefficient=float(row[drag_header]),
            cross_section=float(row["Cross Section"]),
        )

    @property
    def top_speed(self) -> float:
        """Return the theoretical top speed in miles per hour."""
        air_density = 1.225  # kg/m³
        speed_mps = (
            2 * self.engine_power
            / (air_density * self.drag_coefficient * self.cross_section)
        ) ** (1 / 3)
        return 2.23694 * speed_mps

    def value_on(self, date: datetime) -> float:
        """Return the estimated value in thousands of pounds on the given date."""
        years = (date - self.manufacture_date) / timedelta(days=365)
        return self.rrp / (1 + 2 * years**2)
