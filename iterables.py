planets = ["Mercury", "Venus", "Earth", "Mars"]

print(planets[0])
print(planets[-1])
print(planets[1:3])

planets.append("Jupiter")
planets.remove("Venus")

for planet in planets:
    print(planet.upper())

print("Earth" in planets)
print(len(planets))

for index, planet in enumerate(planets):
    print(index, planet)