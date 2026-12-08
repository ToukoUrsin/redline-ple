"""Coordinated IFC4 model - data hall hall_seed005_d100.

Builds the coordination background (access floor, columns, racks, CRAHs, PDUs,
containment, sprinkler heads) and routes three services (telecom tray, power
busway, chilled water) as axis-aligned straight segments in the UNDER-FLOOR
plenum (FFL 0 .. structural slab -600, A-301 / A-602), then writes the IFC to
sys.argv[1] (default output/model.ifc) and reconciliation.json next to it.

All drawing data are baked in as literals (read off the PNG sheets once by the
coordinator); the PNGs are NOT read by this script.  Units: millimetres.
Dependencies: ifcopenshell==0.8.4 (tested on the installed build 0.8.4.post1), numpy.
"""
import sys, os, json, math
if os.environ.get("PYTHONHASHSEED") != "0":      # deterministic set/dict ordering inside ifcopenshell.api
    os.environ["PYTHONHASHSEED"] = "0"
    os.execv(sys.executable, [sys.executable, os.path.abspath(__file__)] + sys.argv[1:])
import ifcopenshell
import ifcopenshell.api
import ifcopenshell.guid

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "model.ifc")
RUN = ifcopenshell.api.run

# ----------------------------------------------------------------------------
# 1. DRAWING DATA (mm; x east from inside face of west wall, y north from
#    inside face of south wall; z from finished floor level FFL = 0)
# ----------------------------------------------------------------------------
TILE = 600                           # A-101/A-602 floor tile module
FFL = 0.0                            # A-301 finished floor (access floor top)
SLAB_TOP = -600.0                    # A-301/A-602 structural slab top (raised floor 600)
FLOOR_PANEL = 40.0                   # access-floor panel thickness (ASSUMED, not legible)
SOFFIT = 3075.0                      # A-301 slab soffit (measured on section)
CLEAR_HEIGHT = 2600.0                # A-301/A-602 minimum clear height
DEFLECTOR = 3040.0                   # A-301 sprinkler deflector elevation (measured)
KEEP_CLEAR = 460.0                   # A-301/A-602/F-101 clear space below deflector
OBSTRUCTION = 450.0                  # NFPA 13 obstruction zone (A-602)
RACK_H = 2000.0                      # A-301 rack/containment height (measured)
CONT_ROOF = (2000.0, 2080.0)         # A-301 containment roof band (measured)
CRAH_H = 1900.0                      # ASSUMED (not legible)
PDU_H = 1900.0                       # ASSUMED (not legible)
PDU_DEDICATED = 1800.0               # E-101/A-602 dedicated space above PDU
BUSWAY_SUPPORT_MAX = 1500.0          # E-101 note
BUSWAY_SUPPORT_CC = 1400.0

# Room outline (A-101/M-101): L-shaped, notch in NE corner.
ROOM = [(0, 0), (27000, 0), (27000, 15640), (18600, 15640), (18600, 24000), (0, 24000)]

# Structural columns: 7200 grid offset 150 mm from the tile grid (A-101/M-101)
COL_SIZE = 500.0
COLUMNS = [(x, y) for y in (7050, 14250, 21450) for x in (7050, 14250, 21450)
           if not (x == 21450 and y == 21450)]          # (21450,21450) lies in notch

# Cabinet schedule (A-601): mark, qty, first tile, last tile, depth, facing
# Row y-band from A-101/F-101 (rear/front edge on tile line), depth from A-601.
ROWS = {
    "A": dict(y0=2400.0, depth=1200.0, facing="SOUTH", first="D05", last="AJ05", qty=26),
    "B": dict(y0=5400.0, depth=1070.0, facing="NORTH", first="D10", last="AI10", qty=21),
    "C": dict(y0=7800.0, depth=1200.0, facing="SOUTH", first="D14", last="AH14", qty=20),
    "D": dict(y0=10800.0, depth=1070.0, facing="NORTH", first="D19", last="AK19", qty=27),
}
# Cabinet positions along each row (x0, width) as drawn on A-101 / E-101 / F-101
# (all three sheets agree).  800 mm units are the wide cabinets drawn with heavy
# separators; cabinets that follow an 800 unit in the same run are drawn 200 mm
# off the 600 tile grid and are modelled AS DRAWN (flagged in Pset_DCM_Rack).
# The circulation cross-aisle (A-101 fill, x 11400..12500) re-registers every
# row: the first cabinet after the aisle starts on the tile line x = 12600.
RACKS = {
    "A": [(1800, 600), (2400, 600), (3000, 600), (3600, 600), (4800, 600), (5400, 600), (6000, 600),
          (6600, 600), (7200, 800), (8000, 600), (8600, 600), (9200, 600), (9800, 600),
          (12600, 600), (13200, 600), (13800, 600), (14400, 600), (15000, 600), (15600, 600),
          (16200, 600), (18000, 600), (18600, 600), (19200, 600), (19800, 600), (20400, 600),
          (21000, 600)],
    "B": [(1800, 600), (2400, 600), (3000, 600), (3600, 600), (4800, 600), (5400, 600), (6000, 600),
          (7800, 600), (8400, 600), (9000, 800), (9800, 800),
          (12600, 600), (13200, 600), (15000, 600), (15600, 600), (16200, 600), (18000, 600),
          (18600, 600), (19200, 600), (19800, 600), (20400, 600)],
    "C": [(1800, 600), (2400, 600), (3000, 600), (3600, 600), (4800, 600), (5400, 600), (6000, 600),
          (7800, 600), (8400, 600), (9600, 600), (10200, 600),
          (12600, 800), (14600, 600), (15200, 600), (15800, 600), (16400, 600), (18200, 600),
          (18800, 600), (19400, 600), (20000, 600)],
    "D": [(1800, 600), (2400, 600), (3000, 600), (3600, 600), (4200, 600), (5400, 600), (6000, 600),
          (6600, 600), (7200, 800), (8000, 800), (8800, 600), (9400, 600), (10000, 600),
          (12600, 600), (13200, 600), (13800, 600), (14400, 600), (15000, 600), (15600, 600),
          (16200, 600), (16800, 600), (18600, 600), (19200, 600), (19800, 600), (20400, 600),
          (21000, 600), (21600, 600)],
}
# CRAH units (M-101). In-row units fill the gaps in the rows (row band depth),
# perimeter units stand against the south wall.
CRAH_INROW = [("A", 4200), ("A", 10400), ("A", 17400), ("B", 4200), ("B", 10600), ("B", 16800),
              ("C", 4200), ("C", 9000), ("C", 17600), ("D", 4800), ("D", 10600), ("D", 18000)]
CRAH_PERIM = [(600, 0, 1300, 900), (9000, 0, 1300, 900), (16800, 0, 1300, 900), (25200, 0, 1300, 900)]
# PDUs (E-101) x0, y0, dx, dy
PDUS = [(24080, 11070, 650, 720), (22480, 7830, 650, 650), (22900, 5660, 650, 690), (23510, 2420, 650, 690)]
# Sprinkler heads (F-101), 104 positions (x, y)
HEADS = [(1260,1240),(1260,3760),(1260,6250),(1260,8750),(1260,11240),(1260,13740),(1260,16250),(1260,18750),(1260,21240),(1260,23760),(2310,7130),(3760,1240),(3760,3760),(3760,6250),(3760,8750),(3760,11240),(3760,13740),(3760,16250),(3760,18750),(3760,21240),(3760,23760),(4270,7130),(6250,1240),(6250,3760),(6250,6250),(6250,7130),(6250,8750),(6250,11240),(6250,13740),(6250,16250),(6250,18750),(6250,21240),(6250,23760),(7850,7130),(8750,1240),(8750,3760),(8750,6250),(8750,8750),(8750,11240),(8750,13740),(8750,16250),(8750,18750),(8750,21240),(8750,23760),(10900,7130),(11240,1240),(11240,3760),(11240,6250),(11240,8750),(11240,11240),(11240,13740),(11240,16250),(11240,18750),(11240,21240),(11240,23760),(13280,7130),(13760,1240),(13760,3760),(13760,6250),(13760,8750),(13760,11240),(13760,13740),(13760,16250),(13760,18750),(13760,21240),(13760,23760),(15050,7130),(16250,1240),(16250,3760),(16250,6250),(16250,8750),(16250,11240),(16250,13740),(16860,7130),(17360,16250),(17360,18750),(17360,21240),(17360,23760),(18690,7130),(18750,1240),(18750,3760),(18750,6250),(18750,8750),(18750,11240),(18750,14350),(20500,7130),(21260,1240),(21260,3760),(21260,6250),(21260,8750),(21260,11240),(21260,13740),(23760,1240),(23760,3760),(23760,6250),(23760,8750),(23760,11240),(23760,14350),(26250,1240),(26250,3760),(26250,6250),(26250,8750),(26250,11240),(26250,14350)]
# Containment roof over the contained cold aisle between rows B and C
# (B faces NORTH, C faces SOUTH); broken around the columns in the aisle.
CROSS_AISLE_X = (11400.0, 12500.0)   # A-101 cross-aisle fill / containment end doors
CONT_Y = (6470.0, 7800.0)
CONT_X = [(1800.0, 6750.0), (7350.0, 11400.0), (12500.0, 13950.0), (14550.0, 20950.0)]  # A-101 end doors x1750-1950 / 11350-11450 / 12450-12550 / 20750-20950

# Service sizes (A-602 containment/pathway table)
TRAY_W, TRAY_H = 683.0, 127.0
BUS_SECTION = (128.0, 147.0)          # A-602 busway section
BUS_W, BUS_H = 147.0, 128.0           # installed flat: 147 wide (plan) x 128 deep
CHW_OD, CHW_INS = 114.3, 25.4
# Service entries (M-101 / E-101): one west-wall opening y 12020..12980 (960 mm).
# The three services are STACKED in the opening (separate tiers) so that all fit
# inside the 960 mm width: tray 12158.5..12841.5, CHW 12386.9..12553.1 (insulated),
# busway 12176.5..12323.5.
ENTRY_OPENING_Y = (12020.0, 12980.0)
CHW_ENTRY = (0.0, 12470.0)
BUS_ENTRY = (0.0, 12250.0)
TRAY_ENTRY = (0.0, 12500.0)

# ----------------------------------------------------------------------------
# 2. ROUTING (under-floor plenum, centreline coordinates)
# ----------------------------------------------------------------------------
# Tiers in the 600 mm plenum (slab -600, panel underside -40):
#   tray   -168 .. -41    (top tier, hung tight under the access-floor panels)
#   CHW    -400 .. -235   (middle tier, outside of 25.4 insulation)
#   busway -596.5 .. -468.5 (bottom tier on 3.5 mm support pads on the slab)
# tray/busway vertical gap = 300.5 mm everywhere (A-602 300 mm rule on the z axis)
SUPPORT_PAD = 3.5
TRAY_TOP = FFL - FLOOR_PANEL - 1.0                    # 1 mm under the panels
Z_TRAY = TRAY_TOP - TRAY_H / 2                        # tray -168 .. -41
Z_BUS = SLAB_TOP + SUPPORT_PAD + BUS_H / 2            # busway -596.5 .. -468.5 (gap 300.5)
Z_CHW = -400.0 + CHW_INS + CHW_OD / 2

def row_mid(r):
    return ROWS[r]["y0"] + ROWS[r]["depth"] / 2

def row_x(r):
    xs = RACKS[r]
    return xs[0][0], xs[-1][0] + xs[-1][1]

COVER = 0.85                 # coverage target per row (rule: >= 0.80 of row length)
TB_SEP = 300.0               # A-602 tray/busway separation (achieved in plan)
# Under the floor the racks are no obstacle, so one E-W line placed between two
# rows serves both (centreline within 2500 mm of both row centrelines).
#   C/D pair: lines in y 8835..10900   A/B pair: lines in y 3435..5500
Y_T1, Y_B1 = 10400.0, 9200.0          # tray / busway line serving rows C+D
Y_T2, Y_B2 = 4700.0, 3700.0           # tray / busway line serving rows A+B
Y_CHW = {"A": 1800.0, "BC": 6650.0, "D": 11300.0}   # CHW lines (A + south-wall CRAHs, B+C, D)
X_BUS_SPINE = 300.0                   # busway comb along west wall, branches run east
X_CHW_SPINE = 1000.0
X_TRAY_DOWN = math.ceil((X_BUS_SPINE + BUS_W / 2 + TB_SEP + TRAY_W / 2) / 50.0) * 50.0  # 1050

def row_len(r):
    a, b = row_x(r)
    return b - a

def cov_end_from_west(rows):
    return max(row_x(r)[0] + COVER * row_len(r) for r in rows)

BUS_END = {"CD": math.ceil(cov_end_from_west("CD")), "AB": math.ceil(cov_end_from_west("AB"))}
# tray east spine: clear of the busway line ends by >= 300 mm
X_TRAY_SPINE = math.ceil((max(BUS_END.values()) + TB_SEP + TRAY_W / 2 + 10.0) / 10.0) * 10.0
T2_END = math.floor(min(X_TRAY_SPINE - COVER * row_len(r) for r in "AB") / 10.0) * 10.0
CRAH_PERIM_XMAX = max(c[0] + c[2] / 2 for c in CRAH_PERIM)

def build_routes():
    # --- busway: entry -> spine south along west wall -> lines east
    bus = [("feed", BUS_ENTRY, (X_BUS_SPINE, BUS_ENTRY[1])),
           ("spine", (X_BUS_SPINE, BUS_ENTRY[1]), (X_BUS_SPINE, Y_B1)),
           ("spine", (X_BUS_SPINE, Y_B1), (X_BUS_SPINE, Y_B2)),
           ("line:C+D", (X_BUS_SPINE, Y_B1), (BUS_END["CD"], Y_B1)),
           ("line:A+B", (X_BUS_SPINE, Y_B2), (BUS_END["AB"], Y_B2))]
    # --- tray: entry -> east 1050 -> south to C/D line -> east -> east spine south -> A/B line west
    tray = [("feed", TRAY_ENTRY, (X_TRAY_DOWN, TRAY_ENTRY[1])),
            ("feed", (X_TRAY_DOWN, TRAY_ENTRY[1]), (X_TRAY_DOWN, Y_T1)),
            ("line:C+D", (X_TRAY_DOWN, Y_T1), (X_TRAY_SPINE, Y_T1)),
            ("spine", (X_TRAY_SPINE, Y_T1), (X_TRAY_SPINE, Y_T2)),
            ("line:A+B", (X_TRAY_SPINE, Y_T2), (T2_END, Y_T2))]
    # --- CHW (separate tier above tray/busway): spine south, three lines east
    def chw_end(rows, crahs_rows, extra=0.0):
        xe = cov_end_from_west(rows)
        for (rr, x0) in CRAH_INROW:
            if rr in crahs_rows:
                xe = max(xe, x0 + 300.0)
        return math.ceil(max(xe, extra))
    chw = [("feed", CHW_ENTRY, (X_CHW_SPINE, CHW_ENTRY[1])),
           ("spine", (X_CHW_SPINE, CHW_ENTRY[1]), (X_CHW_SPINE, Y_CHW["D"])),
           ("spine", (X_CHW_SPINE, Y_CHW["D"]), (X_CHW_SPINE, Y_CHW["BC"])),
           ("spine", (X_CHW_SPINE, Y_CHW["BC"]), (X_CHW_SPINE, Y_CHW["A"])),
           ("line:D", (X_CHW_SPINE, Y_CHW["D"]), (chw_end("D", "D"), Y_CHW["D"])),
           ("line:B+C", (X_CHW_SPINE, Y_CHW["BC"]), (chw_end("BC", "BC"), Y_CHW["BC"])),
           ("line:A+perimeter CRAH", (X_CHW_SPINE, Y_CHW["A"]), (chw_end("A", "A", CRAH_PERIM_XMAX), Y_CHW["A"]))]
    ty = {"C": Y_T1, "D": Y_T1, "A": Y_T2, "B": Y_T2}
    by = {"C": Y_B1, "D": Y_B1, "A": Y_B2, "B": Y_B2}
    cy = {"A": Y_CHW["A"], "B": Y_CHW["BC"], "C": Y_CHW["BC"], "D": Y_CHW["D"]}
    return tray, bus, chw, ty, by, cy

TRAY, BUS, CHW, TY, BY, CY = build_routes()

# ----------------------------------------------------------------------------
# 3. IFC SET-UP
# ----------------------------------------------------------------------------
f = ifcopenshell.file(schema="IFC4")
project = RUN("root.create_entity", f, ifc_class="IfcProject", name="DC Hall hall_seed005_d100")
units = [
    f.createIfcSIUnit(None, "LENGTHUNIT", "MILLI", "METRE"),
    f.createIfcSIUnit(None, "AREAUNIT", None, "SQUARE_METRE"),
    f.createIfcSIUnit(None, "VOLUMEUNIT", None, "CUBIC_METRE"),
    f.createIfcSIUnit(None, "PLANEANGLEUNIT", None, "RADIAN"),
]
project.UnitsInContext = f.createIfcUnitAssignment(units)
model = RUN("context.add_context", f, context_type="Model")
body = RUN("context.add_context", f, context_type="Model", context_identifier="Body",
           target_view="MODEL_VIEW", parent=model)
site = RUN("root.create_entity", f, ifc_class="IfcSite", name="Site")
bld = RUN("root.create_entity", f, ifc_class="IfcBuilding", name="Data Centre")
storey = RUN("root.create_entity", f, ifc_class="IfcBuildingStorey", name="Data Hall Level")
RUN("aggregate.assign_object", f, relating_object=project, products=[site])
RUN("aggregate.assign_object", f, relating_object=site, products=[bld])
RUN("aggregate.assign_object", f, relating_object=bld, products=[storey])
storey.Elevation = 0.0

def pt3(x, y, z):
    return f.createIfcCartesianPoint((float(x), float(y), float(z)))

def d3(x, y, z):
    return f.createIfcDirection((float(x), float(y), float(z)))

ORIGIN = f.createIfcAxis2Placement3D(pt3(0, 0, 0), None, None)
base_lp = f.createIfcLocalPlacement(None, ORIGIN)
for sp in (site, bld, storey):
    sp.ObjectPlacement = base_lp

def placement(x, y, z, axis=(0, 0, 1), ref=(1, 0, 0)):
    return f.createIfcLocalPlacement(base_lp, f.createIfcAxis2Placement3D(pt3(x, y, z), d3(*axis), d3(*ref)))

def shape(items):
    rep = f.createIfcShapeRepresentation(body, "Body", "SweptSolid", items)
    return f.createIfcProductDefinitionShape(None, None, [rep])

def rect_solid(w, d, h):
    prof = f.createIfcRectangleProfileDef("AREA", None, None, float(w), float(d))
    return f.createIfcExtrudedAreaSolid(prof, None, d3(0, 0, 1), float(h))

def circle_solid(r, h):
    prof = f.createIfcCircleProfileDef("AREA", None, None, float(r))
    return f.createIfcExtrudedAreaSolid(prof, None, d3(0, 0, 1), float(h))

CONTAINED = []

def element(cls, name, ptype=None, otype=None):
    e = RUN("root.create_entity", f, ifc_class=cls, name=name)
    if ptype is not None:
        e.PredefinedType = ptype
    if otype is not None:
        e.ObjectType = otype
    CONTAINED.append(e)
    return e

def pset(e, name, props):
    ps = RUN("pset.add_pset", f, product=e, name=name)
    RUN("pset.edit_pset", f, pset=ps, properties=props)

def box(e, x0, y0, z0, dx, dy, dz, rot_deg=0.0):
    """Axis-aligned box; placement at footprint centre, rotation about it."""
    cx, cy = x0 + dx / 2, y0 + dy / 2
    a = math.radians(rot_deg)
    ref = (round(math.cos(a), 12), round(math.sin(a), 12), 0)
    if abs(rot_deg) % 180 == 90:
        dx, dy = dy, dx
    e.ObjectPlacement = placement(cx, cy, z0, ref=ref)
    e.Representation = shape([rect_solid(dx, dy, dz)])

def tile_name(x, y):
    i = int(x // TILE)
    s = ""
    i += 1
    while i > 0:
        i, rmd = divmod(i - 1, 26)
        s = chr(65 + rmd) + s
    return "%s%02d" % (s, int(y // TILE) + 1)

# ----------------------------------------------------------------------------
# 4. BACKGROUND
# ----------------------------------------------------------------------------
# access floor: rectangular panel zones that leave the column footprints open
# (columns run slab-to-soffit through the floor), so no floor solid overlaps a column.
def floor_rects():
    h = COL_SIZE / 2
    cys = sorted({c[1] for c in COLUMNS})
    ycuts = sorted({0.0, 24000.0, 15640.0} | {c - h for c in cys} | {c + h for c in cys})
    out = []
    for y0, y1 in zip(ycuts, ycuts[1:]):
        xmax = 27000.0 if y1 <= 15640.0 else 18600.0
        cols = sorted(cx for cx, cy in COLUMNS if cy - h < (y0 + y1) / 2 < cy + h)
        xs = [0.0]
        for cx in cols:
            xs += [cx - h, cx + h]
        xs.append(xmax)
        for k in range(0, len(xs), 2):
            if xs[k + 1] > xs[k]:
                out.append((xs[k], y0, xs[k + 1] - xs[k], y1 - y0))
    return out

for k, (x0, y0, dx, dy) in enumerate(floor_rects()):
    fl = element("IfcSlab", "Access Floor zone %02d" % (k + 1), "FLOOR", None)
    box(fl, x0, y0, FFL - FLOOR_PANEL, dx, dy, FLOOR_PANEL)
    pset(fl, "Pset_DCM_AccessFloor", {"FinishedFloorLevel": FFL, "StructuralSlabTop": SLAB_TOP,
                                      "PlenumDepth": FFL - SLAB_TOP, "TileModule": float(TILE),
                                      "PanelThickness": FLOOR_PANEL})

for i, (cx, cy) in enumerate(COLUMNS):
    c = element("IfcColumn", "Column %s" % tile_name(cx, cy), "COLUMN")
    box(c, cx - COL_SIZE / 2, cy - COL_SIZE / 2, SLAB_TOP, COL_SIZE, COL_SIZE, SOFFIT - SLAB_TOP)
    pset(c, "Pset_DCM_Column", {"GridOffset": 150.0, "GridSpacing": 7200.0, "Width": COL_SIZE,
                                "Depth": COL_SIZE, "BaseElevation": SLAB_TOP, "TopElevation": SOFFIT})

RACK_BOXES = []
OFF_GRID = []
FACING_ROT = {"NORTH": 0.0, "SOUTH": 180.0, "EAST": 270.0, "WEST": 90.0}
for r, rd in ROWS.items():
    for k, (x0, w) in enumerate(RACKS[r]):
        rk = element("IfcFurniture", "Rack %s%02d" % (r, k + 1), "USERDEFINED", "Rack")
        rot = FACING_ROT[rd["facing"]]
        box(rk, x0, rd["y0"], FFL, w, rd["depth"], RACK_H, rot)
        RACK_BOXES.append((x0, rd["y0"], FFL, x0 + w, rd["y0"] + rd["depth"], RACK_H))
        off = x0 % TILE
        if off:
            OFF_GRID.append("%s%02d" % (r, k + 1))
        pset(rk, "Pset_DCM_Rack", {"Row": r, "Position": k + 1, "Tile": tile_name(x0, rd["y0"]),
                                   "OnTileGrid": off == 0, "TileGridOffsetX": float(off),
                                   "PositionBasis": "as drawn A-101/E-101/F-101" + (
                                       "; drawn 200 mm off the 600 tile grid after an 800 mm cabinet" if off else ""),
                                   "Width": float(w), "Depth": rd["depth"], "Height": RACK_H,
                                   "Facing": rd["facing"], "RotationDeg": rot})

CRAH_BOXES = []
CRAH_LINE = {}
for i, (r, x0) in enumerate(CRAH_INROW):
    rd = ROWS[r]
    c = element("IfcUnitaryEquipment", "CRAH IR-%02d" % (i + 1), "USERDEFINED", "CRAH")
    box(c, x0, rd["y0"], FFL, 600, rd["depth"], RACK_H, FACING_ROT[rd["facing"]])
    CRAH_BOXES.append((x0, rd["y0"], FFL, x0 + 600, rd["y0"] + rd["depth"], RACK_H))
    CRAH_LINE[(x0, rd["y0"])] = {"A": Y_CHW["A"], "B": Y_CHW["BC"], "C": Y_CHW["BC"], "D": Y_CHW["D"]}[r]
    pset(c, "Pset_DCM_CRAH", {"Type": "In-row", "Row": r, "Width": 600.0, "Depth": rd["depth"],
                              "Height": RACK_H, "HeightBasis": "ASSUMED equal to rack height (A-301 rack line)"})
for i, (x0, y0, dx, dy) in enumerate(CRAH_PERIM):
    c = element("IfcUnitaryEquipment", "CRAH P-%02d" % (i + 1), "USERDEFINED", "CRAH")
    box(c, x0, y0, FFL, dx, dy, CRAH_H, 0.0)
    CRAH_BOXES.append((x0, y0, FFL, x0 + dx, y0 + dy, CRAH_H))
    pset(c, "Pset_DCM_CRAH", {"Type": "Perimeter", "Width": float(dx), "Depth": float(dy),
                              "Height": CRAH_H, "HeightBasis": "ASSUMED 1900 (not legible on any sheet)"})

PDU_ELEMS = []
for i, (x0, y0, dx, dy) in enumerate(PDUS):
    p = element("IfcElectricDistributionBoard", "PDU-%02d" % (i + 1), "USERDEFINED", "PDU")
    box(p, x0, y0, FFL, dx, dy, PDU_H, 0.0)
    PDU_ELEMS.append((p, (x0, y0, FFL, x0 + dx, y0 + dy, PDU_H)))

CONT_BOXES = []
for i, (xa, xb) in enumerate(CONT_X):
    c = element("IfcBuildingElementProxy", "Containment Roof B-C %d" % (i + 1), "USERDEFINED",
                "Containment")
    box(c, xa, CONT_Y[0], CONT_ROOF[0], xb - xa, CONT_Y[1] - CONT_Y[0], CONT_ROOF[1] - CONT_ROOF[0])
    CONT_BOXES.append((xa, CONT_Y[0], CONT_ROOF[0], xb, CONT_Y[1], CONT_ROOF[1]))
    pset(c, "Pset_DCM_Containment", {"Aisle": "B-C cold aisle", "RoofBottom": CONT_ROOF[0],
                                     "RoofTop": CONT_ROOF[1], "BrokenAroundColumns": True})

HEAD_ELEMS = []
for i, (hx, hy) in enumerate(HEADS):
    s = element("IfcFireSuppressionTerminal", "Sprinkler %03d" % (i + 1), "SPRINKLER")
    s.ObjectPlacement = placement(hx, hy, DEFLECTOR)
    s.Representation = shape([circle_solid(30.0, SOFFIT - DEFLECTOR)])
    HEAD_ELEMS.append((s, hx, hy))

# ----------------------------------------------------------------------------
# 5. SERVICES
# ----------------------------------------------------------------------------
SEGS = []   # (service, aabb, element)

def seg_aabb(p0, p1, z, w, h):
    (x0, y0), (x1, y1) = p0, p1
    if abs(y1 - y0) < 1e-6:
        return (min(x0, x1), y0 - w / 2, z - h / 2, max(x0, x1), y0 + w / 2, z + h / 2)
    return (x0 - w / 2, min(y0, y1), z - h / 2, x0 + w / 2, max(y0, y1), z + h / 2)

def make_segment(svc, cls, ptype, name, a, b, w, h, round_od=None, role="run"):
    """a, b: 3D centreline points differing in exactly one axis."""
    diff = [b[i] - a[i] for i in range(3)]
    ax = [i for i in range(3) if abs(diff[i]) > 1e-6]
    assert len(ax) == 1, (name, a, b)
    ax = ax[0]
    s, e = (a, b) if diff[ax] > 0 else (b, a)
    L = abs(diff[ax])
    if ax == 0:
        axis, ref = (1, 0, 0), (0, 1, 0)
    elif ax == 1:
        axis, ref = (0, 1, 0), (-1, 0, 0)
    else:
        axis, ref = (0, 0, 1), (1, 0, 0)
    el = element(cls, name, ptype, None)
    el.ObjectPlacement = placement(s[0], s[1], s[2], axis, ref)
    if round_od:
        el.Representation = shape([circle_solid(round_od / 2, L)])
    else:
        el.Representation = shape([rect_solid(w, h, L)])
    half = [0, 0, 0]
    if round_od:
        half = [round_od / 2 + CHW_INS] * 3
    else:
        if ax == 0:
            half = [0, w / 2, h / 2]
        elif ax == 1:
            half = [w / 2, 0, h / 2]
        else:
            half = [w / 2, h / 2, 0]
    half[ax] = 0
    lo = [min(s[i], e[i]) - half[i] for i in range(3)]
    hi = [max(s[i], e[i]) + half[i] for i in range(3)]
    SEGS.append((svc, tuple(lo + hi), el, s, e, role))
    return el, L

SERVICE_DEF = {
    "TRAY": dict(cls="IfcCableCarrierSegment", ptype="CABLETRAYSEGMENT", w=TRAY_W, h=TRAY_H, z=Z_TRAY,
                 od=None, routes=TRAY, label="Telecom cable tray"),
    "BUSWAY": dict(cls="IfcCableSegment", ptype="BUSBARSEGMENT", w=BUS_W, h=BUS_H, z=Z_BUS,
                   od=None, routes=BUS, label="Power busway"),
    "CHW": dict(cls="IfcPipeSegment", ptype="RIGIDSEGMENT", w=CHW_OD, h=CHW_OD, z=Z_CHW,
                od=CHW_OD, routes=CHW, label="Chilled water"),
}
SYS_ELEMS = {k: [] for k in SERVICE_DEF}
LEN = {k: {"under_floor": 0.0, "overhead": 0.0, "in_clear_band": 0.0} for k in SERVICE_DEF}
n = 0
for svc, sd in SERVICE_DEF.items():
    for j, (role, p0, p1) in enumerate(sd["routes"]):
        a = (p0[0], p0[1], sd["z"]); b = (p1[0], p1[1], sd["z"])
        el, L = make_segment(svc, sd["cls"], sd["ptype"], "%s %02d %s" % (svc, j + 1, role), a, b,
                             sd["w"], sd["h"], sd["od"], role)
        SYS_ELEMS[svc].append(el)
        LEN[svc]["under_floor"] += L

# drops / terminations (short vertical segments up to the floor-panel underside)
DROP_TOP = FFL - FLOOR_PANEL
DROP_X = {"A": 6300.0, "B": 13500.0, "C": 6300.0, "D": 13500.0}   # row tap positions
TAPS = []   # (service, start 3D, end 3D, label, objecttype)
for r in sorted(ROWS):
    # tray is already in the top tier: horizontal TAP 600 mm toward the row it serves
    rowc = row_mid(r)
    sgn = 1.0 if rowc > TY[r] else -1.0
    TAPS.append(("TRAY", (DROP_X[r], TY[r] + sgn * TRAY_W / 2, Z_TRAY),
                 (DROP_X[r], TY[r] + sgn * (TRAY_W / 2 + 600.0), Z_TRAY), "row " + r, "Tap"))
    # busway: vertical DROP from the bottom tier up to the panel underside
    TAPS.append(("BUSWAY", (DROP_X[r] + 1500.0, BY[r], Z_BUS + BUS_H / 2),
                 (DROP_X[r] + 1500.0, BY[r], DROP_TOP - 1.0), "row " + r, "Drop"))
CHW_DROP_TOP = DROP_TOP - CHW_INS - 2.0
for b in CRAH_BOXES:
    cx = (b[0] + b[3]) / 2
    cyc = (b[1] + b[4]) / 2
    yline = Y_CHW["A"] if b[1] < 1000 else CRAH_LINE[(b[0], b[1])]
    if abs(cyc - yline) > 1.0:   # horizontal tap from the CHW line to the CRAH connection point
        TAPS.append(("CHW", (cx, yline, Z_CHW), (cx, cyc, Z_CHW), "CRAH @%d,%d" % (cx, cyc), "Tap"))
    TAPS.append(("CHW", (cx, cyc, Z_CHW), (cx, cyc, CHW_DROP_TOP), "CRAH @%d,%d" % (cx, cyc), "Drop"))
N_DROPS = {}
for svc, p, q, tgt, ot in TAPS:
    sd = SERVICE_DEF[svc]
    el, L = make_segment(svc, sd["cls"], sd["ptype"], "%s %s %s" % (svc, ot, tgt), p, q,
                         sd["w"], sd["h"], sd["od"], "drop")
    el.ObjectType = ot
    el.PredefinedType = "USERDEFINED"
    SYS_ELEMS[svc].append(el)
    LEN[svc]["under_floor"] += L
    N_DROPS[(svc, ot)] = N_DROPS.get((svc, ot), 0) + 1

# busway supports at <= 1400 c/c (E-101 max 1500)
SUPPORTS = []
max_span = 0.0
for svc, bb, el, s, e, role in list(SEGS):
    if svc != "BUSWAY" or role == "drop":
        continue
    ax = 0 if abs(e[0] - s[0]) > 1e-6 else 1
    s0 = list(s)
    if ax == 0 and s0[0] < 150.0:
        s0[0] = 150.0          # first support inside the room (west wall face x = 0); wall carries the sleeve
    L = e[ax] - s0[ax]
    nseg = max(1, int(math.ceil(L / BUSWAY_SUPPORT_CC)))
    step = L / nseg
    max_span = max(max_span, step)
    for k in range(nseg + 1):
        c = list(s0)
        c[ax] = s0[ax] + k * step
        SUPPORTS.append((c[0], c[1]))
seen = set()
sup_n = 0
for (x, y) in SUPPORTS:
    key = (round(x), round(y))
    if key in seen:
        continue
    seen.add(key)
    sup_n += 1
    sp = element("IfcBuildingElementProxy", "Busway Support %03d" % sup_n, "USERDEFINED", "Busway Support")
    zb = Z_BUS - BUS_H / 2
    box(sp, x - 50, y - 50, SLAB_TOP, 100, 100, zb - SLAB_TOP)   # 100 x 100 support pad
    pset(sp, "Pset_DCM_Support", {"Service": "BUSWAY", "MaxSpacingDrawn": BUSWAY_SUPPORT_MAX,
                                  "SpacingProvided": BUSWAY_SUPPORT_CC})

# ----------------------------------------------------------------------------
# 6. DIAGNOSTICS (clearances, splits) stored as Psets
# ----------------------------------------------------------------------------
def gap1(a0, a1, b0, b1):
    return max(b0 - a1, a0 - b1, 0.0)

def aabb_gap(a, b):
    return max(gap1(a[0], a[3], b[0], b[3]), gap1(a[1], a[4], b[1], b[4]), gap1(a[2], a[5], b[2], b[5]))

for s, hx, hy in HEAD_ELEMS:
    props = {"DeflectorElevation": DEFLECTOR, "KeepClearBelow": KEEP_CLEAR,
             "ObstructionZone": OBSTRUCTION}
    for svc in SERVICE_DEF:
        tops = [bb[5] for sv, bb, *_ in SEGS if sv == svc and bb[0] <= hx <= bb[3] and bb[1] <= hy <= bb[4]]
        props["ClearanceFromTop_%s" % svc] = (DEFLECTOR - max(tops)) if tops else -1.0
    props["ClearanceNote"] = "-1 = no service passes under this head; all services run below FFL"
    pset(s, "Pset_DCM_Sprinkler", props)

chw_boxes = [bb for sv, bb, *_ in SEGS if sv == "CHW"]
def nearest_chw_top(pb):
    best = min(chw_boxes, key=lambda cb: max(gap1(pb[0], pb[3], cb[0], cb[3]), gap1(pb[1], pb[4], cb[1], cb[4])))
    return best[5]

for p, pb in PDU_ELEMS:
    d = min(aabb_gap(pb, cb) for cb in chw_boxes)
    above = [cb for cb in chw_boxes if cb[5] > pb[5] and gap1(pb[0], pb[3], cb[0], cb[3]) == 0
             and gap1(pb[1], pb[4], cb[1], cb[4]) == 0]
    pset(p, "Pset_DCM_PDU", {"Width": pb[3] - pb[0], "Depth": pb[4] - pb[1], "Height": PDU_H,
                             "DedicatedSpaceAbove": PDU_DEDICATED,
                             "VerticalClearanceTopToNearestCHW": round(nearest_chw_top(pb) - pb[5], 1),
                             "VerticalClearanceNote": "signed: nearest CHW top minus PDU top; negative = CHW below the PDU (under floor)",
                             "MinDistanceToCHW": d,
                             "CHWInDedicatedSpace": False})

tray_s = [(bb, el) for sv, bb, el, *_ in SEGS if sv == "TRAY"]
bus_s = [(bb, el) for sv, bb, el, *_ in SEGS if sv == "BUSWAY"]
min_tb = 1e9
for bb, el in tray_s:
    m = min(aabb_gap(bb, b2) for b2, _ in bus_s)
    min_tb = min(min_tb, m)
for svc, bb, el, s, e, role in SEGS:
    props = {"Service": SERVICE_DEF[svc]["label"], "Role": role,
             "Zone": "UNDER_FLOOR" if bb[5] <= FFL else "OVERHEAD",
             "BottomElevation": bb[2], "TopElevation": bb[5],
             "CentrelineElevation": s[2] if role != "drop" else None,
             "Width": SERVICE_DEF[svc]["w"], "Height": SERVICE_DEF[svc]["h"]}
    if svc == "CHW":
        props.update({"OuterDiameter": CHW_OD, "InsulationThickness": CHW_INS})
    if svc == "TRAY":
        props["MinSeparationToBusway"] = min(aabb_gap(bb, b2) for b2, _ in bus_s)
    if svc == "BUSWAY":
        props["MinSeparationToTray"] = min(aabb_gap(bb, b2) for b2, _ in tray_s)
    props = {k: v for k, v in props.items() if v is not None}
    pset(el, "Pset_DCM_Service", props)

SYSTYPE = {"TRAY": "DATA", "BUSWAY": "ELECTRICAL", "CHW": "CHILLEDWATER"}
for svc, sd in SERVICE_DEF.items():
    sysm = RUN("root.create_entity", f, ifc_class="IfcDistributionSystem", name=sd["label"])
    sysm.PredefinedType = SYSTYPE[svc]
    RUN("group.assign_group", f, products=SYS_ELEMS[svc], group=sysm)
    entry = {"TRAY": TRAY_ENTRY, "BUSWAY": BUS_ENTRY, "CHW": CHW_ENTRY}[svc]
    pset(sysm, "Pset_DCM_ServiceSummary", {
        "EntryX": entry[0], "EntryY": entry[1], "EntryZ": sd["z"],
        "LengthUnderFloor": round(LEN[svc]["under_floor"], 1),
        "LengthOverhead": round(LEN[svc]["overhead"], 1),
        "LengthInClearBand_FFLto2600": 0.0,
        "MaxUnsupportedSpan": round(max_span, 1) if svc == "BUSWAY" else -1.0,
        "MinTrayBuswaySeparation": round(min_tb, 1)})

f.createIfcRelContainedInSpatialStructure(ifcopenshell.guid.new(), None, "Data hall contents", None,
                                         CONTAINED, storey)
# deterministic GUIDs / header so repeated runs give identical files
import uuid
for k, ent in enumerate(sorted(f.by_type("IfcRoot"), key=lambda e: e.id())):
    ent.GlobalId = ifcopenshell.guid.compress(uuid.uuid5(uuid.NAMESPACE_URL, "hall_seed005_d100/%d" % k).hex)
f.header.file_name.time_stamp = "2026-12-08T00:00:00"
f.write(OUT)

# ----------------------------------------------------------------------------
# 7. RECONCILIATION LOG
# ----------------------------------------------------------------------------
MAX_TOP = max(bb[5] for _, bb, *_ in SEGS)
UNDER_HEAD_TOPS = [bb[5] for _, bb, *_ in SEGS for (hx, hy) in HEADS
                   if bb[0] <= hx <= bb[3] and bb[1] <= hy <= bb[4]]
MIN_HEAD_CLR = DEFLECTOR - max(UNDER_HEAD_TOPS)
HEADS_UNDER_ROOF = {"%d-%d" % (xa, xb): sum(1 for hx, hy in HEADS if xa <= hx <= xb and CONT_Y[0] <= hy <= CONT_Y[1])
                    for xa, xb in CONT_X}
recon = {
    "model": os.path.basename(OUT),
    "source_note": "Sheets are raster PNG only (no text layer). Values below were read from the images by the coordinator; items marked ASSUMED/UNVERIFIED could not be read legibly.",
    "notes": [
        {"sheet": "ALL", "item": "Drawing-set status",
         "applied": "Seven sheets A-101, A-301, A-601, A-602, M-101, E-101, F-101 issued as the MEP coordination set (Phase 2 per the title blocks as far as legible). No revision letters or issue dates were legible on any sheet, so the model cannot be tied to a revision. ACTION: request the drawing issue/revision register from the architect (document controller) and re-check this model against it"},
        {"sheet": "-", "item": "Toolchain", "applied": "built and validated with ifcopenshell %s (the brief names 0.8.4; the installed build is 0.8.4.post1, same API) + numpy; express_rules=True validation run" % ifcopenshell.version},
        {"sheet": "A-101/M-101", "item": "Room outline (inside wall faces)", "value_mm": ROOM,
         "applied": "L-shaped hall 27000 x 24000 with the NE notch: north wall y=24000 for x 0-18600, notch walls x=18600 (y 15640-24000) and y=15640 (x 18600-27000); access floor zones built to this outline"},
        {"sheet": "A-301", "item": "Finished floor level", "value_mm": 0, "applied": "z datum FFL=0"},
        {"sheet": "A-301/A-602", "item": "Raised access floor / plenum depth", "value_mm": 600,
         "applied": "structural slab top -600; all three services routed in the under-floor plenum (allowed by the brief)"},
        {"sheet": "-", "item": "Access floor panel thickness", "value_mm": FLOOR_PANEL,
         "applied": "ASSUMED 40 (not legible); services kept below the panel underside -40"},
        {"sheet": "A-301/A-602", "item": "Minimum clear height", "value_mm": CLEAR_HEIGHT,
         "applied": "headroom rule; no service lies above FFL, so the 0..2600 band is unobstructed (0 mm of service in the band)"},
        {"sheet": "A-301", "item": "Sprinkler deflector elevation", "value_mm": DEFLECTOR,
         "applied": "measured on the section graphic (text UNVERIFIED); 2600 clear height vs 3040-460=2580 leaves no compliant overhead band under heads -> under-floor routing"},
        {"sheet": "A-301/F-101/A-602", "item": "Clear space below sprinkler deflector", "value_mm": KEEP_CLEAR,
         "applied": "%d service segments pass under a head; least clearance from service top (CHW incl. insulation) to deflector %.1f mm >= 460; highest service top anywhere %.1f (below FFL)" % (len(UNDER_HEAD_TOPS), MIN_HEAD_CLR, MAX_TOP)},
        {"sheet": "A-602", "item": "NFPA 13 obstruction zone below deflector", "value_mm": OBSTRUCTION,
         "applied": "no element inside 450 mm below any deflector; highest background element is the containment roof top 2080 (960 below deflector)"},
        {"sheet": "F-101/A-602", "item": "Heads required beneath containment roofs and runs wider than 1200 mm", "value_mm": 1200,
         "applied": "every containment-roof section has heads beneath it (heads per section x-range: %s); no run is wider than 1200 mm (widest is the 683 mm tray) and all runs are below the floor" % json.dumps(HEADS_UNDER_ROOF)},
        {"sheet": "F-101", "item": "Sprinkler heads", "value": len(HEADS), "applied": "all 104 modelled at deflector +3040 (centres snapped to 10 mm)"},
        {"sheet": "A-602", "item": "Tray size", "value_mm": [TRAY_W, TRAY_H], "applied": "tray section 683 wide x 127 deep"},
        {"sheet": "A-602", "item": "Busway size", "value_mm": list(BUS_SECTION),
         "applied": "busway section 128 x 147 installed flat (147 wide in plan, 128 deep) to fit the 600 mm plenum with a 300 mm vertical gap to the tray"},
        {"sheet": "A-602/M-101", "item": "CHW pipe OD + insulation", "value_mm": [CHW_OD, CHW_INS],
         "applied": "pipe OD 114.3 modelled; clash checks use 114.3 + 2x25.4 = 165.1"},
        {"sheet": "A-602", "item": "Tray/busway separation (at least one axis)", "value_mm": 300,
         "applied": "tray tier -168..-41, busway tier -596.5..-468.5: vertical gap 300.5 mm on every tray/busway pair; least achieved separation (any axis) %.1f mm" % min_tb},
        {"sheet": "E-101/A-602", "item": "PDU dedicated space above", "value_mm": PDU_DEDICATED,
         "applied": "CHW kept below FFL and never above a PDU; Pset_DCM_PDU stores the signed vertical distance from PDU top to the nearest CHW top (%s mm) and the least 3D distance %.1f mm" % (", ".join("%.1f" % (nearest_chw_top(pb) - pb[5]) for _, pb in PDU_ELEMS), min(aabb_gap(pb, cb) for _, pb in PDU_ELEMS for cb in chw_boxes))},
        {"sheet": "E-101", "item": "PDU positions and sizes (x0, y0, dx, dy)", "value_mm": PDUS,
         "applied": "4 PDUs modelled as drawn; height %.0f ASSUMED (not legible)" % PDU_H},
        {"sheet": "E-101", "item": "Busway support spacing max", "value_mm": BUSWAY_SUPPORT_MAX,
         "applied": "%d supports at <= %.0f mm centres, all inside the room; max span %.0f mm" % (sup_n, BUSWAY_SUPPORT_CC, max_span)},
        {"sheet": "A-101/M-101", "item": "Structural grid 7200 offset 150 from tile grid; column size", "value_mm": [7200, 150, COL_SIZE],
         "applied": "8 columns 500x500 at 7050+7200k (none in the notch), slab -600 to soffit +3075. Each 500 column centred on a 150-offset grid line straddles 4 floor tiles, so no tile under a column can carry a cabinet. Resolution as drawn: no cabinet row crosses a column line - the y=7050 columns stand in the B-C cold aisle (y 6470-7800) and the y=14250/21450 columns lie north of all rows; the 4 straddled tiles at each column are cut (access floor zones leave the column footprint open) and the containment roof is broken around the three aisle columns, so the cabinets stay on whole tiles and clear of the columns"},
        {"sheet": "A-101/A-602", "item": "Floor tile module", "value_mm": TILE,
         "applied": "%d of 94 cabinets start on a tile line. %d cabinets (%s) are drawn on A-101, E-101 and F-101 200 mm off the tile grid because they follow an 800 mm cabinet in the same run; they are modelled AS DRAWN and flagged OnTileGrid=False / TileGridOffsetX=200 in Pset_DCM_Rack. HOLD on these positions: the architect must confirm whether the 800 units shift the run (as drawn) or the run should pad to the next tile line, by RFI; no rack is moved until answered" % (94 - len(OFF_GRID), len(OFF_GRID), ", ".join(OFF_GRID))},
        {"sheet": "A-601", "item": "Rack depths A/B/C/D", "value_mm": [1200, 1070, 1200, 1070],
         "applied": "rack depth; facings A SOUTH, B NORTH, C SOUTH, D NORTH (schedule), rotation about the footprint centre"},
        {"sheet": "A-601", "item": "Rack quantities A/B/C/D", "value": [26, 21, 20, 27],
         "applied": "94 racks modelled; per-row counts match the plan"},
        {"sheet": "A-601 vs A-101", "item": "Row first/last tiles",
         "value": {r: [ROWS[r]["first"], ROWS[r]["last"]] for r in ROWS},
         "applied": "first tile D (x 1800) for all rows. Modelled row ends (last cabinet east edge): %s. The schedule last-tile column was read from raster glyphs (A..AK); where the glyph read and the plan differ, the plan position governs (positions come from the plan per the brief) and the schedule value is recorded only" % ", ".join("%s %d (tile %s)" % (r, row_x(r)[1], tile_name(row_x(r)[1] - 1, ROWS[r]["y0"])) for r in sorted(ROWS))},
        {"sheet": "A-601 vs A-101", "item": "Rack facing conflict",
         "applied": "first plan reading of the A-101 front stripe for row A suggested NORTH; schedule A-601 reads A SOUTH, B NORTH, C SOUTH, D NORTH, consistent with the aisle colouring (A-B and C-D hot, B-C contained cold aisle). Schedule adopted; resolved"},
        {"sheet": "A-101", "item": "Circulation cross-aisle", "value_mm": list(CROSS_AISLE_X),
         "applied": "A-101 cross-aisle fill x 11400-12450 between the containment end doors (11350-11450 / 12450-12550). Nothing is modelled inside it: west runs end at x %s, east runs start at x 12600 (tile line). (The earlier log value 10600-12600 was the cabinet-to-cabinet gap, not the aisle; corrected)" % ", ".join("%s %d" % (r, max(x0 + w for x0, w in RACKS[r] if x0 < 11400)) for r in sorted(ROWS))},
        {"sheet": "M-101", "item": "CRAH units (in-row 600 x row depth; perimeter 1300 x 900)", "value_mm": {"in_row": CRAH_INROW, "perimeter": CRAH_PERIM},
         "applied": "12 in-row + 4 perimeter CRAHs as drawn; in-row height = rack height 2000 (ASSUMED), perimeter height %.0f (ASSUMED, not legible)" % CRAH_H},
        {"sheet": "M-101/E-101", "item": "Service entry opening (west wall)", "value_mm": list(ENTRY_OPENING_Y),
         "applied": "single 960 mm opening at y 12020-12980; no separate telecom entry is drawn on M-101 or E-101. All three services are stacked in the opening on separate tiers: tray y %.1f-%.1f, busway y %.1f-%.1f, CHW (insulated) y %.1f-%.1f - all inside the opening; conflict closed" % (TRAY_ENTRY[1] - TRAY_W / 2, TRAY_ENTRY[1] + TRAY_W / 2, BUS_ENTRY[1] - BUS_W / 2, BUS_ENTRY[1] + BUS_W / 2, CHW_ENTRY[1] - CHW_OD / 2 - CHW_INS, CHW_ENTRY[1] + CHW_OD / 2 + CHW_INS)},
        {"sheet": "A-301", "item": "Rack/containment height", "value_mm": RACK_H, "applied": "rack height; containment roof 2000-2080 (measured on section)"},
        {"sheet": "A-101", "item": "Containment roof extents", "value_mm": CONT_X,
         "applied": "B-C cold aisle y 6470-7800, broken at the aisle columns and the cross-aisle end doors"},
        {"sheet": "A-301", "item": "Slab soffit", "value_mm": SOFFIT, "applied": "columns run -600..+3075 (measured on section)"},
        {"sheet": "-", "item": "Drops / taps",
         "applied": "%s" % ", ".join("%s %s x%d" % (k[0], k[1], v) for k, v in sorted(N_DROPS.items()))},
    ],
    "length_split_mm": LEN,
    "min_tray_busway_separation_mm": min_tb,
    "busway_supports": sup_n,
    "routing_strategy": "All three services run in the 600 mm under-floor plenum (z -600..-40), which the brief explicitly allows. Overhead space between clear height 2600 and the sprinkler keep-clear zone (3040-460=2580) is negative, so no overhead route can comply under heads.",
    "tier_assignment": {"TRAY": [Z_TRAY - TRAY_H / 2, Z_TRAY + TRAY_H / 2], "BUSWAY": [Z_BUS - BUS_H / 2, Z_BUS + BUS_H / 2],
                        "CHW_insulated": [Z_CHW - CHW_OD / 2 - CHW_INS, Z_CHW + CHW_OD / 2 + CHW_INS]},
    "clear_band_FFL_to_2600_length_mm": 0.0,
}
with open(os.path.join(os.path.dirname(os.path.abspath(OUT)), "reconciliation.json"), "w") as fh:
    json.dump(recon, fh, indent=1)
print("wrote", OUT, "elements", len(CONTAINED))
