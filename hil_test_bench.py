# test_hil.py
# Simulated HIL test bench

def run_test():
    # Simulate a sensor value
    sensor_input = 5
    expected_output = sensor_input * 2  # dummy logic

    # Simulate processing
    actual_output = sensor_input * 2

    if actual_output == expected_output:
        print("TEST PASSED ✅")
        return True
    else:
        print("TEST FAILED ❌")
        return False

if __name__ == "__main__":
    success = run_test()
    if not success:
        exit(1)  # non-zero exit triggers CI failure
