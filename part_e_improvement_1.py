import random
import math
import time

# =========================
# CONFIGURATION
# =========================

DEFAULT_BLOCK_SIZE = 100
TOTAL_BLOCKS = 5

MISSING_PROBABILITY = 0.05
CORRUPTED_PROBABILITY = 0.05

# Get block size from user
try:
    BLOCK_SIZE = int(input("Enter block size: "))
    if BLOCK_SIZE <= 0:
        BLOCK_SIZE = DEFAULT_BLOCK_SIZE
except ValueError:
    BLOCK_SIZE = DEFAULT_BLOCK_SIZE

# =========================
# SENSOR DATA GENERATOR
# =========================

def generate_sensor_sample():

    probability = random.random()

    # Missing sample
    if probability < MISSING_PROBABILITY:
        return None

    # Corrupted sample
    elif probability < (MISSING_PROBABILITY + CORRUPTED_PROBABILITY):
        return random.choice([-20, 150, "ERROR"])

    # Valid sample
    return random.randint(0, 100)

# =========================
# STATISTICS CALCULATION
# =========================

def calculate_statistics(data):

    valid_data = []

    missing_count = 0
    corrupted_count = 0

    for sample in data:

        if sample is None:
            missing_count += 1

        elif isinstance(sample, int) and 0 <= sample <= 100:
            valid_data.append(sample)

        else:
            corrupted_count += 1

    if not valid_data:
        return {
            "max": None,
            "min": None,
            "mean": None,
            "std_dev": None,
            "missing": missing_count,
            "corrupted": corrupted_count
        }

    mean = sum(valid_data) / len(valid_data)

    variance = sum(
        (value - mean) ** 2
        for value in valid_data
    ) / len(valid_data)

    return {
        "max": max(valid_data),
        "min": min(valid_data),
        "mean": mean,
        "std_dev": math.sqrt(variance),
        "missing": missing_count,
        "corrupted": corrupted_count
    }

# =========================
# MAIN PROCESSING
# =========================

def process_stream():

    for block_number in range(1, TOTAL_BLOCKS + 1):

        block = []

        while len(block) < BLOCK_SIZE:

            block.append(generate_sensor_sample())

            # Simulate real-time data arrival
            time.sleep(0.01)

        stats = calculate_statistics(block)

        print("\n==============================")
        print(f"BLOCK {block_number} RESULTS")
        print("==============================")

        print(f"Total Samples Received: {len(block)}")
        print(f"Missing Samples:        {stats['missing']}")
        print(f"Corrupted Samples:      {stats['corrupted']}")

        valid_samples = (
            len(block)
            - stats['missing']
            - stats['corrupted']
        )

        print(f"Valid Samples:          {valid_samples}")

        print("--------------------------------")
        print(f"Maximum Value:          {stats['max']}")
        print(f"Minimum Value:          {stats['min']}")

        if stats['mean'] is not None:
            print(f"Average Value:          {stats['mean']:.2f}")
            print(f"Standard Deviation:     {stats['std_dev']:.2f}")
        else:
            print("Average Value:          N/A")
            print("Standard Deviation:     N/A")

# =========================
# RUN PROGRAM
# =========================

process_stream()