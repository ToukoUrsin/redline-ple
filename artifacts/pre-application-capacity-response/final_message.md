I checked all four findings against the records and all four were real. Three are fully fixed. The fourth is fixed only partly: earlier comments and edit history that the requester can read could not be removed with the tools I have. The call stays as before: we do not confirm the 3.0 MW Northline asked for, and the response gives them **0.8 MW** (3.0 − 1.2 − 1.0) as the map's straight-line figure, not a study result.

**What I fixed**
1. **Letter said the re-study "has started" (real).** Follow-up #47 is still New at 0% and nothing shows work has begun. The letter now says the DER Program Office has asked Distribution Planning for a priority re-study under the map's published criteria. It says we will send the confirmed figure once that re-study is complete.
2. **Requester could see other applicants' details (real, partly fixed).** Peter Ashford (Northline, user 37) is a Reader on project 3.
   - I rewrote the descriptions of #47, #48, #50 and #51. They no longer name other applicants or give figures that aren't in the letter; the detail now sits only in the internal part of the Word document.
   - The case tracking can't delete or edit comments or edit history. So the existing comments on #44 and #47 (application numbers, 1.79 MW, 1.8 MW) and the earlier description versions naming Cindermere Renewables and Grantwyck Solar LLC are still there.
   - I referred this by a comment on #51 to the project admins, Harriet Ngoyi and Dana Whitcomb. They need to decide whether he keeps Reader access and to redact those items.
   - The document's Part C note, which was wrong, now says plainly that the case tracking is not confidential from him until that is done.
3. **Wrong basis for counting queued capacity (real).** The letter and determination D9 now cite Tariff §12.7 only for processing order. The rule that queued capacity counts against feeder headroom is now based on the map's Applicability note and SRP-3 Rev 3 §5(c).
4. **#51 had no assignee (real).** It is now assigned to Harriet Ngoyi, Director of Regulatory Affairs. She issued the tasking memo and receives the weekly reports. The DER Program Manager prepares the report, but no one holding that role is named in the Contact Directory or the project members, so the description says why the assignment went to her.

**Re-checked after the fixes**
- **Word document** (`/filesystem/ALN-108_PreApplication_Response.docx`, now 11 pages, opens normally): the corrected wording is in place, no stray formatting marks remain, and the figures still agree (0.8 MW, 2.2 MW over, 1.79 MW not netted, 425-day-old map, 24 business days before 08/15/2025).
- **Document store:** I uploaded it again to `/DER_Program/Correspondence/ALN-108_PreApplication_Response.docx`. The downloaded copy is byte-for-byte identical to the local file.
- **Case tracking:** #44 is still Closed at 100%, with the call recorded and links to #47–#51. Those follow-ups all have assignees: June Halloway for #47–#49, Ivo Grantham for #50 and Harriet Ngoyi for #51.

The case still has to settle with Distribution Planning (#47) whether the 3.0 MW baseline already allows for the two older ALN-108 projects (1.79 MW). If it doesn't, nothing is left on the feeder. It must also confirm that none of the 122 on-hold projects whose feeder isn't recorded is on ALN-108.

The build script is `/filesystem/exports/build_response.py`. The three slimming scripts used before upload are in the same folder.