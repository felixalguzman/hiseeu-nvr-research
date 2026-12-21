# Extended Transmission on the Hiseeu YNVR-P-8-8MP

Field observation, 21 December 2026. One recorder running NVR-B3610.33.49.C39618T.251017 and six HD985-PJ cameras. Camera letters below are local to this test.

## What the switch does

Extended Transmission selects a long-distance Ethernet mode for one PoE port. The web client exposes the switch in the camera's channel settings, gated by its Transmission capability. It reads and writes `LongHaulEnabled` in `Channels/{n}/System/BasicInfo`. On the tested firmware 0 means off and 1 means on. A readback across all eight ports showed only the selected flag changed. Save the original configuration privately, expect a temporary disconnect and confirm the physical view before and after any change.

[Uniview's related NVR guide](https://global.uniview.com/res/202311/23/20231123_1892457_How%20to%20Connect%20a%20Uniview%20POE%20Camera%20with%20Long%20Distance%20Transmission_974056_168459_0.pdf) describes a per-channel extended mode. [One Uniview extender](https://global.uniview.com/Products/Transmission/Switches/Fiber_Optic_Transceivers/NTA-PET-4T-W-IN/) specifies 10 Mbps in extension mode. The Hiseeu web interface did not report negotiated speed, duplex or camera-end voltage. We could not confirm the same rate or distance limit on this recorder. The test gives no evidence of increased voltage. A reduced link rate could constrain aggregate main, preview and audio traffic.

## Same camera, different ports

The original taped joint had already been replaced by the comparison. For each view we filtered the recorder's internal interface to that camera, requested 96 bytes per packet, then analyzed 65 seconds from the start of RTSP traffic. We counted TCP sequence gaps until the cumulative acknowledgement advanced, across the observed streams. A gap can occur with reordering. These are counts from sequential windows, not packet loss percentages. The longest pause is measured within a stream. Reconnect delays between sockets are separate.

| View and test | Sequence gaps | Recovery over 200 ms | Longest pause | TCP reset |
|---|---:|---:|---:|---|
| A, original port | 6 | 0 | 87 ms | No |
| A, alternate port | 13 | 0 | 116 ms | No |
| B | 77 | 0 | 108 ms | No |
| C | 12 | 0 | 125 ms | No |
| D | 5 | 0 | 130 ms | No |
| E | 5 | 0 | 78 ms | No |
| F, original port | 386 | 53 | 6492 ms | Yes |
| F, former port of A, standard mode | No RTSP stream | — | — | — |
| F, former port of A, extended | 0 | 0 | 276 ms | No |

On the second port in standard mode, control requests repeated while no video arrived. After enabling extended mode the recorder indexed video in about 23 seconds. The initial clean capture did **not** imply a durable repair. After roughly three minutes the index showed a 16-second interruption, 16 seconds of footage and another interruption near a reported iOS pan/tilt attempt. The camera later returned. Remote movement was not repeated under controlled conditions. There is no proof that the motor caused the loss.

A separate three-minute trial at one power query per second showed 1.611 W during gaps versus 1.633 W between gaps. The healthy control showed more drops of at least 0.4 W. Recorder-side power samples cannot exclude subsecond voltage dips. Check camera-end power under load and cable quality, and compare idle, night illumination and pan/tilt separately. Verify actual playback across index gaps. Keep captures private even with short packet lengths.

## After moving a cable

Port-specific names, detection rules, ONVIF profiles, history and HomeKit assignments may diverge. Confirm the physical camera, keep archived footage under its historical slot and verify new events by walking into view. In this installation two native rules initially returned 51464. They read back enabled after clearing rules from the vacant port and retrying. This observation does not establish a firmware capacity limit. A view also became upright with the expected left/right orientation after a move. No causal relationship with the port was established.

The [HA integration](https://github.com/felixalguzman/ha-hiseeu-nvr) runs read-only diagnostics separately from the port setting. Its regular checks do not collect network packets.

## What the mobile app could confirm

[Hiseeu lists Guard Live for this recorder family](https://www.hiseeu.com/products/hiseeu-4k-poe-network-video-recorder-nvr-ynvr-p-8). The [Google Play listing](https://play.google.com/store/apps/details?id=com.guardlive.mobile.phone) identifies the Android package as `com.guardlive.mobile.phone`. A subsequent [Android build study](guard-live-android.md) found the long-haul field in the native SDK. A comparison of documented controls and app settings with recorder readback could identify differences in PTZ and extended-mode options. Android behavior cannot establish which commands an iOS build sent. A setting name alone cannot establish negotiated Ethernet speed. That requires physical-layer telemetry or a suitable link tester.
