import random
import math
import time

# ----------------------------
# SETTINGS
# ----------------------------
BLOCK_SIZE = 100
TOTAL_BLOCKS = 5

MISSING_RATE = 0.05
CORRUPTED_RATE = 0.05


# ----------------------------
# GENERATE SENSOR DATA
# ----------------------------
def get_sensor_value():

    probability = random.random()

    if probability < MISSING_RATE:
        return None

    if probability < (MISSING_RATE + CORRUPTED_RATE):
        corrupted_values = [-20, 150, "ERROR"]
        return random.choice(corrupted_values)

    return random.randint(0, 100)


# ----------------------------
# PROCESS ONE BLOCK
# ----------------------------
def analyze_block(samples):

    valid_samples = []
    missing_count = 0
    corrupted_count = 0

    for item in samples:

        if item is None:
            missing_count += 1

        elif isinstance(item, int) and 0 <= item <= 100:
            valid_samples.append(item)

        else:
            corrupted_count += 1

    if len(valid_samples) == 0:
        return {
            "max": None,
            "min": None,
            "mean": None,
            "std": None,
            "missing": missing_count,
            "corrupted": corrupted_count
        }

    average = sum(valid_samples) / len(valid_samples)

    variance = 0
    for value in valid_samples:
        variance += (value - average) ** 2

    variance = variance / len(valid_samples)

    return {
        "max": max(valid_samples),
        "min": min(valid_samples),
        "mean": average,
        "std": math.sqrt(variance),
        "missing": missing_count,
        "corrupted": corrupted_count
    }


# ----------------------------
# DISPLAY RESULTS
# ----------------------------
def print_results(block_no, result, total_samples):

    valid_count = (
        total_samples
        - result["missing"]
        - result["corrupted"]
    )

    print("\n==============================")
    print(f"BLOCK {block_no} RESULTS")
    print("==============================")

    print(f"Total Samples Received: {total_samples}")
    print(f"Missing Samples:        {result['missing']}")
    print(f"Corrupted Samples:      {result['corrupted']}")
    print(f"Valid Samples:          {valid_count}")

    print("--------------------------------")
    print(f"Maximum Value:          {result['max']}")
    print(f"Minimum Value:          {result['min']}")
    print(f"Average Value:          {result['mean']:.2f}")
    print(f"Standard Deviation:     {result['std']:.2f}")


# ----------------------------
# MAIN PROGRAM
# ----------------------------
for block_number in range(1, TOTAL_BLOCKS + 1):

    samples = []

    while len(samples) < BLOCK_SIZE:

        samples.append(get_sensor_value())

        # simulate real-time arrival
        time.sleep(0.01)

    statistics = analyze_block(samples)

    print_results(
        block_number,
        statistics,
        len(samples)
    )