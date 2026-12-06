def part1(data):
  data = map(int, data)
  id_dict = {}
  for id in data:
    if id in id_dict:
      id_dict[id] += 1
    else:
      id_dict[id] = 1
  sorted_ids = sorted(id_dict, key=id_dict.get, reverse=True)
  result = sorted_ids[0] * sorted_ids[1] * sorted_ids[2]
  return result

def part2(data):
  data = map(int, data)
  id_dict = {}
  for id in data:
    if id in id_dict:
      id_dict[id] += 1
    else:
      id_dict[id] = 1
  sorted_ids = sorted(id_dict, key=id_dict.get)
  result = sorted_ids[0] * sorted_ids[1] * sorted_ids[2]
  return result

def main():
  with open ("2026/inputs/day01.txt") as file:
    data = file.read().strip().splitlines()
    print("Part 1: ",part1(data))
    print("Part 2: ",part2(data))

if __name__ == "__main__":
  main()
