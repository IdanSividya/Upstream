import argparse
from stage1_GeneratePoints import generate_points
from stage2_GenerateRoute import generate_route
import sys

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--city", required=True)
    parser.add_argument("--x",    type=int, required=True)
    parser.add_argument("--y",    type=float, required=True)
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args()
    if args.x <= 0:
        print("Error: --x ) must be a positive integer (> 0)")
        sys.exit(1)

    # validate that the radius is positive
    if args.y <= 0:
        print("Error: --y must be a positive number (> 0)")
        sys.exit(1)
    # stage 1
    generate_points(args.city, args.x, args.y, args.seed)
    # stage 2
    generate_route()
