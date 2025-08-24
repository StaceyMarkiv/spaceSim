import pygame
from constants import *

__all__ = ['Planet']


class Planet:

    def __init__(self, x, y, r, m, color):  # задаём начальные параметры
        self.x = x  # координата по оси Ох
        self.y = y  # координата по оси Оу
        self.r = r  # радиус планеты
        self.m = m  # масса планеты
        self.color = color  # цвет планеты
        self.speed = [0, 0]  # скорость которую имеет планета
        self.f = [0, 0]  # сила, которые действуют на планету
        self.status = True  # существует планета или уже нет
        self.trace_count = 0  # переменная, чтобы "не очень часто" выводить траекторию планеты, иначе сильно упало бы fps
        self.trace = []  # точки траектории нашей планеты

    def update_coordinates(self, k):  # обновляем скорость, координату и траекторию
        self.speed[0] += (self.f[0] / self.m) * time_speed ** 2 / fps ** 2
        self.speed[1] += (self.f[1] / self.m) * time_speed ** 2 / fps ** 2

        self.x += self.speed[0]
        self.y += self.speed[1]

        self.trace_count += (self.speed[0] ** 2 + self.speed[1] ** 2) ** 0.5
        if self.trace_count / k >= 7:  # чем меньше число после знака, тем более сплошной будет траектория при выводе
            self.trace_count = 0
            self.trace.append((self.x, self.y))
        if len(self.trace) > 1000:  # Также, чтобы не проседало fps, когда много точек, начинаем удалять с конца
            self.trace.pop(0)

    def draw(self, screen, mouse_x, mouse_y, k):  # отображаем все планеты и их траектории
        pygame.draw.circle(screen, self.color, ((self.x - mouse_x) / k, (self.y - mouse_y) / k), self.r / k)
        for i in self.trace:
            pygame.draw.circle(screen, self.color, ((i[0] - mouse_x) / k, (i[1] - mouse_y) / k), 1)
