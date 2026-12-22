# -*- coding: utf-8 -*-
"""EPA Section 608 technician certification practice bank (English master).

Original questions written by ConstructionExam.org from public sources; not actual or recalled exam items.
Fields: id, p, t (area: 1 Core, 2 Type I, 3 Type II, 4 Type III), q, o (option 0 correct; pages shuffle), e, r, v.
Facts checked 2026-12-14 against eCFR 40 CFR 82 Subpart F (82.152, .154, .155, .156, .157, .161, App. D),
40 CFR 84 Subpart C (84.106, .108, .112), EPA Section 608 pages (test topics, certification, service practices),
the 2024 IMC (machinery rooms) and the ESCO Institute 608 preparatory manual for field practice.
Field-practice items (not a federal rule) say so in the explanation.
"""
# Real test: Core + Type I/II/III sections of 25 questions each; 70% to pass (18 of 25). Universal = Core + all three types.
# Time limits are set by each certifying organization, not by EPA; practice clock below is our own choice.
OUTLINE = {
    "core": {"1": 25}, "t1": {"2": 25}, "t2": {"3": 25}, "t3": {"4": 25},
    "uni": {"1": 25, "2": 25, "3": 25, "4": 25},
}
MOCK = {
    "core": {"n": 25, "min": 30, "areas": ["1"]},
    "t1": {"n": 25, "min": 30, "areas": ["2"]},
    "t2": {"n": 25, "min": 30, "areas": ["3"]},
    "t3": {"n": 25, "min": 30, "areas": ["4"]},
    "uni": {"n": 100, "min": 120, "areas": ["1", "2", "3", "4"]},
}

Q = []
def k(id, t, q, o, e, r, v="v"):
    assert len(o) == 4 and len(set(o)) == 4, id
    Q.append(dict(id=id, p="k", t=t, q=q, o=o, e=e, r=r, v=v))

R82 = "40 CFR 82"
# ───────────────────────── 1 CORE ─────────────────────────
k("EC01", 1, "In which layer of the atmosphere is the ozone layer that protects the earth from ultraviolet (UV) radiation?",
  ["Stratosphere", "Troposphere", "Mesosphere", "Ionosphere"],
  "The protective ozone layer is in the stratosphere, roughly 6 to 30 miles up. Ozone near the ground (troposphere) is smog, not protection.", "EPA test topics: ozone depletion")
k("EC02", 1, "Which element in CFC and HCFC refrigerants destroys stratospheric ozone?",
  ["Chlorine", "Fluorine", "Hydrogen", "Carbon"],
  "Sunlight breaks the refrigerant molecule and frees a chlorine atom. One chlorine atom can destroy many thousands of ozone molecules.", "EPA test topics: ozone depletion")
k("EC03", 1, "Which refrigerant type contains chlorine but also contains hydrogen, so it breaks down sooner and has a LOWER ozone depletion potential than a CFC?",
  ["HCFC", "CFC", "HFC", "Hydrocarbon (HC)"],
  "HCFCs (such as R-22) contain hydrogen, chlorine, fluorine and carbon. Their ODP is about 0.01 to 0.1, compared with about 1 for CFC-11 and CFC-12. HFCs contain no chlorine, so their ODP is 0.", "EPA test topics: ODP table")
k("EC04", 1, "R-22 is an example of which kind of refrigerant?",
  ["HCFC", "CFC", "HFC", "HFO"],
  "R-22 (HCFC-22) is an HCFC. R-12 and R-11 are CFCs; R-134a and R-410A are HFCs.", "EPA test topics: refrigerant identification")
k("EC05", 1, "What is the ozone depletion potential (ODP) of an HFC refrigerant such as R-134a or R-410A?",
  ["0", "0.05", "1", "10"],
  "HFCs contain no chlorine or bromine, so their ODP is 0. They are still regulated: venting them is illegal and they have a high global warming potential.", "EPA test topics: ODP table; 40 CFR 82.154")
k("EC06", 1, "Which of these has the HIGHEST ozone depletion potential?",
  ["CFC-12", "HCFC-22", "HFC-134a", "HFC-32"],
  "CFC-12 has an ODP of 1. HCFC-22 is about 0.05, and HFCs are 0.", "EPA test topics: ODP table")
k("EC07", 1, "The Montreal Protocol is:",
  ["An international agreement to phase out ozone-depleting substances", "The federal law that created EPA technician certification", "An ASHRAE safety standard for machinery rooms", "A DOT rule for shipping refrigerant cylinders"],
  "The Montreal Protocol is the international treaty that phases out the production of ozone-depleting substances. In the U.S., Title VI of the Clean Air Act carries it out; Section 608 of that Act is the basis of technician certification.", "EPA test topics: Clean Air Act and Montreal Protocol")
k("EC08", 1, "Under Section 608 of the Clean Air Act, it is illegal to:",
  ["Knowingly vent refrigerant while servicing, repairing or disposing of an appliance", "Recover refrigerant into a DOT-approved cylinder", "Return recovered refrigerant to the same customer's equipment", "Use a certified recovery machine made after 1993"],
  "Section 608 and 40 CFR 82.154(a) prohibit knowingly venting or releasing CFC, HCFC, HFC and other non-exempt refrigerants during maintenance, service, repair or disposal.", "40 CFR 82.154(a)")
k("EC09", 1, "A \"de minimis\" release is:",
  ["A small release that happens while recovering refrigerant properly with certified equipment", "Any release of less than 1 pound", "A release made by an apprentice", "A release from a small appliance"],
  "Small releases that occur during good-faith recovery, following the required practices and using certified equipment and technicians, are not violations (82.154(a)(2)). There is no pound limit that makes venting legal.", "40 CFR 82.154(a)(2)")
k("EC10", 1, "Which of these may be released to the air without violating the venting prohibition?",
  ["Nitrogen used to pressure-test a system", "R-410A left in a hose", "R-22 used as a trace gas for leak testing", "R-134a from a cylinder heel"],
  "Nitrogen, carbon dioxide and water are exempt from the venting prohibition. HCFC or HFC used as a trace gas, or left in hoses or cylinders, must not be vented.", "40 CFR 82.154(a)(1)")
k("EC11", 1, "Who may buy a cylinder of R-410A refrigerant for servicing equipment?",
  ["A certified technician, or an employer that shows proof it employs one", "Anyone over 18", "Any licensed contractor, certified or not", "Only an EPA-certified reclaimer"],
  "Refrigerant (including HFCs since 2018) may be sold only to certified technicians or to buyers who employ them and show proof, with a few exceptions such as sales for resale. Small MVAC cans of 2 lb or less are a separate exception.", "40 CFR 82.154(c)")
k("EC12", 1, "To \"recover\" refrigerant means to:",
  ["Remove it in any condition from an appliance and store it in an outside container", "Clean it with oil separators and filter-driers for reuse", "Process it to new-product purity and confirm by chemical analysis", "Release it slowly through a filter"],
  "Recover = remove and store, without necessarily testing or processing. Recycle = clean for reuse (oil separation, filter-driers). Reclaim = process to AHRI 700 purity and verify by analysis.", "40 CFR 82.152 (recover)")
k("EC13", 1, "To \"reclaim\" refrigerant means to:",
  ["Reprocess it to the purity standard based on AHRI 700 and verify it by chemical analysis", "Pass it through filter-driers on the job site", "Store it in a gray and yellow cylinder", "Pump it into the system receiver"],
  "Reclaiming brings refrigerant to the Appendix A specifications (based on AHRI Standard 700-2016) and verifies each batch by the required analysis. Only EPA-certified reclaimers may do this.", "40 CFR 82.152 (reclaim); 82.164")
k("EC14", 1, "A technician recovers R-22 from a customer's rooftop unit. Without sending it to a reclaimer, the technician may put this refrigerant into:",
  ["Another appliance owned by the same customer", "Any customer's appliance", "A cylinder for sale to another contractor", "Any appliance, if the refrigerant looks clean"],
  "Recovered refrigerant may go back into the same appliance or another appliance owned by the same person without reclamation. If it changes owners, it must first be reclaimed by an EPA-certified reclaimer.", "40 CFR 82.156(h); 82.154(d)")
k("EC15", 1, "Recovery and recycling equipment made on or after November 15, 1993 must be:",
  ["Certified by an EPA-approved equipment testing organization", "Painted gray and yellow", "Registered with the state", "Tested every 5 years like a cylinder"],
  "Equipment made or imported on or after November 15, 1993 must be certified under 82.158 by an EPA-approved testing organization and labeled. Equipment made before that date is grandfathered.", "40 CFR 82.158; EPA service-practice page")
k("EC16", 1, "A refillable refrigerant recovery cylinder may be filled to no more than what percent of its capacity by weight?",
  ["80%", "60%", "90%", "100%"],
  "Fill to no more than 80%, leaving room for the liquid to expand when it warms. Overfilled cylinders can burst. Fill level can be controlled by weight, a float device or an electronic shutoff.", "EPA test topics: cylinder fill limit")
k("EC17", 1, "What colors identify a refillable refrigerant RECOVERY cylinder?",
  ["Gray body with a yellow top", "Green body with a white top", "Light blue body", "Red body with a gray top"],
  "Recovery cylinders have a gray body and yellow top (shoulder). Virgin refrigerant cylinders made since 2020 are a single light green-gray color, so read the label to identify the refrigerant.", "ESCO 608 manual (cylinders); industry color code")
k("EC18", 1, "How often must a refillable recovery cylinder be hydrostatically retested and date-stamped?",
  ["Every 5 years", "Every year", "Every 2 years", "Every 10 years"],
  "Refillable cylinders used to carry recovered refrigerant must be DOT-approved and are hydrostatically tested and date-stamped every 5 years.", "ESCO 608 manual (cylinders, DOT-4BA/4BW recovery cylinders)")
k("EC19", 1, "A disposable (single-use) refrigerant cylinder:",
  ["Must never be used to hold recovered refrigerant", "May be used for recovery if filled to 80%", "May be refilled once", "May be used for recovery of small appliances only"],
  "Disposable cylinders are for virgin refrigerant only. Never refill them or use them for recovery.", "ESCO 608 manual (cylinders)")
k("EC20", 1, "A gauge reads 50 psig. What is the absolute pressure?",
  ["64.7 psia", "35.3 psia", "50 psia", "79.4 psia"],
  "psia = psig + 14.7 (atmospheric pressure at sea level). 50 + 14.7 = 64.7 psia.", "EPA test topics: psia = psig + 14.7")
k("EC21", 1, "In the refrigeration cycle, where does the refrigerant ABSORB heat from the space or product?",
  ["Evaporator", "Condenser", "Compressor discharge line", "Receiver"],
  "In the evaporator, low-pressure liquid boils into vapor and absorbs heat. The condenser rejects that heat outdoors.", "Refrigeration cycle (EPA test topics)")
k("EC22", 1, "The refrigerant leaving the compressor is a:",
  ["High-pressure, high-temperature vapor", "Low-pressure, low-temperature vapor", "High-pressure liquid", "Low-pressure liquid and vapor mix"],
  "The compressor raises the pressure and temperature of the vapor so it can reject heat in the condenser.", "Refrigeration cycle (EPA test topics)")
k("EC23", 1, "Under normal operation, the refrigerant leaving the condenser is a:",
  ["High-pressure liquid", "Low-pressure vapor", "High-pressure superheated vapor", "Low-pressure liquid"],
  "In the condenser the hot vapor gives up heat and condenses. It leaves as a high-pressure liquid (usually a few degrees subcooled) heading to the metering device.", "Refrigeration cycle (EPA test topics)")
k("EC24", 1, "Which component creates the pressure drop between the high side and the low side of the system?",
  ["Metering device (TXV, capillary tube or fixed orifice)", "Compressor", "Condenser fan", "Filter-drier"],
  "The metering device restricts flow and drops the liquid to evaporator pressure.", "Refrigeration cycle (EPA test topics)")
k("EC25", 1, "Superheat is:",
  ["The temperature of a vapor above its saturation (boiling) temperature at that pressure", "The temperature of a liquid below its saturation temperature", "The difference between head pressure and suction pressure", "The temperature rise across the condenser"],
  "Superheat = actual vapor temperature minus saturation temperature at the same pressure. Subcooling is the same idea for liquid below its saturation temperature.", "Refrigeration principles")
k("EC26", 1, "Why is a system evacuated (dehydrated) with a vacuum pump before charging?",
  ["To remove air and moisture, which cause high pressures, acids and sludge", "To raise the boiling point of the refrigerant", "To test the compressor valves", "To recover the refrigerant faster"],
  "Air (non-condensables) raises head pressure, and moisture mixes with refrigerant and oil to form acids and sludge. A deep vacuum boils off the moisture.", "Core: dehydration (EPA test topics)")
k("EC27", 1, "Which gauge is used to measure a deep vacuum accurately during evacuation?",
  ["A micron (vacuum) gauge", "The compound gauge on the manifold", "A high-side pressure gauge", "A manometer for gas pressure"],
  "A manifold compound gauge cannot read a deep vacuum accurately. A micron gauge measures vacuum in microns of mercury. This is field practice; EPA's evacuation table is written in inches of Hg.", "Field practice (ESCO 608 manual)")
k("EC28", 1, "Which gas should be used, with a pressure regulator, to pressurize a system for leak testing?",
  ["Dry nitrogen", "Oxygen", "Compressed shop air", "Acetylene"],
  "Use dry nitrogen with a regulator and relief valve. Oxygen or air with compressor oil can explode. The 2024 IMC (1110.3.1) also bans oxygen and air as a test gas.", "IMC 2024 1110.3.1; field practice")
k("EC29", 1, "A trace amount of refrigerant may be added to nitrogen for an electronic leak test. That trace gas, when released:",
  ["Is a violation if it is a CFC, HCFC or HFC", "Is legal because it was mixed with nitrogen", "Is legal if under 1 pound", "Is legal on small appliances"],
  "Only the nitrogen is exempt. A regulated refrigerant used as a trace gas may not be vented.", "40 CFR 82.154(a)")
k("EC30", 1, "Refrigerant vapor leaking into a closed room is dangerous mainly because:",
  ["It is heavier than air and can push out the oxygen, causing suffocation", "It is lighter than air and collects at the ceiling", "It always ignites at room temperature", "It turns into ozone"],
  "Most refrigerants are heavier than air and collect in low spots, displacing oxygen. In large leaks, leave the area and ventilate.", "Core: safety (EPA test topics)")
k("EC31", 1, "Refrigerant exposed to an open flame or a very hot surface can break down into:",
  ["Toxic gases such as phosgene and hydrofluoric acid", "Harmless water vapor", "Pure nitrogen", "Ozone"],
  "Heat decomposes CFCs and HCFCs into toxic and corrosive products. Do not braze on a system that still contains refrigerant.", "Core: safety (EPA test topics)")
k("EC32", 1, "Why should you wear safety glasses and gloves when handling liquid refrigerant?",
  ["Liquid refrigerant boils off quickly and can freeze skin and eyes", "Refrigerant is radioactive", "Refrigerant conducts electricity", "Gloves keep refrigerant from contaminating the oil"],
  "Escaping liquid flashes to vapor at very low temperature and can cause frostbite and eye injury.", "Core: safety (EPA test topics)")
k("EC33", 1, "For a comfort-cooling appliance holding 50 lb or more of an HCFC refrigerant such as R-22, leak repair is required when the leak rate is above:",
  ["10%", "20%", "30%", "35%"],
  "Thresholds under 82.157 (from 2019): 10% for comfort cooling, 20% for commercial refrigeration, 30% for industrial process refrigeration.", "40 CFR 82.157(c)")
k("EC34", 1, "After refrigerant is added to an appliance that is leaking above the threshold, how long does the owner normally have to repair the leak?",
  ["30 days", "10 days", "90 days", "1 year"],
  "Repairs are due within 30 days (120 days if an industrial process shutdown is needed). A follow-up verification test is due within 10 days of the successful initial test.", "40 CFR 82.157(d)-(e)")
k("EC35", 1, "How long must refrigerant sales invoices and leak-repair records be kept?",
  ["3 years", "1 year", "5 years", "Until the equipment is scrapped"],
  "Section 608 records (sales invoices, leak-repair records, disposal statements) are generally kept for 3 years.", "40 CFR 82.154(c)(3); 82.157(l); 82.155(c)")
k("EC36", 1, "How long is Section 608 technician certification valid?",
  ["It does not expire", "3 years", "5 years", "Until the refrigerant you tested on is phased out"],
  "EPA states that Section 608 technician certification credentials do not expire. Keep a copy of the certificate at your place of business.", "EPA certification page; 40 CFR 82.161(a)(4)")
k("EC37", 1, "Which of these is NOT considered \"opening\" an appliance?",
  ["Connecting a gauge manifold to read pressures", "Removing the compressor", "Cutting a refrigerant line", "Replacing a leaking evaporator coil"],
  "Opening means any work that would release refrigerant. Connecting and disconnecting hoses and gauges to measure pressure, add or recover refrigerant is not opening.", "40 CFR 82.152 (opening)")
k("EC38", 1, "Under Section 608, a \"major repair\" includes:",
  ["Removing the compressor, condenser, evaporator or an auxiliary heat-exchange coil", "Replacing a fan motor", "Adding refrigerant", "Changing an air filter"],
  "Major maintenance, service or repair means removing one of those components, or opening more than 4 sq in of flow area for more than 15 minutes.", "40 CFR 82.152 (major maintenance)")
k("EC39", 1, "An uncertified apprentice may open refrigerant circuits only if:",
  ["Closely and continually supervised by a certified technician", "The apprentice has passed the Core section", "The system holds less than 5 lb", "The employer is a licensed contractor"],
  "The apprentice exemption requires close and continual supervision by a certified technician, for up to two years from first registering as an apprentice.", "40 CFR 82.161(a)(2); EPA Q&A")
k("EC40", 1, "Which oil is normally used with HFC refrigerants such as R-410A and R-134a?",
  ["Polyolester (POE)", "Mineral oil", "Alkylbenzene only", "Motor oil"],
  "HFCs do not mix well with mineral oil, so POE (or PVE) oils are used. POE absorbs moisture readily, so keep containers sealed.", "Core: lubricants (EPA test topics)")
k("EC41", 1, "Why should different refrigerants never be mixed in the same recovery cylinder?",
  ["A mixture may be impossible to reclaim and may have to be destroyed", "Mixing lowers the cylinder test pressure", "Mixed refrigerant is exempt from venting", "Mixing is required before shipping"],
  "Mixed refrigerants usually cannot be separated by a reclaimer and must be destroyed at high cost. Use a separate cylinder for each refrigerant.", "Core: recovery (ESCO 608 manual)")
k("EC42", 1, "Which practice speeds up evacuation of a system?",
  ["Using short, large-diameter hoses and removing Schrader valve cores", "Using long, small-diameter hoses", "Evacuating through the low side only with cores in place", "Heating the recovery cylinder"],
  "Flow is restricted by long, narrow hoses and valve cores. Short, large hoses and core-removal tools speed evacuation. This is field practice.", "Field practice (ESCO 608 manual)")
k("EC43", 1, "Starting January 1, 2026, the federal leak-repair rule for HFC refrigerants (AIM Act, 40 CFR 84.106) applies to appliances holding at least:",
  ["15 lb", "5 lb", "50 lb", "200 lb"],
  "The AIM Act rule covers appliances with 15 lb or more of HFC (or a substitute with GWP above 53), using the same 20/30/10% thresholds. Residential and light commercial AC and heat pumps are exempt.", "40 CFR 84.106(a)")
k("EC44", 1, "Who is responsible for making sure refrigerant is removed from a refrigerator before it is crushed for scrap?",
  ["The final processor (for example the scrap recycler), by recovering it or getting a signed statement", "Only the person who sold the refrigerator", "EPA inspectors", "Nobody; small appliances are exempt"],
  "The last person in the disposal chain must either recover the refrigerant or verify by a signed statement or contract that it was recovered, and keep that statement 3 years.", "40 CFR 82.155(b)-(c)")

# ───────────────────────── 2 TYPE I ─────────────────────────
k("E101", 2, "Under EPA rules, a \"small appliance\" is a product that is fully manufactured, charged and hermetically sealed in a factory with:",
  ["5 lb or less of refrigerant", "15 lb or less of refrigerant", "50 lb or less of refrigerant", "Less than 1 ton of capacity"],
  "A small appliance is factory-sealed with 5 lb or less of refrigerant. Examples: refrigerators, freezers, room air conditioners, dehumidifiers and water coolers.", "40 CFR 82.152 (small appliance)")
k("E102", 2, "Which is a Type I small appliance?",
  ["A window air conditioner", "A 5-ton split system", "A 300-ton centrifugal chiller", "A supermarket rack system"],
  "Window and room air conditioners, household refrigerators, freezers, dehumidifiers and water coolers are typical small appliances.", "40 CFR 82.152 (small appliance)")
k("E103", 2, "Using recovery equipment made on or after November 15, 1993, how much refrigerant must be recovered from a small appliance whose compressor WORKS?",
  ["90%", "80%", "70%", "100%"],
  "With a working compressor: 90%. With a non-working compressor: 80%. Or evacuate to 4 in. Hg vacuum.", "40 CFR 82.156(b)(2)")
k("E104", 2, "Using recovery equipment made on or after November 15, 1993, how much refrigerant must be recovered from a small appliance whose compressor does NOT work?",
  ["80%", "90%", "50%", "70%"],
  "With a non-working compressor the requirement is 80%; with a working compressor 90%.", "40 CFR 82.156(b)(2)")
k("E105", 2, "Instead of recovering a percentage, a technician may meet the small-appliance rule by evacuating the appliance to:",
  ["4 in. Hg vacuum", "0 psig", "10 in. Hg vacuum", "25 mm Hg absolute"],
  "82.156(b)(3) allows evacuating a small appliance to 4 inches of mercury vacuum.", "40 CFR 82.156(b)(3)")
k("E106", 2, "Recovery equipment made BEFORE November 15, 1993 must recover what percent of the charge from a small appliance?",
  ["80%", "90%", "70%", "95%"],
  "Pre-1993 equipment: 80%, whether or not the compressor works.", "40 CFR 82.156(b)(1)")
k("E107", 2, "\"System-dependent\" (passive) recovery equipment:",
  ["Uses the appliance's own compressor or system pressure to move the refrigerant", "Has its own compressor", "Is not allowed on small appliances", "Must be used only on chillers"],
  "System-dependent equipment relies on the appliance. Self-contained (active) equipment has its own compressor and works without help from the appliance.", "40 CFR 82.152 (system-dependent)")
k("E108", 2, "When using system-dependent recovery on a small appliance with a compressor that does NOT run, what helps release refrigerant trapped in the compressor oil?",
  ["Heating the compressor and tapping it with a mallet, and accessing both high and low sides", "Adding nitrogen to the low side", "Cooling the compressor with ice", "Opening the line with a tubing cutter"],
  "Refrigerant dissolves in the oil. Warming and tapping the compressor drives it out, and opening both sides speeds recovery. This is field practice.", "Type I field practice (ESCO 608 manual)")
k("E109", 2, "If the compressor of a small appliance operates, the technician using system-dependent recovery should:",
  ["Run the appliance compressor to help push refrigerant into the recovery container", "Never run the compressor", "Pierce only the low side", "Disconnect the condenser fan permanently"],
  "A working compressor helps move refrigerant into a non-pressurized recovery bag or container. This is field practice for passive recovery.", "Type I field practice (ESCO 608 manual)")
k("E110", 2, "Self-contained (active) recovery equipment:",
  ["Has its own compressor and stores refrigerant in a pressurized container", "Can only recover from working compressors", "Uses the appliance compressor", "Is prohibited for small appliances"],
  "Active recovery machines work whether or not the appliance compressor runs.", "40 CFR 82.152 (self-contained)")
k("E111", 2, "Piercing (saddle) access valves used on small appliances:",
  ["Should be leak-tested and not left on as a permanent fitting", "Never leak and can stay on forever", "May only be used on the high side", "Must be brazed on"],
  "Solderless piercing valves can leak over time. Install them carefully, leak-test them, and replace them with proper fittings or remove them when the job is finished. This is field practice.", "Type I field practice (ESCO 608 manual)")
k("E112", 2, "Before recovering refrigerant from a small appliance, the technician should first:",
  ["Identify the refrigerant from the nameplate", "Cut the suction line", "Release the pressure to 0 psig", "Add nitrogen"],
  "Know what is in the system so you use the right cylinder and do not mix refrigerants. Some older appliances use refrigerants like sulfur dioxide or ammonia that need special handling.", "Type I field practice (ESCO 608 manual)")
k("E113", 2, "Is Section 608 technician certification required to DISPOSE of a household refrigerator?",
  ["No, but the refrigerant must still be recovered before final disposal", "Yes, Type I certification", "Yes, Universal certification", "No, and the refrigerant may be vented"],
  "Certification is not required to dispose of small appliances, MVACs or MVAC-like appliances. The refrigerant must still be recovered (82.155), usually verified by the final processor.", "40 CFR 82.161(a)(1)(vii); 82.155")
k("E114", 2, "A scrap yard receives a refrigerator that arrives with its refrigerant already removed. What must the scrap yard keep?",
  ["A signed statement saying who recovered the refrigerant and when, kept 3 years", "Nothing", "A photo of the appliance", "A copy of the technician's driver's license"],
  "The final processor must recover the refrigerant or verify by signed statement or contract (name, address, date of recovery) and keep it 3 years.", "40 CFR 82.155(b)-(c)")
k("E115", 2, "The mail-in (open-book) Type I test:",
  ["Requires 84% to pass and cannot be counted toward Universal certification", "Requires 70% and counts toward Universal", "Is not allowed by EPA", "Is only for apprentices"],
  "Appendix D: closed-book tests pass at 70%; the mail-in Type I test passes at 84% and cannot be used toward Universal.", "40 CFR 82 Subpart F, Appendix D")
k("E116", 2, "Leak repair under 40 CFR 82.157 applies to appliances with 50 lb or more. For a typical household refrigerator, leak repair is:",
  ["Not required by the federal leak-repair rule", "Required when the leak rate is over 10%", "Required within 10 days", "Required only for R-12 units"],
  "Small appliances hold 5 lb or less, far below the 50-lb threshold, so the federal leak-repair rule does not apply. Venting is still prohibited.", "40 CFR 82.157(a)")
k("E117", 2, "Which refrigerant used in newer household refrigerators is a hydrocarbon (flammable, A3)?",
  ["R-600a (isobutane)", "R-134a", "R-12", "R-22"],
  "R-600a and R-290 are hydrocarbons. Use spark-free tools and never braze until all refrigerant is safely removed.", "EPA SNAP; 40 CFR 82.154(a)(1)")
k("E118", 2, "Releasing R-600a (isobutane) from a household refrigerator:",
  ["Is exempt from the federal venting prohibition, but it is flammable and must be handled safely", "Is always a violation", "Is allowed only outdoors at night", "Requires a reclaimer"],
  "82.154(a)(1) lists isobutane in household and stand-alone retail units as exempt from the venting prohibition. It is flammable, so avoid ignition sources and ventilate.", "40 CFR 82.154(a)(1)(ix)")
k("E119", 2, "An RV absorption refrigerator uses which refrigerant, exempt from the venting prohibition in absorption units?",
  ["Ammonia", "R-12", "R-134a", "R-22"],
  "Ammonia in absorption units is exempt from the venting prohibition, but it is toxic. Such units also contain water and hydrogen; field service is limited.", "40 CFR 82.154(a)(1)(iv)")
k("E120", 2, "A recovery bag or non-pressurized container may be used with:",
  ["System-dependent recovery from small appliances", "Self-contained recovery from chillers", "Recovery from high-pressure appliances over 15 lb", "Any appliance"],
  "Passive (system-dependent) recovery from small appliances may go into a non-pressurized container. Large appliances need certified self-contained equipment.", "Type I field practice; 40 CFR 82.156(e)")
k("E121", 2, "R-134a in a household refrigerator is a:",
  ["Medium-pressure HFC with an ODP of 0", "High-pressure HCFC", "Low-pressure CFC", "Hydrocarbon"],
  "R-134a is an HFC (ODP 0) and a medium-pressure refrigerant. It still may not be vented.", "40 CFR 82.152 (pressure classes); EPA ODP table")
k("E122", 2, "Older household refrigerators made before the mid-1990s most often use:",
  ["R-12, a CFC", "R-410A", "R-123", "R-32"],
  "R-12 (CFC) was the common refrigerant in older refrigerators and freezers. Production of CFCs ended under the Montreal Protocol.", "EPA test topics")
k("E123", 2, "To leak-check a small appliance that uses R-134a, the electronic leak detector should be:",
  ["One designed to sense HFC refrigerants", "Any older detector made for CFCs only", "A halide torch", "A combustible-gas detector"],
  "Many older detectors and halide torches react only to chlorine. HFCs have no chlorine, so use a detector rated for HFCs.", "Type I field practice (ESCO 608 manual)")
k("E124", 2, "A compressor burnout in a small appliance is often signaled by:",
  ["A strong burnt odor and acid in the oil", "Frost on the evaporator", "Low head pressure only", "A clean, clear oil sample"],
  "A burnout breaks down oil and refrigerant into acids. Use proper recovery and replace the filter-drier; test the oil for acid. This is field practice.", "Type I field practice (ESCO 608 manual)")
k("E125", 2, "What must a distributor do before selling a 30-lb cylinder of R-134a to a technician?",
  ["Check proof of the buyer's 608 certification (or that the buyer employs a certified technician) and keep the invoice 3 years", "Nothing; R-134a is an HFC and is not restricted", "Check only the buyer's business license", "Report the sale to EPA within 30 days"],
  "Sellers must verify the buyer is a certified technician (or employs one) and keep invoices for 3 years.", "40 CFR 82.154(c)")
k("E126", 2, "A technician using recovery equipment made on or after November 15, 1993 cannot reach 90% on a small appliance whose compressor runs. An alternative allowed by EPA is to:",
  ["Evacuate the appliance to 4 in. Hg vacuum", "Vent the rest", "Recover 70% and stop", "Add nitrogen and vent"],
  "The rule lets you meet either the percentage or 4 in. Hg vacuum.", "40 CFR 82.156(b)")
k("E127", 2, "Which tool is used to install a temporary access port on a small appliance that has no service valve?",
  ["A piercing (tap) valve", "A rupture disc", "A purge unit", "A sight glass"],
  "Piercing or saddle valves give access to process tubes without service valves.", "Type I field practice")
k("E128", 2, "Before using heat on a small appliance's tubing to remove a component, the technician must:",
  ["Recover the refrigerant first", "Add more refrigerant", "Release pressure through the process tube", "Turn the unit on"],
  "Open flame on a charged system can release refrigerant and create toxic decomposition products. Recover first.", "40 CFR 82.156; Core safety")
k("E129", 2, "Small-appliance recovery equipment made on or after November 15, 1993 must be:",
  ["Certified by an EPA-approved testing organization", "Rated for 1,000 psig", "Painted gray and yellow", "Made in the USA"],
  "Recovery equipment for small appliances made or imported on or after November 15, 1993 must be certified under 82.158.", "40 CFR 82.158")
k("E130", 2, "Type I certification covers:",
  ["Servicing small appliances", "Servicing high-pressure split systems", "Servicing low-pressure chillers", "Servicing motor vehicle air conditioning"],
  "Type I = small appliances. Type II = medium-, high- and very high-pressure appliances. Type III = low-pressure appliances. MVAC is covered by Section 609, not 608.", "40 CFR 82.161(a)(1)")
k("E131", 2, "A Type I technician wants to service a 3-ton residential split-system air conditioner. Is Type I certification enough?",
  ["No; a split system is not a small appliance and needs Type II", "Yes; it is under 5 tons", "Yes, if it holds less than 15 lb", "Yes, with supervision"],
  "Split systems are field-assembled, not factory-sealed small appliances. High-pressure appliances like R-410A splits need Type II (or Universal).", "40 CFR 82.152; 82.161(a)(1)")
k("E132", 2, "Why should a recovery cylinder not be heated with a torch to speed up recovery?",
  ["Heat raises the pressure and can make the cylinder burst", "Heat lowers the cylinder pressure", "Heat damages the paint only", "It is allowed if the cylinder is under 80% full"],
  "Never heat a cylinder with an open flame. Cooling the recovery cylinder, not heating it, speeds recovery.", "ESCO 608 manual (cylinders)")
k("E133", 2, "A refrigerator compressor runs but the unit has lost most of its charge. When recovering, the technician should expect:",
  ["Some refrigerant mixed in the compressor oil that needs extra time to recover", "No refrigerant to recover, so the lines may be cut", "Only nitrogen in the system", "The 90% rule no longer applies"],
  "Even a low system holds refrigerant, much of it dissolved in the oil. Recover it to the required level before opening.", "40 CFR 82.156(b)")
k("E134", 2, "A small appliance that uses R-290 (propane) is serviced. Which is a correct safety practice?",
  ["Work in a ventilated area away from ignition sources", "Braze while the system is charged", "Use a halide torch to find leaks", "Store the recovered propane in a disposable cylinder"],
  "R-290 is highly flammable (A3). Keep ignition sources away, ventilate, and use tools rated for flammable refrigerants.", "EPA SNAP; field practice")

# ───────────────────────── 3 TYPE II ─────────────────────────
k("E201", 3, "A high-pressure appliance uses a refrigerant whose liquid saturation pressure at 104 °F is:",
  ["Between 170 and 355 psia", "Below 45 psia", "Between 45 and 170 psia", "Above 355 psia"],
  "Definitions at 104 °F: low below 45 psia; medium 45-170 psia; high 170-355 psia; very high above 355 psia (or critical temperature below 104 °F).", "40 CFR 82.152 (pressure classes)")
k("E202", 3, "R-410A and R-22 are classified as:",
  ["High-pressure refrigerants", "Low-pressure refrigerants", "Medium-pressure refrigerants", "Very high-pressure refrigerants"],
  "R-22, R-410A and R-502 are high-pressure; R-12 and R-134a are medium-pressure; R-11 and R-123 are low-pressure; R-13 and R-23 are very high-pressure.", "40 CFR 82.152")
k("E203", 3, "Which certification covers servicing a medium-pressure R-134a walk-in cooler?",
  ["Type II", "Type I", "Type III", "No certification is needed"],
  "Type II covers medium-, high- and very high-pressure appliances other than small appliances, MVAC and MVAC-like appliances.", "40 CFR 82.161(a)(1)(ii)")
k("E204", 3, "Using recovery equipment made on or after November 15, 1993, a high-pressure appliance holding LESS than 200 lb must be evacuated to:",
  ["0 in. Hg vacuum", "4 in. Hg vacuum", "10 in. Hg vacuum", "15 in. Hg vacuum"],
  "Table 1: high-pressure under 200 lb = 0 in. Hg; high-pressure 200 lb or more = 10 in. Hg (4 with pre-1993 equipment).", "40 CFR 82.156 Table 1")
k("E205", 3, "Using recovery equipment made on or after November 15, 1993, a high-pressure appliance holding 200 lb OR MORE must be evacuated to:",
  ["10 in. Hg vacuum", "0 in. Hg vacuum", "4 in. Hg vacuum", "15 in. Hg vacuum"],
  "Table 1: 10 in. Hg with post-1993 equipment; 4 in. Hg with pre-1993 equipment.", "40 CFR 82.156 Table 1")
k("E206", 3, "Using recovery equipment made on or after November 15, 1993, a medium-pressure appliance holding 200 lb or more must be evacuated to:",
  ["15 in. Hg vacuum", "10 in. Hg vacuum", "4 in. Hg vacuum", "25 mm Hg absolute"],
  "Medium-pressure: under 200 lb = 10 in. Hg; 200 lb or more = 15 in. Hg (both 4 in. Hg with pre-1993 equipment).", "40 CFR 82.156 Table 1")
k("E207", 3, "Using recovery equipment made BEFORE November 15, 1993, a high-pressure appliance holding 200 lb or more must be evacuated to:",
  ["4 in. Hg vacuum", "10 in. Hg vacuum", "0 in. Hg vacuum", "15 in. Hg vacuum"],
  "Pre-1993 equipment: 4 in. Hg for high-pressure 200 lb and over and for all medium-pressure appliances.", "40 CFR 82.156 Table 1")
k("E208", 3, "A very high-pressure appliance (such as one using R-23) must be evacuated to:",
  ["0 in. Hg vacuum", "10 in. Hg vacuum", "15 in. Hg vacuum", "25 mm Hg absolute"],
  "Table 1: very high-pressure appliances = 0 in. Hg with any recovery equipment.", "40 CFR 82.156 Table 1")
k("E209", 3, "For a repair that is NOT major and will not be followed by evacuating the system to the air, a high-pressure appliance may be opened after it is evacuated to:",
  ["0 psig", "10 in. Hg vacuum", "25 mm Hg absolute", "500 microns"],
  "82.156(a)(1): for non-major repairs not followed by evacuation to the environment, medium-, high- and very high-pressure appliances need only reach 0 psig before opening.", "40 CFR 82.156(a)(1)(i)")
k("E210", 3, "Leaks make it impossible to reach the required evacuation level. The technician should:",
  ["Isolate leaking components and evacuate them to the lowest level attainable, not above 0 psig", "Vent the rest of the charge", "Stop and leave the system as is", "Add nitrogen and vent the mixture"],
  "Non-leaking parts go to the Table 1 level; leaking parts go as low as possible without contaminating the refrigerant, no higher than 0 psig.", "40 CFR 82.156(a)(2)")
k("E211", 3, "System-dependent recovery equipment may NOT be used on appliances with a full charge of more than:",
  ["15 lb", "5 lb", "50 lb", "200 lb"],
  "82.156(e): system-dependent equipment is not allowed on appliances holding more than 15 lb, except a permanently attached pump-out unit.", "40 CFR 82.156(e)")
k("E212", 3, "The fastest way to recover a large charge from a high-pressure system is usually to:",
  ["Recover the liquid first, then the vapor", "Recover vapor only from the suction line", "Heat the recovery cylinder", "Add oil to the system"],
  "Liquid moves much faster than vapor. Many technicians use the push-pull method for large liquid charges, then finish with vapor recovery.", "Type II field practice (ESCO 608 manual)")
k("E213", 3, "In the push-pull recovery method, liquid is pushed out of the system using:",
  ["Vapor drawn from the recovery cylinder and pushed back into the system by the recovery machine", "Nitrogen from a cylinder", "The appliance's own compressor only", "Heat from a torch"],
  "The recovery machine pulls vapor from the cylinder and pushes it into the system, forcing liquid into the cylinder. It works only when a large amount of liquid can be reached at one point, such as a receiver. Push-pull is field practice.", "Type II field practice (ESCO 608 manual)")
k("E214", 3, "Chilling the recovery cylinder during recovery:",
  ["Lowers cylinder pressure and speeds recovery", "Raises cylinder pressure", "Is prohibited by EPA", "Makes the refrigerant impossible to reclaim"],
  "A colder cylinder has lower pressure, so refrigerant flows into it faster. This is field practice.", "Type II field practice (ESCO 608 manual)")
k("E215", 3, "A technician may evacuate only the part being repaired, instead of the whole appliance, if:",
  ["The refrigerant in that part can be isolated to a system receiver", "The repair takes less than one hour", "The system holds under 15 lb", "Nitrogen is added first"],
  "82.156(a) allows evacuating either the whole appliance or the part to be serviced if its refrigerant can be isolated to a system receiver.", "40 CFR 82.156(a)")
k("E216", 3, "A commercial refrigeration system with 80 lb of R-22 (an HCFC) must be repaired when its leak rate exceeds:",
  ["20%", "10%", "30%", "35%"],
  "Commercial refrigeration 20%; industrial process refrigeration 30%; comfort cooling 10% (82.157(c), 50 lb or more of ODS refrigerant).", "40 CFR 82.157(c)")
k("E217", 3, "An industrial process refrigeration system with 600 lb of R-22 must be repaired when its leak rate exceeds:",
  ["30%", "20%", "10%", "15%"],
  "Industrial process refrigeration has a 30% threshold.", "40 CFR 82.157(c)")
k("E218", 3, "After a leak repair, the follow-up verification test must be done within:",
  ["10 days of a successful initial verification test", "30 days", "1 year", "24 hours"],
  "The initial verification test is done within the 30-day (or 120-day) repair period; the follow-up test within 10 days after a successful initial test.", "40 CFR 82.157(e)")
k("E219", 3, "An appliance with 50 lb or more of ODS refrigerant that leaks 125% or more of its full charge in one calendar year must be:",
  ["Reported to EPA by March 1 of the next year", "Destroyed immediately", "Retrofitted within 10 days", "Moved to a machinery room"],
  "Chronically leaking appliances must be reported to EPA by March 1 of the following year.", "40 CFR 82.157(j)")
k("E220", 3, "A supermarket refrigeration system holds 60 lb of R-404A (an HFC). Under the AIM Act leak-repair rule that took effect January 1, 2026, it must be repaired when its leak rate exceeds:",
  ["20%", "10%", "30%", "No limit; HFCs are not covered"],
  "40 CFR 84.106 covers HFC appliances of 15 lb or more with 20% for commercial refrigeration, 30% for industrial process refrigeration and 10% for comfort cooling and others.", "40 CFR 84.106(c)")
k("E221", 3, "Under the AIM Act rule, which HFC appliances must have automatic leak detection?",
  ["Commercial refrigeration or industrial process systems with 1,500 lb or more", "All appliances over 15 lb", "Residential split systems", "Only small appliances"],
  "84.108 requires automatic leak detection on commercial refrigeration and industrial process refrigeration appliances with 1,500 lb or more of HFC refrigerant, for systems installed on or after January 1, 2017 (those installed 2017-2025 by January 1, 2027).", "40 CFR 84.108")
k("E222", 3, "Using the annualizing method, a 100-lb system needed 5 lb of refrigerant 30 days after its last charge. Its leak rate is about:",
  ["61% per year", "5% per year", "15% per year", "30% per year"],
  "Leak rate = (lb added ÷ full charge) × (365 ÷ days since last charge) × 100 = (5 ÷ 100) × (365 ÷ 30) × 100 ≈ 60.8%.", "40 CFR 82.152 (leak rate)")
k("E223", 3, "Common signs of a refrigerant leak in a high-pressure system include:",
  ["Oil traces at joints and low suction pressure with high superheat", "High head pressure and low superheat", "Frost on the discharge line", "Too much liquid in the sight glass"],
  "Oil travels with escaping refrigerant and leaves stains at the leak. An undercharged system usually shows low suction pressure and high superheat.", "Type II field practice (ESCO 608 manual)")
k("E224", 3, "Before charging, how should a zeotropic blend such as R-404A or R-407C be removed from its cylinder?",
  ["As a liquid, to keep the blend's makeup correct", "As a vapor only", "Either way; blends never separate", "Through a heated hose"],
  "Zeotropic blends fractionate: their parts boil at different temperatures. Charging liquid keeps the mixture correct. Meter the liquid in carefully on the suction side.", "Core/Type II: blends (EPA test topics)")
k("E225", 3, "\"Temperature glide\" in a zeotropic refrigerant blend means:",
  ["The blend boils and condenses over a range of temperatures at one pressure", "The blend never changes temperature", "The blend is a single pure compound", "The blend has no oil"],
  "Zeotropic blends (400-series such as R-407C) have glide. Azeotropes (500-series such as R-502) behave like a single refrigerant.", "EPA test topics: blends")
k("E226", 3, "Under ASHRAE Standard 15 and the 2024 IMC, a refrigeration machinery room must have:",
  ["A refrigerant detector that sounds an alarm and starts mechanical ventilation", "A purge unit", "A rupture disc on the door", "A water spray system"],
  "Machinery rooms need refrigerant detectors that alarm and activate ventilation (IMC 1105.3 and ASHRAE 15). Normal ventilation is the larger of 0.5 cfm per sq ft or 20 cfm per person (IMC 1105.6.3.1).", "IMC 2024 1105.3 (IFC 608.9), 1105.6.3; ESCO 608 manual")
k("E227", 3, "When pressure-testing a system with nitrogen, the technician must:",
  ["Use a pressure regulator and a relief valve on the nitrogen cylinder setup", "Connect the nitrogen cylinder directly without a regulator", "Use oxygen if nitrogen is not available", "Exceed the system's design pressure by 50%"],
  "Nitrogen cylinders hold more than 2,000 psig. Always use a regulator and relief valve and stay below the equipment's design pressure.", "Field practice; IMC 2024 1110")
k("E228", 3, "Which certification is needed to service a 5-ton R-410A packaged rooftop unit?",
  ["Type II or Universal", "Type I", "Type III", "None if under 15 lb"],
  "A rooftop unit is a high-pressure appliance (not a small appliance), so Type II or Universal is required.", "40 CFR 82.161(a)(1)")
k("E229", 3, "The 200-lb split in the evacuation table refers to:",
  ["The full refrigerant charge of the appliance", "The weight of the recovery machine", "The weight of the recovery cylinder", "The tonnage of the system"],
  "Evacuation levels for high- and medium-pressure appliances depend on whether the full charge is under 200 lb or 200 lb or more.", "40 CFR 82.156 Table 1")
k("E230", 3, "A technician finishes recovery and the system pressure rises after a few minutes. This means:",
  ["Refrigerant is still in the system (often in the oil), so recovery must continue", "The system is fully evacuated", "Nitrogen has leaked in", "The recovery machine is broken"],
  "Rising pressure after shutdown means refrigerant is boiling out of oil or trapped spots. Keep recovering until the level holds.", "Type II field practice (ESCO 608 manual)")
k("E231", 3, "Leak inspections after a repair: a commercial refrigeration system with 500 lb or more of ODS refrigerant must be inspected:",
  ["Quarterly until it shows four quarters in a row below the threshold", "Once a year only", "Monthly forever", "Never after a successful repair"],
  "82.157(g): 500 lb or more commercial refrigeration or IPR = quarterly until four consecutive quarters comply; 50-500 lb = annually until one year complies.", "40 CFR 82.157(g)")
k("E232", 3, "A system has a refrigerant charge of 210 lb of R-134a (medium-pressure). With recovery equipment made in 2020, the required evacuation level is:",
  ["15 in. Hg vacuum", "10 in. Hg vacuum", "4 in. Hg vacuum", "0 in. Hg vacuum"],
  "Medium-pressure, 200 lb or more, post-1993 equipment: 15 in. Hg.", "40 CFR 82.156 Table 1")
k("E233", 3, "Gauges and hoses used on R-410A systems must be:",
  ["Rated for R-410A's higher pressures", "Rated only for R-22", "Made of copper", "Painted pink"],
  "R-410A runs at much higher pressures than R-22. Use manifolds, hoses and recovery equipment rated for it. This is field practice.", "Type II field practice")
k("E234", 3, "Excess oil in a recovered refrigerant cylinder is a concern because:",
  ["It reduces the cylinder space and may carry acids and contaminants", "Oil lowers the cylinder's test date", "Oil makes refrigerant exempt from reclamation", "Oil increases ODP"],
  "Recovery machines usually have an oil separator. Drain and measure oil removed and replace it in the system with the proper type and amount. This is field practice.", "Type II field practice (ESCO 608 manual)")
k("E235", 3, "A retrofit or retirement plan is required when an ODS appliance cannot be repaired. The plan must be written within:",
  ["30 days, and the work completed within 1 year", "10 days, and the work completed within 30 days", "1 year, and the work completed within 5 years", "There is no deadline"],
  "82.157(h): develop the plan within 30 days; complete the retrofit or retirement within 1 year of the plan's date.", "40 CFR 82.157(h)")
k("E236", 3, "Who certifies recovery equipment and reclaimers, and who gives the technician test?",
  ["EPA-approved certifying organizations give technician tests; EPA-approved equipment testing organizations certify recovery equipment; EPA certifies reclaimers", "The state licensing board does all three", "The refrigerant manufacturer", "The local building department"],
  "Technician tests must be given by EPA-approved certifying organizations. Recovery equipment is certified by EPA-approved equipment testing organizations, and reclaimers are certified by EPA. EPA does not issue technician cards itself.", "40 CFR 82.158, 82.161, 82.164; EPA certification page")
k("E237", 3, "When an air-cooled condensing unit's head pressure is much higher than normal and the system has been opened recently, a likely cause is:",
  ["Air or other non-condensables in the system", "Too little refrigerant", "A dirty indoor filter", "A stuck-open TXV"],
  "Non-condensables collect in the condenser and raise head pressure. Proper evacuation before charging prevents this.", "Type II field practice (ESCO 608 manual)")
k("E238", 3, "Which statement about recovering refrigerant from a system with a burned-out compressor is correct?",
  ["The refrigerant and oil may be acidic; use filter-driers and avoid contact with skin", "Burnout refrigerant may be vented", "No recovery is needed after a burnout", "The refrigerant may be sold to a new owner without reclaiming"],
  "Burnout produces acids. Recover the refrigerant normally, protect yourself, and clean up the system with proper filter-driers.", "Type II field practice; 40 CFR 82.154")

# ───────────────────────── 4 TYPE III ─────────────────────────
k("E301", 4, "A low-pressure appliance uses a refrigerant whose liquid saturation pressure at 104 °F is:",
  ["Below 45 psia", "Between 45 and 170 psia", "Between 170 and 355 psia", "Above 355 psia"],
  "Low-pressure refrigerants (such as R-11 and R-123) are below 45 psia at 104 °F.", "40 CFR 82.152 (low-pressure appliance)")
k("E302", 4, "Which refrigerants are used in low-pressure centrifugal chillers?",
  ["R-11 and R-123", "R-22 and R-410A", "R-134a and R-12", "R-23 and R-13"],
  "R-11 (CFC) and R-123 (HCFC) are the classic low-pressure chiller refrigerants.", "40 CFR 82.152; EPA test topics")
k("E303", 4, "Because the evaporator of a low-pressure chiller runs BELOW atmospheric pressure, a leak will:",
  ["Let air and moisture into the system", "Push refrigerant out quickly", "Raise the evaporator pressure to 15 psig", "Have no effect"],
  "In a vacuum, leaks pull air and water vapor in. That is why low-pressure chillers have purge units.", "Type III (ESCO 608 manual)")
k("E304", 4, "The purpose of a purge unit on a low-pressure chiller is to:",
  ["Remove air and other non-condensables from the system", "Add refrigerant automatically", "Drain the water from the tubes", "Raise the pressure for leak testing"],
  "The purge unit removes non-condensables that leak in. A purge that runs often is a sign of a leak.", "Type III (ESCO 608 manual)")
k("E305", 4, "A purge unit on a low-pressure chiller runs much more often than normal. This usually means:",
  ["The chiller has a leak letting air in", "The chiller is overcharged", "The water flow is too high", "The rupture disc is set too low"],
  "Frequent purging means air keeps entering, so look for a leak.", "Type III (ESCO 608 manual)")
k("E306", 4, "The rupture disc on a low-pressure chiller evaporator is typically set to burst at:",
  ["15 psig", "5 psig", "50 psig", "150 psig"],
  "The rupture disc on the evaporator commonly bursts at about 15 psig. That is why leak-test pressure must be kept lower.", "Type III (ESCO 608 manual)")
k("E307", 4, "When pressurizing a low-pressure chiller for a leak test, the pressure should NOT exceed:",
  ["10 psig", "15 psig", "50 psig", "0 psig"],
  "Stay at or below 10 psig so the 15-psig rupture disc does not burst.", "Type III field practice (ESCO 608 manual; industry guides)")
k("E308", 4, "Which method is used to raise the pressure inside a low-pressure chiller for leak checking?",
  ["Controlled hot water circulated through the tubes, or heating blankets", "Running the compressor in reverse", "Adding R-22 as a trace gas and venting it", "An open flame on the shell"],
  "Heat raises the refrigerant pressure. Hot water or heater blankets are the common methods; never use an open flame.", "Type III field practice (ESCO 608 manual)")
k("E309", 4, "Using recovery equipment made on or after November 15, 1993, a low-pressure appliance must be evacuated to:",
  ["25 mm Hg absolute", "0 in. Hg vacuum", "10 in. Hg vacuum", "15 in. Hg vacuum"],
  "Table 1 in the current 82.156 lists 25 mm Hg absolute for low-pressure appliances. (25 mm is about 1 in. Hg absolute, about 29 in. Hg vacuum.)", "40 CFR 82.156 Table 1")
k("E310", 4, "25 mm Hg absolute is about how many inches of mercury VACUUM (with 29.9 in. Hg as atmospheric pressure)?",
  ["About 29 in. Hg vacuum", "About 25 in. Hg vacuum", "About 10 in. Hg vacuum", "About 1 in. Hg vacuum"],
  "25 mm ÷ 25.4 mm per inch ≈ 1 in. Hg absolute. 29.9 − 1 ≈ 29 in. Hg vacuum.", "40 CFR 82.156 Table 1; unit conversion")
k("E311", 4, "When recovering refrigerant from a low-pressure chiller, the technician should begin by:",
  ["Removing the liquid refrigerant, then recovering the vapor", "Recovering only vapor", "Pressurizing with nitrogen to 50 psig", "Draining the water"],
  "Most of the charge is liquid. Remove liquid first, then recover the remaining vapor, which is a large volume in a big chiller.", "Type III (ESCO 608 manual)")
k("E312", 4, "During refrigerant recovery from a low-pressure chiller, water should be circulated through the tubes (or the tubes drained) because:",
  ["The falling refrigerant temperature could freeze the water and burst the tubes", "Water speeds up the purge unit", "EPA requires 30 minutes of flow", "It prevents the rupture disc from opening"],
  "As pressure drops, the refrigerant gets very cold. Water left still in the tubes can freeze and damage them.", "Type III (ESCO 608 manual)")
k("E313", 4, "After reaching the required evacuation level on a low-pressure chiller, the technician waits a few minutes and sees the pressure rise. This means:",
  ["Refrigerant remains, so recovery must be repeated", "The chiller is clean and may be opened", "Nitrogen was added", "The water side is leaking"],
  "Watch the pressure after shutdown. If it rises, refrigerant is still boiling off; repeat the recovery until the pressure holds.", "Type III (ESCO 608 manual)")
k("E314", 4, "When charging a low-pressure chiller that contains water, what must the refrigerant enter as FIRST?",
  ["Vapor, until the pressure is high enough that the water will not freeze", "Liquid, as fast as possible", "Nitrogen", "Oil"],
  "Charging liquid into a deep vacuum makes it flash and can freeze the water in the tubes. Start with vapor until the saturation temperature is above freezing (for R-11, about 16.9 in. Hg vacuum, near 36 °F), then charge liquid.", "Type III (ESCO 608 manual)")
k("E315", 4, "For an R-11 chiller, liquid charging can begin once the evaporator reaches about:",
  ["16.9 in. Hg vacuum (about 36 °F saturation)", "29 in. Hg vacuum", "0 psig", "15 psig"],
  "At about 16.9 in. Hg vacuum, R-11 saturates near 36 °F, safely above the freezing point of water.", "Type III (ESCO 608 manual)")
k("E316", 4, "Before draining oil from a low-pressure chiller, the oil should be heated to about 130 °F because:",
  ["Warm oil holds less refrigerant, so less refrigerant is lost with the oil", "Hot oil is easier to sell", "It kills bacteria", "EPA requires all oil to be sterilized"],
  "Refrigerant dissolves in cold oil. Heating it (EPA's test topics name 130 °F) drives the refrigerant out before the oil is removed.", "EPA test topics (Type III)")
k("E317", 4, "For a repair that is not major and will not be followed by evacuation to the air, a low-pressure appliance must be:",
  ["Pressurized to no higher than 0 psig before it is opened", "Evacuated to 25 mm Hg absolute", "Pressurized to 10 psig", "Opened without any preparation"],
  "82.156(a)(1)(ii): low-pressure appliances are pressurized to no higher than 0 psig before opening for a non-major repair.", "40 CFR 82.156(a)(1)(ii)")
k("E318", 4, "A low-pressure appliance's refrigerant boils at or below 85 °F at atmospheric pressure. When raising it to 0 psig for a non-major repair, the technician must NOT:",
  ["Use methods such as nitrogen that require purging afterward", "Use heat", "Cover the openings", "Use a certified recovery machine"],
  "82.156(a)(1)(ii) bans nitrogen methods that need later purging for refrigerants boiling at or below 85 °F; for higher boiling points, heat first and then nitrogen may finish the job.", "40 CFR 82.156(a)(1)(ii)")
k("E319", 4, "Which certification covers servicing a low-pressure centrifugal chiller?",
  ["Type III or Universal", "Type I", "Type II", "Section 609"],
  "Type III covers low-pressure appliances.", "40 CFR 82.161(a)(1)(iii)")
k("E320", 4, "R-123 is in ASHRAE safety group B1. The \"B\" means:",
  ["Higher toxicity", "Higher flammability", "Lower pressure", "Blend"],
  "In ASHRAE 34, the letter is toxicity (A lower, B higher) and the number is flammability (1 no flame propagation). R-11 and R-134a are A1; R-123 is B1.", "ASHRAE 34 classes (ESCO 608 manual)")
k("E321", 4, "Because R-123 has higher toxicity, a machinery room with an R-123 chiller needs:",
  ["A refrigerant monitor that alarms and starts ventilation before exposure limits are reached", "No special equipment", "Only a fire extinguisher", "A purge unit outside the room"],
  "ASHRAE 15 and the IMC require refrigerant detectors that alarm and start ventilation in machinery rooms.", "IMC 2024 1105.3 (IFC 608.9); ESCO 608 manual")
k("E322", 4, "A comfort-cooling chiller holds 800 lb of R-123. Leak repair is required when its leak rate exceeds:",
  ["10%", "20%", "30%", "35%"],
  "Chillers for comfort cooling fall under the 10% threshold in 82.157(c).", "40 CFR 82.157(c)")
k("E323", 4, "High condenser (head) pressure in a low-pressure chiller often points to:",
  ["Air (non-condensables) in the system", "An undercharge", "Too much water flow", "A new rupture disc"],
  "Non-condensables collect in the condenser and raise head pressure. The purge unit should remove them.", "Type III (ESCO 608 manual)")
k("E324", 4, "Recovered refrigerant from a large low-pressure chiller is often stored in:",
  ["Drums or containers rated for low-pressure refrigerant, or the chiller's own storage tank", "Disposable cylinders", "Open buckets", "Nitrogen cylinders"],
  "Low-pressure refrigerants can be stored in approved drums or storage receivers; never in disposable cylinders.", "Type III field practice")
k("E325", 4, "After the refrigerant has been recovered, a chiller being evacuated (dehydrated) still contains a large amount of moisture that could freeze. What may be done to help?",
  ["Introduce nitrogen to raise the pressure", "Run the evacuation faster", "Lower the water temperature", "Open the rupture disc"],
  "Adding nitrogen raises pressure so the water does not freeze while it is being removed.", "Type III (ESCO 608 manual)")
k("E326", 4, "Leaks in a low-pressure chiller are often found at:",
  ["Gaskets, fittings and tube ends where the shell is under vacuum", "Only in the condenser water pump", "Only in the control panel", "Nowhere; they cannot leak"],
  "Gaskets, flanges, fittings and tube rolls are common leak points. A leak test after raising the pressure helps find them.", "Type III field practice")
k("E327", 4, "A technician checks water tubes in a chiller condenser for a refrigerant leak by:",
  ["Draining the water and checking the tube side with an electronic detector or a hydrostatic test", "Adding dye to the cooling tower only", "Reading the purge hours only", "Smelling the water"],
  "Tube leaks let refrigerant into the water (or water into the refrigerant). Drain the water side and test the tubes.", "Type III field practice (ESCO 608 manual)")
k("E328", 4, "What does a chiller's sight glass or level gauge help the technician do during charging?",
  ["See the refrigerant level so the chiller is not over- or under-charged", "Measure the water pressure", "Set the rupture disc", "Read the oil acid level"],
  "Charge low-pressure chillers by level and manufacturer's data. This is field practice.", "Type III field practice")
k("E329", 4, "Pre-1993 recovery equipment may still be used on a low-pressure chiller. Under the current table, the required evacuation level with that equipment is:",
  ["25 mm Hg absolute", "4 in. Hg vacuum", "0 in. Hg vacuum", "15 in. Hg vacuum"],
  "The current Table 1 in 82.156 shows 25 mm Hg absolute for low-pressure appliances in both equipment columns. (Older study guides list 25 in. Hg for pre-1993 equipment; the current rule governs.)", "40 CFR 82.156 Table 1")
k("E330", 4, "Why is an open flame never used to warm a low-pressure chiller for a leak test?",
  ["It can overheat the shell, burst the rupture disc and decompose refrigerant into toxic gases", "It cools the refrigerant", "It is required by the IMC", "It removes moisture"],
  "Use controlled heat only. Open flame risks overpressure and toxic decomposition products.", "Type III field practice; Core safety")
