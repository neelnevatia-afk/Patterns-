

def mirrored_right_angle(n):
    for i in range(1, n + 1):
        # Print spaces first to push stars to the right
        print(" " * (n - i) + "*" * i)

# Example usage
num_rows = int(input("Enter the number of rows for the mirrored right-angled triangle: "))
mirrored_right_angle(num_rows)              