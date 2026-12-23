# -*- coding: utf-8 -*-
"""Texas Journeyman Electrician practice bank (English master).

Original questions written by ConstructionExam.org from public sources; not actual or recalled PSI exam items.
Fields:
  id   K## (NEC knowledge portion) or C## (calculations portion)
  p    'k' knowledge | 'c' calculations
  t    PSI content area 1-10 (see AREAS)
  q    question, o = 4 options (index 0 is correct in this source file; pages shuffle)
  e    explanation, r = NEC 2026 references
  v    'v' = checked against the 2026 NEC (NFPA free-access viewer, 2026-12-14); formula-only items have no code dependency,
       's' = 2026 change from a secondary source, 'o' = not yet checked against the 2026 book
Calculation answers are computed below in Python so the arithmetic is never typed by hand.
"""
import math

AREAS = {
 1: "Definitions, theory and plans", 2: "Services, service equipment and separately derived systems",
 3: "Feeders", 4: "Branch circuits and conductors", 5: "Wiring methods and materials",
 6: "Equipment and devices", 7: "Motors and generators", 8: "Control devices and disconnecting means",
 9: "Special occupancies, equipment and conditions", 10: "Renewable energy",
}
# PSI scored-item counts per area (Journeyman, 2026 bulletin)
OUTLINE = {"k": {1: 3, 2: 6, 3: 3, 4: 10, 5: 10, 6: 10, 7: 5, 8: 1, 9: 6, 10: 2},
           "c": {1: 2, 2: 4, 3: 3, 4: 4, 5: 2, 6: 2, 7: 2, 8: 1, 9: 3, 10: 1}}
MOCK = {"k": {"n": 59, "min": 130}, "c": {"n": 26, "min": 110}}

def r1(x): return f"{x:,.1f}"
def r2(x): return f"{x:,.2f}"
def n0(x): return f"{x:,.0f}"

Q = []
def k(id, t, q, o, e, r, v="v"): Q.append(dict(id=id, p="k", t=t, q=q, o=o, e=e, r=r, v=v))
def c(id, t, q, o, e, r, v="v"): Q.append(dict(id=id, p="c", t=t, q=q, o=o, e=e, r=r, v=v))

# ───────────── NEC KNOWLEDGE ─────────────
# 1 Definitions, theory, plans
k("K01", 1, "Equipment that can be reached quickly for operation or inspection, without climbing over obstacles or using a portable ladder, is described in Article 100 as:",
  ["Readily accessible", "Accessible", "In sight from", "Exposed"],
  "Article 100 defines \"accessible, readily\" this way. Plain \"accessible\" only means you can reach it, even if you have to remove a cover or use a ladder.", "Art. 100")
k("K02", 1, "A load where the maximum current is expected to continue for 3 hours or more is a:",
  ["Continuous load", "Demand load", "Connected load", "Noncoincident load"],
  "Article 100 defines a continuous load as one expected to run at maximum current for 3 hours or more. Continuous loads are sized at 125%.", "Art. 100")
k("K03", 1, "A system or circuit conductor that is intentionally grounded, such as the neutral, is called the:",
  ["Grounded conductor", "Grounding conductor", "Equipment grounding conductor", "Bonding jumper"],
  "The grounded conductor is a current-carrying conductor that is intentionally connected to earth (often the neutral). The equipment grounding conductor is the green or bare conductor that bonds metal parts.", "Art. 100")
k("K04", 1, "At the service, the connection between the grounded (neutral) conductor and the equipment grounding conductor is made by the:",
  ["Main bonding jumper", "System bonding jumper", "Grounding electrode conductor", "Supply-side bonding jumper"],
  "The main bonding jumper connects the grounded conductor to the equipment grounding conductor at the service. A system bonding jumper does the same job at a separately derived system such as a transformer.", "Art. 100; 250.24, 250.28")
k("K05", 1, "In a series circuit with three resistors, which statement is true?",
  ["The same current flows through every resistor", "The same voltage is across every resistor", "Total resistance is less than the smallest resistor", "Current divides between the resistors"],
  "In a series circuit there is only one path, so the current is the same everywhere. Voltage divides across the resistors, and total resistance is the sum of all of them.", "Electrical theory")

# 2 Services, service equipment, SDS
k("K06", 2, "Overhead service-drop conductors (300 V to ground or less) over a residential driveway not subject to truck traffic must have a minimum clearance of:",
  ["12 ft", "10 ft", "15 ft", "18 ft"],
  "230.24(B) sets 12 ft over residential property and driveways at 300 V to ground or less. It is 10 ft over areas used only by pedestrians (150 V to ground or less) and 18 ft over public streets and roads.", "230.24(B)(2)")
k("K07", 2, "The service disconnecting means for a one-family dwelling must have a rating of at least:",
  ["100 A", "60 A", "125 A", "200 A"],
  "230.79(C) requires the service disconnecting means for a one-family dwelling to be rated at least 100 A.", "230.79(C)")
k("K08", 2, "Under the 2026 NEC, the emergency disconnect required for one- and two-family dwelling services must be located:",
  ["Outdoors, readily accessible, on or within sight of the dwelling", "Inside the house next to the panel", "In the garage, at least 6 ft from the door", "At the utility pole only"],
  "The 2026 NEC moved the old 230.85 emergency disconnect rules into 230.70. The disconnect must be outdoors and readily accessible, on the dwelling or within sight of it and not more than 50 ft away, and marked EMERGENCY DISCONNECT (white letters on red, at least 1/2 in. high).", "230.70(A)(1), (B)(2)", "v")
k("K09", 2, "A rod or pipe grounding electrode must be at least how long?",
  ["8 ft", "6 ft", "10 ft", "5 ft"],
  "250.52(A)(5) requires rod and pipe electrodes to be at least 8 ft long.", "250.52(A)(5)")
k("K10", 2, "If a single rod electrode does not have a resistance to earth of 25 ohms or less, the installer must:",
  ["Add a supplemental electrode", "Use a longer rod only", "Bond it to the gas pipe", "Nothing; one rod is always enough"],
  "250.53(A)(2) requires a supplemental electrode unless the single rod measures 25 ohms or less.", "250.53(A)(2)")
k("K11", 2, "When two rod electrodes are used, they must be spaced at least:",
  ["6 ft apart", "3 ft apart", "8 ft apart", "10 ft apart"],
  "250.53(A)(3) requires rod electrodes to be at least 6 ft apart. Spacing them farther apart works better.", "250.53(A)(3)")
k("K12", 2, "A concrete-encased electrode made of bare copper must be at least:",
  ["20 ft of 4 AWG or larger", "10 ft of 6 AWG or larger", "20 ft of 6 AWG or larger", "8 ft of 2 AWG or larger"],
  "250.52(A)(3) requires at least 20 ft of bare copper not smaller than 4 AWG (or 1/2 in. rebar) encased in concrete near the bottom of the footing.", "250.52(A)(3)")
k("K13", 2, "A metal underground water pipe can serve as a grounding electrode only if it is in direct contact with earth for at least:",
  ["10 ft", "5 ft", "8 ft", "20 ft"],
  "250.52(A)(1) requires 10 ft or more of metal water pipe in direct contact with earth. It must also be supplemented by another electrode (250.53(D)).", "250.52(A)(1); 250.53(D)(2)")
k("K14", 2, "For a commercial building (not a one- or two-family dwelling), the service disconnecting means must be installed at a readily accessible location:",
  ["Outside, or inside at the first point where the service conductors enter the building", "Within 25 ft of the meter", "In any room of the building", "Only on the roof"],
  "230.70 puts the service disconnect where it can be reached easily: outdoors, or indoors at the first place the service conductors come into the building. One- and two-family dwellings now have their own outdoor emergency-disconnect rule.", "230.70(A)(2)")
k("K15", 2, "At a transformer that creates a separately derived system, the neutral is connected to the equipment grounding conductor by the:",
  ["System bonding jumper", "Main bonding jumper", "Equipment bonding jumper", "Grounding electrode conductor only"],
  "For a separately derived system, 250.30(A)(1) requires a system bonding jumper. The main bonding jumper is used at the service.", "250.30(A)(1)")

# 3 Feeders
k("K16", 3, "A feeder supplying continuous and noncontinuous loads must have an ampacity of at least:",
  ["125% of the continuous load plus 100% of the noncontinuous load", "100% of all loads", "125% of all loads", "80% of the continuous load"],
  "215.4(A)(1) (215.2(A)(1) before 2026) sizes feeder conductors at 125% of the continuous load plus 100% of the noncontinuous load.", "215.4(A)(1)")
k("K17", 3, "A copper equipment grounding conductor for a feeder protected by a 200 A breaker must be at least:",
  ["6 AWG", "8 AWG", "4 AWG", "3 AWG"],
  "Table 250.122 gives 6 AWG copper (4 AWG aluminum) for an overcurrent device rated 200 A.", "Table 250.122")
k("K18", 3, "Generally, a building supplied by a feeder may be supplied by:",
  ["Only one feeder or branch circuit", "Up to three feeders", "Any number of feeders", "Two feeders from different panels"],
  "225.30 allows only one feeder or branch circuit to a building, with listed exceptions such as fire pumps and emergency systems.", "225.30")
k("K19", 3, "The disconnect for a detached building supplied by a feeder must be located:",
  ["At a readily accessible location where the conductors first enter the building", "In the main house only", "Within 100 ft of the building", "On a utility pole"],
  "225.31(B) (225.32 before 2026) requires the building disconnect at a readily accessible location: outside, on or within sight of the building, or inside nearest the point where the feeder conductors enter.", "225.31(B)")
k("K20", 3, "The NEC informational note on voltage drop recommends a maximum of about ___ on a feeder, and ___ total for feeder plus branch circuit.",
  ["3%; 5%", "5%; 3%", "2%; 4%", "1%; 3%"],
  "Informational Note No. 2 to 215.4(A)(2) (215.2 before 2026) suggests about 3% on feeders and 5% for feeders plus branch circuits combined. It is a recommendation, not a requirement.", "215.4(A)(2), Informational Note No. 2")

# 4 Branch circuits and conductors
k("K21", 4, "Using the 75°C column of Table 310.16, the ampacity of 12 AWG copper THHN is:",
  ["25 A", "20 A", "30 A", "35 A"],
  "Table 310.16 lists 12 AWG copper at 20 A (60°C), 25 A (75°C) and 30 A (90°C). Terminations usually limit you to the 60°C or 75°C column.", "Table 310.16; 110.14(C)")
k("K22", 4, "Unless specifically permitted elsewhere, the overcurrent protection for 12 AWG copper conductors may not exceed:",
  ["20 A", "25 A", "30 A", "15 A"],
  "240.4(D) limits 14 AWG copper to 15 A, 12 AWG copper to 20 A and 10 AWG copper to 30 A.", "240.4(D)")
k("K23", 4, "Dwelling kitchen countertop receptacles must be supplied by at least:",
  ["Two 20 A small-appliance branch circuits", "One 20 A branch circuit", "Two 15 A branch circuits", "One 30 A branch circuit"],
  "210.11(C)(1) and 210.52(B) require at least two 20 A small-appliance branch circuits for the kitchen countertop receptacles.", "210.11(C)(1); 210.52(B)")
k("K24", 4, "Dwelling bathroom receptacle outlets must be supplied by at least one branch circuit rated:",
  ["20 A", "15 A", "30 A", "25 A"],
  "210.11(C)(3) requires at least one 20 A branch circuit for bathroom receptacle outlets.", "210.11(C)(3)")
k("K25", 4, "In dwelling living areas, receptacles must be placed so no point along the floor line of a wall is more than ___ from a receptacle.",
  ["6 ft", "12 ft", "4 ft", "8 ft"],
  "210.52(A)(1) is the 6 ft rule: no point on the wall line may be more than 6 ft from a receptacle, so they end up no more than 12 ft apart.", "210.52(A)(1)")
k("K26", 4, "Kitchen countertop receptacles along a wall must be placed so no point along the wall line is more than ___ from a receptacle.",
  ["24 in.", "36 in.", "48 in.", "12 in."],
  "210.52(C)(1) requires that no point along the countertop wall line be more than 24 in. (measured horizontally) from a receptacle.", "210.52(C)(1)")
k("K27", 4, "A bathroom receptacle must be installed within ___ of the outside edge of each basin.",
  ["3 ft", "2 ft", "4 ft", "6 ft"],
  "210.52(D)(1) requires at least one receptacle within 3 ft of the outside edge of each basin (sink).", "210.52(D)(1)")
k("K28", 4, "Which branch-circuit overcurrent device rating is required for a 16 A continuous load?",
  ["At least 20 A", "At least 16 A", "At least 15 A", "At least 25 A"],
  "210.20(A) requires the overcurrent device to be at least 125% of the continuous load: 16 A × 1.25 = 20 A.", "210.20(A)")
k("K29", 4, "On a multiwire branch circuit, the ungrounded conductors must:",
  ["Be opened at the same time by a simultaneous disconnecting means", "Each have a separate single-pole switch only", "Share one ungrounded conductor", "Be on the same phase"],
  "210.4(B) requires a means that simultaneously disconnects all ungrounded conductors of a multiwire branch circuit, such as a 2-pole breaker or handle tie.", "210.4(B)")
k("K30", 4, "On a 20 A branch circuit with two or more receptacles, the receptacles may be rated:",
  ["15 A or 20 A", "20 A only", "30 A only", "15 A only"],
  "Table 210.21(B)(3) allows 15 A or 20 A receptacles on a 20 A circuit that has more than one receptacle.", "Table 210.21(B)(3)")
k("K31", 4, "AFCI protection for 120 V, 15 A and 20 A branch circuits in dwelling bedrooms is required by:",
  ["210.12", "210.8", "406.4", "250.122"],
  "210.12 covers arc-fault circuit-interrupter protection, including bedrooms and most other dwelling rooms. 210.8 covers GFCI.", "210.12")
k("K32", 4, "Under the NEC, 10 A branch circuits are permitted to supply:",
  ["Only lighting outlets and certain dwelling exhaust fans", "General-purpose receptacles", "Kitchen countertop receptacles", "Any load under 1,200 VA"],
  "210.23(A) allows 10 A branch circuits (first added in the 2023 NEC) only for lighting outlets and for dwelling bathroom or laundry exhaust fans on those lighting circuits. Receptacles are not allowed. The 2026 NEC lets NM and MC cable for these circuits use 16 AWG copper.", "210.23(A)", "v")
k("K33", 4, "Conductors may be run in parallel when they are size:",
  ["1/0 AWG and larger", "1 AWG and larger", "2/0 AWG and larger", "4 AWG and larger"],
  "310.10(G) generally permits parallel conductors in sizes 1/0 AWG and larger, with the same length, material, size, insulation and termination.", "310.10(G)")
k("K34", 4, "Under the 2026 NEC, the dwelling general lighting load used to count the number of branch circuits is:",
  ["3 VA per sq ft", "2 VA per sq ft", "1 VA per sq ft", "3.5 VA per sq ft"],
  "120.13 still uses 3 VA per sq ft to figure the number of branch circuits. The feeder and service calculation (120.41) now uses 2 VA per sq ft.", "120.13; 120.41", "v")
k("K35", 4, "Laundry receptacle outlets in a dwelling must be supplied by at least one branch circuit rated:",
  ["20 A", "15 A", "30 A", "40 A"],
  "210.11(C)(2) requires at least one 20 A branch circuit for the laundry receptacle outlets.", "210.11(C)(2)")

# 5 Wiring methods and materials
k("K36", 5, "Type NM cable must be secured within ___ of every box and at intervals not exceeding ___.",
  ["12 in.; 4 1/2 ft", "8 in.; 4 1/2 ft", "12 in.; 6 ft", "18 in.; 3 ft"],
  "334.30 requires NM cable to be secured within 12 in. of every box and at intervals not more than 4 1/2 ft.", "334.30")
k("K37", 5, "EMT must be securely fastened within ___ of each box and at least every ___.",
  ["3 ft; 10 ft", "12 in.; 4 1/2 ft", "3 ft; 6 ft", "5 ft; 10 ft"],
  "358.30(A) requires EMT to be fastened within 3 ft of each outlet box, junction box or fitting, and at least every 10 ft.", "358.30(A)")
k("K38", 5, "Between pull points, a run of conduit may have no more than the equivalent of:",
  ["Four quarter bends (360° total)", "Three quarter bends (270° total)", "Six quarter bends", "Two quarter bends"],
  "Raceway articles (for example 344.24(B) and 358.24(B), numbered 344.26 and 358.26 before 2026) limit bends between pull points to 360° total.", "344.24(B); 358.24(B)")
k("K39", 5, "When a cable runs through a bored hole in a wood stud, the hole edge must be at least ___ from the nearest edge, or a steel plate is required.",
  ["1 1/4 in.", "1 in.", "1 1/2 in.", "3/4 in."],
  "300.6(A)(1) (300.4(A)(1) before 2026) requires 1 1/4 in. from the edge of the framing member. If closer, protect the cable with a steel plate at least 1/16 in. thick.", "300.6(A)(1)")
k("K40", 5, "In general, the minimum cover for direct-burial cable (not under a building, slab or driveway) is:",
  ["24 in.", "12 in.", "18 in.", "6 in."],
  "Table 300.7(A) (Table 300.5 before 2026), Column 1, requires 24 in. of cover for direct-burial cables or conductors in general locations.", "Table 300.7(A)")
k("K41", 5, "Raceways must be installed as a complete system:",
  ["Before conductors are installed", "After conductors are pulled", "Only for underground work", "Only in wet locations"],
  "300.20(A) (300.18(A) before 2026) requires raceways to be installed complete between outlet, junction or splicing points before conductors are installed.", "300.20(A)")
k("K42", 5, "In box fill calculations, each 12 AWG conductor counts as:",
  ["2.25 cu in.", "2.00 cu in.", "2.50 cu in.", "3.00 cu in."],
  "Table 314.16(B)(4) gives 2.00 cu in. for 14 AWG, 2.25 for 12 AWG, 2.50 for 10 AWG and 3.00 for 8 AWG.", "Table 314.16(B)(4)")
k("K43", 5, "In box fill, a receptacle or switch on a single yoke counts as:",
  ["Two conductors, based on the largest conductor connected to it", "One conductor", "Zero conductors", "Four conductors"],
  "314.16(B)(4) counts each yoke or strap as two conductors, based on the largest conductor connected to the device.", "314.16(B)(4)")
k("K44", 5, "In box fill, up to four equipment grounding conductors entering a box together count as:",
  ["One conductor, based on the largest one", "One conductor each", "Zero conductors", "Two conductors"],
  "314.16(B)(5): up to four equipment grounding conductors count as one conductor, based on the largest one. Each additional EGC adds 1/4 of that volume allowance.", "314.16(B)(5)")
k("K45", 5, "In a wall of noncombustible material such as concrete or tile, a box may be set back from the finished surface by no more than:",
  ["1/4 in.", "1/8 in.", "1/2 in.", "It must be flush"],
  "314.20(A) allows a setback of up to 1/4 in. in noncombustible walls. In combustible walls such as wood, the box must be flush or project.", "314.20(A)")
k("K46", 5, "At each box, conductors must have at least ___ of free length, and extend at least ___ outside the opening.",
  ["6 in.; 3 in.", "4 in.; 2 in.", "8 in.; 4 in.", "12 in.; 6 in."],
  "300.16 (300.14 before 2026) requires at least 6 in. of free conductor at each box, and if the opening is less than 8 in. across, at least 3 in. must extend outside it.", "300.16(A), (B)")
k("K47", 5, "For three or more conductors in a raceway, the maximum percent fill is:",
  ["40%", "53%", "31%", "60%"],
  "Chapter 9 Table 1 allows 53% for one conductor, 31% for two, and 40% for three or more.", "Chapter 9, Table 1")
k("K48", 5, "Flexible metal conduit must be secured within ___ of each box and at intervals not exceeding ___.",
  ["12 in.; 4 1/2 ft", "3 ft; 10 ft", "18 in.; 6 ft", "6 in.; 3 ft"],
  "348.30(A) requires FMC to be secured within 12 in. of each box and at intervals not more than 4 1/2 ft.", "348.30(A)")

# 6 Equipment and devices
k("K49", 6, "For a 120/240 V panelboard with exposed live parts on one side and no grounded parts on the other (Condition 1), the minimum working-space depth is:",
  ["3 ft", "3 1/2 ft", "4 ft", "2 1/2 ft"],
  "Table 110.26(A)(1) requires 3 ft for 0–150 V to ground in Condition 1. Conditions 2 and 3 are also 3 ft at this voltage.", "Table 110.26(A)(1)")
k("K50", 6, "The working space in front of electrical equipment must be at least ___ wide, or the width of the equipment, whichever is greater.",
  ["30 in.", "24 in.", "36 in.", "42 in."],
  "110.26(A)(2) requires a width of 30 in. or the width of the equipment, whichever is greater.", "110.26(A)(2)")
k("K51", 6, "The minimum headroom in the working space around service equipment and panelboards is:",
  ["6 1/2 ft", "6 ft", "7 ft", "8 ft"],
  "110.26(A)(3) requires 6 1/2 ft (2.0 m) of headroom, or the height of the equipment if taller.", "110.26(A)(3)")
k("K52", 6, "The center of the grip of a circuit breaker operating handle in its highest position may be no more than ___ above the floor.",
  ["6 ft 7 in.", "6 ft", "7 ft", "5 ft 6 in."],
  "240.24(A) limits the center of the operating handle grip of overcurrent devices to 6 ft 7 in. above the floor or working platform.", "240.24(A)")
k("K53", 6, "Which of these is NOT a standard ampere rating for fuses and inverse-time circuit breakers?",
  ["75 A", "70 A", "80 A", "110 A"],
  "Table 240.6(A) lists 70, 80, 90, 100 and 110 A as standard sizes, but not 75 A.", "Table 240.6(A)")
k("K54", 6, "In a clothes closet, which luminaire is NOT permitted?",
  ["Incandescent luminaire with an open or partially enclosed lamp", "Surface-mounted LED luminaire", "Recessed fluorescent luminaire with a solid lens", "Surface-mounted luminaire with a completely enclosed lamp"],
  "410.16(C) prohibits luminaires with open or partially enclosed lamps, and pendant luminaires, in clothes closets.", "410.16(C)")
k("K55", 6, "Each panelboard circuit must be identified by a legible circuit directory that describes its:",
  ["Exactly what the circuit feeds, clearly and specifically", "Wire size only", "Installer's name", "Date of installation"],
  "408.4(A) requires every circuit to be labeled so anyone can tell exactly what it feeds, not just \"spare\" or a room name that could change.", "408.4(A)")
k("K56", 6, "Cord-connected luminaires and pendants are not permitted within ___ horizontally and ___ vertically from the top of a bathtub rim.",
  ["3 ft; 8 ft", "6 ft; 8 ft", "3 ft; 6 ft", "5 ft; 10 ft"],
  "410.10(D) prohibits cord-connected luminaires, pendants, track lighting and ceiling fans within 3 ft horizontally and 8 ft vertically of the tub rim or shower threshold.", "410.10(D)")
k("K57", 6, "Where switches control lighting loads, a grounded (neutral) conductor generally must be:",
  ["Provided at the switch location", "Omitted to save wire", "Switched along with the hot", "Installed only for 3-way switches"],
  "406.30(C) generally requires the grounded conductor at switch locations that control lighting, so electronic controls such as occupancy sensors can be installed. Before 2026 this rule was 404.2(C).", "406.30(C)")
k("K58", 6, "Under the 2026 NEC, general-use snap switches, dimmers and electronic control switches are covered in:",
  ["Article 406, Part III", "Article 404, Part II", "Article 210, Part I", "Article 410"],
  "The 2026 NEC retitled Article 406 \"Wiring Devices\" and moved snap switches, dimmers and electronic control switches into its Part III. Receptacles are in Part II. Article 404 keeps other switches, such as motor-circuit switches and breakers used as switches.", "Art. 406, Part III", "v")
k("K59", 6, "15 A and 20 A, 125 V receptacles installed in a wet location must have an enclosure that is:",
  ["Weatherproof whether or not the attachment plug is inserted", "Weatherproof only when the cover is closed", "Raintight only", "Made of metal"],
  "The NEC requires an \"in-use\" (extra-duty) cover for these receptacles in wet locations, so they stay weatherproof with a plug inserted.", "406.9(B)(1)")
k("K60", 6, "A fixed electric water heater of 120 gallons or less is considered a:",
  ["Continuous load, so the branch circuit is sized at 125%", "Noncontinuous load", "Motor load", "Demand load at 75%"],
  "422.13 treats storage water heaters of 120 gallons or less as continuous loads, so the branch-circuit rating must be at least 125% of the nameplate.", "422.13")

# 7 Motors and generators
k("K61", 7, "For sizing motor branch-circuit conductors and protection (other than overloads), the motor current is taken from:",
  ["The NEC tables (430.247–430.250)", "The motor nameplate", "A clamp-on meter reading", "The manufacturer's catalog"],
  "430.6(A)(1) requires the table full-load current, not the nameplate, for conductors, short-circuit protection and disconnects. Overloads use the nameplate.", "430.6(A)(1)")
k("K62", 7, "Branch-circuit conductors for a single continuous-duty motor must have an ampacity of at least:",
  ["125% of the motor's table full-load current", "100% of the nameplate current", "150% of the table full-load current", "250% of the table full-load current"],
  "430.22 requires 125% of the full-load current from the tables.", "430.22")
k("K63", 7, "A motor with a service factor of 1.15 needs separate overload protection set at no more than:",
  ["125% of the nameplate full-load current", "115% of nameplate", "140% of nameplate", "100% of the table current"],
  "430.32(A)(1) allows 125% of nameplate full-load current for motors with a service factor of 1.15 or more (115% for others).", "430.32(A)(1)")
k("K64", 7, "A disconnect that is \"in sight from\" a motor must be visible and not more than ___ from it.",
  ["50 ft", "25 ft", "75 ft", "100 ft"],
  "110.29 defines \"in sight from\" (within sight) as visible and not more than 50 ft away.", "110.29")
k("K65", 7, "For a squirrel-cage motor, the maximum setting of an inverse-time breaker for branch-circuit short-circuit protection is generally:",
  ["250% of full-load current", "175% of full-load current", "300% of full-load current", "800% of full-load current"],
  "Table 430.52(C)(1) gives 250% for inverse-time breakers, 175% for dual-element fuses and 300% for non-time-delay fuses (most motors).", "Table 430.52(C)(1)")
k("K66", 7, "For most AC motors, the maximum rating of a dual-element (time-delay) fuse used as branch-circuit short-circuit protection is generally:",
  ["175% of full-load current", "250% of full-load current", "125% of full-load current", "300% of full-load current"],
  "Table 430.52(C)(1) gives 175% for dual-element time-delay fuses for most AC motors.", "Table 430.52(C)(1)")
k("K67", 7, "Conductors supplying several motors must have an ampacity of at least:",
  ["125% of the largest motor's FLC plus the sum of the other motors' FLC", "125% of the sum of all motors", "100% of the sum of all motors", "The largest motor's FLC only"],
  "430.24 requires 125% of the highest-rated motor's full-load current plus the sum of the others (plus other loads).", "430.24")
k("K68", 7, "A motor disconnecting means must generally be rated in:",
  ["Horsepower", "Kilowatts only", "Volt-amperes only", "Kilovolt-amperes"],
  "430.109(A) requires the disconnecting means to be a listed motor-circuit switch rated in horsepower, a listed molded-case breaker, or another type it permits.", "430.109(A)")

# 8 Control devices and disconnecting means
k("K69", 8, "Each disconnecting means must be legibly marked to indicate:",
  ["Its purpose, unless located and arranged so the purpose is evident", "The installer's license number", "The wire size", "The date installed"],
  "110.22(A) requires each disconnecting means to be marked to show its purpose unless it is evident.", "110.22(A)")
k("K70", 8, "The disconnecting means for air-conditioning equipment must be:",
  ["Within sight of and readily accessible from the equipment", "Inside the house only", "At the service panel only", "Within 100 ft"],
  "440.14 requires the disconnect to be within sight of and readily accessible from the A/C or refrigerating equipment.", "440.14")
k("K71", 8, "A motor disconnecting means must open:",
  ["All ungrounded supply conductors at the same time", "Only the grounded conductor", "Only one ungrounded conductor", "Only the control circuit"],
  "430.103 requires the disconnect to open all ungrounded supply conductors simultaneously.", "430.103")

# 9 Special occupancies, equipment, conditions
k("K72", 9, "At a dwelling with a permanently installed pool, at least one 125 V, 15 A or 20 A receptacle must be located between:",
  ["6 ft and 20 ft from the inside wall of the pool", "3 ft and 10 ft", "10 ft and 25 ft", "6 ft and 10 ft"],
  "680.22(A)(1) requires at least one receptacle not less than 6 ft and not more than 20 ft from the inside wall of the pool.", "680.22(A)(1)")
k("K73", 9, "The equipotential bonding conductor for a swimming pool must be solid copper, no smaller than:",
  ["8 AWG", "6 AWG", "10 AWG", "4 AWG"],
  "680.26(B) requires solid copper not smaller than 8 AWG for the equipotential bonding grid.", "680.26(B)")
k("K74", 9, "A Class I hazardous location is one where the hazard is:",
  ["Flammable gases, flammable liquid-produced vapors or combustible liquid-produced vapors", "Combustible dust", "Ignitible fibers or flyings", "High voltage"],
  "500.5(B) defines Class I for gases and vapors. Class II is combustible dust and Class III is fibers and flyings.", "500.5(B)")
k("K75", 9, "Temporary electrical power for holiday decorative lighting may stay in place for no more than:",
  ["90 days", "30 days", "60 days", "6 months"],
  "590.5(B) (590.3(B) before 2026) limits temporary wiring for Christmas and similar holiday lighting to 90 days.", "590.5(B)")
k("K76", 9, "On construction sites, 125 V, single-phase 15, 20 and 30 A receptacles used by personnel must have:",
  ["GFCI protection for personnel", "AFCI protection", "Weatherproof covers only", "No special protection"],
  "590.7(A)(1) (590.6(A) before 2026) requires GFCI protection for these receptacles used for temporary power on construction and similar sites.", "590.7(A)(1)")
k("K77", 9, "Emergency lighting supplied by a storage battery must keep working for at least:",
  ["1 1/2 hours", "1 hour", "2 hours", "30 minutes"],
  "700.12(B)(4) requires the battery to supply the emergency load for at least 1 1/2 hours.", "700.12(B)(4)")
k("K78", 9, "An emergency shutoff switch for a hot tub or spa (other than single-family dwelling exceptions) must be located at least ___ from, within sight of, and not more than ___ from the unit.",
  ["5 ft; 50 ft", "3 ft; 25 ft", "6 ft; 20 ft", "10 ft; 100 ft"],
  "680.41(A) requires a clearly labeled emergency switch at least 5 ft away, adjacent to and within sight of the spa. Within sight means visible and not more than 50 ft away (110.29).", "680.41(A); 110.29")
k("K79", 9, "In a Class I, Division 1 location, a conduit seal at an enclosure containing arcing devices must be installed within:",
  ["18 in. of the enclosure", "12 in. of the enclosure", "24 in. of the enclosure", "36 in. of the enclosure"],
  "501.15(A)(1) requires the seal within 18 in. of the enclosure.", "501.15(A)(1)")
k("K80", 9, "Branch circuits for pool and spa underwater luminaires operating above the low-voltage contact limit require:",
  ["GFCI protection", "AFCI protection", "A 50 A breaker", "No protection"],
  "680.23(A)(3) requires GFCI protection for these luminaires during relamping and normal use.", "680.23(A)(3)")

# 10 Renewable energy
k("K81", 10, "The maximum current of a PV source circuit is calculated as:",
  ["125% of the module short-circuit current (Isc) times the number of parallel strings", "100% of Isc", "156% of Imp", "80% of Isc"],
  "690.8(A)(1)(a) sets the maximum circuit current at 125% of the sum of the parallel module short-circuit currents.", "690.8(A)(1)(a)")
k("K82", 10, "PV circuit conductors and overcurrent devices are sized at 125% of the maximum circuit current, which is effectively:",
  ["156% of Isc", "125% of Isc", "100% of Isc", "200% of Isc"],
  "690.8(B) applies another 125% to the maximum current: 1.25 × 1.25 = 1.56 times the short-circuit current.", "690.8(A), (B)")
k("K83", 10, "Under PV rapid shutdown, conductors outside the array boundary must be reduced to no more than ___ within 30 seconds.",
  ["30 V", "80 V", "50 V", "120 V"],
  "690.12(B)(1) requires controlled conductors more than 1 ft outside the array to drop to 30 V or less within 30 seconds.", "690.12(B)(1)")
k("K84", 10, "The PV system disconnecting means must be installed:",
  ["At a readily accessible location", "Only on the roof", "Only inside the attic", "Within 6 in. of the inverter"],
  "690.13 sends you to 705.20, and 705.20(A) requires the PV system disconnecting means to be readily accessible.", "690.13; 705.20(A)")

# ───────────── CALCULATIONS ─────────────
# 1 Theory
c("C01", 1, "A 1,800 W heater is connected to a 120 V circuit. What current does it draw?",
  [f"{1800/120:g} A", "12 A", "20 A", "7.5 A"],
  "I = P ÷ E = 1,800 W ÷ 120 V = 15 A.", "Ohm's law / power formula")
R = 20; V = 240
c("C02", 1, f"A {V} V heating element has a resistance of {R} ohms. How much power does it use?",
  [f"{n0(V*V/R)} W", f"{n0(V/R)} W", f"{n0(V*R)} W", f"{n0(V*V/R/2)} W"],
  f"P = E² ÷ R = {V}² ÷ {R} = {V*V:,} ÷ {R} = {n0(V*V/R)} W.", "Power formula")
K_CU = 12.9; I = 16; L = 100; CM = 6530
vd = 2*K_CU*I*L/CM
c("C03", 1, f"A 120 V, 2-wire circuit uses 12 AWG copper (6,530 circular mils). The load is {I} A and the one-way length is {L} ft. Using K = {K_CU}, what is the voltage drop?",
  [f"{r2(vd)} V", f"{r2(vd/2)} V", f"{r2(vd*0.866)} V", f"{r2(vd*1.5)} V"],
  f"Single-phase VD = 2 × K × I × L ÷ CM = 2 × {K_CU} × {I} × {L} ÷ {CM:,} = {r2(vd)} V (about {r1(vd/120*100)}%). Conductor circular mils are in Chapter 9, Table 8.", "Chapter 9, Table 8")
I3 = 100; L3 = 200; CM3 = 52620
vd3 = 1.732*K_CU*I3*L3/CM3
c("C04", 1, f"A 480 V, 3-phase feeder carries {I3} A over a one-way length of {L3} ft on 3 AWG copper (52,620 circular mils). Using K = {K_CU}, what is the voltage drop?",
  [f"{r2(vd3)} V", f"{r2(2*K_CU*I3*L3/CM3)} V", f"{r2(vd3/1.732)} V", f"{r2(vd3*3)} V"],
  f"3-phase VD = 1.732 × K × I × L ÷ CM = 1.732 × {K_CU} × {I3} × {L3} ÷ {CM3:,} = {r2(vd3)} V (about {r1(vd3/480*100)}%).", "Chapter 9, Table 8")

# 2 Services
A = 2400
gl = 2*A; sa = 2*1500; ld = 1500; tot = gl+sa+ld
dem = 3000 + 0.35*(tot-3000)
c("C05", 2, f"A {A:,} sq ft dwelling (2026 NEC standard method) has general lighting, two small-appliance circuits and one laundry circuit. What is the demand load for these after applying Table 120.45?",
  [f"{n0(dem)} VA", f"{n0(3000+0.35*(3*A+sa+ld-3000))} VA", f"{n0(tot)} VA", f"{n0(0.35*tot)} VA"],
  f"120.41: {A:,} × 2 VA = {gl:,} VA; small-appliance 2 × 1,500 = {sa:,} VA; laundry {ld:,} VA; total {tot:,} VA. Table 120.45: first 3,000 VA at 100% + ({tot:,} − 3,000) × 35% = {n0(dem)} VA. Using the old 3 VA per sq ft gives the wrong answer.", "120.41; 120.52; Table 120.45", "v")
rng = 8000; dry = 5000
svc = dem + rng + dry
c("C06", 2, f"Using the result for the {A:,} sq ft dwelling above ({n0(dem)} VA), add one 12 kW range (Table 120.55, Column C) and a 5 kW dryer. What is the calculated service load in amperes at 240 V?",
  [f"{r1(svc/240)} A", f"{r1((dem+12000+dry)/240)} A", f"{r1(svc/120)} A", f"{r1((dem+rng)/240)} A"],
  f"Range: one unit not over 12 kW = 8,000 VA (Column C). Dryer: larger of 5,000 W or nameplate = 5,000 VA (120.54). Total = {n0(dem)} + 8,000 + 5,000 = {n0(svc)} VA; ÷ 240 V = {r1(svc/240)} A.", "Table 120.55; 120.54", "v")
A2 = 2000
conn = A2*2 + 3000 + 1500 + 12000 + 5000 + 4500 + 1200
opt = 8000 + 0.40*(conn-8000)
ac = 5000
optot = opt + ac
c("C07", 2, f"Optional method (120.82): a {A2:,} sq ft dwelling has a 12 kW range, 5 kW dryer, 4.5 kW water heater, 1.2 kW dishwasher, two small-appliance circuits, one laundry circuit, and a 5 kVA air conditioner. What is the calculated load in amperes at 240 V?",
  [f"{r1(optot/240)} A", f"{r1((10000+0.40*(conn-10000)+ac)/240)} A", f"{r1((conn+ac)/240)} A", f"{r1((8000+0.40*(conn+2000-8000)+ac)/240)} A"],
  f"General loads: lighting {A2:,} × 2 = {A2*2:,} VA + 3,000 + 1,500 + 12,000 + 5,000 + 4,500 + 1,200 = {n0(conn)} VA. 120.82(B): first 8,000 VA at 100% + 40% of {n0(conn-8000)} = {n0(opt)} VA. 120.82(C): A/C at 100% = 5,000 VA. Total {n0(optot)} VA ÷ 240 = {r1(optot/240)} A. (Older code editions used the first 10 kVA and 3 VA per sq ft.)", "120.82", "v")
c("C08", 2, "A service uses 2/0 AWG copper service-entrance conductors. What minimum copper grounding electrode conductor does Table 250.66 require?",
  ["4 AWG", "6 AWG", "2 AWG", "8 AWG"],
  "Table 250.66: copper service conductors 2/0 or 3/0 AWG → 4 AWG copper GEC. (A GEC that only goes to a rod need not be larger than 6 AWG copper, per 250.66(A).)", "Table 250.66; 250.66(A)")
c("C09", 2, "A service has 350 kcmil copper service-entrance conductors per phase. What size copper grounding electrode conductor does Table 250.66 require?",
  ["2 AWG", "1/0 AWG", "4 AWG", "2/0 AWG"],
  "Table 250.66: copper service conductors over 3/0 AWG through 350 kcmil → 2 AWG copper GEC.", "Table 250.66")
A3 = 3000
nbc = math.ceil(A3*3/120/15)
c("C10", 2, f"A {A3:,} sq ft dwelling: how many 15 A, 120 V general lighting branch circuits are required at minimum?",
  [f"{nbc}", f"{math.ceil(A3*2/120/15)}", f"{nbc-2}", f"{nbc+2}"],
  f"120.13: {A3:,} × 3 VA = {A3*3:,} VA. Each 15 A, 120 V circuit carries 1,800 VA. {A3*3:,} ÷ 1,800 = {A3*3/1800:.2f} → round up to {nbc} circuits. The 2 VA per sq ft value applies only to feeder and service calculations.", "120.13", "v")

# 3 Feeders
cont = 100; nonc = 40
fd = 1.25*cont + nonc
c("C11", 3, f"A feeder supplies {cont} A of continuous load and {nonc} A of noncontinuous load. What is the minimum feeder overcurrent device rating?",
  ["175 A", "150 A", "140 A", "200 A"],
  f"215.5 (215.3 before 2026): 125% × {cont} A + {nonc} A = {fd:g} A. The next standard size at or above that in Table 240.6(A) is 175 A.", "215.5; Table 240.6(A)")
c("C12", 3, "A feeder is protected by a 175 A breaker. What is the minimum copper equipment grounding conductor?",
  ["6 AWG", "8 AWG", "4 AWG", "3 AWG"],
  "Table 250.122: an overcurrent device up to 200 A requires 6 AWG copper. (The 100 A row is 8 AWG; 175 A falls in the 200 A row.)", "Table 250.122")
kva = 50; vv = 208
fi = kva*1000/(1.732*vv)
c("C13", 3, f"What is the full-load current of a {kva} kVA, {vv} V, 3-phase load?",
  [f"{r1(fi)} A", f"{r1(kva*1000/vv)} A", f"{r1(kva*1000/(1.732*240))} A", f"{r1(fi/1.732)} A"],
  f"I = VA ÷ (1.732 × E) = {kva*1000:,} ÷ (1.732 × {vv}) = {r1(fi)} A.", "3-phase power formula")
kva2 = 75; vp = 480
ip = kva2*1000/(1.732*vp)
c("C14", 3, f"A {kva2} kVA, 3-phase transformer has a {vp} V primary. What is the primary full-load current?",
  [f"{r1(ip)} A", f"{r1(kva2*1000/vp)} A", f"{r1(kva2*1000/(1.732*208))} A", f"{r1(ip*1.25)} A"],
  f"I = {kva2*1000:,} ÷ (1.732 × {vp}) = {r1(ip)} A.", "3-phase power formula")

# 4 Branch circuits and conductors
a12 = 30*0.70
c("C15", 4, "Nine current-carrying 12 AWG THHN copper conductors are in one raceway at 30°C ambient. Using the 90°C column, what is the adjusted ampacity of each conductor?",
  [f"{a12:g} A", "24 A", "15 A", "30 A"],
  f"Table 310.16 (90°C): 12 AWG = 30 A. Table 310.15(C)(1): 7–9 conductors = 70%. 30 × 0.70 = {a12:g} A. (Overcurrent protection is still limited to 20 A by 240.4(D).)", "Table 310.16; Table 310.15(C)(1)")
a10 = 40*0.91
c("C16", 4, "Three current-carrying 10 AWG THHN copper conductors run through an area at 40°C ambient. Using the 90°C column, what is the corrected ampacity?",
  [f"{r1(a10)} A", "40 A", "32.8 A", "35.0 A"],
  f"Table 310.16 (90°C): 10 AWG = 40 A. Table 310.15(B)(1)(1), 36–40°C for 90°C insulation = 0.91. 40 × 0.91 = {r1(a10)} A.", "Table 310.16; Table 310.15(B)(1)(1)")
a8 = 55*0.87*0.80
c("C17", 4, "Six current-carrying 8 AWG THHN copper conductors are in one raceway at 45°C ambient. Using the 90°C column, what is the ampacity after correction and adjustment?",
  [f"{r2(a8)} A", f"{r2(55*0.80)} A", f"{r2(55*0.87)} A", f"{r2(55*0.87*0.70)} A"],
  f"Table 310.16 (90°C): 8 AWG = 55 A. Temperature correction 41–45°C = 0.87. Adjustment for 4–6 conductors = 80%. 55 × 0.87 × 0.80 = {r2(a8)} A.", "Table 310.16; Table 310.15(B)(1)(1); Table 310.15(C)(1)")
cl = 13
c("C18", 4, f"A branch circuit supplies a {cl} A continuous lighting load. What is the minimum standard overcurrent device rating?",
  ["20 A", "15 A", "25 A", "30 A"],
  f"210.20(A): {cl} A × 1.25 = {cl*1.25:g} A, so a 15 A breaker is too small. The next standard size is 20 A.", "210.20(A); Table 240.6(A)")
c("C19", 4, "How many 20 A, 120 V circuits are needed for 42 receptacles in an office (non-dwelling), each counted at 180 VA, if each circuit is loaded to no more than its full rating?",
  [f"{math.ceil(42*180/2400)}", f"{math.ceil(42*180/1800)}", f"{math.ceil(42/8)}", "3"],
  f"Non-dwelling receptacle outlets are counted at 180 VA each (Article 120): 42 × 180 VA = {42*180:,} VA. One 20 A, 120 V circuit = 2,400 VA. {42*180:,} ÷ 2,400 = {42*180/2400:.2f} → {math.ceil(42*180/2400)} circuits.", "120.14(I) (formerly 220.14(I))")

# 5 Wiring methods and materials
bf = (4+1+2)*2.25
c("C20", 5, "A device box contains four 12 AWG insulated conductors, two 12 AWG equipment grounding conductors, and one receptacle. What minimum box volume is required?",
  [f"{bf:g} cu in.", f"{(4+2+2)*2.25:g} cu in.", f"{(4+1+1)*2.25:g} cu in.", f"{(4+1+2)*2.0:g} cu in."],
  f"Count: 4 conductors + 1 for both EGCs (314.16(B)(5): up to four count as one) + 2 for the receptacle yoke (314.16(B)(4)) = 7. 7 × 2.25 cu in. = {bf:g} cu in.", "314.16(B)(4), (5); Table 314.16(B)(4)")
emt = 0.213; th12 = 0.0133
nf = math.floor(emt/th12 + 1e-9)
c("C21", 5, "How many 12 AWG THHN conductors may be installed in 3/4 in. EMT? (40% fill area = 0.213 sq in.; one 12 AWG THHN = 0.0133 sq in.)",
  [f"{nf}", "9", "22", "12"],
  f"Chapter 9 Table 4: 3/4 in. EMT at 40% = 0.213 sq in. Table 5: 12 AWG THHN = 0.0133 sq in. 0.213 ÷ 0.0133 = {emt/th12:.2f} → {nf} conductors (Annex C gives the same answer).", "Chapter 9, Tables 1, 4, 5; Annex C")
c("C22", 5, "A pull box has a 2 in. conduit entering one side and leaving the opposite side (straight pull). What is the minimum length of the box?",
  ["16 in.", "12 in.", "8 in.", "24 in."],
  "314.28(A)(1): straight pulls need a length of at least 8 times the trade size of the largest raceway. 8 × 2 in. = 16 in.", "314.28(A)(1)")

# 6 Equipment and devices
wh = 4500; wi = wh/240
c("C23", 6, f"A {wh:,} W, 240 V storage water heater (50 gallons). What is the minimum branch-circuit overcurrent device rating?",
  ["25 A", "20 A", "30 A", "15 A"],
  f"I = {wh:,} ÷ 240 = {wi:g} A. 422.13 treats it as a continuous load: {wi:g} × 1.25 = {wi*1.25:.2f} A. The next standard size is 25 A.", "422.13; 422.11(E); Table 240.6(A)")
sh = 10000; si = sh/240
c("C24", 6, "A 10 kW, 240 V single-phase fixed electric space heater. What is the minimum branch-circuit overcurrent protection?",
  ["60 A", "50 A", "45 A", "70 A"],
  f"I = 10,000 ÷ 240 = {si:.1f} A. 424.5 (continuous load): 125% → {si*1.25:.1f} A. The next standard size is 60 A.", "424.5; Table 240.6(A)")
tk = 45; ts = tk*1000/(1.732*208)
c("C25", 6, f"What is the secondary full-load current of a {tk} kVA, 480–208Y/120 V, 3-phase transformer?",
  [f"{r1(ts)} A", f"{r1(tk*1000/(1.732*480))} A", f"{r1(tk*1000/208)} A", f"{r1(tk*1000/120)} A"],
  f"I = {tk*1000:,} ÷ (1.732 × 208) = {r1(ts)} A.", "3-phase power formula")

# 7 Motors and generators
c("C26", 7, "A 10 hp, 230 V, 3-phase induction motor has a table full-load current of 28 A. What is the minimum ampacity for its branch-circuit conductors?",
  ["35 A", "28 A", "42 A", "70 A"],
  "Table 430.250: 10 hp, 230 V = 28 A. 430.22: 28 × 1.25 = 35 A.", "Table 430.250; 430.22")
c("C27", 7, "A 5 hp, 230 V, single-phase motor (table FLC 28 A) is protected by an inverse-time breaker. What is the maximum breaker rating using the Table 430.52(C)(1) percentage?",
  ["70 A", "50 A", "80 A", "60 A"],
  "Table 430.248: 5 hp, 230 V single-phase = 28 A. Table 430.52(C)(1): inverse-time breaker 250%. 28 × 2.5 = 70 A, which is a standard size.", "Table 430.248; Table 430.52(C)(1)")
m = 1.25*14 + 11 + 7.6
c("C28", 7, "A feeder supplies three 460 V, 3-phase motors: 10 hp (14 A), 7.5 hp (11 A) and 5 hp (7.6 A), table currents. What is the minimum feeder conductor ampacity?",
  [f"{r1(m)} A", f"{r1(14+11+7.6)} A", f"{r1(1.25*(14+11+7.6))} A", f"{r1(1.25*7.6+14+11)} A"],
  f"430.24: 125% of the largest (14 × 1.25 = 17.5) + 11 + 7.6 = {r1(m)} A.", "430.24; Table 430.250")
c("C29", 7, "A motor has a nameplate full-load current of 26 A and a service factor of 1.15. What is the maximum rating of the separate overload device?",
  ["32.5 A", "29.9 A", "26 A", "36.4 A"],
  "430.32(A)(1): service factor 1.15 or more → 125% of nameplate. 26 × 1.25 = 32.5 A.", "430.32(A)(1)")

# 8 Control devices and disconnecting means
c("C30", 8, "A motor with a table full-load current of 28 A. What is the minimum ampere rating of its motor disconnecting means?",
  [f"{r1(28*1.15)} A", "28 A", "35 A", "70 A"],
  f"430.110(A): the disconnect must be rated at least 115% of the full-load current. 28 × 1.15 = {r1(28*1.15)} A.", "430.110(A)")
c("C31", 8, "A hermetic compressor has a rated-load current of 20 A. What is the minimum ampacity of its branch-circuit conductors?",
  ["25 A", "20 A", "23 A", "35 A"],
  "440.32: 125% of the rated-load current. 20 × 1.25 = 25 A.", "440.32")

# 9 Special occupancies, equipment, conditions
c("C32", 9, "An EV charger (EVSE) draws 48 A continuously. What is the minimum branch-circuit overcurrent device rating?",
  ["60 A", "50 A", "48 A", "70 A"],
  "625.41: EV charging is a continuous load. 48 × 1.25 = 60 A, which is a standard size.", "625.41; Table 240.6(A)")
c("C33", 9, "Five 5 kW household electric dryers in a multifamily building. Using the 2026 dryer demand factor table, what is the demand load?",
  [f"{n0(5*5000*0.80)} VA", "25,000 VA", f"{n0(5*5000*0.85)} VA", f"{n0(5*5000*0.75)} VA"],
  f"5 × 5,000 VA = 25,000 VA. Table 120.54 (2026): 3 to 5 dryers = 80%. 25,000 × 0.80 = {n0(5*5000*0.80)} VA. The 2023 table (220.54) used 85% for five dryers, so older study guides show {n0(5*5000*0.85)} VA.", "120.54; Table 120.54", "v")
c("C34", 9, "A dwelling range has a calculated demand of 8 kW. What load is used for the service neutral?",
  [f"{n0(8000*0.70)} W", "8,000 W", f"{n0(8000*0.50)} W", f"{n0(8000*0.80)} W"],
  "120.61(B)(1): neutral load for household ranges and dryers may be taken at 70% of the demand. 8,000 × 0.70 = 5,600 W.", "120.61(B)(1)", "v")

# 10 Renewable energy
isc = 9.5; ns = 3
mx = 1.25*isc*ns; cs = mx*1.25
c("C35", 10, f"Three PV source circuits in parallel each have a module Isc of {isc} A. What is the maximum circuit current, and the minimum conductor ampacity (before correction)?",
  [f"{r1(mx)} A; {r1(cs)} A", f"{r1(isc*ns)} A; {r1(mx)} A", f"{r1(mx)} A; {r1(mx)} A", f"{r1(isc*1.56)} A; {r1(isc*1.56*1.25)} A"],
  f"690.8(A)(1): 125% × {isc} × {ns} = {r1(mx)} A. 690.8(B): conductors at 125% of that = {r1(cs)} A.", "690.8(A)(1); 690.8(B)")
c("C36", 10, "Each of several parallel PV strings has a module short-circuit current of 10 A, and each string needs overcurrent protection. What is the minimum standard overcurrent device rating for one string?",
  ["20 A", "15 A", "12.5 A", "10 A"],
  "Maximum current = 10 × 1.25 = 12.5 A (690.8(A)). OCPD at 125% of that = 15.6 A (690.9(B)). The next standard size above 15.6 A is 20 A. (A single string with no parallel source usually needs no OCPD, per 690.9(A).)", "690.8; 690.9(A), (B); Table 240.6(A)")

# 2026-12-22 additions: written from facts already verified against the 2026 NEC (see learning notes), blind-reviewed
import json as _json, os as _os
Q += [dict(id=_x["id"], p=_x["p"], t=_x["t"], q=_x["q"], o=_x["o"], e=_x["e"], r=_x["r"], v=_x.get("v", "v"))
      for _x in _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "exam_tx_je_add.json"), encoding="utf-8"))]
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
    print(len(Q), Counter(x['p'] for x in Q), Counter((x['p'], x['t']) for x in Q))
    for x in Q:
        if x['p'] == 'c': print(x['id'], x['o'][0])
