# Porsche 991.2 PDK — 71E/788 read-only experiment

Status: hypotheses only; not validated on the target vehicle. Do not submit to upstream until raw captures and decoding are validated. The base signalset and its 590 commands are unchanged.

## Evidence and scope

- [PdkTool source](https://github.com/brstic/pdk-3000-tool/blob/main/src/pdktool.cpp) and [README](https://github.com/brstic/pdk-3000-tool): Porsche 991, 981, 718 and 918 PDK request CAN ID 0x71E; response CAN ID 0x788. It describes KWP over CAN; PCM/TCU generation and live data mappings vary. Panamera 970 uses 0x70F/0x779, which must not be used as a PDK alternative on the 991.
- [991.1 Turbo S identification report](https://github.com/brstic/pdk-3000-tool/issues/1): supports 71E/788 on a Continental TC240 controller, not yet proof for the 991.2.
- [COBB PDK monitor list](https://cobbtuning.atlassian.net/wiki/spaces/PRS/pages/97994601): target monitoring categories, not diagnostic IDs or scaling.
- [OBDb v3 schema](https://github.com/OBDb/.schemas/blob/main/signals.json): supports service 01, 21, 22. PdkTool uses KWP service 1A9B for ECU identification, which is not supported by the schema. Accordingly no identification request, diagnostic session control, security access, routine execution, coding, or reset is part of this signalset. A separate compatible diagnostic tool can check identification in a stationary car before any further probing. No automatic initialization scripts are present.
- The DID candidates are borrowed from existing 7E1 definitions in the fork, except 1328 from 7E0, and their meanings on 71E are unconfirmed. PdkTool live addresses for Panamera are not assumed to be valid on the 991.2.

## Added probes

All requests use service 22, hdr 71E, rax 788; only 2016–2017, debug, raw unsigned scalar. Width is a capture hint inherited from the candidate definition, not an asserted encoding. Full raw ISO-TP replies in the scan log are the evidence. No physical values/units are assigned. The 1328 probe is a reference comparison only; the working engine-side oil temperature is left unchanged.

| DID | Candidate meaning (not validated) | Raw width (bits) | Period (s) |
| --- | --- | ---: | ---: |
| 1328 | oil temperature reference | 8 | 120 |
| 38BF | second fluid temperature | 16 | 60 |
| 2104 | fluid temperature | 8 | 60 |
| 102B | clutch 1 temperature | 8 | 60 |
| 102C | clutch 2 temperature | 8 | 60 |
| 120F | calculated clutch temperature | 16 | 90 |
| 18E3 | calculated clutch temperature alternative | 16 | 90 |
| 13CC | clutch 1 absolute pressure | 8 | 60 |
| 13CD | clutch 2 absolute pressure | 8 | 60 |
| 214C | clutch 1 pressure | 8 | 60 |
| 214D | clutch 2 pressure | 8 | 60 |
| 1105 | clutch A hydraulic pressure | 8 | 60 |
| 102D | hydraulic supply pressure | 16 | 60 |
| 38C0 | clutch launch counter | 16 | 600 |
| 38F1 | gearbox launch counter | 16 | 600 |
| 1091 | input shaft 1 speed | 16 | 60 |
| 1093 | input shaft 2 speed | 16 | 60 |
| 70E0 | input shaft 1 speed alternative | 16 | 90 |
| 70E1 | input shaft 2 speed alternative | 16 | 90 |
| 1009 | output shaft speed | 16 | 90 |
| 70D1 | shift target and selected gear | 16 | 60 |
| 210F | shift gear | 8 | 60 |
| 1024 | pressure control valve 1 current | 16 | 90 |
| 1026 | pressure control valve 2 current | 16 | 90 |
| 117C | selector synchronous position G4 | 16 | 120 |
| 117D | selector synchronous position G5 | 16 | 120 |
| 10C9 | clutch 1 adaptation counter | 16 | 600 |
| 132A | pressure sensor 1 temperature | 16 | 120 |
| 132B | pressure sensor 2 temperature | 16 | 120 |

## Validation

1. Keep car stationary in P, parking brake engaged, with adequate battery voltage. First check whether the scanner can reach 71E and whether positive or negative diagnostic replies arrive. If none, investigate protocol and adapter support; do not assume gateway blocking or bypass it.
2. Compare the full raw responses, length and source headers. A successful response alone is not evidence that the suggested meaning or scale is correct.
3. Only after a stable stationary read-only session, collect a normal driving log without interacting with the scanner while driving. Compare against known 7E0 PDK temperature, engine RPM, speed, and current gear. Do not provoke launch control or high-load tests.
4. Retain only genuinely new verified nonstandard signals, excluding existing Pelican/OBDb duplicates. Cross-check pressure, temperature and counter values with independent diagnostic readings where possible.

OBDb data is CC BY-SA 4.0; the existing notice is preserved in the signalset.
