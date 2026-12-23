# -*- coding: utf-8 -*-
"""Texas Master Electrician practice bank (English master), 2026 NEC.

Original questions written by ConstructionExam.org from public sources; not actual or recalled PSI exam items.
Same fields as exam_tx_je.py (id, p, t, q, o, e, r, v). Option 0 is correct here; pages shuffle.
Every item was written AFTER checking the 2026 NEC in the NFPA free-access viewer (2026-12-14); facts and
viewer pages are in the learning notes. Section numbers that moved in 2026 say "(was ... before 2026)".
PSI rule: exceptions and optional methods are used only when the stem says so.
Mock exams also draw from the verified journeyman items (same 10 content areas).
"""
import math

AREAS = {
 1: "Definitions, theory and plans", 2: "Services, service equipment and separately derived systems",
 3: "Feeders", 4: "Branch circuits and conductors", 5: "Wiring methods and materials",
 6: "Equipment and devices", 7: "Motors and generators", 8: "Control devices and disconnecting means",
 9: "Special occupancies, equipment and conditions", 10: "Renewable energy",
}
# PSI scored-item counts per area (Master, bulletin updated 12/1/2026)
OUTLINE = {"k": {1: 7, 2: 11, 3: 4, 4: 11, 5: 7, 6: 8, 7: 7, 8: 3, 9: 8, 10: 4},
           "c": {1: 2, 2: 8, 3: 3, 4: 4, 5: 2, 6: 2, 7: 6, 8: 1, 9: 1, 10: 1}}
MOCK = {"k": {"n": 75, "min": 150}, "c": {"n": 33, "min": 170}}

def r1(x): return f"{x:,.1f}"
def r2(x): return f"{x:,.2f}"
def n0(x): return f"{x:,.0f}"
STD = [15,20,25,30,35,40,45,50,60,70,80,90,100,110,125,150,175,200,225,250,300,350,400,450,500,600,700,800,1000,1200,1600,2000]
def up(x):  return next(s for s in STD if s >= x - 1e-9)
def down(x): return max(s for s in STD if s <= x + 1e-9)

Q = []
def k(id, t, q, o, e, r, v="v"): Q.append(dict(id=id, p="k", t=t, q=q, o=o, e=e, r=r, v=v))
def c(id, t, q, o, e, r, v="v"): Q.append(dict(id=id, p="c", t=t, q=q, o=o, e=e, r=r, v=v))

# ───────────── NEC KNOWLEDGE ─────────────
# 1 Definitions, theory, plans
k("MK01", 1, "In a 3-phase, 4-wire wye system, how does the line-to-line voltage compare with the line-to-neutral voltage?",
  ["It is 1.732 times the line-to-neutral voltage", "It is equal to the line-to-neutral voltage", "It is twice the line-to-neutral voltage", "It is 1.414 times the line-to-neutral voltage"],
  "In a wye system the line-to-line voltage is √3 (1.732) times the line-to-neutral voltage. Example: 120 V × 1.732 = 208 V; 277 V × 1.732 = 480 V.", "Electrical theory")
k("MK02", 1, "A single-phase transformer steps 480 V down to 120 V. Ignoring losses, how does the secondary current compare with the primary current?",
  ["The secondary current is 4 times the primary current", "The secondary current is 1/4 of the primary current", "They are equal", "The secondary current is 2 times the primary current"],
  "Power in equals power out. The voltage ratio is 480 ÷ 120 = 4, so the current goes the other way: the low-voltage side carries 4 times the current.", "Transformer theory")
k("MK03", 1, "Power factor is the ratio of:",
  ["True power (watts) to apparent power (volt-amperes)", "Apparent power to true power", "Reactive power to true power", "Voltage to current"],
  "PF = W ÷ VA. A load with 0.8 power factor draws 1,000 VA to deliver 800 W of true power.", "Electrical theory")
k("MK04", 1, "Under the 2026 NEC, energy management systems and power control systems (PCS) are covered in:",
  ["Article 130", "Article 750", "Article 220", "Article 625"],
  "The 2026 NEC moved energy management into new Article 130 (it was Article 750). 130.2: energy management equipment must be listed, and a power control system must be listed as a PCS.", "130.1; 130.2", "v")
k("MK05", 1, "Under the 2026 NEC, branch-circuit, feeder and service load calculations are found in:",
  ["Article 120", "Article 220", "Article 210", "Annex D only"],
  "The 2026 NEC moved the load calculation rules from Article 220 to Article 120. For example, the commercial unit-load table (Table 220.42(A) in 2023) is now Table 120.42(A), and the dwelling demand table is Table 120.45.", "Article 120", "v")

# 2 Services, service equipment, SDS, transformers
k("MK06", 2, "How many service disconnecting means are permitted for one service, and how must they be installed (2026 NEC)?",
  ["Two to six, each in a separate enclosure, section or compartment", "Up to six, all allowed in one enclosure", "Only one main disconnect", "Up to eight, grouped in one panelboard"],
  "230.71 allows two to six disconnects, but each must be in its own enclosure, switchboard section or compartment. Six breakers in one panel is allowed only for existing equipment (exception).", "230.71", "v")
k("MK07", 2, "The service disconnecting means for a typical commercial building (not a one-family dwelling, and not one of the very small 1- or 2-circuit installations) must be rated at least:",
  ["60 A", "100 A", "30 A", "200 A"],
  "230.79(D): for installations other than those in (A)–(C), the service disconnect must be at least 60 A. A one-family dwelling needs 100 A (230.79(C)).", "230.79(D)", "v")
k("MK08", 2, "Ground-fault protection of equipment (GFPE) is required on a solidly grounded wye service of more than 150 V to ground but not more than 1000 V phase-to-phase when each service disconnect is rated:",
  ["1000 A or more", "800 A or more", "400 A or more", "1200 A or more"],
  "230.95: a 480Y/277 V service with a disconnect rated 1000 A or more needs GFPE. 208Y/120 V services are not covered because they are not over 150 V to ground.", "230.95", "v")
k("MK09", 2, "What is the maximum setting allowed for service ground-fault protection (GFPE)?",
  ["1200 A, with no more than 1 second delay for ground faults of 3000 A or more", "1000 A, with no delay", "800 A, with 2 seconds delay", "3000 A, with 1 second delay"],
  "230.95(C): the maximum setting is 1200 A, and the maximum time delay is 1 second for ground-fault currents of 3000 A or more.", "230.95(C)", "v")
k("MK10", 2, "When must a service GFPE system be performance tested?",
  ["When first installed on site, with a written record made available to the AHJ", "Only if the AHJ asks", "Every 5 years", "Only at the factory"],
  "230.95(E) requires the GFPE system to be performance tested when first installed on site (for example by primary current injection), with a written record available to the authority having jurisdiction.", "230.95(E)", "v")
k("MK11", 2, "Which of these may be connected on the supply side of the service disconnecting means?",
  ["A Type 1 surge-protective device", "A lighting panelboard", "A receptacle for the meter reader", "A water heater circuit"],
  "230.82 lists the equipment allowed ahead of the service disconnect, including meters, cable limiters, Type 1 SPDs, fire pump conductors and standby power conductors. Ordinary loads are not on the list.", "230.82", "v")
k("MK12", 2, "Under the 2026 NEC, overcurrent protection for transformers of 1000 V and less is found in:",
  ["Table 450.5(B)", "Table 450.3(B)", "Table 450.4(B)", "Table 240.4(B)"],
  "Article 450 was renumbered in 2026. Transformer overcurrent protection moved from 450.3 to 450.5, so the old Table 450.3(B) is now Table 450.5(B). Autotransformers are now 450.6.", "450.5; Table 450.5(B)", "v")
k("MK13", 2, "A dry-type transformer of 112.5 kVA or less installed indoors must be separated from combustible material by at least:",
  ["12 in. (unless a fire-resistant, heat-insulating barrier is used)", "6 in.", "18 in.", "30 in."],
  "450.21(A): dry-type transformers indoors rated 112.5 kVA or less need 12 in. from combustible material, unless separated by a fire-resistant, heat-insulating barrier.", "450.21(A)", "v")
k("MK14", 2, "An indoor dry-type transformer rated over 112.5 kVA generally must be installed:",
  ["In a transformer room of fire-resistant construction", "Anywhere 12 in. from combustibles", "Only outdoors", "Only in a vault"],
  "450.21(B): dry-type transformers over 112.5 kVA go in a transformer room of fire-resistant construction (with exceptions for certain insulation systems).", "450.21(B)", "v")
k("MK15", 2, "The transformer disconnecting means required by the 2026 NEC must be:",
  ["Within sight of the transformer, or lockable open with its location marked on the transformer", "Inside the transformer enclosure only", "At the service only", "Within 100 ft, any location"],
  "450.16 (was 450.14 before 2026): the disconnect must be within sight of the transformer, or a remote disconnect that is lockable open (110.25) with its location field-marked on the transformer.", "450.16", "v")
k("MK16", 2, "On which transformers must the nameplate show the percent impedance?",
  ["25 kVA and larger", "All transformers", "Over 112.5 kVA only", "Over 1000 V only"],
  "450.13 (2026 numbering) requires the nameplate of transformers rated 25 kVA and larger to show percent impedance, which is needed for fault-current calculations.", "450.13", "v")
k("MK17", 2, "The main bonding jumper for a service with conductors larger than 1100 kcmil copper per phase (Table 250.102(C)(1)) must be at least:",
  ["12.5% of the area of the largest ungrounded conductor (or equivalent area for parallel sets)", "2/0 AWG copper", "3/0 AWG copper", "25% of the area of the largest ungrounded conductor"],
  "Table 250.102(C)(1), Note 1: over 1100 kcmil copper, the bonding jumper must be at least 12.5% of the area of the largest ungrounded conductor.", "Table 250.102(C)(1)", "v")

# 3 Feeders
k("MK18", 3, "A 10-ft feeder tap is made in the field and the tap conductors leave the enclosure where the tap is made. The tap ampacity must be at least:",
  ["1/10 of the rating of the feeder overcurrent device", "1/3 of the rating of the feeder overcurrent device", "The same as the feeder", "1/2 of the rating of the feeder overcurrent device"],
  "240.21(B)(1): the tap must carry the calculated load and match the device it supplies; for field installations leaving the enclosure, it must also be at least 1/10 of the feeder OCPD rating.", "240.21(B)(1)", "v")
k("MK19", 3, "A 25-ft feeder tap must have an ampacity of at least:",
  ["1/3 of the rating of the feeder overcurrent device", "1/10 of the rating of the feeder overcurrent device", "1/2 of the rating of the feeder overcurrent device", "125% of the load"],
  "240.21(B)(2): the 25-ft tap needs at least 1/3 of the feeder OCPD rating and must end in a single breaker or set of fuses that limits the load to the tap ampacity.", "240.21(B)(2)", "v")
k("MK20", 3, "Can the \"next size up\" rule of 240.4(B) be used to protect feeder tap conductors?",
  ["No", "Yes, always", "Yes, up to 800 A", "Only for 10-ft taps"],
  "240.21(B) states that the next-higher-size provision of 240.4(B) is not permitted for tap conductors.", "240.21(B)", "v")
k("MK21", 3, "For a transformer feeder tap (primary plus secondary), the total length of primary and secondary conductors may not exceed:",
  ["25 ft", "10 ft", "50 ft", "100 ft"],
  "240.21(B)(3): primary conductors at least 1/3 of the feeder OCPD, secondary conductors at least (primary-to-secondary voltage ratio) × 1/3 of the OCPD, and total length not over 25 ft.", "240.21(B)(3)", "v")

# 4 Branch circuits and conductors
k("MK22", 4, "In a commercial kitchen, GFCI protection is required for 3-phase receptacles supplied by branch circuits of 150 V or less to ground rated:",
  ["100 A or less", "50 A or less", "60 A or less", "30 A or less"],
  "210.8(B): other than dwellings, GFCI applies to single-phase receptacles 50 A or less and 3-phase receptacles 100 A or less, on circuits 150 V or less to ground, in the listed locations (kitchens included).", "210.8(B)", "v")
k("MK23", 4, "In a dwelling, which appliance outlet needs GFCI protection under 210.8(D) when its branch circuit is 150 V or less to ground and 60 A or less?",
  ["An electric range", "A refrigerator", "A ceiling fan", "A gas furnace"],
  "210.8(D) lists specific appliances, including dishwashers, electric ranges, wall ovens, counter-mounted cooking units, clothes dryers, microwave ovens and sump pumps.", "210.8(D)", "v")
k("MK24", 4, "GFCI devices used for personnel protection under 210.8 must be:",
  ["Class A, installed in a readily accessible location", "Class C, any location", "Equipment ground-fault type (GFPE)", "Class A, any location"],
  "210.8 requires listed Class A GFCI protection, installed in a readily accessible location (rooftop receptacles have an exception).", "210.8", "v")
k("MK25", 4, "Which equipment is NOT permitted to be installed as reconditioned equipment under 240.3?",
  ["Molded-case circuit breakers", "Low-voltage power circuit breakers", "Electromechanical protective relays", "Current transformers"],
  "240.3 lists reconditioned equipment that may not be installed: GFPE equipment, GFCIs, low-voltage fuseholders and nonrenewable fuses, molded-case circuit breakers, and electronic trip units for LV power breakers.", "240.3", "v")
k("MK26", 4, "The \"next size up\" rule of 240.4(B) may be used only when the next higher standard overcurrent device rating does not exceed:",
  ["800 A", "1000 A", "600 A", "1200 A"],
  "240.4(B): next size up is allowed only if the device does not exceed 800 A, the circuit does not supply multiple receptacles for cord-and-plug loads, and the conductor ampacity does not match a standard size.", "240.4(B)", "v")
k("MK27", 4, "If the overcurrent device is rated over 800 A, the conductor ampacity must be:",
  ["Equal to or greater than the device rating", "At least 80% of the device rating", "At least 1/3 of the device rating", "Any size, if the load is less than 800 A"],
  "240.4(C): above 800 A, no next-size-up — the conductor ampacity must be equal to or greater than the overcurrent device rating.", "240.4(C)", "v")
k("MK28", 4, "New section 240.16 in the 2026 NEC sets a minimum interrupting rating for the overcurrent devices it covers. That minimum is:",
  ["5,000 A", "10,000 A", "22,000 A", "1,000 A"],
  "New 240.16 sets a minimum interrupting rating of 5,000 A. The device must still be rated for the fault current available where it is installed.", "240.16", "v")
k("MK29", 4, "Motor control circuit conductors of 16 AWG copper are protected by a separate overcurrent device (Table 430.72(B)(2), Column A). What is the maximum overcurrent protection?",
  ["10 A", "7 A", "40 A", "20 A"],
  "Table 430.72(B)(2), Column A (separate protection), copper: 18 AWG = 7 A, 16 AWG = 10 A. Inside the enclosure (Column B) 16 AWG may be protected up to 40 A.", "430.72(B); Table 430.72(B)(2)", "v")
k("MK30", 4, "In an office building, which non-dwelling location requires GFCI protection for 125 V, 20 A receptacles?",
  ["Rooftops", "Private offices", "Hallways", "Conference rooms"],
  "210.8(B) covers bathrooms, kitchens, rooftops, outdoors, within 6 ft of sinks, indoor damp/wet locations, locker rooms with showers, garages and service bays, unfinished basements, laundry areas and more.", "210.8(B)", "v")

# 5 Wiring methods and materials
k("MK31", 5, "The total cross-sectional area of conductors in a metal wireway may not exceed what percent of the wireway's interior area?",
  ["20%", "40%", "60%", "75%"],
  "376.22(A): 20% fill. Splices and taps may fill up to 75% at the point where they are made (376.56(A)).", "376.22(A)", "v")
k("MK32", 5, "Ampacity adjustment factors for more than three current-carrying conductors apply in a metal wireway only when there are more than how many current-carrying conductors at any cross section?",
  ["30", "3", "9", "20"],
  "376.22(B): the 310.15(C)(1) adjustment factors apply only when more than 30 current-carrying conductors are at any cross section of the wireway.", "376.22(B)", "v")
k("MK33", 5, "Splices and taps in a metal wireway may not fill the wireway to more than what percent of its area at that point?",
  ["75%", "20%", "40%", "50%"],
  "376.56(A): conductors plus splices and taps may not fill more than 75% of the area at that point.", "376.56(A)", "v")
k("MK34", 5, "Horizontal runs of metal wireway must be supported at each end and at intervals not exceeding:",
  ["5 ft (10 ft maximum if listed for longer spans)", "3 ft", "10 ft in all cases", "15 ft"],
  "376.30(A): each end and every 5 ft; individual lengths longer than 5 ft are supported at each end or joint; where listed, supports may be up to 10 ft.", "376.30(A)", "v")
k("MK35", 5, "Vertical runs of metal wireway must be supported at intervals not exceeding:",
  ["15 ft, with no more than one joint between supports", "5 ft", "10 ft, with no joints", "20 ft"],
  "376.30(B): vertical wireway is supported every 15 ft with not more than one joint between supports.", "376.30(B)", "v")
k("MK36", 5, "Horizontal runs of nonmetallic wireway must be supported at intervals not exceeding:",
  ["3 ft", "5 ft", "4 ft", "10 ft"],
  "378.30(A): nonmetallic wireway is supported every 3 ft horizontally (unless listed otherwise) and every 4 ft vertically (378.30(B)).", "378.30", "v")
k("MK37", 5, "Under the 2026 NEC, the wire-bending space table for conductors at terminals of cabinets and wireways is:",
  ["Table 312.9(A)", "Table 312.6(A)", "Table 314.16(B)", "Table 300.7"],
  "In 2026 the wire-bending space rules moved to 312.9. Wireway deflection (376.23(A)) now refers to Table 312.9(A) (it was Table 312.6(A) before 2026).", "376.23(A); Table 312.9(A)", "v")

# 6 Equipment and devices
k("MK38", 6, "The branch-circuit short-circuit and ground-fault protective device for a single hermetic motor-compressor may not exceed what percent of its rated-load current (or branch-circuit selection current, whichever is greater)?",
  ["175%", "125%", "225%", "250%"],
  "440.22(A): not more than 175%. Exception No. 2 lets it go up to 225% only if 175% will not carry the starting current.", "440.22(A)", "v")
k("MK39", 6, "If a compressor will not start with the device at 175% of RLA, how high may the protective device be increased?",
  ["225% of the rated-load current or branch-circuit selection current", "250%", "300%", "400%"],
  "440.22(A), Exception No. 2: the rating may be increased, but not over 225% of the rated-load current or branch-circuit selection current, whichever is greater.", "440.22(A) Exc. 2", "v")
k("MK40", 6, "The disconnecting means for air-conditioning equipment must be located:",
  ["Within sight from, and readily accessible from, the equipment", "Anywhere in the building", "At the panelboard only", "Within 100 ft in any direction"],
  "440.14: within sight and readily accessible. It may be on or in the unit, but not on panels designed to allow access to the equipment or where it hides the nameplate.", "440.14", "v")
k("MK41", 6, "For load calculations, a show window must be counted at not less than:",
  ["200 VA per linear foot", "180 VA per linear foot", "150 VA per linear foot", "100 VA per linear foot"],
  "120.14(G) and 120.46(A): 200 VA per linear foot of show window.", "120.14(G); 120.46(A)", "v")
k("MK42", 6, "Each required commercial sign outlet branch circuit is counted at a minimum of:",
  ["1,200 VA", "1,800 VA", "600 VA", "180 VA"],
  "120.14(F): sign and outline lighting outlets are counted at 1,200 VA for each required branch circuit (600.5(A)).", "120.14(F); 600.5(A)", "v")
k("MK43", 6, "Track lighting in a non-dwelling occupancy must be included in the load calculation at:",
  ["150 VA for every 2 ft of track or fraction", "180 VA per 5 ft", "200 VA per ft", "100 VA per ft"],
  "120.46(B): 150 VA for every 2 ft of lighting track or fraction thereof.", "120.46(B)", "v")
k("MK44", 6, "A fixed multioutlet assembly in a store (not used simultaneously) is counted at:",
  ["180 VA for each 5 ft or fraction", "180 VA for each 1 ft", "200 VA for each ft", "1,500 VA per assembly"],
  "120.14(H): 180 VA per 5 ft where appliances are unlikely to be used at the same time; 180 VA per 1 ft where they are likely to be used simultaneously.", "120.14(H)", "v")
k("MK45", 6, "A single strap (yoke) with four or more receptacles is counted in a non-dwelling load calculation at:",
  ["90 VA per receptacle", "180 VA for the whole device", "180 VA per receptacle", "360 VA per device"],
  "120.14(I): a single, duplex or triplex receptacle on one yoke counts 180 VA; a device with four or more receptacles counts 90 VA per receptacle.", "120.14(I)", "v")

# 7 Motors and generators
k("MK46", 7, "Several motors may be on one 20 A, 120 V branch circuit without individual branch-circuit protection if each motor is:",
  ["1 hp or less with a full-load current of 6 A or less", "2 hp or less", "1/2 hp or less with no overload", "Any size if the total is under 16 A"],
  "430.53(A): each motor not over 1 hp and full-load current not over 6 A, on a 120 V circuit up to 20 A (or up to 1000 V, 15 A); each still needs overload protection.", "430.53(A)", "v")
k("MK47", 7, "A 10-ft tap to a single motor from a branch circuit supplying several motors must have an ampacity of at least:",
  ["1/10 of the rating of the branch-circuit protective device", "1/3 of the branch-circuit conductor ampacity", "125% of the motor FLC only", "The same as the branch circuit"],
  "430.53(D): 10-ft motor taps need at least 1/10 of the branch-circuit OCPD rating (and the motor's 430.22 ampacity). 25-ft taps need 1/3 of the branch-circuit conductor ampacity.", "430.53(D)", "v")
k("MK48", 7, "Conductors from generator terminals to the first overcurrent device must have an ampacity of at least:",
  ["115% of the generator nameplate current", "100% of nameplate current", "125% of nameplate current", "150% of nameplate current"],
  "445.13(A): 115% of nameplate current; 100% is allowed only if the generator design prevents overloading.", "445.13(A)", "v")
k("MK49", 7, "Generators over 15 kW (other than at one- and two-family dwellings) must have:",
  ["A remote emergency shutdown device outside the equipment room or on the outside of the generator enclosure", "A GFCI on the output", "A transfer switch inside the generator", "An arc-fault breaker"],
  "445.19(B): a remote emergency stop, readily accessible, outside the equipment room or on the exterior of the enclosure.", "445.19(B)", "v")
k("MK50", 7, "Portable generators rated 15 kW or less must have GFCI protection for:",
  ["All 125 V, 15 A and 20 A receptacle outlets", "Only 240 V receptacles", "Only receptacles over 30 A", "No receptacles"],
  "445.20 (2026): portable generators of 15 kW or less need listed GFCI protection on all 125 V, 15 A and 20 A receptacle outlets, whether the neutral is bonded or floating. An unbonded generator may skip it only if its 125 V outlets are interlocked off while a 125/250 V outlet is in use.", "445.20", "v")
k("MK51", 7, "A motor feeder short-circuit and ground-fault device is calculated at 173 A. What is the maximum standard rating?",
  ["150 A (the next LOWER standard size)", "175 A (the next higher size)", "200 A", "125 A"],
  "430.62(A) says the feeder device may NOT be greater than the calculated value. Unlike branch circuits, you round down: 150 A.", "430.62(A)", "v")
k("MK52", 7, "A feeder supplies motors and other loads (a combination load). Its short-circuit and ground-fault device must be rated:",
  ["Not less than the other loads plus the motor value from 430.62", "125% of the total load", "Not more than the smallest motor device", "Equal to the largest motor device only"],
  "430.63: rating not less than that required for the non-motor load plus the rating required by 430.52/440.22/430.62 for the motor load.", "430.63", "v")

# 8 Control devices and disconnecting means
k("MK53", 8, "The disconnecting means for a motor must normally be located:",
  ["In sight from the motor location and the driven machinery", "In the main switchboard room", "Within 100 ft", "At the panelboard"],
  "430.102(B)(1): in sight from the motor and the driven machinery. The controller disconnect may serve if it is in sight of the motor (430.102(B)(2)).", "430.102(B)", "v")
k("MK54", 8, "A motor disconnecting means must open:",
  ["All ungrounded supply conductors simultaneously", "Only one ungrounded conductor", "The grounded conductor only", "Only the control circuit"],
  "430.103: the disconnecting means must open all ungrounded supply conductors.", "430.103", "v")
k("MK55", 8, "For a portable motor rated 1/3 hp or less, the controller may be:",
  ["An attachment plug and receptacle", "Only a motor-circuit switch", "Only a magnetic starter", "A pilot light"],
  "430.81(B): an attachment plug and receptacle (or cord connector) may serve as the controller for portable motors of 1/3 hp or less.", "430.81(B)", "v")

# 9 Special occupancies, equipment, conditions
k("MK56", 9, "The overcurrent device for an individual fire pump source must be sized to:",
  ["Carry indefinitely the locked-rotor current of the largest fire pump motor plus all other pump and accessory loads", "Trip at 125% of the fire pump FLC", "Trip at 250% of FLC like any motor", "Protect the motor from overload"],
  "695.5(B)(2) (was 695.4(B)(2) before 2026): the OCPD must carry indefinitely the sum of the locked-rotor current of the largest fire pump motor plus the full-load current of other pump motors and accessory equipment. (Design intent: the fire pump keeps running rather than trip on overload.)", "695.5(B)(2)", "v")
k("MK57", 9, "During motor starting, the voltage at the fire pump controller line terminals may not drop more than:",
  ["15% below normal", "5% below normal", "10% below normal", "20% below normal"],
  "695.8(A) (was 695.7 before 2026): no more than 15% below normal controller rated voltage under motor-starting conditions.", "695.8(A)", "v")
k("MK58", 9, "With the fire pump running at 115% of its full-load current, the voltage at the motor terminals may not drop more than:",
  ["5% below the motor's rated voltage", "15%", "3%", "10%"],
  "695.8(D): not more than 5% below the motor's voltage rating when operating at 115% of full-load current.", "695.8(D)", "v")
k("MK59", 9, "Ground-fault protection of equipment in a fire pump power circuit is:",
  ["Not permitted", "Required", "Required only over 1000 A", "Optional"],
  "695.7(G) (2026 numbering): ground-fault protection of equipment shall not be installed in any fire pump power circuit.", "695.7(G)", "v")
k("MK60", 9, "Fire pump supply conductors routed inside a building must be protected from fire for at least:",
  ["2 hours", "1 hour", "30 minutes", "4 hours"],
  "695.7(A)(2)(d): for example, encased in at least 2 in. of concrete, or a listed 2-hour electrical circuit protective system.", "695.7(A)(2)(d)", "v")
k("MK61", 9, "Under the 2026 NEC, the demand factors for marina shore-power receptacles are in:",
  ["Table 120.120", "Table 555.6", "Table 551.73(A)", "Table 120.45"],
  "In 2026 the marina demand table moved into Article 120 Part VII as Table 120.120 (it was Table 555.6). When it is used, the 120.61(B) neutral reduction is not permitted.", "120.120; Table 120.120", "v")
k("MK62", 9, "For an RV park service calculation, a site with a 50 A, 120/240 V supply is counted at a minimum of:",
  ["12,000 VA", "9,600 VA", "3,600 VA", "16,000 VA"],
  "120.130(A) (was 551.73 before 2026): 12,000 VA per 50 A site; 3,600 VA per site with 20 A and 30 A; 2,400 VA with only 20 A; 600 VA for tent sites.", "120.130(A)", "v")
k("MK63", 9, "Each lot in a mobile home park is counted at not less than:",
  ["16,000 VA (or the calculated load of the largest home the lot will accept, if larger)", "12,000 VA", "10,000 VA", "8,000 VA"],
  "120.141 (was 550.31): the larger of 16,000 VA per lot or the 120.140 calculation for the largest typical home; Table 120.141 demand factors then apply.", "120.141", "v")
k("MK64", 9, "Under the 2026 NEC, health care facility receptacle loads on general-purpose branch circuits may use a demand factor of:",
  ["100% of the first 10,000 VA and 20% of the remainder", "100% of the first 10,000 VA and 50% of the remainder", "70% of all receptacles", "None allowed"],
  "New Table 120.110: first 10,000 VA at 100%, remainder at 20%. Non-health-care buildings use Table 120.47 (remainder at 50%).", "120.110; Table 120.110", "v")
k("MK65", 9, "An energy management system may NOT override the controls needed to keep alternate power available for:",
  ["Fire pumps and emergency systems", "Water heaters", "Space heating", "EV chargers"],
  "130.20: an energy management system shall not override controls for fire pumps, health care facilities, emergency systems, legally required standby and critical operations power systems.", "130.20", "v")

# 10 Renewable energy (EV)
k("MK66", 10, "An outlet for EV supply equipment rated more than 16 A or more than 120 V must be supplied by:",
  ["An individual branch circuit", "A general-purpose receptacle circuit", "The laundry circuit", "Any 20 A circuit"],
  "625.40: each such outlet needs an individual branch circuit (except where a listed power control system manages several EVSEs, 625.42).", "625.40", "v")
k("MK67", 10, "For branch-circuit and feeder sizing, EV supply equipment is treated as:",
  ["A continuous load", "A noncontinuous load", "A motor load", "An intermittent load"],
  "625.41: EVSE and WPTE, including bidirectional equipment, are continuous loads, so conductors and OCPDs are sized at 125%.", "625.41", "v")
k("MK68", 10, "At a commercial EV charging site (not a one- or two-family dwelling), the 2026 NEC requires an EVSE emergency disconnect located:",
  ["At least 20 ft and not more than 100 ft from the equipment, in sight from it", "Within 6 ft of each charger", "At the service only", "Inside the electrical room"],
  "New 625.43(D)(1): readily accessible, 20 ft to 100 ft from the equipment and in sight, disconnects all EVSE in sight, manual reset, marked \"EVSE EMERGENCY DISCONNECT\".", "625.43(D)(1)", "v")
k("MK69", 10, "A power control system (PCS) limits the total current of several EV chargers. The feeder load is then based on:",
  ["The maximum current the PCS is set to allow", "The sum of all charger nameplates", "One charger only", "7,200 VA per charger"],
  "625.42(A): the maximum EVSE load on a service, feeder or branch circuit is the maximum load permitted by the PCS (Article 130 Part II).", "625.42(A)", "v")
k("MK70", 10, "A cord-and-plug-connected EVSE must have an attachment plug rated at least:",
  ["125% of the equipment's maximum rating", "100% of the rating", "150% of the rating", "80% of the circuit rating"],
  "625.44: plug rated not less than 125% of the maximum equipment rating. A 50 A receptacle may not be installed on a 40 A circuit for EVSE.", "625.44", "v")

# ───────────── CALCULATIONS ─────────────
# 1 Theory
V3 = 480; I3 = 60; PF = 0.85
kw = 1.732*V3*I3*PF/1000
c("MC01", 1, f"A 3-phase, {V3} V load draws {I3} A at {PF} power factor. What is the true power?",
  [f"{r1(kw)} kW", f"{r1(1.732*V3*I3/1000)} kW", f"{r1(V3*I3*PF/1000)} kW", f"{r1(1.732*V3*I3/PF/1000)} kW"],
  f"P = 1.732 × E × I × PF = 1.732 × {V3} × {I3} × {PF} = {n0(kw*1000)} W = {r1(kw)} kW. Without PF you get apparent power (kVA).", "Power formula")
kva = 45; ratio = 480/120
ip = kva*1000/480
c("MC02", 1, f"A {kva} kVA single-phase transformer is 480 V primary, 120/240 V secondary. What is the full-load current on the 240 V secondary?",
  [f"{r1(kva*1000/240)} A", f"{r1(ip)} A", f"{r1(kva*1000/120)} A", f"{r1(kva*1000/(1.732*240))} A"],
  f"Single-phase: I = VA ÷ E = {kva*1000:,} ÷ 240 = {r1(kva*1000/240)} A (primary is {r1(ip)} A).", "Power formula")

# 2 Services, SDS, transformers — commercial load calculations
A_off = 12000
c("MC03", 2, f"What is the general lighting load for a {A_off:,} sq ft office building, using Table 120.42(A)?",
  [f"{n0(A_off*1.3)} VA", f"{n0(A_off*3.5)} VA", f"{n0(A_off*1.3*1.25)} VA", f"{n0(A_off*2)} VA"],
  f"Table 120.42(A): office = 1.3 VA per sq ft. {A_off:,} × 1.3 = {n0(A_off*1.3)} VA. The Table 120.42(A) unit loads are used as listed; the 125% multiplier in 120.42(B)(4) belongs to the energy-code method only. (Older code editions used 3.5 VA per sq ft.)", "120.42; Table 120.42(A)", "v")
nrec = 160; rl = nrec*180
rd = 10000 + 0.5*(rl-10000)
c("MC04", 2, f"The {A_off:,} sq ft office building has {nrec} general-purpose receptacles (180 VA each). What receptacle load is used for the service (120.43)?",
  [f"{n0(max(rd, A_off))} VA", f"{n0(rl)} VA", f"{n0(A_off)} VA", f"{n0(rl*0.5)} VA"],
  f"{nrec} × 180 = {n0(rl)} VA. Table 120.47: first 10,000 VA at 100% + {n0(rl-10000)} × 50% = {n0(rd)} VA. 120.43: use the larger of that or 1 VA per sq ft ({n0(A_off)} VA) → {n0(max(rd, A_off))} VA.", "120.43; 120.14(I); Table 120.47", "v")
A_st = 8000; sw = 40
c("MC05", 2, f"A {A_st:,} sq ft retail store has {sw} linear ft of show window. What is the combined general lighting and show-window load?",
  [f"{n0(A_st*1.9 + sw*200)} VA", f"{n0(A_st*1.9)} VA", f"{n0(A_st*3 + sw*200)} VA", f"{n0(A_st*1.9 + sw*180)} VA"],
  f"Table 120.42(A): retail = 1.9 VA/sq ft → {A_st:,} × 1.9 = {n0(A_st*1.9)} VA. Show window 120.46(A): {sw} × 200 = {n0(sw*200)} VA. Total {n0(A_st*1.9 + sw*200)} VA.", "Table 120.42(A); 120.46(A)", "v")
hl = 150000
hd = 20000*0.60 + 80000*0.50 + (hl-100000)*0.35
c("MC06", 2, f"A motel (no cooking in guest rooms) has a connected general lighting load of {n0(hl)} VA. What is the demand load using Table 120.45?",
  [f"{n0(hd)} VA", f"{n0(hl*0.5)} VA", f"{n0(3000+0.35*(hl-3000))} VA", f"{n0(hl)} VA"],
  f"Table 120.45, hotels and motels: first 20,000 × 60% = 12,000; next 80,000 × 50% = 40,000; remainder {n0(hl-100000)} × 35% = {n0((hl-100000)*0.35)}. Total {n0(hd)} VA.", "Table 120.45", "v")
A_w = 30000; wl = A_w*1.2
wd = 12500 + 0.5*(wl-12500)
c("MC07", 2, f"A {A_w:,} sq ft storage warehouse. What is the general lighting demand load?",
  [f"{n0(wd)} VA", f"{n0(wl)} VA", f"{n0(A_w*0.25)} VA", f"{n0(12500+0.25*(wl-12500))} VA"],
  f"Table 120.42(A): warehouse 1.2 VA/sq ft → {n0(wl)} VA. Table 120.45: first 12,500 at 100% + remainder {n0(wl-12500)} at 50% = {n0(wd)} VA.", "Table 120.42(A); Table 120.45", "v")
nu = 20; per = 1000*2 + 3000 + 1500 + 12000 + 4500 + 5000 + 10000
mtot = per*nu; mdf = 0.38
c("MC08", 2, f"Optional method (120.84): {nu} apartments, each 1,000 sq ft with 2 small-appliance circuits, a laundry circuit, 12 kW range, 4.5 kW water heater, 5 kW dryer, 10 kW electric heat and a 5 kVA A/C. What is the calculated load (house loads not included)?",
  [f"{n0(mtot*mdf)} VA", f"{n0((mtot-nu*5000)*mdf)} VA", f"{n0(mtot*0.35)} VA", f"{n0((mtot+nu*5000)*mdf)} VA"],
  f"Per unit: lighting 1,000 × 2 = 2,000 + SA 3,000 + laundry 1,500 + range 12,000 + water heater 4,500 + dryer 5,000 + larger of heat or A/C (10,000) = {n0(per)} VA. × {nu} = {n0(mtot)} VA. Table 120.84(C): 18–20 units = 38% → {n0(mtot*mdf)} VA.", "120.84; Table 120.84(C)", "v")
rk = 300
rc = (rk-200)*0.10 + 160
c("MC09", 2, f"Optional method: a new all-electric restaurant has a total connected load of {rk} kVA. What is the calculated load using Table 120.88?",
  [f"{r1(rc)} kVA", f"{r1(rk*0.8)} kVA", f"{r1((rk-200)*0.5+200)} kVA", f"{r1(rk)} kVA"],
  f"Table 120.88, all-electric, 201–325 kVA: 10% of the amount over 200 + 160.0 = 10% × {rk-200} + 160 = {r1(rc)} kVA. (A not-all-electric restaurant would be 50% × 100 + 200 = 250 kVA.)", "120.88; Table 120.88", "v")
A_sch = 50000; con = 900000
den = con/A_sch
sc = 3*A_sch + (min(den,20)-3)*A_sch*0.75 + max(den-20,0)*A_sch*0.25
c("MC10", 2, f"Optional method (120.86): a school of {A_sch:,} sq ft has a connected load of {n0(con)} VA. What is the calculated load?",
  [f"{n0(sc)} VA", f"{n0(con*0.75)} VA", f"{n0(3*A_sch + (den-3)*A_sch*0.25)} VA", f"{n0(con)} VA"],
  f"{n0(con)} ÷ {A_sch:,} = {den:g} VA/sq ft. Table 120.86: first 3 VA/sq ft at 100% = {n0(3*A_sch)}; the part over 3 up to 20 VA/sq ft at 75% = {den-3:g} × {A_sch:,} × 0.75 = {n0((den-3)*A_sch*0.75)}. Total {n0(sc)} VA.", "120.86; Table 120.86", "v")
par = 3; kc = 500; area = par*kc; bj = area*0.125
c("MC11", 2, f"A service has {par} parallel sets of {kc} kcmil copper per phase. What is the minimum copper main bonding jumper? (Ch. 9 Table 8: 3/0 = 167.8 kcmil, 4/0 = 211.6 kcmil)",
  ["4/0 AWG", "3/0 AWG", "2/0 AWG", "250 kcmil"],
  f"Equivalent area = {par} × {kc} = {n0(area)} kcmil, over 1,100 kcmil. Table 250.102(C)(1) Note 1: 12.5% × {n0(area)} = {r1(bj)} kcmil. 3/0 (167.8) is too small; 4/0 (211.6) is the minimum.", "Table 250.102(C)(1)", "v")
c("MC12", 2, "A service with 400 kcmil copper ungrounded conductors. What is the minimum copper main bonding jumper per Table 250.102(C)(1)?",
  ["1/0 AWG", "2 AWG", "2/0 AWG", "4 AWG"],
  "Table 250.102(C)(1): copper over 350 through 600 kcmil → 1/0 AWG copper. (Over 3/0 through 350 kcmil would be 2 AWG.)", "Table 250.102(C)(1)", "v")
tk = 75; tp = tk*1000/(1.732*480)
c("MC13", 2, f"A {tk} kVA, 3-phase, 480 V primary transformer is protected on the primary only. What is the maximum standard primary overcurrent device (Table 450.5(B), including Note 1)?",
  [f"{up(tp*1.25)} A", f"{down(tp*1.25)} A", f"{down(tp*2.5)} A", f"{up(tp)} A"],
  f"Primary FLC = {tk*1000:,} ÷ (1.732 × 480) = {r1(tp)} A. Table 450.5(B) (was 450.3(B)): primary-only, 9 A or more = 125% → {r1(tp*1.25)} A. Note 1 allows the next higher standard size: {up(tp*1.25)} A.", "450.5; Table 450.5(B)", "v")
ts = tk*1000/(1.732*208)
c("MC14", 2, f"The same {tk} kVA, 480–208Y/120 V transformer has secondary protection. What is the maximum standard primary overcurrent device rating?",
  [f"{down(tp*2.5)} A", f"{up(tp*2.5)} A", f"{up(tp*1.25)} A", f"{up(ts*1.25)} A"],
  f"Table 450.5(B), primary and secondary protection: primary not more than 250% = {r1(tp)} × 2.5 = {r1(tp*2.5)} A. Note 1 (next higher size) applies only at 125%, so use the next lower standard size: {down(tp*2.5)} A.", "Table 450.5(B)", "v")

# 3 Feeders
fo = 400
c("MC15", 3, f"A 10-ft field-installed tap leaves the enclosure of a {fo} A feeder device and supplies a 30 A load through a 30 A breaker. What minimum tap ampacity does 240.21(B)(1) require?",
  [f"{fo//10} A", "30 A", f"{r1(fo/3)} A", f"{fo} A"],
  f"The tap must carry the 30 A load AND be at least 1/10 of the feeder OCPD for field taps leaving the enclosure: {fo} ÷ 10 = {fo//10} A. The larger value governs: {fo//10} A.", "240.21(B)(1)", "v")
c("MC16", 3, f"A 25-ft tap is made from a feeder protected at {fo} A. What is the smallest 75°C copper conductor permitted?",
  ["1/0 AWG", "1 AWG", "2 AWG", "2/0 AWG"],
  f"240.21(B)(2): at least 1/3 × {fo} = {r1(fo/3)} A. Table 310.16 (75°C copper): 1 AWG = 130 A (too small); 1/0 AWG = 150 A.", "240.21(B)(2); Table 310.16", "v")
fp = 150; vr = 480/208
c("MC17", 3, f"A transformer tap (240.21(B)(3)) from a {fp} A feeder: 480 V primary, 208 V secondary. What minimum ampacities are required for the primary and secondary conductors?",
  [f"{r1(fp/3)} A primary; {r1(vr*fp/3)} A secondary", f"{r1(fp/3)} A primary; {r1(fp/3)} A secondary", f"{r1(fp/10)} A primary; {r1(vr*fp/10)} A secondary", f"{fp} A primary; {r1(vr*fp)} A secondary"],
  f"Primary ≥ 1/3 × {fp} = {r1(fp/3)} A. Secondary ≥ (480 ÷ 208) × 1/3 × {fp} = {vr:.3f} × {r1(fp/3)} = {r1(vr*fp/3)} A. Total length not over 25 ft.", "240.21(B)(3)", "v")

# 4 Branch circuits and conductors
hcr = 40000; hcd = 10000 + 0.20*(hcr-10000)
c("MC18", 4, f"A medical office (health care facility) has {n0(hcr)} VA of general-purpose receptacle load at 120 V. What is the demand load under Table 120.110?",
  [f"{n0(hcd)} VA", f"{n0(10000+0.5*(hcr-10000))} VA", f"{n0(hcr)} VA", f"{n0(hcr*0.2)} VA"],
  f"Table 120.110 (new in 2026): first 10,000 VA at 100% + {n0(hcr-10000)} × 20% = {n0(hcd)} VA.", "120.110; Table 120.110", "v")
kit = [14, 12, 10, 8, 6, 5]
kd = max(sum(kit)*0.65, kit[0]+kit[1])
c("MC19", 4, f"A commercial kitchen has six pieces of electric cooking equipment: {', '.join(str(x) for x in kit)} kW. What is the demand load (Table 120.56)?",
  [f"{r2(kd)} kW", f"{r2(sum(kit))} kW", f"{r2(sum(kit)*0.70)} kW", f"{r2(kit[0]+kit[1])} kW"],
  f"Total {sum(kit)} kW. Table 120.56: 6 or more units = 65% → {r2(sum(kit)*0.65)} kW. Check: not less than the two largest ({kit[0]} + {kit[1]} = {kit[0]+kit[1]} kW). Use {r2(kd)} kW.", "120.56; Table 120.56", "v")
nq = 30
c("MC20", 4, f"An office has {nq} four-receptacle (quad) devices, each on a single strap. What load is used in the calculation?",
  [f"{n0(nq*4*90)} VA", f"{n0(nq*180)} VA", f"{n0(nq*4*180)} VA", f"{n0(nq*3*180)} VA"],
  f"120.14(I): four or more receptacles on one strap = 90 VA per receptacle. {nq} × 4 × 90 = {n0(nq*4*90)} VA.", "120.14(I)", "v")
cc = 3; ec = 48
c("MC21", 4, f"A feeder supplies {cc} EV chargers, each {ec} A, with no load management. What is the minimum standard feeder overcurrent device rating?",
  [f"{up(cc*ec*1.25)} A", f"{down(cc*ec*1.25)} A", f"{up(cc*ec)} A", f"{up(ec*1.25)} A"],
  f"625.41: EVSE are continuous loads. {cc} × {ec} = {cc*ec} A × 125% = {r1(cc*ec*1.25)} A → next standard size {up(cc*ec*1.25)} A (Table 240.6(A)).", "625.41; 215.5; Table 240.6(A)", "v")

# 5 Wiring methods
c("MC22", 5, "A 6 in. × 6 in. metal wireway: what is the maximum total cross-sectional area of conductors allowed?",
  ["7.2 sq in.", "14.4 sq in.", "27 sq in.", "36 sq in."],
  "376.22(A): 20% of the interior area. 6 × 6 = 36 sq in. × 0.20 = 7.2 sq in.", "376.22(A)", "v")
c("MC23", 5, "In the same 6 in. × 6 in. wireway, what is the maximum fill at a point where splices and taps are made?",
  ["27 sq in.", "7.2 sq in.", "18 sq in.", "14.4 sq in."],
  "376.56(A): conductors, splices and taps may not exceed 75% of the area at that point: 36 × 0.75 = 27 sq in.", "376.56(A)", "v")

# 6 Equipment
rla = 24
c("MC24", 6, f"A hermetic compressor has a rated-load current of {rla} A. Applying 440.22(A) with no exceptions, what is the maximum standard inverse-time breaker?",
  [f"{down(rla*1.75)} A", f"{up(rla*1.75)} A", f"{down(rla*2.25)} A", f"{up(rla*1.25)} A"],
  f"175% × {rla} = {r1(rla*1.75)} A. The rule says \"not exceeding,\" so without using Exception No. 1 you go down to {down(rla*1.75)} A. (With Exception No. 1 the next size up, {up(rla*1.75)} A, would be allowed — but the PSI exam says not to use exceptions unless the question tells you to.)", "440.22(A)", "v")
sh3 = 15000; shi = sh3/(1.732*480)
c("MC25", 6, f"A {sh3//1000} kW, 480 V, 3-phase fixed electric space heater. What is the minimum standard branch-circuit overcurrent device?",
  [f"{up(shi*1.25)} A", f"{up(shi)} A", f"{up(sh3/480*1.25)} A", f"{up(sh3/480)} A"],
  f"I = {sh3:,} ÷ (1.732 × 480) = {r1(shi)} A. 424.5: 125% → {r1(shi*1.25)} A → next standard size {up(shi*1.25)} A.", "424.5; Table 240.6(A)", "v")

# 7 Motors and generators (460 V, 3-phase, Table 430.250)
m40, m25, m10 = 52, 34, 14
fc = 1.25*m40 + m25 + m10
c("MC26", 7, f"A feeder supplies three 460 V, 3-phase motors: 40 hp, 25 hp and 10 hp (Design B). What is the minimum feeder conductor ampacity?",
  [f"{r1(fc)} A", f"{r1(m40+m25+m10)} A", f"{r1(1.25*(m40+m25+m10))} A", f"{r1(m40*2.5+m25+m10)} A"],
  f"Table 430.250: 40 hp = {m40} A, 25 hp = {m25} A, 10 hp = {m10} A. 430.24: 125% × {m40} + {m25} + {m10} = {r1(fc)} A.", "430.24; Table 430.250", "v")
b40 = down(m40*2.5)
ff = b40 + m25 + m10
c("MC27", 7, f"For the same three motors, the 40 hp motor's branch breaker is {b40} A (inverse time). What is the maximum standard feeder breaker (430.62(A))?",
  [f"{down(ff)} A", f"{up(ff)} A", f"{up(fc)} A", f"{down(fc*2.5)} A"],
  f"430.62(A): largest branch device {b40} A + FLC of the others ({m25} + {m10}) = {ff} A. The feeder device may NOT be greater than this, so round down: {down(ff)} A.", "430.62(A); Table 430.250", "v")
bca = 115
c("MC28", 7, f"A branch circuit with {bca} A conductors feeds several motors. A 25-ft tap goes to one motor. What minimum tap ampacity does 430.53(D) require?",
  [f"{r1(bca/3)} A", f"{r1(bca/10)} A", f"{bca} A", f"{r1(bca*1.25)} A"],
  f"430.53(D): a 25-ft tap needs at least 1/3 of the branch-circuit conductor ampacity: {bca} ÷ 3 = {r1(bca/3)} A (and not less than the motor's 430.22 requirement).", "430.53(D)", "v")
gk = 100; gi = gk*1000/(1.732*480)
c("MC29", 7, f"A {gk} kW, 480 V, 3-phase generator (unity power factor). What minimum ampacity is required for the conductors from the generator terminals to the first overcurrent device?",
  [f"{r1(gi*1.15)} A", f"{r1(gi)} A", f"{r1(gi*1.25)} A", f"{r1(gk*1000/480*1.15)} A"],
  f"I = {gk*1000:,} ÷ (1.732 × 480) = {r1(gi)} A. 445.13(A): 115% → {r1(gi*1.15)} A.", "445.13(A)", "v")
c("MC30", 7, "A 30 hp, 460 V, 3-phase squirrel-cage motor is protected by dual-element time-delay fuses. What is the maximum fuse rating using Table 430.52(C)(1), without exceptions?",
  [f"{down(40*1.75)} A", f"{up(40*1.75+1)} A", f"{down(40*3)} A", f"{down(40*2.5)} A"],
  f"Table 430.250: 30 hp at 460 V = 40 A. Table 430.52(C)(1): dual-element fuse 175% → {r1(40*1.75)} A, which is a standard size ({down(40*1.75)} A).", "Table 430.250; Table 430.52(C)(1)", "v")
c("MC31", 7, "A 50 hp, 460 V, 3-phase motor is protected by an inverse-time breaker. What is the minimum branch-circuit conductor ampacity and the maximum breaker (no exceptions)?",
  [f"{r2(65*1.25)} A; {down(65*2.5)} A", f"{r2(65*1.25)} A; {up(65*2.5)} A", f"65 A; {down(65*2.5)} A", f"{r2(65*1.15)} A; {down(65*1.75)} A"],
  f"Table 430.250: 50 hp at 460 V = 65 A. 430.22: 65 × 1.25 = {r2(65*1.25)} A. Table 430.52(C)(1): 250% = {r1(65*2.5)} A → not a standard size, so without the exception use {down(65*2.5)} A.", "430.22; Table 430.250; Table 430.52(C)(1)", "v")

# 8 Disconnecting means
c("MC32", 8, "What is the minimum ampere rating of the disconnecting means for a 50 hp, 460 V, 3-phase motor?",
  [f"{r2(65*1.15)} A", "65 A", f"{r2(65*1.25)} A", f"{r2(65*1.75)} A"],
  f"Table 430.250: 65 A. 430.110(A): at least 115% → 65 × 1.15 = {r2(65*1.15)} A. The switch you install must be rated at least this.", "430.110(A); Table 430.250", "v")

# 9 Special occupancies
ns = 30; rv = ns*3600*0.42
c("MC33", 9, f"An RV park has {ns} sites, each with 20 A and 30 A supply facilities. What is the calculated service load?",
  [f"{n0(rv)} VA", f"{n0(ns*3600)} VA", f"{n0(ns*3600*0.41)} VA", f"{n0(ns*12000*0.42)} VA"],
  f"120.130(A): 3,600 VA per site with 20 A and 30 A. {ns} × 3,600 = {n0(ns*3600)} VA. Table 120.130(A): 25–35 sites = 42% → {n0(rv)} VA.", "120.130; Table 120.130(A)", "v")
nr = 12; rr = 50
c("MC34", 9, f"A marina feeder supplies {nr} shore-power receptacles rated {rr} A, 125/250 V (one per slip). What is the demand in amperes (Table 120.120)?",
  [f"{n0(nr*rr*0.80)} A", f"{n0(nr*rr*0.90)} A", f"{n0(nr*rr)} A", f"{n0(nr*rr*0.70)} A"],
  f"Sum of receptacle ratings: {nr} × {rr} = {nr*rr} A. Table 120.120 (was Table 555.6): 9–14 receptacles = 80% → {n0(nr*rr*0.80)} A.", "120.120; Table 120.120", "v")
nl = 30; mp = nl*16000*0.24
c("MC35", 9, f"A mobile home park has {nl} lots. Using 16,000 VA per lot, what is the calculated feeder/service load?",
  [f"{n0(mp)} VA", f"{n0(nl*16000)} VA", f"{n0(nl*16000*0.25)} VA", f"{n0(nl*12000*0.24)} VA"],
  f"120.141: 16,000 VA per lot × {nl} = {n0(nl*16000)} VA. Table 120.141: 22–40 homes = 24% → {n0(mp)} VA.", "120.141; Table 120.141", "v")
L_, W_ = 70, 14
mh = L_*W_*3 + 2*1500 + 1500
mhn = 3000 + 0.35*(mh-3000)
c("MC36", 9, f"A {W_} ft × {L_} ft mobile home has two small-appliance circuits and a laundry circuit. What is the lighting/appliance load per leg at 240 V (120.140(A))?",
  [f"{r2(mhn/240)} A", f"{r2(mh/240)} A", f"{r2(mhn/120)} A", f"{r2((3000+0.35*(L_*W_*2+4500-3000))/240)} A"],
  f"Lighting {W_} × {L_} × 3 VA = {n0(L_*W_*3)} VA; small appliance 2 × 1,500 = 3,000; laundry 1,500; total {n0(mh)} VA. First 3,000 at 100% + {n0(mh-3000)} × 35% = {n0(mhn)} VA ÷ 240 = {r2(mhn/240)} A per leg.", "120.140(A)", "v")
lrc = 520; jk = 3
c("MC37", 9, f"An individual source supplies a fire pump motor with a locked-rotor current of {lrc} A and a jockey pump with {jk} A FLC (no other loads). What is the minimum standard overcurrent device?",
  [f"{up(lrc+jk)} A", f"{down(lrc+jk)} A", f"{up((lrc+jk)*1.25)} A", f"{up(lrc*0.25)} A"],
  f"695.5(B)(2)(a)(1): carry indefinitely {lrc} + {jk} = {lrc+jk} A. Not a standard size, so the next standard size is used: {up(lrc+jk)} A.", "695.5(B)(2); Table 240.6(A)", "v")

# 10 Renewable energy (EV)
pcs = 160
c("MC38", 10, f"Four 80 A EV chargers are controlled by a listed power control system set to limit the total to {pcs} A. What minimum feeder ampacity is required?",
  [f"{n0(pcs*1.25)} A", f"{n0(4*80*1.25)} A", f"{pcs} A", f"{n0(80*1.25)} A"],
  f"625.42(A): the feeder load is the maximum allowed by the PCS ({pcs} A). 625.41: continuous → {pcs} × 1.25 = {n0(pcs*1.25)} A. Without the PCS it would be 4 × 80 × 1.25 = {n0(4*80*1.25)} A.", "625.41; 625.42(A)", "v")

# 2026-12-22 additions: written from facts already verified against the 2026 NEC (see learning notes), blind-reviewed
import json as _json, os as _os
Q += [dict(id=_x["id"], p=_x["p"], t=_x["t"], q=_x["q"], o=_x["o"], e=_x["e"], r=_x["r"], v=_x.get("v", "v"))
      for _x in _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "exam_tx_me_add.json"), encoding="utf-8"))]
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
    print(len(Q), Counter(x['p'] for x in Q), sorted(Counter((x['p'], x['t']) for x in Q).items()))
    for x in Q:
        if x['p'] == 'c': print(x['id'], x['o'])
