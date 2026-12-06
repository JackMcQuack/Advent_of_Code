def part1(data):
  return data

def part2(data):
  pass

def main():
  with open ("2026/inputs/day01.txt") as file:
    data = file.read().strip().splitlines()
    print("Part 1: ",part1(data))
    print("Part 2: ",part2(data))

if __name__ == "__main__":
  main()
