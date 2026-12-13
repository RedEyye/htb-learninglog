# This tool was created by me, RedEyye, with the use of resources like W3Schools and Stack Overflow. No generative AI was used.
# Created for the purpose of fuzzing for HackTheBox. Please use responsibly!
from pathlib import Path

while True:
  try:
    a = int(input("Number to start with? "))
  except ValueError:
    print("Please enter an integer!")
    continue
  else:
    break
while True:
  try:
    b = int(input("Number to end with? "))
  except ValueError:
    print("Please enter an integer!")
    continue
  else:
    break


output_path = Path("numlist.txt")
with open(output_path, "w") as output_file:
  for num in range(int(a),int(b)+1):
    print(num, file=output_file)
  
print("Numlist now exists as numlist.txt, happy fuzzing!")  
