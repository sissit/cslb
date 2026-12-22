# -*- coding: utf-8 -*-
"""Texas TDLR Air Conditioning and Refrigeration (ACR) license practice bank (English master).

Original questions written by ConstructionExam.org from public sources; not actual or recalled PSI exam items.
Fields: id, p (k knowledge / c calculation), t (area 1-14 = PSI subject areas), q, o (option 0 correct; pages shuffle), e, r, v.
Code facts checked 2026-12-14 in the ICC free viewer (2024 IMC, 2024 IFGC), Tex. Occ. Code ch. 1302, 16 TAC 75 and 29 CFR 1904;
exam format from PSI bulletin 5994 (updated 7/9/2026; 2024 codes from 9/1/2026). v="o" = typical field value, check manufacturer data.
"""
Q = []
def k(id, t, q, o, e, r, v="v"):
    assert len(o) == 4 and len(set(o)) == 4, id
    Q.append(dict(id=id, p="k", t=t, q=q, o=o, e=e, r=r, v=v))
def c(id, t, q, o, e, r, v="v"):
    assert len(o) == 4 and len(set(o)) == 4, id
    Q.append(dict(id=id, p="c", t=t, q=q, o=o, e=e, r=r, v=v))

# -*- coding: utf-8 -*-
# Part A: areas 1 (Air distribution), 5 (Equipment requirements and design), 6 (HVACR systems),
# 13 (Ventilation), 14 (Venting). Option 0 is always correct. Code values from code_facts.md (2024 IMC/IFGC).

# ───────────────────────── 1 AIR DISTRIBUTION ─────────────────────────
k("AD01", 1, "What is the maximum length of a flexible air connector under the IMC?",
  ["14 ft", "5 ft", "10 ft", "25 ft"],
  "Flexible air connectors are limited to 14 ft. Do not confuse them with flexible air ducts, which have no length limit in the IMC.",
  "IMC 2024 603.6.2.1", "v")
k("AD02", 1, "May a flexible air connector pass through a wall, floor or ceiling?",
  ["No, connectors may not pass through walls, floors or ceilings",
   "Yes, if the opening is sealed with mastic",
   "Yes, but only through interior non-rated walls",
   "Yes, if the connector is 6 ft long or less"],
  "The IMC does not allow flexible air connectors to pass through any wall, floor or ceiling. Use a duct for those runs.",
  "IMC 2024 603.6.2.2", "v")
k("AD03", 1, "A listed flexible air DUCT (UL 181 Class 0 or Class 1) is installed. What length limit does the IMC place on it?",
  ["Its length is not limited by the IMC", "14 ft maximum", "8 ft maximum", "25 ft maximum"],
  "The IMC does not limit the length of flexible air ducts. The 14 ft limit applies only to flexible air connectors.",
  "IMC 2024 603.6.1, 603.6.1.1", "v")
k("AD04", 1, "A stud wall cavity is used as part of the air distribution system. For which purpose may it be used?",
  ["Return air only", "Supply air only", "Supply or return air", "Supply air if the cavity is lined with foil"],
  "Stud cavity and joist space plenums may never be used for supply air. They may serve as return air only, within the other limits of the section.",
  "IMC 2024 602.2.1", "v")
k("AD05", 1, "Which stud cavity may NOT be used as a return air plenum?",
  ["A cavity in an exterior wall", "A cavity in an interior non-rated wall on one floor",
   "A cavity that is fireblocked at each floor", "A cavity serving only one floor"],
  "Stud cavity plenums may not be in exterior walls or in fire-rated assemblies, must serve only one floor, and must be fireblocked.",
  "IMC 2024 602.2.1", "v")
k("AD06", 1, "Above what return air flow does the IMC require a smoke detector in the return air system of an air distribution system?",
  ["More than 2,000 cfm", "More than 1,200 cfm", "More than 5,000 cfm", "More than 15,000 cfm"],
  "Return air systems with a design capacity greater than 2,000 cfm need a duct smoke detector (do not consider exceptions).",
  "IMC 2024 606.2.1", "v")
k("AD07", 1, "Where must the required return air duct smoke detector be installed?",
  ["In the return air system, upstream of the filters and outdoor air connections",
   "In the supply duct, downstream of the cooling coil",
   "In the return air system, downstream of the filters",
   "At the outdoor air intake louver"],
  "The detector goes in the return air system ahead of (upstream of) the filters and any outdoor air connection, so it samples return air before it is mixed or filtered.",
  "IMC 2024 606.2.1", "v")
k("AD08", 1, "Which tape is used to seal joints in fibrous glass (duct board) ducts?",
  ["Tape listed to UL 181A", "Ordinary cloth duct tape", "Electrical vinyl tape", "Painter's masking tape"],
  "Fibrous glass duct joints are sealed with materials listed to UL 181A (pressure-sensitive tape is marked \"181A-P\"). Common cloth duct tape is not a listed sealant.",
  "IMC 2024 603.9", "v")
k("AD09", 1, "Air temperature inside a flexible air duct or flexible air connector must be:",
  ["Less than 250°F", "Less than 180°F", "Less than 350°F", "Less than 120°F"],
  "The IMC limits the temperature of air in flexible ducts and connectors to less than 250°F.",
  "IMC 2024 603.6.3", "v")
k("AD10", 1, "A cold supply duct runs through a hot, humid attic. What must the installer do to meet the IMC?",
  ["Prevent condensation on the outside of the duct, normally with insulation that has a vapor retarder",
   "Nothing; condensation on the outside of ducts is allowed",
   "Install a drain pan under the full length of the duct",
   "Use flexible air connectors for the entire run"],
  "The IMC requires ducts to be built so condensation does not form on the outside of the duct. In practice this means insulation with a vapor retarder on cold ducts.",
  "IMC 2024 603.12", "v")
k("AD11", 1, "Which of these is an IMC-recognized method of sealing duct joints and seams?",
  ["Welds, gaskets, mastics or listed tapes", "Sheet metal screws alone", "Spray foam only", "Plain cloth duct tape"],
  "Duct joints must be made substantially airtight by welds, gaskets, mastics (adhesives), mastic-plus-embedded-fabric systems or tapes. Screws hold the joint but do not seal it.",
  "IMC 2024 603.9", "v")
c("AD12", 1, "A 12 in x 8 in rectangular duct carries 800 CFM. What is the air velocity?",
  ["1,200 fpm", "8.3 fpm", "533 fpm", "1,600 fpm"],
  "Velocity = CFM / area in sq ft. Area = 12 x 8 = 96 sq in; 96 / 144 = 0.667 sq ft. Velocity = 800 / 0.667 = 1,200 fpm. The trap is dividing by square inches (800 / 96 = 8.3).",
  "Air distribution: V = Q / A", "v")
c("AD13", 1, "A 10 in round duct carries 500 CFM. What is the air velocity, to the nearest whole number?",
  ["About 917 fpm", "About 720 fpm", "About 229 fpm", "About 1,834 fpm"],
  "Area = 3.1416 x (10/2)^2 = 78.5 sq in; 78.5 / 144 = 0.545 sq ft. Velocity = 500 / 0.545 = about 917 fpm. Using 10 x 10 = 100 sq in (forgetting pi/4) gives the wrong answer of 720 fpm.",
  "Air distribution: V = Q / A", "v")
c("AD14", 1, "A coil must remove 36,000 Btu/h of sensible heat with a 20°F temperature difference across it. About how much airflow is needed?",
  ["About 1,667 CFM", "1,800 CFM", "About 2,647 CFM", "400 CFM"],
  "Sensible heat = 1.08 x CFM x dT, so CFM = 36,000 / (1.08 x 20) = 36,000 / 21.6 = about 1,667 CFM. Using 0.68 (the latent factor) gives 2,647 by mistake.",
  "Sensible heat formula Qs = 1.08 x CFM x dT", "v")
c("AD15", 1, "Using the common rule of thumb of 400 CFM per ton, what airflow does a 3-ton cooling system need?",
  ["1,200 CFM", "1,000 CFM", "1,600 CFM", "36,000 CFM"],
  "3 tons x 400 CFM per ton = 1,200 CFM. 400 CFM/ton is a typical design value; the actual value depends on the equipment, climate and the manufacturer's data.",
  "Air distribution rule of thumb; manufacturer's data", "o")
c("AD16", 1, "A manometer reads +0.30 in. w.c. in the supply plenum and -0.20 in. w.c. in the return just before the air handler. What is the total external static pressure?",
  ["0.50 in. w.c.", "0.10 in. w.c.", "0.30 in. w.c.", "0.20 in. w.c."],
  "Total external static pressure = supply reading + the magnitude of the return reading = 0.30 + 0.20 = 0.50 in. w.c. Subtracting the numbers (0.10) is the common mistake.",
  "Air distribution: static pressure measurement", "v")
c("AD17", 1, "In an ACCA Manual D design, available static pressure is 0.20 in. w.c. and the total effective length is 250 ft. What is the design friction rate?",
  ["0.08 in. w.c. per 100 ft", "0.80 in. w.c. per 100 ft", "0.50 in. w.c. per 100 ft", "0.05 in. w.c. per 100 ft"],
  "Friction rate = available static pressure x 100 / total effective length = 0.20 x 100 / 250 = 0.08 in. w.c. per 100 ft.",
  "ACCA Manual D: friction rate", "v")
k("AD18", 1, "As an air filter loads with dirt, what happens to the pressure drop across it and to system airflow?",
  ["Pressure drop rises and airflow falls", "Pressure drop falls and airflow rises",
   "Both pressure drop and airflow rise", "Neither changes until the filter is fully blocked"],
  "A dirty filter adds resistance, so the pressure drop across it increases and the blower moves less air. Low airflow can freeze an evaporator or overheat a heat exchanger.",
  "Air distribution: filtration", "v")
k("AD19", 1, "What is the difference between a supply register and a supply grille?",
  ["A register has a damper to adjust airflow; a grille does not",
   "A grille has a damper to adjust airflow; a register does not",
   "A register is used only for return air",
   "A grille is used only in ceilings"],
  "A register is a grille fitted with a damper so airflow can be adjusted at the outlet. A plain grille has no damper.",
  "Air distribution: supply and return grilles", "v")
k("AD20", 1, "ACCA Manual D is used for which task?",
  ["Designing and sizing the duct system", "Calculating the building heating and cooling loads",
   "Selecting the heating and cooling equipment", "Sizing gas piping"],
  "Manual D is the residential duct design method. Manual J calculates loads, and Manual S is used to select equipment.",
  "ACCA Manual D", "v")

# ───────────────────────── 5 EQUIPMENT REQUIREMENTS AND DESIGN ─────────────────────────
c("ED01", 5, "1,000 CFM of air is cooled from 75°F to 55°F. What is the sensible heat removed?",
  ["21,600 Btu/h", "13,600 Btu/h", "90,000 Btu/h", "20,000 Btu/h"],
  "Sensible heat = 1.08 x CFM x dT = 1.08 x 1,000 x (75 - 55) = 1.08 x 1,000 x 20 = 21,600 Btu/h.",
  "Sensible heat formula Qs = 1.08 x CFM x dT", "v")
c("ED02", 5, "1,000 CFM of air passes a coil and its moisture content drops by 30 grains per pound of dry air. What is the latent heat removed?",
  ["20,400 Btu/h", "32,400 Btu/h", "135,000 Btu/h", "2,040 Btu/h"],
  "Latent heat = 0.68 x CFM x d(grains) = 0.68 x 1,000 x 30 = 20,400 Btu/h. Using 1.08 instead of 0.68 gives 32,400 by mistake.",
  "Latent heat formula Ql = 0.68 x CFM x dGrains", "v")
c("ED03", 5, "1,200 CFM passes a cooling coil. The air enthalpy drops by 6 Btu per pound. What is the total heat removed?",
  ["32,400 Btu/h", "7,776 Btu/h", "4,896 Btu/h", "43,200 Btu/h"],
  "Total heat = 4.5 x CFM x dh = 4.5 x 1,200 x 6 = 32,400 Btu/h. The 4.5 factor already includes air density (0.075 lb/cu ft) and 60 minutes per hour.",
  "Total heat formula Qt = 4.5 x CFM x dh", "v")
c("ED04", 5, "A building's cooling load is 54,000 Btu/h. How many tons of cooling is that?",
  ["4.5 tons", "5.4 tons", "4.0 tons", "3.6 tons"],
  "1 ton = 12,000 Btu/h. 54,000 / 12,000 = 4.5 tons.",
  "Refrigeration ton = 12,000 Btu/h", "v")
c("ED05", 5, "A cooling load has 27,000 Btu/h sensible and 9,000 Btu/h latent. What is the sensible heat ratio (SHR)?",
  ["0.75", "0.25", "1.33", "0.67"],
  "Total = 27,000 + 9,000 = 36,000 Btu/h. SHR = sensible / total = 27,000 / 36,000 = 0.75. The value 0.25 is the latent share, not the SHR.",
  "Sensible heat ratio = sensible / total", "v")
k("ED06", 5, "Latent heat in an air conditioning load is heat that:",
  ["Changes the moisture content of the air without changing its dry-bulb temperature",
   "Changes the dry-bulb temperature of the air",
   "Comes only from lights and motors",
   "Is measured with a dry-bulb thermometer"],
  "Latent heat is the heat tied to moisture (water vapor). Removing it dries the air without lowering the dry-bulb temperature. Sensible heat changes dry-bulb temperature.",
  "Heat load principles", "v")
k("ED07", 5, "Which ACCA manual is used to calculate residential heating and cooling loads?",
  ["Manual J", "Manual D", "Manual S", "Manual T"],
  "Manual J is the residential load calculation. Its results feed Manual S (equipment selection) and Manual D (duct design).",
  "ACCA Manual J", "v")
k("ED08", 5, "What is ACCA Manual S used for?",
  ["Selecting equipment whose capacity matches the calculated loads",
   "Calculating heat gain through walls and windows",
   "Sizing supply and return ducts",
   "Testing and balancing airflow"],
  "Manual S uses the Manual J loads and the manufacturer's performance data to select equipment with the right sensible and latent capacity.",
  "ACCA Manual S", "v")
k("ED09", 5, "On an equipment nameplate, what is the minimum circuit ampacity (MCA) used for?",
  ["Sizing the branch-circuit conductors (wire)", "Sizing the fuse or circuit breaker",
   "Setting the thermostat anticipator", "Sizing the transformer secondary"],
  "MCA tells the installer the minimum ampacity of the supply wire. The fuse or breaker is sized from the maximum overcurrent protection (MOCP) rating.",
  "Equipment nameplate electrical data", "v")
k("ED10", 5, "A condensing unit nameplate lists \"MOCP 30 A\". What does this mean?",
  ["The largest fuse or breaker allowed to protect the unit is 30 A",
   "The wire must be rated at least 30 A",
   "The compressor draws 30 A while running",
   "The unit must be on a 30 A GFCI circuit"],
  "MOCP is the maximum overcurrent protection: the largest fuse or breaker the manufacturer allows. A larger breaker may not protect the equipment.",
  "Equipment nameplate electrical data", "v")
k("ED11", 5, "What are the minimum height and width of a passageway to an appliance in an attic?",
  ["30 in high and 22 in wide", "22 in high and 30 in wide", "24 in high and 24 in wide", "36 in high and 30 in wide"],
  "The attic passageway must be at least 30 in high and 22 in wide, with a solid floor at least 24 in wide.",
  "IMC 2024 306.3", "v")
k("ED12", 5, "What is the maximum length of the passageway from the attic opening to an appliance?",
  ["20 ft", "10 ft", "30 ft", "50 ft"],
  "The attic passageway may not be more than 20 ft long measured along its centerline from the opening to the appliance (do not consider exceptions).",
  "IMC 2024 306.3", "v")
k("ED13", 5, "What minimum level working space is required in front of the control side of an appliance for service?",
  ["30 in by 30 in", "24 in by 24 in", "36 in by 36 in", "30 in by 22 in"],
  "A level working space at least 30 in deep and 30 in wide is required on the control side of the appliance.",
  "IMC 2024 306.1", "v")
k("ED14", 5, "In a private garage, how high above the floor must the ignition source of a fuel-fired appliance be?",
  ["At least 18 in", "At least 6 in", "At least 12 in", "At least 8 ft"],
  "Ignition sources in garages must be at least 18 in above the floor to keep them above flammable vapors (do not consider exceptions).",
  "IMC 2024 304.3", "v")
k("ED15", 5, "Permanent access to roof-mounted equipment is required when the roof is more than how far above grade?",
  ["16 ft", "8 ft", "12 ft", "20 ft"],
  "When equipment is on a roof more than 16 ft above grade, a permanent means of access is required. Portable ladders do not count.",
  "IMC 2024 306.5", "v")
k("ED16", 5, "Where is a fuel-fired furnace NOT allowed to be installed? (Do not consider exceptions.)",
  ["In a storage closet", "In a garage, with the burner 18 in above the floor", "In an attic with proper access", "In a basement mechanical room"],
  "Fuel-fired appliances may not be located in sleeping rooms, bathrooms, toilet rooms, storage closets or surgical rooms. Exceptions (such as direct-vent units) are not considered here.",
  "IMC 2024 303.3", "v")
k("HS01", 6, "What is the minimum slope for a horizontal condensate drain line?",
  ["1/8 in per ft (1%)", "1/16 in per ft", "1/4 in per ft (2%)", "1/2 in per ft"],
  "Horizontal condensate drains must slope at least 1/8 in per ft (1%) in the direction of flow.",
  "IMC 2024 307.2.1", "v")
k("HS02", 6, "What is the minimum size of a condensate drain line?",
  ["3/4 in", "1/2 in", "5/8 in", "1 in"],
  "Condensate drains may not be smaller than 3/4 in nominal and may not decrease in size from the drain pan to the point of discharge.",
  "IMC 2024 307.2.2", "v")
k("HS03", 6, "What is the minimum condensate drain size for a 30-ton air conditioning unit?",
  ["1 in", "3/4 in", "1-1/4 in", "1-1/2 in"],
  "Table 307.2.2 requires 3/4 in up to 20 tons and 1 in for more than 20 up to 40 tons. 30 tons falls in the 1 in range.",
  "IMC 2024 Table 307.2.2", "v")
k("HS04", 6, "A condensate drain may be connected directly to the building drainage (DWV) system:",
  ["Never; a direct connection is not allowed", "Only with a trap", "Only if the drain is 1 in or larger", "Only on the first floor"],
  "Condensate drains may not connect directly to the drainage, waste and vent system. An indirect connection (air gap or air break) is used where allowed.",
  "IMC 2024 307.2.1.1", "v")
k("HS05", 6, "An auxiliary drain pan with its own drain is installed under an attic coil. What is the minimum depth of the pan?",
  ["1-1/2 in", "1 in", "2 in", "3 in"],
  "The auxiliary pan must be at least 1-1/2 in deep.",
  "IMC 2024 307.2.3", "v")
k("HS06", 6, "How much larger than the unit or coil it serves must an auxiliary drain pan be?",
  ["At least 3 in larger", "At least 1 in larger", "At least 6 in larger", "The same size is enough"],
  "The auxiliary pan must be at least 3 in larger than the unit or coil dimensions (in width and length) so drips are caught.",
  "IMC 2024 307.2.3", "v")
k("HS07", 6, "A galvanized steel auxiliary drain pan must be at least:",
  ["24 gauge (0.0236 in)", "28 gauge", "30 gauge", "26 gauge"],
  "Galvanized sheet steel auxiliary pans must be at least 0.0236 in thick (24 gauge). Nonmetallic pans must be at least 0.0625 in thick.",
  "IMC 2024 307.2.3", "v")
k("HS08", 6, "Where must the separate drain from an auxiliary drain pan discharge?",
  ["To a conspicuous point where the occupants will notice it",
   "Into the primary condensate line, below the trap",
   "Into the nearest plumbing vent",
   "Into the attic insulation away from the unit"],
  "The auxiliary drain must end at a conspicuous point so occupants see water and know the primary drain is blocked.",
  "IMC 2024 307.2.3", "v")
k("HS09", 6, "A separate overflow drain line is connected to the equipment's own drain pan as the backup protection. Where must it connect?",
  ["At a higher level than the primary drain connection", "At a lower level than the primary drain connection",
   "At the same level, through a tee in the primary line", "Anywhere on the pan"],
  "The overflow drain connects to the pan above the primary drain connection, so it carries water only when the primary drain is blocked.",
  "IMC 2024 307.2.3", "v")
k("HS10", 6, "A condensate pump serves a furnace and coil in an attic. What must happen if the pump fails?",
  ["The equipment it serves must shut off automatically", "An alarm must sound but the unit keeps running",
   "The condensate must overflow into the auxiliary pan only", "Nothing; pumps need no failure control"],
  "Condensate pumps in uninhabitable spaces such as attics and crawl spaces must be connected so the appliance shuts off if the pump fails.",
  "IMC 2024 307.3", "v")
k("HS11", 6, "What does the IMC require on the condensate drain of a ductless mini-split indoor unit?",
  ["An inline check valve or a trap", "A 1 in minimum drain size", "A condensate pump in every case", "No trap of any kind"],
  "Ductless mini-split condensate drains need an inline check valve or a trap.",
  "IMC 2024 307.2.4.1", "v")
k("HS12", 6, "A condensing unit is set on a concrete slab on the ground. How high must the slab be above the adjoining grade?",
  ["At least 3 in", "At least 1 in", "At least 6 in", "At least 12 in"],
  "Equipment on the ground must sit on a level slab at least 3 in above grade (or be suspended at least 6 in above grade).",
  "IMC 2024 304.10", "v")
k("HS13", 6, "In a heat pump, which component changes the direction of refrigerant flow to switch between heating and cooling?",
  ["Reversing (four-way) valve", "Thermostatic expansion valve", "Accumulator", "Filter drier"],
  "The reversing valve sends the hot discharge gas to the indoor coil in heating and to the outdoor coil in cooling.",
  "Heat pump principles", "v")
k("HS14", 6, "In the heating mode of an air-source heat pump, the indoor coil acts as the:",
  ["Condenser", "Evaporator", "Accumulator", "Receiver"],
  "In heating, hot gas condenses in the indoor coil and gives off heat to the house. The outdoor coil becomes the evaporator.",
  "Heat pump principles", "v")
k("HS15", 6, "When an air-source heat pump goes into defrost, it usually:",
  ["Switches to the cooling mode so hot gas melts frost on the outdoor coil",
   "Shuts off the compressor and runs only the outdoor fan",
   "Opens the crankcase heater to warm the outdoor coil",
   "Reverses the indoor blower direction"],
  "In defrost the reversing valve shifts to cooling, sending hot gas to the outdoor coil; the outdoor fan normally stops and backup heat may come on to temper the supply air.",
  "Heat pump principles", "v")
k("HS16", 6, "On a heat pump thermostat, what does the \"emergency heat\" setting do?",
  ["Locks out the compressor and runs only the backup heat",
   "Runs the compressor and backup heat together at full output",
   "Turns off all heating for safety",
   "Runs the outdoor fan only"],
  "Emergency heat is used when the heat pump itself has failed. It stops the compressor and heats with the backup (often electric strip) heat alone.",
  "Heat pump principles", "v")
k("HS17", 6, "What is the main difference between a packaged unit and a split system?",
  ["A packaged unit has all major components in one cabinet; a split system has indoor and outdoor sections",
   "A packaged unit has no compressor",
   "A split system cannot provide heating",
   "A packaged unit is always water-cooled"],
  "In a packaged unit the compressor, condenser, evaporator and blower are in one cabinet, often on a roof or slab. A split system separates the indoor coil/air handler from the outdoor condensing unit with a line set.",
  "HVAC systems", "v")
k("HS18", 6, "In a typical split-system line set, which line is larger and insulated?",
  ["The suction line", "The liquid line", "The discharge line", "The condensate line"],
  "The suction (vapor) line carries cold, low-pressure vapor. It is larger and insulated to prevent heat gain and sweating.",
  "HVAC systems: line sets", "v")
k("HS19", 6, "In a chilled water system, how is the building air cooled?",
  ["Water cooled by a chiller is pumped to coils in air handlers",
   "Refrigerant is piped directly to every room",
   "Outdoor air is passed over wet pads",
   "Water from the cooling tower is piped directly to the room coils"],
  "A chiller cools water, and pumps send the chilled water to air handler or fan coil coils. The cooling tower rejects heat from the chiller's condenser.",
  "HVAC systems: chilled water", "v")
k("HS20", 6, "Under IMC 1102.2.1, a technician wants to top off a system with a refrigerant that has a different designation from the one in it. Which is required?",
  ["The equipment manufacturer must allow it, following the manufacturer's written instructions", "Nothing, if both refrigerants are HFCs", "Only that the system holds less than 6.6 lb", "Only a signed approval from the building owner"],
  "IMC 1102.2.1 lets different refrigerants be mixed only when conditions are met, starting with the equipment manufacturer allowing it in its written instructions. Mixing without approval can damage equipment and makes recovery and reclaim much harder.",
  "IMC 2024 1102.2.1", "v")
k("HS21", 6, "Exposed refrigerant piping in a passage area must be at least how high above the floor?",
  ["7 ft 3 in", "6 ft 8 in", "8 ft", "10 ft"],
  "Exposed refrigerant piping installed in open spaces where people walk must be at least 7 ft 3 in above the floor.",
  "IMC 2024 1109.2.1", "v")
k("HS22", 6, "What does the IMC require on refrigerant access ports located outdoors?",
  ["Locking, tamper-resistant caps", "Plastic dust caps only", "Brass caps painted red", "No caps are required"],
  "Outdoor refrigerant circuit access ports must have locking tamper-resistant caps (do not consider exceptions) to prevent refrigerant huffing and tampering.",
  "IMC 2024 1101.9", "v")

# ───────────────────────── 13 VENTILATION ─────────────────────────
k("VE01", 13, "What is the minimum distance from a mechanical outdoor air intake opening to a lot line?",
  ["10 ft", "3 ft", "6 ft", "25 ft"],
  "Outdoor air intakes must be at least 10 ft from lot lines and from buildings on the same lot.",
  "IMC 2024 401.4", "v")
k("VE02", 13, "An outdoor air intake cannot be placed 10 ft horizontally from a parking lot. How far above the parking lot must it be instead?",
  ["At least 25 ft vertically above", "At least 10 ft vertically above", "At least 15 ft vertically above", "At least 6 ft vertically above"],
  "Intakes must be 10 ft horizontally from streets, alleys, parking lots and loading docks, or at least 25 ft vertically above them.",
  "IMC 2024 401.4", "v")
k("VE03", 13, "When a space uses natural ventilation, what is the minimum openable area to the outdoors?",
  ["4% of the floor area", "2% of the floor area", "8% of the floor area", "10% of the floor area"],
  "Naturally ventilated spaces need openable area to the outdoors of at least 4% of the floor area being ventilated.",
  "IMC 2024 402.2", "v")
c("VE04", 13, "A 1,500 sq ft room is naturally ventilated. What minimum openable area to the outdoors is required?",
  ["60 sq ft", "30 sq ft", "120 sq ft", "150 sq ft"],
  "Minimum openable area = 4% of floor area = 0.04 x 1,500 = 60 sq ft.",
  "IMC 2024 402.2", "v")
c("VE05", 13, "A refrigeration machinery room is 600 sq ft and is normally occupied by 4 people. Using the area and occupant rates, what minimum continuous ventilation is required?",
  ["300 cfm", "80 cfm", "380 cfm", "120 cfm"],
  "Use the larger of 0.5 cfm per sq ft or 20 cfm per person. Area: 0.5 x 600 = 300 cfm. People: 20 x 4 = 80 cfm. The larger value, 300 cfm, governs. Adding them (380) is the trap.",
  "IMC 2024 1105.6.3.1", "v")
k("VE06", 13, "An open-flame gas water heater takes its combustion air from inside a refrigerant machinery room for an R-410A system. Is this allowed? (Do not consider exceptions.)",
  ["No, it is not allowed in the machinery room", "Yes, if the room has a refrigerant detector",
   "Yes, if the heater is at least 18 in above the floor", "Yes, if the room is ventilated at 0.5 cfm per sq ft"],
  "Open-flame fuel-burning appliances that use combustion air from the machinery room may not be installed in it. Leaked refrigerant can break down in a flame into toxic products.",
  "IMC 2024 1105.5", "v")
k("VE07", 13, "An environmental air exhaust outlet (such as a bathroom exhaust) must be at least how far from a property line?",
  ["3 ft", "10 ft", "6 ft", "30 ft"],
  "Environmental air exhaust must terminate at least 3 ft from property lines and operable openings, and 10 ft from mechanical air intakes (do not consider exceptions).",
  "IMC 2024 501.3.1", "v")
k("VE08", 13, "An exhaust outlet carrying flammable vapors must be at least how far from a property line?",
  ["30 ft", "10 ft", "3 ft", "15 ft"],
  "Exhaust outlets for flammable vapors must terminate at least 30 ft from property lines, 10 ft from operable openings and 10 ft above grade.",
  "IMC 2024 501.3.1", "v")

# ───────────────────────── 14 VENTING ─────────────────────────
k("VT01", 14, "What is the maximum developed length of a domestic clothes dryer exhaust duct, before reductions for fittings, under the IMC?",
  ["35 ft", "25 ft", "14 ft", "50 ft"],
  "The duct may not exceed 35 ft from the transition duct connection to the outlet terminal, reduced for each fitting (unless the dryer manufacturer's instructions allow a longer length).",
  "IMC 2024 504.9.4.1", "v")
c("VT02", 14, "A domestic dryer exhaust duct uses two 4-in-radius mitered 90-degree elbows. Using the IMC table, what is the maximum straight duct length left?",
  ["25 ft", "30 ft", "35 ft", "20 ft"],
  "Each 4-in-radius mitered 90 counts as 5 ft. Fittings: 2 x 5 = 10 ft. Maximum straight duct = 35 - 10 = 25 ft.",
  "IMC 2024 504.9.4.1, Table 504.9.4.1", "v")
k("VT03", 14, "What is the maximum length of a listed dryer exhaust transition duct?",
  ["8 ft", "4 ft", "14 ft", "35 ft"],
  "The transition duct must be a single length, listed to UL 2158A, not longer than 8 ft, and not concealed inside construction.",
  "IMC 2024 504.9.3", "v")
k("VT04", 14, "Which is NOT allowed at a clothes dryer exhaust termination?",
  ["A screen over the outlet", "A backdraft damper", "Termination on the outside of the building", "A hood listed for dryer exhaust"],
  "Dryer exhaust must terminate outdoors with a backdraft damper, and screens are prohibited because lint clogs them.",
  "IMC 2024 504.4", "v")
k("VT05", 14, "What is the minimum upward slope of a gas appliance vent connector toward the vent or chimney?",
  ["1/4 in per ft", "1/8 in per ft", "1/2 in per ft", "1 in per ft"],
  "Vent connectors must rise at least 1/4 in per ft with no dips or sags, so flue gases flow upward to the vent.",
  "IFGC 2024 503.10.8", "v")
c("VT06", 14, "A draft-hood appliance uses a single-wall metal vent connector into a vent that is 20 ft high. What is the maximum horizontal length of the connector?",
  ["15 ft", "20 ft", "10 ft", "7.5 ft"],
  "A horizontal single-wall connector may not be longer than 75% of the vent height: 0.75 x 20 = 15 ft. A Type B double-wall connector may be up to 100% (20 ft).",
  "IFGC 2024 503.10.9", "v")
k("VT07", 14, "A Type B gas vent must extend at least how far vertically above the highest draft hood or flue collar it serves?",
  ["5 ft", "2 ft", "3 ft", "10 ft"],
  "Type B and L gas vents must have at least 5 ft of vertical height above the highest connected draft hood or flue collar to develop draft.",
  "IFGC 2024 503.6.6", "v")
k("VT08", 14, "A 14-in gas vent passes through a roof. Where must it terminate?",
  ["At least 2 ft above the roof penetration and 2 ft above any part of the building within 10 ft horizontally",
   "At least 3 ft above the roof penetration and 2 ft above any part of the building within 10 ft horizontally",
   "At least 2 ft above the roof penetration only, regardless of nearby walls",
   "At the height in the roof-pitch table, the same as for an 8-in vent"],
  "Vents larger than 12 in (or closer than 8 ft to a vertical wall) must end at least 2 ft above where they pass through the roof and at least 2 ft higher than any part of the building within 10 ft horizontally. The roof-pitch table applies only to vents 12 in and smaller that are at least 8 ft from a wall.",
  "IFGC 2024 503.6.5", "v")

# ACR bank part B: areas 2 (BC), 4 (CT), 7 (PI), 8 (RP). Option 0 is correct.
# ───────────────────────── 2 BASIC REFRIGERATION COMPONENTS ─────────────────────────
k("BC01", 2, "A scroll compressor compresses refrigerant vapor using:",
  ["One fixed scroll and one orbiting scroll", "A piston moving up and down in a cylinder", "Two meshing helical rotors", "A high-speed impeller that throws the gas outward"],
  "In a scroll compressor the orbiting scroll moves against a fixed scroll, trapping gas in pockets that get smaller toward the center. A piston is a reciprocating compressor, meshing rotors are a screw compressor, and an impeller is a centrifugal compressor.", "Refrigeration principles: compressors")
k("BC02", 2, "Which compressor type uses two meshing helical rotors (male and female) to compress refrigerant?",
  ["Screw compressor", "Scroll compressor", "Reciprocating compressor", "Centrifugal compressor"],
  "A screw (rotary screw) compressor traps gas between two meshing helical rotors and squeezes it as the rotors turn. It is common in larger commercial and industrial systems.", "Refrigeration principles: compressors")
k("BC03", 2, "A centrifugal compressor raises refrigerant pressure by:",
  ["Speeding up the gas with a spinning impeller, then slowing it down", "Trapping gas between a fixed and an orbiting scroll", "Squeezing gas in a cylinder with a piston", "Trapping gas between two meshing rotors"],
  "A centrifugal compressor is a dynamic (kinetic) compressor: the impeller gives the gas high velocity, and the diffuser turns that velocity into pressure. It is used mainly in large water chillers.", "Refrigeration principles: compressors")
k("BC04", 2, "What is the main difference between a hermetic and a semi-hermetic compressor?",
  ["A semi-hermetic shell is bolted and can be opened for repair", "A hermetic compressor has an external motor and a shaft seal", "A semi-hermetic compressor is welded shut and cannot be repaired", "A hermetic compressor can only be a scroll compressor"],
  "Both have the motor inside the refrigerant circuit. A hermetic shell is welded shut and is replaced, not repaired; a semi-hermetic (accessible hermetic) has bolted covers so valves, pistons or the motor can be serviced. An external motor with a shaft seal is an open-drive compressor.", "Refrigeration principles: compressors")
k("BC05", 2, "Which type of condenser rejects heat by spraying water over the coil while a fan draws air through it?",
  ["Evaporative condenser", "Air-cooled condenser", "Shell-and-tube water-cooled condenser", "Tube-in-tube water-cooled condenser"],
  "An evaporative condenser cools the refrigerant coil by evaporating water on its surface into moving air. A water-cooled condenser passes water through tubes but does not spray it; an air-cooled condenser uses air only.", "Refrigeration principles: condensers")
k("BC06", 2, "In a refrigeration system with a TXV, where is the receiver installed and what does it do?",
  ["Liquid line after the condenser; it stores liquid refrigerant", "Suction line before the compressor; it traps liquid refrigerant", "Discharge line after the compressor; it separates oil", "Evaporator outlet; it measures superheat"],
  "The receiver sits between the condenser and the metering device and holds liquid refrigerant so the system can handle changing loads and pump-down. The part in the suction line that traps liquid is the accumulator.", "Refrigeration principles: system components")
k("BC07", 2, "What happens to the refrigerant inside a working evaporator?",
  ["Liquid refrigerant boils and absorbs heat", "Vapor refrigerant condenses and gives off heat", "Liquid refrigerant is subcooled below saturation", "Vapor refrigerant is compressed to a higher pressure"],
  "The evaporator is where the low-pressure liquid boils (evaporates) and absorbs heat from the air or product being cooled. Condensing and giving off heat happens in the condenser.", "Refrigeration principles: evaporators")
k("BC08", 2, "A thermostatic expansion valve (TXV) is designed to keep which value nearly constant?",
  ["Evaporator superheat", "Condenser subcooling", "Discharge pressure", "Compressor amperage"],
  "A TXV opens or closes to hold a set superheat at the evaporator outlet, using its sensing bulb on the suction line near the evaporator outlet. It feeds more refrigerant when superheat rises and less when superheat falls.", "Refrigeration principles: metering devices")
k("BC09", 2, "Which statement about a fixed orifice (piston) or capillary tube metering device is correct?",
  ["It has no moving parts and does not modulate to hold superheat as the load changes", "It keeps evaporator superheat constant as the load changes", "It needs a sensing bulb strapped to the suction line", "It is opened and closed by a stepper motor and controller"],
  "A fixed metering device is just a fixed restriction, so flow depends on the pressure difference and the charge, not on load. That is why the charge must be accurate. Holding superheat with a bulb is a TXV; a stepper motor is an EEV.", "Refrigeration principles: metering devices")
k("BC10", 2, "An electronic expansion valve (EEV) is usually positioned by:",
  ["A stepper motor driven by an electronic controller", "A sensing bulb filled with refrigerant charge", "A fixed orifice sized for full load", "Spring pressure set only by the factory"],
  "An EEV is driven by a stepper motor. A controller reads temperature and/or pressure sensors and moves the valve to hold the target (usually superheat). A sensing bulb is used on a TXV.", "Refrigeration principles: metering devices")
k("BC11", 2, "A suction line accumulator is installed to:",
  ["Keep liquid refrigerant from reaching the compressor", "Store extra liquid refrigerant ahead of the TXV", "Remove moisture and acid from the refrigerant", "Raise the subcooling of the liquid line"],
  "The accumulator sits in the suction line before the compressor and catches liquid floodback (for example during heat pump defrost) so the compressor is not damaged. Storing liquid ahead of the TXV is the receiver's job; removing moisture is the filter-drier's job.", "Refrigeration principles: system components")
k("BC12", 2, "What is the main job of a liquid-line filter-drier?",
  ["Remove moisture, acid and dirt from the refrigerant", "Separate oil from the discharge gas", "Store liquid refrigerant during pump-down", "Measure the refrigerant flow to the evaporator"],
  "The filter-drier uses a desiccant to absorb moisture and acid and a filter to catch particles, protecting the metering device and compressor. It is normally installed in the liquid line and should normally be replaced whenever the system is opened (good service practice).", "Refrigeration principles: system components")
k("BC13", 2, "The moisture indicator in a liquid-line sight glass shows:",
  ["Whether there is too much moisture in the refrigerant", "The exact amount of refrigerant in the system", "The compressor oil level", "The evaporator superheat"],
  "The indicator element changes color when the refrigerant is wet, telling the technician to change the filter-drier and evacuate as needed. Bubbles in the glass can point to low charge or a restriction, but the glass never measures charge exactly.", "Refrigeration principles: system components")
k("BC14", 2, "Refrigerants such as R-32 and R-454B are in which ASHRAE 34 safety group, used by IMC Table 1103.1?",
  ["A2L: lower toxicity, lower flammability", "A1: lower toxicity, no flame propagation", "B1: higher toxicity, no flame propagation", "A3: lower toxicity, higher flammability"],
  "IMC 1103.1 classifies refrigerants by ASHRAE 34. The letter is toxicity (A lower, B higher) and the number is flammability; A2L means mildly flammable. R-410A, by comparison, is A1.", "IMC 2024 1103.1 (ASHRAE 34)")

# ───────────────────────── 4 CONTROLS ─────────────────────────
k("CT01", 4, "On an older electromechanical heating thermostat, what is the purpose of the heat anticipator?",
  ["Shut the burner off a little early to prevent overshoot", "Delay the indoor fan until the heat exchanger warms up", "Lock out the burner after three failed ignitions", "Switch the system from heating to cooling automatically"],
  "The heat anticipator is a small heater in the thermostat that warms the bimetal so the burner stops just before the room reaches set point; the heat left in the furnace finishes the job. It is set to match the current draw of the heating control circuit (gas valve).", "Controls: thermostats")
k("CT02", 4, "On a standard 24 V thermostat, which terminal energizes the indoor blower (fan) relay?",
  ["G", "Y", "W", "C"],
  "G calls for the indoor fan, Y calls for cooling (compressor contactor), W calls for heat, R is 24 V hot and C is the 24 V common.", "Controls: thermostats")
k("CT03", 4, "A low-pressure switch on an air conditioner opens its contacts when:",
  ["Suction pressure falls below its setting", "Discharge pressure rises above its setting", "Supply air temperature gets too high", "The condensate pan fills with water"],
  "The low-pressure switch senses suction pressure and stops the compressor on loss of charge, a restriction, or very low airflow over the evaporator. High discharge pressure is the job of the high-pressure switch.", "Controls: pressure and safety")
k("CT04", 4, "A high-pressure switch keeps tripping on a cooling system. Which of these is a likely cause?",
  ["A dirty condenser coil or a failed condenser fan", "A dirty indoor air filter", "A low refrigerant charge", "A restricted liquid-line filter-drier"],
  "A dirty condenser or a stopped condenser fan cannot reject heat, so head pressure climbs until the high-pressure switch opens. A dirty filter, low charge and a restriction all tend to LOWER pressures.", "Controls: pressure and safety")
k("CT05", 4, "An oil pressure safety switch on a semi-hermetic compressor responds to:",
  ["Net oil pressure: oil pump outlet pressure minus crankcase pressure", "Oil pump outlet pressure only", "Crankcase pressure only", "Discharge pressure minus suction pressure"],
  "The oil safety switch compares oil pump pressure to crankcase (suction) pressure, because only the difference pushes oil through the bearings. Reading pump pressure alone would look fine even with no real lubrication.", "Controls: pressure and safety")
k("CT06", 4, "Why does an oil pressure safety switch have a built-in time delay?",
  ["To let oil pressure build up after the compressor starts", "To keep the compressor off for 5 minutes after a stop", "To let the crankcase heater warm the oil first", "To give the condenser fan time to start"],
  "At start-up net oil pressure is low for a short time. The time delay lets pressure build before the switch can trip; if pressure does not build within the delay, the switch stops the compressor. The delay length depends on the switch, so check the manufacturer's data.", "Controls: pressure and safety")
k("CT07", 4, "On a gas furnace, the high-limit switch opens when:",
  ["The temperature in the heat exchanger area gets too high", "The flame is not proven within the trial time", "The draft inducer fails to start", "The return air filter is removed"],
  "The limit switch is a temperature safety. It shuts off the burner if the furnace overheats, often from a dirty filter, closed registers or a failed blower. Flame proving and draft proving are done by the flame sensor and pressure switch.", "Controls: temperature and safety")
k("CT08", 4, "A flame rollout switch on a furnace is mounted near the burners to detect:",
  ["Flames coming out of the combustion chamber opening", "Too little gas pressure at the manifold", "Too much temperature rise across the heat exchanger", "A loss of 24 V power to the gas valve"],
  "A rollout switch opens when flame rolls out of the burner area, usually from a blocked heat exchanger or vent. It is a safety that should not be bypassed; find the blockage before resetting it.", "Controls: temperature and safety")
k("CT09", 4, "A furnace flame sensor using flame rectification produces a signal measured in:",
  ["Microamps of DC current", "Millivolts of DC voltage", "Amps of AC current", "Ohms of resistance"],
  "The flame conducts a tiny current and acts like a rectifier, so the control sees a small DC current measured in microamps. A thermocouple produces millivolts. The minimum signal differs by control, so check the manufacturer's data.", "Controls: flame safety")
k("CT10", 4, "During defrost on a typical air-source heat pump, what does the outdoor fan do?",
  ["Stops, while the reversing valve switches to cooling mode", "Runs at high speed to blow off the frost", "Reverses direction to pull warm air across the coil", "Keeps running while the compressor stops"],
  "In defrost, the reversing valve shifts so hot gas goes to the outdoor coil, and the outdoor fan stops so the heat stays in the coil and melts the frost. Defrost ends on coil temperature or a time limit.", "Controls: defrost")
k("CT11", 4, "An air-side economizer saves energy by:",
  ["Using cool outdoor air for cooling instead of running the compressor", "Recovering heat from the exhaust air into the supply air", "Reducing the fan speed when the building is empty", "Raising the thermostat set point at night"],
  "When outdoor air is cool and dry enough, the economizer opens the outdoor air damper so outside air does the cooling ('free cooling'). Heat recovery and night setback are different energy measures.", "Controls: general")
k("CT12", 4, "Under IMC 307.2.3, if a water-level (float) switch is used as the auxiliary protection instead of a separate drain, what must the switch do when it trips?",
  ["Shut off the equipment served", "Sound an alarm only", "Start a condensate pump", "Turn off the outdoor unit fan only"],
  "IMC 307.2.3 lets a listed (UL 508) water-level switch be used in an auxiliary pan or in the primary drain/overflow line or equipment pan, but it must shut off the equipment when the water level rises. An alarm alone does not meet the code.", "IMC 2024 307.2.3")
k("CT13", 4, "In a pump-down control system, the thermostat is satisfied. What happens next?",
  ["The liquid-line solenoid closes and the compressor runs until the low-pressure control opens", "The compressor stops at once and the solenoid stays open", "The low-pressure control opens the liquid-line solenoid", "The high-pressure control stops the compressor"],
  "In pump-down, the thermostat controls the liquid-line solenoid, not the compressor. When it closes, the compressor pumps the refrigerant into the condenser/receiver until suction pressure drops and the low-pressure control stops it.", "Controls: pressure and temperature")
k("CT14", 4, "What is the purpose of an anti-short-cycle time-delay relay on a compressor circuit?",
  ["Keep the compressor from restarting before pressures equalize", "Keep the compressor running for a minimum time on every call", "Delay the indoor fan after the compressor stops", "Restart the compressor right after a power outage"],
  "After the compressor stops, the delay keeps it off for a few minutes so high and low side pressures can equalize. Starting against high head pressure can stall the motor and trip overloads. Delay times vary by control.", "Controls: general")
k("CT15", 4, "On a residential condensing unit contactor, which statement is correct?",
  ["The coil runs on 24 V control voltage and the contacts switch line voltage", "The coil runs on line voltage and the contacts switch 24 V", "The coil and contacts both run on 24 V", "The contacts are connected in series with the thermostat"],
  "The thermostat's Y circuit sends 24 V to the contactor coil. When the coil pulls in, the contacts connect line voltage (L1/L2 line side) to the compressor and fan (T1/T2 load side).", "Controls: general")
c("CT16", 4, "A walk-in cooler thermostat cuts in (starts cooling) at 38°F and cuts out (stops) at 34°F. What is the differential?",
  ["4°F", "2°F", "36°F", "72°F"],
  "Differential = cut-in minus cut-out = 38°F - 34°F = 4°F. The 36°F answer is the average, not the differential.", "Controls: temperature")

# ───────────────────────── 7 PIPING ─────────────────────────
k("PI01", 7, "Under IMC Table 307.2.2, what is the minimum condensate drain size for a 100-ton cooling unit?",
  ["1-1/2 in", "1-1/4 in", "2 in", "1 in"],
  "Table 307.2.2: over 40 to 90 tons = 1-1/4 in; over 90 to 125 tons = 1-1/2 in; over 125 to 250 tons = 2 in. 100 tons falls in the over 90 to 125 tons row.", "IMC 2024 Table 307.2.2")
c("PI02", 7, "A horizontal condensate drain runs 48 ft. Using the IMC minimum slope, how much lower must the end be than the start?",
  ["6 in", "4 in", "12 in", "1-1/2 in"],
  "IMC 307.2.1 minimum slope = 1/8 in per ft. 48 ft x 1/8 in/ft = 6 in. Using 1/4 in per ft gives the 12 in trap answer.", "IMC 2024 307.2.1")
k("PI03", 7, "Which statement about condensate drain pipe size meets IMC 307.2.2?",
  ["Not smaller than 3/4 in, and not reduced in size along the run", "Not smaller than 1/2 in, and may be reduced at the end", "Same size as the unit's drain fitting, whatever that size is", "Not smaller than 1 in for any unit"],
  "IMC 307.2.2 sets a 3/4 in minimum and does not allow the drain to decrease in size from the drain pan connection to the discharge point. Bigger units need bigger pipe per Table 307.2.2.", "IMC 2024 307.2.2")
k("PI04", 7, "Under IFGC Table 415.1, what is the maximum support spacing for 3/4 in steel gas pipe?",
  ["8 ft", "6 ft", "10 ft", "4 ft"],
  "Table 415.1: 1/2 in steel pipe = 6 ft; 3/4 in or 1 in = 8 ft; 1-1/4 in and larger horizontal = 10 ft. 4 ft is for 1/2 in OD tubing.", "IFGC 2024 415.1")
c("PI05", 7, "A gas piping system will operate at a maximum working pressure of 5 psig. What is the minimum test pressure under IFGC 406.4.1?",
  ["7.5 psig", "3 psig", "5 psig", "10 psig"],
  "IFGC 406.4.1: test at not less than 1.5 x the maximum working pressure, and never less than 3 psig. 1.5 x 5 psig = 7.5 psig, which is above 3 psig, so 7.5 psig governs.", "IFGC 2024 406.4.1")
k("PI06", 7, "Under IFGC 409.5.1, the shutoff valve for a gas appliance must be in the same room as the appliance and within what distance of it?",
  ["6 ft", "3 ft", "10 ft", "25 ft"],
  "IFGC 409.5.1 requires an accessible shutoff valve in the same room, not more than 6 ft from the appliance, installed upstream of the union, connector or quick-disconnect.", "IFGC 2024 409.5.1")
k("PI07", 7, "Underground plastic gas pipe needs a tracer wire. Under IFGC 404.17.1, what is the minimum tracer wire?",
  ["Yellow insulated copper, 18 AWG or larger", "Bare copper, 14 AWG or larger", "Red insulated aluminum, 12 AWG or larger", "Any color steel wire, 10 AWG or larger"],
  "IFGC 404.17.1 requires an insulated copper tracer wire, not smaller than 18 AWG, with yellow insulation, so the plastic pipe can be found later. Plastic gas pipe is allowed outdoors underground only.", "IFGC 2024 404.17.1")
k("PI08", 7, "Under IMC 1109.2.3, where may refrigerant piping NOT be installed?",
  ["Inside an elevator shaft", "Concealed above a dropped ceiling in an office", "Exposed in a mechanical room", "Inside a wall of a storage room"],
  "IMC 1109.2.3 does not allow refrigerant piping in an elevator, dumbwaiter or other shaft with moving objects, exposed in fire-rated exit access corridors or interior exit stairways, or in exit ramps and exit passageways.", "IMC 2024 1109.2.3")
k("PI09", 7, "Under IMC 1109.2.7, refrigerant piping outside the equipment room must be identified at intervals of not more than:",
  ["20 ft", "10 ft", "25 ft", "50 ft"],
  "IMC 1109.2.7 requires refrigerant pipe identification at intervals not over 20 ft for piping outside the machinery or equipment room.", "IMC 2024 1109.2.7")
k("PI10", 7, "Under IMC 1109.6.1, stop valves are required at the compressor suction inlet and discharge outlet when a system contains more than how much refrigerant?",
  ["6.6 lb", "3 lb", "20 lb", "100 lb"],
  "IMC 1109.6.1 requires stop valves at listed points (including compressor suction and discharge) on systems with more than 6.6 lb of refrigerant. Systems over 100 lb need additional valves under 1109.6.2.", "IMC 2024 1109.6.1")
k("PI11", 7, "Under IMC 1110.3.1, which gas must NOT be used to pressure test refrigerant piping?",
  ["Oxygen", "Dry nitrogen", "Argon", "Helium"],
  "IMC 1110.3.1 prohibits oxygen, air, combustible gases and mixtures of them as test gases. Oxygen can explode when it meets compressor oil. Dry nitrogen is the normal choice.", "IMC 2024 1110.3.1")
k("PI12", 7, "Under IMC 1110.6, a refrigerant piping strength test must hold the test pressure for at least:",
  ["10 minutes", "1 minute", "30 minutes", "24 hours"],
  "IMC 1110.6 requires the test pressure to be held for not less than 10 minutes, at not less than the lower of the lowest design pressure or the lowest relief device setting.", "IMC 2024 1110.6")
k("PI13", 7, "Why should a technician flow low-pressure dry nitrogen through copper refrigerant tubing while brazing?",
  ["To keep copper oxide scale from forming inside the tube", "To cool the joint so the filler metal sets faster", "To pressure test the joint while it is being made", "To blow flux into the joint"],
  "Hot copper reacts with oxygen and forms black oxide scale inside the pipe. The scale breaks loose and can plug metering devices, screens and filter-driers. A slow nitrogen purge pushes the air out so no oxide forms.", "Refrigeration principles: brazing practice")

# ───────────────────────── 8 REFRIGERATION PRINCIPLES ─────────────────────────
k("RP01", 8, "Heat that changes the temperature of a substance, which you can measure with a thermometer, is called:",
  ["Sensible heat", "Latent heat", "Specific heat", "Heat of compression"],
  "Sensible heat changes temperature without changing state. Latent heat changes state (for example liquid to vapor) without changing temperature.", "Refrigeration principles: heat")
k("RP02", 8, "Refrigerant boiling in an evaporator absorbs a large amount of heat while its temperature stays the same. This heat is called:",
  ["Latent heat of vaporization", "Sensible heat", "Latent heat of fusion", "Superheat"],
  "Changing liquid to vapor at constant temperature absorbs latent heat of vaporization. Latent heat of fusion is for melting or freezing. Superheat is sensible heat added after all the liquid has boiled.", "Refrigeration principles: heat")
k("RP03", 8, "One British thermal unit (Btu) is the heat needed to:",
  ["Raise 1 lb of water by 1°F", "Raise 1 gal of water by 1°F", "Raise 1 lb of water by 1°C", "Melt 1 lb of ice at 32°F"],
  "By definition, 1 Btu raises 1 pound of water 1°F. That is why water's specific heat is 1 Btu/lb°F. Melting 1 lb of ice takes 144 Btu.", "Refrigeration principles: heat")
k("RP04", 8, "Heat passing through the wall of a copper evaporator tube from the outside surface to the refrigerant inside is mainly an example of:",
  ["Conduction", "Convection", "Radiation", "Evaporation"],
  "Conduction is heat moving through a solid from molecule to molecule. Convection is heat carried by a moving fluid (air or water), and radiation is heat carried by infrared waves through space.", "Refrigeration principles: heat transfer")
k("RP05", 8, "For a saturated refrigerant (liquid and vapor together), what happens to its boiling temperature when the pressure is raised?",
  ["It rises", "It falls", "It stays the same", "It drops to the outdoor temperature"],
  "At saturation, pressure and temperature are tied together: higher pressure means higher boiling (saturation) temperature. This is why a P-T chart works, and why the high side condenses at a higher temperature than the evaporator boils.", "Refrigeration principles: pressure-temperature relationship")
c("RP06", 8, "The suction pressure converts to a saturation temperature of 45°F on the P-T chart. The suction line temperature at the evaporator outlet is 55°F. What is the superheat?",
  ["10°F", "45°F", "55°F", "100°F"],
  "Superheat = actual vapor temperature - saturation temperature = 55°F - 45°F = 10°F. Superheat is heat added to the vapor after all the liquid has boiled.", "Refrigeration principles: superheat")
c("RP07", 8, "The head pressure converts to a condensing (saturation) temperature of 120°F. The liquid line temperature at the condenser outlet is 105°F. What is the subcooling?",
  ["15°F", "105°F", "120°F", "225°F"],
  "Subcooling = saturation temperature - actual liquid temperature = 120°F - 105°F = 15°F. Subcooling is heat removed from the liquid after it has fully condensed.", "Refrigeration principles: subcooling")
c("RP08", 8, "A gauge reads 120 psig. What is the absolute pressure? (Use 14.7 psi atmospheric pressure.)",
  ["134.7 psia", "105.3 psia", "120 psia", "8.2 psia"],
  "Absolute pressure = gauge pressure + atmospheric pressure = 120 + 14.7 = 134.7 psia. Subtracting gives the 105.3 trap.", "Refrigeration principles: pressure")
c("RP09", 8, "A compressor has a suction pressure of 65 psig and a discharge pressure of 260 psig. What is the compression ratio? (Use 14.7 psi atmospheric pressure.)",
  ["About 3.4 to 1", "4.0 to 1", "About 2.5 to 1", "About 5.4 to 1"],
  "Compression ratio uses absolute pressures. Discharge: 260 + 14.7 = 274.7 psia. Suction: 65 + 14.7 = 79.7 psia. Ratio = 274.7 / 79.7 = 3.447, about 3.4 to 1. Using gauge pressures gives the wrong 4.0 to 1.", "Refrigeration principles: compression ratio")
c("RP10", 8, "How many Btu are needed to heat 50 gallons of water from 60°F to 120°F? (Water weighs 8.33 lb/gal.)",
  ["About 25,000 Btu", "About 3,000 Btu", "About 6,000 Btu", "About 50,000 Btu"],
  "Weight = 50 gal x 8.33 lb/gal = 416.5 lb. Temperature rise = 120 - 60 = 60°F. Heat = 416.5 lb x 1 Btu/lb°F x 60°F = 24,990 Btu, about 25,000 Btu. Forgetting the weight per gallon gives 3,000 Btu.", "Refrigeration principles: sensible heat of water")
c("RP11", 8, "Chilled water flows through a coil at 20 gpm and its temperature rises 10°F. About how much heat does the water pick up?",
  ["100,000 Btu/h", "10,000 Btu/h", "200 Btu/h", "1,000,000 Btu/h"],
  "Q = gpm x 500 x dT = 20 x 500 x 10 = 100,000 Btu/h. The 500 comes from 8.33 lb/gal x 60 min/h x 1 Btu/lb°F.", "Refrigeration principles: water heat transfer")
c("RP12", 8, "A walk-in cooler load is 42,000 Btu/h. How many tons of refrigeration is that?",
  ["3.5 tons", "4.2 tons", "3.0 tons", "2.8 tons"],
  "1 ton = 12,000 Btu/h. 42,000 / 12,000 = 3.5 tons.", "Refrigeration principles: ton of refrigeration")
c("RP13", 8, "One ton of refrigeration is based on melting 1 ton (2,000 lb) of ice at 32°F in 24 hours. With a latent heat of fusion of 144 Btu/lb, how many Btu is that per day?",
  ["288,000 Btu", "12,000 Btu", "144,000 Btu", "2,000 Btu"],
  "2,000 lb x 144 Btu/lb = 288,000 Btu per 24 hours. Divided by 24 h = 12,000 Btu/h, the definition of one ton.", "Refrigeration principles: ton of refrigeration")

# Part C: areas 3 (Combustion air), 9 (Safety), 10 (Service), 11 (Testing), 12 (Texas laws and rules)
# Option 0 is always correct. Code/law numbers only from code_facts.md / facts.md (non-UNCERTAIN items).

# ───────────── 3 COMBUSTION AIR (IFGC 2024 304) ─────────────
c("CA01", 3, "A room holds a 100,000 Btu/h furnace and a 40,000 Btu/h water heater. Using the standard method, what is the minimum room volume needed to supply all combustion air from indoors?",
  ["7,000 cu ft", "5,000 cu ft", "2,800 cu ft", "14,000 cu ft"],
  "Standard method: 50 cu ft per 1,000 Btu/h of total input. Total input = 100,000 + 40,000 = 140,000 Btu/h. 140,000 / 1,000 = 140; 140 x 50 = 7,000 cu ft. Trap: sizing only for the furnace gives 5,000 cu ft.",
  "IFGC 2024 304.5.1", "v")
c("CA02", 3, "Two rooms on the same story are joined to get enough indoor combustion air for appliances with a total input of 120,000 Btu/h. What is the minimum free area of EACH of the two openings?",
  ["120 sq in", "100 sq in", "60 sq in", "240 sq in"],
  "Same story: 1 sq in per 1,000 Btu/h for each opening, with a 100 sq in minimum. 120,000 / 1,000 = 120 sq in, which is more than 100, so 120 sq in each.",
  "IFGC 2024 304.5.3.1", "v")
c("CA03", 3, "Two rooms on the same story are joined for indoor combustion air. Total appliance input is 60,000 Btu/h. What is the minimum free area of EACH opening?",
  ["100 sq in", "60 sq in", "120 sq in", "15 sq in"],
  "1 sq in per 1,000 Btu/h gives 60,000 / 1,000 = 60 sq in, but each opening must be at least 100 sq in. So 100 sq in governs. Trap: stopping at 60 sq in.",
  "IFGC 2024 304.5.3.1", "v")
c("CA04", 3, "Indoor combustion air is taken from a room on a different story. Total appliance input is 90,000 Btu/h. What is the minimum total free area of the openings?",
  ["180 sq in", "90 sq in", "100 sq in", "45 sq in"],
  "Between different stories the rule is 2 sq in per 1,000 Btu/h. 90,000 / 1,000 = 90; 90 x 2 = 180 sq in. Trap: using the same-story rate of 1 sq in per 1,000 Btu/h.",
  "IFGC 2024 304.5.3.2", "v")
c("CA05", 3, "Outdoor combustion air comes through two vertical ducts for appliances totaling 120,000 Btu/h. The openings have metal louvers and the louver free area is not known. What is the minimum GROSS louver area of EACH opening?",
  ["40 sq in", "30 sq in", "120 sq in", "60 sq in"],
  "Direct or vertical duct: 1 sq in per 4,000 Btu/h, so free area = 120,000 / 4,000 = 30 sq in each. Metal louvers of unknown design count as 75% free area, so gross area = 30 / 0.75 = 40 sq in. Trap: giving the free area (30) instead of the gross louver size.",
  "IFGC 2024 304.6.1; 304.10", "v")
c("CA06", 3, "Outdoor combustion air is brought in through two HORIZONTAL ducts for appliances totaling 100,000 Btu/h. What is the minimum free area of EACH duct opening?",
  ["50 sq in", "25 sq in", "34 sq in", "100 sq in"],
  "Horizontal ducts need 1 sq in per 2,000 Btu/h. 100,000 / 2,000 = 50 sq in each. Trap: 25 sq in uses the vertical-duct rate of 1 per 4,000.",
  "IFGC 2024 304.6.1", "v")
c("CA07", 3, "A single outdoor combustion air opening is used for appliances totaling 150,000 Btu/h. The vent connectors have a total cross-sectional area of 28 sq in. What is the minimum free area of the opening?",
  ["50 sq in", "38 sq in", "75 sq in", "150 sq in"],
  "One permanent opening needs 1 sq in per 3,000 Btu/h: 150,000 / 3,000 = 50 sq in. It also may not be smaller than the total area of the vent connectors: 28 sq in is less than 50 sq in, so 50 sq in governs.",
  "IFGC 2024 304.6.2", "v")
k("CA08", 3, "When two combustion air openings are used, where must they be placed?",
  ["One within 12 in of the top of the room and one within 12 in of the bottom", "Both within 12 in of the floor", "Both within 18 in of the ceiling", "One within 3 ft of the top and one within 3 ft of the bottom"],
  "The two-opening methods put one opening within 12 in of the top and one within 12 in of the bottom of the space, so hot air leaves high and fresh air enters low. For indoor (combining-space) openings, each opening must also have a minimum dimension of 3 in (304.5.3.1).",
  "IFGC 2024 304.5.3.1; 304.6.1", "v")

# ───────────── 9 SAFETY ─────────────
k("SF01", 9, "A worker's finger is amputated on the job. Under OSHA, the employer must report it to OSHA within:",
  ["24 hours", "8 hours", "7 days", "30 days"],
  "An amputation, an in-patient hospitalization or the loss of an eye must be reported within 24 hours. A work-related death must be reported within 8 hours.",
  "29 CFR 1904.39", "v")
k("SF02", 9, "After learning of a recordable injury, how long does the employer have to enter it on the OSHA 300 Log and 301 form?",
  ["7 calendar days", "24 hours", "30 calendar days", "Until the end of the year"],
  "A recordable case must be entered on the 300 Log and 301 incident report within 7 calendar days of learning about it. Trap: 24 hours is the reporting deadline for serious events, not the recording deadline.",
  "29 CFR 1904.29(b)(3)", "v")
k("SF03", 9, "During what period must the OSHA 300A annual summary be posted at the workplace?",
  ["February 1 to April 30", "January 1 to March 31", "All year long", "March 1 to May 31"],
  "The 300A summary of the previous year is posted from February 1 to April 30 where employees can see it.",
  "29 CFR 1904.32", "v")
k("SF04", 9, "How long must OSHA injury and illness records be kept?",
  ["5 years after the end of the calendar year they cover", "3 years after the end of the calendar year they cover", "1 year after the injury", "Until the employee leaves the company"],
  "OSHA 300 Logs, 300A summaries and 301 forms are kept for 5 years after the end of the year they cover. Do not confuse this with the 3-year TDLR rule for job records.",
  "29 CFR 1904.33", "v")
k("SF05", 9, "An HVAC company had no more than 10 employees at any time during all of last year. Which statement is correct?",
  ["It need not keep OSHA injury records unless asked, but it must still report deaths and serious injuries", "It is fully exempt from every part of OSHA Part 1904", "It must keep OSHA 300 Logs but need not report anything", "It must post the 300A summary but need not report deaths"],
  "Small employers with 10 or fewer employees do not have to keep the 300 records unless OSHA or BLS asks. They must still report fatalities and serious injuries under 1904.39.",
  "29 CFR 1904.1; 1904.39", "v")
k("SF06", 9, "You have turned off and locked out the disconnect for a condensing unit. What should you do BEFORE touching any wiring?",
  ["Verify zero voltage with a meter you have checked on a known live source", "Turn the thermostat off and start work", "Remove your lock so others can test the unit", "Touch the wire quickly with the back of your hand"],
  "Lockout is not finished until you prove the circuit is dead. Test the meter on a known live source, test the circuit, then test the meter again (live-dead-live). Capacitors can also hold a charge and must be discharged safely.",
  "Electrical safety; lockout/tagout practice", "v")
k("SF07", 9, "While brazing refrigerant tubing, a slow flow of gas is passed through the pipe to stop scale (oxides) from forming inside. Which gas should be used?",
  ["Dry nitrogen", "Oxygen", "Compressed shop air", "Acetylene"],
  "Dry nitrogen is inert and keeps oxygen away from the hot copper. Never use oxygen in a refrigerant system: oil and oxygen under pressure can explode. The IMC also bans oxygen as a test gas.",
  "Brazing practice; IMC 2024 1110.3.1", "v")
k("SF08", 9, "A rooftop unit sits 6 ft from a roof edge where the drop to the next level is 12 ft. What does the IMC require?",
  ["A guard that extends at least 30 in beyond each end of the unit", "Nothing, because the unit is more than 30 in from the edge", "A guard only if the roof slope is over 4:12", "A warning sign 10 ft from the edge"],
  "When equipment needing service is within 10 ft of a roof edge and the drop is more than 30 in, a guard is required. It must extend at least 30 in past each end of the equipment.",
  "IMC 2024 304.11", "v")
k("SF09", 9, "A large refrigerant leak happens in a basement equipment room. What is the main danger to a technician who goes in?",
  ["Suffocation, because refrigerant vapor is heavier than air and pushes oxygen out of low areas", "Frostbite to the lungs from breathing cold vapor", "Radiation from the refrigerant", "The refrigerant raising the oxygen level"],
  "Most refrigerant vapors are heavier than air and collect in low places, lowering the oxygen level. You may not smell or see it. Ventilate and check the air before entering. Also keep open flames away: some refrigerants break down into toxic gases in a flame.",
  "Refrigerant safety", "v")

# ───────────── 10 SERVICE ─────────────
c("SV01", 10, "The suction line at the outdoor unit measures 52°F. The suction pressure converts on the P-T chart to a saturation temperature of 40°F. What is the superheat?",
  ["12°F", "92°F", "40°F", "52°F"],
  "Superheat = actual suction line temperature - saturation (evaporating) temperature = 52 - 40 = 12°F. Trap: adding the two numbers.",
  "Refrigeration principles: superheat", "v")
c("SV02", 10, "The head pressure converts on the P-T chart to a condensing temperature of 110°F. The liquid line measures 98°F. What is the subcooling?",
  ["12°F", "208°F", "98°F", "22°F"],
  "Subcooling = condensing (saturation) temperature - liquid line temperature = 110 - 98 = 12°F.",
  "Refrigeration principles: subcooling", "v")
k("SV03", 10, "On most split AC systems, which method is normally used to check the refrigerant charge?",
  ["Superheat for a fixed orifice (piston); subcooling for a TXV", "Subcooling for a fixed orifice; superheat for a TXV", "Superheat for both types", "Suction pressure alone for both types"],
  "A TXV holds superheat nearly constant, so superheat cannot show its charge; subcooling is used. A fixed orifice lets superheat change with charge, so superheat is used. Always follow the manufacturer's charging chart or label (field practice).",
  "Refrigeration service practice", "o")
k("SV04", 10, "A fixed-orifice system has HIGH superheat, LOW subcooling and low suction pressure. Indoor airflow is correct. What is the most likely problem?",
  ["Low refrigerant charge (undercharge)", "Overcharge", "Dirty condenser coil", "Non-condensables in the system"],
  "Too little refrigerant starves the evaporator (high superheat) and leaves little liquid to subcool in the condenser (low subcooling). Look for a leak before adding refrigerant.",
  "Refrigeration diagnostics", "v")
k("SV05", 10, "A fixed-orifice system has LOW superheat, HIGH subcooling and high head pressure. Airflow and the condenser coil are fine. What is the most likely problem?",
  ["Overcharge", "Undercharge", "Restricted liquid line drier", "Low indoor airflow only"],
  "Extra refrigerant backs up in the condenser (high subcooling and high head) and floods the evaporator (low superheat). This can send liquid back to the compressor.",
  "Refrigeration diagnostics", "v")
k("SV06", 10, "A TXV system shows LOW suction pressure, HIGH superheat and HIGH subcooling. What is the most likely cause?",
  ["A restriction in the liquid line or metering device", "Undercharge", "Overcharge", "A dirty condenser coil"],
  "Liquid stacks up behind the restriction (high subcooling) while the evaporator is starved (high superheat, low suction). An undercharge would give LOW subcooling. Check for a temperature drop across the filter drier or a stuck TXV.",
  "Refrigeration diagnostics", "v")
c("SV07", 10, "A single-phase compressor reads 3.0 ohms from Common to Start and 0.8 ohms from Common to Run. What should it read from Start to Run?",
  ["3.8 ohms", "2.2 ohms", "0.8 ohms", "3.0 ohms"],
  "Start and run windings are in series between S and R, so S-R = C-S + C-R = 3.0 + 0.8 = 3.8 ohms. S-R is always the highest of the three readings.",
  "Electrical: compressor windings", "v")
c("SV08", 10, "An unmarked compressor reads: T1-T2 = 4.6 ohms, T1-T3 = 3.4 ohms, T2-T3 = 1.2 ohms. Which terminal is Common?",
  ["T3", "T1", "T2", "Cannot be found by resistance"],
  "The highest reading (T1-T2 = 4.6) is Start-to-Run, so the terminal NOT in that pair, T3, is Common. Check: 3.4 + 1.2 = 4.6. T1 is Start (higher reading to Common) and T2 is Run.",
  "Electrical: compressor windings", "v")
c("SV09", 10, "A run capacitor is marked 45 uF +/- 6%. What is the LOWEST reading that is still within its rating?",
  ["42.3 uF", "39.0 uF", "44.4 uF", "47.7 uF"],
  "Tolerance = 45 x 0.06 = 2.7 uF. Lowest acceptable = 45 - 2.7 = 42.3 uF (highest = 47.7 uF). Trap: subtracting 6 uF instead of 6%.",
  "Electrical: capacitors", "v")
k("SV10", 10, "With the contactor pulled in and the compressor running, you read 18 V across one set of closed contactor contacts. What does this mean?",
  ["The contacts are pitted or burned and should be replaced", "The contactor is working normally", "The contactor coil is open", "The compressor windings are shorted"],
  "Good closed contacts have almost no resistance, so the voltage across them should be near 0 V. A reading of several volts shows resistance (pitting), which heats the contacts and starves the motor of voltage.",
  "Electrical: contactors", "v")
k("SV11", 10, "A compressor nameplate shows RLA 16 A and LRA 82 A. While running, it draws 22 A. What should the technician conclude?",
  ["It is running above its rated load; find the cause (high head, low voltage, mechanical wear)", "It is normal, because 22 A is far below LRA", "The amp clamp must be wrong, because amps cannot exceed RLA", "It is undercharged, because it should draw LRA while running"],
  "RLA (rated load amps) is the manufacturer's rated running-load current; normal running amps should be at or below it. LRA is the brief current at start-up with the rotor locked. Running well above RLA means overload: check head pressure, condenser airflow, voltage and the compressor itself.",
  "Electrical: motor ratings", "v")
k("SV12", 10, "A fixed-orifice AC system has very low indoor airflow because of a dirty filter. Which readings would you expect?",
  ["Low suction pressure and low superheat, with possible frost on the coil", "High suction pressure and high superheat", "High head pressure and high superheat", "Normal suction pressure and very high subcooling"],
  "Little air across the coil means little heat picked up, so the evaporator runs cold (low suction, may freeze) and refrigerant does not fully boil (low superheat). Fix airflow before judging the charge.",
  "Refrigeration diagnostics", "v")
k("SV13", 10, "A system has been off for hours and is at 80°F all over. The standing pressure is clearly HIGHER than the P-T chart pressure for this refrigerant at 80°F. What is the most likely cause?",
  ["Non-condensables (air) in the system", "Low refrigerant charge", "A bad TXV", "A weak compressor"],
  "When the system is idle and level in temperature, a single refrigerant should match its P-T pressure. Extra pressure means gases that do not condense, such as air or nitrogen. They raise head pressure when running; recover, evacuate and recharge.",
  "Refrigeration diagnostics", "v")
k("SV14", 10, "Which set of symptoms points to a dirty condenser coil on an air-cooled system?",
  ["High head pressure, high condensing temperature and higher compressor amps", "Low head pressure and low compressor amps", "Low suction pressure and frost on the evaporator", "High superheat and low subcooling with low head pressure"],
  "A dirty coil cannot reject heat, so the condensing temperature and pressure rise and the compressor works harder (more amps). Clean the coil and check the fan before touching the charge.",
  "Refrigeration diagnostics", "v")
k("SV15", 10, "When recovering refrigerant into a recovery cylinder, what is the maximum safe fill level?",
  ["80% of the cylinder's capacity", "100% of the cylinder's capacity", "95% of the cylinder's capacity", "50% of the cylinder's capacity"],
  "Leave room for the liquid to expand when it warms. Fill to no more than 80% (by weight, using a scale or float switch) and use only DOT-approved recovery cylinders.",
  "Refrigerant recovery practice", "v")
k("SV16", 10, "A single-phase PSC compressor hums but will not start, and its run capacitor reads 0 uF on a capacitor tester. What is the most likely cause?",
  ["A failed (open) run capacitor", "An overcharged system", "A dirty indoor filter", "A stuck-open liquid line solenoid"],
  "With no capacitance the start winding gets no phase shift, so the motor hums and trips on overload. Discharge the capacitor safely, confirm the reading and replace it with one of the same uF and voltage rating.",
  "Electrical: capacitors", "v")
c("TS01", 11, "A furnace reads +0.45 in. w.c. in the supply plenum and -0.35 in. w.c. in the return. What is the total external static pressure?",
  ["0.80 in. w.c.", "0.10 in. w.c.", "0.45 in. w.c.", "0.35 in. w.c."],
  "Total external static = supply reading + return reading, using absolute values (ignore the minus sign): 0.45 + 0.35 = 0.80 in. w.c. Trap: subtracting gives 0.10. Compare the result with the blower's rated maximum.",
  "Airflow testing: static pressure", "v")
c("TS02", 11, "A furnace label shows a temperature rise range of 40°F to 70°F. Return air is 68°F and supply air is 128°F. What is the rise, and is it OK?",
  ["60°F, within range", "60°F, too high", "128°F, too high", "196°F, too high"],
  "Rise = supply - return = 128 - 68 = 60°F. 60°F is between 40°F and 70°F, so it is within the label range.",
  "Combustion testing: temperature rise", "v")
c("TS03", 11, "A furnace has an OUTPUT of 81,000 Btu/h and a measured temperature rise of 50°F. About how much air is moving?",
  ["1,500 CFM", "1,620 CFM", "4,374 CFM", "810 CFM"],
  "CFM = Btu/h output / (1.08 x temperature rise) = 81,000 / (1.08 x 50) = 81,000 / 54 = 1,500 CFM.",
  "Sensible heat formula", "v")
k("TS04", 11, "What is a TYPICAL manifold gas pressure for a natural gas furnace?",
  ["About 3.5 in. w.c.", "About 10 in. w.c.", "About 7 psig", "About 0.5 in. w.c."],
  "Natural gas manifold pressure is typically about 3.5 in. w.c. for standard furnaces. This is typical field practice; always set it to the rating plate and the manufacturer's instructions.",
  "Gas testing: manifold pressure (field practice)", "o")
k("TS05", 11, "What is a TYPICAL manifold gas pressure for a furnace burning LP (propane)?",
  ["About 10 in. w.c.", "About 3.5 in. w.c.", "About 2 psig", "About 1 in. w.c."],
  "LP appliances typically run about 10 in. w.c. at the manifold, much higher than natural gas. This is typical field practice; use the rating plate and the conversion kit instructions.",
  "Gas testing: manifold pressure (field practice)", "o")
c("TS06", 11, "Only one furnace is running. The 1-cu-ft dial on the gas meter makes one turn in 40 seconds. The gas is 1,000 Btu per cu ft. What is the furnace input?",
  ["90,000 Btu/h", "40,000 Btu/h", "25,000 Btu/h", "144,000 Btu/h"],
  "Cu ft per hour = 3,600 s / 40 s x 1 cu ft = 90 cu ft/h. Input = 90 x 1,000 = 90,000 Btu/h.",
  "Gas testing: clocking the meter", "v")
c("TS07", 11, "A 240 V electric heat strip draws 20 A. What is its resistance?",
  ["12 ohms", "4,800 ohms", "220 ohms", "0.083 ohms"],
  "Ohm's law: R = E / I = 240 / 20 = 12 ohms. Trap: 4,800 is the wattage (240 x 20), not the resistance.",
  "Electrical: Ohm's law", "v")
c("TS08", 11, "A 5 kW electric heater runs at 240 V. About how many amps does it draw?",
  ["20.8 A", "48 A", "1.2 A", "2.08 A"],
  "For a resistive load, I = P / E = 5,000 W / 240 V = 20.8 A. Remember to change kW to watts first.",
  "Electrical: power formula", "v")
c("TS09", 11, "Voltage is 240 V at the disconnect with the unit off. With the compressor running, it is 226 V at the contactor load side. What is the voltage drop in percent?",
  ["About 5.8%", "About 14%", "About 1.4%", "About 94%"],
  "Drop = 240 - 226 = 14 V. Percent = 14 / 240 x 100 = 5.8%. A large drop under load points to loose connections, bad contacts or undersized wire.",
  "Electrical testing: voltage drop", "v")
k("TS10", 11, "What does a megohmmeter (insulation tester) check on a compressor motor?",
  ["The resistance of the winding insulation to ground (the shell)", "The resistance between Start and Run", "The microfarad value of the run capacitor", "The running amps of the compressor"],
  "A megohmmeter applies a high DC test voltage between the windings and ground. A low megohm reading shows insulation breaking down (moisture, acid, damage) before a dead short happens.",
  "Electrical testing: insulation", "v")
k("TS11", 11, "A combustion analyzer shows a high level of carbon monoxide (CO) in the flue gas of a gas furnace. What does this indicate?",
  ["Incomplete combustion, such as too little air, over-firing or flame impingement", "Complete, clean combustion", "Too much excess air only", "A normal reading for every gas furnace"],
  "CO forms when fuel does not burn completely. Common causes are lack of combustion air, over-firing, dirty burners or flames hitting a cold surface. CO is colorless, odorless and deadly.",
  "Combustion testing", "v")
k("TS12", 11, "If the amount of excess air in a gas burner is increased, what happens to the O2 and CO2 readings in the flue gas?",
  ["O2 goes up and CO2 goes down", "O2 goes down and CO2 goes up", "Both go up", "Both go down"],
  "Extra air that does not take part in burning shows up as more oxygen in the flue and dilutes the CO2. Too much excess air lowers efficiency; too little causes CO.",
  "Combustion testing", "v")
k("TS13", 11, "On a natural-draft gas water heater, after the water heater has run for about 5 minutes, a mirror or smoke test at the draft hood still shows flue gas spilling into the room. What does this mean?",
  ["The vent is not drafting properly, which can put CO into the living space", "The appliance is drafting correctly", "The gas pressure is too low", "The combustion air openings are too large"],
  "A good natural draft pulls air INTO the draft hood. Spillage means a blocked or undersized vent, or negative room pressure. Brief spillage in the first minute or so after light-off can be normal (field practice), but continuing spillage is a carbon monoxide hazard; shut down and correct the venting.",
  "Combustion testing: draft", "v")
c("TS14", 11, "New gas piping will operate at a maximum of 0.5 psig. What is the minimum test pressure?",
  ["3 psig", "0.75 psig", "1.5 psig", "0.5 psig"],
  "Test at 1.5 x maximum working pressure, but never less than 3 psig. 1.5 x 0.5 = 0.75 psig, which is below 3 psig, so the minimum test is 3 psig.",
  "IFGC 2024 406.4.1", "v")
k("TS15", 11, "New gas piping in a single-family home is pressure tested. What is the minimum test duration?",
  ["10 minutes", "30 minutes", "1 hour", "24 hours"],
  "Normally the test lasts at least 1/2 hour per 500 cu ft of pipe volume, but for a single-family dwelling (or piping under 10 cu ft) the minimum is 10 minutes. The test never needs to go over 24 hours.",
  "IFGC 2024 406.4.2", "v")

# ───────────── 12 TEXAS LAWS AND RULES ─────────────
k("TX01", 12, "What is the maximum size of system a Class B ACR contractor may work on?",
  ["25 tons cooling or 1.5 million Btu/h heating output", "15 tons cooling or 1 million Btu/h heating output", "25 tons cooling or 2.5 million Btu/h heating output", "Any size, if the job is residential"],
  "A Class B license covers systems up to 25 tons of cooling or 1.5 million Btu/h heating output. A Class A license covers any size.",
  "Tex. Occ. Code 1302.253", "v")
k("TX02", 12, "Which job does NOT require an ACR license under Texas law?",
  ["Installing a portable or self-contained ductless unit of 3 tons or less", "Replacing a 3-ton split system in a rental home", "Installing a 2-ton ducted heat pump in a new office", "Repairing a walk-in cooler at a restaurant"],
  "The law exempts portable or self-contained ductless air conditioners of 3 tons or less. Split systems, ducted systems and commercial refrigeration still need a licensee.",
  "Tex. Occ. Code 1302.058", "v")
k("TX03", 12, "What does a person need to become a REGISTERED ACR technician in Texas?",
  ["Be at least 16; no experience or exam is required", "Be at least 18 and pass the Certified Technician exam", "Be at least 18 with 24 months of experience", "Be at least 21 with 48 months of experience"],
  "A registered technician must be at least 16; no experience and no exam are needed. A CERTIFIED technician must be 18 and have 24 months of experience or an approved training program, and takes the Certified Technician exam given by PSI.",
  "Tex. Occ. Code 1302.5035; 1302.5036", "v")
k("TX04", 12, "Without being a certified technician first, how much experience does an ACR contractor license applicant need?",
  ["48 months under a licensed contractor in the past 72 months", "36 months under a licensed contractor in the past 48 months", "24 months under a licensed contractor in the past 36 months", "60 months under a licensed contractor in the past 84 months"],
  "The standard route is 48 months of practical experience under a licensed contractor within the preceding 72 months. The 36-in-48 route is only for someone who has been a certified technician for the past 12 months.",
  "Tex. Occ. Code 1302.255", "v")
k("TX05", 12, "How must an ACR company mark its service vehicles?",
  ["License number and company name on both sides, letters at least 2 in high", "License number on the rear only, letters at least 1 in high", "Company name on the driver's door only", "TDLR phone number on both sides, letters at least 3 in high"],
  "Vehicles must show the license number and the company name on both sides in letters not less than 2 in high.",
  "16 TAC 75.71(g)", "v")
k("TX06", 12, "Which item may leave off the contractor's license number?",
  ["A company T-shirt or cap given away as a promotion", "A newspaper ad offering AC repair", "A company website offering installations", "A yard sign at a job site advertising services"],
  "Ads must show the license number. Listed exceptions include promotional items such as caps and T-shirts, letterhead and office forms, signs at the permanent business location, phone book listings with name, address and phone only, and national TV ads.",
  "16 TAC 75.71(h)", "v")
k("TX07", 12, "Where must the TDLR consumer notice (\"Regulated by The Texas Department of Licensing and Regulation...\") appear?",
  ["On proposals, invoices and written contracts, and on a sign at the place of business", "Only on the company's website", "Only on the vehicle doors", "Only on contracts over $5,000"],
  "The rule requires the TDLR notice on proposals, invoices and written contracts, and on a prominent sign at a place of business the public visits. An invoice is required for all ACR work.",
  "16 TAC 75.71(i)", "v")
k("TX08", 12, "How long must an ACR company keep job records at its permanent office?",
  ["At least 3 years after the job is completed", "At least 1 year after the job is completed", "At least 5 years after the job is completed", "Until the warranty ends"],
  "Records are kept at the permanent office for at least three years after completion of a job. (OSHA injury records are a different rule: 5 years.)",
  "16 TAC 75.71(a)(6)", "v")
k("TX09", 12, "Which part of ACR work may a licensed company NEVER subcontract to an unlicensed person?",
  ["System design", "Digging a trench for a line set", "Hauling old equipment to recycling", "Painting the outdoor unit stand"],
  "Design work may not be subcontracted to unlicensed persons. Other licensed work may be subcontracted only when the company's own employees work under the assigned licensee, who stays responsible to the customer.",
  "16 TAC 75.71(c)-(d)", "v")
k("TX10", 12, "What is the minimum general liability insurance for a Class A ACR contractor?",
  ["$300,000 per occurrence, $600,000 aggregate, $300,000 products/completed operations", "$100,000 per occurrence, $200,000 aggregate, $100,000 products/completed operations", "$500,000 per occurrence, $1,000,000 aggregate, $500,000 products/completed operations", "$1,000,000 per occurrence, $2,000,000 aggregate, $1,000,000 products/completed operations"],
  "Class A requires $300,000 per occurrence, $600,000 aggregate and $300,000 aggregate products/completed operations. The $100,000/$200,000/$100,000 limits are for Class B.",
  "16 TAC 75.40", "v")

