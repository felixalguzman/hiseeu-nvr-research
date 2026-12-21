# Guard Live Android and new Home Assistant entities

21 December 2026 · Guard Live 5.2612.11 (531) · YNVR-P-8-8MP · six HD985-PJ cameras · [HA integration baseline 1.5.0](https://github.com/felixalguzman/ha-hiseeu-nvr/tree/v1.5.0)

**Start with detection diagnostics.** The recorder can tell HA whether intrusion and line-crossing rules are enabled and which targets are selected. Combine that with HA's existing local/NVR detector selection to explain why a quiet camera has no events. Next expose auto-tracking and presets. All six channels returned tracking capabilities, but only two had presets to recall.

This is a compatibility study. No camera was moved, no alarm was suppressed and no configuration was changed during the study. No app login, installation or runtime traffic inspection was required. Only selected static symbols and aggregate results are published.

## Evidence and confidence

[Hiseeu's product page](https://www.hiseeu.com/products/hiseeu-4k-poe-network-video-recorder-nvr-ynvr-p-8) identifies Guard Live. [Google Play](https://play.google.com/store/apps/details?id=com.guardlive.mobile.phone) lists KeyLife International Technology Limited. We inspected the ARM64 bundle from [APKPure](https://apkpure.net/guard-live/com.guardlive.mobile.phone/download), a third-party distributor. The [Guard Live datasheet](https://www.univiewtechnology.com/wp-content/uploads/2024/07/Guard-Live_UVT1000524-03_final.pdf) warns that availability varies with device and connection type.

| Artifact | SHA-256 |
|---|---|
| XAPK, 219216177 bytes | `3bf1e002cd78432a8fcabe657b0f37c0343a8c0522935b9ae83daed9e5a8ff5a` |
| Base APK, com.guardlive.mobile.phone | `2f1be6c0c68c4744a0c98e1bc0795fbe5376376a540ee790339f8a05c764912a` |
| ARM64 split | `283571b6d113919d7c220baa8753a20b197e1e5e3c6c455a56f8b53401f15d33` |
| Signing certificate | `8290d837d82408a4ac65141103ee9943bb7369bbaef56fcebd3a9cc0242a9564` |

The bundle hash matched the distributor's published hash. Android Build Tools 36.0.0 identified version 531. The base, architecture, density and install-time APKs passed apksigner verification with the same signer. This establishes consistency within this download. No independent comparison with a Play-installed copy was made.

JADX 1.5.6 reported 109 errors across the base APK, so coverage is partial. The distinction below matters for this hybrid client.

- **Call path** means the Android code showed a request or a forwarding method with an implementation. A particular phone screen may take another path.
- **Marker** means a literal in DEX, Flutter's ARM64 libapp.so or libNetDEVSDK.so. SDKs cover many product families. Some generated plugin methods, including queryImageConfigLampCtrl in DeviceOperatorPlugin, had empty bodies in the decompiler. A name alone is weak evidence.
- **Recorder read** means the device returned a response to an authenticated read. Capabilities and populated state take precedence over generic response templates. No writes were tested here. Device observations are specific to [this firmware](field-study.md).

## What the Android client does

| Path in this build | Evidence | Consequence for HA |
|---|---|---|
| uniview.operation.util.ImageConfigUtil | Reads camera capabilities and enhancement values and has a corresponding update path. It selects channel 0 for a direct device in one branch and a channel ID for an NVR. | Read the actual channel's mode list. Do not assume direct-camera defaults apply to an NVR. |
| com.example.device_operator_plugin.DeviceOperatorPlugin | Forwards separate start and stop PTZ calls with channel, direction and speed. The mapping includes diagonal movement. | Use HA's existing ONVIF controls where available. Any native fallback needs a bounded move and guaranteed stop attempt, including on cancellation. Stop cannot be guaranteed over a failed link. |
| uniview.view.activity.RealPlayActivity and uniview.operation.manager.AsyncPlayManager | The former builds a device-specific preset URL and reads the preset list. The latter requests a patrol week plan. | List saved presets before offering recall. A route slot alone does not indicate a configured tour. |
| uniview.operation.manager.DeviceListManager | Distinguishes NVR-level V1.1 ShieldLinkage from a V1.0 direct-device channel path. | A failed per-channel request can conceal a supported recorder feature. Prefer an indicator of alarm suppression before any control. |
| uniview.view.fragment.SpeedTestAct | Uses a player speed test with a device handle and cloud result handling. A separate NetworkTomography method takes active test parameters. | This code does not establish per-PoE-port loss, CRC errors or voltage. The active test was not run. |
| libNetDEVSDK.so | Contains LongHaulEnabled, IsPoEPort and PoePortStatus. | Corroborates field names. The existing [per-port test](extended-transmission.md) is stronger evidence. No negotiated rate, voltage change or matching Android UI switch was established. |

## Recorder checks and implementation priorities

Paths below are relative to `/LAPI/V1.0/Channels/{channel}/` unless specified. They include related recorder probes beyond the Android paths. These were read on all six active inputs. Historical empty slots were excluded.

| Priority | Proposed HA surface | Live evidence and guardrails |
|---|---|---|
| 1 | Rule state, person target enabled, last native pedestrian tag, detector source mismatch | Smart/IntrusionDetection and Smart/CrossLineDetection were both enabled on three NVR-detected channels and disabled on three HA-local channels. Read Rule.Enabled separately from Areas and DetectTargetList. A local detector can work with both native rules off. Compare [typed tags and a walk test](analytics.md) before flagging a fault. |
| 1 | Recorder alarm suppression and schedule | Absolute `/LAPI/V1.1/System/ShieldLinkage` returned Enabled=0, mode, one-time and weekly structures. Channel-level System/ShieldLinkage returned status 112. V1.0 global data lacked the explicit Enabled field. The V1.1 ChannelNum value of 256 is unsuitable as a camera count. Do not assume this suppresses recording. |
| 1 | Auto-tracking state, tracking time limits and schedule | Smart/Capabilities → ObjTrack advertised tracking and week plans on six inputs, with a 1–300 second range. Smart/ObjTrack → Rule.Rule.Enabled was 0 on all six. Smart/ObjTrack/WeekPlan returned days. Validate whether physical movement follows an enable request before offering a switch. |
| 1 | Preset count and optional preset selector | PTZ/Capabilities advertised PTZ and presets on all six. PTZ/Presets returned one preset on each of two inputs and zero on four. PTZ/Patrols listed four empty routes per input and PTZ/RecordedPatrols reported zero. PTZ/Patrols/WeekPlan returned 65535 despite a capability flag. Expose recall only for discovered IDs after a supervised test. |
| 2 | Camera image diagnostics, then constrained controls | Image/Capabilities and Image/Enhance exposed brightness, contrast, saturation, sharpness and rotation. All six reported modes 0, 3, 4 and current 0. No physical orientation is implied by zero. PTZ/Orientation and PTZ/LensAngle returned 65535. Compare both streams and the timestamp before naming mirror modes. |
| 2 | Night lamp configuration | Image/PrivateCapabilities → LampCtrl advertised smart lamps. Image/LampCtrl returned Type 6, Enabled 1 and Mode 4294967295 on every input. Treat this mode as unknown. Enabled alone does not prove illumination. System/LightCtrl returned 65535. Avoid an on/off entity until actual lamp behavior is verified. |
| 2 | Stream inventory and camera identity check | Media/Video/Streams/DetailInfos returned two streams per input. Pair this with recorder channel details and a private per-installation device fingerprint to detect port swaps. Compare to HA's existing encoder sensors and flag stale mappings rather than creating duplicate sensors. |
| Defer | Siren, light alarm, audio triggers, guard return and privacy controls | System/Capabilities advertised light and audio alarms. These are outputs. AudioDetection support and HumanShapeDetection.SupportCfg were 0 even though rule reads succeeded. PTZ guard support was 0 despite a readable object. System/PrivacyProtection returned 65535. Do not infer usable controls from these responses. |

## Reproduce and validate

1. Obtain the same build independently. Confirm hashes and verify each split with Android Build Tools. Run `python3 tools/guard_live_inventory.py /path/to/guard-live.xapk` from the repo root. The tool only checks fixed substrings, reports APK hashes and does not contact a recorder.
2. Recheck the call paths above with a local decompiler. Keep app files, decompiled code, network captures and device responses private. A missing literal on another build is inconclusive.
3. For an authorized recorder, begin with capability and state reads. Record firmware, direct versus recorder connection and the actual physical view. Distinguish empty data from a rejected request. Test changes separately and save original settings.
4. For a future supervised PTZ test, establish an idle baseline first. Compare one short movement to an equal idle interval with stream stalls, port watts and recording index aligned. Stop after any disconnect. The earlier iOS incident cannot be explained from the Android app alone.
