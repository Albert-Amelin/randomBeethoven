import numpy as np
import random as r

# calculates distance between p1 and p2 using a modified sup norm
def dist_pixel(p1: np.uint8, p2: np.uint8) -> np.uint8:
    r_max = np.clip(abs(p1[0].astype(np.int16) - p2[0].astype(np.int16)), 0, 255).astype(np.uint8) # type: ignore
    g_max = np.clip(abs(p1[1].astype(np.int16) - p2[1].astype(np.int16)), 0, 255).astype(np.uint8) # type: ignore
    b_max = np.clip(abs(p1[2].astype(np.int16) - p2[2].astype(np.int16)), 0, 255).astype(np.uint8) # type: ignore
    return max(r_max, g_max, b_max)

# calculates distance between two segments using normalized L^1 norm
# segments s1, s2 must have same dimensions
def dist_segments(s1: np.uint8, s2: np.uint8) -> np.uint8:
    dist_pixels_sum = 0
    height = len(s1) # type: ignore
    width = len(s1[0]) # type: ignore
    total_pixels = height*width
    for y in range(height):
        for x in range(width):
            dist_pixels_sum += dist_pixel(s1[y,x], s2[y,x]).astype(np.uint64) # type: ignore
    dist_pixels_sum = dist_pixels_sum // total_pixels
    return dist_pixels_sum.astype(np.uint8) # type: ignore

# adds color to pixel
def add_color(pixel: np.uint8, color: np.uint8):
    for i in range(len(pixel)): # type: ignore
        pixel[i] = np.clip(pixel[i].astype(np.int16) + color[i].astype(np.int16), 0, 255).astype(np.uint8) # type: ignore

# replaces color of a pixel
def replace_color(pixel: np.uint8, color: np.uint8):
    pixel[0] = color[0] # type: ignore
    pixel[1] = color[1] # type: ignore
    pixel[2] = color[2] # type: ignore

# returns segment of canvas
def get_segment(canvas: np.uint8, center, radius) -> np.uint8:
    height = len(canvas) # type: ignore
    width = len(canvas[0]) # type: ignore
    y_min = max(center[1]-radius,0)
    y_max = min(center[1]+radius,height)
    x_min = max(center[0]-radius,0)
    x_max = min(center[0]+radius,width)
    return canvas[y_min:y_max, x_min:x_max] # type: ignore

# places box on canvas, colors are added.
def place_box(canvas: np.uint8, center, radius, color: np.uint8):
    segment = get_segment(canvas, center, radius)
    for row in segment: # type: ignore
        for p in row:
            add_color(p,color)

# places box on canvas, colors are overwritten
def replace_box(canvas: np.uint8, center, radius, color: np.uint8):
    segment = get_segment(canvas, center, radius)
    for row in segment: # type: ignore
        for p in row:
            replace_color(p,color)

# calculates avarage color of pixels in the area
def avarage_color(canvas: np.uint8) -> np.uint8:
    height = len(canvas) # type: ignore
    width = len(canvas[0]) # type: ignore
    total_pixels = height*width
    pixels_sum = np.array([0,0,0], dtype= np.uint64)
    for row in canvas: # type: ignore
        for p in row:
            pixels_sum[0] = pixels_sum[0] + p[0].astype(np.uint64)
            pixels_sum[1] = pixels_sum[1] + p[1].astype(np.uint64)
            pixels_sum[2] = pixels_sum[2] + p[2].astype(np.uint64)
    pixels_sum[0] = pixels_sum[0] // total_pixels
    pixels_sum[1] = pixels_sum[1] // total_pixels
    pixels_sum[2] = pixels_sum[2] // total_pixels
    return pixels_sum.astype(np.uint8) # type: ignore

# trys to place box on canvas using the place_box function.
# If it improves the avarage color in the segment, accept the placement.
def try_place_box(original: np.uint8, canvas: np.uint8, center, radius, color):
    segment_original = get_segment(original, center, radius)
    segment_canvas = get_segment(canvas, center, radius)
    segment_canvas_copy = np.copy(segment_canvas)
    current_dist_segments = dist_segments(segment_original, segment_canvas)
    place_box(segment_canvas_copy, [0,0], 2*(radius + 1), color) # type: ignore
    new_dist_segments = dist_segments(segment_original, segment_canvas_copy) # type: ignore
    if new_dist_segments < current_dist_segments:
        place_box(canvas, center, radius, color)

# trys to place box on canvas using the replace_box function.
# If it improves the avarage color in the segment, accept the placement.
def try_replace_box(original: np.uint8, canvas: np.uint8, center, radius, color):
    segment_original = get_segment(original, center, radius)
    segment_canvas = get_segment(canvas, center, radius)
    segment_canvas_copy = np.copy(segment_canvas)
    current_dist_segments = dist_segments(segment_original, segment_canvas)
    replace_box(segment_canvas_copy, [0,0], 2*(radius + 1), color) # type: ignore
    new_dist_segments = dist_segments(segment_original, segment_canvas_copy) # type: ignore
    if new_dist_segments < current_dist_segments:
        replace_box(canvas, center, radius, color)

# trys to replace pixel on canvas.
# If it improves the color of the pixel, accept the placement
# original and canvas must have same dimensions
def try_replace_pixel(original: np.uint8, canvas: np.uint8, center, color):
    height = len(original) # type: ignore
    width = len(original[0]) # type: ignore
    if 0 <= center[0] and center[0] < width and 0 <= center[1] and center[1] < height:
        current_dist_pixels = dist_pixel(original[center[1], center[0]], canvas[center[1], center[0]])  # type: ignore
        new_dist_pixels = dist_pixel(original[center[1], center[0]], color)  # type: ignore
        if new_dist_pixels < current_dist_pixels:
            replace_color(canvas[center[1], center[0]], color) # type: ignore