# Channel identity and a 24-hour recording study

One six-camera residential installation, December 2026. Camera labels are pseudonyms. The table distinguishes cameras from the numbered channels that held their recordings. Data came from HA states, NVR archive listings through the integration, spot checks of playback and prior service notes.

# A channel can change scenes

The HA registry identifies **YNVR-P-8-8MP**, build `NVR-B3610.33.49.C39618T.251017`. The earlier inventory of six cameras reported **HD985-PJ**, build `V3.1.1.201` dated 12 August 2024. I rechecked the recorder and Channel 8 build during the study. Reconfirm hardware revisions on the labels before requesting updates. A firmware build date alone cannot establish support status.

| Slot | Observed scene | Interpretation | Indexed time |
|---|---|---|---|
| 1 | Previously A | Offline at inspection | 7 h 23 m 21 s |
| 2 | A | Still labeled B in HA | 16 h 35 m 24 s |
| 4 | C | Control | 24 h |
| 5 | B | Missing from the original dashboard grid | 24 h |
| 6 | D | Control | 24 h |
| 7 | E | Control | 24 h |
| 8 | F | Intermittent | 17 h 04 m 14 s |

A one-minute transition between 1 going offline and 2 coming online suggested a cable move. We initially assumed B was disconnected. Reviewing images from every active channel revealed it on 5. The original dashboard and HA detector choices still followed the previous numbering. Historical playback spans could cross a physical reassignment. Keep a dated map.

**Follow-up.** We found another setting tied to the old channel. Both HA stream entities for slot 1 retained camera A’s mirror correction after the move to slot 2. See the [orientation tests and camera reset limitations](viewing.md#hd985-pj-orientation-tests).

## How to reconcile the labels

1. For each cable record the printed port, physical location, last four characters of the camera MAC or serial, recorder channel, overlay, HA entity, HomeKit accessory, detector source and intended zone. Keep that inventory private. Use a helper walking through each scene with a numbered card.

2. Reconcile the grid, full-screen cards, notifications, recognition zones, recorder overlays and HomeKit bridges. Avoid deleting old archive paths when retiring a channel.
3. Check the actual scene at each destination. A local classifier assigned to a number follows the feed on that number. Review each camera's privacy mask and trigger settings after any move.

## Recording evidence and failure analysis

We queried each overlapping archive hour in a fixed 24-hour window through the HA media source. We clipped intervals to the window, sorted them and merged spans within one second of each other. Every channel query completed. These are archive listings, not a continuous decode of every frame.

The affected camera yielded **1,148 indexed spans**, 61,454 seconds of coverage (71.1%) and a 24,946-second apparent shortfall (6 h 55 m 46 s). Seven internal gaps reached 60 seconds. The longest was about 76 seconds. Most discontinuities are shorter than the alarm threshold. A separate rolling query ending roughly ten minutes later returned a similar total. The four uninterrupted comparison channels make a shared outage less likely.

| Playback probe | Result |
|---|---|
| 76-second index gap | Three requests inside this gap returned HTTP 502 through HA. Requests on each side decoded frames before and near the end of that interval. A playback seek can land early. |
| 50-second index gap | A request five seconds into the apparent gap returned a frame nine seconds into the gap. The archive can contain material absent from the browser intervals. |
| Separate clip | One sampled Channel 8 frame was partly magenta. The sample used a partial, transcoded MP4. Check the original before attributing corruption to the camera or disk. |

**The number of irretrievably lost minutes remains unknown.** HA returns 502 when its playback worker fails before producing a response. Compare the NVR's native playback and an exported file at the same times. If the console can seek and export continuously but HA fails, investigate the NVR index, keyframe seek, HA clip generation and browser. If console and export jump together, treat that span as an actual recording failure. Photograph the time overlay and preserve the original export.

For a separate rolling 24-hour window, HA observed Channel 8 online throughout with a single sampled PoE code of 1. It logged 69 recording-off periods totaling about 80 minutes, 52 main-stream-unhealthy periods totaling about 635 minutes and five recording-gap alarm periods totaling about 27 minutes. These are sample-and-hold state durations. A failed stream probe can persist for a whole polling cycle. Multiple microgaps can pass between samples. The overlapping metrics measure different things and must never be added. Channels 4, 5, 6 and 7 had zero corresponding off or gap periods in this query.

## Evidence from the earlier tests

- The initial file search returned late-evening material and no Channel 1 footage. A custom schedule explained why Channel 1 would skip much of that evening. Later, continuous plans were set. All current channel schedules read Continuous. A shared early gap and the absence of earlier files still have uncertain causes. Check old time offsets, recorder uptime, initialization, overwrite history and disk logs before assuming a deletion.
- Correcting a time-zone error shifted overlays eight hours. The epoch was close to correct during the change. For older footage search both the local incident time and the old overlay time. Avoid changing time during an incident export.
- Channel 8 was already fragmented before the local AI deployment. During a 30-minute comparison it yielded 9 m 56 s while each peer yielded essentially 30 m. Main-stream recording sometimes showed an active flag and zero bitrate. Camera restart, HA restart, closing phone apps and moving a plug each coincided with temporary changes. None demonstrated a durable repair.
- Through the NVR’s Virtual Host proxy, camera 8 delivered 11 decoded frames then a connection reset, while camera 2 delivered 298 over about 20 seconds. The NVR copy of 8 timed out. Later, six small camera queries took about 21–907 ms on 8 and 15–26 ms on 2. Another sample of 8 reached 1.52 s. These are application timings across a proxy, with additional simultaneous stream load. They do not measure raw Ethernet packet loss. Virtual Host was verified off after testing.
- Short trials at 1,536 and 512 kbps still showed failures. The camera and NVR disagreed temporarily during writes. The original 2,560 kbps profile was restored and subsequently verified. A sustained low-bitrate A/B test would require stable readback and matching scene conditions. A cable capable of passing a preview can still fail under load.

## Most likely causes, in test order

1. **Camera cable, connectors or external pigtail.** An installer photo showed a taped joint with exposed pairs. Its identity and post-repair quality need tracing. Water, corrosion, crushed cable, split pairs and a marginal termination fit the symptoms. A lit port indicator alone gives limited information about power or traffic.
2. **Camera encoder, interface or camera power under load.** A working preview and failing main stream are compatible with either a transport problem or encoder trouble. A failure on a short certified cable across two known-good ports raises the camera to first place.
3. **NVR PoE port or power budget.** The previous move changed scene assignments. There is no controlled proof of a port-specific fault. Compare one variable at a time. Test at night with IR or white light active.
4. **Recorder channel or firmware, indexing and playback.** The discrepancy between the recovered frame and index merits a separate case even after physical repair. A good camera-side stream and bad native playback on a certified path points here.
5. **Shared disk, household switch or Deco.** A shared failure could explain concurrent client stalls. The same four cameras held a full day of indexed coverage. On this installation the camera-to-NVR PoE traffic normally stays inside the recorder. The household LAN carries viewing and control. A switch with every socket occupied can still have ample capacity.

## Prioritized recovery plan

| Phase | Task | Exit condition |
|---|---|---|
| Preserve | Export important original footage and document the current channel map and settings. | Two independently playable reference clips and a private inventory. |
| Isolate | Use the [cabling worksheet](cabling.md) to change one variable per test. Measure voltage under load at night. | The failure follows a single variable, or the run is replaced and certified. |
| Reconcile | Verify all scenes, alerts, detector choices and app views against physical camera identities. | Every intended camera shows the correct image and events in each client. |
| Stabilize | Repeat the fixed 24-hour interval audit. Compare both indexed coverage and original playback. | Every remaining discrepancy is explained. Investigate recurring short gaps. |
| Improve | Confirm firmware and board compatibility with support before a single-camera encoder trial. Review security and remote access. | Tested recovery path, measured image quality and no recording regressions. |

### Reproducing the measurement

Use a fixed end time far enough behind live video for indexing to finish. Query every overlapping day and hour in All recordings. The [companion integration](https://github.com/felixalguzman/ha-hiseeu-nvr/blob/bea89e0/custom_components/hiseeu_nvr/media_source.py) emits clip IDs ending in two integer timestamps. Save those pairs as start and end values per channel. Keep query errors distinct from empty results. Process each file with the [coverage tool](../tools/coverage_report.py). Treat midnight boundaries and ongoing clips consistently. Compare each suspicious interval with native playback before concluding data was lost. Publish only aggregate results.
