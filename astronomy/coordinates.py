class EclipticCoordinate:
    def __init__(self, longitude, latitude, distance):
        self.longitude = longitude
        self.latitude = latitude
        self.distance = distance

    def __str__(self):
        return f"longitude: {self.longitude}\nlatitude: {self.latitude}\ndistance: {self.distance}"

class EquatorialCoordinate:
    def __init__(self, right_ascension, declination):
        self.right_ascension = right_ascension
        self.declination = declination

    def __str__(self):
        return f"right ascension: {self.right_ascension}\ndeclination: {self.declination}"

class HorizontalCoordinate:
    def __init__(self, altitude, azimuth):
        self.altitude = altitude
        self.azimuth = azimuth
    
    def __str__(self):
        return f"altitude: {self.altitude}\nazimuth: {self.azimuth}"

class GeographicCoordinate:
    def __init__(self, latitude, longitude):
        self.latitude = latitude
        self.longitude = longitude
    def __str__(self):
        return f"latitude: {self.latitude}\nlongitude: {self.longitude}"