"""Run and display the v0.1 A5 SU(3) embedding verification."""

import sys

from galois_su3_lab.finite_groups.embedding import (
    a5_generators,
    verify_su3_embedding,
)


def main() -> int:
    result = verify_su3_embedding(a5_generators(), order=60)
    print("A5 SU(3) embedding verification")
    print(f"{'Check':<12}{'Result':>8}")
    print(f"{'Unitary':<12}{'PASS' if result['unitary'] else 'FAIL':>8}")
    print(f"{'Determinant':<12}{'PASS' if result['det_one'] else 'FAIL':>8}")
    print(f"{'Group order':<12}{result['order']:>8}")
    print(f"{'Closure':<12}{'PASS' if result['closed'] else 'FAIL':>8}")
    print(f"{'Overall':<12}{'PASS' if result['passed'] else 'FAIL':>8}")
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
