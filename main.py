import time
import pygame
from functions import *
from objects import *
from constants import *

mouse_x, mouse_y = 0, 0  # начальное положение мышки (начальные значения не очень влияют)
k = k_init

pygame.init()
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Planetary acceleration")
style = pygame.font.SysFont("arial", 36)
render_fps = style.render('fps ' + str(fps), True, 'blue')
render_time_speed = style.render('acceleration: ' + str(time_speed), True, 'blue')

btn_style = pygame.font.SysFont("arial", 20)
btn_x = screen_width - 200
btn_y = 30
add_btn = Button(btn_x, btn_y, 150, 50, btn_style, 'Button One', add_new_satellite)

planets = []

# Солнце
p = SpaceObject(0, 0, 696_000_000, 1.9891 * 10 ** 30, 'orange')
planets.append(p)

for i in range(14, 20):
    p = SpaceObject((-1) ** i * (i * 10 ** 9 + 10 ** 9), 0, 1, 1, 'green')
    planets.append(p)
    planets[i - 13].speed[1] += (-1) ** i * 29273.6 * time_speed / fps

tick = 0
tm = time.time()
running = True  # стандартная переменная для запуска цикла
while running:
    tick += 1
    if tick == 100:  # чтобы fps в левом углу не сходил с ума и не происходило деление на ноль
        tick = 0
        render_fps = style.render("fps:" + str(int(100 / (time.time() - tm))), True, "blue")
        tm = time.time()

    for event in pygame.event.get():  # начинаем обрабатывать команды
        if event.type == pygame.QUIT:  # выход
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:  # нажатие любой кнопки мыши
            x = event.pos[0]  # определяем где находится мышка у пользователя
            y = event.pos[1]
            new_x = mouse_x + x * k  # считаем коэффициенты для в нашей "размерности"
            new_y = mouse_y + y * k

            if event.button == 4:  # колёсико мышки вперёд - приближение космической карты
                k *= 0.85
                mouse_x = new_x - x * k
                mouse_y = new_y - y * k

            if event.button == 5:  # колёсико мышки назад - отдаление космической карты
                k /= 0.85
                mouse_x = new_x - x * k
                mouse_y = new_y - y * k

            if event.button == 3:  # правая кнопка мыши - добавляем планету в точку, куда указывает мышка
                planets.append(SpaceObject(new_x, new_y, 6371000, 5.9722 * 10 ** 24, 'blue'))

            if event.button == 2:  # нажатие колёсика - ускорение работы программы
                if time_speed >= 100000:
                    time_speed = 1
                    for i in planets:
                        i.speed[0] /= 100000  # уменьшение скоростей планет
                        i.speed[1] /= 100000
                else:
                    time_speed *= 10
                    for i in planets:
                        i.speed[0] *= 10
                        i.speed[1] *= 10

                render_time_speed = style.render('acceleration: ' + str(time_speed), True, 'blue')  # обновляем отображение ускорения

        if event.type == pygame.MOUSEMOTION:  # для перемещения по космической карте с помощью удержания левой кнопки мыши
            if pygame.mouse.get_pressed()[0]:
                mouse_x -= event.rel[0] * k
                mouse_y -= event.rel[1] * k

    collides = []  # массив для определения кортежей столкновений
    update_forces(planets, collides)  # находим все столкновения

    remove_collides(planets, collides)  # обрабатываем все столкновения

    screen.fill("black")  # обновляем чёрный фон

    new_planets = []
    for planet in planets:
        if planet.status:  # выбираем только те планеты, которые ещё не столкнулись
            planet.update_coordinates(k)  # обновляем их значения
            planet.f = [0, 0]  # сбрасываем действующие силы
            new_planets.append(planet)  # сохраняем "живые" планеты
            planet.draw(screen, mouse_x, mouse_y, k)  # отображаем всё
    planets = new_planets  # обновляем массив

    add_btn.process(screen)
    pygame.display.update()
pygame.quit()  # заканчиваем
