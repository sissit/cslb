# -*- coding: utf-8 -*-
"""Texas Tradesman Plumber-Limited (TSBPE) written-exam practice bank, 2018 IRC (English master).

Original questions written by ConstructionExam.org from public information; not actual or recalled exam items.
Fields: id, p (k/c), t (area 1-9), q, o (option 0 correct; pages shuffle), e, r, v.
Code values checked 2026-12-14 in the ICC free viewer in BOTH the 2018 IRC (adopted by 22 TAC 367.2) and the 2021 IRC
(proposed Aug 2026); values that differ between the editions are not tested. Texas law: TSBPE copy of Occupations Code ch. 1301.
"""
Q = []
def k(id, t, q, o, e, r, v="v"):
    assert len(o) == 4 and len(set(o)) == 4, id
    Q.append(dict(id=id, p="k", t=t, q=q, o=o, e=e, r=r, v=v))
def c(id, t, q, o, e, r, v="v"):
    assert len(o) == 4 and len(set(o)) == 4, id
    Q.append(dict(id=id, p="c", t=t, q=q, o=o, e=e, r=r, v=v))

# ───────── 1 DEFINITIONS AND GENERAL REGULATIONS (ch.25 tests, ch.26) ─────────
k("TG01", 1, "A building sewer is tested with water. The sewer is plugged at the public sewer connection. What is the minimum head of water for the test?",
  ["10 ft", "3 ft", "15 ft", "20 ft"],
  "The building sewer is filled to at least a 10 ft head of water. 15 is the number of minutes the test must hold, not the head in feet.", "IRC 2018/2021 P2503.4")
k("TG02", 1, "How long must the water test on a building sewer hold without leaking?",
  ["At least 15 minutes", "At least 10 minutes", "At least 30 minutes", "At least 60 minutes"],
  "Building sewer tests hold for at least 15 minutes. 10 minutes is the IRC fuel gas test time, not the sewer test time.", "IRC 2018/2021 P2503.4")
k("TG03", 1, "A metal DWV rough-in is tested with air instead of water. What is the minimum air pressure?",
  ["5 psi", "50 psi", "3 psi", "10 psi"],
  "The DWV air test is 5 psi (or 10 in. of mercury) for 15 minutes. 50 psi is the air test for water supply piping, and 3 psig is the minimum gas test pressure.", "IRC 2018/2021 P2503.5.1")
k("TG04", 1, "The air-test option for a DWV rough-in test may NOT be used on which type of piping?",
  ["Plastic piping", "Cast iron piping", "Copper piping", "Galvanized steel piping"],
  "The IRC does not allow the DWV air test on plastic pipe. Plastic DWV is rough-tested with water.", "IRC 2018/2021 P2503.5.1")
k("TG05", 1, "A finished DWV system is checked with a smoke test. What smoke pressure is required?",
  ["1 in. water column", "5 psi", "10 in. of mercury", "2 in. water column"],
  "The final smoke test uses smoke at 1 in. water column for at least 15 minutes. 5 psi and 10 in. of mercury are the rough-in air test values.", "IRC 2018/2021 P2503.5.2")
k("TG06", 1, "For a peppermint test of a finished DWV system, how much oil of peppermint is used?",
  ["2 oz", "1 oz", "4 oz", "10 oz"],
  "The peppermint test uses 2 oz of oil of peppermint mixed with 10 quarts of hot water. Do not confuse the 10 quarts of water with the amount of oil.", "IRC 2018/2021 P2503.5.2")
k("TG07", 1, "A shower pan liner is tested by plugging the drain and filling the pan with water. How deep must the water be, measured at the threshold?",
  ["At least 2 in.", "At least 1 in.", "At least 6 in.", "At least 9 in."],
  "The liner test needs at least 2 in. of water at the threshold for at least 15 minutes. A temporary threshold is built if needed. 9 in. is the maximum curb depth, not a test depth.", "IRC 2018/2021 P2503.6")
k("TG08", 1, "Metal water supply piping is tested with air. What is the minimum air pressure?",
  ["50 psi", "5 psi", "80 psi", "100 psi"],
  "Water supply piping is tested at working pressure with water, or with air at not less than 50 psi for 15 minutes (not on plastic). 5 psi is the DWV air test.", "IRC 2018/2021 P2503.7")
k("TG09", 1, "Regardless of the frost line, a water service pipe must be buried at least how deep below grade?",
  ["12 in.", "6 in.", "18 in.", "24 in."],
  "The water service must be at least 12 in. deep and also at least 6 in. below the frost line. 6 in. is the frost-line distance, not the minimum depth.", "IRC 2018/2021 P2603.5")
c("TG10", 1, "The local frost line is 20 in. below grade. What is the minimum depth of the water service pipe below grade?",
  ["26 in.", "20 in.", "32 in.", "12 in."],
  "The pipe must be at least 6 in. below the frost line: 20 in. + 6 in. = 26 in. This is deeper than the 12 in. minimum, so 26 in. governs. 32 in. wrongly adds 12 in. to the frost line.", "IRC 2018/2021 P2603.5")
k("TG11", 1, "A PVC pipe passes through a bored hole in a wood stud. A steel shield plate is required when the pipe is closer than what distance to the edge of the stud?",
  ["1-1/4 in.", "1-1/2 in.", "2 in.", "3/4 in."],
  "Pipe other than cast iron or galvanized steel needs a shield plate when it is less than 1-1/4 in. from the edge of the framing. 2 in. is how far the plate extends past sole and top plates.", "IRC 2018/2021 P2603.2.1")
k("TG12", 1, "What is the minimum thickness of a steel shield plate that protects pipe in wood framing?",
  ["0.0575 in. (No. 16 gage)", "0.0236 in.", "0.036 in.", "0.0329 in."],
  "Shield plates are steel at least 0.0575 in. thick (No. 16 gage). 0.0236 in. is the minimum for a metal water heater pan and 0.036 in. for a plastic pan.", "IRC 2018/2021 P2603.2.1")
k("TG13", 1, "A pipe passes through a concrete foundation wall in a sleeve. What is the minimum size of the sleeve?",
  ["Two pipe sizes larger than the pipe", "One pipe size larger than the pipe", "The same size as the pipe", "Three pipe sizes larger than the pipe"],
  "A pipe through a foundation wall needs a sleeve two pipe sizes larger (or a relieving arch) so the wall load and settlement do not crush the pipe.", "IRC 2018/2021 P2603.4")
k("TG14", 1, "What is the maximum horizontal support spacing for ABS pipe?",
  ["4 ft", "5 ft", "10 ft", "12 ft"],
  "ABS (and PVC) is supported every 4 ft horizontally and every 10 ft vertically. 5 ft is the horizontal spacing for cast iron.", "IRC 2018/2021 Table P2605.1")
k("TG15", 1, "Do not consider table notes. What is the maximum vertical support spacing for cast iron pipe?",
  ["15 ft", "10 ft", "5 ft", "12 ft"],
  "Cast iron is supported every 15 ft vertically and every 5 ft horizontally. 10 ft is the vertical spacing for plastic and copper.", "IRC 2018/2021 Table P2605.1")
c("TG16", 1, "A straight 48 ft horizontal run of 1-1/2 in. copper tubing is supported at both ends and at the maximum allowed spacing between. What is the minimum number of supports?",
  ["6", "5", "9", "4"],
  "Copper tubing 1-1/2 in. and larger: 10 ft horizontal. 48 ft / 10 ft = 4.8, round up to 5 spaces. Supports = 5 + 1 = 6. Answer 9 uses the 6 ft spacing for tubing 1-1/4 in. and smaller (48 / 6 = 8 spaces + 1).", "IRC 2018/2021 Table P2605.1")
c("TG17", 1, "A straight 36 ft horizontal run of 3/4 in. CPVC is supported at both ends and at the maximum allowed spacing between. What is the minimum number of supports?",
  ["13", "12", "10", "15"],
  "CPVC 1 in. and smaller: 3 ft horizontal. 36 ft / 3 ft = 12 spaces. Supports = 12 + 1 = 13. Answer 12 counts spaces, not supports; 10 uses the 4 ft spacing for larger CPVC.", "IRC 2018/2021 Table P2605.1")
c("TG18", 1, "A straight 24 ft horizontal run of 1 in. PEX tubing is supported at both ends and at the maximum allowed spacing between. What is the minimum number of supports?",
  ["10", "9", "7", "13"],
  "PEX 1 in. and smaller: 2.67 ft (32 in.) horizontal. 24 ft x 12 = 288 in.; 288 / 32 = 9 spaces. Supports = 9 + 1 = 10. Answer 7 uses the 4 ft spacing for PEX 1-1/4 in. and larger (6 spaces + 1).", "IRC 2018/2021 Table P2605.1")
c("TG19", 1, "A building sewer is tested with the minimum required head of water. About what water pressure acts on the lowest point of the test section? (1 ft of water = 0.433 psi)",
  ["4.33 psi", "10 psi", "2.31 psi", "6.50 psi"],
  "Minimum head = 10 ft. 10 ft x 0.433 psi/ft = 4.33 psi. 2.31 is the number of feet per psi (1 / 0.433), not a pressure; 6.50 psi would be a 15 ft head.", "IRC 2018/2021 P2503.4")

# ───────── 2 FIXTURES (ch.27) ─────────
k("TF01", 2, "What is the minimum distance from the center of a water closet to a side wall?",
  ["15 in.", "12 in.", "18 in.", "21 in."],
  "A water closet, lavatory or bidet center must be at least 15 in. from a side wall, partition or vanity. 21 in. is the clear space required in front.", "IRC 2018/2021 P2705.1")
k("TF02", 2, "What is the minimum clear space in front of a water closet to any wall, fixture or door?",
  ["21 in.", "24 in.", "30 in.", "15 in."],
  "The IRC requires at least 21 in. of clearance in front of a water closet. 30 in. is the center-to-center spacing between two water closets.", "IRC 2018/2021 P2705.1")
c("TF03", 2, "Two water closets are installed side by side between two side walls with no partitions. What is the minimum wall-to-wall width?",
  ["60 in.", "45 in.", "72 in.", "51 in."],
  "Wall to first center 15 in. + center to center 30 in. + second center to wall 15 in. = 60 in. Answer 45 in. forgets one 15 in. side clearance.", "IRC 2018/2021 P2705.1")
k("TF04", 2, "A hub drain receives indirect waste. How far must the hub extend above a water-impervious floor?",
  ["At least 1 in.", "At least 2 in.", "At least 6 in.", "At least 18 in."],
  "A hub drain must extend at least 1 in. above the water-impervious floor. 18 in. is the minimum height of a standpipe above its trap weir.", "IRC 2018/2021 P2706.1.1")
k("TF05", 2, "A clothes washer standpipe must extend how far above its trap weir?",
  ["18 in. to 42 in.", "30 in. to 42 in.", "18 in. to 30 in.", "6 in. to 18 in."],
  "A standpipe extends at least 18 in. and not more than 42 in. above its trap weir. The 30 in. minimum applies only when a laundry tray also drains into the standpipe.", "IRC 2018/2021 P2706.1.2")
c("TF06", 2, "A shower has finished inside dimensions of 28 in. x 36 in. Does it meet the IRC minimum size?",
  ["No, one dimension is less than 30 in.", "Yes, the area is more than 900 sq in.", "Yes, both dimensions are over 24 in.", "No, the area is less than 1,024 sq in."],
  "Area = 28 x 36 = 1,008 sq in., which is over 900 sq in. But the shower also needs at least 30 in. in each direction, and 28 in. fails. Both rules must be met.", "IRC 2018/2021 P2708.1")
c("TF07", 2, "A rectangular shower is 32 in. wide. What is the minimum allowed depth (the other dimension)?",
  ["30 in.", "28-1/8 in.", "32 in.", "36 in."],
  "900 sq in. / 32 in. = 28.1 in. would meet the area rule, but every shower dimension must be at least 30 in. Check: 32 x 30 = 960 sq in., which is over 900, so 30 in. governs.", "IRC 2018/2021 P2708.1")
k("TF08", 2, "What is the maximum outlet temperature setting (high limit stop) for a shower or tub-shower control valve?",
  ["120 F", "140 F", "110 F", "210 F"],
  "Shower and tub-shower valves must have a high limit stop set no higher than 120 F. 210 F is where a water heater temperature relief valve opens, not a shower limit.", "IRC 2018/2021 P2708.4")
k("TF09", 2, "For a site-built shower receptor, what is the required depth from the top of the curb to the top of the drain?",
  ["2 in. to 9 in.", "1 in. to 6 in.", "2 in. to 4 in.", "6 in. to 12 in."],
  "The curb must be not less than 2 in. and not more than 9 in. deep, measured from top of curb to top of drain. 1 in. is how far the threshold must be below the sides and back.", "IRC 2018/2021 P2709.1")
c("TF10", 2, "A shower drain is in the center. The farthest wall is 3 ft from the drain. Using the minimum floor slope, how much must the floor drop from that wall to the drain?",
  ["3/4 in.", "3/8 in.", "1-1/2 in.", "1/4 in."],
  "Minimum slope = 1/4 in. per ft. 3 ft x 1/4 in. = 3/4 in. Answer 1-1/2 in. uses the 1/2 in. per ft maximum; 3/8 in. uses 1/8 in. per ft, which is a drain-pipe slope.", "IRC 2018/2021 P2709.1")
k("TF11", 2, "A shower pan liner must extend at least how far above the finished threshold?",
  ["2 in.", "1 in.", "3 in.", "6 in."],
  "The liner turns up at least 2 in. above the finished threshold and at least 2 in. beyond the rough jambs, so water cannot get past the curb.", "IRC 2018/2021 P2709.2")
k("TF12", 2, "What is the minimum size of a bathtub waste outlet?",
  ["1-1/2 in.", "1-1/4 in.", "2 in.", "1 in."],
  "Bathtub waste outlets and overflows are at least 1-1/2 in. 1-1/4 in. is a lavatory trap size, and 2 in. is the floor drain outlet size.", "IRC 2018/2021 P2713.1")
k("TF13", 2, "A dishwasher drains into a kitchen sink waste with a food waste disposer. How must the dishwasher discharge pipe be run?",
  ["It rises to the underside of the counter before connecting to the disposer or wye", "It connects directly to the sink trap outlet", "It runs level into the wye fitting", "It drops to the floor and enters the trap below the weir"],
  "The dishwasher discharge must rise as high as the underside of the counter before it connects to the disposer or wye. This high loop keeps sink waste from flowing back into the dishwasher.", "IRC 2018/2021 P2717.2")
k("TF14", 2, "What is the minimum outlet size of a floor drain?",
  ["2 in.", "1-1/2 in.", "3 in.", "1-1/4 in."],
  "Floor drains must have an outlet of at least 2 in. and a removable strainer. 1-1/2 in. is the minimum bathtub outlet.", "IRC 2018/2021 P2719.1")

# ───────── 3 WATER HEATERS (ch.28) ─────────
k("TW01", 3, "What is the minimum thickness of a galvanized steel water heater pan?",
  ["0.0236 in.", "0.036 in.", "0.0575 in.", "0.016 in."],
  "Galvanized steel or aluminum pans are at least 0.0236 in. thick. 0.036 in. is the minimum for a plastic pan, and 0.0575 in. is a shield plate.", "IRC 2018/2021 P2801.6")
k("TW02", 3, "Under the IRC, may a plastic pan be installed under a gas-fired water heater?",
  ["Yes, if its flame spread index is 25 or less and smoke-developed index is 450 or less", "No, plastic pans are never allowed under gas-fired water heaters", "Yes, any plastic pan at least 0.036 in. thick", "Yes, if its flame spread index is 200 or less"],
  "The IRC allows a plastic pan under a gas-fired heater only when it is tested to a flame spread index of 25 or less and smoke-developed index of 450 or less. The IPC rule that bans plastic pans under gas heaters does not apply on the IRC exam.", "IRC 2018/2021 P2801.6")
k("TW03", 3, "What is the minimum depth of a water heater pan?",
  ["1-1/2 in.", "1 in.", "2 in.", "3/4 in."],
  "A water heater pan must be at least 1-1/2 in. deep. 3/4 in. is the minimum size of the pan drain.", "IRC 2018/2021 P2801.6.1")
k("TW04", 3, "What is the minimum size of a water heater pan drain?",
  ["3/4 in.", "1/2 in.", "1 in.", "1-1/2 in."],
  "The pan drain is at least 3/4 in. and runs full size as an indirect waste. 1-1/2 in. is the minimum pan depth.", "IRC 2018/2021 P2801.6.1")
k("TW05", 3, "A water heater pan drain ends outdoors. How high above grade must it terminate?",
  ["6 in. to 24 in.", "1 in. to 6 in.", "12 in. to 36 in.", "18 in. to 42 in."],
  "A pan drain to the outdoors ends not less than 6 in. and not more than 24 in. above grade. 18 in. is the garage ignition-source height, not a drain height.", "IRC 2018/2021 P2801.6.2")
k("TW06", 3, "Do not consider exceptions. A gas water heater is installed in a garage. How high above the garage floor must its ignition source be?",
  ["At least 18 in.", "At least 6 in.", "At least 12 in.", "At least 24 in."],
  "Ignition sources in a garage must be at least 18 in. above the floor, where flammable vapors collect.", "IRC 2018/2021 P2801.7")
k("TW07", 3, "What is the maximum pressure setting of a water heater pressure relief valve?",
  ["150 psi", "125 psi", "80 psi", "210 psi"],
  "The relief valve opens at not more than 150 psi (and not above the tank's rated working pressure). 80 psi is the maximum building static pressure; 210 is the temperature limit in degrees F.", "IRC 2018/2021 P2804.3")
c("TW08", 3, "The static water pressure in a house is 70 psi. What is the lowest pressure setting allowed for the water heater pressure relief valve?",
  ["95 psi", "70 psi", "105 psi", "150 psi"],
  "The valve must be set at least 25 psi above system pressure: 70 + 25 = 95 psi. 105 psi is 1.5 x 70 (the gas test rule). 150 psi is the highest allowed setting, not the lowest.", "IRC 2018/2021 P2804.3")
k("TW09", 3, "A water heater temperature relief valve must open at not more than what temperature?",
  ["210 F", "180 F", "140 F", "120 F"],
  "The temperature relief element opens at not more than 210 F, below the boiling point. 120 F is the shower and bathtub outlet limit.", "IRC 2018/2021 P2804.4")
k("TW10", 3, "Where must the temperature-sensing element of a temperature relief valve be located?",
  ["Within the top 6 in. of the tank", "Within the bottom 6 in. of the tank", "At the middle of the tank", "Within the top 18 in. of the tank"],
  "The sensing element sits in the top 6 in. of the tank, where the hottest water collects.", "IRC 2018/2021 P2804.4")
k("TW11", 3, "Which item is NOT allowed between a water heater relief valve and the end of its discharge pipe?",
  ["A shutoff valve", "An elbow", "A full-size pipe run", "A downward-sloping pipe section"],
  "No shutoff or check valve may be installed between the relief valve and the discharge termination, because a closed valve would stop the relief from working. Elbows and full-size, gravity-draining pipe are normal.", "IRC 2018/2021 P2804.6")
c("TW12", 3, "A 3/4 in. relief valve discharge pipe ends over the floor of a garage. Within what height range above the floor must the pipe end?",
  ["1-1/2 in. to 6 in.", "3/4 in. to 6 in.", "1-1/2 in. to 12 in.", "6 in. to 24 in."],
  "The air gap must be at least 2 x pipe diameter: 2 x 3/4 in. = 1-1/2 in. The end must also be not more than 6 in. above the floor. 6 in. to 24 in. is the outdoor pan-drain rule.", "IRC 2018/2021 P2804.6.1")
c("TW13", 3, "A relief valve has a 3/4 in. outlet. The discharge pipe is PEX joined with insert fittings and the minimum allowed PEX size is used. What is the minimum air gap where it discharges over the floor?",
  ["2 in.", "1-1/2 in.", "1 in.", "6 in."],
  "With insert fittings the PEX must be one nominal size larger than the valve outlet: 3/4 in. -> 1 in. Air gap = 2 x 1 in. = 2 in. Answer 1-1/2 in. forgets the size increase.", "IRC 2018/2021 P2804.6.1")
c("TW14", 3, "Do not consider exceptions. A gas water heater in a garage has its ignition source 4 in. above the bottom of the heater. What is the minimum height of the platform it sits on?",
  ["14 in.", "18 in.", "22 in.", "12 in."],
  "The ignition source must be at least 18 in. above the garage floor: 18 in. - 4 in. = 14 in. platform. Answer 22 in. wrongly adds the 4 in.", "IRC 2018/2021 P2801.7")

# ───────── 4 WATER SUPPLY AND DISTRIBUTION (ch.29) ─────────
k("TS01", 4, "What is the maximum static water pressure allowed in a dwelling before a pressure-reducing valve is required?",
  ["80 psi", "60 psi", "100 psi", "150 psi"],
  "Static pressure may not exceed 80 psi; above that a pressure-reducing valve is required. 150 psi is the maximum water heater relief setting.", "IRC 2018 P2903.3.1 (2021: P2903.3.2)")
c("TS02", 4, "Static pressure at the meter is 30 psi. A lavatory is 50 ft above the meter. Ignore friction. What is the pressure at the lavatory, and does it meet the required flow pressure? (1 ft of water = 0.433 psi)",
  ["8.4 psi; it meets the 8 psi minimum", "8.4 psi; it is below the 20 psi minimum", "51.7 psi; it meets the 8 psi minimum", "21.7 psi; it meets the 8 psi minimum"],
  "Loss for 50 ft of rise = 50 x 0.433 = 21.65 psi. 30 - 21.65 = 8.35 psi (about 8.4 psi), which is above 8 psi. A lavatory needs 8 psi, so it passes. 20 psi applies to pressure-balance showers and tank water closets, not lavatories.", "IRC 2018/2021 Table P2903.1")
c("TS03", 4, "Static pressure at the meter is 50 psi. Ignore friction loss. How high above the meter can a pressure-balance shower valve be and still have its required flow pressure?",
  ["69.3 ft", "115.5 ft", "97.0 ft", "13.0 ft"],
  "A pressure-balance shower needs 20 psi. Available for lift = 50 - 20 = 30 psi; 30 / 0.433 = 69.3 ft. Answer 97.0 ft uses the 8 psi value for a lavatory, and 115.5 ft ignores the 20 psi needed.", "IRC 2018/2021 Table P2903.1")
k("TS04", 4, "What is the minimum required flow pressure at a lavatory outlet?",
  ["8 psi", "20 psi", "15 psi", "5 psi"],
  "A lavatory needs 0.8 gpm at 8 psi flow pressure. 20 psi applies to pressure-balance or thermostatic tub and shower valves and to water closet tanks.", "IRC 2018/2021 Table P2903.1")
k("TS05", 4, "What is the minimum required flow rate at a hose bibb (sillcock)?",
  ["5 gpm", "4 gpm", "2.5 gpm", "3 gpm"],
  "A sillcock or hose bibb must deliver 5 gpm at 8 psi. 4 gpm is the bathtub and laundry tray rate, and 2.5 gpm the shower rate.", "IRC 2018/2021 Table P2903.1")
k("TS06", 4, "What is the minimum required flow pressure for a close-coupled tank-type water closet?",
  ["20 psi", "8 psi", "15 psi", "35 psi"],
  "Tank-type water closets need 20 psi flow pressure (3 gpm for close-coupled). 8 psi is the flow pressure for lavatories, sinks and hose bibbs.", "IRC 2018/2021 Table P2903.1")
k("TS07", 4, "What is the maximum flow rate of a shower head?",
  ["2.5 gpm at 80 psi", "2.2 gpm at 60 psi", "1.6 gpm at 80 psi", "3.0 gpm at 60 psi"],
  "A shower head may flow no more than 2.5 gpm at 80 psi, and a handheld spray counts as a shower head. 2.2 gpm at 60 psi is the lavatory and sink faucet limit.", "IRC 2018/2021 Table P2903.2")
k("TS08", 4, "What is the maximum flow rate of a lavatory faucet?",
  ["2.2 gpm at 60 psi", "2.5 gpm at 80 psi", "0.8 gpm at 8 psi", "1.5 gpm at 60 psi"],
  "Lavatory faucets are limited to 2.2 gpm at 60 psi. 0.8 gpm at 8 psi is the minimum supply a lavatory must receive, not the maximum faucet flow.", "IRC 2018/2021 Table P2903.2")
k("TS09", 4, "Under IRC Table P2903.2, what is the maximum water use per flush for a water closet?",
  ["1.6 gal", "3.0 gal", "3.5 gal", "2.2 gal"],
  "Water closets may use no more than 1.6 gallons per flush. 2.2 is the cold-water wsfu value for a tank water closet, not a flush volume.", "IRC 2018/2021 Table P2903.2")
k("TS10", 4, "What is the minimum size of a water service pipe?",
  ["3/4 in.", "1/2 in.", "1 in.", "1-1/4 in."],
  "The water service pipe must be at least 3/4 in. 1/2 in. is too small for the service.", "IRC 2018/2021 P2903.7")
k("TS11", 4, "What type of main shutoff valve is required near the entrance of the water service to a dwelling?",
  ["A full-open valve", "A globe valve", "A check valve", "A pressure-reducing valve"],
  "Each dwelling needs an accessible, full-open main shutoff valve near the water service entrance, with a drain or bleed. A globe valve restricts flow and is not full-open.", "IRC 2018/2021 P2903.9.1")
k("TS12", 4, "Where is a readily accessible full-open valve required at a water heater?",
  ["In the cold water supply pipe to the heater", "In the hot water outlet pipe", "In the relief valve discharge pipe", "In the pan drain pipe"],
  "A full-open valve goes in the cold water supply to each water heater. A valve in the relief discharge is prohibited.", "IRC 2018/2021 P2903.9.2")
k("TS13", 4, "Which fixture is NOT required to have its own shutoff valve on its supply?",
  ["Bathtub", "Lavatory", "Water closet", "Kitchen sink"],
  "Each fixture supply needs an accessible shutoff valve except bathtubs and showers.", "IRC 2018/2021 P2903.9.3")
k("TS14", 4, "How high must the critical level of an atmospheric-type vacuum breaker be above the highest downstream piping and flood rim?",
  ["At least 6 in.", "At least 12 in.", "At least 1 in.", "At least 18 in."],
  "An atmospheric vacuum breaker (AVB) is set at least 6 in. above the highest downstream piping and flood level rim. 12 in. is the rule for a pressure vacuum breaker.", "IRC 2018/2021 P2902.3.2")
k("TS15", 4, "How high must the critical level of a pressure vacuum breaker (PVB) be above the highest downstream piping and flood rim?",
  ["At least 12 in.", "At least 6 in.", "At least 1 in.", "At least 24 in."],
  "A PVB (ASSE 1020) is set at least 12 in. above the highest downstream piping and flood level rim. 6 in. is the AVB rule.", "IRC 2018/2021 P2902.3.4")
k("TS16", 4, "How high must the critical level of a flush tank antisiphon fill valve be above the top of the overflow pipe?",
  ["At least 1 in.", "At least 6 in.", "At least 1/2 in.", "At least 2 in."],
  "The fill valve (ASSE 1002) critical level must be at least 1 in. above the top of the overflow pipe. 6 in. is the AVB height.", "IRC 2018/2021 P2902.4.1")
k("TS17", 4, "Underground water service pipe outside the building must be rated for at least what pressure?",
  ["160 psi at 73 F", "100 psi at 180 F", "80 psi at 73 F", "150 psi at 210 F"],
  "Water service pipe must be rated at least 160 psi at 73 F. 100 psi at 180 F is the rating for water distribution pipe inside the building.", "IRC 2018/2021 P2906.4")
k("TS18", 4, "Water distribution pipe inside a dwelling must be rated for at least what?",
  ["100 psi at 180 F", "160 psi at 73 F", "80 psi at 140 F", "150 psi at 210 F"],
  "Distribution pipe carries hot water, so it is rated at 100 psi at 180 F. 160 psi at 73 F is the underground water service rating.", "IRC 2018/2021 P2906.5")
c("TS19", 4, "Using combined (hot + cold) values, what is the total water supply fixture unit (wsfu) load of one full-bath group, one kitchen group and one laundry group?",
  ["8.6 wsfu", "5.2 wsfu", "5.5 wsfu", "10 wsfu"],
  "Combined wsfu: full-bath group 3.6 + kitchen group 2.5 + laundry group 2.5 = 8.6. 5.2 is the hot-only total (1.5 + 1.9 + 1.8), and 10 is the drainage fixture unit (dfu) total.", "IRC 2018/2021 Table P2903.6")
c("TS20", 4, "Using cold water values only, what is the wsfu load of two full-bath groups, one half-bath group and two hose bibbs?",
  ["12.9 wsfu", "14.8 wsfu", "3.5 wsfu", "10.4 wsfu"],
  "Cold wsfu: full-bath 2.7 x 2 = 5.4; half-bath 2.5; hose bibb 2.5 x 2 = 5.0. Total = 5.4 + 2.5 + 5.0 = 12.9. 14.8 uses combined values; 10.4 counts only one hose bibb.", "IRC 2018/2021 Table P2903.6")
c("TS21", 4, "Using hot water values only, what is the wsfu load of one kitchen group, one clothes washer, two lavatories and one bathtub?",
  ["4.9 wsfu", "6.7 wsfu", "4.0 wsfu", "5.4 wsfu"],
  "Hot wsfu: kitchen group 1.9 + clothes washer 1.0 + lavatory 0.5 x 2 = 1.0 + bathtub 1.0 = 4.9. 4.0 is the cold total, and 6.7 uses combined values.", "IRC 2018/2021 Table P2903.6")
c("TS22", 4, "A lawn irrigation system is protected by an atmospheric vacuum breaker. The highest sprinkler piping downstream is 48 in. above grade. What is the minimum height of the AVB critical level above grade?",
  ["54 in.", "60 in.", "49 in.", "48 in."],
  "An AVB must be at least 6 in. above the highest downstream piping: 48 + 6 = 54 in. 60 in. uses the 12 in. PVB rule; 49 in. uses the 1 in. fill valve rule.", "IRC 2018/2021 P2902.3.2")
c("TS23", 4, "The static pressure in the water main is 70 psi. The house is 25 ft lower than the main. Ignore friction. What is the static pressure at the house, and is a pressure-reducing valve required?",
  ["80.8 psi; a PRV is required", "59.2 psi; no PRV is required", "80.8 psi; no PRV is required", "95.0 psi; a PRV is required"],
  "Going down adds pressure: 25 x 0.433 = 10.8 psi; 70 + 10.8 = 80.8 psi. This is over the 80 psi limit, so a PRV is required. 59.2 psi subtracts instead of adds.", "IRC 2018 P2903.3.1 (2021: P2903.3.2)")

# -*- coding: utf-8 -*-
# Part B: areas 5 (Sanitary drainage, ch.30), 6 (Vents, ch.31), 7 (Traps, ch.32), 8 (Fuel gas, ch.24), 9 (Texas law).
# Option 0 is always correct. Code values only from irc_facts.md items marked SAME in the 2021 cross-check; law from law_facts.md.

# ───────────────────────── 5 SANITARY DRAINAGE (CH.30) ─────────────────────────
k("TD01", 5, "Under the IRC, how many drainage fixture units (dfu) are assigned to a water closet that uses 1.6 gallons per flush?",
  ["3", "4", "2", "6"],
  "IRC Table P3004.1 gives a 1.6 gpf water closet 3 dfu. 4 dfu is for a water closet over 1.6 gpf (and the IPC value for a public 1.6 gpf closet).", "IRC 2018/2021 Table P3004.1")
k("TD02", 5, "How many dfu does the IRC assign to a floor drain by itself? Do not consider fixtures that discharge into it.",
  ["0", "2", "1", "3"],
  "In the IRC a floor drain adds no load of its own; only fixtures that discharge into it are counted. The IPC gives a floor drain 2 dfu, which is the common trap.", "IRC 2018/2021 Table P3004.1")
k("TD03", 5, "What is the dfu value of a full-bath group whose water closet uses 1.6 gpf?",
  ["5", "6", "4", "8"],
  "A full-bath group with a 1.6 gpf water closet is 5 dfu. It is 6 dfu only when the water closet uses more than 1.6 gpf.", "IRC 2018/2021 Table P3004.1")
k("TD04", 5, "What is the dfu value of a kitchen group (kitchen sink, dishwasher and food waste disposer)?",
  ["2", "3", "4", "6"],
  "The kitchen group is 2 dfu, the same as a kitchen sink alone. Adding sink 2 + dishwasher 2 = 4 is wrong because the group value already covers them.", "IRC 2018/2021 Table P3004.1")
k("TD05", 5, "What is the dfu value of a laundry group (clothes washer standpipe and laundry tub)?",
  ["3", "4", "2", "5"],
  "The laundry group is 3 dfu. Adding the standpipe (2) and the laundry tub (2) separately gives 4, which is not the group value.", "IRC 2018/2021 Table P3004.1")
k("TD06", 5, "A dwelling has a multiple-bath group of 2-1/2 baths. What dfu value is assigned to it? Do not consider table notes.",
  ["9", "8", "10", "12"],
  "Multiple-bath groups are 7 (1.5 baths), 8 (2 baths), 9 (2.5 baths), 10 (3 baths) and 11 (3.5 baths) dfu.", "IRC 2018/2021 Table P3004.1")
k("TD07", 5, "In which change of direction may a sanitary tee be used in a drainage system?",
  ["Horizontal to vertical only", "Vertical to horizontal only", "Horizontal to horizontal only", "All changes of direction"],
  "A sanitary tee is allowed only where a horizontal drain turns into a vertical pipe. Used vertical to horizontal or horizontal to horizontal it can cause blockages.", "IRC 2018/2021 Table P3005.1")
k("TD08", 5, "A 4 in. horizontal drain must change direction horizontally (horizontal to horizontal). Which fitting is permitted? Use Table P3005.1 and its notes.",
  ["Combination wye and eighth bend", "Sanitary tee", "Quarter bend", "Short sweep"],
  "Combination wye and eighth bend fittings may be used in all directions. Quarter bends and short sweeps are allowed horizontal to horizontal only on fixture drains 2 in. and smaller, and a sanitary tee never.", "IRC 2018/2021 Table P3005.1")
k("TD09", 5, "What is the maximum distance between cleanouts in a horizontal drain or building drain?",
  ["100 ft", "75 ft", "50 ft", "400 ft"],
  "Cleanouts in horizontal drains and building drains are spaced not more than 100 ft apart. 400 ft is the spacing for manholes.", "IRC 2018/2021 P3005.2.1")
k("TD10", 5, "A cleanout is needed where the building drain joins the building sewer. If it is not at the junction, it must be within what developed length upstream?",
  ["10 ft", "5 ft", "40 ft", "100 ft"],
  "The cleanout must be at the junction or within 10 ft developed length upstream of it. 40 ft is the rule for changes of direction.", "IRC 2018/2021 P3005.2.3")
k("TD11", 5, "A horizontal drain has several changes of direction greater than 45 degrees. One cleanout can serve all such changes within what developed length?",
  ["40 ft", "10 ft", "25 ft", "100 ft"],
  "A cleanout is required at each horizontal change of direction greater than 45 degrees, but one cleanout serves all such changes within 40 ft developed length.", "IRC 2018/2021 P3005.2.4")
k("TD12", 5, "What clear space is required in front of a cleanout on a 6 in. drain pipe?",
  ["18 in.", "36 in.", "12 in.", "24 in."],
  "Cleanouts on pipes 6 in. and smaller need 18 in. of clearance for rodding. 36 in. applies only to pipes 8 in. and larger.", "IRC 2018/2021 P3005.2.9")
k("TD13", 5, "What is the minimum slope for a 2 in. horizontal drainage pipe?",
  ["1/4 in. per ft", "1/8 in. per ft", "1/2 in. per ft", "1/16 in. per ft"],
  "Drain pipe 2-1/2 in. and smaller must slope at least 1/4 in. per ft. The 1/8 in. per ft minimum is only for pipe 3 in. and larger.", "IRC 2018/2021 P3005.3")
k("TD14", 5, "What is the smallest horizontal drain pipe size that may be installed at a slope of 1/8 in. per ft?",
  ["3 in.", "2-1/2 in.", "2 in.", "4 in."],
  "Pipe 3 in. and larger may slope 1/8 in. per ft. A 2-1/2 in. pipe still needs 1/4 in. per ft.", "IRC 2018/2021 P3005.3")
k("TD15", 5, "What is the maximum dfu load on a 2 in. horizontal fixture branch?",
  ["6", "10", "3", "12"],
  "A 2 in. horizontal fixture branch carries up to 6 dfu. 10 dfu is the limit for a 2 in. vertical stack, not a horizontal branch.", "IRC 2018/2021 Table P3005.4.1")
k("TD16", 5, "What is the maximum dfu load on one 3 in. vertical drainage stack?",
  ["48", "20", "42", "36"],
  "One 3 in. vertical stack carries up to 48 dfu. 20 dfu is the 3 in. horizontal fixture branch limit, and 42 and 36 are 3 in. building drain values.", "IRC 2018/2021 Table P3005.4.1")
k("TD17", 5, "What is the smallest horizontal fixture branch that may receive a water closet?",
  ["3 in.", "2-1/2 in.", "2 in.", "4 in."],
  "Table note b prohibits water closets on branches and stacks 2-1/2 in. and smaller, so 3 in. is the minimum.", "IRC 2018/2021 Table P3005.4.1")
k("TD18", 5, "What is the maximum dfu load on a 4 in. building drain installed at 1/4 in. per ft?",
  ["216", "180", "250", "160"],
  "A 4 in. building drain carries 180 dfu at 1/8 in., 216 at 1/4 in. and 250 at 1/2 in. per ft. 160 is the 4 in. horizontal fixture branch value.", "IRC 2018/2021 Table P3005.4.2")
c("TD19", 5, "A 4 in. stack turns horizontal at its base. What is the minimum distance downstream of the base before a horizontal branch may connect?",
  ["40 in.", "4 ft", "10 ft", "20 in."],
  "Distance = 10 x stack diameter = 10 x 4 in. = 40 in. 4 ft (48 in.) and 10 ft are not 10 x 4 in.", "IRC 2018/2021 P3005.5")
c("TD20", 5, "A one-story house drains one full-bath group (1.6 gpf water closet), a kitchen group, a laundry group, a bar sink and a floor drain. What is the total dfu load?",
  ["11", "13", "12", "10"],
  "Full-bath group 5 + kitchen group 2 + laundry group 3 + bar sink 1 + floor drain 0 = 11 dfu. Counting the floor drain as 2 (IPC value) gives 13.", "IRC 2018/2021 Table P3004.1")
c("TD21", 5, "A horizontal fixture branch serves one lavatory, one bathtub, one shower stall and one bidet (no water closet). What is the smallest branch size?",
  ["2 in.", "1-1/2 in.", "2-1/2 in.", "3 in."],
  "Load = lavatory 1 + bathtub 2 + shower 2 + bidet 1 = 6 dfu. A 1-1/2 in. branch carries only 3 dfu; a 2 in. branch carries 6 dfu, so 2 in. is enough.", "IRC 2018/2021 Table P3005.4.1")
c("TD22", 5, "A building drain installed at 1/8 in. per ft carries 38 dfu. What is the smallest size allowed?",
  ["4 in.", "3 in.", "2-1/2 in.", "2 in."],
  "At 1/8 in. per ft a 3 in. building drain carries only 36 dfu, so 38 dfu needs 4 in. (180 dfu). A 3 in. pipe would work only at 1/4 in. per ft (42 dfu).", "IRC 2018/2021 Table P3005.4.2")
c("TD23", 5, "A 2 in. horizontal drain is 32 ft long and installed at the minimum slope. How much lower is the outlet end than the inlet end?",
  ["8 in.", "4 in.", "16 in.", "6 in."],
  "A 2 in. pipe needs 1/4 in. per ft: 32 ft x 1/4 in. = 8 in. Using 1/8 in. per ft gives 4 in., which is only for 3 in. and larger.", "IRC 2018/2021 P3005.3")
c("TD24", 5, "A 3 in. building drain is 60 ft long and installed at the minimum slope. What is the total fall?",
  ["7-1/2 in.", "15 in.", "3-3/4 in.", "6 in."],
  "A 3 in. pipe may slope 1/8 in. per ft: 60 ft x 1/8 in. = 7.5 in. Using 1/4 in. per ft gives 15 in.", "IRC 2018/2021 P3005.3")
c("TD25", 5, "A house has two full bathrooms (1.6 gpf water closets) treated as a multiple-bath group, plus a kitchen group. What is the total dfu load?",
  ["10", "12", "8", "13"],
  "Multiple-bath group of 2 baths = 8 dfu, plus kitchen group 2 = 10 dfu. Adding two separate full-bath groups (5 + 5 + 2 = 12) ignores the multiple-bath value.", "IRC 2018/2021 Table P3004.1")

# ───────────────────────── 6 VENTS (CH.31) ─────────────────────────
k("TV01", 6, "Under the IRC, an open vent pipe through a roof must end at least how far above the roof? Do not consider snow load or roofs used for other purposes.",
  ["6 in.", "12 in.", "2 in.", "18 in."],
  "IRC vent terminals extend at least 6 in. above the roof. 2 in. is allowed only where a panel or roof element covers the vent.", "IRC 2018/2021 P3103.1.1")
k("TV02", 6, "Under the IRC, a vent terminal may not be located less than what distance directly beneath an openable window?",
  ["4 ft", "3 ft", "10 ft", "2 ft"],
  "The IRC does not allow a vent terminal less than 4 ft directly beneath a door, openable window or air intake. 3 ft is the height above the opening for a terminal within 10 ft horizontally.", "IRC 2018/2021 P3103.5")
c("TV03", 6, "A vent terminal is 7 ft horizontally from an openable window. Consider only the rule for building openings; this is not a sidewall vent terminal. The top of the window is 6 ft 8 in. above grade. What is the lowest height above grade for the vent terminal?",
  ["9 ft 8 in.", "10 ft 8 in.", "7 ft 8 in.", "2 ft 8 in."],
  "Within 10 ft horizontally, the terminal must be at least 3 ft above the top of the opening: 6 ft 8 in. + 3 ft = 9 ft 8 in. Subtracting 4 ft (6 ft 8 in. - 4 ft = 2 ft 8 in.) uses the beneath-the-window rule.", "IRC 2018/2021 P3103.5")
k("TV04", 6, "A vent terminates through a sidewall. How far must it be from the lot line?",
  ["At least 10 ft", "At least 4 ft", "At least 3 ft", "At least 6 ft"],
  "A sidewall vent must be at least 10 ft from the lot line and at least 10 ft above the highest grade within 10 ft.", "IRC 2018/2021 P3103.1.4")
k("TV05", 6, "Where the 97.5% winter design temperature is 0 F or lower, what is the minimum size of a vent passing through the roof?",
  ["3 in.", "2 in.", "4 in.", "1-1/2 in."],
  "In cold climates vents through the roof or wall must be at least 3 in. to resist frost closure. The size increase is made at least 1 ft inside the thermal envelope.", "IRC 2018/2021 P3103.2")
k("TV06", 6, "Where must a dry vent connect to a horizontal drain pipe?",
  ["Above the centerline of the drain", "At the bottom of the drain", "Below the centerline of the drain", "Anywhere on the side of the drain"],
  "Dry vents connect above the centerline of a horizontal drain so waste does not flow into the vent and block it.", "IRC 2018/2021 P3104.3")
k("TV07", 6, "A dry vent must rise at least how far above the flood level rim of the highest trap it serves before it may turn horizontal?",
  ["6 in.", "2 in.", "12 in.", "4 in."],
  "A dry vent rises at least 6 in. above the flood level rim of the highest trap vented, so it cannot fill with waste if the drain backs up.", "IRC 2018/2021 P3104.4")
k("TV08", 6, "A crown vent is prohibited. The vent connection may not be within what distance of the trap weir?",
  ["Two pipe diameters", "One pipe diameter", "6 in.", "12 in."],
  "The vent may not connect within two pipe diameters of the trap weir. One pipe diameter is the limit on total fall in the fixture drain.", "IRC 2018/2021 P3105.3")
k("TV09", 6, "What is the maximum total fall in a fixture drain (trap arm) between the trap weir and the vent connection?",
  ["One pipe diameter", "Two pipe diameters", "1/2 in.", "The trap seal depth"],
  "Total fall in the fixture drain may not exceed one pipe diameter, so the vent opening stays above the trap weir. Two pipe diameters is the crown-vent distance.", "IRC 2018/2021 P3105.2")
k("TV10", 6, "What is the maximum distance from the trap to the vent for a 1-1/2 in. trap arm at 1/4 in. per ft?",
  ["6 ft", "5 ft", "8 ft", "12 ft"],
  "Table P3105.1 allows 6 ft for a 1-1/2 in. trap arm. 5 ft is for 1-1/4 in. and 8 ft is for 2 in.", "IRC 2018/2021 Table P3105.1")
c("TV11", 6, "A 2 in. trap arm at 1/4 in. per ft is run to its maximum allowed length. What is the total fall from the trap weir to the vent?",
  ["2 in.", "1 in.", "4 in.", "1-1/2 in."],
  "Maximum length for a 2 in. trap arm is 8 ft. Fall = 8 ft x 1/4 in. = 2 in., which equals one pipe diameter, the most allowed.", "IRC 2018/2021 Table P3105.1")
c("TV12", 6, "What is the minimum diameter of a vent serving a 3 in. drain? The vent is less than 40 ft long.",
  ["1-1/2 in.", "1-1/4 in.", "2 in.", "3 in."],
  "A vent must be at least half the diameter of the drain served and not less than 1-1/4 in.: 3 in. x 1/2 = 1-1/2 in.", "IRC 2018/2021 P3113.1")
c("TV13", 6, "A vent serves a 4 in. drain and has a developed length of 50 ft. What is the minimum vent size?",
  ["2-1/2 in.", "2 in.", "3 in.", "1-1/2 in."],
  "Half of 4 in. = 2 in. Because the vent is longer than 40 ft, it is increased one nominal size for its whole length: 2 in. to 2-1/2 in.", "IRC 2018/2021 P3113.1")
k("TV14", 6, "What is the maximum dfu load that may drain through a 2 in. wet vent?",
  ["4", "6", "1", "12"],
  "Table P3108.3 allows 4 dfu on a 2 in. wet vent. 6 dfu is for 2-1/2 in., and 6 is also the 2 in. horizontal branch drain limit, a common mix-up.", "IRC 2018/2021 Table P3108.3")
c("TV15", 6, "A horizontal wet vent receives a lavatory, a bathtub and a shower stall. What is the minimum wet vent size?",
  ["2-1/2 in.", "2 in.", "3 in.", "1-1/2 in."],
  "Load = 1 + 2 + 2 = 5 dfu. A 2 in. wet vent carries only 4 dfu; 2-1/2 in. carries 6 dfu.", "IRC 2018/2021 Table P3108.3")
k("TV16", 6, "A horizontal wet vent may serve fixtures within how many bathroom groups on the same floor level?",
  ["Two", "One", "Three", "Four"],
  "Horizontal wet venting may serve any combination of fixtures within two bathroom groups located on the same floor level.", "IRC 2018/2021 P3108.1")
k("TV17", 6, "Two fixtures on different levels share a common vent. If the upper fixture drain is 2 in., what is its maximum dfu load?",
  ["4", "1", "6", "3"],
  "Table P3107.3 allows 1 dfu on a 1-1/2 in., 4 dfu on a 2 in., and 6 dfu on a 2-1/2 to 3 in. upper fixture drain.", "IRC 2018/2021 Table P3107.3")
k("TV18", 6, "Which fixture may be vented with an island fixture vent?",
  ["A kitchen sink with a dishwasher and disposer", "A water closet", "A bathtub", "A shower"],
  "Island fixture venting is limited to sinks and lavatories; a kitchen sink with a dishwasher and disposer qualifies.", "IRC 2018/2021 P3112.1")
k("TV19", 6, "An individual or branch-type air admittance valve must be installed at least how far above the horizontal branch drain or fixture drain it vents?",
  ["4 in.", "6 in.", "2 in.", "12 in."],
  "Individual and branch AAVs sit at least 4 in. above the drain they vent. 6 in. is the rule for stack-type AAVs above the highest flood rim and for clearance above attic insulation.", "IRC 2018/2021 P3114.4")

# ───────────────────────── 7 TRAPS (CH.32) ─────────────────────────
k("TT01", 7, "What are the minimum and maximum depths of a fixture trap seal?",
  ["2 in. minimum, 4 in. maximum", "1 in. minimum, 3 in. maximum", "2 in. minimum, 6 in. maximum", "3 in. minimum, 5 in. maximum"],
  "Each fixture trap must have a liquid seal of not less than 2 in. and not more than 4 in.", "IRC 2018/2021 P3201.2")
k("TT02", 7, "Which trap is prohibited?",
  ["S trap", "P trap", "Trap that is part of a water closet", "Tubular P trap with a slip joint at the outlet"],
  "S traps, bell traps, drum traps and traps with moving parts are prohibited. Slip joints are allowed at the trap inlet, outlet or within the trap seal.", "IRC 2018/2021 P3201.5")
k("TT03", 7, "What does the IRC say about building traps (a trap in the building drain)?",
  ["They are prohibited", "They are required on every building drain", "They are allowed only with a fresh-air inlet", "They are required where the sewer is plastic"],
  "The IRC prohibits building traps. Each fixture is trapped and vented individually instead.", "IRC 2018/2021 P3201.4")
k("TT04", 7, "What is the maximum vertical distance from a fixture outlet to the trap weir?",
  ["24 in.", "30 in.", "18 in.", "12 in."],
  "The vertical distance from the fixture outlet to the trap weir may not exceed 24 in. 30 in. is the horizontal limit.", "IRC 2018/2021 P3201.6")
k("TT05", 7, "What is the maximum horizontal distance from the centerline of a fixture outlet to the centerline of the trap inlet?",
  ["30 in.", "24 in.", "36 in.", "48 in."],
  "The horizontal distance may not exceed 30 in. 24 in. is the vertical limit to the trap weir.", "IRC 2018/2021 P3201.6")
k("TT06", 7, "Which fixtures may share one trap?",
  ["Three adjacent lavatories in the same room", "A lavatory and a bathtub", "A kitchen sink and a laundry tub", "Two water closets"],
  "One trap may serve two or three like fixtures (kitchen sinks, laundry tubs or lavatories) that are next to each other in the same room. Unlike fixtures need separate traps.", "IRC 2018/2021 P3201.6")
k("TT07", 7, "Three adjacent like fixtures share one trap. Where must the trap be located?",
  ["At the center fixture", "At the fixture farthest from the stack", "At the fixture nearest the stack", "Anywhere, if the outlets are within 30 in."],
  "When one trap serves three fixtures, it must be at the center fixture, and the outlets may be no more than 30 in. apart.", "IRC 2018/2021 P3201.6")
k("TT08", 7, "What is the minimum trap size for a clothes washer standpipe?",
  ["2 in.", "1-1/2 in.", "1-1/4 in.", "3 in."],
  "A clothes washer standpipe needs a 2 in. trap. 1-1/2 in. is the minimum for a laundry tub.", "IRC 2018/2021 Table P3201.7")
k("TT09", 7, "What is the minimum trap size for a lavatory?",
  ["1-1/4 in.", "1-1/2 in.", "2 in.", "1 in."],
  "A lavatory trap is at least 1-1/4 in. A kitchen sink or bathtub needs 1-1/2 in.", "IRC 2018/2021 Table P3201.7")
k("TT10", 7, "Copper traps must be at least what gage?",
  ["No. 20 gage", "No. 16 gage", "No. 24 gage", "No. 12 gage"],
  "Copper traps must be not lighter than No. 20 gage. No. 16 gage is the steel shield plate thickness.", "IRC 2018/2021 P3201.1")
c("TT11", 7, "A shower has two shower heads at 2.5 gpm each and a body spray at 4 gpm, all able to run at once. What is the minimum trap size?",
  ["2 in.", "1-1/2 in.", "3 in.", "4 in."],
  "Total flow = 2.5 + 2.5 + 4 = 9 gpm. Over 5.7 gpm up to 12.3 gpm needs a 2 in. trap; 1-1/2 in. is only for 5.7 gpm or less.", "IRC 2018/2021 Table P3201.7")
c("TT12", 7, "A shower system has a total flow rate of 14 gpm. What is the minimum trap size?",
  ["3 in.", "2 in.", "4 in.", "1-1/2 in."],
  "14 gpm is over 12.3 gpm and up to 25.8 gpm, so a 3 in. trap is required. 2 in. covers only over 5.7 up to 12.3 gpm.", "IRC 2018/2021 Table P3201.7")
c("TT13", 7, "A fixture outlet is 34 in. above the floor. The trap weir is 8 in. above the floor. By how much does the vertical distance exceed the code limit?",
  ["2 in.", "It does not exceed it; the limit is 30 in.", "8 in.", "4 in."],
  "Vertical distance = 34 - 8 = 26 in. The limit is 24 in., so it is 2 in. too long. 30 in. is the horizontal limit, not the vertical one.", "IRC 2018/2021 P3201.6")

# ───────────────────────── 8 FUEL GAS (CH.24) ─────────────────────────
k("TFG01", 8, "Using the standard method, how much room volume is required for indoor combustion air?",
  ["50 cu ft per 1,000 Btu/h", "40 cu ft per 1,000 Btu/h", "100 cu ft per 1,000 Btu/h", "20 cu ft per 1,000 Btu/h"],
  "The standard method requires at least 50 cu ft of space for each 1,000 Btu/h of appliance input.", "IRC 2018/2021 G2407.5.1")
k("TFG02", 8, "When may the standard method (50 cu ft per 1,000 Btu/h) NOT be used for indoor combustion air?",
  ["When the known air infiltration rate is less than 0.40 air changes per hour", "When the house has a basement", "When more than one appliance is in the room", "When the appliance input is over 100,000 Btu/h"],
  "If the air infiltration rate is known to be less than 0.40 ACH, the known-air-infiltration-rate method must be used instead.", "IRC 2018/2021 G2407.5.1")
c("TFG03", 8, "A room holds a 40,000 Btu/h water heater and a 60,000 Btu/h furnace. Using the standard method, what room volume is required?",
  ["5,000 cu ft", "2,000 cu ft", "10,000 cu ft", "3,000 cu ft"],
  "Total input = 40,000 + 60,000 = 100,000 Btu/h. Volume = 100,000 / 1,000 x 50 cu ft = 5,000 cu ft.", "IRC 2018/2021 G2407.5.1")
c("TFG04", 8, "A room is 15 ft x 20 ft with an 8 ft ceiling. Using the standard method, what is the maximum total appliance input this room alone can supply with combustion air?",
  ["48,000 Btu/h", "120,000 Btu/h", "24,000 Btu/h", "60,000 Btu/h"],
  "Volume = 15 x 20 x 8 = 2,400 cu ft. Input = 2,400 / 50 x 1,000 = 48,000 Btu/h.", "IRC 2018/2021 G2407.5.1")
c("TFG05", 8, "Two rooms on the same story are combined with two openings to supply 90,000 Btu/h of appliances. What is the minimum free area of each opening?",
  ["100 sq in.", "90 sq in.", "22.5 sq in.", "45 sq in."],
  "Each opening needs 1 sq in. per 1,000 Btu/h: 90,000 / 1,000 = 90 sq in. But the minimum is 100 sq in., so 100 sq in. governs.", "IRC 2018/2021 G2407.5.3.1")
k("TFG06", 8, "When two openings combine spaces on the same story for combustion air, where must they be located?",
  ["One within 12 in. of the top and one within 12 in. of the bottom", "Both within 12 in. of the ceiling", "One within 6 in. of the top and one within 6 in. of the bottom", "One within 18 in. of the top and one within 18 in. of the bottom"],
  "One opening starts within 12 in. of the top of the enclosure and the other within 12 in. of the bottom.", "IRC 2018/2021 G2407.5.3.1")
c("TFG07", 8, "Appliances totaling 120,000 Btu/h get combustion air through two openings that connect directly to the outdoors. What is the minimum free area of each opening?",
  ["30 sq in.", "60 sq in.", "120 sq in.", "100 sq in."],
  "Openings direct to outdoors need 1 sq in. per 4,000 Btu/h: 120,000 / 4,000 = 30 sq in. 60 sq in. uses the horizontal-duct ratio (1 per 2,000).", "IRC 2018/2021 G2407.6.1")
k("TFG08", 8, "What is the minimum burial depth for underground gas piping below grade? Do not consider exceptions.",
  ["12 in.", "8 in.", "18 in.", "6 in."],
  "Underground gas piping must have at least 12 in. of cover. 8 in. is allowed only for approved individual lines to outdoor lights or grills.", "IRC 2018/2021 G2415.12")
k("TFG09", 8, "Where approved, an individual gas line to an outdoor grill may be buried at least how deep?",
  ["8 in.", "12 in.", "6 in.", "4 in."],
  "Individual outside lines to lights, grills or other appliances may be buried at least 8 in. where approved; other gas piping needs 12 in.", "IRC 2018/2021 G2415.12.1")
k("TFG10", 8, "Which gas may NOT be used to pressure test gas piping?",
  ["Oxygen", "Air", "Nitrogen", "Carbon dioxide"],
  "The test medium may be air, nitrogen, carbon dioxide or an inert gas. Oxygen is never allowed because it is a fire and explosion hazard.", "IRC 2018/2021 G2417.2")
c("TFG11", 8, "Gas piping has a maximum working pressure of 0.5 psig. What is the minimum test pressure?",
  ["3 psig", "0.75 psig", "1.5 psig", "5 psig"],
  "1.5 x 0.5 psig = 0.75 psig, but the test pressure may never be less than 3 psig, so 3 psig governs.", "IRC 2018/2021 G2417.4.1")
c("TFG12", 8, "Gas piping has a maximum working pressure of 5 psig. What is the minimum test pressure?",
  ["7.5 psig", "5 psig", "3 psig", "10 psig"],
  "Test pressure = 1.5 x 5 psig = 7.5 psig, which is more than the 3 psig minimum.", "IRC 2018/2021 G2417.4.1")
k("TFG13", 8, "Under the IRC, what is the minimum duration of a pressure test on gas piping?",
  ["10 minutes", "15 minutes", "30 minutes", "24 hours"],
  "The IRC requires the test pressure to be held at least 10 minutes. 15 minutes is the plumbing DWV and water test time, a common mix-up.", "IRC 2018/2021 G2417.4.2")
k("TFG14", 8, "Where must a sediment trap be installed on a gas appliance supply?",
  ["Downstream of the appliance shutoff valve, as close to the inlet as practical", "Upstream of the appliance shutoff valve", "At the gas meter outlet", "At the highest point of the piping"],
  "The sediment trap goes downstream of the appliance shutoff valve, as close to the appliance inlet as practical, made with a tee and a capped nipple in the bottom opening.", "IRC 2018/2021 G2419.4")
k("TFG15", 8, "An appliance shutoff valve must be in the same room as the appliance and within what distance of it?",
  ["6 ft", "10 ft", "3 ft", "4 ft"],
  "The shutoff valve must be in the same room, within 6 ft of the appliance, and upstream of the union or connector.", "IRC 2018/2021 G2420.5.1")
k("TFG16", 8, "What is the maximum overall length of a gas appliance connector?",
  ["6 ft", "3 ft", "10 ft", "4 ft"],
  "A gas appliance connector may not be longer than 6 ft, and only one connector is allowed per appliance.", "IRC 2018/2021 G2422.1.2.1")
c("TFG17", 8, "A 3/4 in. steel gas pipe runs 48 ft horizontally. It has a support at each end and supports at the maximum spacing between. How many supports are needed in total?",
  ["7", "6", "9", "5"],
  "Steel pipe 3/4 in. is supported every 8 ft: 48 / 8 = 6 spaces, and 6 spaces need 7 supports. Using the 1/2 in. spacing of 6 ft gives 9.", "IRC 2018/2021 Table G2424.1")

# ───────────────────────── 9 TEXAS LAW ─────────────────────────
k("TL01", 9, "Who may do plumbing without a Texas plumbing license?",
  ["A property owner working on his or her own homestead", "A handyman doing jobs under $1,000", "A helper working without supervision", "A contractor who hires a licensed inspector"],
  "The Plumbing License Law does not require a license for a property owner who does plumbing in his or her own homestead.", "Tex. Occ. Code 1301.051")
k("TL02", 9, "How many hours of continuing professional education are needed each year to renew a plumbing license?",
  ["6", "8", "4", "12"],
  "A license holder must complete at least 6 hours of continuing professional education each year to renew.", "Tex. Occ. Code 1301.404")
k("TL03", 9, "Of the required continuing education hours, 3 must cover which topics?",
  ["Health protection, energy conservation and water conservation", "Business law and lien rights", "Fall protection and trenching safety", "Backflow assembly testing"],
  "At least 3 of the 6 hours must be in health protection, energy conservation and water conservation.", "Tex. Occ. Code 1301.404")
c("TL04", 9, "Assume the renewal fee for a license is $100. The license expired 60 days ago. What is the renewal fee?",
  ["$150", "$200", "$100", "$125"],
  "Expired 90 days or less: 1-1/2 x renewal fee = 1.5 x $100 = $150. Twice the fee applies only after more than 90 days.", "Tex. Occ. Code 1301.403")
c("TL05", 9, "Assume the renewal fee for a license is $100. The license expired 6 months ago. What is the renewal fee?",
  ["$200", "$150", "$300", "$100"],
  "Expired more than 90 days but less than 2 years: 2 x renewal fee = 2 x $100 = $200.", "Tex. Occ. Code 1301.403")
k("TL06", 9, "Doing plumbing without the required license, or employing an unlicensed person to do licensed work, is what kind of offense?",
  ["Class C misdemeanor", "Class A misdemeanor", "State jail felony", "Civil violation only"],
  "These violations are a Class C misdemeanor. A water-district or municipal plumbing inspector may issue a citation for them.", "Tex. Occ. Code 1301.508; 1301.502")
k("TL07", 9, "What is the maximum administrative penalty for a violation of the Plumbing License Law?",
  ["$5,000 per violation, with each day a separate violation", "$1,000 per violation", "$5,000 total for all days", "$500 per day"],
  "The administrative penalty may be up to $5,000 per violation, and each day a violation continues is a separate violation.", "Tex. Occ. Code 1301.702")
k("TL08", 9, "A Texas municipality with more than how many inhabitants must regulate plumbing by ordinance?",
  ["5,000", "10,000", "1,000", "50,000"],
  "A municipality with more than 5,000 inhabitants shall regulate plumbing within its limits by ordinance.", "Tex. Occ. Code 1301.551")
k("TL09", 9, "A company advertises plumbing services to the public. Whose services must it secure?",
  ["A responsible master plumber", "A journeyman plumber", "A plumbing inspector", "A tradesman plumber-limited licensee"],
  "Anyone who advertises or offers to perform plumbing must secure the services of a responsible master plumber.", "Tex. Occ. Code 1301.351")
