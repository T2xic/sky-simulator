# 1. calculate Sun's position in eliptic coordinate system
# 2. convert to the equatorial coordinate system
# 3. convert to horizontal coordinate system

from datetime import datetime
import math
from timeutil import j2000_epoch, local_sidereal_time
from astronomy.coordinates import EclipticCoordinate, EquatorialCoordinate, HorizontalCoordinate, GeographicCoordinate

class Sun:
    def __init__(self, time: datetime):
        ecliptic = sun_ecliptic_coordinate(time)
        equatorial = sun_equatorial_coordinate(time, ecliptic)
        self.ecliptic_coordinate = ecliptic
        self.equatorial_coordinate = equatorial

def sun_ecliptic_coordinate(time: datetime):
    n = j2000_epoch(time)

    mL = 280.46 + 0.9856474*n # mean longitude of sun
    mL = mL%360.0

    g = 357.528 + 0.9856008*n # mean anomaly of sun (assuming sun orbits the earth)
    g = g % 360.0

    eL = mL + 1.915 * math.sin(math.radians(g)) + 0.020 * math.sin(math.radians(2*g)) # eliptic longitude of sun
    eL = eL % 360.0

    R = 1.00014 - 0.01671 * math.cos(math.radians(g)) - 0.00014*math.cos(math.radians(2*g))

    # print("days since epoch: ", n, "\nmean longitude:", mL%360.0, "\nmean anomaly:", g%360.0, "\neliptic longitude: ", eL, "\ndistance: ", R)

    return EclipticCoordinate(eL, 0.0, R)

def sun_equatorial_coordinate(time: datetime, ecliptic_coordinate: EclipticCoordinate):
    n = j2000_epoch(time)
    ecliptic_obliquity = 23.439 - 0.0000004*n

    right_ascension = math.atan2(math.cos(math.radians(ecliptic_obliquity))*math.sin(math.radians(ecliptic_coordinate.longitude)),math.cos(math.radians(ecliptic_coordinate.longitude)))
    right_ascension = math.degrees(right_ascension) % 360.0

    declination = math.asin(math.sin(math.radians(ecliptic_obliquity))*math.sin(math.radians(ecliptic_coordinate.longitude)))
    declination = math.degrees(declination)

    return EquatorialCoordinate(right_ascension, declination)

def sun_horizontal_coordinate(time: datetime, equatorial_coordinate: EquatorialCoordinate, location: GeographicCoordinate):
    lst = local_sidereal_time(time, location.longitude)
    hour_angle = (lst - equatorial_coordinate.right_ascension + 180) % 360 - 180

    altitude = math.degrees(math.asin(
        math.sin(math.radians(location.latitude))*math.sin(math.radians(equatorial_coordinate.declination))
        + math.cos(math.radians(location.latitude))*math.cos(math.radians(equatorial_coordinate.declination))*math.cos(math.radians(hour_angle))
    ))

    azimuth = math.degrees(-math.atan2(
        math.cos(math.radians(equatorial_coordinate.declination))*math.sin(math.radians(hour_angle)),
        -math.sin(math.radians(location.latitude))*math.cos(math.radians(equatorial_coordinate.declination))*math.cos(math.radians(hour_angle))
        + math.cos(math.radians(location.latitude))*math.sin(math.radians(equatorial_coordinate.declination))
    ))

    azimuth = azimuth % 360.0

    return HorizontalCoordinate(altitude, azimuth)