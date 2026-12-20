# Configuration baseline

## Resolution, encoder and the 5MP overlay

The vendor lists YNVR-P-8 with eight physical PoE ports, up to 16 IP channels, 64 Mbps input, 48 Mbps output and one SATA interface. It markets 5MP compatibility. Confirm the exact suffix and hardware revision before buying storage or planning expansion. Output resolution on HDMI describes the display. A recorder can accept a 5MP source while one connected camera emits a lower resolution. [Hiseeu product specifications](https://www.hiseeu.com/products/hiseeu-4k-poe-network-video-recorder-nvr-ynvr-p-8)

Earlier direct ONVIF source-mode and Media2 options reported 2592 × 1944 (5,038,848 pixels, 4:3). Legacy main-stream options and actual recordings were 2304 × 1296 (2,985,984 pixels, 16:9). A 5MP setting appeared to save through one interface while the stream stayed at 3MP, changed codec or stalled. Earlier decoded recordings on 2, 4 and 8 confirmed HEVC at 2304 × 1296. All six active channel settings during the study report the latter dimensions at 15 fps. The camera overlay can still say 5MP. The physical sensor, crop, firmware limitation and interpolation remain unresolved. The 640 × 360 preview has about one thirteenth as many pixels as the current main stream.

**Recommended starting values, after repairing the links**

| Use | Starting configuration | When to adjust |
|---|---|---|
| Main recording | Retain verified 2304 × 1296, H.265, 15 fps, current 2,560 kbps setting. Current channels report H.265 on both streams. | For High-traffic areas only, trial a higher supported bitrate at night with motion after the link passes. Measure actual bitrate and blur. More bits cannot fix focus or long exposure. |
| Keyframes | Existing 60 frames at 15 fps is about 4 seconds. Test 30 frames (2 s) on one stable channel, then 15 if needed. | Compare first-frame delay, decoder recovery, night quality, disk growth and compatibility. Shorter intervals can increase bitrate. |
| Grid and local AI | Start with 640 × 360 preview at around 500 kbps, 10–15 fps if supported. Tap for main stream. | For distant people measure misses before increasing input size. The current model downsizes internally. |
| HomeKit and browsers | Use H.264 copy only when the actual input is H.264. With HEVC input, measure transcoding on the Green. | Test a single bridge before scaling. Older attempts coupled both codec settings. Confirm both streams after every change. |
| Time | Use the local time zone and correct DST rules. Keep camera synchronization and choose one reliable reachable NTP source. | NTP read off during the study, offset about one second. Check after power loss and daily for a week. Avoid simultaneous time authorities. |
| Recording | Continuous on every active channel, all regular days and applicable holidays. Alarms mark evidence. | Play back every channel after a move. Confirm overwrite policy, quotas and audio/privacy decisions on the NVR. |

For a repeatable 5MP test, ask Hiseeu for the exact supported codec, aspect ratio, fps and prerequisite source mode first. Export the same 30 seconds from the recorder before and after one change on a stable, noncritical channel. Use the original export or live main stream. HA’s custom playback renders 720p, which hides native dimensions. Run these commands against a local MP4 the recorder exported.

```sh
ffprobe -v error -select_streams v:0 -count_frames \
  -show_entries stream=codec_name,width,height,avg_frame_rate,nb_read_frames,bit_rate:format=duration,size \
  -of json "camera-original.mp4"
ffmpeg -v error -i "camera-original.mp4" -map 0:v:0 -f null -
```

Confirm width, height, duration and readable detail on a fixed sign. Check the crop at all edges, time overlay, preview, playback, phone, Apple Home and detection geometry. Roll back if the requested dimensions fail to persist, any stream stalls or a different codec changes unexpectedly. Proprietary containers may require vendor export conversion. A successful decode cannot establish what happened during omitted time. [FFprobe reference](https://www.ffmpeg.org/ffprobe-all.html)

## Bandwidth, disk and retention

Six nominal main streams at 2.56 Mbps total 15.36 Mbps. Six 0.5 Mbps previews add 3 Mbps if each is pulled once. Three independent viewers each pulling six main streams could demand 46.08 Mbps before overhead, close to the listed 48 Mbps output. That is a concurrency scenario, not a measurement. Confirm by counting consumers and measuring traffic. The earlier 4,219 kbps instantaneous reading on a 2,560 setting illustrates why planning needs peaks.

One average Mbps costs 10.8 decimal GB/day. With about 3 TB raw capacity, ignoring audio, reserved space, filesystem costs and variable bitrate:

| Average per camera | Six cameras per day | Approximate raw days |
|---|---:|---:|
| 1 Mbps | 64.8 GB | 46.3 |
| 1.5 Mbps | 97.2 GB | 30.9 |
| 2.56 Mbps | 165.9 GB | 18.1 |
| 4 Mbps | 259.2 GB | 11.6 |

The test unit reported a roughly 3 TB drive, status Running and 34 estimated days. A 34-day estimate implies roughly 8.2 Mbps aggregate using 3 TB raw. Missing recordings can inflate estimated retention. After stable operation, compare the same-time used-space delta over 72 h before overwrite begins. Once full, compare the oldest playable footage across every camera.

The technician’s slow-check observation deserves a SMART and disk-log review. Running state supplies no SMART attributes. The integration reads storage containers, not the drive directly. Check the local Storage/HDD diagnostics menu for the exact drive model, temperatures, failed self-tests, pending, reallocated and uncorrectable sectors, interface errors and write timeouts. Save critical exports first. If SMART is inaccessible, plan a maintenance window with a technician and a compatible direct SATA connection or passthrough adapter. Use the drive maker’s short test followed by a read-only extended test. Decline initialize, format, repair or erase prompts. If tests fail, replace the drive with a supported surveillance-rated model. [SeaTools test descriptions](https://www.seagate.com/support/kb/how-to-use-seatools-for-windows-202435en/)
