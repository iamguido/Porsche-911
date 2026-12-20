#!/usr/bin/env python3
"""Offline, experimental brake-pressure decoder for CAN arbitration ID 0x106.

Candidate mapping: unsigned Intel/little-endian bits 16..25, 30 kPa/count,
-3000 kPa offset. Not validated on a Porsche 991.2. No CAN traffic is sent.
"""

import argparse


def decode_brake_pressure_kpa(can_id: int, payload: bytes) -> int:
    """Decode an already captured classical CAN frame; preserve negative values."""
    if can_id != 0x106:
        raise ValueError("Expected CAN arbitration ID 0x106 (262 decimal)")
    if not 4 <= len(payload) <= 8:
        raise ValueError("Expected 4 to 8 CAN data bytes, without header or DLC")
    raw = int.from_bytes(payload[2:4], "little") & 0x3FF
    return raw * 30 - 3000


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("can_id", type=lambda value: int(value, 0),
                        help="CAN ID: 0x106 or 262")
    parser.add_argument("payload", help="Hex CAN data bytes, optionally space-separated")
    args = parser.parse_args()
    try:
        pressure = decode_brake_pressure_kpa(args.can_id, bytes.fromhex(args.payload))
    except ValueError as exc:
        parser.error(str(exc))
    print(f"{pressure} kPa ({pressure / 100:g} bar) [experimental]")


if __name__ == "__main__":
    main()
