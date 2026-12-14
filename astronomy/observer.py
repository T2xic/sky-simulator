from astronomy.coordinates import GeographicCoordinate, HorizontalCoordinate
from astronomy.bodies.base import CelestialBody
from timeutil import local_sidereal_time
import math

class Observer:
    def __init__(self, latitude, longitude):
        self.location = GeographicCoordinate(latitude, longitude)

    def __str__(self):
        return f"{self.location}"

    def horizontal_coordinate(self, body: CelestialBody):
        lst = local_sidereal_time(body.time, self.location.longitude)
        hour_angle = (lst - body.equatorial_coordinate.right_ascension + 180) % 360 - 180

        altitude = math.degrees(math.asin(
            math.sin(math.radians(self.location.latitude))*math.sin(math.radians(body.equatorial_coordinate.declination))
            + math.cos(math.radians(self.location.latitude))*math.cos(math.radians(body.equatorial_coordinate.declination))*math.cos(math.radians(hour_angle))
        ))

        azimuth = math.degrees(-math.atan2(
            math.cos(math.radians(body.equatorial_coordinate.declination))*math.sin(math.radians(hour_angle)),
            -math.sin(math.radians(self.location.latitude))*math.cos(math.radians(body.equatorial_coordinate.declination))*math.cos(math.radians(hour_angle))
            + math.cos(math.radians(self.location.latitude))*math.sin(math.radians(body.equatorial_coordinate.declination))
        ))

        azimuth = azimuth % 360.0

        return HorizontalCoordinate(altitude, azimuth)