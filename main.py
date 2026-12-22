import numpy as np
from PIL import Image
import random as r
import sys
sys.path.insert(0, "/")
import functions

img = Image.open('Beethoven_small.jpeg')
Beethoven = np.asarray(img)
height = len(Beethoven)
width = len(Beethoven[0])
canvas = np.array([[[0,0,0] for _ in range(width)] for __ in range(height)], dtype=np.uint8)

def rand_Beethoven_v1(Beethoven: np.uint8, canvas: np.uint8, height, width, max_iter, min_radius, max_radius, filename: str):
    percentage = 0
    for i in range(max_iter):
        rand_r = np.random.randint(low = 0, high=10)
        rand_g = np.random.randint(low = 0, high=10)
        rand_b = np.random.randint(low = 0, high=10)
        rand_color = np.array([rand_r, rand_g, rand_b], dtype=np.uint8)
        rand_center = [r.randint(0,width-1), r.randint(0,height-1)]
        rand_radius = r.randint(min_radius,max_radius)
        functions.try_place_box(Beethoven, canvas, rand_center, rand_radius, rand_color)
        if 100*i // max_iter > percentage:
            percentage += 1
            print(percentage)
    img = Image.fromarray(canvas)
    img.save(filename)

def rand_Beethoven_v2(Beethoven: np.uint8, canvas: np.uint8, height, width, max_iter, filename: str):
    percentage = 0
    for i in range(max_iter):
        rand_center = [r.randint(0,width-1), r.randint(0,height-1)]
        rand_color = np.random.randint(low=0, high=256, size=3, dtype=np.uint8)
        functions.try_replace_pixel(Beethoven, canvas, rand_center, rand_color)
        if 100*i // max_iter > percentage:
            percentage += 1
            print(percentage)
    img = Image.fromarray(canvas)
    img.save(filename)

def rand_Beethoven_v3(Beethoven: np.uint8, canvas: np.uint8, height, width, canvas_scans, filename: str):
    for i in range(canvas_scans):
        for y in range(height):
            for x in range(width):
                rand_color = np.random.randint(low=0, high=256, size=3, dtype=np.uint8)
                functions.try_replace_pixel(Beethoven, canvas, [x,y], rand_color)
        print(i)
    img = Image.fromarray(canvas)
    img.save(filename)

def rand_Beethoven_v4(Beethoven: np.uint8, canvas: np.uint8, height, width, max_iter, min_radius, max_radius, filename: str):
    percentage = 0
    for i in range(max_iter):
        rand_r = np.random.randint(low = 0, high=255)
        rand_g = np.random.randint(low = 0, high=255)
        rand_b = np.random.randint(low = 0, high=255)
        rand_color = np.array([rand_r, rand_g, rand_b], dtype=np.uint8)
        rand_center = [r.randint(0,width-1), r.randint(0,height-1)]
        rand_radius = r.randint(min_radius,max_radius)
        functions.try_replace_box(Beethoven, canvas, rand_center, rand_radius, rand_color)
        if 100*i // max_iter > percentage:
            percentage += 1
            print(percentage)
    img = Image.fromarray(canvas)
    img.save(filename)



# rand_Beethoven_v1(Beethoven, canvas, height, width, 1000000, 1, 3, "random_Beethoven_v1_0.png")
# rand_Beethoven_v1(Beethoven, canvas, height, width, 1000, 5, 50, "random_Beethoven_v1_1.png")
# rand_Beethoven_v2(Beethoven, canvas, height, width, 50000000, "random_Beethoven_v2_1.png")
# rand_Beethoven_v3(Beethoven, canvas, height, width, 5, "random_Beethoven_v3_1.png")
# rand_Beethoven_v4(Beethoven, canvas, height, width, 1000000, 1, 3, "random_Beethoven_v4_0.png")
rand_Beethoven_v4(Beethoven, canvas, height, width, 100000, 1, 3, "random_Beethoven_v4_1.png")


