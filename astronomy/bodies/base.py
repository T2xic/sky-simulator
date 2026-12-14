from datetime import datetime
from typing import Protocol
from astronomy.coordinates import EquatorialCoordinate

class CelestialBody(Protocol):
    time: datetime
    equatorial_coordinate: EquatorialCoordinate