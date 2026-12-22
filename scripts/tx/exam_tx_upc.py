# -*- coding: utf-8 -*-
"""Texas Journeyman Plumber (TSBPE) written-exam practice bank, UPC path (2018 Uniform Plumbing Code; English master).

Original questions written by ConstructionExam.org from public information; not actual or recalled exam items.
Fields: id, p (k/c), t (area 1-9), q, o (option 0 correct; pages shuffle), e, r, v.
Code values read 2026-12-14 in IAPMO's free read-only 2018 UPC and checked in the 2021 UPC (proposed in Texas Aug 2026);
values that differ between the editions are not tested. Texas law: TSBPE copy of Occupations Code ch. 1301.
"""
Q = []
def k(id, t, q, o, e, r, v="v"):
    assert len(o) == 4 and len(set(o)) == 4, id
    Q.append(dict(id=id, p="k", t=t, q=q, o=o, e=e, r=r, v=v))
def c(id, t, q, o, e, r, v="v"):
    assert len(o) == 4 and len(set(o)) == 4, id
    Q.append(dict(id=id, p="c", t=t, q=q, o=o, e=e, r=r, v=v))

# ───────────── 1 DEFINITIONS AND GENERAL REGULATIONS (UPC ch.3) ─────────────
k("UG01", 1, "Cast iron hub-and-spigot (lead and oakum) pipe runs horizontally in standard 5 ft lengths. What is the maximum hanger spacing?",
  ["5 ft", "4 ft", "10 ft", "15 ft"],
  "Hub cast iron is supported every 5 ft horizontally (10 ft only where 10 ft lengths are used). 15 ft is the maximum vertical spacing.", "UPC 2018/2021 Table 313.3")
k("UG02", 1, "What is the maximum horizontal support spacing for 1 in. copper tube?",
  ["6 ft", "10 ft", "4 ft", "8 ft"],
  "Copper 1-1/2 in. and smaller is supported every 6 ft horizontally; 2 in. and larger every 10 ft.", "UPC 2018/2021 Table 313.3")
c("UG03", 1, "A horizontal run of 2 in. copper is 60 ft long. Hangers go at the start, the end, and at the maximum spacing between. How many hangers are needed?",
  ["7", "6", "11", "5"],
  "Copper 2 in. and larger: 10 ft spacing. 60 ft / 10 ft = 6 spaces. 6 spaces + 1 = 7 hangers. (11 would come from using the 6 ft spacing for small copper.)", "UPC 2018/2021 Table 313.3")
k("UG04", 1, "What is the maximum horizontal support spacing for Schedule 40 PVC or ABS DWV pipe of any size?",
  ["4 ft", "3 ft", "6 ft", "10 ft"],
  "Plastic DWV (PVC and ABS) is supported every 4 ft horizontally for all sizes, with provision for expansion every 30 ft.", "UPC 2018/2021 Table 313.3")
c("UG05", 1, "A horizontal run of 3/4 in. PEX is 16 ft long. Supports go at both ends and at the maximum spacing between. How many supports are needed?",
  ["7", "5", "6", "9"],
  "PEX 1 in. and smaller: 32 in. spacing. 16 ft x 12 = 192 in. 192 / 32 = 6 spaces. 6 + 1 = 7 supports. (5 would come from the 4 ft spacing for larger PEX.)", "UPC 2018/2021 Table 313.3")
k("UG07", 1, "What is the minimum hanger rod diameter for a 4 in. pipe?",
  ["3/8 in.", "1/2 in.", "5/8 in.", "1/4 in."],
  "Pipe 1/2 in. to 4 in. uses a 3/8 in. rod; 5 in. to 8 in. uses 1/2 in.; 10 in. to 12 in. uses 5/8 in.", "UPC 2018/2021 Table 313.6")
k("UG08", 1, "A copper pipe passes through a hole in a wood stud. A steel nail plate is required when the pipe is within what distance of the edge of the stud?",
  ["1 in.", "1-1/4 in.", "1-1/2 in.", "2 in."],
  "The UPC requires the plate when plastic or copper pipe is within 1 in. of the framing edge. The IPC/IRC use 1-1/4 in.", "UPC 2018/2021 312.9")
k("UG09", 1, "Under the UPC, what is the minimum thickness of a steel nail plate protecting plastic or copper pipe?",
  ["No. 18 gauge (0.0478 in.)", "No. 16 gauge (0.0575 in.)", "No. 24 gauge", "1/8 in."],
  "The UPC minimum is No. 18 gauge (0.0478 in.). No. 16 gauge is the IPC/IRC value.", "UPC 2018/2021 312.9")
k("UG10", 1, "How far must a steel nail plate extend beyond the outside diameter of the pipe it protects?",
  ["1-1/2 in.", "1 in.", "2 in.", "1/2 in."],
  "The plate must extend at least 1-1/2 in. beyond the pipe's outside diameter. 1 in. is the edge distance that triggers the plate.", "UPC 2018/2021 312.9")
k("UG11", 1, "A building drain or sewer is made of a material not approved for use inside a building. How close to the building may it be installed?",
  ["No closer than 2 ft", "No closer than 1 ft", "No closer than 5 ft", "No closer than 10 ft"],
  "Such pipe may not be within 2 ft of the building, and it may not be less than 1 ft below grade.", "UPC 2018/2021 312.3")
k("UG12", 1, "A trench runs parallel to a footing. The trench must stay outside a line drawn from the bottom edge of the footing at what angle?",
  ["45 degrees", "30 degrees", "60 degrees", "90 degrees"],
  "A parallel trench must not cut into the soil inside a 45-degree line from the bottom edge of the footing.", "UPC 2018/2021 314.1")
c("UG13", 1, "A trench is 20 ft deep. A tunnel is used instead of an open trench for part of the run. What is the maximum tunnel length?",
  ["8 ft", "10 ft", "20 ft", "4 ft"],
  "Tunnel length is limited to half the trench depth, but never more than 8 ft. 20 ft / 2 = 10 ft, which is over the cap, so the limit is 8 ft.", "UPC 2018/2021 314.2")
k("UG14", 1, "What clear height must a tunnel have above the pipe?",
  ["2 ft", "1 ft", "3 ft", "6 in."],
  "A tunnel needs at least 2 ft of clear height above the pipe.", "UPC 2018/2021 314.2")
k("UG15", 1, "Thermoplastic building sewer pipe is installed in a trench. What is the minimum depth of granular bedding under the pipe?",
  ["4 in.", "2 in.", "6 in.", "12 in."],
  "Thermoplastic sewer needs at least 4 in. of granular bedding. Backfill is then compacted in 6 in. layers up to 12 in. above the pipe.", "UPC 2018/2021 314.4.1")
c("UG16", 1, "A system will be tested at 50 psi. What is the maximum range of the test gauge?",
  ["100 psi", "75 psi", "150 psi", "200 psi"],
  "Gauge range may not exceed twice the test pressure: 50 psi x 2 = 100 psi.", "UPC 2018/2021 318.5")
k("UG17", 1, "A test is run at 5 psi. What gauge increments are required?",
  ["0.10 psi or less", "1 psi or less", "2 psi or less", "0.5 psi or less"],
  "Tests of 10 psi or less need a gauge marked in 0.10 psi increments. Tests over 10 psi up to 100 psi use 1 psi increments.", "UPC 2018/2021 318.2-318.4")
c("UG18", 1, "A test is run at 150 psi. What is the largest gauge increment allowed?",
  ["3 psi", "5 psi", "6 psi", "10 psi"],
  "Over 100 psi, increments must be 2% of the test pressure or less: 150 psi x 0.02 = 3 psi.", "UPC 2018/2021 318.4")

# ───────────── 2 FIXTURES (UPC ch.4) ─────────────
k("UF01", 2, "What is the minimum distance from the center of a water closet to a side wall?",
  ["15 in.", "12 in.", "18 in.", "21 in."],
  "A water closet or bidet needs at least 15 in. from its center to any side wall or obstruction.", "UPC 2018/2021 402.5")
k("UF02", 2, "Under the UPC, what is the minimum clear space in front of a water closet?",
  ["24 in.", "21 in.", "18 in.", "30 in."],
  "The UPC requires 24 in. of clear space in front. 21 in. is the IPC/IRC value.", "UPC 2018/2021 402.5")
c("UF03", 2, "Two water closets are set side by side between two walls with no partitions. What is the minimum wall-to-wall width?",
  ["60 in.", "45 in.", "54 in.", "66 in."],
  "15 in. (wall to first center) + 30 in. (center to center) + 15 in. (second center to wall) = 60 in.", "UPC 2018/2021 402.5")
c("UF04", 2, "Three urinals are installed in a row between two side walls. What is the minimum wall-to-wall width?",
  ["72 in.", "60 in.", "84 in.", "90 in."],
  "12 in. (wall to first center) + 24 in. + 24 in. (centers) + 12 in. (last center to wall) = 72 in.", "UPC 2018/2021 402.5")
k("UF06", 2, "Under the UPC, what is the minimum interior floor area of a shower compartment? Do not consider exceptions.",
  ["1,024 sq in. and able to fit a 30 in. circle", "900 sq in. and able to fit a 30 in. circle", "1,024 sq in. and able to fit a 36 in. circle", "900 sq in. with no circle rule"],
  "The UPC requires 1,024 sq in. and room for a 30 in. circle, kept up to 70 in. above the drain. 900 sq in. is the IPC/IRC value.", "UPC 2018/2021 408.6")
c("UF07", 2, "A shower is 30 in. x 32 in. inside. How many more square inches of floor area does it need to meet the UPC? Do not consider exceptions.",
  ["64 sq in.", "None; it already meets the code", "124 sq in.", "36 sq in."],
  "30 x 32 = 960 sq in. 1,024 - 960 = 64 sq in. short. It would pass the IPC/IRC 900 sq in. rule, but not the UPC.", "UPC 2018/2021 408.6")
k("UF08", 2, "Under the UPC, how high must a shower pan liner turn up the walls?",
  ["At least 3 in. above the top of the dam or threshold", "At least 2 in. above the top of the dam or threshold", "At least 6 in. above the drain", "At least 1 in. above the finished floor"],
  "The UPC liner goes at least 3 in. above the dam or threshold. 2 in. is the IPC/IRC value.", "UPC 2018/2021 408.7")
k("UF09", 2, "What is the allowed height range of a shower dam or threshold, measured above the top of the drain?",
  ["2 in. to 9 in.", "1 in. to 6 in.", "3 in. to 9 in.", "2 in. to 12 in."],
  "The dam or threshold must be 2 in. to 9 in. above the top of the drain.", "UPC 2018/2021 408.5")
c("UF10", 2, "A shower receptor floor slopes to a drain 3 ft away. What is the greatest drop allowed over that distance?",
  ["1-1/2 in.", "3/8 in.", "3/4 in.", "3 in."],
  "Receptor floor slope is 1/8 in. to 1/2 in. per ft. Maximum: 3 ft x 1/2 in. = 1-1/2 in. (3/8 in. is the minimum.)", "UPC 2018/2021 408.5")
k("UF13", 2, "What is the maximum flow rate of a showerhead?",
  ["2.5 gpm at 80 psi", "2.2 gpm at 60 psi", "1.6 gpm at 60 psi", "2.5 gpm at 60 psi"],
  "Showerheads are limited to 2.5 gpm at 80 psi. 2.2 gpm at 60 psi is the sink and private lavatory faucet limit.", "UPC 2018/2021 408.2")
k("UF14", 2, "The limit stops on a pressure-balance or thermostatic shower valve must be set to a maximum of what temperature?",
  ["120 F", "110 F", "130 F", "140 F"],
  "Shower and tub-shower valve limit stops are set to 120 F maximum.", "UPC 2018 408.3 (2021: 408.3.2)")
k("UF15", 2, "What is the maximum hot water temperature delivered to a bidet?",
  ["110 F", "120 F", "100 F", "130 F"],
  "Bidet hot water is limited to 110 F, lower than the 120 F limit for showers, tubs and public lavatories.", "UPC 2018/2021 410.3")
k("UF16", 2, "What is the maximum flow rate of a lavatory faucet in a public restroom?",
  ["0.5 gpm at 60 psi", "2.2 gpm at 60 psi", "1.0 gpm at 60 psi", "0.25 gpm at 60 psi"],
  "Public lavatory faucets are limited to 0.5 gpm at 60 psi. Private lavatory faucets may use 2.2 gpm.", "UPC 2018/2021 407.2.1")
k("UF17", 2, "What is the maximum water use of a metering faucet?",
  ["0.25 gallon per cycle", "0.5 gallon per cycle", "1.0 gallon per cycle", "0.1 gallon per cycle"],
  "Metering faucets may use no more than 0.25 gallon per cycle.", "UPC 2018/2021 407.2.2")
c("UF18", 2, "An office has 6 water closets at the code maximum flush volume. Each is flushed 30 times a day. What is the maximum daily water use for flushing?",
  ["288 gallons", "180 gallons", "450 gallons", "540 gallons"],
  "Water closet maximum: 1.6 gpf. 6 x 30 = 180 flushes. 180 x 1.6 = 288 gallons.", "UPC 2018/2021 411.2")
k("UF19", 2, "Which of these rooms must have a floor drain?",
  ["A public toilet room with one water closet and one urinal", "A single-family home bathroom with two water closets", "A public toilet room with one water closet and one lavatory", "A private bedroom closet with a water heater"],
  "A floor drain is required in toilet rooms with 2 or more water closets, or a water closet plus a urinal. Dwelling units are excepted.", "UPC 2018/2021 418.3")
c("UF20", 2, "A building requires 4 drinking fountains. What is the greatest number that may be replaced by bottle filling stations?",
  ["2", "1", "3", "4"],
  "Bottle fillers may replace up to 50% of required drinking fountains: 4 x 0.50 = 2.", "UPC 2018/2021 415.2")
k("UF22", 2, "What is the minimum waste outlet size for a shower?",
  ["2 in.", "1-1/2 in.", "1-1/4 in.", "3 in."],
  "A shower waste outlet or tailpiece must be at least 2 in. A bathtub waste outlet is 1-1/2 in.", "UPC 2018/2021 408.4")
k("UF23", 2, "A nonwater urinal is installed. What must be connected upstream on the same drain line?",
  ["At least one fixture with a rating of 1 WSFU or more", "A trap primer", "A flushometer valve", "A second nonwater urinal"],
  "A nonwater urinal needs at least one water-using fixture of 1 WSFU or more upstream to keep the drain flushed.", "UPC 2018/2021 412.1.1")
# ───────────── 3 WATER HEATERS (UPC ch.5, 504.6, 608.4, 608.5) ─────────────
k("UW01", 3, "An unlisted water heater is installed. What is the minimum clearance to combustible construction at the sides and rear?",
  ["12 in.", "6 in.", "18 in.", "1 in."],
  "An unlisted water heater needs 12 in. clearance at the sides and rear.", "UPC 2018/2021 504.3.2")
k("UW02", 3, "Where may a shutoff valve be installed between a water heater and its relief valve?",
  ["Nowhere; no shutoff valve is allowed there", "Only if it is a full-port ball valve", "Only if it is locked open", "Only on heaters over 200,000 Btu/h"],
  "No shutoff valve may be placed between the relief valve and the water heater.", "UPC 2018/2021 504.6")
c("UW03", 3, "A water heater has an input of 75,000 Btu/h. Which temperature relief valve rating is acceptable?",
  ["80,000 Btu/h", "70,000 Btu/h", "60,000 Btu/h", "50,000 Btu/h"],
  "The relief valve Btu/h rating must be at least the heater input. Only 80,000 is at least 75,000.", "UPC 2018/2021 504.6")
c("UW04", 3, "A room holds a 40,000 Btu/h water heater and an 80,000 Btu/h furnace. Combustion air comes from one permanent opening to the outdoors. Ignore the vent connector area rule. What is the minimum free area of the opening?",
  ["40 sq in.", "30 sq in.", "60 sq in.", "120 sq in."],
  "Total input: 40,000 + 80,000 = 120,000 Btu/h. One opening needs 1 sq in. per 3,000 Btu/h: 120,000 / 3,000 = 40 sq in.", "UPC 2018/2021 506.4.2")
k("UW05", 3, "Where must a single permanent combustion air opening be located?",
  ["Within 12 in. of the top of the space", "Within 12 in. of the floor", "Within 6 in. of the appliance draft hood", "At the mid-height of the wall"],
  "The single opening must start within 12 in. of the top of the enclosure.", "UPC 2018/2021 506.4.2")
c("UW06", 3, "With one permanent combustion air opening, a water heater 22 in. in diameter is placed in a closet. Using the required clearances, and assuming the manufacturer requires no larger clearances, what is the minimum closet depth front to back?",
  ["29 in.", "24 in.", "34 in.", "28 in."],
  "Clearances are 1 in. at the back and 6 in. at the front: 1 + 22 + 6 = 29 in.", "UPC 2018/2021 506.4.2")
k("UW07", 3, "The free area of a wood louver is not known. What percentage of its gross area may be counted as free area?",
  ["25%", "50%", "75%", "100%"],
  "When the free area is unknown, wood louvers count as 25% and metal louvers as 75%.", "UPC 2018/2021 506.8")
c("UW08", 3, "A combustion air opening needs 40 sq in. of free area. It is covered by a metal louver with unknown free area. What is the minimum gross louver area?",
  ["About 53.4 sq in.", "40 sq in.", "160 sq in.", "30 sq in."],
  "Metal louvers count as 75% free area: 40 / 0.75 = 53.33, so round up to about 53.4 sq in. (160 sq in. would be for a wood louver at 25%.)", "UPC 2018/2021 506.8")
k("UW11", 3, "A water heater sits outdoors on the ground. How high must its level base be above grade?",
  ["3 in.", "1 in.", "6 in.", "18 in."],
  "A ground-supported water heater sits on a level base at least 3 in. above grade.", "UPC 2018/2021 507.4")
k("UW12", 3, "A water heater is installed in an attic where a leak would cause damage. What are the minimum pan depth and pan drain size?",
  ["1-1/2 in. deep, 3/4 in. drain", "1 in. deep, 3/4 in. drain", "2 in. deep, 1 in. drain", "1-1/2 in. deep, 1/2 in. drain"],
  "The pan must be at least 1-1/2 in. deep with a drain at least 3/4 in.", "UPC 2018/2021 507.5")
k("UW13", 3, "A gas water heater in a residential garage is not listed as flammable-vapor-ignition-resistant (FVIR). How high above the floor must its burners and ignition devices be?",
  ["At least 18 in.", "At least 12 in.", "At least 6 in.", "At least 24 in."],
  "In a residential garage, burners and ignition devices must be at least 18 in. above the floor unless the heater is FVIR listed.", "UPC 2018/2021 507.13")
k("UW14", 3, "What is the maximum pressure setting of a water heater pressure relief valve?",
  ["150 psi", "80 psi", "100 psi", "125 psi"],
  "Pressure relief valves are set at no more than 150 psi. 100 psi is the limit for a relief valve used instead of an expansion tank.", "UPC 2018/2021 608.4")
k("UW15", 3, "A T&P relief valve discharge pipe ends outside the building. Where must it terminate?",
  ["Not more than 2 ft and not less than 6 in. above grade, pointing down", "Not more than 6 in. above grade, pointing down", "At least 2 ft above grade, pointing sideways", "Into a trap below grade"],
  "The discharge terminates outside, between 6 in. and 2 ft above grade, pointing downward.", "UPC 2018/2021 608.5")
k("UW16", 3, "Which of these is allowed for a T&P relief valve discharge pipe?",
  ["Full size of the valve outlet, draining by gravity", "Ending in the water heater drain pan", "A trap to keep out sewer gas", "A threaded end for a hose"],
  "The pipe is full size and drains by gravity. It may not have a trap, a threaded end, or a valve, and it may not end in the water heater pan.", "UPC 2018/2021 608.5")

# ───────────── 4 WATER SUPPLY AND DISTRIBUTION (UPC ch.6) ─────────────
k("US01", 4, "Do not consider exceptions. What is the minimum residual water pressure required at the point of outlet discharge?",
  ["15 psi", "8 psi", "20 psi", "30 psi"],
  "The minimum residual pressure is 15 psi.", "UPC 2018/2021 608.1")
k("US02", 4, "Above what static water pressure must a pressure regulator be installed?",
  ["80 psi", "60 psi", "100 psi", "150 psi"],
  "Static pressure over 80 psi requires a regulator (with a strainer) that reduces pressure to 80 psi or less.", "UPC 2018/2021 608.2")
c("US03", 4, "A pressure regulator is set at 70 psi. What pressure is used for sizing the water piping downstream?",
  ["56 psi", "70 psi", "63 psi", "80 psi"],
  "Piping is sized on 80% of the reduced pressure: 70 x 0.80 = 56 psi.", "UPC 2018/2021 608.2")
k("US04", 4, "A relief valve is used instead of an expansion tank downstream of a pressure regulator. What is its maximum setting?",
  ["100 psi", "80 psi", "125 psi", "150 psi"],
  "A relief valve used in place of an expansion tank may be set at no more than 100 psi. 150 psi is the water heater relief valve limit.", "UPC 2018/2021 608.2")
c("US06", 4, "Static pressure at the meter is 60 psi. The highest fixture is 30 ft above the meter. Using the UPC elevation value, what static pressure remains at that fixture?",
  ["45 psi", "47 psi", "30 psi", "52 psi"],
  "The UPC uses 1/2 psi per ft: 30 ft x 0.5 = 15 psi lost. 60 - 15 = 45 psi. (47 psi would come from 0.433 psi per ft.)", "UPC 2018/2021 610.8")
c("US07", 4, "A fixture is 20 ft above the meter and needs 15 psi. Ignoring friction and using the UPC elevation value, what is the minimum pressure needed at the meter?",
  ["25 psi", "35 psi", "23.7 psi", "15 psi"],
  "Elevation loss: 20 ft x 1/2 psi = 10 psi. 15 + 10 = 25 psi.", "UPC 2018/2021 610.8")
k("US08", 4, "What is the minimum size of a building water supply pipe?",
  ["3/4 in.", "1/2 in.", "1 in.", "1-1/4 in."],
  "The building supply must be at least 3/4 in.", "UPC 2018/2021 610.8")
k("US09", 4, "What is the maximum flow velocity in copper hot water piping?",
  ["5 ft per second", "8 ft per second", "4 ft per second", "10 ft per second"],
  "Copper is limited to 8 ft/s for cold water and 5 ft/s for hot water.", "UPC 2018/2021 610.12.1")
c("US10", 4, "A private bathroom has a 1.6 gpf gravity-tank water closet, a lavatory, and a bathtub. What is the total WSFU load?",
  ["7.5 WSFU", "6.5 WSFU", "8.0 WSFU", "9.0 WSFU"],
  "Private use: water closet 2.5 + lavatory 1.0 + bathtub 4.0 = 7.5 WSFU.", "UPC 2018/2021 Table 610.3")
c("US11", 4, "A private home has a kitchen sink, a dishwasher, a clothes washer, and 2 hose bibbs. What is the total WSFU load?",
  ["10.5 WSFU", "12.0 WSFU", "9.5 WSFU", "8.0 WSFU"],
  "Kitchen sink 1.5 + dishwasher 1.5 + clothes washer 4.0 + hose bibbs (2.5 first + 1.0 second = 3.5) = 10.5 WSFU. (12.0 would count each bibb as 2.5.)", "UPC 2018/2021 Table 610.3")
c("US12", 4, "A public restroom has 4 gravity-tank water closets that use more than 1.6 gpf. What is their total WSFU load?",
  ["22 WSFU", "12 WSFU", "10 WSFU", "16 WSFU"],
  "Public use, over 1.6 gpf gravity tank: 5.5 WSFU each. 4 x 5.5 = 22 WSFU. (12 would use the private value of 3.0.)", "UPC 2018/2021 Table 610.3")
c("US13", 4, "A fixture group has a total load of 8 WSFU. What load is used when sizing the hot water piping alone?",
  ["6 WSFU", "4 WSFU", "8 WSFU", "2 WSFU"],
  "Separate hot and cold loads are each 3/4 of the total: 8 x 3/4 = 6 WSFU.", "UPC 2018/2021 Table 610.3")
c("US14", 4, "A restroom has 3 flushometer-valve water closets and 2 flushometer-valve urinals. Using the flushometer load table, what is the combined load?",
  ["125 fixture units", "160 fixture units", "110 fixture units", "105 fixture units"],
  "3 water closet valves = 90 FU. 2 urinal valves = 35 FU. 90 + 35 = 125. (160 would add 40 and 20 per valve without the table's reductions.)", "UPC 2018/2021 Table 610.10")
k("US16", 4, "An atmospheric vacuum breaker (ASSE 1001) is installed. How high must it be above the downstream piping and the flood-level rim?",
  ["At least 6 in.", "At least 12 in.", "At least 1 in.", "At least 18 in."],
  "An atmospheric vacuum breaker goes at least 6 in. above downstream piping and the flood rim. Pressure-type vacuum breakers need 12 in.", "UPC 2018/2021 Table 603.2")
k("US17", 4, "Which is true of an atmospheric vacuum breaker?",
  ["No shutoff valve may be installed downstream of it", "It protects against backpressure", "It may stay under pressure 24 hours a day", "It is approved for low hazard only"],
  "An atmospheric vacuum breaker protects against backsiphonage only, may not have a valve downstream, and may not be under pressure more than 12 hours in 24.", "UPC 2018/2021 Table 603.2")
k("US18", 4, "A pressure vacuum breaker (ASSE 1020) protects a lawn sprinkler system. How high must it be above the highest downstream piping?",
  ["At least 12 in.", "At least 6 in.", "At least 1 in.", "At least 24 in."],
  "Pressure vacuum breakers and spill-resistant vacuum breakers go at least 12 in. above downstream piping and the flood rim.", "UPC 2018/2021 Table 603.2")
k("US19", 4, "Which backflow device is limited to low-hazard connections?",
  ["Double check valve assembly (ASSE 1015)", "Reduced pressure principle assembly (ASSE 1013)", "Pressure vacuum breaker (ASSE 1020)", "Atmospheric vacuum breaker (ASSE 1001)"],
  "The double check assembly is approved for low hazard only. The others in the list may serve high hazard.", "UPC 2018/2021 Table 603.2")
k("US20", 4, "A high-hazard connection is subject to backpressure. Which device protects it?",
  ["Reduced pressure principle assembly", "Double check valve assembly", "Pressure vacuum breaker", "Atmospheric vacuum breaker"],
  "The RP assembly covers both high and low hazard, and both backsiphonage and backpressure. Vacuum breakers stop backsiphonage only; a double check is low hazard only.", "UPC 2018/2021 Table 603.2")
k("US22", 4, "A copper water system is tested with air. What are the minimum test pressure and time?",
  ["50 psi for 15 minutes", "5 psi for 15 minutes", "100 psi for 30 minutes", "10 psi for 15 minutes"],
  "An air test of water piping is at least 50 psi held for at least 15 minutes. 5 psi is the DWV air test.", "UPC 2018/2021 609.4")
k("US23", 4, "Water pipe and building sewer share one trench. Where must the water pipe be placed?",
  ["Bottom at least 12 in. above the top of the sewer, on a solid shelf at least 12 in. to the side", "Directly on top of the sewer pipe", "At least 6 in. above the sewer on the same bedding", "At the same depth, at least 6 in. to the side"],
  "The water pipe bottom must be at least 12 in. above the sewer top, on a solid shelf at least 12 in. horizontally from the sewer.", "UPC 2018/2021 609.2")
k("US26", 4, "A booster pump draws from a public main. What low-pressure cutoff is required on the pump inlet?",
  ["Within 5 ft of the inlet, set at 10 psi or more", "Within 10 ft of the inlet, set at 20 psi or more", "Within 5 ft of the inlet, set at 15 psi or more", "Within 2 ft of the inlet, set at 5 psi or more"],
  "The cutoff is installed on the inlet within 5 ft of the pump and set at not less than 10 psi.", "UPC 2018 609.8 (2021: 609.9)")
k("US27", 4, "A new potable water system is disinfected with 200 ppm chlorine. How long must the solution stand?",
  ["3 hours", "24 hours", "12 hours", "1 hour"],
  "The options are 50 ppm for 24 hours or 200 ppm for 3 hours.", "UPC 2018 609.9 (2021: 609.10)")
k("US28", 4, "A 3 in. hot water pipe is insulated. What is the minimum insulation thickness?",
  ["2 in.", "3 in.", "1 in.", "1-1/2 in."],
  "Insulation thickness equals the pipe diameter up to 2 in.; pipes 2 in. and larger need at least 2 in.", "UPC 2018 609.11.2 (2021: 609.12.2)")

# Part B (UPC path): areas 5 sanitary drainage, 6 vents, 7 traps, 8 fuel gas, 9 Texas law.
# Option 0 is always correct. Values only from upc_facts.md / law_facts.md.

# ───────────────────────── 5 SANITARY DRAINAGE ─────────────────────────
k("UD01", 5, "Under the UPC, how many drainage fixture units (DFU) does one lavatory in private use carry?",
  ["1.0 DFU", "2.0 DFU", "0.5 DFU", "1.5 DFU"],
  "A private lavatory is 1.0 DFU with a 1-1/4 in. minimum trap.", "UPC 2018/2021 Table 702.1")
k("UD02", 5, "Under the UPC, how many DFU does a clothes washer standpipe in private use carry?",
  ["3.0 DFU", "2.0 DFU", "4.0 DFU", "1.5 DFU"],
  "The UPC gives a private clothes washer standpipe 3.0 DFU with a 2 in. trap. The IPC uses 2 DFU, so do not mix the codes.", "UPC 2018/2021 Table 702.1")
k("UD03", 5, "A 1.6 gpf gravity-tank water closet is in public use. How many DFU does it carry under the UPC?",
  ["4.0 DFU", "3.0 DFU", "6.0 DFU", "5.0 DFU"],
  "The same water closet is 3.0 DFU in private use, 4.0 in public use and 6.0 in assembly use.", "UPC 2018/2021 Table 702.1")
k("UD04", 5, "Three or more clothes washers are installed in a battery (group). How many DFU does each washer count for?",
  ["6 DFU each", "3 DFU each", "4 DFU each", "2 DFU each"],
  "A table note raises clothes washers in a battery of 3 or more to 6 DFU each, because they often drain at the same time.", "UPC 2018/2021 Table 702.1")
c("UD05", 5, "A private bathroom has one 1.6 gpf gravity-tank water closet, one lavatory and one bathtub. What is the total DFU load?",
  ["6 DFU", "5 DFU", "7 DFU", "4 DFU"],
  "Water closet 3.0 + lavatory 1.0 + bathtub 2.0 = 6 DFU (private use values).", "UPC 2018/2021 Table 702.1")
c("UD06", 5, "A house (private use) has 2 bathrooms, each with a 1.6 gpf gravity-tank water closet, a lavatory and a bathtub. It also has a kitchen sink, a dishwasher and a clothes washer standpipe. What is the total DFU load?",
  ["19 DFU", "17 DFU", "18 DFU", "21 DFU"],
  "Each bathroom: 3.0 + 1.0 + 2.0 = 6, so 2 x 6 = 12. Kitchen sink 2.0 + dishwasher 2.0 + washer 3.0 = 7. Total 12 + 7 = 19 DFU.", "UPC 2018/2021 Table 702.1")
c("UD07", 5, "A horizontal drainage branch carries 19 DFU. What is the smallest pipe size allowed by Table 703.2? Do not consider table notes.",
  ["3 in.", "2 in.", "4 in.", "1-1/2 in."],
  "A 2 in. horizontal pipe carries only 8 DFU, so it is too small. A 3 in. horizontal pipe carries up to 35 DFU, so 3 in. is the minimum.", "UPC 2018/2021 Table 703.2")
c("UD08", 5, "A vertical drainage stack carries 50 DFU. What is the smallest stack size allowed by Table 703.2? Do not consider table notes.",
  ["4 in.", "3 in.", "5 in.", "2 in."],
  "A 3 in. vertical pipe carries up to 48 DFU, and 50 is more than 48. The next size, 4 in., carries up to 256 DFU.", "UPC 2018/2021 Table 703.2")
k("UD09", 5, "Under Table 703.2, what is the maximum developed length of a 3 in. vertical drainage pipe?",
  ["212 ft", "85 ft", "300 ft", "120 ft"],
  "The table limits 3 in. vertical drainage pipe to 212 ft. 85 ft is the 2 in. value and 300 ft is the 4 in. value.", "UPC 2018/2021 Table 703.2")
k("UD10", 5, "What is the maximum DFU load on a 2 in. horizontal drainage pipe under Table 703.2?",
  ["8 DFU", "16 DFU", "6 DFU", "24 DFU"],
  "A 2 in. pipe carries 8 DFU when horizontal and 16 DFU when vertical.", "UPC 2018/2021 Table 703.2")
k("UD11", 5, "What is the maximum DFU load on a 1-1/2 in. horizontal drainage pipe under Table 703.2? Do not consider table notes.",
  ["1 DFU", "2 DFU", "3 DFU", "8 DFU"],
  "A 1-1/2 in. horizontal pipe carries only 1 DFU; the same size vertical carries 2 DFU.", "UPC 2018/2021 Table 703.2")
c("UD12", 5, "An appliance discharges intermittently at 10 gpm into the drainage system. How many DFU is it?",
  ["2 DFU", "1 DFU", "4 DFU", "20 DFU"],
  "Intermittent flow over 7.5 gpm up to 15 gpm counts as 2 DFU. 20 DFU would be wrong because 2 DFU per gpm applies to continuous flow, not intermittent flow.", "UPC 2018 Table 702.2(2) (2021: Table 702.2)")
c("UD13", 5, "A cooling unit discharges continuously at 4 gpm into the drainage system. How many DFU must be counted?",
  ["8 DFU", "4 DFU", "2 DFU", "16 DFU"],
  "Continuous flow counts 2 DFU for each gpm: 4 gpm x 2 = 8 DFU.", "UPC 2018/2021 702.3")
c("UD14", 5, "A sewage ejector pump discharges 25 gpm into a building drain. How many DFU does the ejector add?",
  ["50 DFU", "25 DFU", "12.5 DFU", "100 DFU"],
  "Ejector discharge counts 2 DFU per gpm: 25 gpm x 2 = 50 DFU.", "UPC 2018/2021 710.5")
k("UD15", 5, "What is the minimum capacity of a sewage ejector pump?",
  ["20 gpm", "10 gpm", "15 gpm", "30 gpm"],
  "Sewage ejectors must deliver at least 20 gpm.", "UPC 2018/2021 710.3")
k("UD16", 5, "A sewage ejector serves a single dwelling unit. What is the minimum size of its discharge pipe?",
  ["2 in.", "1-1/2 in.", "3 in.", "1-1/4 in."],
  "In a single dwelling the pump must pass a 1-1/2 in. solid and discharge through at least 2 in. pipe. Other occupancies need a 2 in. solid and a 3 in. discharge.", "UPC 2018/2021 710.3")
k("UD17", 5, "What is the standard minimum slope for a 3 in. horizontal drainage pipe?",
  ["1/4 in. per ft (2%)", "1/8 in. per ft (1%)", "1/16 in. per ft", "1/2 in. per ft"],
  "Horizontal drains slope at least 1/4 in. per ft. Only 4 in. and larger pipe may use 1/8 in. per ft, and only with AHJ approval.", "UPC 2018/2021 708.1")
c("UD18", 5, "A 3 in. horizontal drain is 40 ft long at the minimum slope. How much must it fall from end to end?",
  ["10 in.", "5 in.", "20 in.", "40 in."],
  "Minimum slope is 1/4 in. per ft. 40 ft x 1/4 in. = 10 in.", "UPC 2018/2021 708.1")
c("UD19", 5, "A 4 in. building sewer is 80 ft long and the AHJ has approved the reduced slope of 1/8 in. per ft. What is the total fall?",
  ["10 in.", "20 in.", "5 in.", "8 in."],
  "80 ft x 1/8 in. = 10 in. At the normal 1/4 in. per ft it would be 20 in.", "UPC 2018/2021 718.1")
k("UD20", 5, "What is the minimum cleanout size for a 3 in. drainage pipe?",
  ["2-1/2 in.", "3-1/2 in.", "1-1/2 in.", "3 in."],
  "Table 707.1 sets a 2-1/2 in. cleanout for 3 in. pipe. Pipe 4 in. and larger needs a 3-1/2 in. cleanout.", "UPC 2018/2021 Table 707.1")
c("UD21", 5, "A horizontal drain has three bends: 45 degrees, 45 degrees and 60 degrees. Is an extra cleanout needed for the changes in direction?",
  ["Yes, the total is 150 degrees, which is over 135 degrees", "No, no single bend is over 90 degrees", "No, the total must be over 180 degrees", "Yes, any run with three bends needs one"],
  "Add the bends: 45 + 45 + 60 = 150 degrees. An aggregate change of direction over 135 degrees requires an extra cleanout.", "UPC 2018/2021 707.4")
k("UD24", 5, "A DWV system is tested with water. What is the minimum head, and how long must it hold?",
  ["10 ft of head for 15 minutes", "5 ft of head for 15 minutes", "10 ft of head for 30 minutes", "20 ft of head for 15 minutes"],
  "Fill the system to at least 10 ft of head and hold it at least 15 minutes without leaks.", "UPC 2018/2021 712.2")
k("UD25", 5, "A metal DWV system is tested with air. What pressure must it hold, and for how long?",
  ["5 psi (or 10 in. of mercury) for 15 minutes", "10 psi for 15 minutes", "5 psi for 30 minutes", "50 psi for 15 minutes"],
  "The DWV air test is 5 psi or 10 in. of mercury for 15 minutes. Do not air test plastic DWV pipe.", "UPC 2018/2021 712.3; 712.1")
c("UD26", 5, "During a DWV water test, the top of the water is 10 ft above a test gauge at the base. Using 0.433 psi per ft, what does the gauge read?",
  ["4.33 psi", "5 psi", "10 psi", "0.43 psi"],
  "10 ft x 0.433 psi per ft = 4.33 psi. The 10 ft head is the minimum water test; 5 psi is the air test value.", "UPC 2018/2021 712.2")
k("UD27", 5, "In a multistory building (not a single-family dwelling), no drain connections may be made within what distance of a soil stack base change of direction, because of suds pressure?",
  ["8 ft", "4 ft", "10 ft", "2 ft"],
  "Suds relief rules keep branch connections out of the first 8 ft from the base change of direction of the stack.", "UPC 2018/2021 711.1")
k("UD28", 5, "A public sewer is considered available to a building when it is within what distance?",
  ["200 ft", "100 ft", "300 ft", "500 ft"],
  "When a public sewer is within 200 ft, the building must normally connect to it.", "UPC 2018/2021 713.4")

# ───────────────────────── 6 VENTS ─────────────────────────
k("UV01", 6, "The vent system must keep pressure changes at fixture traps within what limit?",
  ["1 in. of water column", "2 in. of water column", "4 in. of water column", "1 psi"],
  "Vents protect trap seals by keeping the pressure difference within 1 in. of water column.", "UPC 2018/2021 901.3")
k("UV02", 6, "What is the minimum diameter of any vent pipe under the UPC?",
  ["1-1/4 in., and at least half the drain it serves", "1-1/2 in., and at least the full drain size", "1 in., and at least one-third of the drain", "2 in. in all cases"],
  "A vent must be at least 1-1/4 in. and at least half the diameter of the drain it serves.", "UPC 2018/2021 904.1")
c("UV03", 6, "Using only the half-diameter rule, what is the minimum vent size for a 4 in. drain?",
  ["2 in.", "1-1/4 in.", "1-1/2 in.", "4 in."],
  "Half of 4 in. is 2 in., which is also more than the 1-1/4 in. minimum.", "UPC 2018/2021 904.1")
c("UV04", 6, "A 1-1/2 in. vent is the smallest size the code allows for the drain it serves. Table 703.2 permits 60 ft of length for this vent. What is the maximum horizontal length?",
  ["20 ft", "30 ft", "60 ft", "15 ft"],
  "When a vent is the minimum size, its horizontal part may be at most one-third of the permitted length: 60 ft / 3 = 20 ft.", "UPC 2018/2021 904.2; Table 703.2")
k("UV05", 6, "Under the vent columns of Table 703.2, how many fixture units may a 2 in. vent serve?",
  ["24", "8", "84", "16"],
  "A 2 in. vent serves up to 24 units; 1-1/2 in. serves 8 and 3 in. serves 84.", "UPC 2018/2021 Table 703.2")
c("UV06", 6, "A vent serves 30 fixture units and is within the length limits. Using only the vent columns of Table 703.2, what is the smallest vent size?",
  ["3 in.", "2 in.", "1-1/2 in.", "4 in."],
  "A 2 in. vent carries only 24 units, and 30 is more than 24. A 3 in. vent carries up to 84 units.", "UPC 2018/2021 Table 703.2")
k("UV07", 6, "Before a vent turns horizontal, how high must it rise above the flood level rim of the fixture it serves?",
  ["At least 6 in.", "At least 3 in.", "At least 12 in.", "At least 42 in."],
  "Vents must rise at least 6 in. above the fixture flood rim before offsetting horizontally.", "UPC 2018/2021 905.3")
k("UV08", 6, "How far must a vent pipe extend above the roof?",
  ["At least 6 in.", "At least 12 in.", "At least 3 in.", "At least 7 ft"],
  "Vent terminals extend at least 6 in. above the roof and at least 1 ft from a vertical surface. 7 ft applies only to roofs used for assembly or parking.", "UPC 2018/2021 906.1")
k("UV09", 6, "A vent terminal is near an openable window. Under the UPC, where may it end?",
  ["At least 10 ft away, or at least 3 ft above the window", "At least 4 ft away, or at least 2 ft above the window", "At least 6 ft away, or at least 1 ft above the window", "At least 3 ft away, or at least 10 ft above the window"],
  "The UPC requires 10 ft of horizontal distance or 3 ft above any openable window, door or air intake.", "UPC 2018/2021 906.2")
k("UV10", 6, "What is the minimum distance from a vent terminal to a property (lot) line?",
  ["3 ft", "10 ft", "1 ft", "6 ft"],
  "Vent terminals must be at least 3 ft from a lot line.", "UPC 2018/2021 906.2")
k("UV11", 6, "A roof is used as a sun deck for gatherings. Vents within 10 ft of the area in use must extend how high above the roof?",
  ["At least 7 ft", "At least 6 in.", "At least 3 ft", "At least 10 ft"],
  "On roofs used for assembly, parking or similar uses, vents within 10 ft must extend at least 7 ft above the roof.", "UPC 2018/2021 906.3")
c("UV12", 6, "For frost protection, a 1-1/2 in. vent is increased to 2 in. The increase is made at the minimum distance below the roof, and the vent ends at the minimum height above the roof. Ignoring roof thickness, how long is the 2 in. section?",
  ["22 in.", "10 in.", "12 in.", "18 in."],
  "The increase is made at least 1 ft (12 in.) below the roof and the terminal is at least 10 in. above it: 12 + 10 = 22 in.", "UPC 2018/2021 906.7")
k("UV13", 6, "In a building of 10 or more stories, drainage stacks need relief vent connections at what interval?",
  ["Every fifth floor", "Every floor", "Every third floor", "Every tenth floor"],
  "Stacks in buildings of 10 or more stories need a relief vent connection every fifth floor.", "UPC 2018/2021 907.1")
k("UV14", 6, "A yoke vent connects to the vent stack at least how high above the floor?",
  ["42 in.", "6 in.", "24 in.", "60 in."],
  "The yoke vent connection must be at least 42 in. above the floor level.", "UPC 2018/2021 907.2")
k("UV15", 6, "A vertical wet vent may serve at most how many fixtures, all on the same story?",
  ["4", "2", "6", "8"],
  "A vertical wet vent may serve up to 4 fixtures on the same floor, with a wet vent developed length of no more than 6 ft.", "UPC 2018/2021 908.1")

# ───────────────────────── 7 TRAPS ─────────────────────────
k("UT01", 7, "What are the minimum and maximum trap seal depths?",
  ["2 in. minimum, 4 in. maximum", "1 in. minimum, 3 in. maximum", "2 in. minimum, 6 in. maximum", "3 in. minimum, 4 in. maximum"],
  "Each trap must have a water seal of at least 2 in. and no more than 4 in.", "UPC 2018/2021 1005.1")
c("UT02", 7, "A 1-1/2 in. trap arm is 4 ft long from the trap weir to the vent. By how much does it exceed the UPC limit?",
  ["6 in. too long", "It complies; the limit is 6 ft", "12 in. too long", "18 in. too long"],
  "The UPC limit for a 1-1/2 in. trap arm is 42 in. 4 ft = 48 in., and 48 - 42 = 6 in. too long. The 6 ft figure is the IPC value, not the UPC.", "UPC 2018/2021 Table 1002.2")
k("UT03", 7, "What is the maximum trap arm length for a 2 in. trap arm under the UPC?",
  ["60 in. (5 ft)", "42 in.", "72 in. (6 ft)", "8 ft"],
  "Table 1002.2 limits a 2 in. trap arm to 60 in. The minimum distance to the vent is 4 in.", "UPC 2018/2021 Table 1002.2")
c("UT04", 7, "A 6 in. trap arm is installed. What is the minimum distance from the trap weir to the vent?",
  ["12 in.", "6 in.", "8 in.", "120 in."],
  "For trap arms over 4 in., the minimum distance is 2 x the diameter: 2 x 6 in. = 12 in. 120 in. is the maximum length, not the minimum.", "UPC 2018/2021 Table 1002.2")
k("UT05", 7, "What is the maximum trap arm length for a 4 in. trap arm?",
  ["120 in. (10 ft)", "72 in. (6 ft)", "60 in. (5 ft)", "96 in. (8 ft)"],
  "A 4 in. trap arm may be up to 120 in. long; a 3 in. arm is limited to 72 in.", "UPC 2018/2021 Table 1002.2")
c("UT06", 7, "A water closet trap is 80 in. of developed length from its vent. How does this compare with the UPC limit?",
  ["8 in. too long", "It complies; the limit is 10 ft", "20 in. too long", "It complies; the limit is 8 ft"],
  "The maximum distance from a water closet trap to its vent is 6 ft = 72 in. 80 - 72 = 8 in. too long.", "UPC 2018/2021 Table 1002.2")
k("UT07", 7, "What is the maximum vertical length of a fixture tailpiece between the fixture outlet and the trap?",
  ["24 in.", "12 in.", "30 in.", "36 in."],
  "A fixture tailpiece may be no more than 24 in. long vertically.", "UPC 2018/2021 1001.2")
k("UT08", 7, "Under the UPC, one trap may serve up to how many lavatories, if their outlets are no more than 30 in. apart?",
  ["3", "2", "4", "6"],
  "One trap may serve up to 3 lavatories (or 3 sink or laundry tub compartments) when the outlets are within 30 in. of each other.", "UPC 2018/2021 1001.2")
k("UT09", 7, "Which trap is prohibited by the UPC?",
  ["S-trap", "P-trap", "Trap with a 2 in. water seal", "Trap with one slip joint on the outlet side"],
  "S-traps, bell traps and crown-vented traps are prohibited. Double trapping is also not allowed.", "UPC 2018/2021 1004.1")
k("UT10", 7, "How many slip joints may a fixture trap have, and where?",
  ["One, on the outlet side of the trap", "Two, one on each side of the trap", "One, on the inlet side of the trap", "None are allowed"],
  "A trap may have only one slip joint, and it must be on the outlet side.", "UPC 2018/2021 1003.2")
k("UT11", 7, "Table 702.1 gives a 1-1/2 in. minimum trap for a kitchen sink. What is the largest trap allowed for that sink?",
  ["2 in.", "1-1/2 in.", "3 in.", "2-1/2 in."],
  "A trap may be no more than one pipe size larger than the size in Table 702.1. One size above 1-1/2 in. is 2 in.", "UPC 2018/2021 1003.3; Table 702.1")
k("UT12", 7, "A trap primer is supplied from the potable water system. To which standard must it conform?",
  ["ASSE 1018", "ASSE 1044", "ASSE 1013", "ASSE 1001"],
  "Potable-water trap primers meet ASSE 1018. Drainage-type and electronic primers meet ASSE 1044.", "UPC 2018/2021 1007.2")
c("UT13", 7, "A building trap is installed on a 6 in. building drain. What is the minimum size of its relief vent?",
  ["3 in.", "2 in.", "1-1/2 in.", "6 in."],
  "The relief vent must be at least half the drain diameter: 6 in. / 2 = 3 in.", "UPC 2018/2021 1008.1")
k("UT14", 7, "What is the minimum water seal for a sand (heavy solids) interceptor?",
  ["6 in.", "2 in.", "4 in.", "3 in."],
  "Sand and similar interceptors need a water seal of at least 6 in., deeper than the 2 to 4 in. seal of a normal trap.", "UPC 2018/2021 1009.3")
k("UT15", 7, "What is the maximum DFU load on a 1-1/2 in. trap and trap arm?",
  ["3 DFU", "1 DFU", "4 DFU", "6 DFU"],
  "Trap and trap arm loads: 1-1/4 in. = 1, 1-1/2 in. = 3, 2 in. = 4, 3 in. = 6, 4 in. = 8 DFU.", "UPC 2018 Table 702.2(1) (2021: Table 702.1(1))")
k("UT16", 7, "What is the minimum trap size for a floor drain under the UPC?",
  ["2 in.", "1-1/2 in.", "3 in.", "1-1/4 in."],
  "A floor drain is 2.0 DFU with a 2 in. minimum trap.", "UPC 2018/2021 Table 702.1")

# ───────────────────────── 8 FUEL GAS ─────────────────────────
k("UFG01", 8, "What is the minimum earth cover over underground gas piping in normal conditions?",
  ["12 in.", "6 in.", "18 in.", "24 in."],
  "Underground gas piping needs at least 12 in. of cover. Where external damage is likely, 18 in. is required.", "UPC 2018/2021 1210.1.1")
k("UFG02", 8, "Underground gas piping runs where external damage is likely (for example, under a driveway). What is the minimum cover if no conduit or bridging is used?",
  ["18 in.", "12 in.", "24 in.", "36 in."],
  "Where damage is likely, cover increases to 18 in.; otherwise the pipe must be protected by conduit or bridging.", "UPC 2018/2021 1210.1.1")
k("UFG03", 8, "Under the UPC, what is the minimum test for new gas piping (not welded, gas pressure 14 in. w.c. or less)?",
  ["10 psi for 15 minutes", "3 psig for 10 minutes", "1.5 times working pressure, 3 psig minimum", "60 psi for 30 minutes"],
  "The UPC test is at least 10 psi held for at least 15 minutes. The 1.5 times / 3 psig rule is from the IFGC and IRC, not the UPC.", "UPC 2018/2021 1213.3")
k("UFG04", 8, "Welded steel gas piping must be tested at what minimum pressure and time?",
  ["60 psi for 30 minutes", "10 psi for 15 minutes", "30 psi for 30 minutes", "60 psi for 15 minutes"],
  "Welded piping needs at least 60 psi for at least 30 minutes. (CSST for gas over 14 in. w.c. is tested at 30 psi for 30 minutes.)", "UPC 2018/2021 1213.3")
k("UFG05", 8, "A gas system is tested at 60 psi. What is the largest test gauge increment allowed?", ["1 psi", "0.10 psi", "1.2 psi", "2 psi"], "Tests over 10 psi up to 100 psi use a gauge with increments of 1 psi or less. The 2% rule (1.2 psi here) applies only to tests over 100 psi.", "UPC 2018/2021 318.2-318.4")
k("UFG06", 8, "Which test medium must never be used to test gas piping?",
  ["Oxygen", "Air", "Nitrogen", "Carbon dioxide"],
  "Air, nitrogen, carbon dioxide or an inert gas may be used. Oxygen is never allowed.", "UPC 2018/2021 1213.1.6")
c("UFG07", 8, "Gas piping that carries moist (not dry) gas runs 60 ft horizontally. What is the minimum total fall?",
  ["1 in.", "15 in.", "4 in.", "1/2 in."],
  "Minimum slope is 1/4 in. in 15 ft. 60 ft / 15 ft = 4 sections, and 4 x 1/4 in. = 1 in.", "UPC 2018 1210.2.2 (2021: 1210.3.3)")
c("UFG08", 8, "A 30 ft horizontal run of 1/2 in. steel gas pipe is supported at both ends and at the maximum spacing in between. How many supports are needed in total?",
  ["6", "5", "4", "8"],
  "Maximum spacing for 1/2 in. steel gas pipe is 6 ft. 30 ft / 6 ft = 5 spaces, and 5 spaces need 6 supports including both ends.", "UPC 2018 Table 1210.2.4.1 (2021: Table 1210.3.5.1)")
k("UFG09", 8, "What is the maximum support spacing for 1/2 in. gas tubing (such as copper tubing)?",
  ["4 ft", "6 ft", "8 ft", "32 in."],
  "Gas tubing 1/2 in. is supported every 4 ft; 5/8 to 3/4 in. every 6 ft.", "UPC 2018 Table 1210.2.4.1 (2021: Table 1210.3.5.1)")
k("UFG10", 8, "Gas tubing runs inside a hollow wall. How far must the steel striker barrier extend beyond the point where the tubing passes through framing?",
  ["At least 4 in.", "At least 1 in.", "At least 1-1/2 in.", "At least 2 in."],
  "Striker barriers are steel at least 0.0508 in. thick and extend at least 4 in. beyond the penetration.", "UPC 2018 1210.3.3 (2021: 1210.4.3)")
c("UFG11", 8, "A 3/4 in. steel gas pipe (outside diameter 1.05 in.) is bent in the field. What is the minimum inside bend radius?",
  ["6.3 in.", "4.5 in.", "26.25 in.", "1.05 in."],
  "Metallic gas pipe bend radius is at least 6 x the outside diameter: 6 x 1.05 in. = 6.3 in. Use the OD, not the nominal 3/4 in. size.", "UPC 2018 1210.5.1 (2021: 1210.6.1)")
c("UFG12", 8, "A plastic gas pipe with an inside diameter of 1.2 in. is bent. What is the minimum bend radius?",
  ["30 in.", "7.2 in.", "25 in.", "12 in."],
  "Plastic gas pipe bend radius is at least 25 x the inside diameter: 25 x 1.2 in. = 30 in. 7.2 in. would use the metallic rule (6 x).", "UPC 2018 1210.5.2 (2021: 1210.6.2)")
k("UFG13", 8, "A gas outlet comes up through a floor. How far must the unthreaded part of the pipe extend above the floor?",
  ["At least 2 in.", "At least 1 in.", "At least 3 in.", "At least 6 in."],
  "Outlets need at least 2 in. of unthreaded pipe above floors and at least 1 in. through walls and ceilings.", "UPC 2018 1210.7 (2021: 1210.8)")
k("UFG14", 8, "What is the maximum length of an indoor gas hose connector?",
  ["6 ft", "3 ft", "10 ft", "15 ft"],
  "Indoor gas hose connectors are limited to 6 ft; outdoor gas hose connectors may be up to 15 ft.", "UPC 2018/2021 1212.3.1; 1212.3.2")
k("UFG15", 8, "An appliance shutoff valve must be within what distance of the appliance it serves?",
  ["6 ft", "3 ft", "10 ft", "15 ft"],
  "Each appliance needs its own shutoff valve within 6 ft of the appliance.", "UPC 2018/2021 1212.6")
k("UFG16", 8, "A sediment trap is installed at a gas furnace. What is the minimum length of the capped nipple on the tee?",
  ["3 in.", "1 in.", "2 in.", "6 in."],
  "The sediment trap is a tee with a capped nipple at least 3 in. long, downstream of the shutoff valve. Ranges and clothes dryers do not need one.", "UPC 2018/2021 1212.9")
k("UFG17", 8, "May gas piping be used as a conductor for an electrical circuit?",
  ["No, except for low-voltage circuits of 50 V or less", "Yes, if the pipe is bonded", "Yes, for any 120 V circuit", "No, with no exceptions"],
  "Gas piping may not carry electrical current. The only exception is low-voltage circuits of 50 V or less.", "UPC 2018 1211.5 (2021: 1211.6)")
k("UFG18", 8, "Plastic gas piping is installed outdoors underground. What is the minimum size of the tracer wire?",
  ["14 AWG", "18 AWG", "12 AWG", "10 AWG"],
  "Plastic gas pipe is allowed only outdoors underground, and it needs a tracer wire of at least 14 AWG.", "UPC 2018/2021 1210.1.7.2")

# ───────────────────────── 9 TEXAS LAW ─────────────────────────
k("UL01", 9, "Under Texas law, who may do plumbing without a plumbing license?",
  ["A property owner working on his or her own homestead", "Any helper working alone on a commercial job", "A handyman on jobs under $1,000", "A plumbing student before taking the exam"],
  "The owner of a homestead does not need a license to do plumbing on that homestead.", "Tex. Occ. Code 1301.051")
k("UL02", 9, "Besides holding the proper license or registration, what else does Texas law require for plumbing work?",
  ["The work must be supervised and controlled by a person licensed under chapter 1301", "The work must be inspected by the TSBPE before it is covered", "The customer must sign a written contract", "The plumber must carry a city business permit"],
  "A person must hold the proper license, registration or endorsement, and the work must be supervised and controlled by a licensed person.", "Tex. Occ. Code 1301.351")
k("UL03", 9, "A company advertises and offers plumbing services. Whose services must it secure?",
  ["A responsible master plumber", "A journeyman plumber", "A licensed plumbing inspector", "A registered engineer"],
  "Anyone who advertises or offers plumbing must secure the services of a responsible master plumber.", "Tex. Occ. Code 1301.351")
c("UL04", 9, "A license expired 60 days ago. If the normal renewal fee were $100 (example only), what would the renewal cost?",
  ["$150", "$100", "$200", "$250"],
  "Expired 90 days or less: 1-1/2 x the renewal fee. 1.5 x $100 = $150.", "Tex. Occ. Code 1301.403")
c("UL05", 9, "A license expired 1 year ago. If the normal renewal fee were $100 (example only), what would the renewal cost?",
  ["$200", "$150", "$100", "$300"],
  "Expired more than 90 days but less than 2 years: 2 x the renewal fee. 2 x $100 = $200. Until it is renewed, the license may not be used for work.", "Tex. Occ. Code 1301.403")
k("UL06", 9, "How many hours of continuing professional education (CPE) are needed each year to renew a Texas plumbing license?",
  ["6 hours", "4 hours", "8 hours", "12 hours"],
  "At least 6 hours of CPE are required each year to renew a license or endorsement.", "Tex. Occ. Code 1301.404")
k("UL07", 9, "Of the required yearly CPE hours, how many must cover health protection, energy conservation and water conservation?",
  ["3 hours", "1 hour", "2 hours", "6 hours"],
  "3 of the 6 required hours must cover health protection, energy conservation and water conservation.", "Tex. Occ. Code 1301.404")
k("UL08", 9, "Employing an unlicensed person to do plumbing work that requires a license is what kind of offense?",
  ["Class C misdemeanor", "Class A misdemeanor", "State jail felony", "Civil matter only, not an offense"],
  "Violating chapter 1301 or its rules, working without a required license, or employing an unlicensed person for licensed work is a Class C misdemeanor.", "Tex. Occ. Code 1301.508")
c("UL09", 9, "A plumber continues the same violation for 3 days. What is the largest total administrative penalty the board could assess?",
  ["$15,000", "$5,000", "$10,000", "$3,000"],
  "The penalty can be up to $5,000 per violation, and each day is a separate violation: 3 x $5,000 = $15,000.", "Tex. Occ. Code 1301.702")
