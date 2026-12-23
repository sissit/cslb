# -*- coding: utf-8 -*-
"""Texas Residential Wireman practice bank (English master), 2026 NEC.

Original questions written by ConstructionExam.org from public sources; not actual or recalled PSI exam items.
Same fields as exam_tx_je.py (id, p, t, q, o, e, r, v). Option 0 is correct here; pages shuffle.
Every item was written AFTER checking the 2026 NEC in the NFPA free-access viewer (2026-12-14); facts and viewer
pages are in the learning notes. PSI rule: exceptions and optional methods only when the stem says so.
The Residential Wireman exam is one portion (80 scored + 5 unscored, 240 minutes); mocks also draw verified journeyman items.
"""
OUTLINE = {"a": {1: 8, 2: 16, 3: 7, 4: 14, 5: 10, 6: 12, 7: 2, 8: 2, 9: 7, 10: 2}}
MOCK = {"a": {"n": 85, "min": 240}}

def r1(x): return f"{x:,.1f}"
def n0(x): return f"{x:,.0f}"
STD = [15,20,25,30,35,40,45,50,60,70,80,90,100,110,125,150,175,200,225,250,300,350,400]
def up(x): return next(s for s in STD if s >= x - 1e-9)

Q = []
def k(id, t, q, o, e, r, v="v"): Q.append(dict(id=id, p="k", t=t, q=q, o=o, e=e, r=r, v=v))
def c(id, t, q, o, e, r, v="v"): Q.append(dict(id=id, p="c", t=t, q=q, o=o, e=e, r=r, v=v))

# ───────────── NEC KNOWLEDGE ─────────────
# 1 Definitions, theory, plans
k("RK01", 1, "Under the 2026 NEC, what general lighting load is used per square foot of a dwelling for the FEEDER and SERVICE calculation?",
  ["2 VA per sq ft", "3 VA per sq ft", "1.5 VA per sq ft", "3.5 VA per sq ft"],
  "120.41 (2026) uses 2 VA per sq ft for dwelling feeder and service calculations. The old 3 VA per sq ft is still used to count general lighting branch circuits (120.13).", "120.41; 120.13")
k("RK02", 1, "Two 120 V circuits share one neutral in a 120/240 V multiwire branch circuit. One leg carries 10 A and the other carries 6 A. What is the neutral current?",
  ["4 A", "16 A", "8 A", "0 A"],
  "On a 120/240 V single-phase multiwire circuit the neutral carries only the difference between the two legs: 10 − 6 = 4 A.", "Electrical theory")
k("RK03", 4, "In a dwelling, which of these receptacles may be counted toward the receptacles required by 210.52?",
  ["A receptacle 18 in. above the floor in a bedroom wall", "A receptacle inside a kitchen cabinet", "A receptacle that is part of a light fixture", "A receptacle mounted 6 ft above the floor"],
  "210.52 does not count receptacles that are part of a luminaire or appliance, inside cabinets or cupboards, switch-controlled (under the exception), or more than 5½ ft above the floor.", "210.52")

# 2 Services
k("RK04", 2, "Overhead service conductors (not over 300 V to ground) pass over a residential driveway. What is the minimum clearance above the driveway?",
  ["12 ft", "10 ft", "15 ft", "18 ft"],
  "230.24(B)(2): 12 ft over residential property and driveways where the voltage does not exceed 300 V to ground. 18 ft applies over public streets, alleys and roads.", "230.24(B)")
k("RK05", 2, "Overhead service conductors cross a public street. The minimum clearance above the street is:",
  ["18 ft", "12 ft", "15 ft", "24½ ft"],
  "230.24(B)(4): 18 ft over public streets, alleys, roads, parking areas with truck traffic, and non-residential driveways. 24½ ft is for railroad tracks.", "230.24(B)(4)")
k("RK06", 2, "The point of attachment of overhead service conductors to a house may not be less than how high above finished grade?",
  ["10 ft", "12 ft", "8 ft", "15 ft"],
  "230.26: the point of attachment must give the clearances of 230.9 and 230.24, and in no case be less than 10 ft above finished grade.", "230.26")
k("RK07", 2, "Using 230.24(A) Exception No. 2: overhead service conductors (not over 300 V between conductors) run over a house roof with a slope of 4 in. in 12 in. or more. The vertical clearance over the roof may be reduced to:",
  ["3 ft", "18 in.", "8 ft 6 in.", "6 ft"],
  "230.24(A) requires 8 ft 6 in. above roofs. Exception No. 2 allows 3 ft when the voltage between conductors does not exceed 300 V and the roof slope is at least 4 in 12. (The 18 in. rule is only for the overhang portion, Exception No. 3.)", "230.24(A) Exc. 2")
k("RK08", 2, "The minimum size of overhead service conductors (not supplying only one branch circuit) is:",
  ["8 AWG copper or 6 AWG aluminum", "6 AWG copper or 4 AWG aluminum", "10 AWG copper", "4 AWG copper"],
  "230.23(B): not smaller than 8 AWG copper or 6 AWG aluminum or copper-clad aluminum. A service supplying only one branch circuit may use 12 AWG hard-drawn copper.", "230.23(B)")
k("RK09", 2, "Service-drop or overhead service conductors may be attached to a service mast only if the mast:",
  ["Supports only power service-drop or overhead service conductors (no cable TV or phone lines)", "Also carries the phone and cable lines", "Has a coupling above the roof", "Is PVC"],
  "230.28: only power service-drop or overhead service conductors may be attached to a service mast. The mast must be strong enough or guyed, and there may be no coupling above the last point of securement.", "230.28")
k("RK10", 2, "Table 310.12(A) may be used to size single-phase dwelling service conductors only when:",
  ["No adjustment or correction factors are required", "The conductors are aluminum only", "The service is 3-phase", "The house has gas heat"],
  "The note to Table 310.12(A): the table may be applied if no adjustment or correction factors are required. Otherwise size by the 83% rule of 310.12(A) for services or 310.12(B) for feeders, with the factors applied.", "310.12; Table 310.12(A)")
k("RK11", 2, "A feeder supplying the entire load of one dwelling unit (100–400 A) is permitted to have an ampacity of not less than what percent of the feeder rating?",
  ["83%", "80%", "100%", "125%"],
  "310.12(B): 83% of the feeder (or service) rating, for 100 A through 400 A, when it supplies the entire load of a one-family dwelling or an individual dwelling unit.", "310.12(B)")
k("RK12", 2, "A single rod electrode at a house tests higher than 25 ohms. What does the NEC require?",
  ["Add a supplemental electrode, spaced at least 6 ft from the first", "Nothing — one rod is always enough", "Drive the same rod deeper until it reads 25 ohms", "Bond the rod to the gas pipe"],
  "250.53(A)(2): a single rod must be supplemented by an additional electrode unless it has a resistance to earth of 25 ohms or less. 250.53(A)(3): rods must be at least 6 ft apart.", "250.53(A)(2), (A)(3)")

# 3 Feeders
k("RK13", 3, "A detached garage at a house is supplied by a feeder. Where must its disconnecting means be?",
  ["Outside, or inside nearest the point of entrance of the feeder conductors", "At the main panel in the house only", "Anywhere in the garage", "On the utility pole"],
  "225.31(B): the disconnecting means for a building supplied by a feeder must be at a readily accessible location outside or inside nearest the point of entrance of the conductors.", "225.31(B)")
k("RK14", 3, "Under the 2026 NEC, a neutral (grounded) conductor of a dwelling service or feeder may be sized smaller than the ungrounded conductors when:",
  ["When the calculated neutral load allows it", "Never", "Only for aluminum conductors", "Only if the house has no electric range"],
  "310.12(D): the grounded conductor may be smaller than the ungrounded conductors if the requirements of 120.61 and 230.42 (services) or 215.4 and 120.61 (feeders) are met.", "310.12(D)")
k("RK15", 3, "Table 310.12(A) applies to which dwelling services and feeders?",
  ["Single-phase, 100 A through 400 A, supplying a dwelling unit", "3-phase only", "Any feeder, any building", "Only 200 A services"],
  "Table 310.12(A) covers single-phase dwelling services and feeders rated 100 A through 400 A that supply the entire load of a one-family dwelling or an individual dwelling unit.", "310.12(A), (B)")

# 4 Branch circuits
k("RK16", 4, "In a dwelling, AFCI protection is required for 120 V, 10 A, 15 A and 20 A branch circuits supplying outlets in all of these EXCEPT:",
  ["Bathrooms", "Kitchens", "Laundry areas", "Hallways"],
  "210.12(B) lists kitchens, family rooms, dining rooms, living rooms, parlors, libraries, dens, bedrooms, sunrooms, recreation rooms, closets, hallways, laundry areas and similar areas. Dwelling bathrooms are not on the list (dormitory bathrooms are, 210.12(C)).", "210.12(B)")
k("RK17", 4, "When an outlet branch-circuit AFCI at the first outlet is used with a supplemental arc protection breaker, the home run of 12 AWG wire from the panel to the first outlet may not be longer than:",
  ["70 ft", "50 ft", "100 ft", "25 ft"],
  "210.12(A)(3) and (A)(4): maximum 50 ft for 14 AWG and 70 ft for 12 AWG, the wiring must be continuous, and the first outlet box must be marked.", "210.12(A)(3), (4)")
k("RK18", 4, "An existing bedroom branch circuit is extended. AFCI protection is NOT required if the extension is:",
  ["Not more than 6 ft and adds no outlets or devices", "Less than 25 ft", "Made with NM cable", "On a 20 A circuit"],
  "210.12(E) Exception: AFCI is not required where the extension is not more than 6 ft and does not include any additional outlets or devices other than splicing devices.", "210.12(E)")
k("RK19", 4, "Countertop receptacles must be installed so no point along the wall line is more than ___ measured horizontally from a receptacle.",
  ["24 in.", "6 ft", "12 in.", "4 ft"],
  "210.52(C)(1): no point along the countertop wall line may be more than 24 in. from a receptacle, so receptacles are not more than 4 ft apart.", "210.52(C)(1)")
k("RK20", 4, "Countertop receptacles mounted on the wall above the counter may not be more than how far above the countertop?",
  ["20 in.", "18 in.", "24 in.", "12 in."],
  "210.52(C)(3)(1): on or above, but not more than 20 in. above, the countertop or work surface.", "210.52(C)(3)")
k("RK21", 4, "A kitchen island does not get a receptacle. What does the 2026 NEC require?",
  ["Electrical provisions at the island for adding a receptacle in the future", "Nothing", "A floor receptacle within 18 in.", "A pop-up receptacle"],
  "210.52(C)(2): if no receptacle is provided for an island or peninsula countertop, provisions must be made at the island or peninsula for a future receptacle outlet.", "210.52(C)(2)")
k("RK22", 4, "Applying 210.52(C)(1) Exception No. 1 and Figure 210.52(C)(1): a sink in a straight countertop is 10 in. from the wall behind it. Is a receptacle required in the wall space behind the sink?",
  ["No — the space behind is exempt when it is less than 12 in. deep", "Yes, always", "Only if the countertop is over 24 in. long", "Yes, a GFCI receptacle"],
  "Figure 210.52(C)(1): behind a sink, range or cooktop in a straight counter, the wall space is exempt when the distance X is less than 12 in. (18 in. for corner installations).", "210.52(C)(1); Figure 210.52(C)(1)")
k("RK23", 4, "Small-appliance branch circuits may not supply more than how many kitchens?",
  ["One", "Two", "Three", "No limit"],
  "210.52(B)(3): at least two small-appliance circuits serve the countertop, and no small-appliance circuit may serve more than one kitchen.", "210.52(B)(3)")
k("RK24", 4, "In a dwelling hallway, a receptacle outlet is required when the hallway is at least:",
  ["10 ft long", "6 ft long", "12 ft long", "20 ft long"],
  "210.52(H): hallways of 10 ft or more in length (measured along the centerline without passing through a doorway) need at least one receptacle outlet.", "210.52(H)")
k("RK25", 4, "In a one-family dwelling attached garage with two vehicle bays, how many receptacle outlets are required at minimum?",
  ["At least one in each vehicle bay", "One for the whole garage", "None", "One per wall"],
  "210.52(G)(1): in each attached garage and each detached garage with power, at least one receptacle in each vehicle bay, not more than 5½ ft above the floor.", "210.52(G)(1)")
k("RK26", 4, "Outdoor receptacles at a one-family dwelling must be installed at:",
  ["The front and back, readily accessible from grade and not over 6½ ft above grade", "The front only", "Any one location", "Each side of the house"],
  "210.52(E)(1): at least one at the front and one at the back, readily accessible from grade and not more than 6½ ft above grade.", "210.52(E)(1)")
k("RK27", 4, "A bathroom receptacle must be within ___ of the outside edge of each sink.",
  ["3 ft", "6 ft", "2 ft", "4 ft"],
  "210.52(D)(1): at least one receptacle within 3 ft of the outside edge of each sink; it may not be more than 12 in. below the top of the sink or countertop (210.52(D)(2)).", "210.52(D)")
k("RK28", 4, "The appliance receptacle for laundry equipment in a dwelling must be installed within ___ of the intended appliance location.",
  ["6 ft", "3 ft", "10 ft", "12 ft"],
  "210.50(C): appliance receptacle outlets for specific appliances, such as laundry equipment, must be within 6 ft of the intended location of the appliance.", "210.50(C)")
k("RK29", 4, "Where an interior stairway has ___ or more risers between floor levels, a wall switch is required at each floor level and each landing level with an entry.",
  ["Six", "Four", "Eight", "Ten"],
  "210.70(A)(2)(3): interior stairways with six or more risers between floor levels need a switch at each floor level and each landing level that includes a stairway entry.", "210.70(A)(2)")
k("RK30", 4, "Under 210.70(A)(1) Exception No. 1, which dwelling area may use a switched receptacle instead of a switched lighting outlet?",
  ["A bedroom", "A kitchen", "A bathroom", "A laundry area"],
  "210.70(A)(1) Exception No. 1: in rooms other than kitchens, laundry areas and bathrooms, one or more switched receptacles may replace the lighting outlet.", "210.70(A)(1)")
k("RK31", 4, "Is a garage vehicle door considered an outdoor entrance that needs an exterior lighting outlet?",
  ["No", "Yes", "Only for detached garages", "Only if the door is over 8 ft wide"],
  "210.70(A)(2)(2): exterior lighting outlets are required at outdoor entrances or exits with grade-level access; a vehicle door in a garage is not considered an outdoor entrance or exit.", "210.70(A)(2)")

# 5 Wiring methods
k("RK32", 5, "Type NM cable must be secured within ___ of every cable entry into a box, and the cable length between the entry and the nearest support may not exceed ___ (2026 NEC).",
  ["12 in.; 18 in.", "8 in.; 12 in.", "12 in.; 24 in.", "18 in.; 4½ ft"],
  "334.30: support every 4½ ft and within 12 in. of every cable entry; new in 2026, the cable length between the entry and the closest support may not exceed 18 in.", "334.30")
k("RK33", 5, "The final ampacity of Type NM cable may not exceed the ampacity of a conductor rated:",
  ["60°C", "75°C", "90°C", "105°C"],
  "334.80(A): the 90°C rating may be used for adjustment and correction, but the final ampacity may not exceed the 60°C value.", "334.80(A)")
k("RK34", 5, "Type NM cable passing through a floor must be protected by a raceway extending at least ___ above the floor.",
  ["6 in.", "12 in.", "18 in.", "3 in."],
  "334.15(B)(1)(b): enclosed in RMC, IMC, EMT, Schedule 80 PVC, RTRC-XW or other approved means extending at least 6 in. above the floor.", "334.15(B)(1)")
k("RK35", 5, "In an unfinished basement, NM cable may be fastened directly to the lower edges of joists if it is at least:",
  ["Two 6 AWG or three 8 AWG conductors", "Two 10 AWG conductors", "Three 12 AWG conductors", "Any size"],
  "334.15(C): cables not smaller than two 6 AWG or three 8 AWG may be secured to the lower edges of joists; smaller cables go through bored holes or on running boards.", "334.15(C)")
k("RK36", 5, "The bending radius of NM cable may not be less than ___ times the cable diameter.",
  ["5", "3", "8", "10"],
  "334.24: the inner-edge radius of any bend may not be less than five times the cable diameter.", "334.24")
k("RK37", 5, "Type NM cable is NOT permitted:",
  ["In wet or damp locations", "In attics", "In one-family dwellings", "In bored holes in studs"],
  "334.12(A)(4): Type NM cable may not be used in wet or damp locations, embedded in concrete or masonry, or where exposed to corrosive fumes.", "334.12(A)")
k("RK38", 5, "More than two NM cables, each with two or more current-carrying conductors, pass through the same wood-framing hole that is sealed with fire caulk. What must be done?",
  ["Apply the adjustment factors of Table 310.15(C)(1)", "Nothing", "Use 90°C ampacity without derating", "Use MC cable instead"],
  "334.80(B): where more than two such NM cables pass through the same opening that is sealed with thermal insulation, caulk or foam, the ampacity must be adjusted per Table 310.15(C)(1).", "334.80(B)")
k("RK39", 5, "Under the 2026 NEC, the smallest copper power conductor allowed in Type NM cable is:",
  ["16 AWG", "14 AWG", "18 AWG", "12 AWG"],
  "334.104 (2026): power conductors are 16 AWG through 2 AWG copper (14–2 AWG copper-clad aluminum, 12–2 AWG aluminum).", "334.104")
k("RK40", 5, "The NM cable sheath must extend at least ___ inside a box beyond the cable clamp.",
  ["¼ in.", "½ in.", "1 in.", "6 in."],
  "334.19: the sheath must extend not less than ¼ in. beyond any cable clamp or entry inside the enclosure.", "334.19")

# 6 Equipment and devices
k("RK41", 6, "In a dwelling, which 15 A or 20 A, 125 V receptacles must be listed tamper-resistant?",
  ["All nonlocking receptacles in the dwelling, including attached and detached garages and accessory buildings", "Only bedroom receptacles", "Only receptacles below 5½ ft", "Only outdoor receptacles"],
  "406.26(1): all 15 A and 20 A, 125 V and 250 V nonlocking receptacles in all dwelling units, boathouses, mobile homes, including attached and detached garages, accessory buildings and common areas.", "406.26")
k("RK42", 6, "Receptacles may NOT be installed in a face-up position:",
  ["In the area below a sink", "In a wall", "In a listed floor box", "In a ceiling"],
  "406.14(G): not face-up in countertops or work surfaces unless listed for it, in the area below a sink, or in a laundry area (with a limited allowance).", "406.14(G)")
k("RK43", 6, "Metal receptacle cover plates of ferrous metal must be at least ___ thick.",
  ["0.030 in.", "0.040 in.", "0.010 in.", "0.10 in."],
  "Metal faceplates: ferrous metal at least 0.030 in.; nonferrous metal at least 0.040 in. Insulating plates must be noncombustible and at least 0.10 in.", "406.16")
k("RK44", 6, "A 20 A T-slot receptacle is permitted to accept:",
  ["15 A attachment plugs of the same voltage rating", "30 A plugs", "Plugs of any voltage", "Only 20 A plugs"],
  "406.20: devices must not accept plugs of different ratings, but 20 A T-slot receptacles may accept 15 A plugs of the same voltage rating.", "406.20")
k("RK45", 6, "The terminal for the equipment grounding conductor on a receptacle may be identified by:",
  ["A green hexagonal-head terminal screw", "A brass screw", "A silver screw", "A red wire nut"],
  "406.19(B): a green hexagonal terminal screw or nut, a green pressure wire connector, or marking such as \"green\", \"ground\", \"G\" or \"GR\".", "406.19(B)")
k("RK46", 6, "A receptacle for servicing a dwelling's heating and air-conditioning equipment must be within ___ of the equipment, on the same level.",
  ["25 ft", "50 ft", "10 ft", "6 ft"],
  "210.63(A): a 125 V, 15 A or 20 A receptacle within 25 ft of the equipment, on the same level, and not on the load side of the equipment's disconnect.", "210.63(A)")

# 9 Special
k("RK47", 4, "A balcony that is within 4 in. horizontally of a dwelling unit must have:",
  ["At least one receptacle accessible from the balcony, not more than 6½ ft above its walking surface", "No receptacle", "A receptacle only if it is over 20 sq ft", "A GFCI receptacle inside the unit only"],
  "210.52(E)(3): balconies, decks and porches within 4 in. horizontally of the dwelling unit need at least one receptacle accessible from them, not more than 6½ ft above the walking surface.", "210.52(E)(3)")

# ───────────── CALCULATIONS ─────────────
A1 = 2000
c("RC01", 1, f"How many 15 A, 120 V general lighting branch circuits are required for a {A1:,} sq ft house?",
  ["4", "3", "5", "2"],
  f"120.13: {A1:,} × 3 VA = {n0(A1*3)} VA ÷ 1,800 VA per 15 A circuit = {A1*3/1800:.2f} → round up to 4 circuits.", "120.13")
c("RC02", 1, f"How many 20 A, 120 V general lighting circuits are required for the same {A1:,} sq ft house?",
  ["3", "2", "4", "5"],
  f"{A1*3:,} VA ÷ 2,400 VA per 20 A circuit = {A1*3/2400:.2f} → round up to 3 circuits.", "120.13")
wl = 2400; wf = 50
c("RC03", 1, f"A {wl:,} W baseboard heater at 240 V is fed by 12 AWG copper (resistance given as 1.98 ohms per 1,000 ft). The one-way length is {wf} ft. What is the voltage drop?",
  [f"{2*wf*1.98/1000*wl/240:.2f} V", f"{wf*1.98/1000*wl/240:.2f} V", f"{2*wf*1.98/1000*wl/120:.2f} V", f"{2*wf*1.98/1000:.2f} V"],
  f"I = {wl:,} ÷ 240 = {wl/240:.0f} A. Wire length out and back = 2 × {wf} = {2*wf} ft. R = {2*wf} × 1.98 ÷ 1,000 = {2*wf*1.98/1000:.3f} Ω. VD = {wl/240:.0f} × {2*wf*1.98/1000:.3f} = {2*wf*1.98/1000*wl/240:.2f} V.", "Ohm's law")

# 2 Services — dwelling calculations
A2 = 2500; sa = 2; ld = 1
lt = A2*2 + sa*1500 + ld*1500
ltd = 3000 + 0.35*(lt-3000)
c("RC04", 2, f"Standard method: a {A2:,} sq ft house with {sa} small-appliance circuits and {ld} laundry circuit. What is the demand load for lighting, small-appliance and laundry (Table 120.45)?",
  [f"{n0(ltd)} VA", f"{n0(3000+0.35*(A2*3+4500-3000))} VA", f"{n0(lt)} VA", f"{n0(lt*0.35)} VA"],
  f"120.41: {A2:,} × 2 VA = {n0(A2*2)} VA; small-appliance {sa} × 1,500 = {n0(sa*1500)}; laundry 1,500. Total {n0(lt)} VA. Table 120.45: first 3,000 at 100% + {n0(lt-3000)} × 35% = {n0(ltd)} VA.", "120.41; 120.52; Table 120.45")
apps = [("dishwasher", 1200), ("disposal", 900), ("water heater", 4500), ("attic fan", 1000)]
ap = sum(w for _, w in apps)
c("RC05", 2, f"A house has these fastened-in-place appliances on the service: dishwasher 1,200 W, disposal 900 W, water heater 4,500 W, attic fan 1,000 W. What load is used (120.53)?",
  [f"{n0(ap*0.75)} VA", f"{n0(ap)} VA", f"{n0(ap*0.5)} VA", f"{n0(ap*1.25)} VA"],
  f"Four or more fastened-in-place appliances → 75% (120.53). {n0(ap)} × 0.75 = {n0(ap*0.75)} VA. (Cooking equipment, dryers, space heating, A/C and EVSE are not counted in this group.)", "120.53")
c("RC06", 2, "A house has three fastened-in-place appliances: water heater 4,500 W, dishwasher 1,200 W, disposal 900 W. What load is used for them?",
  ["6,600 VA", "4,950 VA", "4,500 VA", "8,250 VA"],
  "120.53 allows 75% only for FOUR or more appliances. With three, use 100%: 4,500 + 1,200 + 900 = 6,600 VA.", "120.53")
c("RC07", 2, "What load is used for one 14 kW household range in a dwelling service calculation (Table 120.55)?",
  ["8.8 kW", "8 kW", "11.2 kW", "14 kW"],
  "Column C: one range = 8 kW. Note 1: over 12 kW, increase Column C by 5% for each kW over 12. 14 − 12 = 2 kW → 10%. 8 × 1.10 = 8.8 kW.", "Table 120.55, Note 1")
c("RC08", 2, "A house has a 6 kW counter-mounted cooktop and one 4 kW wall oven, on separate circuits. Using Column B of Table 120.55 (Note 3) for 2 appliances, what is the demand load?",
  ["6.5 kW", "10 kW", "8 kW", "11 kW"],
  "Note 3 allows Column B for appliances 3½ kW–8¾ kW: 2 appliances = 65%. (6 + 4) × 0.65 = 6.5 kW.", "Table 120.55, Note 3")
c("RC09", 2, "What is the minimum load for a 4,000 W household clothes dryer in a dwelling service calculation?",
  ["5,000 VA", "4,000 VA", "3,200 VA", "5,600 VA"],
  "120.54: the dryer load is the nameplate rating or 5,000 W, whichever is larger → 5,000 VA.", "120.54")
lt2 = 1800*2 + 3000 + 1500
d2 = 3000 + 0.35*(lt2-3000)
tot = d2 + 8000 + 5000 + 0.75*(4500+1200+900+1000) + 4000
c("RC10", 2, f"Standard method, 1,800 sq ft house: 2 small-appliance circuits, 1 laundry circuit, 12 kW range, 5 kW dryer, water heater 4.5 kW, dishwasher 1.2 kW, disposal 0.9 kW, attic fan 1 kW, and a 4 kVA A/C (no electric heat; use the A/C at its nameplate, with no extra 25% motor adder). What is the service load in amperes at 240 V?",
  [f"{r1(tot/240)} A", f"{r1((tot-4000)/240)} A", f"{r1((tot+0.25*7600)/240)} A", f"{r1(tot/120)} A"],
  f"Lighting 1,800 × 2 = 3,600 + 3,000 + 1,500 = {n0(lt2)} VA → Table 120.45: 3,000 + 35% × {n0(lt2-3000)} = {n0(d2)} VA. Range 8,000 (Col C). Dryer 5,000. Four appliances 7,600 × 75% = 5,700 (120.53). A/C 4,000. Total {n0(tot)} VA ÷ 240 = {r1(tot/240)} A.", "120.41; Table 120.45; Table 120.55; 120.53; 120.54")
srv = 200
c("RC11", 2, f"What size copper conductors may be used for a {srv} A, 120/240 V single-phase service to a house using Table 310.12(A) (no adjustment or correction factors)?",
  ["2/0 AWG", "4/0 AWG", "3/0 AWG", "1/0 AWG"],
  "Table 310.12(A): 200 A → 2/0 AWG copper or 4/0 AWG aluminum. (That equals 83% of 200 A = 166 A; 2/0 copper at 75°C is 175 A.)", "Table 310.12(A); 310.12(B)")
c("RC12", 2, "A 150 A dwelling service uses aluminum conductors. What size is required by Table 310.12(A)?",
  ["2/0 AWG", "1 AWG", "1/0 AWG", "3/0 AWG"],
  "Table 310.12(A): 150 A → 1 AWG copper or 2/0 AWG aluminum.", "Table 310.12(A)")
fr = 125
c("RC13", 2, f"A {fr} A feeder supplies an entire dwelling unit and an ambient correction factor applies, so Table 310.12(A) cannot be used. What minimum ampacity must the conductors have after the correction (310.12(B))?",
  [f"{r1(fr*0.83)} A", f"{fr} A", f"{r1(fr*0.8)} A", f"{r1(fr*1.25)} A"],
  f"310.12(B): not less than 83% of the feeder rating: {fr} × 0.83 = {r1(fr*0.83)} A (after applying the correction factor to the conductor ampacity).", "310.12(B)")
A3 = 2200
opt = A3*2 + 3000 + 1500 + 11000 + 5000 + 4500 + 1200 + 800
optd = 8000 + 0.4*(opt-8000)
c("RC14", 2, f"Optional method (120.82): a {A3:,} sq ft house with 2 small-appliance circuits, 1 laundry circuit, 11 kW range, 5 kW dryer, 4.5 kW water heater, 1.2 kW dishwasher, 0.8 kW disposal, and a 3.5 kVA A/C (no electric heat). What is the calculated load in amperes at 240 V?",
  [f"{r1((optd+3500)/240)} A", f"{r1(optd/240)} A", f"{r1((10000+0.4*(opt+A3-10000)+3500)/240)} A", f"{r1((opt+3500)/240)} A"],
  f"General load: {A3:,} × 2 = {n0(A3*2)} + 3,000 + 1,500 + 11,000 + 5,000 + 4,500 + 1,200 + 800 = {n0(opt)} VA. 120.82(B): first 8,000 at 100% + 40% × {n0(opt-8000)} = {n0(optd)} VA. 120.82(C): A/C at 100% = 3,500. Total {n0(optd+3500)} VA ÷ 240 = {r1((optd+3500)/240)} A.", "120.82")
rg = 8000
c("RC15", 2, f"A house range has a demand of {rg:,} W. Using 120.61(B), what neutral load is used for the range?",
  [f"{n0(rg*0.7)} W", f"{n0(rg)} W", f"{n0(rg*0.5)} W", f"{n0(rg*0.35)} W"],
  f"120.61(B)(1): 70% of the demand for household electric ranges and dryers: {rg:,} × 0.70 = {n0(rg*0.7)} W.", "120.61(B)(1)")

# 3 Feeders
gl = 600
c("RC16", 3, f"A {gl} sq ft room addition is added to a house. What general lighting load does it add to the dwelling feeder/service calculation?",
  [f"{n0(gl*2)} VA", f"{n0(gl*3)} VA", f"{n0(gl*1.5)} VA", f"{n0(gl*2*1.25)} VA"],
  f"120.41 (2026): {gl} × 2 VA = {n0(gl*2)} VA for feeder and service calculations.", "120.41")
c("RC17", 3, "A 100 A feeder supplies an entire dwelling unit. What is the smallest copper conductor allowed by Table 310.12(A)?",
  ["4 AWG", "3 AWG", "2 AWG", "6 AWG"],
  "Table 310.12(A): 100 A → 4 AWG copper or 2 AWG aluminum.", "Table 310.12(A)")

# 4 Branch circuits
nk = 18
c("RC18", 4, f"A straight kitchen countertop is {nk} ft long with no sink or range breaking it. What is the minimum number of countertop receptacles?",
  [f"{-(-nk//4)}", f"{nk//4}", f"{-(-nk//6)}", f"{-(-nk//2)}"],
  f"210.52(C)(1): no point more than 24 in. from a receptacle, so each receptacle covers 4 ft (2 ft each side). {nk} ÷ 4 = {nk/4:.1f} → round up to {-(-nk//4)}.", "210.52(C)(1)")
wall = 36
c("RC19", 4, f"A living room has {wall} ft of continuous wall space along the floor line (no doorways). What is the minimum number of receptacles?",
  [f"{-(-wall//12)}", f"{-(-wall//6)}", f"{wall//12 - 1}", f"{-(-wall//4)}"],
  f"210.52(A)(1): no point more than 6 ft from a receptacle, so each receptacle covers 12 ft of wall (6 ft each side). {wall} ÷ 12 = {wall/12:.0f} receptacles.", "210.52(A)(1)")
wh = 4500
c("RC20", 4, f"A {wh:,} W, 240 V, 50-gallon water heater. What is the minimum branch-circuit breaker?",
  [f"{up(wh/240*1.25)} A", f"{up(wh/240)} A", f"{up(wh/120*1.25)} A", f"{up(wh/240*1.5)} A"],
  f"422.13: a storage water heater of 120 gallons or less is a continuous load. {wh:,} ÷ 240 = {r1(wh/240)} A × 125% = {r1(wh/240*1.25)} A → next standard size {up(wh/240*1.25)} A.", "422.13; Table 240.6(A)")
c("RC21", 4, "Three NM cables (each 12/2 with ground) pass through the same bored hole that is sealed with fire caulk. Starting from the 90°C ampacity of 12 AWG (30 A) and Table 310.15(C)(1) (6 current-carrying conductors = 80%), what ampacity may be used for each conductor?",
  ["20 A", "24 A", "25 A", "30 A"],
  "334.80(B) requires adjustment: 30 A × 0.80 = 24 A. But 334.80(A) says the final ampacity may not exceed the 60°C value, and 12 AWG copper at 60°C is 20 A (Table 310.16). So the answer is 20 A.", "334.80; Table 310.16; Table 310.15(C)(1)")

# 5 Wiring methods (box fill, Table 314.16(B)(4): 14 AWG = 2.00 cu in., 12 AWG = 2.25 cu in.)
c("RC22", 5, "A device box has two 14/2 NM cables with ground and one switch. What is the box fill volume needed? (14 AWG = 2.00 cu in.)",
  ["14.00 cu in.", "12.00 cu in.", "16.00 cu in.", "10.00 cu in."],
  "4 insulated 14 AWG = 4 × 2.00 = 8.00; all grounds (up to four) count as one = 2.00; switch yoke = 2 × 2.00 = 4.00. Total 14.00 cu in.", "314.16(B); Table 314.16(B)(4)")
c("RC23", 5, "A box has three 12/2 NM cables with ground, one receptacle and an internal cable clamp. What is the required volume? (12 AWG = 2.25 cu in.)",
  ["22.50 cu in.", "20.25 cu in.", "18.00 cu in.", "24.75 cu in."],
  "6 insulated conductors = 6 × 2.25 = 13.50; three grounds count as one = 2.25; receptacle = 2 × 2.25 = 4.50; internal cable clamps count as one = 2.25. Total 22.50 cu in.", "314.16(B); Table 314.16(B)(4)")

# 6 Equipment
ac = 18
c("RC24", 6, f"A house A/C condenser nameplate lists a rated-load current of {ac} A. What minimum branch-circuit conductor ampacity is required (440.32)?",
  [f"{r1(ac*1.25)} A", f"{ac} A", f"{r1(ac*1.75)} A", f"{r1(ac*1.15)} A"],
  f"440.32: 125% of the rated-load current: {ac} × 1.25 = {r1(ac*1.25)} A.", "440.32")
c("RC25", 6, f"For the same {ac} A compressor, what is the maximum standard breaker (440.22(A)), using no exceptions?",
  [f"{max(s for s in STD if s <= ac*1.75)} A", f"{up(ac*1.75)} A", f"{up(ac*2.25)} A", f"{up(ac*1.25)} A"],
  f"175% × {ac} = {r1(ac*1.75)} A. \"Not exceeding\" → next lower standard size: {max(s for s in STD if s <= ac*1.75)} A. (The equipment nameplate maximum, if lower, also governs.)", "440.22(A)")

# 9 Special
c("RC26", 9, "A house EV charger is rated 40 A. What is the minimum branch-circuit breaker?",
  ["50 A", "40 A", "60 A", "45 A"],
  "625.41: EVSE is a continuous load. 40 × 1.25 = 50 A → a 50 A breaker.", "625.41; 210.20(A)")

# 2026-12-22 additions: written from facts already verified against the 2026 NEC (see learning notes), blind-reviewed
import json as _json, os as _os
Q += [dict(id=_x["id"], p=_x["p"], t=_x["t"], q=_x["q"], o=_x["o"], e=_x["e"], r=_x["r"], v=_x.get("v", "v"))
      for _x in _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "exam_tx_rw_add.json"), encoding="utf-8"))]
# 2026-12-23: corrections after re-checking questions against the 2026 NEC book (exam_tx_fix3.json)
_fx = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "exam_tx_fix3.json"), encoding="utf-8"))
for _x in Q:
    if _x["id"] in _fx["en"]: _x.update(_fx["en"][_x["id"]])
_fx_drop = set(_fx.get("drop", []))
Q[:] = [_x for _x in Q if _x["id"] not in _fx_drop]
assert len({x['id'] for x in Q}) == len(Q)
for x in Q:
    assert len(x['o']) == 4 and len(set(x['o'])) == 4, x['id']
if __name__ == "__main__":
    from collections import Counter
    print(len(Q), Counter(x['p'] for x in Q), sorted(Counter(x['t'] for x in Q).items()))
    for x in Q:
        if x['p'] == 'c': print(x['id'], x['o'])
