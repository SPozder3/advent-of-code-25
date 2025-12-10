from typing import List
from pathlib import Path

# -------------------------- Constants -------------------------
DIAL_SIZE = 100
DIAL_MIN = 0
DIAL_MAX = 99
STARTING_POINT = 50
TARGET_POINT = 0

def read_document(document_path: str) -> List[str]:
  document: List[str] = []

  # build the document list
  try:
    with Path(document_path).open('r') as file:
      document = [line.strip() for line in file if line.strip()]
  except FileNotFoundError:
    print(f"Error: The file '{document_path}' was not found.")
    raise
  
  # print(f"Number of rotations: {len(document)}") # DEBUG
  return document

def move_dial(cur_point: int, rotation: str) -> int:
  if not rotation:
    raise ValueError("Rotation string cannot be empty")
    
  direction = rotation[0]
  if direction not in ('R', 'L'):
    raise ValueError(f"Invalid direction '{direction}' in rotation: '{rotation}'")
  
  try:
    distance = int(rotation[1:])
  except ValueError:
    raise ValueError(f"Invalid distance in rotation: '{rotation}'")

  shortcut_distance = distance % DIAL_SIZE
  if direction == 'R':
    new_point = (cur_point + shortcut_distance) % DIAL_SIZE
  else:  # direction == 'L'
    new_point = (cur_point - shortcut_distance) % DIAL_SIZE
  
  # print(f"Moved the dial from {cur_point} to {new_point} when given '{rotation}'") # DEBUG
  return new_point
     

def crack_safe(document_path: str = './document.txt') -> int:
  cur_point: int = STARTING_POINT
  password: int = 0
  document: List[str] = read_document(document_path)

  for rotation in document:
    cur_point = move_dial(cur_point, rotation)

    if cur_point == TARGET_POINT:
      password += 1
      # print(f"Current password value: {password}") # DEBUG

  return password

if __name__ == "__main__":
  result = crack_safe()
  print(f"Final password: {result}")