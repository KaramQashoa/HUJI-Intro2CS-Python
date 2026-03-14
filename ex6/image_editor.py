#################################################################
# FILE : image_editor.py
# WRITER : karam.qashoa , karam.qashoa@bava.cs.huji.ac.il , 326608569
# EXERCISE : intro2cs ex6 2025
# DESCRIPTION: A simple program that...
# STUDENTS I DISCUSSED THE EXERCISE WITH: Bugs Bunny, b_bunny.
#								 	      Daffy Duck, duck_daffy.
# WEB PAGES I USED: www.looneytunes.com/lola_bunny
# NOTES: ...
#################################################################
from math import floor

##############################################################################
#                                   Imports                                  #
##############################################################################
from semester_1.ex6.ex6_helper import *
from typing import List
import sys

##############################################################################
#                                  Functions                                 #
##############################################################################

def create_new_image(width, height):
    new_image = []
    for row in range(height):
        row_image = []
        for col in range(width):
            row_image.append(0)
        new_image.append(row_image)
    return new_image

def quantize_levels(N: int) -> List[int]:
    levels = [0]

    step = 255 / (N - 1)
    for i in range(1,N):
        levels.append(floor(round(i * step)))
    return levels

def quantize(image: SingleChannelImage, N: int) -> SingleChannelImage:
    if N <= 1:
        return [[0 for _ in row] for row in image]

    levels = quantize_levels(N)
    height = len(image)
    width = len(image[0])
    new_image = []

    for row in range(height):
        new_row = []
        for col in range(width):
            pixel = image[row][col]
            closest = min(levels, key=lambda x: (abs(x - pixel), pixel -x))
            i = 0
            while i < len(levels) and levels[i] < pixel:
                i += 1

            if floor(((levels[i] + levels[i - 1]) / 2) - 1) <= pixel:
                closest = levels[i]

            new_row.append(round(closest))

        new_image.append(new_row)

    return new_image

def quantize_colored_image(image: ColoredImage, N: int) -> ColoredImage:
    channels = separate_channels(image)

    quantized_channels = []
    for channel in channels:
        quantized = quantize(channel, N)
        quantized_channels.append(quantized)

    return combine_channels(quantized_channels)

def separate_channels(image: ColoredImage) -> List[SingleChannelImage]:
    if len(image) == 0 or len(image[0]) == 0:
        return []
    num_channels = len(image[0][0])
    channels = [[] for _ in range(num_channels)]
    for row in image:
        for c in range(num_channels):
            channels[c].append([pixel[c] for pixel in row])
    return channels

def combine_channels(channels: List[SingleChannelImage]) -> ColoredImage:
    num_channels = len(channels)
    height = len(channels[0])
    width = len(channels[0][0])
    image = []
    for row in range(height):
        row_pixels = []
        for col in range(width):
            pixel = [channels[c][row][col] for c in range(num_channels)]
            row_pixels.append(pixel)
        image.append(row_pixels)
    return image

def RGB2grayscale(colored_image: ColoredImage) -> SingleChannelImage:
    grayscale_image = []
    for row in colored_image:
        gray_row = []
        for pixel in row:
            value = int(round(0.299 * pixel[0] + 0.587 * pixel[1] + 0.114 * pixel[2]))
            gray_row.append(value)
        grayscale_image.append(gray_row)
    return grayscale_image

def blur_kernel(size: int) -> Kernel:
    blur_kernel_list = []
    value = 1 / (size ** 2)
    for i in range(size):
        row = []
        for k in range(size):
            row.append(value)
        blur_kernel_list.append(row)
    return blur_kernel_list

def apply_kernel(image: list[list[int]], kernel: list[list[float]]) -> list[list[int]]:
    height = len(image)
    width = len(image[0])
    k_size = len(kernel)
    offset = k_size // 2
    new_image = []

    for i in range(height):
        new_row = []
        for j in range(width):
            acc = 0.0
            for ki in range(k_size):
                for kj in range(k_size):
                    # مواقع الجيران
                    ni = i + ki - offset
                    nj = j + kj - offset

                    # التعامل مع البكسلات خارج حدود الصورة: نستخدم قيمة البكسل الحالي
                    if 0 <= ni < height and 0 <= nj < width:
                        pixel = image[ni][nj]
                    else:
                        pixel = image[i][j]

                    acc += pixel * kernel[ki][kj]

            # تقيد النتيجة بين 0 و-255
            new_value = round(acc)
            new_value = max(0, min(255, new_value))
            new_row.append(new_value)
        new_image.append(new_row)

    return new_image

def bilinear_interpolation(image: SingleChannelImage, y: float, x: float) -> int:
    height = len(image)
    width = len(image[0])
    y0 = int(y // 1)
    x0  = int(x // 1)
    x1 = min(x0 + 1, width - 1)
    y1 = min(y0 + 1, height - 1)

    pixel_11 = image[y0][x0]
    pixel_21 = image[y0][x1]
    pixel_12 = image[y1][x0]
    pixel_22 = image[y1][x1]

    dx = x - x0
    dy = y - y0
    interpolated_value = (1 - dx) * (1 - dy) * pixel_11 + dx * (1 - dy) * pixel_21 +\
                         (1 - dx) * dy * pixel_12 + dx * dy * pixel_22
    return int(round(interpolated_value))

def resize(image: SingleChannelImage, new_height: int, new_width: int) -> SingleChannelImage:
    colored_image = create_new_image(new_width, new_height)
    orig_height = len(image)
    orig_width = len(image[0])

    for row in range(new_height):
        for col in range(new_width):
            if new_height > 1:
                orig_y = row * (orig_height - 1) / (new_height - 1)
            else:
                orig_y = 0
            if new_width > 1:
                orig_x = col * (orig_width - 1) / (new_width - 1)
            else:
                orig_x = 0
            colored_image[row][col] = bilinear_interpolation(image, orig_y, orig_x)

    return colored_image

def rotate_90(image: SingleChannelImage, direction: str) -> SingleChannelImage:
    if direction.upper() in ['R', 'RIGHT']:
        return [ [ image[row][col] for row in range(len(image)-1, -1, -1) ] for col in range(len(image[0])) ]
    elif direction.upper() in ['L', 'LEFT']:
        return [ [ image[row][col] for row in range(len(image)) ] for col in range(len(image[0])-1, -1, -1) ]
    else:
        return image

def get_edges(image: SingleChannelImage, blur_size: int, block_size: int, c: float) -> SingleChannelImage:
    # تطبيق Blur أولاً
    kernel = blur_kernel(blur_size)
    blurred = apply_kernel(image, kernel)

    height = len(blurred)
    width = len(blurred[0])
    new_image = [[0 for _ in range(width)] for _ in range(height)]
    offset = block_size // 2

    for row in range(height):
        for col in range(width):
            total = 0
            count = 0

            # حساب متوسط المنطقة المحيطة
            for i in range(-offset, offset + 1):
                for j in range(-offset, offset + 1):
                    ni = row + i
                    nj = col + j
                    if 0 <= ni < height and 0 <= nj < width:
                        total += blurred[ni][nj]
                        count += 1

            mean = total / count if count > 0 else 0
            threshold = mean - c

            # عكس الشرط للحصول على الحواف الصحيحة
            if blurred[row][col] < threshold:
                new_image[row][col] = 0
            else:
                new_image[row][col] = 255

    return new_image


def handle_process(image, func, *args):
    print("hi")
    """
    Helper function to handle color separation for filters that work on single channels.
    If image is color (3D), separate -> apply to each -> combine.
    If image is grayscale (2D), just apply.
    """
    # Check if image is 3D (Color) -> List of lists of lists
    if isinstance(image[0][0], list):
        channels = separate_channels(image)
        processed_channels = []
        for channel in channels:
            processed_channels.append(func(channel, *args))
        return combine_channels(processed_channels)
    else:
        # Image is 2D (Grayscale)
        return func(image, *args)


def image_editor_main():
    # 1. Check Arguments [cite: 569-572]
    if len(sys.argv) != 2:
        print("Usage: python3 image_editor.py <image_path>")
        return

    image_path = sys.argv[1]

    try:
        current_image = load_image(image_path)
    except (FileNotFoundError, Exception) as e:

        print(f"Error loading image: {e}")
        return

    # 3. Main Loop [cite: 580-583]
    while True:
        print("\nSelect an operation:")
        print("1. Convert to Grayscale")
        print("2. Blur")
        print("3. Resize")
        print("4. Rotate 90 degrees")
        print("5. Get Edges")
        print("6. Quantize")
        print("7. Show Image")
        print("8. Exit")

        choice = input("Enter your choice: ")

        # --- Option 1: Grayscale [cite: 598-599] ---
        if choice == '1':
            # Check if already grayscale (2D list)
            if not isinstance(current_image[0][0], list):
                print("Image is already grayscale.")
            else:
                current_image = RGB2grayscale(current_image)
                print("Converted to grayscale.")

        # --- Option 2: Blur [cite: 600-603] ---
        elif choice == '2':
            try:
                size_input = input("Enter kernel size (odd, positive integer): ")
                size = int(size_input)
                if size > 0 and size % 2 == 1:
                    kernel = blur_kernel(size)
                    current_image = handle_process(current_image, apply_kernel, kernel)
                    print("Blur applied.")
                else:
                    print("Invalid input: Size must be positive and odd.")
            except ValueError:
                print("Invalid input: Please enter an integer.")

        # --- Option 3: Resize [cite: 604-610] ---
        elif choice == '3':
            try:
                dims = input("Enter new height and width (separated by comma): ").split(',')
                if len(dims) == 2:
                    h, w = int(dims[0]), int(dims[1])
                    if h > 1 and w > 1:
                        current_image = handle_process(current_image, resize, h, w)
                        print("Resize applied.")
                    else:
                        print("Invalid input: Dimensions must be greater than 1.")
                else:
                    print("Invalid input: Format should be 'height,width'.")
            except ValueError:
                print("Invalid input: Please enter integers.")

        # --- Option 4: Rotate [cite: 611-613] ---
        elif choice == '4':
            direction = input("Enter direction ('R' or 'L'): ")
            if direction == 'R' or direction == 'L':
                current_image = rotate_90(current_image, direction)
                print(f"Rotated {direction}.")
            else:
                print("Invalid input: Direction must be 'R' or 'L'.")

        # --- Option 5: Edges [cite: 615-622] ---
        elif choice == '5':
            try:
                params = input("Enter blur_size, block_size, c (separated by commas): ").split(',')
                if len(params) == 3:
                    blur_sz = int(params[0])
                    block_sz = int(params[1])
                    c = float(params[2])

                    if (blur_sz > 0 and blur_sz % 2 == 1 and
                            block_sz > 0 and block_sz % 2 == 1 and c >= 0):

                        if isinstance(current_image[0][0], list):
                            current_image = RGB2grayscale(current_image)

                        current_image = get_edges(current_image, blur_sz, block_sz, c)
                        print("Edges detected.")
                    else:
                        print("Invalid input: Sizes must be odd/positive, c must be non-negative.")
                else:
                    print("Invalid input: Format should be 'blur_size,block_size,c'.")
            except ValueError:
                print("Invalid input: Please check your numbers.")

        # --- Option 6: Quantize [cite: 623-627] ---
        elif choice == '6':
            try:
                n_input = input("Enter number of colors (integer > 1): ")
                n = int(n_input)
                if n > 1:
                    current_image = handle_process(current_image, quantize, n)
                    print("Quantization applied.")
                else:
                    print("Invalid input: N must be greater than 1.")
            except ValueError:
                print("Invalid input: Please enter an integer.")

        # --- Option 7: Show Image [cite: 628-629] ---
        elif choice == '7':
            show_image(current_image)

        # --- Option 8: Exit [cite: 630-633] ---
        elif choice == '8':
            save_path = input("Enter file path to save image: ")
            try:
                save_image(current_image, save_path)
                print("Image saved successfully. Exiting.")
                break
            except Exception as e:
                print(f"Failed to save image: {e}")

                break

        else:
            print("Invalid choice. Please try again.")

if __name__ == '__main__':
    image_editor_main()