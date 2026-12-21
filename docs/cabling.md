# Installer worksheet and long-cable decision

## Reading PoE power on the recorder

On the YNVR-P-8-8MP, open **Configuración → Mantenimiento → Red → Estado puerto de red**. The web client refreshes roughly every five seconds. Read the printed socket numbers. The top row shows even ports and the lower row shows odd ports.

In one daytime sample the six cameras drew **9.81 W** from a **75 W** budget, leaving **65.19 W**. Port 8 drew **1.72 W**, comparable to the other cameras despite intermittent video loss. This sample shows spare recorder capacity at that moment. It cannot exclude a brief power interruption or cable loss.

| Source | Meaning |
|---|---|
| Channel detail, `PoEStatus` | Raw status code. A value of 1 was observed even during recording gaps. |
| Authenticated web command 187, `u32TotalPower` and `u32IdlePower` | Budget and remaining power in mW. Subtract remaining from budget to get total draw. |
| `astNnetPortList` entries | Add one to `u32PortIndex` for the socket number. Divide `u32PowerValue` by 1,000 for W. Check `bHasPower` before interpreting a zero. |

The [HA integration](https://github.com/felixalguzman/ha-hiseeu-nvr#poe-power-14) samples this read-only status every 20 seconds. Compare port power with recording bitrate, playback gaps and camera availability. The response exposed no voltage or current measurements. To measure voltage drop, compare the source and camera ends under the same load with a suitable inline PoE tester. Test again with night lighting active. A steady wattage graph cannot rule out shorter dips or Ethernet errors.


## What changes when the cable is longer?

The kit length is a packaging choice. A longer compliant run can work. For standard copper Ethernet use **100 m (328 ft) total channel**, normally up to 90 m (295 ft) of permanent cable plus up to 10 m (33 ft) of patch cords. Count service loops, cords and any connected segments. Long stranded patch cords, small conductors, hot roof spaces and cable bundles reduce headroom. Measure actual length. A compliant 65 m link can outperform a poorly joined 15 m link. No reliable length measurement exists yet for the tested site. [Fluke cabling limits](https://www.flukenetworks.com/blog/cabling-chronicles/top-10-cable-testing-mistakes) · [PoE installation guide](https://www.flukenetworks.com/edocs/poe-installation-guide)

Two failure mechanisms matter. Signal attenuation, reflections and crosstalk increase with poor terminations or excessive length. Copper resistance also causes voltage drop. For a simplified DC example using **effective loop resistance** of the complete energized path, 0.30 A × 8 Ω = 2.4 V lost and 0.30² × 8 = 0.72 W dissipated. Double that resistance and both losses double at the same current. These are illustrations, not readings from a real camera. Account for conductors in parallel and the actual PoE type. Measure at the device end under load. A lightly loaded daytime test can miss the transition when night lighting turns on. [Fluke resistance and pair imbalance](https://www.flukenetworks.com/content/white-paper-dc-resistance-unbalance-testing-easy-low-cost-insurance-your-poe-systems)

Use solid bare-copper Cat5e or Cat6 for fixed runs, matching contacts for the conductor type and gauge, and factory patch leads at equipment. Prefer a single outdoor-rated run where exposed. Avoid copper-clad aluminum, taped splices, loose RJ45 plugs and excess untwist. If a junction is unavoidable, use an appropriately rated termination in a protected enclosure with strain relief. Protect the camera pigtail from water with a proper gland and drip loop. Have the installer handle overhead work, outdoor grounding, surge protection and paths between buildings. For a run over the channel limit, use a supported intermediate powered switch, a rated extension system with documented power loss, or fiber and local power. Confirm the exact port’s PoE standard before attaching a third-party injector or tester. A long-reach setting can trade link speed for reach. The earlier Channel 8 reading had long-haul mode off. Hiseeu has not confirmed its supported distance on this build.

## Run these tests in order

**Photograph the jack layout and assign stable cable labels first.** Export important clips. Record the start/end of intentional outages. Disconnect power to the particular run before reterminating. Use an unused, verified compatible port as a control and keep the other working cameras operational. Plug-and-play binding may create another channel. Verify the scene after each step.

| Test | Change only this | If the fault persists |
|---|---|---|
| A. Baseline | No intervention. Capture 15 minutes by day and through a lighting change. | Save channel, link and playback data below. |
| B. Short lead | Same affected camera and original NVR jack, 1–3 m known-good copper lead beside recorder. | Installed run becomes less likely. Move to C. If clean, focus on the run and both ends. |
| C. Port | Same camera and short lead on a known-good spare PoE jack. | Try a known-good comparable camera in that same setup. Failure following the affected camera suggests its pigtail, electronics or firmware. |
| D. Installed run | A known-good comparable camera on the suspect run using a verified port. | If it also fails, replace or professionally reterminate and certify the run. If both cameras fail only on one jack, retire that jack and test the power source. |
| E. Client load | Once native playback is stable, open HA, Apple Home, Guard Live and then the grid separately. | If only client viewing degrades, count sessions, WAN upload and transcode load. If recording fails too, retain logs for support. |

For each step record at least 15 minutes, then run the winning arrangement for 24 h including darkness and daylight. If a camera cannot be safely removed, a temporary known-good full-length cable to the mounted camera is the next useful comparison.

## Instruments and pass criteria

| Instrument | What to ask for | Interpretation |
|---|---|---|
| Numbered remote or toner rated for the circuit | Identify the cable and physical jack with PoE isolated where required. | Compare to the on-screen scene, not the old channel name. |
| Wiremap and length tester | Test all eight conductors, reversals, opens, shorts, split pairs and length per pair. Ask for the fault distance from both ends using the correct propagation setting. | A basic eight-light continuity test can pass split pairs. Distance near the end suggests a plug or pigtail. |
| Certifier | Save Cat5e/Cat6 results with correct channel, permanent-link or direct-attach MPTL adapters. Include insertion loss, NEXT, return loss, resistance and resistance imbalance where supported. | A marked PASS for the actual link topology is stronger than continuity. |
| Loaded PoE tester | Measure available class, voltage, delivered W and minimum voltage at far end at the expected load. Capture day/night draw and compare all six loads with the recorder’s actual PoE budget. | Verify against the exact camera and power source specs. The adapter label includes recorder and HDD consumption. |
| Managed PoE switch or installer test set | Compare negotiated speed/duplex, link flaps, CRC/FCS, drops, PoE overloads, current and port resets before and after. | Look for counters increasing during a fault. 100 Mb/s full duplex can be normal. A growing FCS count is a link clue. |
| NVR and playback client | Record status, actual bitrate, first-frame time, decodable frames, longest freeze, index coverage, playback timestamps and export results. | A snapshot can be cached. Require advancing video and saved footage. |

Sources and tool capabilities include [Fluke tester comparison](https://www.flukenetworks.com/content/copper-cable-testers-selection-guide), [NetAlly loaded PoE testing](https://www.netally.com/wp-content/uploads/2020/01/LinkRunner_AT_UM_English.pdf#page=16) and [Cisco interface troubleshooting](https://www.cisco.com/c/en/us/support/docs/switches/catalyst-6500-series-switches/12027-53.html).

**Proposed acceptance targets for the tested site.** Require all six correct scenes and 24/7 plans, zero unexpected offline transitions, no recurring CRC growth, no unexplained timestamp jumps in spot checks, zero verified gaps over 10 seconds, and at least 99.9% indexed coverage per camera over a full day. This permits about 86 seconds of total index discrepancy and is a diagnostic target, not a recording guarantee. Investigate every repeated gap pattern even if aggregate coverage passes. Compare to the good peers. For a 60 s sample at 15 fps expect about 900 frames after startup. Count elapsed time after first video and inspect timing, since a decoder can output a burst after a stall.

**Measurement notes for the technician**

- A wired laptop ping to the NVR tests its LAN uplink. It cannot isolate the internal PoE cable. Use a tester on the camera run or a temporary managed port to do that. Never send PoE into an incompatible network adapter. Compare a known-good camera during the same test.
- To test a detached cable with two compatible powered endpoints and PoE isolated, run `iperf3 -s` on one test host, then `iperf3 -c TEST_HOST_IP -t 60` and `iperf3 -c TEST_HOST_IP -t 60 -R` from the other. Record throughput and retransmissions. Keep saturation testing off the production recorder. This tests data only. Repeat the power test separately. [iPerf manual](https://software.es.net/iperf/invoking.html)
- Save before and after values for each port. Test the spare cable and spare port with the same camera settings. A bargain tester alone cannot clear a suspicious joint.
- If independently powered cameras on the household LAN need investigation, confirm the Deco operating mode, wired backhaul topology, switch model and upstream link. A client list may omit an unmanaged switch. A powered switch’s link LEDs alone cannot establish VLANs, management support or forwarding capacity. [TP-Link backhaul guidance](https://service-provider.tp-link.com/faq/438/)
