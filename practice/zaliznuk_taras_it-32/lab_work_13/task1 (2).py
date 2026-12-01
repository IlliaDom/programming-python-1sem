# Завдання 1. Калькулятор ремонту
import math

print("Tars Zaliznyuk, PZ-11")

# Розміри в метрах (замініть на виміряні розміри своєї кімнати)
ROOM_LENGTH = 4.4
ROOM_WIDTH = 3.2
ROOM_HEIGHT = 2.6
DOOR_WIDTH, DOOR_HEIGHT = 0.9, 2.0
WINDOW_WIDTH, WINDOW_HEIGHT = 1.3, 1.4
TILE_SIDE = 0.30          # плитка 30 x 30 см
TILE_PRICE = 43.20        # грн за плитку
SPARE = 1.10              # запас 10 %
PAINT_PER_M2 = 0.1        # 1 л на 10 м2 за шар
PAINT_LAYERS = 2
CAN_SIZE = 2.5            # л

floor_area = ROOM_LENGTH * ROOM_WIDTH
wall_area = (2 * (ROOM_LENGTH + ROOM_WIDTH) * ROOM_HEIGHT
             - DOOR_WIDTH * DOOR_HEIGHT - WINDOW_WIDTH * WINDOW_HEIGHT)
floor_diagonal = math.hypot(ROOM_LENGTH, ROOM_WIDTH)
room_diagonal = math.dist((0, 0, 0), (ROOM_LENGTH, ROOM_WIDTH, ROOM_HEIGHT))

tiles_exact = floor_area / (TILE_SIDE * TILE_SIDE)
# Купувати треба цілими плитками й з запасом, тому math.ceil
tiles_to_buy = math.ceil(tiles_exact * SPARE)

paint_liters = wall_area * PAINT_PER_M2 * PAINT_LAYERS
paint_cans = math.ceil(paint_liters / CAN_SIZE)

cost_mul = tiles_to_buy * TILE_PRICE
cost_sum = 0.0
for _ in range(tiles_to_buy):
    cost_sum += TILE_PRICE
difference = abs(cost_sum - cost_mul)

print(f"{'room:':<15}{ROOM_LENGTH} x {ROOM_WIDTH} x {ROOM_HEIGHT} m")
print(f"{'floor area:':<15}{floor_area:.2f} m2")
print(f"{'wall area:':<15}{wall_area:.2f} m2 (without door and window)")
print(f"{'floor diag:':<15}{floor_diagonal:.2f} m")
print(f"{'room diag:':<15}{room_diagonal:.2f} m")
print()
print(f"{'tiles exact:':<15}{tiles_exact:.2f}")
print(f"{'  round:':<15}{round(tiles_exact)}")
print(f"{'  floor:':<15}{math.floor(tiles_exact)}")
print(f"{'  ceil:':<15}{math.ceil(tiles_exact)}")
print(f"{'tiles to buy:':<15}{tiles_to_buy} (+10% spare)")
print(f"{'paint:':<15}{paint_liters:.2f} l -> {paint_cans} cans of {CAN_SIZE} l")
print()
print(f"{'tiles cost:':<15}{cost_mul:.2f} UAH")
print(f"{'sum == mul:':<15}{cost_sum == cost_mul}")
print(f"{'isclose:':<15}{math.isclose(cost_sum, cost_mul)}")
print(f"{'difference:':<15}{difference}")
