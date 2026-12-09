I checked the saved memo and work package #47 against the checklist. Everything required is in them, the numbers match my calculations and each other, and the work package saved correctly. I changed nothing at this stage. Earlier I had added the work-package number (#47) to the memo and rebuilt it.

**The answer to Lena is no: Permission to Operate cannot issue on 08/04/2025 on the record as it stands at 07/14/2025. The memo tells her to hold.**

**What stands in the way:** the condition that telemetry be live at the System Operations Center is not met (ISA §6.2 and §7.2, TCS-02 §5).
1. **The RTU's power depends on the POI recloser being closed.** Corwyn powers the Company's RTU from its own PV switchboard, which is live only when the POI recloser is closed. ISA §6.1 keeps the recloser open until Permission to Operate, so the RTU is on its backup battery (UPS) or dead at the moment of issue. The inverters' data points fail the same way, because the inverters are powered from their own output. The recloser was last closed 08:10–15:35 on 07/08/2025. On the record's own 5.5 h battery figure, the RTU would have gone dark by about 21:05 that day.
2. **The 5.5 h battery runtime isn't supported.** Nothing on file gives the UPS model, the load on it or a runtime calculation, and there is no RTU installation drawing for Corwyn. So TCS-02 §3.4's 4-hour minimum can't be checked. The only comparable figures are from Prairie Corridor's drawing and UPS data sheet. On those, 5.5 h needs about 25 W of load. With the RTU and modem drawing about 50 W, the sheet gives 3.88 h, and about 2.3 h at 110 W with the heater.
3. **The only SOC confirmation is out of date.** Lena's confirmation of 07/08/2025 was given during the witness test with the recloser closed, two days before Corwyn's 07/10/2025 request. TCS-02 §5 requires valid points at the moment of issue.

**Who has to do what:**
- **Corwyn Realty Partners, through its contractor Brantley Electric:**
  - Re-feed the RTU's circuit from a source that doesn't depend on the recloser. The office building panel LP-2 is one option.
  - Get a permit revision and inspection from the City of Wrenford for that change.
  - Supply the UPS model and a battery calculation showing at least 4 hours.
- **SCADA/EMS Engineering (Marcus Deele):** put an RTU installation drawing for Corwyn on file and accept the new supply and the battery calculation in writing.
- **DER Program Office Commissioning (S. Rennick):** give Corwyn written notice of the hold under ISA §13. There is no Corwyn email address on the record, so this needs certified mail or hand delivery.
- **The reviewing engineer:** reissue the determination once that work is closed on the record.
- **Lena:** give a fresh live-telemetry confirmation at the moment of issue.

**Can it be done before 08/04/2025?** There are 14 business days from 07/15 to 08/01 (21 calendar days to 08/04). It is possible only if the work starts at once and the City can inspect in time. Nothing on the record shows it has started, so the memo does not support the date.

**Met and not in the way:**
- **Witness test:** all 40 trip-time points pass, closest 299.7 s against a 300 s limit. Anti-islanding was tested at 608 kW.
- **City approval:** final approval given 07/02/2025.
- **Inverter listing:** on the current certified equipment list.
- **Manufacturer's certificate:** on file.
- **Revenue meter:** tested 07/08/2025.

No further ruling or waiver is needed on these. The four matters under separate review are named and left out.

**Work package #47** is in the DER Program Backlog Review project, assigned to S. Rennick with High priority and dates 07/14 to 08/01/2025. It records the hold, its basis, and each action with its owner, including what Corwyn has to settle.

Files are in /filesystem:
- Corwyn_PTO_Memo.docx
- build_memo.py (the script that generates the memo)