import math

mu = 3.986e14   # Earth's gravity strength, m^3/s^2
r = 6771000     # distance from Earth's center, m (400 km orbit)

# 1. Gravity's pull: a = mu / r^2
a = mu / r**2
print("Gravity's pull:", round(a, 2), "m/s^2")

# 2. Circular orbit speed: v = sqrt(mu / r)
v = math.sqrt(mu / r)
print("Orbit speed:", round(v, 1), "m/s")

# 3. Orbital period: T = 2 * pi * sqrt(r^3 / mu)
T = 2 * math.pi * math.sqrt(r**3 / mu)
print("Orbital period:", round(T, 1), "s =", round(T / 60, 1), "minutes")

# 4. Energy per unit mass: E = v^2 / 2 - mu / r
E = v**2 / 2 - mu / r
print("Energy per kg:", f"{E:.3e}", "J/kg")