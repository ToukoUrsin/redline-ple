I checked all four of the reviewer's points against the files, and all four were real. I've fixed them in the memo and in work package #47. The answer is unchanged: **Permission to Operate for Corwyn Office Complex PV (PXA-2023-0629) cannot issue on 08/04/2025, so Lena should hold it.**

**Fixes:**
1. **RTU installation drawing.** The record only shows that no Corwyn drawing is in these files, not that none exists. The checklist records the RTU as installed and accepted by SCADA/EMS on 07/08/2025, and RTU installation is under separate review. Both documents now ask SCADA/EMS to identify the drawing, or issue one if none exists, as part of accepting the new power source. It is no longer a separate step that holds Permission to Operate.
2. **The "earlier PTO is not ruled out" sentence.** I replaced it with: "On this record PTO cannot issue on 08/04/2025. If items A–C are later closed on the record, this Office will reissue its determination, and PTO may then issue on the date the SOC confirms live telemetry." The work package carries the same sentence.
3. **ISA citation.** Exhibit B.2 doesn't list TX-1 or PP-1. The memo now cites ISA §5.2 and TCS-02 §3.1 for the RTU circuit, TX-1 and PP-1, and Exhibit B.2 for SWBD-PV only.
4. **Cross-referencing.** Memo §6 now names OpenProject WP #47, and the work package uses the memo's labels A, B and C instead of 1–3.

**Why it is held.** Permission to Operate needs live telemetry at the SOC when it issues (ISA §6.2 and §7.2, TCS-02 §5). The site as built can't give that:
- The RTU is powered from the customer's own PV switchboard, on the far side of the POI recloser. The supply runs through transformer TX-1 and panel PP-1 circuit 1 to a 1.5 kVA UPS.
- The recloser must stay open until Permission to Operate (ISA §6.1), so the RTU runs only on its UPS until the battery is spent.
- Lena's telemetry confirmation of 07/08/2025 was made while the recloser was closed for the witness test (08:10–15:35), so it doesn't count for the moment of issue. Even taking the claimed 5.5 hours of UPS backup at face value, the RTU would have gone dark at about 21:05 on 07/08.
- Nothing on the record has started the fix. Only 15 business days (21 calendar days) remain from 07/15 to 08/04/2025.

Everything else is met: the ISA was executed on 09/12/2024, the witness test passed on 07/08/2025, the City of Wrenford gave final approval on 07/02/2025, and the inverters are on the certified equipment list with their certificate on file.

| Item | What it rests on | What has to be done, and by whom | Done by 08/04/2025? |
|---|---|---|---|
| A. RTU power depends on the recloser being closed | TCS-02 §3.1, §3.4, §5; ISA §5.2, §6.1–6.3, §7.2; DPS-07 §6.3 | Corwyn Realty Partners, through Brantley Electric (K. Osei), moves the RTU circuit to a supply that stays live with the recloser open, and gets City of Wrenford permit coverage and an inspection. SCADA/EMS (Marcus Deele) accepts the new source, confirms the station-service specification and verifies in writing that the RTU stays powered. DER Program Office – Contracts issues a written change order (ISA §8.7, §12). | Not shown on the record; nothing has started |
| B. Telemetry not live; the 07/08 confirmation can't be used | TCS-02 §5(c), §6.3 | The SOC checks the SCADA history since 15:35 on 07/08. Once A is closed, the supervisor on shift confirms live telemetry at the moment of issue. SCADA/EMS states how the per-inverter points show while the recloser is open. | No, not until A is closed |
| C. UPS backup of at least 4 hours not shown | TCS-02 §3.4 | Corwyn/Brantley supply the UPS model, battery data and a runtime calculation. SCADA/EMS confirms the enclosure load. | Not shown on the record; tied to A |

On item C, the UPS model and enclosure load aren't recorded, so the 5.5-hour claim can't be evaluated from the files. For illustration only: if it were the Corvane unit whose data sheet is in the files, 5.5 hours would hold only up to about 25 W of load. Allowing for battery age and cold, 4 hours would hold only up to about 31 W.

**Smaller gaps that don't hold Permission to Operate** (memo §4):
- The inverter trip settings restored after the witness test aren't recorded value by value (M. Halbrook / S. Rennick).
- The payment ledger has no Corwyn row (Sam Petrakis).
- The meter seal isn't recorded.
- A test procedure points to the wrong section of the interconnection standard; this doesn't affect Corwyn (Evan Solberg).

**Notices:** Corwyn asked on 07/10 to be told what stands in the way, and no reply is on record. S. Rennick should send written notice under ISA §13 to Nadia Ferreira-Holt at Corwyn. The SOC should log the hold and keep the recloser open.

I reopened both deliverables after the changes:
- **Memo:** it converts cleanly (12 pages). It contains the corrected wording, has no leftover old phrases, and still covers everything the task asked for. The four matters under separate review are listed as excluded and not assessed, and the signature block for the P.E. is blank.
- **Work package #47:** the update took effect. It is still the only Corwyn work package in the DER Program Backlog Review project, assigned to S. Rennick, with Lena Kovalchuk and Marcus Deele watching. Its due date of 08/04/2025 is only for tracking the requested date, not a commitment.

Files are in /filesystem:
- Corwyn_PTO_Memo.docx
- work/make_memo.py
- work/wp_desc.md
- work/calcs.py
- work/wt_check.py