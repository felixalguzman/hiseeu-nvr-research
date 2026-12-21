# Hiseeu Y-series NVR research

Field notes, reproducible checks and an installer guide for **YNVR-P-8-8MP** and **HD985-PJ** PoE cameras. December 2026 edition. Independent community research based on one six-camera system. Firmware versions and the investigation method are in the [field study](docs/field-study.md).

**Start with the pictures.** After a port change, a working camera inherited another camera's name and detection settings. Reviewing playback on every active channel located the missing view. Track camera identity separately from the jack and channel number.

## What we measured

| Observation | Next test |
|---|---|
| Four channels showed 24 hours of indexed coverage. An intermittent camera showed 71.1% across 1,148 spans while reporting online. | Compare archive intervals with actual playback and exported timestamps. One apparent gap contained video. |
| A camera advertised a 5MP mode and overlaid “5MP” while recordings decoded at 2304 × 1296. | Inspect an original export and request an encoder compatibility matrix from the vendor. |
| The preview sometimes worked through main-stream failures. Reducing the bitrate did not produce a stable repair. | Test a short known-good cable on the same port, then another port. Test PoE under load. |
| A field detector stayed on for hours. The recorder's pedestrian tags matched three verified crossings and skipped a suspected lamp false alarm. | Measure typed events against a controlled walk test. Check what the detector sees after a port change. |
| The HD985-PJ accepted a 180° request but the recording was still upside down. A separate Home Assistant mirror correction stayed on the old channel. | [Compare recorded frames with both HA stream preferences](docs/viewing.md#hd985-pj-orientation-tests). [ONVIF reset support remains unverified](docs/viewing.md#can-onvif-reset-just-the-camera). |

## Guides

- [Guard Live Android analysis, recorder checks and proposed HA entities](docs/guard-live-android.md)

- [Extended Transmission, six-camera packet comparison and follow-up dropout](docs/extended-transmission.md)

- [Field study, evidence quality and failure hypotheses](docs/field-study.md)
- [Per-port PoE watts, recorder budget and voltage measurement limits](docs/cabling.md#reading-poe-power-on-the-recorder)
- [Long cables, splices, PoE measurements and fault isolation](docs/cabling.md)
- [Guía y hoja de pruebas para el instalador en español](docs/instalador.md)
- [5MP, video quality, frame rate, retention, clock and disk health](docs/configuration.md)
- [HD985-PJ orientation mismatch, forum reports and Guard Live button mapping](docs/hd985-forum-leads.md)
- [HD985-PJ direct camera queries, rotation evidence and display fallback](docs/hd985-orientation.md)
- [Centre flip equivalent and Guard Live numbering](docs/hd985-forum-leads.md#centre-flip-equivalent-and-the-two-numbering-systems)
- [Paired native camera comparison over PoE](docs/hd985-forum-leads.md#paired-native-comparison-over-poe)
- [Mirror and rotation, mobile apps, remote access, streaming and Apple Home](docs/viewing.md)
- [People, vehicles, false positives, zones, HA alerts and improvements](docs/analytics.md)
- [Firmware checks, advisories and network hardening](docs/security.md)
- [Community software and compatibility](docs/projects.md)
- [Questions for Hiseeu support](docs/vendor-questions.md)

The installable [Home Assistant integration](https://github.com/felixalguzman/ha-hiseeu-nvr) has its own releases. This repository contains the investigation and diagnostic tools. The findings describe one firmware family. Confirm the exact model and hardware revision before applying them elsewhere.

## Measure your own index

Use Python 3.10+ and a CSV with integer start and end times in seconds. Each file represents one channel. Times may be Unix timestamps or seconds from a shared arbitrary origin. Use the same units for the window and the intervals. The bundled CSV is synthetic.

```sh
python3 tools/coverage_report.py examples/intervals.csv 0 300
python3 -m unittest discover -s tools
```

The sample should yield 210 covered seconds, 90 uncovered seconds and 70% coverage. The script clips to the requested window, unions intervals, and counts leading and trailing gaps. It accepts unsorted and overlapping input. The default one-second tolerance joins adjacent file boundaries like the field study. Use `--tolerance 0` for strict half-open intervals. The script works offline. It measures the listed intervals and cannot prove whether the video decodes.

## Share a result

Open an issue with model, firmware, cabling category and length, measurement method, relative durations and a repeatable symptom. Include a control camera or control cable if available. Say whether the source was native playback, a vendor export, HA playback or a live stream. Redact private images, addresses, serials, exact locations, access tokens, timestamps tied to a household, device QR codes and configuration backups. Report suspected new security defects privately to the vendor first. Please link primary sources when contributing firmware or compatibility findings.
