from objects import SpaceObject
from constants import *

__all__ = [
    'update_forces',
    'remove_collides',
    'add_new_satellite'
]


def update_forces(planets, collides):
    for i in range(len(planets)):
        for j in range(i + 1, len(planets)):
            dif_x = planets[j].x - planets[i].x  # разница между двумя планетами по х
            dif_y = planets[j].y - planets[i].y  # разница между двумя планетами по y
            d = (dif_x ** 2 + dif_y ** 2) ** 0.5  # пифагорово расстояние между планетами
            f = G * planets[i].m * planets[j].m / d ** 2  # Сила между двумя планетами

            planets[i].f[0] += dif_x * f / d  # обновляем действующие силы на тело
            planets[i].f[1] += dif_y * f / d

            planets[j].f[0] -= dif_x * f / d
            planets[j].f[1] -= dif_y * f / d

            if planets[i].r + planets[j].r > d:  # Находим какие две планеты сталкиваются друг с другом
                collides.append((i, j))


def remove_collides(planets, collides):
    for i in collides:
        p1 = planets[i[0]]
        p2 = planets[i[1]]
        if p1.status and p2.status:  # если обе планеты ещё существуют
            if p1.m > p2.m:  # какая планета больше по массе, та и выиграла
                new_planet = SpaceObject(p1.x, p1.y, p1.r + p2.r, p1.m + p2.m, p1.color)
            else:
                new_planet = SpaceObject(p2.x, p2.y, p1.r + p2.r, p1.m + p2.m, p2.color)

            new_planet.speed = [(p1.m * p1.speed[0] + p2.m * p2.speed[0]) / (p1.m + p2.m),
                                (p1.m * p1.speed[1] + p2.m * p2.speed[1]) / (p1.m + p2.m)]

            planets.append(new_planet)
            p1.status = p2.status = 0


def add_new_satellite():
    print('add btn pressed')
