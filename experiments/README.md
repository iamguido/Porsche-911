# Experimental brake pressure — Porsche 991.2

This is an offline decoder for a **candidate** CAN signal, not a confirmed 991.2 diagnostic parameter.

## Candidate mapping

- CAN arbitration identifier: decimal 262, hexadecimal `0x106` (not a UDS data identifier).
- Payload: unsigned 10-bit little-endian field starting at bit 16.
- Extract: `raw = (data[2] | (data[3] << 8)) & 0x3ff`.
- Convert: `pressure_kPa = 30 * raw - 3000`.
- The mathematical range is -3000 to 27690 kPa; this is **not** a verified vehicle operating range. Negative values are preserved rather than silently clamped.

Mapping supplied as a candidate for investigation; compatibility with a 991.2 has not been demonstrated.

## Run locally (Python 3)

From the repository root:

```sh
python3 experiments/brake_pressure_can106.py 0x106 "00 00 64 00 00 00 00 00"
python3 -m unittest discover -s experiments -p 'test_brake_pressure_can106.py' -v
```

All examples and unit-test vectors are synthetic, not recordings from a vehicle.

## Why this isn't in the OBDb signalset yet

The OBDb v3 [schema](https://github.com/OBDb/.schemas/blob/main/signals.json) represents active request/response commands (services 01, 21 or 22). It has no passive CAN frame definition. Encoding `0x106` as a request header or inventing a UDS DID would transmit or request something other than the candidate signal, so no change is made to `signalsets/v3/default.json`.

A separate existing UDS definition in the official [Porsche 911 repository](https://github.com/OBDb/Porsche-911/blob/main/signalsets/v3/default.json) uses header 713, response address 77D and DID 2B21. Its transport and scaling are different; this experiment must not overwrite that definition.

## Validation needed before integration

1. Confirm with the Pelican/OBDb maintainers whether their scanner stack can receive passive frames on this vehicle.
2. Obtain passive 0x106 captures using supported read-only logging, with the vehicle safely stationary, secured and not being driven. Do not send frames to 0x106.
3. Compare the candidate values at released and varying pedal pressures against an independent, trusted diagnostic reading. Check repeatability, offset, byte order, scaling and validity. Do not use this experiment for brake safety decisions.
4. Only after compatibility is established, propose a supported way to integrate the signal into Pelican/OBDb. Do not publish VINs or other private telemetry in test fixtures.

This branch does not change the active Pelican configuration or vehicle systems.
