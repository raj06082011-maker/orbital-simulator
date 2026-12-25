# Equations

## 1. Gravity's pull (acceleration)
**Equation:** a = mu / r^2

**Symbols:**
- a = acceleration from gravity (units: m/s^2)
- mu = Earth's gravity strength (units: m^3/s^2)
- r = distance from Earth's center (units: m)

I use this to find how hard gravity pulls on the satellite. The farther it is from Earth, the weaker the pull. If the distance doubles, the pull drops to one quarter.

In my code I use the vector version, a = -mu * r_vec / r^3. The minus sign makes the pull point back toward Earth.

## 2. Speed for a circular orbit
**Equation:** v = sqrt(mu / r)

**Symbols:**
- v = orbit speed (units: m/s)
- mu = Earth's gravity strength (units: m^3/s^2)
- r = distance from Earth's center (units: m)

This tells me how fast the satellite has to go sideways to stay in a circle. It keeps falling toward Earth but keeps missing it. At 400 km up, that is about 7,673 m/s.

## 3. Orbital period
**Equation:** T = 2 * pi * sqrt(r^3 / mu)

**Symbols:**
- T = time for one orbit (units: s)
- pi = about 3.14159 (units: none)
- r = distance from Earth's center (units: m)
- mu = Earth's gravity strength (units: m^3/s^2)

This tells me how long one lap around Earth takes. A higher orbit takes longer. At 400 km up, it is about 5,545 seconds, or 92.4 minutes.

## 4. Energy per unit mass
**Equation:** E = v^2 / 2 - mu / r

**Symbols:**
- E = energy for each kilogram of satellite (units: J/kg)
- v = speed of the satellite (units: m/s)
- mu = Earth's gravity strength (units: m^3/s^2)
- r = distance from Earth's center (units: m)

This adds the energy from moving (v^2 / 2) and the energy from gravity (- mu / r). In a circular orbit with only gravity acting, it stays the same, about -2.94 x 10^7 J/kg at 400 km. If it changes in my simulation, my method has some error.

## Constants and sources

| Constant | Value | Source | Date checked |
|---|---|---|---|
| Earth's gravity strength (mu, also called GM) | 0.39860 x 10^6 km^3/s^2 = 3.9860 x 10^14 m^3/s^2 | NASA Earth Fact Sheet: https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html | 12/24/2026 |
| Earth's volumetric mean radius | 6,371.000 km = 6,371,000 m | Same page | 12/24/2026 |

**Unit conversion:** 1 km^3 = 10^9 m^3, so 0.39860 x 10^6 x 10^9 = 3.9860 x 10^14 m^3/s^2.

**Rounding:** My code uses mu = 3.986e14. NASA JPL gives 398600.435507 km^3/s^2 = 3.98600435507 x 10^14 m^3/s^2
(https://ssd.jpl.nasa.gov/astro_par.html). The difference is about 0.0001%, too small to change my results.

**Limitation:** Earth is not a perfect sphere (equatorial radius 6,378.137 km, polar radius 6,356.752 km). My simulation uses the
mean radius, so r = 6,371,000 m + 400,000 m = 6,771,000 m. This matters later when I compare with the ISS.

Everything in this project is in **meters and seconds**.

## My test targets (400 km orbit), checked with code/check_numbers.py
- Gravity's pull: 8.69 m/s^2
- Circular speed: 7672.6 m/s
- Orbital period: 5544.9 s (92.4 minutes)
- Energy per kg: -2.943 x 10^7 J/kg