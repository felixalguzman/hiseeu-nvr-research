# HD985-PJ orientation follow-up

21 December 2026 · Public sources, [earlier camera tests](hd985-orientation.md), read-only recorder queries and static Android analysis. No camera changes were made for this review.

**Finding.** Guard Live and the recorder agree about the meaning of the settings. The affected camera produces a different transform. [See the observed modes](#what-the-actual-recorder-exposes) and [Android evidence](#guard-live-android-cross-check). The reset scope is unresolved.

## What to look for on the recorder

1. **A combined flip.** The [Uniview recorder manual, Image Enhancement, p. 32](https://www.uniview.com/res/201803/27/20180327_1640545_Network%20Video%20Recorders%20User%20Manual-V1.11_804167_168459_0.pdf#page=40) distinguishes a 180° transformation that reverses both axes from single-axis flips and corridor display. This is a comparison across product families. The tested Hiseeu channel exposed only 0, 3 and 4. The [Hiseeu 90° suggestion](https://www.hiseeu.com/a/help/article/66436) identifies HD985-P, without the PJ suffix.
2. **A per-camera image default.** A [second Uniview manual, Image Configuration, p. 24](https://www.uniview.com/res/201911/07/20191107_1737761_Network%20Video%20Recorders%20User%20Manual_804167_168459_0.pdf#page=32) describes a Default button in Camera → Image for cameras on its private protocol. Check whether the actual recorder's local console exposes an equivalent for the selected channel, and determine which settings it touches before considering a test. It may only restore image sliders and return to mode 0. The document does not establish that the PJ supports this function or that it repairs orientation. Avoid any command that resets a camera, the recorder or every channel.
3. **Alternate language for the same transform.** Two first-person IP Cam Talk reports for Hikvision [DS-2CD2142FWD](https://ipcamtalk.com/threads/ds-2cd2142fwd-swap-picture-left-to-righ.15458/) and [DS-2DE3304W-DE](https://ipcamtalk.com/threads/ds-2de3304w-de-flip-image.25664/) describe a mirror option called Center or Centre. One owner confirmed that single-axis correction left the image upside down and Center corrected both axes. This is useful terminology to ask support about. The reports establish no Hiseeu menu, numerical mode or firmware compatibility.

## Findings and limits

English, Spanish, Portuguese, German, Russian and Chinese searches for Hiseeu, Guard Live, HD985-PJ, HD985-P, V3.1.1.201 and nearby terms did not yield a verified PJ-specific firmware download or reproducible owner fix. Results for wireless or cellular Hiseeu cameras, unrelated PTZ firmware and alternative app families were excluded. Absence from search cannot rule out private vendor builds.

For support, provide the exact suffix and build from the [direct test](hd985-orientation.md), plus the archived transition described in [the field notes](orientation-sources.md). Ask whether this firmware provides a persistent combined flip before camera overlays, whether a per-channel image restore also resets the sensor mounting orientation, and whether the recorder overwrites that value during startup. Request hardware-specific release notes and rollback instructions before any firmware change.

## What the actual recorder exposes

Read-only check on YNVR-P-8-8MP, NVR-B3610.33.49.C39618T.251017, with six HD985-PJ units. The recorder served `/page/config/ImageConfig.html`, `ImageConfig_dd76c02.js`, `static_88a1c76.js` and the English and Chinese resource files. The web client's MirrorModeMap associates numeric values with translation keys. Its renderer filters these against the channel's advertised list. The English labels and the observed scene transforms disagree.

| Value | English label | Observed relative to the mode 0 image |
| --- | --- | --- |
| 0 | Normal | Baseline, inverted on the affected unit |
| 3 | 180° | Left and right swapped, still upside down |
| 4 | 90° CW | Vertical reflection, upright and mirrored |
| 5 | 90° CCW | Listed in the client but absent from this camera's capability list |

The Chinese string for mode 3 also describes a two-axis flip. The [related V3.02 NVR manual, Image Enhancement](https://www.uniview.com/res/202312/01/20231201_1894040_UNV-Network%20Video%20Recorders%20User%20Manual-V3.02-EN_804167_168459_0.pdf#page=46) describes the expected difference between a 180° transform and corridor mode. This is evidence of a mismatch somewhere between the labels, recorder translation and camera behavior. It cannot assign the defect to one component. The other cameras advertised the same values. Their mode 3 and 4 behavior was not tested in this check.

### Image panel Default command with uncertain scope

All six channels returned `ProtocolType=2`, `IsSupportDefaultValue=1` and `Enhance.ImageRotationModeList=[0,3,4]` from `Image/PrivateCapabilities`. Those first two fields satisfy the web client's visibility condition for the Default button. The click handler selects one channel, invokes `Image/ImageParamReset` with type 0 and polls image status. This differs from selecting Normal in the enhancement panel and from the system factory reset. No reset was performed.

The command's exact effects on this combination remain unverified. Before any separately approved trial, save the channel's enhancement, exposure, white balance, defog, lamp, scene, current position and preset inventory. These image groups were readable during the review. Be prepared to restore the previous working view. A reset may affect night vision and other settings and could simply return the same inverted baseline. Check main, preview and a new recording against physical landmarks after the camera settles. Do not assume every internal setting is available to back up.

A same-port power cycle with mode 0 and a move to another extended-transmission port both left the second unit inverted. Restoring mode 4 brought back an upright mirrored scene. Changing the port is not a reliable correction.

## Guard Live Android cross-check

Rechecked the [same 5.2612.11 bundle, version code 531](guard-live-android.md#evidence-and-confidence). The bundle, base APK and ARM64 split matched the previously recorded SHA-256 values. Static analysis only. No APK was installed. JADX reported 110 errors across the base on this pass. The following observations apply to the readable Android path and do not establish which implementation an individual phone selects.

- In `uniview.view.activity.RealPlayActivity`, image controls check membership in the advertised list. Both icon and text actions assign the same values in portrait and landscape. The mapping is 0 normal, 1 vertical flip, 2 horizontal flip, 3 rotation by 180°, 4 clockwise quarter-turn, 5 counterclockwise quarter-turn. The exposed 0, 3 and 4 are therefore a subset. There is no evidence here that stacking 1 and 2 is supported.
- The activity hands the enhancement object to `uniview.operation.util.ImageConfigUtil.setImageConfigInfoEx`. One branch updates the selected channel's `Image/Enhance` resource. The other uses the SDK's device image enhancement setter. This is a device configuration path. An app-only preview rotation would not explain the same reversal in archive playback.
- The Flutter library contains enhancement rotation, combined flip and inverted-mount labels, plus an image reset route. The ARM64 SDK contains the same image parameter reset route as the recorder. Strings alone cannot establish the Flutter value mapping or which request runs. These findings do not describe the iOS binary.
- In the readable Android activity, a confirmed image reset builds an enhancement update with rotation 0 and several sliders at 128. The recorder web page instead issues a separate reset command. These controls should not be assumed interchangeable.

### Why a reset is on hold

A [third-party copy of LightAPI V4.00, sections 3.4.7–3.4.8](https://www.scribd.com/document/944249410/LightAPI-InterFace-v4-00-EN-docx) agrees on the rotation numbering. Its reset structure distinguishes type 0 (video) and type 1 (image), while the tested recorder's Image page uses type 0. The guide describes an IPC interface and may differ from this recorder's channel implementation. Treat neither reset type as verified for this build. Do not substitute the other number or use a factory reset as a diagnostic shortcut.

### Narrowing the cause

The evidence supports a reproducible mismatch between the requested transformation and the recorded image. Candidate causes include a recorder protocol translation error, camera firmware mapping or retained sensor mounting state. The data cannot distinguish them. The camera-native Media 1 test also produced the wrong result in recorder output. It shared the same recorder viewing path.

### Simultaneous camera and recorder comparison

21 December 2026. In mode 4 the reversed scene was present at the camera stream endpoint. The recorder's live channel returned identical decoded images.

| Profile | HEVC resolution | Distinct frames per path | Exact matches |
| --- | --- | ---: | ---: |
| Main | 2304 × 1296 | 72 | 72 |
| Preview | 640 × 360 | 72 | 72 |

We verified the physical camera assignment and used its ONVIF media profiles and stream URIs through temporary Virtual Host port forwarding. For each profile we opened the camera and recorder RTSP feeds concurrently over TCP. PyAV decoded both to YUV420P. We compared SHA-256 digests across all three active pixel planes, excluding stride padding. Each path yielded 72 distinct frames per profile and the two sets matched exactly. The sampled frames reported zero rotation metadata, with identical scene landmarks and readable camera overlays. Virtual Host was verified off afterward and the image settings matched the starting values.

This rules out a second pixel flip in the recorder's sampled live relay. It does not identify who configured the camera. The recorder may still translate an image command incorrectly or reapply settings on connection. The direct feed used the recorder's forwarding feature, not an independent physical network. This test did not cover other modes or compare compressed bitstreams. Ask the manufacturer to confirm the mapping and reset scope before any new write.

### Rotation commands observed on the camera link

21 December 2026. Two short captures on the internal PoE interface were filtered to the affected camera and its HTTP control port. Virtual Host was off. Each trial changed the selected channel from mode 4 to 3 and back to 4. The recorder used ONVIF Media 1 on the camera link. No raw captures, authentication data or video are included here.

| NVR selection | Outgoing SetVideoSourceConfiguration | Observed main stream |
| --- | --- | --- |
| 3, labeled 180° | Rotate ON, Degree 180 | Upside down, sides corrected |
| 4, labeled 90° CW | Rotate ON, Degree 90 | Upright, left and right reversed |

Both trials showed the same degree sequence. The first capture included HTTP 200 responses and a camera readback of 180 before restoration. In the second capture, the camera initially reported 90. Both decoded writes in that capture had Mode and Degree under Rotate with no Mirror attribute or separate flip element. The recorder also issued two SetSynchronizationPoint requests between changes. The original enhancement settings and both live streams were verified after restoration. The recording index covered both trials.

**Readback matters.** The singular Media 1 GetVideoSourceConfiguration response included rotation information. The plural GetVideoSourceConfigurations response in an earlier direct test omitted it. Use the singular operation with the active configuration token for future comparisons, then verify actual pixels.

The degree values match the recorder UI and Android client mapping. A simple swapped or missing angle in the sampled recorder requests is unlikely. The camera's interpretation of the rotation command or its underlying orientation state is now the stronger lead. These measurements do not prove a specific firmware defect or rule out other configuration applied earlier.

### Active rotation on two matching cameras

Read-only follow-up, 21 December 2026. Both HD985-PJ units returned firmware V3.1.1.201 build 2024-08-12 20:19:05. On each camera the two Media 1 profiles shared one source configuration. We used its token with the singular `GetVideoSourceConfiguration` and checked the scene on the corresponding recorder stream without HA transforms.

| Scene | Recorder mode | Camera Rotate Mode | Camera Degree |
| --- | --- | --- | --- |
| Upright with expected left and right | 0 | ON | 0 |
| Upright but mirrored | 4 | ON | 90 |

Both returned the same 2304 × 1296 bounds at origin (0, 0). Both advertised ON and OFF, a degree list of 90 and 180, and no independent mirror attribute. The working camera returned zero despite omitting it from the selectable list. Readback does not establish that a direct zero-degree write is supported.

### Mode 0 command versus readback

A subsequent supervised trial on the affected unit captured the recorder's ONVIF Media 1 write for mode 0. It sent Rotate Mode OFF, with no Degree or Mirror field. The camera responded to the write. Two direct GetVideoSourceConfiguration queries using its active token, one before and one after sampling a live frame, returned Rotate Mode ON with Degree 0. The view was upside down. The working reference had previously reported the same ON and 0 with an upright image.

The wire command and the reported state differ. Both could describe zero rotation, so this discrepancy alone does not prove a faulty implementation. The exposed rotation fields do not distinguish the two units' baseline orientations. The reference camera was not changed. That trial did not include an explicit ON plus 0 write.

The recorder restored mode 4 using ON with Degree 90. Both live streams were upright but still mirrored afterward. The image settings matched the pre-test values. Virtual Host and capture were stopped, and the recording index covered the trial.

### Direct ON with zero degrees

Starting from recorder mode 4 and camera readback ON at 90°, we sent one direct Media 1 `SetVideoSourceConfiguration` with Rotate ON, Degree 0 and ForcePersistence true. The camera acknowledged the request. Both main and preview video flipped vertically, leaving left and right unchanged and the timestamp readable. This matched the visible result of recorder mode 0.

The singular `GetVideoSourceConfiguration` still returned ON at 90° twice, including after sampling both streams. The recorder continued to show mode 4. Reapplying mode 4 alone left both views upside down. Switching the recorder to mode 0 and then back to 4 restored the upright, horizontally mirrored scene on both streams. Virtual Host was disabled afterward.

The reported angle can disagree with the visible result. Check live frames after writes and recovery. This test does not establish why the readback stayed unchanged or whether the direct setting would survive a reboot.

### Direct ON with 270 degrees

From the same mode 4 baseline, the camera acknowledged one direct ONVIF Media 1 write with Rotate ON and Degree 270, outside its advertised list. Both streams flipped vertically with left and right unchanged and readable timestamps, matching the direct 0° result. The camera reported ON at 90° both immediately afterward and after sampling the video. The recorder still showed mode 4. An acknowledgement alone cannot establish support for 270°.

Cycling recorder mode 0 back to 4 restored the original upright, mirrored view on both streams. Virtual Host was disabled afterward.

### Independent horizontal mirror check

Static inspection of the same Guard Live 531 base and ARM64 split found a horizontal flip choice. We could not verify a separate switch that stacks with an active rotation on the HD985-PJ.

- Flutter contains `mirrorLR`, `mirrorUL`, `supportMirror` and two mirror icons. The Android device operator bridge carries a single `rotationMode` in `ImageConfigEnhanceInfo`. Horizontal, vertical and combined flips are alternatives in `ImageConfigEnhanceRotationMode`. The capability message lists supported rotation modes.
- In `libNetDEVSDK.so`, the native LAPI image enhancement setter builds seven numeric JSON fields. Only `ImageRotation` addresses orientation. The others are brightness, contrast, saturation, sharpness and two noise reduction levels. The tested recorder advertised modes 0, 3 and 4, excluding horizontal mode 2.
- The bundled SDK2 SOAP serializer does contain `ulMirrorMode` in the image enhancement structure. The inspected `SOAP_SetVideoEffect` wrapper zeroes that field and copies four other values. The Android image enhancement setter calls the SDK3 device configuration path. We found no evidence that the app independently sets the SOAP mirror field for this recorder or that the camera accepts it alongside rotation.

This is static evidence. It does not exclude other firmware interfaces. No live command was sent in this check.

### Legacy SOAP read on the HD985-PJ

Through temporary Virtual Host, the camera reported HTTP and RTSP via GetNetworkProtocols. The Guard Live SDK2 getter targets the device HTTP root. A read-only `SDK-GetImageEnhanceCfg` request there with empty session ID and channel and subchannel zero returned `wsa:ActionNotSupported` under SOAP 1.1 with either an empty or explicit SOAPAction. A SOAP 1.2 variant also returned an unsupported-action fault. An authenticated ONVIF GetDeviceInformation at the same root succeeded and identified the expected model.

No `ulMirrorMode` value was returned. Its state remains unknown. This check covers the forwarded HTTP service without an SDK2 login session. It cannot rule out another service or a session-specific implementation. Virtual Host was verified off afterward and the recorder image settings matched the baseline.

### SDK2 port selection and login

In Guard Live 531, the SDK2 local login path checks `/Version.html` for a device type and port metadata URL. Its port list distinguishes `APPPort` from `HTTPPort`. The IPC SOAP branch has a fallback of 81. The 6060 fallback belongs to the VMP branch. Neither is a measurement of this camera. The SOAP branch uses its own login (LoginEx or older Login) and a session identifier for the image read. That does not imply a second password.

The recorder listed management port 80 and the camera reported HTTP 80 and RTSP 554. Two attempts to retrieve the version document through Virtual Host timed out. The repeated legacy getter at the forwarded HTTP root returned ActionNotSupported while ONVIF identity reads succeeded. There was no verified path to the camera's separate app port. No SDK2 session was established, port 81 was not tested directly and the mirror value remains unknown. Virtual Host was verified off, the camera online and the recorder image settings unchanged.

### Direct PoE network follow-up

A later test resolved the routing question for one camera. The recorder UI exposed a Virtual Host toggle, global HTTP/RTSP redirect ports and router UPnP settings. We found no per-camera target port selector. A temporary workstation route for the single camera address via the recorder reached the expected HD985-PJ while Virtual Host and UPnP were off. This observation is specific to this recorder and network.

Authenticated ONVIF identity reads succeeded on TCP 80 before and after the direct test. TCP 81 returned connection refused twice. The direct version request timed out and the SDK2 image getter on 80 returned ActionNotSupported. No SDK2 session was established and ulMirrorMode remains unknown. The refusal does not identify which device rejected the connection. The temporary route was removed and its absence verified. The camera remained online with its previous image settings.

### Native image controls over the PoE network

21 December 2026 · HD985-PJ · Read-only checks through a temporary single-camera route. ONVIF device identity matched the expected model. Virtual Host stayed off. No camera movement, configuration write or reboot was requested. The temporary route was removed and the recorder's image settings matched the baseline.

**Result.** No verified independent horizontal image control surfaced. Two PTZ flags have misleading names for this purpose. [ONVIF PTZ §5.9](https://www.onvif.org/specs/srv/ptz/ONVIF-PTZ-Service-Spec.pdf#page=34) defines EFlip and Reverse in terms of pan and tilt control directions. Neither establishes a way to reflect the recorded scene while leaving the timestamp readable.

| Direct camera read | Observation |
| --- | --- |
| PTZ service capabilities, configuration and options | EFlip and Reverse both reported true. The current configuration and options omitted both parameters. No active value can be inferred. |
| ONVIF Plus | GetServices listed privacy masking, tracking, codecs and PTZ area features. The separate GetServiceCapabilities request returned an unsupported-action fault. |
| Media 1 | Singular source configuration reported ON at 90°. Options offered OFF and ON with 90 and 180 degrees. No Mirror attribute appeared. Source modes described encoding, size and frame rate. |
| Media 2 and Device IO | Source configuration options returned bounds and source tokens without independent mirror controls. |
| Imaging | GetOptions and GetImagingSettings returned no image reflection or rotation field. |
| Native LAPI | The camera's own channel 1 Image/Capabilities returned HTTP 200 and response code 0. It reported IsSupportCfg=1 and SupportCorrectCfg=0, plus lamp capabilities. Neither flag defines a mirror operation. |
| Other native reads | Image/Enhance, Image/Scene/CurrentScene, Image/PrivateCapabilities, Image/Advanced, Image/Scence (recorder spelling) and Image/Status returned HTTP 400. The HTTP root timed out. |

These results apply to the requests tested. HTTP 400 does not establish that all proprietary controls are absent. The [previous direct writes](#direct-on-with-zero-degrees) also show why the angle alone cannot establish the actual image orientation. A [display-only workaround](hd985-orientation.md) would leave the original recording unchanged.

### Paired native comparison over PoE

21 December 2026. We read two HD985-PJ units through temporary single-host routes via the recorder, one at a time. The affected unit was upright with left and right reversed. The reference unit had previously recovered its correct orientation. We compared parsed configuration responses in memory, including XML attributes, then decoded one frame from each camera's own main and preview RTSP URLs. No configuration files, IDs, addresses, credentials or frames are published.

| Observation | Affected | Reference |
| --- | --- | --- |
| Firmware | V3.1.1.201 build 2024-08-12 20:19:05 | Same |
| NVR ImageRotation | 4 | 0 |
| Direct Media 1 singular source read, repeated | ON 90°, no Mirror attribute | ON 0°, no Mirror attribute |
| Direct main and preview | Both upright, mirrored scene, readable text | Both upright, correct sides, readable text |
| Main bitrate limit | 2560 kbps | 1280 kbps |
| Preview bitrate limit | 500 kbps | 500 kbps |
| Main and preview dimensions | 2304 × 1296 and 640 × 360 | Same |
| Profile frame rate limits | 15 fps each | Same |
| Media 1 profile codec labels | H.264 for both | Same |
| Media 2 profile labels and actual decoded codecs | H.265 for both | Same |

**What explains the picture?** The camera already emits the reversed scene on both streams. That rules out a reflection introduced solely by a downstream viewer. The [mode tests](#mode-0-command-versus-readback) explain the current appearance. From its inverted baseline, mode 4 corrected the vertical axis alone. When the affected camera previously reported ON 0°, its scene was upside down while the reference was upright at the same reported angle. Copying the reference angle therefore cannot be expected to work. The [recorded transition](orientation-sources.md) leaves the original trigger unresolved. A different internal orientation state is plausible. No exposed setting identifies that state. The main bitrate difference is a poor explanation for the same reversal on equal-bitrate previews.

**Matched fields.** Imaging settings and options, video source modes, both Media versions' plural source configurations and source options, Device IO source settings and options, PTZ nodes, presets, configurations and options, encoder options, OSD options, and returned analytics rules and modules matched. The plural source reads missed the angle difference seen in the singular request. Native LAPI Image/Capabilities matched. The NVR enhancement values other than rotation matched. Hardware IDs differed, but after normalizing and removing each unit's MAC address the remaining strings matched. This gives no evidence of a different hardware revision. Other differences included the displayed name, device identifiers, addresses, multicast destinations and sample times.

**Limits.** This was a comparison of readable settings. Neither unit returned PTZ status or compatible PTZ configurations, Plus service capabilities, system URIs, Media 2 standalone encoder configurations, or audio output and decoder configurations for the requests tried. Both returned HTTP 400 for the six native image reads listed above. The internal sensor or installation settings and legacy mirror field remain unknown. No reboot, PTZ movement, reset, or camera write was requested. Virtual Host remained off. Both temporary routes were verified absent afterward and both recording indexes covered the five-minute check window.

### Mounting and calibration check

21 December 2026 · HD985-PJ · Guard Live 5.2612.11 (531). No verified installation flag or calibration procedure surfaced that would correct the horizontal reflection while retaining the current vertical correction. No calibration, movement, reset or setting change was requested.

| Lead | Evidence and limits |
| --- | --- |
| PTZ rectification | The readable Android RealPlayActivity preset callback checks application status 401 in one preset workflow and offers calibration. This is a status inside the response, distinct from an HTTP authentication error. Confirmation triggers a PUT to PTZ/Rectify with no image parameters. The Flutter bundle also contains SupportRectify and a preset calibration prompt. The [Guard Live guide](https://guardlive.org/docs/user-manual/device-configuration) separates PTZ rectification from image rotation. The app can support this on some devices. Its presence does not establish support on the PJ. |
| Direct camera | The Android activity uses channel 0 for one standalone device branch. We checked camera-local channels 0 and 1. Both PTZ capability URL forms and preset reads returned HTTP 400. Image capabilities returned success with SupportCorrectCfg=0 on both, without a mounting option. That flag has no verified mirror meaning. ONVIF GetNodes reported HomeSupported=false and listed auxiliary controls for wiper, lamp and diaphragm only. |
| Recorder | The affected channel's PTZ capabilities omitted SupportRectify. The preset query succeeded without a calibration prompt condition. This does not prove that the internal firmware has no such command. |
| Installation data | The SDK2 GetDevInstallInfo response parser reads ulHeight, ulReserve1 and ulReserve2. No named mount angle, inversion or mirror field was found in that structure. Reserved fields have unknown semantics. This is static analysis, not a successful SDK2 read from the camera. |
| Other labels | The native SDK PTZCalibrate path writes Direction to PTZ/Orientation. The Flutter app contains inverted-installation text describing a 180° image rotation, fisheye installation modes and dual-lens calibration controls. We found no evidence that these supply an independent axis correction on this unit. |

The bundle matched the previously recorded SHA-256. JADX reported two errors on the selected activity, so conclusions are limited to readable paths and the inspected native code. The temporary camera-only route was removed. Virtual Host stayed disabled and the recorder image settings matched the baseline.

[Hiseeu's HD985-P article](https://www.hiseeu.com/a/help/article/66436) suggests the clockwise 90° option already tested. The model suffix differs. Searches of IP Cam Talk, Reddit, Home Assistant Community and 4PDA yielded no reproducible HD985-PJ mounting or calibration fix. [An IP Cam Talk thread about Amcrest](https://ipcamtalk.com/threads/how-to-disable-a-ptz-tour-on-startup-on-amcrest-camera.36992/) discusses startup movement on other hardware and does not establish a mirror remedy. For a persistent reflection alone, leave motor calibration alone pending model-specific evidence.

### Direct PTZ rectification trial

21 December 2026. After confirming the affected camera's model and matching its network identity to the recorder entry, we attempted the Guard Live standalone channel 0 PTZ rectification command once through a temporary direct route. The request timed out after 10 seconds without a response. We did not repeat it. Execution remains unconfirmed.

The main and preview streams still showed an upright, horizontally reversed scene with legible text. The recorder stayed in mode 4 and the camera reported ON 90° before and after. The recording index covered the trial. An initial long replay timed out. A shorter replay starting five seconds before the request yielded 300 frames at a nominal 15 fps. Sampling every fifth frame showed no sign of a large motor sweep. This cannot exclude a small movement or an internal calibration. The temporary route was removed and Virtual Host remained disabled.

A [Hikvision owner](https://ipcamtalk.com/threads/ds-2cd2142fwd-swap-picture-left-to-righ.15458/) reported the same single-axis symptom and corrected both axes with Centre. No corresponding PJ-specific fix was verified. [Hiseeu's related HD985-P guidance](https://www.hiseeu.com/a/help/article/66436) covers rotation and a physical reset. No reset was attempted in this trial.

### Centre flip equivalent and the two numbering systems

**The intended two-axis transform is already exposed as recorder mode 3.** A Centre flip reflects both axes, equivalent to a 180° turn from the untransformed source. On the affected camera the [observed mode 3 result](#what-the-actual-recorder-exposes) only swapped the sides relative to mode 0. Mode 4 corrected the vertical axis alone. Selecting either replaces the previous mode. We found no verified additional combined setting.

| Meaning | Guard Live Android bridge index | Recorder ImageRotation |
| --- | ---: | ---: |
| Unspecified (NONE) | 0 | No corresponding value established |
| Normal | 1 | 0 |
| Vertical flip | 2 | 1 in the Android activity, absent from this channel |
| Horizontal flip | 3 | 2 in the Android activity, absent from this channel |
| Both axes | 4 | 3 |
| Clockwise 90° | 5 | 4 |
| Counterclockwise 90° | 6 | 5 in the web code, absent from this channel |

This is a semantic comparison. Do not copy the bridge index into a device command. No universal arithmetic conversion is established.

**APK evidence.** Rechecked the [same Guard Live 531 artifacts](guard-live-android.md#evidence-and-confidence). In classes2.dex, ImageConfigEnhanceInfo serializes one rotationMode index. The generated ImageConfigEnhanceRotationMode enum starts with NONE before NORMAL and names index 4 FLIP_VERTICAL_AND_HORIZONTAL. The concrete DeviceOperatorPlugin query and update methods inspected in this DEX immediately return, so that generated contract cannot establish a live request. The Flutter library contains the combined label. The [separate Android activity](#guard-live-android-cross-check) uses device values. In the ARM64 NetDEV SDK the CNetOnvif image enhancement setter delegates to CLapiManager and then CImageLAPI. That path uses one ImageRotation field. It provides no evidence of an additional mirror flag.

**Installed firmware, 21 December 2026.** Direct authenticated identity and network checks confirmed HD985-PJ V3.1.1.201 build 2024-08-12 20:19:05. Both standard and private recorder image capability reads returned 0, 3 and 4. The live recorder's ImageConfig_dd76c02.js maps 3 to HorizontalVertical and 4 to RightRotation90. The camera reported ON 90°. Media 1 offered 90 and 180 with no Mirror attribute. Media 2 returned no Rotate or Mirror option. [Prior capture](#rotation-commands-observed-on-the-camera-link) showed that mode 3 actually sent ON 180. A direct 180° test also failed to produce the intended image. The cause inside the camera remains unresolved.

**Firmware limits.** The camera's upgrade information and status reads returned HTTP 400. The recorder's channel upgrade information read did not yield usable metadata. No matching firmware image was found in the inspected APKs, workspace or public search. [Hiseeu's Y-series catalog](https://www.hiseeu.com/pages/hd-ip-camera-manual) and [image guidance](https://www.hiseeu.com/a/help/article/66436) cover the related HD985-P. The [Uniview image guide, p. 56](https://www.uniview.com/res/202212/06/20221206_1863439_Network%20Camera%20User%20Manual-V3.00_788622_168459_0.pdf#page=56) illustrates the expected operations on related hardware. None establishes PJ firmware compatibility. We examined running behavior and recorder UI code, not a camera firmware binary. No update, image write, reset or motor action was attempted during this check. Virtual Host stayed disabled and the temporary route was removed.

### Firmware export and recorder update inventory

21 December 2026 · HD985-PJ V3.1.1.201 build 2024-08-12 20:19:05. No supported way to retrieve the installed camera image was found through the direct camera services or the recorder management interface.

- Direct PoE check. GetServices advertised SystemBackup and HttpFirmwareUpgrade, while GetServiceCapabilities reported both false. GetSystemBackup returned an HTTP 400 SOAP fault without a backup. [ONVIF device service](https://www.onvif.org/yaml/wsdl-viewer2.php) describes configuration backup and firmware upload as separate operations. Neither promises a copy of installed firmware.
- The recorder's camera inventory reported the same build. The installed IPCUpdate_8886947.js uses a local file upload or a separate cloud upgrade action. The maintenance export is for configuration. We found no exposed cached package inventory or firmware export in these controls. This cannot establish whether the recorder stores an internal cache.
- Follow-up to the earlier unsuccessful metadata GET. The web client uses a channel-scoped PUT to Channels/System/UpgradeInfos for Check Update. The single-camera query returned only ID and HasNewVersion=0. No package URL or file was returned. This only describes availability through this recorder at test time. The distinct Channels/System/Upgrade operation was never called.
- The camera remained online with idle upgrade status. No firmware was installed, no backup was retained and the temporary route was removed. Virtual Host stayed off.
