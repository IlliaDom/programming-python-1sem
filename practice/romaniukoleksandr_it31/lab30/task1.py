import math



print("Oleksandr Romaniuk, IT-31")



ROOM_HEIGHT = 3.1
ROOM_WIDTH = 2.6
ROOM_LENGTH = 3.7

DOORS_HEIGHT = 2.1
DOORS_WIDTH = 0.7

WINDOW_HEIGHT = 1.2
WINDOW_WIDTH = 0.9

TILE_WIDTH = 0.3
TILE_HEIGHT = 0.3



floor_area = ROOM_LENGTH * ROOM_WIDTH
walls_area = 2 * (ROOM_HEIGHT * ROOM_LENGTH) + 2 * (ROOM_HEIGHT * ROOM_WIDTH) - 2 * (DOORS_HEIGHT * DOORS_WIDTH) - WINDOW_HEIGHT * WINDOW_WIDTH



floor_diagonal = math.hypot(ROOM_LENGTH, ROOM_WIDTH)
room_diagonal = math.dist((0, 0, 0), (ROOM_LENGTH, ROOM_WIDTH, ROOM_HEIGHT))



tiles_count = floor_area / (TILE_HEIGHT * TILE_WIDTH)

tiles_count_rounded = int(round(tiles_count))
tiles_count_ceiled = int(math.ceil(tiles_count))
tiles_count_floored = int(math.floor(tiles_count))

tiles_count_spared = math.ceil(tiles_count_ceiled * 1.1)



paint_volume = 2*(walls_area / 10)
paint_cans = math.ceil(paint_volume / 2.5)

tiles_cost_first = tiles_count_spared * 100.1

tiles_cost_second = 0

for _ in range(0, int(tiles_count_spared)):
    tiles_cost_second += 100.1

cost_difference = abs(tiles_cost_first - tiles_cost_second)

if __name__ == "__main__":
    print(f"room: {ROOM_LENGTH} x {ROOM_WIDTH} x {ROOM_HEIGHT} m")
    print(f"floor area: {floor_area:.2f} m2")
    print(f"walls area: {walls_area:.2f} m2 (without windows and doors)")
    print(f"floor diag: {floor_diagonal:.2f}")
    print(f"room diag: {room_diagonal:.2f} \n")

    print(f"tiles exact: {tiles_count:.2f}")
    print(f"\tround: {tiles_count_rounded}")
    print(f"\tfloor: {tiles_count_floored}")
    print(f"\tceil: {tiles_count_ceiled}")
    print(f"tiles to buy: {tiles_count_spared} (+10% spare)")
    print(f"paint: {paint_volume:.2f} l -> {paint_cans} cans of 2.5 l\n")

    print(f"tiles cost: {tiles_cost_second:.2f} UAH")
    print(f"sum == mul: {tiles_cost_first == tiles_cost_second}")
    print(f"isclose: {math.isclose(tiles_cost_first, tiles_cost_second)}")
    print(f"difference: {cost_difference}")