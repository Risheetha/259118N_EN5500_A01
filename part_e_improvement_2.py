import random
import math
import time

# ==================================
# SENSOR DATA GENERATOR
# ==================================
def create_sensor_stream(sample_count=500,
                         missing_rate=0.05,
                         corrupted_rate=0.05):

    for _ in range(sample_count):

        probability = random.random()

        if probability < missing_rate:
            yield None

        elif probability < (missing_rate + corrupted_rate):
            yield random.choice([-10, 150, "ERROR"])

        else:
            yield random.randint(0, 100)


# ==================================
# CALCULATE BLOCK STATISTICS
# ==================================
def calculate_block_statistics(data_block):

    valid_data = []
    missing = 0
    corrupted = 0

    for value in data_block:

        if value is None:
            missing += 1

        elif isinstance(value, int) and 0 <= value <= 100:
            valid_data.append(value)

        else:
            corrupted += 1

    results = {
        "missing": missing,
        "corrupted": corrupted,
        "valid": len(valid_data)
    }

    if valid_data:

        mean = sum(valid_data) / len(valid_data)

        variance = (
            sum((x - mean) ** 2 for x in valid_data)
            / len(valid_data)
        )

        results.update({
            "max": max(valid_data),
            "min": min(valid_data),
            "mean": mean,
            "std_dev": math.sqrt(variance)
        })

    else:

        results.update({
            "max": None,
            "min": None,
            "mean": None,
            "std_dev": None
        })

    return results


# ==================================
# DISPLAY RESULTS
# ==================================
def display_results(block_number, statistics, total_samples):

    print("\n====================================")
    print(f"BLOCK {block_number} RESULTS")
    print("====================================")

    print(f"Total Samples Received: {total_samples}")
    print(f"Missing Samples:        {statistics['missing']}")
    print(f"Corrupted Samples:      {statistics['corrupted']}")
    print(f"Valid Samples:          {statistics['valid']}")

    print("------------------------------------")

    if statistics["valid"] > 0:

        print(f"Maximum Value:          {statistics['max']}")
        print(f"Minimum Value:          {statistics['min']}")
        print(f"Average (Mean):         {statistics['mean']:.2f}")
        print(f"Standard Deviation:     {statistics['std_dev']:.2f}")

    else:

        print("No valid samples available.")


# ==================================
# PROCESS DATA STREAM
# ==================================
def process_stream(stream,
                   block_size=100,
                   use_sliding_window=True,
                   slide_step=50):

    print("\nStarting Sensor Stream Processing...")

    window = []
    block_number = 0

    for sample in stream:

        window.append(sample)

        if len(window) >= block_size:

            block_number += 1

            stats = calculate_block_statistics(window)

            display_results(
                block_number,
                stats,
                len(window)
            )

            if use_sliding_window:

                window = window[slide_step:]

                print(
                    f"Sliding Window Updated "
                    f"(Step Size = {slide_step})"
                )

            else:

                window.clear()

            time.sleep(0.1)


# ==================================
# MAIN PROGRAM
# ==================================
if __name__ == "__main__":

    sensor_stream = create_sensor_stream(
        sample_count=300
    )

    process_stream(
        sensor_stream,
        block_size=100,
        use_sliding_window=True,
        slide_step=50
    )