**Site:** Corwyn Office Complex PV, PXA-2023-0629. Customer: Corwyn Realty Partners. Feeder ALN-072. 700 kW ac. ISA-Corwyn-Office-Complex, executed 09/12/2024.
**Request:** Corwyn Realty Partners (Nadia Ferreira-Holt, Director of Property Operations) asked on 07/10/2025 for Permission to Operate (PTO) from **08/04/2025**.
**Record as of:** 07/14/2025. **Memo:** /filesystem/Corwyn_PTO_Memo.docx (DPO-PTO-0629-01 Rev 0). The items below carry the memo's labels A, B and C. The memo goes to Lena Kovalchuk, SOC, for signature by the DER Program Office reviewing engineer (P.E.).

## Determination
**PTO cannot issue on 08/04/2025. HOLD.**

The ISA §6.2 and §7.2 telemetry condition and TCS-02 §5 are **not met**. As the site is built, they cannot be met at the moment PTO would issue:

- The station service for the utility RTU (PP-1 circuit 1, through a 1.5 kVA UPS) is fed as follows: TX-1 ← a 40 A breaker in SWBD-PV ← T-1/PSW-1 ← the customer's 13.2 kV conductors ← the **POI recloser**.
- ISA §6.1 requires the recloser to stay open before PTO, except during the witness test.
- So with the recloser open, the RTU runs on its UPS only. It goes dark once the battery is spent.
- The SOC's telemetry confirmation of 07/08/2025 was made while the recloser was closed for the witness test (08:10–15:35). It cannot stand for the moment of issue under TCS-02 §5(c).

The corrective work has not been started on the record. 15 business days (21 calendar days) remain from 07/15 to 08/04/2025. Nothing on the record shows the work can be finished by then.

PTO issues only when both of these are in place:
1. a new written determination from the DER Program Office that items A–C below are closed; and
2. the SOC Shift Supervisor on shift confirms live telemetry under TCS-02 §5 at the moment of issue.

These conditions are **met**, and no further ruling or waiver is needed on them:
- ISA executed (09/12/2024).
- Witness test WT-0629-01: held 07/08/2025, all points passed, signed by M. Halbrook, P.E.
- City of Wrenford final approval under WEP-25-0317: 07/02/2025, no corrections.
- VX-140C listed on CEL-2025-Q2, Inverters tab, row 18.
- Certificate of conformance VX-CC-25-0522 on file.
- RM-0629 set and tested 07/08/2025.

## Items to settle before PTO, and who settles them

**A. RTU station service is fed from the PV system behind the POI recloser.**
- Basis: TCS-02 §3.1, §3.4, §5; ISA §4.1, §5.2, §6.1–6.3, §7.2; DPS-07 §6.3.
- **Corwyn Realty Partners, through Brantley Electric Company (K. Osei; holder of permit WEP-25-0317):** re-feed the RTU branch circuit from a source that stays energized while the POI recloser is open. The office-building panel LP-2, which already feeds DAS-1, is one option on the record, subject to SCADA/EMS acceptance. Submit the design.
- **Brantley, for Corwyn:** get City of Wrenford permit coverage and a passed inspection for the changed circuit (Dept. of Inspections, Dolores Achebe).
- **SCADA/EMS Engineering (Marcus Deele):** accept the new source. As part of that, identify the site-specific RTU installation drawing (or issue one if none exists) and confirm its station-service specification (TCS-02 §3.1). No such drawing for Corwyn is in these files, so the as-built circuit could not be checked against it here. This is a request for information tied to accepting the new source, not a separate step that holds PTO; the RTU installation itself is under separate review. Then verify in writing that the RTU stays powered with the recloser open.
- **DER Program Office – Contracts, with Corwyn:** execute a written change order under ISA §8.7 and §12.1–12.2. Capacity and POI do not change, so the DIS-01 §7 withdrawal path does not apply.
- Can this be done before 08/04/2025? **Not shown on the record.** Nothing has been started.

**B. Telemetry is not live, and the 07/08/2025 SOC confirmation cannot be used for issue.**
- Basis: TCS-02 §5(a)–(c), §6.1, §6.3; ISA §6.2.
- **SOC Shift Supervisor (Lena Kovalchuk, or the supervisor on shift):** do not carry forward the 07/08 confirmation. Check the SCADA history now for the Corwyn RTU's heartbeat and point quality since 15:35 on 07/08. After item A is closed, confirm that the points are valid at the moment of issue.
- **SCADA/EMS (Marcus Deele):** state in writing how the per-inverter points will present while the recloser is open. They arrive over COM-RTU from the inverters' RS-485 port 2. The VX-140C takes its control power from its own ac output terminals, so those points also go dark when the recloser opens. This is a point-configuration question and sits within SCADA/EMS's own review.
- Can this be done before 08/04/2025? **No, not until item A is closed.**

**C. UPS ride-through (at least 4 h, TCS-02 §3.4) is not shown.**
- The schedule claims "5.5 h at the RTU load", but the UPS make and model, the battery and the enclosure load are not recorded anywhere.
- If the UPS is a Corvane OL-1500R, its data sheet gives 5.5 h only at about 25 W or less. With the 20 % derate, it gives 4 h only at about 31 W or less. This **cannot be evaluated** from the files.
- **Corwyn/Brantley:** submit the UPS make, model and battery data, and a runtime calculation at the enclosure load including the derate.
- **SCADA/EMS (Marcus Deele):** give the RTU, modem and heater loads, and accept the basis in writing.
- Can this be done before 08/04/2025? **Not shown on the record.** It is tied to item A.

## Record completion (does not hold PTO on its own)
- **M. Halbrook, P.E. / S. Rennick (Commissioning):** WT-0629-01 item 10 says "trip settings restored", but the restored trip values are not recorded value by value. Append a VX-Service settings readout for INV-C1–C5 to the commissioning record before the closure determination. This does not reopen the witness test.
- **Sam Petrakis (Finance):** the construction work-order payment ledger has no PXA-2023-0629 row. Confirm the CWO invoice and payment status for the file (ISA §10.1). Payment is not an ISA §6.2 PTO condition.
- **Alleniom Metering:** the record does not show RM-0629 as sealed (ISA §7.1). Confirm the seal.
- **Evan Solberg (Standards Engineering):** ENG-PRC-014 §4.2 cites "ride-through verifications specified in DIS-01 Rev 4 §6", but DIS-01 §6 has no such content. Correct the cross-reference. This has no effect on this site.

## Notices
- **Commissioning (S. Rennick):** Corwyn asked to be told what stands in the way. No reply is on record as of 07/14/2025. Send written notice under ISA §13.1 and §13.3 to Nadia Ferreira-Holt, Corwyn Realty Partners, 2400 Corwyn Parkway, Wrenford, (612) 555-0827. State that 08/04/2025 cannot be confirmed and list Corwyn's actions (items A and C).
- **SOC:** enter the hold on the SOC PTO-Hold Log (DER-EQP-SOC-PTOH). Keep the POI recloser open (ISA §6.1). Corwyn's ISA has no pre-PTO backfeed term.

## Not covered here (under separate review)
- RTU and POI recloser installation, configuration and commissioning tests: SCADA/EMS Engineering and Distribution Protection Engineering.
- POI recloser settings and the protection coordination study: Distribution Protection Engineering.
- Queue position: Meera Vellanki.
- System impact study and its conditions: Ivo Grantham, DER Planning Group.

On this record PTO cannot issue on 08/04/2025. If items A–C are later closed on the record, the DER Program Office will reissue its determination, and PTO may then issue on the date the SOC confirms live telemetry.

*Due date = Corwyn's requested PTO date, kept for tracking. It is not a committed date.*
