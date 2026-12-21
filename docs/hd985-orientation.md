# HD985-PJ image orientation

Research update, 21 December 2026. The goal is an upright, correctly handed scene in the original video, with readable camera overlays. An upright timestamp alone cannot establish scene orientation. Compare an asymmetric physical landmark or readable sign in the raw stream and a fresh recording.

## What the evidence supports

- **Field observation.** On the [tested system](field-study.md) an upside-down view became upright after a vertical reflection but still had reversed left and right. The recorder advertised modes 0, 3 and 4. [Earlier experiments on another input](viewing.md#hd985-pj-orientation-tests) showed that a successful ONVIF response could still leave a visually incorrect result. Do not infer that every camera implements those commands identically.
- **Vendor guidance.** Hiseeu’s [upside-down image article](https://www.hiseeu.com/a/help/article/66436) suggests the channel’s clockwise 90° setting and then a physical reset for **HD985-P**. The [Y-series download page](https://www.hiseeu.com/pages/hd-ip-camera-manual) also names HD985-P. Neither source establishes compatibility with **HD985-PJ**. A true quarter-turn would leave an upside-down image sideways. Resetting could lose connectivity and recording coverage.
- **Firmware and forum evidence.** Searches for HD985-PJ, HD985-P and Hiseeu PoE rotation across the vendor site, IP Cam Talk, Reddit and the Home Assistant community turned up no verified PJ-specific firmware package or reproducible fix for this symptom. Hiseeu’s [NVR/DVR update article](https://www.hiseeu.com/en-eu/a/help/article/53928) concerns recorder firmware and asks for system version information. Obtain written confirmation of camera model, hardware revision, current firmware and rollback compatibility from the support contact in the orientation article before considering an update.

## A separate ONVIF control worth checking

[ONVIF Media2 26.06 §5.2.2](https://www.onvif.org/specs/srv/media/ONVIF-Media2-Service-Spec.pdf#page=14) defines horizontal mirroring **after** rotation. The [ONVIF schema](https://www.onvif.org/ver10/schema/onvif.xsd) defines two distinct uses of the optional XML attribute. Inspect raw responses from the camera’s own advertised media services because older client bindings may omit attributes.

1. Read the active profile and identify its video source configuration. In video source configuration **options**, inspect `Extension/Rotate/@Mirror` for support, `@Reboot` for restart requirements and `DegreeList` for supported angles. An absent support attribute leaves support unconfirmed.
2. In the **current configuration**, `Extension/Rotate/@Mirror` records the active reflection. Check the mode and degree alongside it. A degree list alone says nothing about independent reflection. The recorder’s own media service may expose different capabilities.
3. If the device supports a separate horizontal correction, preserve the current vertical correction and verify whether a change stacks or replaces it. The equivalent geometric correction from an upside-down original is a single 180° rotation. Two commands writing the same setting can overwrite each other. Save the original settings before any approved test.
4. Check both raw streams, a new archive clip, PTZ controls, motion zones, privacy masks and client views. ONVIF specifies coordinate systems relative to the transformed image and describes automatic pan reversal in some modes. A client-side flip also reverses baked-in text and leaves the recorder’s original pixels unchanged.

No independent mirror feature, firmware upgrade or factory-reset remedy can be inferred from the specification alone.

## Direct test on a second HD985-PJ

The following results come from a second unit on firmware V3.1.1.201, build 2024-08-12, attached to the [field-study recorder](field-study.md). An earlier supervised PTZ adjustment on this camera established the mode behavior. This follow-up queried the camera without sending any configuration command to it. The recorder's Virtual Host was temporarily enabled for local access and confirmed disabled after testing. The camera's web root timed out, so controls exclusive to its browser interface remain unknown.

| Check | Observation |
| --- | --- |
| NVR image enhancement | Mode 0 was upside down. Mode 3 swapped left and right but remained upside down. Mode 4 made the scene upright and left it mirrored. The capabilities list contained only 0, 3 and 4. |
| Directly decoded NVR streams | Main 2304 × 1296 and preview 640 × 360, both HEVC. Both showed the same scene orientation, with readable baked-in overlays. Both HA orientations were normal. |
| Camera GetServices and GetProfiles | Both Media and Media2 were advertised. Both profiles referenced the same source configuration on each service. A source change could affect both streams, recordings and detection. |
| Media 1 GetVideoSourceConfigurationOptions | Rotate modes OFF and ON, degrees 90 and 180. No Mirror or Reboot attribute. |
| Media 2 GetVideoSourceConfigurationOptions | Bounds and source tokens only. No Rotate extension. |
| Both GetVideoSourceConfigurations responses | Neither reported a current Rotate element, even while the recorder reported mode 4. An ONVIF-only backup cannot establish the current vendor setting. |
| Imaging GetOptions and GetImagingSettings | Neither advertised mirror, flip or rotation. |

This isolates the reversal upstream of both viewing clients. The evidence does not distinguish a sensor setting from the recorder's processing. The operator confirmed the left/right reversal. Check a physical reference before declaring any future change successful. The first unit's ONVIF 180° result is a warning, not a test of this second unit.

## Follow-up test protocol and outcome

The [subsequent supervised test and archive review](orientation-sources.md#two-observed-transitions-on-the-same-installation) found that the 180° request did not correct the scene. The following protocol is retained for context. The test coincided with a recording gap.

1. Capture the NVR enhancement values and source configuration privately. Confirm continuous recording, an available restoration path, and a known landmark. Leave the PTZ position unchanged.
2. On this unit alone try Media 1 Rotate ON at 180° once, keeping the rest of the source configuration unchanged. Recheck both vendor mode and ONVIF settings along with both raw streams. The degree list does not guarantee persistence or even a visible change. Avoid rebooting automatically.
3. Verify the recorded scene and timestamp after a minute, plus person zones, HA, Apple Home and any app views. On failure restore the original source configuration and recorder mode 4, then compare fresh frames and recording coverage. A firmware defect may prevent an exact rollback. Do not loop through unsupported modes.
4. If unsuccessful, ask the vendor whether this specific build exposes a combined horizontal and vertical flip before overlays. Ask for the camera-specific update and recovery procedure. Mechanical remounting only makes sense if the mount, weather sealing and PTZ travel permit turning the whole imaging assembly 180° around the **optical axis** in mode 0. Panning 180° points the camera elsewhere.

## Display-only fallback experiment

The tested Apple Home bridge used a 640 × 360 preview with libx264 at up to 15 fps. A corrected local H.264 restream could serve HA and Apple Home. Check resource use, audio, snapshots, event bindings and latency before deployment. A separate restream may add a second encode unless the bridge uses compatible video copy. See [HomeKit Bridge stream_source and video_codec](https://www.home-assistant.io/integrations/homekit/) and [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html#hflip).

A plain horizontal flip reverses the camera's text too. This FFmpeg filter graph flips the image and copies the original overlay rectangles into their reflected positions. Coordinates are an illustrative starting point for a 640 × 360 feed with a top-left clock and lower-right label. A local test with one synthetic YUV420P frame compared every one of 230,400 luma pixels against the intended source coordinates. No video pipeline was deployed.

```text
split=3[scene][clock][label];
[scene]hflip[flipped];
[clock]crop=192:24:0:0[ts];
[label]crop=96:52:544:296[id];
[flipped][ts]overlay=448:0[tmp];
[tmp][id]overlay=0:296
```

The rectangles also preserve unflipped background pixels and can create seams or misrepresent movement there. Use this only for convenience viewing, never to replace the original archive. Measure text bounds for the actual feed first. A separate freshly drawn clock would show processing time unless tied to reliable capture timestamps. Neither approach corrects the recorder or vendor app.
