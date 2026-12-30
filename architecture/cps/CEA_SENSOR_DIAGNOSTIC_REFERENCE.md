# CEA Sensor Diagnostic Firmware Reference

Artifact Type: EMBEDDED DIAGNOSTIC REFERENCE

Maturity Status: FILE-VERIFIED SOURCE REFERENCE. Compilation, upload, sensor accuracy, bench operation and HIL are NOT VERIFIED.

Source ID: SRC-DIAG-001

Reviewed source baseline: 72380ee192bd11326d24bae93283dd619411563b.

Source artifact: cea_sensor_diagnostic_v0_3.ino, blob 62d05ae981add4cc7a01dd4a91a56a83d8050f46.

## 1. Purpose

This firmware is a standalone diagnostic sketch for verifying sensor presence, basic acquisition and human-readable serial telemetry on an Arduino Nano Every (ATmega4809).

It is not a greenhouse process controller, calibrated measurement instrument, production telemetry protocol, pump/dosing firmware or safety controller.

## 2. Reviewed hardware interface

| Channel | Interface | Pin / address | Observed responsibility |
|---|---|---|---|
| Air temperature / RH | DHT library | D4 | DHT22 default; DHT11 selectable in source |
| Temperature probe 1 | DS18x20 / OneWire | D5 | Independent 1-Wire bus and ROM discovery |
| Temperature probe 2 | DS18x20 / OneWire | D6 | Independent 1-Wire bus and ROM discovery |
| Air-quality sensor | CCS811 / I2C | A4 SDA, A5 SCL; 0x5A/0x5B | eCO2 estimate and TVOC |
| Operator output | UART serial | 115200 baud | Human-readable status and channel diagnostics |

## 3. Acquisition and timing behavior

The source defines:
- measurement schedule: 2500 ms;
- DS18x20 conversion delay: 800 ms;
- periodic I2C bus scan: 30000 ms;
- CCS811 stale timeout: 5000 ms;
- CCS811 drive mode: one-second;
- DS18x20 resolution: 12-bit.

DS18x20 conversion uses non-blocking request/read scheduling: the sketch requests conversion, records a millis() deadline, and reads later from the main loop. CCS811 reads are serviced independently in the loop. The code reports sensor presence, address, channel status and unavailable/stale states.

## 4. Data interpretation

- DHT validity is based on non-NaN readings in the reviewed implementation; the sketch does not establish calibration or full plausibility limits.
- DS18x20 validation checks disconnected/NaN values and the library's nominal -55 °C to 125 °C range. This is not a calibration certificate or installed-probe acceptance.
- CCS811 eCO2 is explicitly reported as an estimate, not a direct CO2 measurement. TVOC is reported separately.
- CCS811 freshness is checked against the local monotonic millis() counter; the sketch does not provide a synchronized wall-clock evidence record.
- Device discovery and readable telemetry are useful diagnostics, but do not establish measurement accuracy, sensor suitability for control, or correct physical installation.

## 5. Authority and integration boundary

The sketch has no actuator outputs and no command parser. Its output is diagnostic observation only.

Do not reuse it as a control firmware image or assume its sample timing, sensor validation or sensor map is canonical for the production controller. The D5/D6 probe arrangement and D4 DHT input are specific to this diagnostic wiring.

The diagnostic firmware is distinct from:
- [CEA / CPBS Reference Architecture](CEA_CPS_REFERENCE_ARCHITECTURE.md);
- [Measurement and Dosing Contract](MEASUREMENT_AND_DOSING_CONTRACT.md);
- [SW_Station](../../projects/sw-station/README.md);
- [Deterministic Cyber-Physical Controller](../../projects/deterministic-controller/README.md).

Any reuse requires a separate hardware inventory, board/pin compatibility review, dependency pinning, calibration/validity contract and verification.

## 6. Verification gates

1. Pin Arduino core and library versions.
2. Compile the exact source for the verified Nano Every board package.
3. Confirm wiring, pull-ups, I2C voltage levels and sensor identities.
4. Execute controlled presence/read tests for each channel.
5. Characterize DHT error behavior, DS18x20 conversion/freshness, CCS811 warm-up and environmental compensation.
6. Record raw readings, instrument reference, conditions and repeatability.
7. Keep diagnostic status separate from process-control eligibility.

No compile, upload or sensor bench execution is claimed in this reference.

## 7. Provenance

SRC-DIAG-001:
- reviewed main 72380ee192bd11326d24bae93283dd619411563b;
- cea_sensor_diagnostic_v0_3.ino, blob 62d05ae981add4cc7a01dd4a91a56a83d8050f46.

The source is private. This public page is a derived architecture/reference summary and does not copy the full firmware.
