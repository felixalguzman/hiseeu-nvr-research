# Draft to Hiseeu technical support

Use the contact in [Hiseeu’s support article](https://www.hiseeu.com/a/help/article/66436). The public [Y-series download page](https://www.hiseeu.com/pages/hd-ip-camera-manual) lists related HD985-P material. The exact PJ revision needs confirmation. This draft has not been sent.

> We have a YNVR-P-8-8MP running NVR-B3610.33.49.C39618T.251017 with HD985-PJ cameras reporting V3.1.1.201 build 2024-08-12 20:19:05. Please confirm current supported firmware for each exact hardware revision, where to find board revision labels, update order, verification hashes, recovery instructions and end-of-support dates.
>
> The video source advertises 2592 × 1944, but the main encoder and original playback decode at 2304 × 1296 H.265 15 fps. Which native sensor and encoder combinations are supported? Can main and substream codecs be set independently? How can we set mirror and rotation before timestamp overlay?
>
> The [rotation comparison](hd985-forum-leads.md) shows that the Android client and recorder web client map 3 to 180° and 4 to 90° CW. Relative to normal, the affected camera instead produced a horizontal reflection for 3 and a vertical reflection for 4. Its channel advertises only 0, 3 and 4. Two [camera-link captures](hd985-forum-leads.md#rotation-commands-observed-on-the-camera-link) showed ONVIF Rotate ON with Degree 180 and 90 respectively, without a Mirror flag. Does this PJ build interpret these angles as single-axis flips? Is there a known loss of mounting orientation after a reconnect or encoder update? What does the Image page Default command (ImageParamReset type 0) reset, including any stream, exposure, night mode or persistent orientation values?
>
> On V3.1.1.201 build 2024-08-12 20:19:05, recorder mode 3 (HorizontalVertical) sends ONVIF ON 180° but changes only left and right relative to mode 0. Mode 4 changes only top and bottom. Does this build have a known angle mapping issue? Please identify the exact supported combined flip or corrected firmware and rollback procedure for the PJ. [Evidence and numbering](hd985-forum-leads.md#centre-flip-equivalent-and-the-two-numbering-systems).

> Does the HD985-PJ store a sensor mounting orientation separately from ImageRotation? Does PTZ rectification affect the optical image axes or only motor positioning and preset accuracy? [Our mounting checks](hd985-forum-leads.md#mounting-and-calibration-check) found no advertised rectification flag. Please confirm whether this build supports a read-only mounting check.

> [Direct camera reads](hd985-forum-leads.md#native-image-controls-over-the-poe-network) show PTZ EFlip and Reverse capability flags, but no independent media mirror option. The native image capabilities request succeeds while Image/Enhance returns HTTP 400. Which camera-side control on this firmware can reflect the scene horizontally while retaining the current vertical correction and readable overlays? Please specify the supported readback and restore procedure.

> The camera acknowledged an ONVIF 180° rotation but the recording remained upside down. Which setting combines both flips before the overlay? Does this build implement camera-only ONVIF `SetSystemFactoryDefault`? Which image, network and account settings survive a soft reset? How should we back up and reconnect the camera when `GetServices` and `GetServiceCapabilities` disagree about `SystemBackup`?
>
> Please decode status 51464 when enabling intrusion or line crossing on two further channels. Four other channels have produced pedestrian tags. What are the recorder and camera-side VCA limits, target classifications, polygon limits, role requirements and event-push options? Is Alarm Service compatible with Guard Live cloud operation?
>
> Please provide the per-port and combined PoE budget, supported cable length at each speed, meaning of PoE and disconnect reason codes, availability of link counters or cable diagnostics, and how to distinguish a video timeout from a disk write failure. Does the firmware support SMART export or a read-only disk self-test? Can searches omit footage that still plays by timestamp?
>
> Are the fixes addressed in Uniview CVE-2024-3850 and USRC-202611-01 relevant or backported to this custom branch? Please confirm the secure remote client, minimum supported versions, available encrypted management and media modes, and cloud endpoints needed for restricted outbound access.
