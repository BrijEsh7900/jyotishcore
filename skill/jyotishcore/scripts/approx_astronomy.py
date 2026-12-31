"""Low-precision astronomy primitives. Adapted from aryaminus/astro (MIT).
Copyright (c) 2024-2026 Astrology API Contributors.
See ../references/THIRD_PARTY_LICENSE.txt. Fallback only; not a validated ephemeris.
"""
import math
from datetime import datetime
def _sin(d): return math.sin(math.radians(d))
def _cos(d): return math.cos(math.radians(d))
def _tan(d): return math.tan(math.radians(d))
def _asin(x): return math.degrees(math.asin(max(-1.0,min(1.0,x))))
def _atan2(y,x): return math.degrees(math.atan2(y,x))
def norm360(x): return x % 360.0
def norm180(x):
    x = x % 360.0
    return x - 360.0 if x > 180 else x

def julian_day(dt_utc: datetime) -> float:
    """JD (UT) from a naive UTC datetime."""
    y, m = dt_utc.year, dt_utc.month
    d = (dt_utc.day + dt_utc.hour/24 + dt_utc.minute/1440
         + dt_utc.second/86400 + dt_utc.microsecond/86400e6)
    if m <= 2:
        y -= 1; m += 12
    a = y // 100
    b = 2 - a + a // 4
    return (math.floor(365.25*(y+4716)) + math.floor(30.6001*(m+1))
            + d + b - 1524.5)

def obliquity(d):   # d = days since 2000 Jan 0.0
    return 23.4393 - 3.563e-7 * d

def _kepler(M_deg, e):
    """Solve Kepler's equation E - e·sin E = M. M in deg, e dimensionless.
    Solved in radians (correct Newton derivative), returned in degrees."""
    M = math.radians(norm360(M_deg))
    E = M + e*math.sin(M)*(1 + e*math.cos(M))
    for _ in range(12):
        dE = (E - e*math.sin(E) - M) / (1 - e*math.cos(E))
        E -= dE
        if abs(dE) < 1e-11:
            break
    return math.degrees(E)

def _orbit_xyz(N,i,w,a,e,M):
    """Heliocentric ecliptic rectangular coords from orbital elements (deg)."""
    E = _kepler(M, e)
    xv = a*(_cos(E) - e)
    yv = a*(math.sqrt(1-e*e)*_sin(E))
    v = _atan2(yv, xv)
    r = math.hypot(xv, yv)
    xh = r*(_cos(N)*_cos(v+w) - _sin(N)*_sin(v+w)*_cos(i))
    yh = r*(_sin(N)*_cos(v+w) + _cos(N)*_sin(v+w)*_cos(i))
    zh = r*(_sin(v+w)*_sin(i))
    return xh, yh, zh, r, v

def _sun(d):
    w = 282.9404 + 4.70935e-5*d
    e = 0.016709 - 1.151e-9*d
    M = norm360(356.0470 + 0.9856002585*d)
    E = _kepler(M, e)
    xv = _cos(E) - e
    yv = math.sqrt(1-e*e)*_sin(E)
    v = _atan2(yv, xv)
    r = math.hypot(xv, yv)
    lon = norm360(v + w)
    # geocentric Sun rectangular (ecliptic)
    xs = r*_cos(lon); ys = r*_sin(lon)
    return {"lon":lon, "r":r, "xs":xs, "ys":ys, "M":M, "L":norm360(w+M)}

# Planetary orbital elements as functions of d ────────────────────────────────
def _elems(body, d):
    E = {
    "Mercury":(48.3313+3.24587e-5*d, 7.0047+5.00e-8*d, 29.1241+1.01444e-5*d,
               0.387098, 0.205635+5.59e-10*d, 168.6562+4.0923344368*d),
    "Venus":(76.6799+2.46590e-5*d, 3.3946+2.75e-8*d, 54.8910+1.38374e-5*d,
             0.723330, 0.006773-1.302e-9*d, 48.0052+1.6021302244*d),
    "Mars":(49.5574+2.11081e-5*d, 1.8497-1.78e-8*d, 286.5016+2.92961e-5*d,
            1.523688, 0.093405+2.516e-9*d, 18.6021+0.5240207766*d),
    "Jupiter":(100.4542+2.76854e-5*d, 1.3030-1.557e-7*d, 273.8777+1.64505e-5*d,
               5.20256, 0.048498+4.469e-9*d, 19.8950+0.0830853001*d),
    "Saturn":(113.6634+2.38980e-5*d, 2.4886-1.081e-7*d, 339.3939+2.97661e-5*d,
              9.55475, 0.055546-9.499e-9*d, 316.9670+0.0334442282*d),
    "Uranus":(74.0005+1.3978e-5*d, 0.7733+1.9e-8*d, 96.6612+3.0565e-5*d,
              19.18171-1.55e-8*d, 0.047318+7.45e-9*d, 142.5905+0.011725806*d),
    "Neptune":(131.7806+3.0173e-5*d, 1.7700-2.55e-7*d, 272.8461-6.027e-6*d,
               30.05826+3.313e-8*d, 0.008606+2.15e-9*d, 260.2471+0.005995147*d),
    }[body]
    return E

def _planet_geo_lon(body, d, sun):
    N,i,w,a,e,M = _elems(body, d)
    M = norm360(M)
    xh,yh,zh,r,v = _orbit_xyz(N,i,w,a,e,M)
    # geocentric
    xg = xh + sun["xs"]; yg = yh + sun["ys"]; zg = zh
    lon = norm360(_atan2(yg, xg))
    # perturbations (Schlyter) for the big bodies
    Mj = norm360(19.8950+0.0830853001*d)
    Msa = norm360(316.9670+0.0334442282*d)
    Mu = norm360(142.5905+0.011725806*d)
    pert = 0.0
    if body == "Jupiter":
        pert = (-0.332*_sin(2*Mj-5*Msa-67.6) -0.056*_sin(2*Mj-2*Msa+21)
                +0.042*_sin(3*Mj-5*Msa+21) -0.036*_sin(Mj-2*Msa)
                +0.022*_cos(Mj-Msa) +0.023*_sin(2*Mj-3*Msa+52)
                -0.016*_sin(Mj-5*Msa-69))
    elif body == "Saturn":
        pert = (+0.812*_sin(2*Mj-5*Msa-67.6) -0.229*_cos(2*Mj-4*Msa-2)
                +0.119*_sin(Mj-2*Msa-3) +0.046*_sin(2*Mj-6*Msa-69)
                +0.014*_sin(Mj-3*Msa+32))
    elif body == "Uranus":
        pert = (+0.040*_sin(Msa-2*Mu+6) +0.035*_sin(Msa-3*Mu+33)
                -0.015*_sin(Mj-Mu+20))
    return norm360(lon + pert)

def _moon_geo_lon(d, sun):
    N = 125.1228 - 0.0529538083*d
    i = 5.1454
    w = 318.0634 + 0.1643573223*d
    a = 60.2666
    e = 0.054900
    M = norm360(115.3654 + 13.0649929509*d)
    xh,yh,zh,r,v = _orbit_xyz(N,i,w,a,e,M)
    lon = norm360(_atan2(yh, xh))
    lat = _atan2(zh, math.hypot(xh,yh))
    # perturbation arguments
    Ls = sun["L"]; Lm = norm360(N+w+M); Ms = sun["M"]; Mm = M
    D = norm360(Lm - Ls); F = norm360(Lm - N)
    dlon = (-1.274*_sin(Mm-2*D) +0.658*_sin(2*D) -0.186*_sin(Ms)
            -0.059*_sin(2*Mm-2*D) -0.057*_sin(Mm-2*D+Ms) +0.053*_sin(Mm+2*D)
            +0.046*_sin(2*D-Ms) +0.041*_sin(Mm-Ms) -0.035*_sin(D)
            -0.031*_sin(Mm+Ms) -0.015*_sin(2*F-2*D) +0.011*_sin(Mm-4*D))
    return norm360(lon + dlon)

def _node_lon(d):
    """Mean ascending lunar node (Rahu)."""
    return norm360(125.1228 - 0.0529538083*d)

def tropical_longitudes(jd):
    """Return {body: longitude_deg} (tropical/geocentric) via builtin ephemeris."""
    d = jd - 2451543.5
    sun = _sun(d)
    out = {"Sun":sun["lon"], "Moon":_moon_geo_lon(d,sun)}
    for p in ["Mercury","Venus","Mars","Jupiter","Saturn","Uranus","Neptune"]:
        out[p] = _planet_geo_lon(p, d, sun)
    node = _node_lon(d)
    out["North Node"] = node
    out["South Node"] = norm360(node+180)
    return out

def gmst_deg(jd):
    T = (jd - 2451545.0)/36525.0
    g = (280.46061837 + 360.98564736629*(jd-2451545.0)
         + 0.000387933*T*T - (T*T*T)/38710000.0)
    return norm360(g)

def ascendant_mc(jd, lat, lng, ayan=0.0):
    """Return (asc_lon, mc_lon) tropical-minus-ayan (sidereal if ayan>0)."""
    d = jd - 2451543.5
    eps = obliquity(d)
    ramc = norm360(gmst_deg(jd) + lng)             # right ascension of MC
    mc = norm360(_atan2(_sin(ramc), _cos(ramc)*_cos(eps)))
    # Ascendant
    asc = _atan2(_cos(ramc), -(_sin(ramc)*_cos(eps) + _tan(lat)*_sin(eps)))
    asc = norm360(asc)
    return norm360(asc - ayan), norm360(mc - ayan)

