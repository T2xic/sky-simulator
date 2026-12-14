from datetime import datetime, timedelta, timezone

def j2000_epoch(time: datetime):
    n = time - datetime(2000,1,1,12,0,0,0,timezone.utc) # time since j2000 epoch
    n = n / timedelta(days=1) # convert to days as decimal
    return n

def greenwich_mean_sidereal_time(time: datetime):
    # greenwich mean sidereal time in degrees
    # astronomical algorithms by Jean Meeus, chapter 12
    j2000 = j2000_epoch(time)
    T = j2000 / 36525.0
    gmst = 280.46061837 + 360.98564736629*j2000 + 0.000387933*T*T - (T*T*T/38710000)
    gmst = gmst % 360.0

    return gmst

def local_sidereal_time(time: datetime, longitude):
    gmst = greenwich_mean_sidereal_time(time)
    local_st = gmst + longitude
    local_st = local_st % 360.0

    return local_st