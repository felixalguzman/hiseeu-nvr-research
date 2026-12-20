# Reversed images, app access and missing controls

## Diagnose orientation by where it first appears

The test camera’s earlier screenshot had an upright readable timestamp and a scene the owner believed was reversed. There is no confirmed causal link to pairing HomeKit. Both the camera and a client can transform video. The scene itself needs a known reference.

1. Hold a readable card with an arrow at a known side of the gate. Have someone walk from the street toward the driveway. Record the observed left/right, horizon, and text direction for the NVR console, original export, main stream, substream, HA card, HA playback, Guard Live and Apple Home.
2. Correct main and substream pictures with a reversal in only one client point to that client’s transform or selected source. Check the actual scene first, especially after channel moves. A reversed scene with readable overlay suggests a transform before the overlay. Reversed text suggests the whole rendered frame was flipped.
3. For left/right reversal, inspect mirror or horizontal flip. For an inverted picture check vertical flip and mount orientation. Use 180° only for an upside-down installation that requires both axes. A 90° corridor rotation swaps orientation. Change one setting and verify both streams. Recheck intrusion areas, masks and line direction afterward.
4. On related HD985-P cameras Hiseeu lists **Camera → Image → Image Rotation**. The tested model carries the PJ suffix. Check the camera-native image settings if the NVR omits mirror. Any temporary Virtual Host session should be LAN-limited and disabled when finished. A camera-side correction can propagate to future recordings and clients. Existing recordings retain their original pixels. [Hiseeu orientation article](https://www.hiseeu.com/a/help/article/66436)

## Which interface to use

| Interface | Best use and limits |
|---|---|
| Recorder console | Reference for channel binding, playback timeline, HDD and firmware menus. Some features may require local access. Document menus before changing them. |
| Local web interface | Device inventory and configuration from a trusted LAN or VPN, subject to the installed build. A working settings page can coexist with broken browser video. Check access role, exact protocol, channel status, browser codec and admin-only settings. |
| Guard Live | Hiseeu’s YNVR-P-8 product listing names this app. Cloud-associated devices can be viewed away from home independently of HA. Verify using mobile data with Wi-Fi off, and test live video, yesterday’s playback and a notification. A local-IP entry alone requires a route home. |
| Guard Viewer / Guard Station | Hiseeu’s download portal lists Guard Viewer for Y series, while its product page references Guard Live and Guard Station. Confirm the QR/device family and account region before switching. Guard Station is the desktop option to evaluate for playback, export and supported configuration. |
| HA, ONVIF, RTSP | Live viewing, automations, telemetry and a subset of settings. RTSP carries media. ONVIF services and profiles determine which controls a client can request. Proprietary analytics, PoE and storage controls may exist only through vendor APIs. |

App references include [Hiseeu portal](https://www.hiseeu.com/pages/app), [Guard Station setup](https://www.hiseeu.com/a/help/article/59505), [Guard Live for iOS](https://apps.apple.com/us/app/guard-live/id1469847755), [Android listing](https://play.google.com/store/apps/details?id=com.guardlive.mobile.phone). The iOS listing names KeyLife International Technology Limited. Store declarations describe data handling by the developer. They cannot verify end-to-end video encryption or which route a session actually took.

## Slow live view, simultaneous viewers and Apple Home

HA ONVIF typically discovers usable H.264 profiles. HEVC decoding depends on client and operating system. The installed cameras report H.265 for main and preview. A legacy ONVIF response earlier called the same stream H.264 while actual packet decoding showed HEVC. Verify with a decoder before using codec copy. HA’s HomeKit Bridge documents H.264 copy and transcoding costs. The earlier logs included a bridge device-limit warning for diagnostic entities. Check HomeKit filters and exclude irrelevant diagnostics from a crowded bridge before adding more devices. Verify iPhone pairing separately. [HA ONVIF](https://www.home-assistant.io/integrations/onvif/) · [HA Stream](https://www.home-assistant.io/integrations/stream/) · [HA HomeKit Bridge](https://www.home-assistant.io/integrations/homekit)

Measure startup with ten cold opens per route. Log median and worst time to a moving frame and lag against a clock in view. Compare direct LAN, HA LAN, remote HA and cellular Guard Live. Large differences only with remote access suggest WAN upload or relay cost. A stable NVR console with stalls as apps open suggests session limits, decode/transcode CPU, or competing clients. If closing apps helps, reproduce with one viewer at a time. That observation alone cannot explain the recorder-side gaps.

For an optimization pilot, share a single camera input between consumers through go2rtc on a trusted host. Use a main and a preview only where necessary. A restream can reduce duplicate connections. A codec conversion still consumes compute. Keep the relay management interface private. Measure HA CPU, memory, first-frame latency, home hub performance and the NVR index before extending to other cameras. Avoid enabling permanent preload for all feeds during troubleshooting. [go2rtc project](https://github.com/AlexxIT/go2rtc) · [Frigate connection sharing](https://docs.frigate.video/configuration/go2rtc/) · [HA Green hardware](https://www.home-assistant.io/green/)
