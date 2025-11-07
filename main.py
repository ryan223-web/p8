"""Simple program: store five birthday dates in separate variables and print them."""

# Five birthday variables (stored as ISO-format strings YYYY-MM-DD)
birthday1 = "1990-01-15"  # Example: Person A
birthday2 = "1992-06-30"  # Example: Person B
birthday3 = "1988-12-05"  # Example: Person C
birthday4 = "2000-03-21"  # Example: Person D
birthday5 = "1995-10-09"  # Example: Person E


def main():
	"""Print the five stored birthdays with labels."""
	print("Stored birthdays:")
	print(f"Birthday 1: {birthday1}")
	print(f"Birthday 2: {birthday2}")
	print(f"Birthday 3: {birthday3}")
	print(f"Birthday 4: {birthday4}")
	print(f"Birthday 5: {birthday5}")


if __name__ == "__main__":
	main()
