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

def move_dial(cur_point: int, rotation: str) -> tuple[int, int]:
  # validate input
  if not rotation:
    raise ValueError("Rotation string cannot be empty")
    
  direction = rotation[0]
  if direction not in ('R', 'L'):
    raise ValueError(f"Invalid direction '{direction}' in rotation: '{rotation}'")
  
  try:
    distance = int(rotation[1:])
  except ValueError:
    raise ValueError(f"Invalid distance in rotation: '{rotation}'")
  
  # calculate new point and number of times rotating clicks 0
  zero_clicks = 0
  
  if direction == 'R':
    zero_clicks, new_point = divmod((cur_point + distance), DIAL_SIZE)
  else:  # direction == 'L'
    zero_clicks, new_point = divmod((cur_point - distance), DIAL_SIZE)
    # zero_clicks = abs(zero_clicks)
  
  if new_point == TARGET_POINT:
    zero_clicks += 1
  
  print(f"Moved the dial from {cur_point} to {new_point} when given '{rotation}' and clicked zero {zero_clicks} times") # DEBUG
  return new_point, zero_clicks
     

def crack_safe(document_path: str = './document.txt') -> int:
  cur_point: int = STARTING_POINT
  password: int = 0
  document: List[str] = read_document(document_path)

  for rotation in document:
    cur_point, zero_clicks = move_dial(cur_point, rotation)

    if cur_point == TARGET_POINT:
      password += 1
    # password += zero_clicks
    # print(f"Current password value: {password}") # DEBUG

  return password

if __name__ == "__main__":
  result = crack_safe()
  print(f"Final password: {result}")