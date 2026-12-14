from astronomy.bodies.sun import Sun
from astronomy.observer import Observer

from datetime import datetime, timezone
import sys

def main():
    now = datetime.now(timezone.utc)
    sun = Sun(now)

    observer = Observer(-35.31, 149.12)

    print(sun)
    print(observer)

    sun_location = observer.horizontal_coordinate(sun)

    print(sun_location)

if __name__ == "__main__":
    sys.exit(main())