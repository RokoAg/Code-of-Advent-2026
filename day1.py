print("Helo")
def count_zero_hits(rotations):
    position = 50      # dial starts at 50
    zero_count = 0     # how many times we land on 0

    for rotation in rotations:
        direction = rotation[0]          # 'L' or 'R'
        distance = int(rotation[1:])     # number of clicks
        for _ in range(distance):
        

            if direction == 'L':
                position -= 1
            else:  # direction == 'R'
                position += 1

            # wrap around the dial (0–99)
            position %= 100

            # check if the dial is at 0
            if position == 0:
                zero_count += 1

    return zero_count


# Example usage:
with open("day1.txt", "r") as file:
    rotations = [line.strip() for line in file if line.strip()]

print(count_zero_hits(rotations))
