# -*- coding: utf-8 -*-
"""Texas Journeyman Plumber (TSBPE) written-exam practice bank, IPC/IFGC path (English master).

Original questions written by ConstructionExam.org from public sources; not actual or recalled exam items.
Fields: id, p (k/c), t (area 1-9), q, o (option 0 correct; pages shuffle), e, r, v.
Code values checked 2026-12-14 in the ICC free viewer in BOTH the 2018 IPC/IFGC (adopted by 22 TAC 367.2) and the 2021 IPC
(proposed Aug 2026); Texas law from the TSBPE plain-view copy of Occupations Code ch. 1301.
"""
Q = []
def k(id, t, q, o, e, r, v="v"):
    assert len(o) == 4 and len(set(o)) == 4, id
    Q.append(dict(id=id, p="k", t=t, q=q, o=o, e=e, r=r, v=v))
def c(id, t, q, o, e, r, v="v"):
    assert len(o) == 4 and len(set(o)) == 4, id
    Q.append(dict(id=id, p="c", t=t, q=q, o=o, e=e, r=r, v=v))

# -*- coding: utf-8 -*-
# Part A: areas 1 (Definitions and general regulations), 2 (Fixtures), 3 (Water heaters),
# 4 (Water supply and distribution). Option 0 is always correct. Values from code_facts.md.
# "IPC 2018/2021" = same section and value in both editions (all items re-checked in 2018 text);

# ───────────────────────── 1 DEFINITIONS AND GENERAL REGULATIONS ─────────────────────────
k("GR01", 1, "Exterior water supply piping must be installed at least how far below the frost line?",
  ["6 in", "12 in", "3 in", "18 in"],
  "Water service pipe outside the building must be at least 6 in below the frost line and at least 12 in below finished grade. Do not mix up the two numbers.", "IPC 2018/2021 305.4")
k("GR02", 1, "Regardless of the frost line, exterior water supply piping must be at least how deep below finished grade?",
  ["12 in", "6 in", "18 in", "24 in"],
  "The minimum is 12 in below grade, even where frost is shallow. The 6 in figure is the distance below the frost line.", "IPC 2018/2021 305.4")
k("GR03", 1, "A plastic pipe runs through a hole in a wood stud. Shield plates are required when the pipe is closer than what distance to the edge of the stud?",
  ["1-1/4 in", "1-1/2 in", "3/4 in", "2 in"],
  "When piping other than cast iron or galvanized steel is less than 1-1/4 in from the edge of framing, a steel shield plate protects it from nails and screws.", "IPC 2018/2021 305.6")
k("GR04", 1, "What is the minimum thickness of a steel shield plate that protects piping in wood framing?",
  ["0.0575 in (No. 16 gage)", "0.0236 in (No. 24 gage)", "0.036 in", "0.125 in (1/8 in)"],
  "Shield plates must be steel at least 0.0575 in thick (16 gage). 0.0236 in is the minimum for a galvanized water heater pan, a different rule.", "IPC 2018/2021 305.6")
k("GR05", 1, "Where pipe passes through a sole plate, the shield plate must extend at least how far above the sole plate?",
  ["2 in", "1 in", "1-1/4 in", "6 in"],
  "Shield plates extend at least 2 in above sole plates and 2 in below top plates. 1-1/4 in is the edge distance that triggers the plate, not the extension.", "IPC 2018/2021 305.6")
k("GR06", 1, "What is the maximum horizontal hanger spacing for ABS pipe?",
  ["4 ft", "5 ft", "10 ft", "12 ft"],
  "ABS is supported every 4 ft horizontally and every 10 ft vertically. 5 ft is the horizontal spacing for cast iron.", "IPC 2018/2021 Table 308.5")
k("GR07", 1, "Do not consider table notes. What is the maximum horizontal support spacing for cast iron pipe?",
  ["5 ft", "4 ft", "10 ft", "15 ft"],
  "Cast iron is supported every 5 ft horizontally and every 15 ft vertically. Do not use the 15 ft vertical value for horizontal runs.", "IPC 2018/2021 Table 308.5")
k("GR08", 1, "What is the maximum horizontal support spacing for copper pipe (not tubing)?",
  ["12 ft", "6 ft", "10 ft", "8 ft"],
  "Copper pipe is supported every 12 ft horizontally. Copper tubing 1-1/4 in and smaller needs support every 6 ft, and 1-1/2 in and larger every 10 ft.", "IPC 2018/2021 Table 308.5")
k("GR09", 1, "What is the maximum horizontal support spacing for 3/4 in PEX tubing?",
  ["32 in (2.67 ft)", "4 ft", "6 ft", "24 in (2 ft)"],
  "PEX 1 in and smaller is supported every 2.67 ft (32 in) horizontally. PEX 1-1/4 in and larger is supported every 4 ft.", "IPC 2018/2021 Table 308.5")
k("GR10", 1, "What is the maximum horizontal support spacing for 1 in CPVC pipe?",
  ["3 ft", "4 ft", "2.67 ft", "6 ft"],
  "CPVC 1 in and smaller is supported every 3 ft horizontally; CPVC 1-1/4 in and larger every 4 ft. 2.67 ft is the PEX value.", "IPC 2018/2021 Table 308.5")
c("GR11", 1, "Do not consider table notes. A straight 40 ft horizontal run of cast iron pipe has a support at each end and supports at the maximum allowed spacing in between. What is the minimum total number of supports?",
  ["9", "8", "10", "5"],
  "Cast iron horizontal maximum spacing = 5 ft. Spaces = 40 ft ÷ 5 ft = 8. Supports = spaces + 1 = 8 + 1 = 9. The trap is answering 8, which counts the spaces, not the supports.", "IPC 2018/2021 Table 308.5")
c("GR12", 1, "A 16 ft horizontal run of 1/2 in PEX tubing is supported at the maximum allowed spacing. How many spaces between supports are needed?",
  ["6", "4", "8", "5"],
  "PEX 1 in and smaller: 32 in maximum. 16 ft × 12 = 192 in. 192 in ÷ 32 in = 6 spaces. Answering 4 uses the 4 ft spacing for larger PEX (16 ÷ 4 = 4).", "IPC 2018/2021 Table 308.5")
k("GR13", 1, "When a drain, waste and vent (DWV) system is tested with air, what are the minimum test pressure and holding time?",
  ["5 psi for 15 minutes", "10 psi for 15 minutes", "5 psi for 30 minutes", "50 psi for 15 minutes"],
  "The DWV air test is 5 psi (or 10 in of mercury) held at least 15 minutes. 50 psi is the air test for water supply piping.", "IPC 2018/2021 312.3")
k("GR14", 1, "Which piping system must NOT be tested with air?",
  ["Plastic piping", "Cast iron DWV piping", "Copper water piping", "Galvanized steel water piping"],
  "Plastic piping is not air tested because it can fail violently under air pressure. Metallic systems may be tested with water or air.", "IPC 2018/2021 312.3; 312.5")
k("GR15", 1, "When a metallic water supply system is tested with air, what is the minimum test pressure?",
  ["50 psi", "5 psi", "100 psi", "80 psi"],
  "Water supply piping is tested with water at working pressure, or with air at not less than 50 psi (not plastic), held at least 15 minutes. 5 psi is the DWV air test.", "IPC 2018/2021 312.5")
c("GR16", 1, "A gravity building sewer is tested with a 10 ft head of water. What is the water pressure at the bottom of that 10 ft column?",
  ["4.33 psi", "23.1 psi", "10 psi", "2.31 psi"],
  "1 ft of water = 0.433 psi. 10 ft × 0.433 = 4.33 psi. The 10 ft head held for 15 minutes is the gravity sewer test. 23.1 comes from multiplying by 2.31, which converts psi to feet, not feet to psi.", "IPC 2018/2021 312.6; hydraulics")
k("GR17", 1, "A test gauge is used for a test at 10 psi or less. The gauge must read in increments of no more than:",
  ["0.10 psi", "1 psi", "2 psi", "0.5 psi"],
  "Gauges for tests of 10 psi or less read in 0.10 psi increments; tests over 10 psi up to 100 psi use 1 psi increments; tests over 100 psi use 2 psi increments.", "IPC 2018/2021 312.1.1")
k("GR18", 1, "What is the maximum vertical support spacing for ABS pipe?",
  ["10 ft", "4 ft", "15 ft", "5 ft"],
  "ABS is supported every 10 ft vertically and every 4 ft horizontally. 15 ft vertical applies to cast iron.", "IPC 2018/2021 Table 308.5")

# ───────────────────────── 2 FIXTURES ─────────────────────────
k("FX01", 2, "What is the minimum distance from the center of a water closet to a side wall or partition?",
  ["15 in", "12 in", "18 in", "21 in"],
  "A water closet, urinal, lavatory or bidet must be at least 15 in from its center to any side wall, partition or vanity. 21 in is the clearance in front.", "IPC 2018/2021 405.3.1")
k("FX02", 2, "Two water closets are installed side by side with no partition between them. What is the minimum center-to-center distance?",
  ["30 in", "15 in", "24 in", "36 in"],
  "Adjacent fixtures without a partition need at least 30 in center to center, which is twice the 15 in side clearance.", "IPC 2018/2021 405.3.1")
k("FX03", 2, "What is the minimum clear space required in front of a water closet?",
  ["21 in", "15 in", "24 in", "30 in"],
  "At least 21 in of clearance is required in front of a water closet, lavatory or bidet. 15 in is the side clearance from center.", "IPC 2018/2021 405.3.1")
k("FX04", 2, "What is the minimum size of a compartment for a floor-mounted water closet?",
  ["30 in wide by 60 in deep", "30 in wide by 56 in deep", "36 in wide by 60 in deep", "24 in wide by 54 in deep"],
  "A floor-mounted water closet compartment must be at least 30 in wide and 60 in deep. 30 by 56 in is the size for a wall-hung water closet.", "IPC 2018/2021 405.3.1")
c("FX05", 2, "Two floor-mounted water closets are installed side by side in a room with no partition between them. What is the minimum wall-to-wall width needed?",
  ["60 in", "45 in", "30 in", "72 in"],
  "Wall to first center = 15 in; center to center = 30 in; second center to wall = 15 in. 15 + 30 + 15 = 60 in. 45 in forgets one of the side clearances.", "IPC 2018/2021 405.3.1")
k("FX06", 2, "What is the minimum distance from the center of a urinal to a side wall or partition?",
  ["15 in", "12 in", "18 in", "21 in"],
  "The 15 in side clearance from center applies to urinals as well as water closets, lavatories and bidets.", "IPC 2018/2021 405.3.1")
k("FX07", 2, "Do not consider exceptions. In a public or employee toilet room, each water closet must be:",
  ["In a separate compartment with a door", "Separated only by a urinal partition", "Placed at least 36 in from the entry door", "Installed with a wall-hung bowl"],
  "Water closets in public and employee toilet rooms must each be in a separate compartment with a door for privacy. Exceptions such as a single-occupant room with a lockable door are not considered here.", "IPC 2018/2021 405.3.4")
k("FX08", 2, "What is the minimum size of the trap and fixture drain for a clothes washer standpipe?",
  ["2 in", "1-1/2 in", "1-1/4 in", "3 in"],
  "The standpipe trap and fixture drain must be at least 2 in. 1-1/2 in is a common mistake taken from kitchen sink and bathtub traps.", "IPC 2018/2021 406.2")
k("FX09", 2, "A clothes washer standpipe fixture drain must connect to a branch drain or stack of at least what size?",
  ["3 in", "2 in", "1-1/2 in", "4 in"],
  "The clothes washer standpipe connects to a branch drain or stack not smaller than 3 in, even though its own trap is 2 in.", "IPC 2018/2021 406.2")
k("FX10", 2, "How must a clothes washer discharge into a standpipe or laundry sink?",
  ["Through an air break", "Through a direct sealed connection", "Through a check valve", "Through a vacuum breaker"],
  "The washer drain hose discharges through an air break into the standpipe or laundry sink, so waste cannot be siphoned back into the washer.", "IPC 2018/2021 406.2")
k("FX11", 2, "Individual shower and tub-shower valves must be which type?",
  ["Pressure-balance, thermostatic, or combination (ASSE 1016)", "Any single-handle mixing valve", "An in-line thermostatic valve on the supply", "A two-handle compression valve"],
  "Shower valves must be ASSE 1016 pressure-balance, thermostatic mixing or combination valves to prevent scalding. An in-line thermostatic valve does not meet this rule.", "IPC 2018/2021 412.3")
k("FX12", 2, "The limit stop on an individual shower valve must be set to a maximum of:",
  ["120°F", "110°F", "140°F", "130°F"],
  "The high-temperature limit stop must be set at no more than 120°F. 110°F is the maximum setting for a tempered water limiting device.", "IPC 2018/2021 412.3")
c("FX13", 2, "Which of these shower compartments meets the minimum size rule?",
  ["30 in × 30 in", "32 in × 28 in", "36 in × 24 in", "28 in × 36 in"],
  "Rule: at least 900 sq in AND at least 30 in in the smallest dimension. 30 × 30 = 900 sq in, 30 in least side: OK. 32 × 28 = 896 sq in and 28 in side: fails. 36 × 24 = 864 sq in: fails. 28 × 36 = 1,008 sq in but 28 in side: fails.", "IPC 2018/2021 421.4")
k("FX14", 2, "A shower pan liner must turn up at least how far above the finished threshold?",
  ["2 in", "1 in", "3 in", "6 in"],
  "The liner turns up at least 2 in above the finished threshold so water cannot leak out over the curb.", "IPC 2018/2021 421.5.2")

# ───────────────────────── 3 WATER HEATERS ─────────────────────────
k("WH01", 3, "A tankless water heater supplies water for domestic use. What is the maximum water temperature it may deliver?",
  ["140°F", "120°F", "160°F", "180°F"],
  "Tankless heaters for domestic use must supply water at no more than 140°F. 120°F is the shower valve limit stop.", "IPC 2018/2021 501.6")
k("WH02", 3, "Where must the temperature-sensing element of a water heater relief valve be located?",
  ["Within the top 6 in of the tank", "Within the bottom 6 in of the tank", "At the middle of the tank", "On the cold water inlet pipe"],
  "The T&P valve is installed in the tank shell with its temperature element in the top 6 in, where the hottest water collects.", "IPC 2018/2021 504.4.1")
k("WH03", 3, "A water heater temperature relief valve must open at a temperature not higher than:",
  ["210°F", "180°F", "200°F", "212°F"],
  "The temperature relief setting must not exceed 210°F. 212°F is the boiling point of water at sea level, not the code limit.", "IPC 2018/2021 504.5")
c("WH04", 3, "A water heater has a rated working pressure of 125 psi. What is the maximum pressure setting of its relief valve?",
  ["125 psi", "150 psi", "100 psi", "160 psi"],
  "The setting may not exceed the tank's rated working pressure or 150 psi, whichever is LESS. Less of 125 psi and 150 psi = 125 psi. Choosing 150 psi ignores the 'whichever is less' rule.", "IPC 2018/2021 504.5")
k("WH05", 3, "The relieving capacity of a water heater relief valve must be at least equal to:",
  ["The heat input of the heater", "The tank volume in gallons", "The cold water supply flow", "Half the heat input of the heater"],
  "The relief valve must be able to release at least the full heat input of the heater, so the heater cannot build heat faster than the valve can release it.", "IPC 2018/2021 504.5")
k("WH06", 3, "A water heater relief valve discharge pipe may NOT be:",
  ["Connected directly to the drainage system", "Run to the floor", "Run to a water heater pan", "Run to the outdoors"],
  "The discharge pipe must not connect directly to the drainage system. It may discharge to the floor, a pan, a waste receptor or outdoors, with an air gap.", "IPC 2018/2021 504.6")
k("WH07", 3, "What is the minimum size of a relief valve discharge pipe?",
  ["Not smaller than the relief valve outlet", "1/2 in, regardless of the valve", "One size smaller than the valve outlet", "Same size as the cold water inlet"],
  "The discharge pipe must be at least the size of the valve outlet and full size for its entire length. Reducing it restricts flow.", "IPC 2018/2021 504.6")
k("WH08", 3, "Two water heaters each have a relief valve. How may their discharge pipes be run?",
  ["Separately, one discharge pipe for each relief valve", "Joined with a tee into one pipe", "Joined into one pipe one size larger", "Into one pipe with a check valve on each"],
  "Each discharge pipe must serve a single relief device. It must not be combined with the discharge of another relief valve.", "IPC 2018/2021 504.6")
c("WH09", 3, "A 3/4 in relief valve discharge pipe ends over a floor drain. What is the minimum air gap between the pipe end and the floor drain rim?",
  ["1-1/2 in", "3/4 in", "6 in", "1 in"],
  "The pipe must end at least 2 times the pipe diameter above the floor or receptor rim, and not more than 6 in above it. 2 × 3/4 in = 1-1/2 in. 6 in is the maximum height, not the minimum.", "IPC 2018/2021 504.6")
k("WH10", 3, "What is the maximum height of the end of a relief valve discharge pipe above the floor or waste receptor rim?",
  ["6 in", "12 in", "24 in", "2 in"],
  "The discharge pipe ends not more than 6 in above the floor or receptor rim, so hot water does not spray. 6 to 24 in is the range for a pan drain ending outdoors.", "IPC 2018/2021 504.6")
k("WH11", 3, "The end of a relief valve discharge pipe must NOT be:",
  ["Threaded", "Readily observable", "Of approved material", "Full size"],
  "The outlet end must not be threaded, so no one can screw a cap or plug onto it. The termination must be readily observable.", "IPC 2018/2021 504.6")
k("WH12", 3, "Which of these is a requirement for a relief valve discharge pipe?",
  ["It flows by gravity with no valves, tees or traps", "It has a ball valve so the heater can be serviced", "It tees into the relief line of a second heater", "It has a trap to keep sewer gas out of the room"],
  "The discharge pipe must have no valves or tee fittings, must not be trapped, and must flow by gravity to its termination.", "IPC 2018/2021 504.6")
k("WH13", 3, "A galvanized steel pan under a storage water heater must be at least how thick?",
  ["0.0236 in (No. 24 gage)", "0.0575 in (No. 16 gage)", "0.036 in", "0.010 in"],
  "Galvanized steel or aluminum pans must be at least 0.0236 in thick. 0.036 in is the minimum for a plastic pan, and 0.0575 in is the shield plate thickness.", "IPC 2018/2021 504.7")
k("WH14", 3, "A plastic drain pan with a minimum thickness of 0.036 in may NOT be used under which water heater?",
  ["A gas-fired water heater", "An electric water heater", "A heat pump water heater", "An unfired storage tank"],
  "Plastic pans must be at least 0.036 in thick and are not allowed under gas-fired water heaters because of the burner heat.", "IPC 2018/2021 504.7")
k("WH15", 3, "What are the minimum pan depth and minimum pan drain size for a water heater pan?",
  ["1-1/2 in deep with a 3/4 in drain", "1 in deep with a 1/2 in drain", "2 in deep with a 1 in drain", "1-1/2 in deep with a 1/2 in drain"],
  "The pan is at least 1-1/2 in deep with a drain at least 3/4 in, connected as an indirect waste.", "IPC 2018/2021 504.7.1")
k("WH16", 3, "A water heater pan drain ends outdoors. The end must be how high above the adjacent ground surface?",
  ["Between 6 in and 24 in", "Between 2 in and 6 in", "At least 36 in", "At grade level"],
  "A pan drain may end over an indirect waste receptor or floor drain, or outdoors not less than 6 in and not more than 24 in above grade.", "IPC 2018/2021 504.7.2")

# ───────────────────────── 4 WATER SUPPLY AND DISTRIBUTION ─────────────────────────
k("WS01", 4, "Do not consider exceptions. What is the minimum horizontal separation between a water service pipe and a building sewer?",
  ["5 ft", "10 ft", "3 ft", "12 in"],
  "Water service and building sewer must be separated by at least 5 ft horizontally of undisturbed or compacted earth. Exceptions, such as a sewer of Table 702.2 materials in the same trench, are not considered here.", "IPC 2018/2021 603.2")
c("WS02", 4, "A water service crosses over a building sewer. The water service is sleeved the minimum required distance on each side of the sewer centerline. What is the minimum total sleeve length?",
  ["10 ft", "5 ft", "6 ft", "20 ft"],
  "The sleeve must extend 5 ft on each side of the sewer centerline. 5 ft + 5 ft = 10 ft total. 5 ft counts only one side.", "IPC 2018/2021 603.2")
k("WS03", 4, "What is the maximum flow rate for a private lavatory faucet?",
  ["2.2 gpm at 60 psi", "0.5 gpm at 60 psi", "2.5 gpm at 80 psi", "1.6 gpm at 60 psi"],
  "Private lavatory faucets are limited to 2.2 gpm at 60 psi. Public lavatory faucets are limited to 0.5 gpm.", "IPC 2018/2021 Table 604.4")
k("WS04", 4, "What is the maximum flow rate for a public (non-metering) lavatory faucet?",
  ["0.5 gpm", "2.2 gpm", "1.0 gpm", "0.25 gpm"],
  "Public lavatory faucets are limited to 0.5 gpm. 0.25 gallon per cycle is the limit for a metering faucet, and 2.2 gpm is for a private lavatory.", "IPC 2018/2021 Table 604.4")
k("WS05", 4, "What is the maximum flow rate for a shower head?",
  ["2.5 gpm at 80 psi", "2.2 gpm at 60 psi", "1.6 gpm at 80 psi", "3.0 gpm at 60 psi"],
  "Shower heads are limited to 2.5 gpm at 80 psi. 2.2 gpm at 60 psi is the limit for sink and private lavatory faucets.", "IPC 2018/2021 Table 604.4")
k("WS06", 4, "What is the maximum water use of a urinal?",
  ["1.0 gallon per flush", "1.6 gallons per flush", "0.5 gallon per flush", "2.2 gallons per flush"],
  "Urinals are limited to 1.0 gallon per flush. Water closets are limited to 1.6 gallons per flush.", "IPC 2018/2021 Table 604.4")
k("WS07", 4, "What is the minimum size of the fixture supply pipe to a lavatory?",
  ["3/8 in", "1/2 in", "1/4 in", "3/4 in"],
  "A lavatory may be supplied with 3/8 in. Kitchen sinks, bathtubs, showers and hose bibbs need at least 1/2 in.", "IPC 2018/2021 Table 604.5")
k("WS08", 4, "What is the minimum size of the fixture supply pipe to a hose bibb?",
  ["1/2 in", "3/8 in", "3/4 in", "1 in"],
  "A hose bibb needs at least a 1/2 in supply. 3/8 in is allowed only for small fixtures such as lavatories, bidets and drinking fountains.", "IPC 2018/2021 Table 604.5")
k("WS09", 4, "A pressure-reducing valve is required when the static water pressure is more than:",
  ["80 psi", "60 psi", "100 psi", "150 psi"],
  "Where static pressure is over 80 psi, an approved pressure-reducing valve (ASSE 1003, with strainer) must reduce it to 80 psi or less.", "IPC 2018/2021 604.8")
k("WS10", 4, "Where quick-closing valves are installed, what device must be provided?",
  ["A water-hammer arrestor", "A pressure-reducing valve", "A thermal expansion tank", "A vacuum breaker"],
  "Quick-closing valves (such as washer and dishwasher solenoids) cause water hammer, so an ASSE 1010 water-hammer arrestor is installed.", "IPC 2018/2021 604.9")
k("WS11", 4, "Hot water distribution pipe must have a minimum pressure rating of:",
  ["100 psi at 180°F", "80 psi at 140°F", "150 psi at 210°F", "100 psi at 120°F"],
  "Hot water distribution pipe and tubing must be rated at least 100 psi at 180°F.", "IPC 2018/2021 605.4")
k("WS12", 4, "Tempered water is controlled by an ASSE 1070 water temperature limiting device. What is the maximum temperature setting?",
  ["110°F", "120°F", "100°F", "140°F"],
  "The limiting device must be set to no more than 110°F. 120°F is the shower valve limit stop.", "IPC 2018/2021 607.1.2")
c("WS13", 4, "A water tower's water level is 100 ft above a pressure gauge. Ignoring flow losses, what static pressure does the gauge read?",
  ["43.3 psi", "231 psi", "100 psi", "23.1 psi"],
  "1 ft of water = 0.433 psi. 100 ft × 0.433 = 43.3 psi. 231 comes from multiplying by 2.31 (feet per psi) instead.", "Hydraulics")
c("WS14", 4, "The static pressure at the water meter is 60 psi. A fixture is 23.1 ft above the meter. Ignoring flow losses, what is the static pressure at the fixture?",
  ["50 psi", "70 psi", "36.9 psi", "57.7 psi"],
  "Elevation loss = 23.1 ft ÷ 2.31 ft per psi = 10 psi (same as 23.1 × 0.433). 60 − 10 = 50 psi. Going up loses pressure, so 70 psi is wrong.", "Hydraulics")
c("WS15", 4, "A shower head flows at its maximum allowed rate. How much water does a 10-minute shower use?",
  ["25 gallons", "22 gallons", "16 gallons", "30 gallons"],
  "Maximum shower head flow = 2.5 gpm. 2.5 gpm × 10 min = 25 gallons. 22 gallons uses the 2.2 gpm faucet value.", "IPC 2018/2021 Table 604.4")
k("WS16", 4, "Which backflow preventer protects against a HIGH hazard under BOTH backpressure and backsiphonage?",
  ["Reduced pressure principle assembly (RPZ)", "Double check valve assembly", "Pressure vacuum breaker assembly", "Atmospheric vacuum breaker"],
  "The RPZ is rated for high or low hazard, backpressure or backsiphonage. The double check is low hazard only; vacuum breakers protect against backsiphonage only.", "IPC 2018/2021 Table 608.1")
k("WS17", 4, "A pressure vacuum breaker assembly protects against:",
  ["Backsiphonage only", "Backpressure only", "Backpressure and backsiphonage", "Low hazard backpressure only"],
  "A PVB (high or low hazard) protects against backsiphonage only. It must not be used where backpressure can occur.", "IPC 2018/2021 Table 608.1")
k("WS18", 4, "A double check valve assembly is approved for which degree of hazard?",
  ["Low hazard only", "High hazard only", "High or low hazard", "No hazard rating; backsiphonage only"],
  "The double check assembly is for low hazard (pollutants) under backpressure or backsiphonage. High hazard (contaminants) under backpressure needs an RPZ.", "IPC 2018/2021 Table 608.1")
k("WS19", 4, "How is an air gap measured?",
  ["Vertically from the lowest end of the outlet to the flood level rim", "Horizontally from the outlet to the nearest wall", "Vertically from the outlet to the bottom of the fixture", "From the top of the faucet body to the flood level rim"],
  "An air gap is the vertical distance from the lowest end of the supply outlet down to the flood level rim of the receptor.", "IPC 2018/2021 608.14.1")
k("WS20", 4, "Which device is used on a hose bibb to prevent backsiphonage through a garden hose?",
  ["Hose connection vacuum breaker (ASSE 1011)", "Antisiphon fill valve (ASSE 1002)", "Dual check valve (ASSE 1024)", "Pressure-reducing valve (ASSE 1003)"],
  "A hose connection vacuum breaker (ASSE 1011) threads onto the hose bibb. ASSE 1002 is the antisiphon fill valve in a water closet tank.", "IPC 2018/2021 Table 608.1")

# -*- coding: utf-8 -*-
# Part B: areas 5 Sanitary drainage, 6 Vents, 7 Traps, 8 Fuel gas, 9 Texas plumbing law.
# Option 0 is correct. All values from scratchpad/plumb/code_facts.md or plain arithmetic.

P = "IPC 2018/2021"
P21 = "IPC 2018/2021"   # ch.10 traps re-checked in 2018 text 2026-12-14: same
G = "IFGC 2018"
CA = "IFGC 2018 304.5.3.1, 304.6.1, 304.6.2"
OC = "Tex. Occ. Code"

# ───────────────────────── 5 SANITARY DRAINAGE ─────────────────────────
k("SD01", 5, "What is the minimum slope for a horizontal drain pipe 2 in. in diameter?",
  ["1/4 in. per foot", "1/8 in. per foot", "1/16 in. per foot", "1/2 in. per foot"],
  "Pipes 2-1/2 in. and smaller need at least 1/4 in. per foot. 1/8 in. per foot is the minimum for 3 in. to 6 in. pipe, not for 2 in.", f"{P} Table 704.1")
k("SD02", 5, "What is the minimum slope for a horizontal drain pipe 4 in. in diameter?",
  ["1/8 in. per foot", "1/4 in. per foot", "1/16 in. per foot", "3/8 in. per foot"],
  "Pipes from 3 in. to 6 in. need at least 1/8 in. per foot. 1/4 in. per foot is the minimum for 2-1/2 in. and smaller.", f"{P} Table 704.1")
k("SD03", 5, "What is the minimum slope for a horizontal drain pipe 8 in. in diameter or larger?",
  ["1/16 in. per foot", "1/8 in. per foot", "1/4 in. per foot", "1/32 in. per foot"],
  "Pipes 8 in. and larger need at least 1/16 in. per foot. 1/8 in. per foot is the row for 3 in. to 6 in. pipe.", f"{P} Table 704.1")
c("SD04", 5, "A 3 in. horizontal building drain is 40 ft long and is installed at the minimum slope. What is the minimum total fall from one end to the other?",
  ["5 in.", "10 in.", "2-1/2 in.", "4 in."],
  "Minimum slope for 3 in. pipe is 1/8 in. per foot. Fall = 40 ft x 1/8 in./ft = 5 in. Using 1/4 in./ft (the small-pipe row) gives 10 in., which is wrong for 3 in. pipe.", f"{P} Table 704.1")
c("SD05", 5, "A 2 in. horizontal drain is 24 ft long at the minimum slope. What is the minimum total fall?",
  ["6 in.", "3 in.", "12 in.", "1-1/2 in."],
  "Minimum slope for 2 in. pipe is 1/4 in. per foot. Fall = 24 ft x 1/4 in./ft = 6 in. Using 1/8 in./ft gives 3 in., which is the 3-6 in. pipe row.", f"{P} Table 704.1")
c("SD06", 5, "A 6 in. building sewer is 96 ft long at the minimum slope. What is the minimum total fall?",
  ["12 in.", "24 in.", "6 in.", "8 in."],
  "Minimum slope for 6 in. pipe is 1/8 in. per foot. Fall = 96 ft x 1/8 in./ft = 12 in. Using 1/4 in./ft gives 24 in.; using 1/16 in./ft gives 6 in.", f"{P} Table 704.1")
k("SD07", 5, "In horizontal drains and building drains, what is the maximum distance between cleanouts?",
  ["100 ft", "50 ft", "75 ft", "150 ft"],
  "Cleanouts in horizontal drains must be no more than 100 ft apart. The 400 ft spacing applies to manholes, not cleanouts.", f"{P} 708.1.1")
k("SD08", 5, "A cleanout is required near the junction of the building drain and the building sewer. If it is not at the junction, what is the maximum distance upstream it may be placed?",
  ["10 ft", "5 ft", "25 ft", "100 ft"],
  "The cleanout goes at the junction or within 10 ft upstream of it. 100 ft is the general spacing between cleanouts, not this location rule.", f"{P} 708.1.3")
k("SD09", 5, "A cleanout is required at each horizontal change of direction greater than:",
  ["45 degrees", "22-1/2 degrees", "60 degrees", "90 degrees"],
  "A cleanout is needed at each horizontal change of direction greater than 45 degrees. A 90-degree turn needs one, but so does any turn more than 45 degrees.", f"{P} 708.1.4")
k("SD10", 5, "What is the minimum clear space required in front of a 4 in. cleanout for rodding?",
  ["18 in.", "36 in.", "12 in.", "24 in."],
  "Cleanouts on pipe 6 in. and smaller need at least 18 in. of clearance in front. 36 in. is required only for pipe 8 in. and larger.", f"{P} 708.1.10")
k("SD11", 5, "What is the minimum clear space required in front of a 10 in. cleanout?",
  ["36 in.", "18 in.", "30 in.", "48 in."],
  "Cleanouts on pipe 8 in. and larger need at least 36 in. of clearance. 18 in. is the value for pipe 6 in. and smaller.", f"{P} 708.1.10")
k("SD12", 5, "How many drainage fixture units (dfu) are assigned to a lavatory?",
  ["1", "2", "1/2", "3"],
  "A lavatory is 1 dfu with a 1-1/4 in. trap. 1/2 dfu is a drinking fountain; 2 dfu is a kitchen sink or bathtub.", f"{P} Table 709.1")
k("SD13", 5, "How many dfu are assigned to a residential (domestic) clothes washer?",
  ["2", "3", "1", "4"],
  "A residential clothes washer is 2 dfu with a 2 in. trap. A commercial clothes washer is 3 dfu.", f"{P} Table 709.1")
k("SD14", 5, "How many dfu are assigned to a bathroom group with a 1.6 gallons-per-flush water closet?",
  ["5", "6", "3", "4"],
  "A bathroom group with a 1.6 gpf water closet is 5 dfu. If the water closet uses more than 1.6 gpf, the group is 6 dfu.", f"{P} Table 709.1")
k("SD15", 5, "How many dfu are assigned to a public-use 1.6 gpf gravity-tank water closet?",
  ["4", "3", "6", "5"],
  "A 1.6 gpf water closet is 4 dfu in public use and 3 dfu in private use. A public water closet over 1.6 gpf is 6 dfu.", f"{P} Table 709.1")
c("SD16", 5, "A house has 2 bathroom groups (1.6 gpf water closets), 1 kitchen sink, 1 domestic dishwasher and 1 residential clothes washer. What is the total dfu load?",
  ["16 dfu", "14 dfu", "18 dfu", "20 dfu"],
  "Bathroom groups 2 x 5 = 10; kitchen sink 2; dishwasher 2; clothes washer 2. Total = 10 + 2 + 2 + 2 = 16 dfu. The dishwasher is a separate fixture in Table 709.1. Forgetting it gives 14; using 6 dfu per bathroom group gives 18.", f"{P} Table 709.1")
c("SD17", 5, "A horizontal fixture branch serves 3 lavatories, 1 bathtub and 1 shower (5.7 gpm or less). No water closet is on the branch. What is the minimum pipe size?",
  ["2-1/2 in.", "2 in.", "1-1/2 in.", "3 in."],
  "Load = 3 x 1 + 2 + 2 = 7 dfu. A 2 in. horizontal fixture branch carries at most 6 dfu, so the next size, 2-1/2 in. (12 dfu), is required.", f"{P} Tables 709.1, 710.1(2)")
c("SD18", 5, "A building drain installed at 1/4 in. per foot must carry 50 dfu. What is the minimum size?",
  ["4 in.", "3 in.", "2-1/2 in.", "5 in."],
  "At 1/4 in./ft a 3 in. building drain carries at most 42 dfu, so 50 dfu needs 4 in. (216 dfu).", f"{P} Table 710.1(1)")
c("SD19", 5, "A building drain must carry 40 dfu and can only be installed at 1/8 in. per foot. What is the minimum size?",
  ["4 in.", "3 in.", "2-1/2 in.", "5 in."],
  "At 1/8 in./ft a 3 in. building drain carries only 36 dfu, so 40 dfu needs 4 in. The trap: at 1/4 in./ft a 3 in. drain (42 dfu) would have been enough.", f"{P} Table 710.1(1)")
k("SD20", 5, "What is the maximum dfu load on a 3 in. horizontal fixture branch?",
  ["20 dfu", "42 dfu", "48 dfu", "36 dfu"],
  "A 3 in. horizontal fixture branch carries at most 20 dfu. 42 dfu is a 3 in. building drain at 1/4 in./ft, and 48 dfu is a 3 in. stack with 3 or fewer branch intervals.", f"{P} Table 710.1(2)")
k("SD21", 5, "What is the maximum dfu load on a 4 in. building drain installed at 1/4 in. per foot?",
  ["216 dfu", "180 dfu", "160 dfu", "240 dfu"],
  "A 4 in. building drain at 1/4 in./ft carries 216 dfu. 180 dfu is the same pipe at 1/8 in./ft; 160 is a 4 in. horizontal fixture branch; 240 is a 4 in. stack.", f"{P} Table 710.1(1)")
c("SD22", 5, "A small building has only 1 private 1.6 gpf water closet and 1 lavatory (4 dfu total). What is the minimum size of the building drain?",
  ["3 in.", "2 in.", "2-1/2 in.", "4 in."],
  "By load alone, 4 dfu would fit in 2 in. pipe (21 dfu), but a building drain that serves a water closet must be at least 3 in.", f"{P} Table 710.1(1) note")
c("SD23", 5, "Each lavatory is 1 dfu. What is the maximum number of lavatories on a 1-1/2 in. horizontal fixture branch?",
  ["3", "4", "2", "6"],
  "A 1-1/2 in. horizontal fixture branch carries at most 3 dfu. 3 dfu / 1 dfu each = 3 lavatories. 4 dfu is the 1-1/2 in. stack value, and 6 dfu is a 2 in. branch.", f"{P} Tables 709.1, 710.1(2)")
c("SD24", 5, "A drainage stack with 2 branch intervals carries 30 dfu (no water closets). What is the minimum stack size?",
  ["3 in.", "2 in.", "4 in.", "1-1/2 in."],
  "For stacks with 3 or fewer branch intervals, 2 in. carries 10 dfu and 3 in. carries 48 dfu. 30 dfu is more than 10, so 3 in. is required.", f"{P} Table 710.1(2)")

# ───────────────────────── 6 VENTS ─────────────────────────
k("VN01", 6, "A vent terminal is within 10 ft horizontally of an openable window. What is the minimum height the vent must extend above the top of the window?",
  ["3 ft", "2 ft", "1 ft", "6 ft"],
  "A vent terminal within 10 ft horizontally of a door, openable window or air intake must be at least 3 ft above the top of that opening.", f"{P} 903.5")
k("VN02", 6, "A vent terminal does NOT have to be 3 ft above an openable window if it is more than how far away horizontally?",
  ["10 ft", "6 ft", "4 ft", "20 ft"],
  "The 3 ft rule applies when the vent is within 10 ft horizontally of the opening. Farther than 10 ft away, it does not apply.", f"{P} 903.5")
k("VN03", 6, "Which location is NOT allowed for a vent terminal?",
  ["Directly beneath an openable window", "15 ft horizontally from a door", "4 ft above the top of a window 5 ft away", "12 ft horizontally from an air intake"],
  "A vent terminal may never be directly beneath a door, openable window or air intake. The other choices meet the 10 ft / 3 ft rule.", f"{P} 903.5")
k("VN04", 6, "A separate vent stack is required for a drainage stack that has at least how many branch intervals?",
  ["5", "3", "4", "10"],
  "A vent stack is required for every drainage stack with 5 or more branch intervals.", f"{P} 904.2")
k("VN06", 6, "Where must a dry vent connect to a horizontal drain pipe?",
  ["Above the centerline of the drain", "Below the centerline of the drain", "At the bottom of the drain", "Anywhere on the side of the drain"],
  "A dry vent must connect above the centerline of the horizontal drain so waste does not run into and block the vent.", f"{P} 905.3")
k("VN07", 6, "A dry vent must rise to at least how high above the flood level rim of the highest trap it vents before it runs horizontally?",
  ["6 in.", "2 in.", "4 in.", "12 in."],
  "The dry vent must rise at least 6 in. above the flood level rim of the highest trap or trapped fixture it vents.", f"{P} 905.4")
k("VN08", 6, "What is the maximum distance from the trap to the vent for a 1-1/2 in. trap arm at 1/4 in. per foot?",
  ["6 ft", "5 ft", "8 ft", "12 ft"],
  "Table 909.1: 1-1/2 in. trap arm = 6 ft. 5 ft is the 1-1/4 in. row and 8 ft is the 2 in. row.", f"{P} Table 909.1")
k("VN09", 6, "What is the maximum distance from the trap to the vent for a 2 in. trap arm at 1/4 in. per foot?",
  ["8 ft", "6 ft", "12 ft", "5 ft"],
  "Table 909.1: 2 in. trap arm = 8 ft. 6 ft is the 1-1/2 in. row; 12 ft is the 3 in. row.", f"{P} Table 909.1")
k("VN10", 6, "What is the maximum distance from the trap to the vent for a 3 in. trap arm at 1/8 in. per foot?",
  ["12 ft", "8 ft", "16 ft", "10 ft"],
  "Table 909.1: 3 in. trap arm = 12 ft. 8 ft is the 2 in. row; 16 ft is the 4 in. row.", f"{P} Table 909.1")
k("VN11", 6, "What is the maximum distance from the trap to the vent for a 1-1/4 in. trap arm at 1/4 in. per foot?",
  ["5 ft", "6 ft", "3-1/2 ft", "8 ft"],
  "Table 909.1: 1-1/4 in. trap arm = 5 ft. 6 ft is the 1-1/2 in. row.", f"{P} Table 909.1")
k("VN12", 6, "What is the maximum distance from the trap to the vent for a 4 in. trap arm at 1/8 in. per foot?",
  ["16 ft", "12 ft", "20 ft", "10 ft"],
  "Table 909.1: 4 in. trap arm = 16 ft. 12 ft is the 3 in. row.", f"{P} Table 909.1")
c("VN13", 6, "A 1-1/2 in. trap arm is run at 1/4 in. per foot to the maximum distance allowed by Table 909.1. What is the total fall of the trap arm?",
  ["1-1/2 in.", "3/4 in.", "2 in.", "3 in."],
  "Maximum trap-to-vent distance for 1-1/2 in. is 6 ft. Fall = 6 ft x 1/4 in./ft = 1-1/2 in. Using 1/8 in./ft gives 3/4 in.", f"{P} Table 909.1")
c("VN14", 6, "The trap arm from the trap weir to the vent is 7 ft long and slopes 1/4 in. per foot. What is the minimum trap arm size?",
  ["2 in.", "1-1/2 in.", "1-1/4 in.", "3 in."],
  "1-1/4 in. allows 5 ft and 1-1/2 in. allows 6 ft, both less than 7 ft. 2 in. allows 8 ft, so 2 in. is the smallest size that works.", f"{P} Table 909.1")
k("VN15", 6, "An individual or branch-type air admittance valve must be located at least how high above the horizontal branch drain or fixture drain it vents?",
  ["4 in.", "6 in.", "2 in.", "12 in."],
  "Individual and branch-type AAVs: at least 4 in. above the horizontal branch drain or fixture drain. 6 in. is the rule for stack-type AAVs (above the flood level rim of the highest fixture).", f"{P} 918.4")
k("VN16", 6, "A stack-type air admittance valve must be located at least how high above the flood level rim of the highest fixture it vents?",
  ["6 in.", "4 in.", "12 in.", "2 in."],
  "Stack-type AAVs: at least 6 in. above the flood level rim of the highest fixture. 4 in. is the individual/branch-type rule.", f"{P} 918.4")

# ───────────────────────── 7 TRAPS ─────────────────────────
k("TR01", 7, "What is the minimum trap seal depth (do not consider exceptions)?",
  ["2 in.", "1 in.", "3 in.", "4 in."],
  "Trap seal must be at least 2 in. and not more than 4 in. 4 in. is the maximum, not the minimum.", f"{P21} 1002.4")
k("TR02", 7, "What is the maximum trap seal depth (do not consider exceptions)?",
  ["4 in.", "2 in.", "6 in.", "3 in."],
  "Trap seal must be at least 2 in. and not more than 4 in. A deeper seal holds solids and is harder to scour.", f"{P21} 1002.4")
c("TR03", 7, "On a trap, the outlet weir is 10 in. above the floor and the top of the dip (the highest point of the inside of the lower bend) is 7-1/2 in. above the floor. What is the trap seal, and does it meet code?",
  ["2-1/2 in.; meets code", "2-1/2 in.; too shallow", "17-1/2 in.; too deep", "1-1/2 in.; too shallow"],
  "Trap seal = weir height - top of dip = 10 - 7-1/2 = 2-1/2 in. This is between the 2 in. minimum and 4 in. maximum, so it complies.", f"{P21} 1002.4")
k("TR04", 7, "Which type of trap is prohibited?",
  ["S trap", "P trap", "Trap built into a water closet bowl", "Tubular P trap with slip joint at the inlet"],
  "S traps are prohibited because they can siphon their own seal. P traps and fixture-integral traps are allowed, and slip joints are allowed at a trap inlet.", f"{P21} 1002.3")
k("TR05", 7, "Which of these is prohibited (do not consider exceptions)?",
  ["A trap that depends on moving parts to keep its seal", "A P trap with a 2 in. seal", "A trap that is self-scouring", "A trap set level with respect to its seal"],
  "Traps with moving parts are prohibited, as are bell traps, crown-vented traps and drum traps. Traps must be self-scouring and set level.", f"{P21} 1002.2, 1002.3, 1002.7")
k("TR06", 7, "A trap installed in the building drain to serve the whole building (a building or house trap) is (do not consider exceptions):",
  ["Prohibited", "Required on every building drain", "Required only on commercial buildings", "Allowed if it has a cleanout"],
  "Building (house) traps are prohibited.", f"{P21} 1002.6")
k("TR07", 7, "What is the maximum vertical distance from a fixture outlet to the trap weir?",
  ["24 in.", "30 in.", "12 in.", "36 in."],
  "Vertical distance from the fixture outlet to the trap weir is at most 24 in. 30 in. is the maximum horizontal distance.", f"{P21} 1002.1")
k("TR08", 7, "What is the maximum horizontal distance from the centerline of a fixture outlet to the centerline of the trap inlet?",
  ["30 in.", "24 in.", "36 in.", "48 in."],
  "Horizontal distance is at most 30 in.; vertical distance from outlet to trap weir is at most 24 in.", f"{P21} 1002.1")
k("TR09", 7, "Where are slip joints allowed in a trap installation?",
  ["Only at the trap inlet, trap outlet and within the trap seal", "Anywhere in the drain if accessible", "Only in the vent piping", "Only in underground drains"],
  "Slip joints are allowed only on the trap inlet, trap outlet and within the trap seal, made with an elastomeric gasket.", f"{P21} 1002.2")
k("TR10", 7, "What is the minimum trap size for a shower (5.7 gpm or less)?",
  ["1-1/2 in.", "1-1/4 in.", "2 in.", "3 in."],
  "Table 709.1 gives a shower a 1-1/2 in. trap (2 dfu). 1-1/4 in. is the lavatory trap size.", f"{P} Table 709.1")
k("TR11", 7, "What is the minimum trap size for a lavatory?",
  ["1-1/4 in.", "1-1/2 in.", "1 in.", "2 in."],
  "Table 709.1 gives a lavatory a 1-1/4 in. trap (1 dfu). Kitchen sinks and bathtubs need 1-1/2 in.", f"{P} Table 709.1")
k("TR12", 7, "What is the minimum trap size for a floor drain?",
  ["2 in.", "1-1/2 in.", "3 in.", "1-1/4 in."],
  "Table 709.1 gives a floor drain a 2 in. trap (2 dfu). 1-1/2 in. is the trap size for a kitchen sink, bathtub or shower.", f"{P} Table 709.1")

# ───────────────────────── 8 FUEL GAS ─────────────────────────
k("FG01", 8, "What is the minimum burial depth below grade for underground gas piping (do not consider exceptions)?",
  ["12 in.", "6 in.", "18 in.", "24 in."],
  "Underground gas piping must be buried at least 12 in. below grade.", f"{G} 404.12")
k("FG02", 8, "Which test medium must NOT be used to pressure test gas piping?",
  ["Oxygen", "Air", "Nitrogen", "Carbon dioxide"],
  "Test with air, nitrogen, carbon dioxide or an inert gas. Oxygen is never allowed.", f"{G} 406.2")
c("FG03", 8, "Gas piping has a maximum working pressure of 5 psig. What is the minimum test pressure?",
  ["7.5 psig", "5 psig", "10 psig", "3 psig"],
  "Test pressure = at least 1.5 x working pressure, and not less than 3 psig. 1.5 x 5 = 7.5 psig, which is above 3 psig.", f"{G} 406.4.1")
c("FG04", 8, "Gas piping has a maximum working pressure of 0.5 psig. What is the minimum test pressure?",
  ["3 psig", "0.75 psig", "1.5 psig", "5 psig"],
  "1.5 x 0.5 = 0.75 psig, but the test pressure can never be less than 3 psig, so 3 psig is required.", f"{G} 406.4.1")
c("FG05", 8, "A gas piping system has a volume of 1,500 cu ft. What is the minimum test duration?",
  ["1-1/2 hours", "1/2 hour", "3 hours", "15 minutes"],
  "The test lasts at least 1/2 hour for each 500 cu ft. 1,500 / 500 = 3; 3 x 1/2 hour = 1-1/2 hours.", f"{G} 406.4.2")
k("FG06", 8, "What is the minimum test duration for gas piping in a single-family dwelling?",
  ["10 minutes", "15 minutes", "30 minutes", "1 hour"],
  "For a single-family dwelling, or a system under 10 cu ft, the minimum test is 10 minutes.", f"{G} 406.4.2")
k("FG07", 8, "Where is a sediment trap installed on a gas appliance supply?",
  ["Downstream of the shutoff valve, as close to the appliance inlet as practical", "Upstream of the shutoff valve at the meter", "At the highest point of the piping", "Only on outdoor appliances"],
  "The sediment trap goes downstream of the appliance shutoff valve, as close to the inlet as practical. It is a tee with a capped nipple in the bottom opening.", f"{G} 408.4")
k("FG08", 8, "An appliance shutoff valve must be in the same room as the appliance and no more than how far upstream of the union or connector?",
  ["6 ft", "3 ft", "10 ft", "4 ft"],
  "The shutoff valve must be in the same room and within 6 ft upstream of the union, connector or quick-disconnect it serves.", f"{G} 409.5.1")
k("FG09", 8, "What is the maximum support spacing for 1/2 in. steel gas pipe?",
  ["6 ft", "8 ft", "10 ft", "4 ft"],
  "Table 415.1: 1/2 in. steel = 6 ft; 3/4 in. and 1 in. = 8 ft; 1-1/4 in. and larger horizontal = 10 ft.", f"{G} Table 415.1")
k("FG10", 8, "Under the standard method, what minimum room volume is required per 1,000 Btu/h of appliance input for indoor combustion air?",
  ["50 cu ft", "100 cu ft", "20 cu ft", "40 cu ft"],
  "The standard method requires at least 50 cu ft of room volume for each 1,000 Btu/h of total appliance input.", "IFGC 2018 304.5.1")
c("FG11", 8, "A furnace and water heater in one room total 80,000 Btu/h. Using the standard method, what is the minimum room volume for indoor combustion air?",
  ["4,000 cu ft", "8,000 cu ft", "2,000 cu ft", "1,600 cu ft"],
  "Volume = 50 cu ft per 1,000 Btu/h. 80,000 / 1,000 = 80; 80 x 50 = 4,000 cu ft.", "IFGC 2018 304.5.1")
c("FG12", 8, "Appliances totaling 140,000 Btu/h get combustion air from another indoor room on the same story through two openings. What is the minimum free area of EACH opening?",
  ["140 sq in.", "100 sq in.", "35 sq in.", "70 sq in."],
  "Each opening: 1 sq in. per 1,000 Btu/h, minimum 100 sq in. 140,000 / 1,000 = 140 sq in., which is more than 100. 35 sq in. comes from wrongly using 1 per 4,000.", "IFGC 2018 304.5.3.1")
c("FG13", 8, "Appliances totaling 60,000 Btu/h get combustion air from another indoor room on the same story through two openings. What is the minimum free area of EACH opening?",
  ["100 sq in.", "60 sq in.", "15 sq in.", "30 sq in."],
  "1 sq in. per 1,000 Btu/h gives 60 sq in., but each opening must be at least 100 sq in., so 100 sq in. is required.", "IFGC 2018 304.5.3.1")
c("FG14", 8, "Appliances totaling 120,000 Btu/h get outdoor combustion air through two openings that open directly to the outdoors. What is the minimum free area of EACH opening?",
  ["30 sq in.", "60 sq in.", "40 sq in.", "120 sq in."],
  "Openings direct to outdoors (or through vertical ducts): 1 sq in. per 4,000 Btu/h. 120,000 / 4,000 = 30 sq in. 60 sq in. is the horizontal-duct rate (1 per 2,000).", "IFGC 2018 304.6.1")
c("FG15", 8, "Appliances totaling 100,000 Btu/h get outdoor combustion air through two horizontal ducts. What is the minimum free area of EACH duct opening?",
  ["50 sq in.", "25 sq in.", "100 sq in.", "33 sq in."],
  "Horizontal ducts: 1 sq in. per 2,000 Btu/h. 100,000 / 2,000 = 50 sq in. 25 sq in. is the direct/vertical rate (1 per 4,000).", "IFGC 2018 304.6.1")
c("FG16", 8, "Appliances totaling 150,000 Btu/h get outdoor combustion air through a single permanent opening. Based on input only, what is the minimum free area of the opening?",
  ["50 sq in.", "37.5 sq in.", "75 sq in.", "150 sq in."],
  "Single opening: 1 sq in. per 3,000 Btu/h. 150,000 / 3,000 = 50 sq in. (The opening also may not be smaller than the total area of the vent connectors.)", "IFGC 2018 304.6.2")

# ───────────────────────── 9 TEXAS PLUMBING LAW ─────────────────────────
k("TL01", 9, "Under the Texas Plumbing License Law, who may do plumbing work without a plumbing license?",
  ["A property owner working on his or her own homestead", "A helper working alone on a commercial job", "A handyman on a rental property", "Any person on a job under $500"],
  "A property owner does not need a license to do plumbing in his or her own homestead. The other people still need a license or registration.", f"{OC} 1301.051")
k("TL02", 9, "Under the Texas Plumbing License Law, plumbing work must be supervised and controlled by:",
  ["A person licensed under Chapter 1301", "The property owner", "The general contractor", "The city building official"],
  "No one may do plumbing unless they hold the proper license, registration or endorsement AND the work is supervised and controlled by a person licensed under Chapter 1301.", f"{OC} 1301.351(a)")
k("TL03", 9, "A company that advertises or offers to do plumbing work must secure the services of a:",
  ["Responsible master plumber", "Journeyman plumber", "Plumbing inspector", "Registered apprentice"],
  "A person who advertises or offers plumbing services must secure the services of a responsible master plumber.", f"{OC} 1301.351(a-2)")
k("TL04", 9, "A plumbing license has been expired for 60 days. To renew, the person pays:",
  ["1-1/2 times the renewal fee", "The normal renewal fee", "2 times the renewal fee", "3 times the renewal fee"],
  "Expired 90 days or less: 1-1/2 times the renewal fee. Expired more than 90 days but less than 2 years: 2 times the fee.", f"{OC} 1301.403")
c("TL05", 9, "Suppose the renewal fee is $100. A license has been expired for 6 months. What must the person pay to renew?",
  ["$200", "$150", "$100", "$300"],
  "6 months is more than 90 days but less than 2 years, so the fee is 2 x $100 = $200. $150 (1-1/2 times) applies only up to 90 days.", f"{OC} 1301.403")
k("TL06", 9, "A journeyman license expired last week. May the license holder keep working as a journeyman until it is renewed?",
  ["No; an expired license may not be used until it is renewed", "Yes, for up to 90 days", "Yes, if his employer is a master plumber", "Yes, for up to 2 years"],
  "An expired license may not be used to do work until it is renewed. The 90-day and 2-year limits only set the late renewal fee.", f"{OC} 1301.403")
k("TL07", 9, "How many hours of continuing professional education (CPE) are required each year to renew a plumbing license?",
  ["6 hours", "3 hours", "8 hours", "12 hours"],
  "At least 6 hours of CPE are required each year to renew a license or endorsement.", f"{OC} 1301.404(b)")
k("TL08", 9, "Of the required annual CPE hours, how many must cover health protection, energy conservation and water conservation?",
  ["3 hours", "6 hours", "1 hour", "2 hours"],
  "3 of the 6 required hours must be in health protection, energy conservation and water conservation.", f"{OC} 1301.404(b)")
k("TL09", 9, "Doing plumbing work without a required license is what type of criminal offense in Texas?",
  ["Class C misdemeanor", "Class A misdemeanor", "State jail felony", "Third-degree felony"],
  "Violating Chapter 1301 or its rules, working without a required license, or employing an unlicensed person for licensed work is a Class C misdemeanor.", f"{OC} 1301.508")
c("TL10", 9, "A violation continues for 4 days. What is the maximum total administrative penalty the board may assess?",
  ["$20,000", "$5,000", "$10,000", "$40,000"],
  "The maximum is $5,000 per violation, and each day is a separate violation. 4 days x $5,000 = $20,000.", f"{OC} 1301.702")

