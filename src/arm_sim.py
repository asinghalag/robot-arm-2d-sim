import math
import sys


L1 = 1 # Length of link 1 (meters)
L2 = 1 # Length o flink 2 

def deg_to_rad(deg: float) -> float:
      """Convert degrees to radians."""
      return deg*math.pi/180.0

def fk_2link(theta1_rad: float, theta2_rad: float) -> tuple[float, float, float, float]:
      x1 = L1 * math.cos(theta1_rad)
      y1 = L1 * math.sin(theta1_rad)
      
      x2 = x1 +L2*math.cos(theta1_rad + theta2_rad)
      y2 = y1 +L2*math.sin(theta1_rad + theta2_rad)

      return x1, y1, x2, y2


def main() -> None:

    print("2D Robtot Amr Simulator - Fk Calculator")
    print("Python Verion:", sys.version.split()[0])
    print (f"Link lengths: L1 = {L1}, L2 = {L2}")
    print("\nEnter angles as theta1 theta2 (in degrees)")
    print("Examples: 0 0 | 90 0 | 0 90 | 45 45 | -45 45")
    print("Type 'q' to quit.\n")

    while True:
          user = input("angles>").strip()
          if user.lower() in ("q", "quit", "exit"):
                print("Bye Bye :)")
                break
          parts = user.split()
          if len(parts) != 2:
                print("Invalid input. Please enter two angles separated by space.")
                continue
          
          try: 
                theta1_deg = float(parts[0])
                theta2_deg = float(parts[1])
          except ValueError:
                print("Invalid input. Please enter valid numbers for angles.")
                continue
          
          t1 = deg_to_rad(theta1_deg)
          t2 = deg_to_rad(theta2_deg)
          x1, y1, x2, y2 = fk_2link(t1, t2)
          
          print(f"Elbow: ({x1:0.3f}, {y1:0.3f})")
          print(f"Tip: ({x2:.3f}, {y2:0.3f})\n")


if __name__ == "__main__":
        main()