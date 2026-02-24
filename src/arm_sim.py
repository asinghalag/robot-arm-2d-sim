import math
import sys

L1 = 1.0
L2 = 1.0


def deg_to_rad(deg: float) -> float:
    return deg * math.pi / 180.0


def rad_to_deg(rad: float) -> float:
    return rad * 180.0 / math.pi


def fk_2link(theta1_rad: float, theta2_rad: float) -> tuple[float, float, float, float]:
    """Return (x_elbow, y_elbow, x_tip, y_tip)."""
    x1 = L1 * math.cos(theta1_rad)
    y1 = L1 * math.sin(theta1_rad)
    x2 = x1 + L2 * math.cos(theta1_rad + theta2_rad)
    y2 = y1 + L2 * math.sin(theta1_rad + theta2_rad)
    return x1, y1, x2, y2


def ik_2link(x: float, y: float) -> list[tuple[float, float]]:
    """Return a list of (theta1_rad, theta2_rad) solutions."""
    r2 = x * x + y * y
    r = math.sqrt(r2)

    if r > (L1 + L2) or r < abs(L1 - L2):
        return []

    c2 = (r2 - L1 * L1 - L2 * L2) / (2.0 * L1 * L2)
    c2 = max(-1.0, min(1.0, c2))

    theta2_a = math.acos(c2)
    theta2_b = -math.acos(c2)

    sols: list[tuple[float, float]] = []
    for theta2 in (theta2_a, theta2_b):
        k1 = L1 + L2 * math.cos(theta2)
        k2 = L2 * math.sin(theta2)
        theta1 = math.atan2(y, x) - math.atan2(k2, k1)
        sols.append((theta1, theta2))

    return sols


def pick_solution(solutions: list[tuple[float, float]], mode: str | None) -> list[tuple[float, float]]:
    """
    mode:
      None -> return all
      'up' -> return elbow-up (typically negative theta2)
      'down' -> return elbow-down (typically positive theta2)
    """
    if mode is None:
        return solutions

    mode = mode.lower()
    if mode not in ("up", "down"):
        return solutions

    # Convention used here:
    # theta2 > 0  -> "down"
    # theta2 < 0  -> "up"
    if mode == "down":
        for t1, t2 in solutions:
            if t2 >= 0:
                return [(t1, t2)]
    else:  # up
        for t1, t2 in solutions:
            if t2 <= 0:
                return [(t1, t2)]

    # fallback (shouldn't happen often)
    return [solutions[0]]

def print_help() -> None:
    print("\nCommands:")
    print("  fk <theta1_deg> <theta2_deg>         -> forward kinematics")
    print("  ik <x> <y> [up|down]                 -> inverse kinematics")
    print("  q                                    -> quit")
    print("Examples:")
    print("  fk 0 90")
    print("  ik 1 1")
    print("  ik 1 1 up")
    print("  ik 1 1 down\n")


def main() -> None:
    print("2D Robot Arm Simulator - FK + IK (interactive)")
    print("Python version:", sys.version.split()[0])
    print(f"Link lengths: L1={L1}, L2={L2}")
    print_help()

    while True:
        user = input("cmd> ").strip()
        if not user:
            continue
        if user.lower() in ("q", "quit", "exit"):
            print("Bye Bye :)")
            break
        if user.lower() in ("h", "help", "?"):
            print_help()
            continue

        parts = user.split()
        cmd = parts[0].lower()

        if cmd == "fk":
            if len(parts) != 3:
                print("Usage: fk <theta1_deg> <theta2_deg>")
                continue
            try:
                t1_deg = float(parts[1])
                t2_deg = float(parts[2])
            except ValueError:
                print("FK angles must be numbers. Example: fk 30 45")
                continue

            x1, y1, x2, y2 = fk_2link(deg_to_rad(t1_deg), deg_to_rad(t2_deg))
            print(f"Elbow: ({x1:.3f}, {y1:.3f})")
            print(f"Tip:   ({x2:.3f}, {y2:.3f})\n")

        elif cmd == "ik":
            if len(parts) not in (3, 4):
                print("Usage: ik <x> <y> [up|down]")
                continue
            try:
                x = float(parts[1])
                y = float(parts[2])
            except ValueError:
                print("IK target must be numbers. Example: ik 1 1")
                continue

            mode = parts[3].lower() if len(parts) == 4 else None

            # Small reach info
            dist = math.sqrt(x * x + y * y)
            print(f"IK target: ({x:.3f}, {y:.3f})  distance={dist:.3f}  max_reach={L1+L2:.3f}")


            sols = ik_2link(x, y)
            if not sols:
                print("Solutions found: 0 (unreachable)\n")
                continue

            chosen = pick_solution(sols, mode)
            print("Solutions found:", len(chosen), ("(filtered)" if mode else ""))

            for i, (t1, t2) in enumerate(chosen, start=1):
                x1, y1, x2, y2 = fk_2link(t1, t2)
                print(f"Solution {i}: theta1={rad_to_deg(t1):.1f}°, theta2={rad_to_deg(t2):.1f}°")
                print(f"           Elbow=({x1:.3f}, {y1:.3f})  Tip=({x2:.3f}, {y2:.3f})\n")


            

        else:
            print("Unknown command. Type 'help' for options.\n")


if __name__ == "__main__":
    main()