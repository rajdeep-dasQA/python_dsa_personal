#!/usr/bin/env python3
"""
Username Chain Generator
Generates usernames from rajdeep1 to rajdeep150000
"""


def generate_username_chain(base_name, start=1, end=150000, output_file="username_chain.txt"):
    """
    Generate a chain of usernames

    Args:
        base_name: Base username (e.g., "rajdeep")
        start: Starting number (default: 1)
        end: Ending number (default: 150000)
        output_file: Output filename (default: "username_chain.txt")
    """

    print(f"Generating usernames from {base_name}{start} to {base_name}{end}")
    print(f"Total usernames: {end - start + 1:,}")
    print(f"Output file: {output_file}\n")

    # Generate and write usernames
    with open(output_file, 'w') as f:
        for i in range(start, end + 1):
            username = f"{base_name}{i}\n"
            f.write(username)

            # Progress indicator every 10000 usernames
            if i % 10000 == 0:
                print(f"Generated {i:,} usernames...")

    print(f"\n✓ Successfully generated {end - start + 1:,} usernames!")
    print(f"✓ Saved to: {output_file}")


def generate_username_chain_csv(base_name, start=1, end=150000, output_file="username_chain.csv"):
    """
    Generate usernames in CSV format with index

    Args:
        base_name: Base username (e.g., "rajdeep")
        start: Starting number (default: 1)
        end: Ending number (default: 150000)
        output_file: Output CSV filename
    """
    import csv

    print(f"Generating CSV with usernames from {base_name}{start} to {base_name}{end}")
    print(f"Total usernames: {end - start + 1:,}")
    print(f"Output file: {output_file}\n")

    with open(output_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Index', 'Username'])  # Header

        for i in range(start, end + 1):
            username = f"{base_name}{i}"
            writer.writerow([i, username])

            if i % 10000 == 0:
                print(f"Generated {i:,} usernames...")

    print(f"\n✓ Successfully generated {end - start + 1:,} usernames!")
    print(f"✓ Saved to: {output_file}")


def display_sample_usernames(base_name, start=1, end=150000, sample_size=20):
    """
    Display a sample of usernames from the chain

    Args:
        base_name: Base username (e.g., "rajdeep")
        start: Starting number
        end: Ending number
        sample_size: Number of samples to show
    """

    print(f"Sample usernames (first {sample_size // 2}, last {sample_size // 2}):\n")

    # First samples
    print("First usernames:")
    for i in range(start, start + sample_size // 2):
        print(f"  {i:6d}: {base_name}{i}")

    print("\n  ...")

    # Last samples
    print(f"\nLast usernames:")
    for i in range(end - sample_size // 2 + 1, end + 1):
        print(f"  {i:6d}: {base_name}{i}")

    print(f"\nTotal: {end - start + 1:,} usernames")


# Main execution
if __name__ == "__main__":
    BASE_NAME = "das"
    START = 1
    END = 150000

    print("=" * 60)
    print("USERNAME CHAIN GENERATOR")
    print("=" * 60)
    print()

    # Display sample
    display_sample_usernames(BASE_NAME, START, END, sample_size=20)

    print("\n" + "=" * 60)
    print("GENERATING TEXT FILE")
    print("=" * 60)
    print()

    # Generate text file
    generate_username_chain(BASE_NAME, START, END, 'username_chain.txt')