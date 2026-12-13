def get_number(promt):
  while True:
    try: 
      value = float(input(prompt))
      if value < 0:
        print("Please enter a positive number.")
      else:
        return value
    except ValueError:
      print("That's not a number, try again.")

def main():
  print("=== Restaurant Tip Calculator ===")
  bill = get_number("Bill amount: $")
  tip_percent = get_number("Tip percentage (e.g. 18): ")
  people = int(get_number("Number of people splitting: ")) or 1

  tip = bill * tip_percent / 100
  total = bill + tip
  per_person = total / people

  print(f"\nTip:       ${tip:.2f}")
  print(f"Total:      ${total:.2f}")
  print(f"Per person: ${per_person:.2f}")

if __name__ == "__main__":
  main()
