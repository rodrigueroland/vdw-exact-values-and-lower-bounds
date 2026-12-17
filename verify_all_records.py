#!/usr/bin/env python3
"""Zero-dependency independent verifier for all 15 Van der Waerden witnesses (v2.0.0)."""
import pathlib
import sys

CERTS = pathlib.Path(__file__).resolve().parent / "certificates"


def has_ap(mask: int, k: int, n: int) -> bool:
    max_d = (n - 1) // (k - 1)
    for d in range(1, max_d + 1):
        m = mask
        for step in range(1, k):
            m &= mask >> (step * d)
            if not m:
                break
        if m:
            return True
    return False


def verify_coloring(name: str, s: str, expected_len: int, color_limits: dict, max_jokers: int = 0):
    assert len(s) == expected_len, f"{name}: len {len(s)} != {expected_len}"
    jokers = s.count("0") if max_jokers > 0 else 0
    if max_jokers > 0:
        assert jokers <= max_jokers, f"{name}: jokers {jokers} > {max_jokers}"
    allowed = set(color_limits.keys()) | ({"0"} if max_jokers > 0 else set())
    assert set(s).issubset(allowed), f"{name}: unexpected symbols {set(s) - allowed}"
    masks = {c: 0 for c in color_limits}
    for i, ch in enumerate(s):
        if ch in masks:
            masks[ch] |= 1 << i
    for c, k in color_limits.items():
        assert not has_ap(masks[c], k, expected_len), f"{name}: monochromatic {k}-AP in color {c}!"
    print(f"[PASS] {name:<35} | len={expected_len:>5} | 0 forbidden APs")


def main() -> int:
    # 1. Six exact off-diagonal maximal witnesses (OEIS A217008 a(7)..a(11) + w(6; 2^3, 3, 3, 4))
    a217008_specs = [
        (7, 55, "A217008_a7_w10_2x7_333_N55.txt"),
        (8, 57, "A217008_a8_w11_2x8_333_N57.txt"),
        (9, 59, "A217008_a9_w12_2x9_333_N59.txt"),
        (10, 61, "A217008_a10_w13_2x10_333_N61.txt"),
        (11, 63, "A217008_a11_w14_2x11_333_N63.txt"),
    ]
    for j, n, fname in a217008_specs:
        verify_coloring(
            f"A217008 a({j}): w({j+3};2^{j},3,3,3)-1",
            (CERTS / fname).read_text(encoding="ascii").strip(),
            n, {"1": 3, "2": 3, "3": 3}, max_jokers=j,
        )

    verify_coloring(
        "w(6; 2,2,2,3,3,4)-1",
        (CERTS / "w6_222334_N66.txt").read_text(encoding="ascii").strip(),
        66, {"1": 3, "2": 3, "3": 4}, max_jokers=3,
    )

    # 2. Two diagonal k=4 records
    verify_coloring(
        "W(7, 4) >= 10890",
        (CERTS / "W_7_4_ge_10890.txt").read_text(encoding="ascii").strip(),
        10889, {str(c): 4 for c in range(7)},
    )
    verify_coloring(
        "W(9, 4) >= 32239",
        (CERTS / "W_9_4_ge_32239.txt").read_text(encoding="ascii").strip(),
        32238, {str(c): 4 for c in range(9)},
    )

    # 3. Seven consecutive w(2; 3, t) records (31 <= t <= 37)
    w23t = [
        (31, 954), (32, 1014), (33, 1088), (34, 1150),
        (35, 1212), (36, 1267), (37, 1341),
    ]
    for t, n in w23t:
        fname = f"w2_3_{t}_gt_{n}.txt"
        verify_coloring(
            f"w(2; 3, {t}) > {n}",
            (CERTS / fname).read_text(encoding="ascii").strip(),
            n, {"0": 3, "1": t},
        )

    print("\nALL 15/15 VAN DER WAERDEN WITNESSES VERIFIED PASS!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
