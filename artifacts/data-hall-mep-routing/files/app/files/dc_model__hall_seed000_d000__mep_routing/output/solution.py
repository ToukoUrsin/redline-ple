#!/usr/bin/env python3
"""Coordinated MEP model of data hall hall_seed000_d000 (IFC4, ifcopenshell 0.8.4 + numpy).

All values below were read off the seven drawing sheets (A-101, A-301, A-601, A-602,
M-101, E-101, F-101) and are baked in as literals - the PNGs are NOT read at run time.
Coordinates: origin = SW inner wall corner, x east, y north, z = height above finished
floor (AFF), all in millimetres.  See output/reconciliation.json for the source of every value.

Usage:  python3 solution.py [out.ifc]      (default output/model.ifc)
"""
import os
import sys
import math
import uuid
import numpy as np
import ifcopenshell
import ifcopenshell.guid

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join("output", "model.ifc")

# ----------------------------------------------------------------------------------------
# 1. DRAWING DATA (literals)
# ----------------------------------------------------------------------------------------
TILE = 600.0                          # A-101 floor grid
HALL_X, HALL_Y = 27000.0, 21000.0     # A-101: 45 x 35 tiles
FFL = 0.0
ACCESS_FLOOR = 900.0                  # A-301: "900 ACCESS FLOOR" (slab top at -900)
PLENUM = 865.0                        # A-301: "865 PLENUM" -> floor panel 35 mm
PANEL_T = ACCESS_FLOOR - PLENUM       # 35
SOFFIT = 3600.0                       # A-301: "3600 FF TO SOFFIT"
DEFLECTOR = 3346.0                    # A-301: deflector plane 254 below soffit (conservative read)
KEEP_CLEAR = 460.0                    # A-301 / NFPA 13: 460 keep clear below deflector
HEADROOM = 2600.0                     # task / code minimum
CAB_H, CAB_D, CAB_W = 2000.0, 1200.0, 600.0   # A-601 schedule (2000 H, 1200 D, 42U)
CAB_RU, CAB_KW, CAB_KG = 42, 8.0, 1363.0

# rack rows: name -> (south tile row r (1-based), facing, occupied tile columns (0-based))
ROWS = {
    "A": (5, "SOUTH", [3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 19, 20, 21, 22, 23, 24, 27, 28, 29, 30, 31]),
    "B": (10, "NORTH", [3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 15, 19, 20, 21, 22, 23, 24, 25, 28, 29, 30, 31, 32]),
    "C": (14, "SOUTH", [3, 4, 5, 7, 8, 9, 10, 11, 12, 19, 20, 21, 22, 23, 26, 29, 30, 31]),
    "D": (19, "NORTH", [3, 4, 5, 6, 8, 9, 10, 11, 13, 14, 15, 19, 20, 21, 22, 23, 24, 25, 28, 29, 30, 31, 32]),
    "E": (23, "SOUTH", [3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 15, 19, 20, 21, 22, 23, 24, 27, 28, 29, 30, 31]),
    "F": (28, "NORTH", [3, 4, 5, 6, 8, 9, 10, 11, 12, 19, 21, 22, 23, 24, 25, 26, 30, 31, 32, 33]),
}
CROSS_AISLE_COLS = (17, 18)           # A-101 cross aisle x 10200-11400

def col_name(c):
    s = ""
    c += 1
    while c:
        c, r = divmod(c - 1, 26)
        s = chr(65 + r) + s
    return s

def row_y(name):
    r = ROWS[name][0]
    return (r - 1) * TILE, (r + 1) * TILE      # rack occupies tile rows r and r+1

# structural columns (A-101), centre (x, y), ~530 mm square
COL_SIZE = 530.0
COLUMNS = [(8440, 8400), (16850, 8400), (25250, 8400), (8440, 16800), (16850, 16800), (25250, 16800)]

# PDUs (A-101 / E-101) bounding boxes x0, x1, y0, y1
PDU_H = 2000.0
PDUS = {
    "A": (21030, 21860, 2280, 3190), "B": (21560, 22400, 5700, 6540),
    "C": (21180, 22020, 7680, 8590), "D": (21560, 22400, 11030, 11940),
    "E": (21030, 21860, 13080, 13990), "F": (22020, 22850, 16430, 17340),
}
# perimeter CRAHs (A-101 / M-101), against south wall, y 0-890
CRAH_H = 2000.0
CRAHS = [(590, 1850), (9020, 10240), (16840, 18060), (25230, 26450)]
CRAH_Y = (0.0, 890.0)
# in-row coolers: M-101 drawn unit centres (mm), unit width 600 (A-601), depth/height as racks.
# Where a drawn unit overlaps a rack / column / cross-aisle / PDU it is shifted the minimum distance
# to clear (logged in Pset_DCM_Equipment and reconciliation.json; RFI raised).
INROW_DRAWN_X = {
    "A": [4538, 9534, 15941], "B": [4538, 9725, 16551], "C": [3928, 9343, 14949],
    "D": [4538, 9725, 16551], "E": [4538, 9534, 15941], "F": [4538, 9343, 17543],
}
INROW_W = 600.0
# cold-aisle containment (A-101 / A-602): aisles between B/C and D/E
CONTAINMENT = [("CA-1", 6600.0, 7800.0), ("CA-2", 12000.0, 13200.0)]
CONT_X0, CONT_X1 = 1650.0, 19950.0    # end panels at both row ends
CONT_ROOF_Z, CONT_ROOF_T = 2000.0, 50.0
CONT_PANEL_T = 150.0

# sprinklers (F-101): 9 x 7 grid + heads beneath containment roofs
SPR_MAIN = [(1500 + 3000 * i, 1500 + 3000 * j) for j in range(7) for i in range(9)]
SPR_CONT_X = [2310, 4770, 7250, 9700, 11920, 14380, 16850, 19310]
SPR_CONT = [(x, 7190) for x in SPR_CONT_X] + [(x, 12570) for x in SPR_CONT_X]
SPR_CONT_DEFLECTOR = CONT_ROOF_Z - 100.0

# service entries (M-101 / E-101): west wall at y = 9900 (centre of C/D hot aisle)
ENTRY_Y = 9900.0

# service sizes (A-602 pathway data; see reconciliation.json)
# A-602 PATHWAY SECTION SCHEDULE (governs sizes): tray 683 W x 127 H, busway 128 W x 147 H,
# CHW pipe OD 114.3 + 25.4 insulation; support spacing MAX 1500 for all three.
TRAY_W, TRAY_H = 683.0, 127.0
BUS_W, BUS_H = 128.0, 147.0
PIPE_OD, INSUL = 114.3, 25.4         # CHW OD 114.3 + 25.4 insulation (overall 165.1)
SUPPORT_MAX_SPACING = 1500.0
PIPE_R = PIPE_OD / 2.0
PIPE_RI = PIPE_R + INSUL

# service elevations (centreline, AFF)
Z_TRAY = 2700.0       # overhead: 2636.5-2763.5 (>= 2600 headroom by 36.5; top 582.5 below deflector 3346)
Z_BUS = -200.0        # under floor: -273.5..-126.5 (panel underside at -35)
Z_CHW = -600.0        # under floor: -682.55..-517.45 incl. insulation (slab at -900)

# ----------------------------------------------------------------------------------------
# 2. ROUTING (centreline graph, axis-aligned)
# ----------------------------------------------------------------------------------------
HOT_AISLES = [4500.0, 9900.0, 15300.0]          # A/B, C/D, E/F hot-aisle centres
PAIRS = [("A", "B"), ("C", "D"), ("E", "F")]
TRUNK_X = 600.0
CHW_HEADER_END_X = 24600.0                      # 1240 mm short of CRAH-4 centre x (25840)
CHW_HEADER_Y = 2000.0                           # 1555 mm north of perimeter-CRAH centres (y 445)
                                                # -> worst centre distance (CRAH-4) = 1989 mm <= 2500

def row_x(name):
    cols = ROWS[name][2]
    return min(cols) * TILE, (max(cols) + 1) * TILE

COVER = 0.88        # fraction of row length run alongside (gate >= 80 %; also >= 80 % of racks by count)

def branch_end(pair):
    # branch runs from the trunk to the point covering >= 88 % of every row of the pair
    return max(row_x(n)[0] + COVER * (row_x(n)[1] - row_x(n)[0]) for n in pair)

def build_route(z, include_header=False):
    """Return list of (p0, p1) centreline segments; trunk split at every junction."""
    segs = []
    ends = [branch_end(p) for p in PAIRS]
    ys = sorted(set(HOT_AISLES + [ENTRY_Y]))
    header_y = CHW_HEADER_Y
    if include_header:
        ys = sorted(set(ys + [header_y]))
    # trunk along x = TRUNK_X, split at every junction y
    for a, b in zip(ys[:-1], ys[1:]):
        segs.append(((TRUNK_X, a, z), (TRUNK_X, b, z)))
    # entry stub from west wall
    segs.append(((0.0, ENTRY_Y, z), (TRUNK_X, ENTRY_Y, z)))
    # hot-aisle branches
    for y, xe in zip(HOT_AISLES, ends):
        segs.append(((TRUNK_X, y, z), (xe, y, z)))
    if include_header:
        # south header to the four perimeter CRAHs (no row header passes them)
        xe = CHW_HEADER_END_X
        segs.append(((TRUNK_X, header_y, z), (xe, header_y, z)))
    return segs

ROUTES = {
    "TRAY": build_route(Z_TRAY),
    "BUSWAY": build_route(Z_BUS),
    "CHW": build_route(Z_CHW, include_header=True),
}

# ----------------------------------------------------------------------------------------
# 3. IFC helpers
# ----------------------------------------------------------------------------------------
_guid_counter = [0]

def gid():
    _guid_counter[0] += 1
    u = uuid.UUID(int=(0x5A1E << 112) + _guid_counter[0])   # deterministic
    return ifcopenshell.guid.compress(u.hex)

f = ifcopenshell.file(schema="IFC4")

def pt(x, y, z=None):
    if z is None:
        return f.createIfcCartesianPoint((float(x), float(y)))
    return f.createIfcCartesianPoint((float(x), float(y), float(z)))

def d3(x, y, z):
    return f.createIfcDirection((float(x), float(y), float(z)))

def d2(x, y):
    return f.createIfcDirection((float(x), float(y)))

def a2p3(loc, axis=None, ref=None):
    return f.createIfcAxis2Placement3D(pt(*loc), axis and d3(*axis), ref and d3(*ref))

person = f.createIfcPerson(None, "Coordinator", None, None, None, None, None, None)
org = f.createIfcOrganization(None, "MEP Coordination", None, None, None)
pao = f.createIfcPersonAndOrganization(person, org, None)
app = f.createIfcApplication(org, "1.0", "dc_model hall routing script", "dcm-route")
OWNER = f.createIfcOwnerHistory(pao, app, None, "NOCHANGE", None, None, None, 1765238400)

units = f.createIfcUnitAssignment([
    f.createIfcSIUnit(None, "LENGTHUNIT", "MILLI", "METRE"),
    f.createIfcSIUnit(None, "AREAUNIT", None, "SQUARE_METRE"),
    f.createIfcSIUnit(None, "VOLUMEUNIT", None, "CUBIC_METRE"),
    f.createIfcSIUnit(None, "PLANEANGLEUNIT", None, "RADIAN"),
    f.createIfcSIUnit(None, "MASSUNIT", "KILO", "GRAM"),
    f.createIfcSIUnit(None, "POWERUNIT", None, "WATT"),
])
WCS = a2p3((0, 0, 0))
CTX = f.createIfcGeometricRepresentationContext(None, "Model", 3, 1.0e-5, WCS, d2(0, 1))
BODY = f.createIfcGeometricRepresentationSubContext("Body", "Model", None, None, None, None,
                                                    CTX, None, "MODEL_VIEW", None)
project = f.createIfcProject(gid(), OWNER, "DC hall_seed000_d000", "Data hall MEP coordination",
                             None, None, None, [CTX], units)

def lp(rel, loc, axis=None, ref=None):
    return f.createIfcLocalPlacement(rel, a2p3(loc, axis, ref))

site_pl = lp(None, (0, 0, 0))
site = f.createIfcSite(gid(), OWNER, "Site", None, None, site_pl, None, None, "ELEMENT",
                       None, None, None, None, None)
bldg_pl = lp(site_pl, (0, 0, 0))
bldg = f.createIfcBuilding(gid(), OWNER, "Data Centre", None, None, bldg_pl, None, None,
                           "ELEMENT", None, None, None)
st_pl = lp(bldg_pl, (0, 0, 0))
storey = f.createIfcBuildingStorey(gid(), OWNER, "Data Hall Level", "FFL = 0.000", None, st_pl,
                                   None, None, "ELEMENT", 0.0)
f.createIfcRelAggregates(gid(), OWNER, None, None, project, [site])
f.createIfcRelAggregates(gid(), OWNER, None, None, site, [bldg])
f.createIfcRelAggregates(gid(), OWNER, None, None, bldg, [storey])

CONTAINED = []
PSETS = []          # (element, pset name, dict)

def shape(items):
    return f.createIfcProductDefinitionShape(None, None, [
        f.createIfcShapeRepresentation(BODY, "Body", "SweptSolid", items)])

def rect_solid(w, d, h, cx=0.0, cy=0.0):
    prof = f.createIfcRectangleProfileDef("AREA", None,
                                          f.createIfcAxis2Placement2D(pt(cx, cy), None),
                                          float(w), float(d))
    return f.createIfcExtrudedAreaSolid(prof, a2p3((0, 0, 0)), d3(0, 0, 1), float(h))

def circle_solid(r, h):
    prof = f.createIfcCircleProfileDef("AREA", None, f.createIfcAxis2Placement2D(pt(0, 0), None), float(r))
    return f.createIfcExtrudedAreaSolid(prof, a2p3((0, 0, 0)), d3(0, 0, 1), float(h))

def hollow_solid(r, t, h):
    prof = f.createIfcCircleHollowProfileDef("AREA", None,
                                             f.createIfcAxis2Placement2D(pt(0, 0), None),
                                             float(r), float(t))
    return f.createIfcExtrudedAreaSolid(prof, a2p3((0, 0, 0)), d3(0, 0, 1), float(h))

def add(cls, name, placement, rep, **kw):
    e = f.create_entity(cls, GlobalId=gid(), OwnerHistory=OWNER, Name=name,
                        ObjectPlacement=placement, Representation=rep, **kw)
    CONTAINED.append(e)
    return e

def box_element(cls, name, x0, x1, y0, y1, z0, z1, rot_deg=0.0, **kw):
    """Axis-aligned box; placement at footprint centre, rotated about that centre."""
    cx, cy = 0.5 * (x0 + x1), 0.5 * (y0 + y1)
    w, d = x1 - x0, y1 - y0
    a = math.radians(rot_deg)
    ref = (round(math.cos(a), 12), round(math.sin(a), 12), 0.0)
    if abs(rot_deg) % 180 == 90:
        w, d = d, w
    pl = lp(st_pl, (cx, cy, z0), (0, 0, 1), ref)
    return add(cls, name, pl, shape([rect_solid(w, d, z1 - z0)]), **kw)

# ----------------------------------------------------------------------------------------
# 4. BACKGROUND MODEL
# ----------------------------------------------------------------------------------------
# structural slab (top at -900) and soffit/deck (underside at +3600)
slab = box_element("IfcSlab", "Structural slab", 0, HALL_X, 0, HALL_Y, -ACCESS_FLOOR - 250, -ACCESS_FLOOR,
                   PredefinedType="FLOOR")
deck = box_element("IfcSlab", "Roof deck / soffit", 0, HALL_X, 0, HALL_Y, SOFFIT, SOFFIT + 250,
                   PredefinedType="ROOF")

# access floor panel layer (-35..0) split into rectangular fields that stop at the column faces
def floor_fields():
    h = COL_SIZE / 2.0
    bands = sorted(set(cy for _, cy in COLUMNS))
    out, y = [], 0.0
    for cy in bands:
        out.append((0.0, HALL_X, y, cy - h))                    # full-width field
        xs = sorted(cx for cx, cyy in COLUMNS if cyy == cy)
        x = 0.0
        for cx in xs:                                           # strips between columns
            out.append((x, cx - h, cy - h, cy + h))
            x = cx + h
        out.append((x, HALL_X, cy - h, cy + h))
        y = cy + h
    out.append((0.0, HALL_X, y, HALL_Y))
    return out

for k, (x0, x1, y0, y1) in enumerate(floor_fields()):
    afl = box_element("IfcCovering", "Raised access floor field %02d" % (k + 1), x0, x1, y0, y1, -PANEL_T, 0.0,
                      PredefinedType="FLOORING")
    PSETS.append((afl, "Pset_DCM_AccessFloor", {"FinishedFloorHeight": ACCESS_FLOOR, "PlenumDepth": PLENUM,
                                                "PanelThickness": PANEL_T, "TileSize": TILE}))

# structural columns, full clear height slab -> soffit
for i, (cx, cy) in enumerate(COLUMNS):
    h = COL_SIZE / 2.0
    c = box_element("IfcColumn", "Column C%d" % (i + 1), cx - h, cx + h, cy - h, cy + h,
                    -ACCESS_FLOOR, SOFFIT, PredefinedType="COLUMN")
    PSETS.append((c, "Pset_DCM_Equipment", {"Kind": "StructuralColumn", "Size": COL_SIZE,
                                            "BottomElevation": -ACCESS_FLOOR, "TopElevation": SOFFIT}))

# racks
RACK_TILES = set()
rack_count = 0
for rname, (r, facing, cols) in ROWS.items():
    y0, y1 = row_y(rname)
    rot = 0.0 if facing == "NORTH" else 180.0      # local +Y = front face
    for c in cols:
        RACK_TILES.add((rname, c))
        x0 = c * TILE
        tile = "%s%d" % (col_name(c), r)
        e = box_element("IfcFurniture", "Rack %s-%s" % (rname, tile), x0, x0 + CAB_W, y0, y1, 0.0, CAB_H,
                        rot_deg=rot, ObjectType="Rack", PredefinedType="USERDEFINED")
        PSETS.append((e, "Pset_DCM_Rack", {"Row": rname, "Tile": tile, "Facing": facing,
                                           "RotationDeg": rot, "Width": CAB_W, "Depth": CAB_D,
                                           "Height": CAB_H, "RU": CAB_RU, "DesignLoadKW": CAB_KW,
                                           "WeightKG": CAB_KG}))
        rack_count += 1

# in-row coolers at drawn M-101 centres, minimum shift where the drawing conflicts
def inrow_obstacles(rname):
    y0, y1 = row_y(rname)
    obs = [(c * TILE, (c + 1) * TILE) for c in ROWS[rname][2]]
    obs.append((CROSS_AISLE_COLS[0] * TILE, (CROSS_AISLE_COLS[-1] + 1) * TILE))
    for (cx, cy) in COLUMNS:
        h = COL_SIZE / 2.0
        if y0 < cy + h and y1 > cy - h:
            obs.append((cx - h, cx + h))
    for (px0, px1, py0, py1) in PDUS.values():
        if y0 < py1 and y1 > py0:
            obs.append((px0, px1))
    return obs

def place_inrow(rname, xd, placed):
    obs = inrow_obstacles(rname) + placed
    def free(x0):
        return all(x0 >= b0 or x0 + INROW_W <= a0 for (a0, b0) in obs)
    x0d = xd - INROW_W / 2.0
    for d in range(0, 6001):
        for x0 in ((x0d - d, x0d + d) if d else (x0d,)):
            if free(x0):
                return x0
    raise RuntimeError("no free slot for in-row cooler")

INROW = []
INROW_LOG = []
for rname, xs in INROW_DRAWN_X.items():
    placed = []
    for k, xd in enumerate(xs):
        x0 = place_inrow(rname, float(xd), placed)
        placed.append((x0, x0 + INROW_W))
        shift = x0 + INROW_W / 2.0 - xd
        y0, y1 = row_y(rname)
        facing = ROWS[rname][1]
        e = box_element("IfcUnitaryEquipment", "In-row cooler %s-%d" % (rname, k + 1),
                        x0, x0 + INROW_W, y0, y1, 0.0, CAB_H,
                        rot_deg=0.0 if facing == "NORTH" else 180.0, PredefinedType="AIRHANDLER")
        PSETS.append((e, "Pset_DCM_Equipment", {"Kind": "InRowCooler", "Row": rname, "Facing": facing,
                                                "DrawnCentreX": float(xd), "ModelCentreX": x0 + INROW_W / 2.0,
                                                "ShiftMM": shift, "PlanConflict": abs(shift) > 0.5,
                                                "Source": "M-101 drawn position"}))
        INROW.append((rname, x0))
        INROW_LOG.append((rname, k + 1, float(xd), x0 + INROW_W / 2.0, shift))

for i, (x0, x1) in enumerate(CRAHS):
    e = box_element("IfcUnitaryEquipment", "CRAH-%d (perimeter)" % (i + 1), x0, x1, CRAH_Y[0], CRAH_Y[1],
                    0.0, CRAH_H, PredefinedType="AIRHANDLER")
    PSETS.append((e, "Pset_DCM_Equipment", {"Kind": "PerimeterCRAH", "Height": CRAH_H}))

for rname, (x0, x1, y0, y1) in PDUS.items():
    e = box_element("IfcElectricDistributionBoard", "PDU-%s" % rname, x0, x1, y0, y1, 0.0, PDU_H,
                    PredefinedType="DISTRIBUTIONBOARD")
    PSETS.append((e, "Pset_DCM_Equipment", {"Kind": "PDU", "Row": rname, "Height": PDU_H,
                                            "DedicatedSpaceAbove": 1800.0}))

# containment (roof + end panels)
for cname, y0, y1 in CONTAINMENT:
    e = box_element("IfcBuildingElementProxy", "%s containment roof" % cname, CONT_X0, CONT_X1, y0, y1,
                    CONT_ROOF_Z, CONT_ROOF_Z + CONT_ROOF_T, ObjectType="ContainmentRoof",
                    PredefinedType="USERDEFINED")
    PSETS.append((e, "Pset_DCM_Containment", {"Type": "ColdAisle", "RoofElevation": CONT_ROOF_Z}))
    for side, (px0, px1) in (("W", (CONT_X0, CONT_X0 + CONT_PANEL_T)), ("E", (CONT_X1 - CONT_PANEL_T, CONT_X1))):
        e = box_element("IfcBuildingElementProxy", "%s end panel %s" % (cname, side), px0, px1, y0, y1,
                        0.0, CONT_ROOF_Z, ObjectType="ContainmentEndPanel", PredefinedType="USERDEFINED")
        PSETS.append((e, "Pset_DCM_Containment", {"Type": "EndPanel/Door"}))

# sprinkler heads (deflector at bottom of the solid)
def head(name, x, y, zdef, ztop):
    pl = lp(st_pl, (x, y, zdef))
    e = add("IfcFireSuppressionTerminal", name, pl, shape([circle_solid(25.0, ztop - zdef)]),
            PredefinedType="SPRINKLER")
    PSETS.append((e, "Pset_DCM_Sprinkler", {"DeflectorElevation": zdef, "KeepClearBelow": KEEP_CLEAR,
                                            "X": float(x), "Y": float(y)}))
    return e

for i, (x, y) in enumerate(SPR_MAIN):
    head("SPK-%02d" % (i + 1), x, y, DEFLECTOR, SOFFIT)
for i, (x, y) in enumerate(SPR_CONT):
    head("SPK-C%02d (below containment roof)" % (i + 1), x, y, SPR_CONT_DEFLECTOR, CONT_ROOF_Z)

# ----------------------------------------------------------------------------------------
# 5. SERVICES
# ----------------------------------------------------------------------------------------
SERVICE_DEF = {
    "TRAY": dict(cls="IfcCableCarrierSegment", ptype="CABLETRAYSEGMENT", w=TRAY_W, h=TRAY_H,
                 label="Telecom cable tray", sysname="Telecom cable tray", systype="COMMUNICATION"),
    "BUSWAY": dict(cls="IfcCableSegment", ptype="BUSBARSEGMENT", w=BUS_W, h=BUS_H,
                   label="Power busway", sysname="Power busway", systype="ELECTRICAL"),
    "CHW": dict(cls="IfcPipeSegment", ptype="RIGIDSEGMENT", w=2 * PIPE_RI, h=2 * PIPE_RI,
                label="Chilled water pipe", sysname="Chilled water", systype="CHILLEDWATER"),
}

def rows_served(svc, p0, p1):
    """rows within 2500 mm (plan) of a horizontal segment that overlaps them in x."""
    out = []
    if p0[1] != p1[1]:
        return out
    y = p0[1]
    for rn in ROWS:
        ry0, ry1 = row_y(rn)
        if abs(0.5 * (ry0 + ry1) - y) <= 2500 and min(p0[0], p1[0]) < row_x(rn)[1] and max(p0[0], p1[0]) > row_x(rn)[0]:
            out.append(rn)
    return out

SERVICE_ELEMS = {}
service_lengths = {}
for svc, segs in ROUTES.items():
    sd = SERVICE_DEF[svc]
    system = f.createIfcDistributionSystem(gid(), OWNER, sd["sysname"], None, None, None, sd["systype"])
    f.createIfcRelServicesBuildings(gid(), OWNER, None, None, system, [bldg])
    elems = []
    total = 0.0
    for k, (p0, p1) in enumerate(segs):
        v = np.subtract(p1, p0)
        L = float(np.linalg.norm(v))
        ax = tuple(float(c) for c in (v / L))
        if abs(ax[2]) > 0.5:
            ref = (1.0, 0.0, 0.0)
        elif abs(ax[0]) > 0.5:
            ref = (0.0, 1.0, 0.0)
        else:
            ref = (-1.0, 0.0, 0.0)
        pl = lp(st_pl, p0, ax, ref)
        if svc == "CHW":
            # solid = pipe OD 168.3 + 2 x 25.4 insulation -> insulation counts in every clash test
            items = [circle_solid(PIPE_RI, L)]
        else:
            items = [rect_solid(sd["w"], sd["h"], L)]
        name = "%s %02d" % (sd["label"], k + 1)
        e = add(sd["cls"], name, pl, shape(items), PredefinedType=sd["ptype"])
        z = p0[2]
        band = "BELOW_FFL" if z < 0 else ("CLEAR_HEIGHT_BAND" if z - sd["h"] / 2 >= HEADROOM and z + sd["h"] / 2 <= DEFLECTOR - KEEP_CLEAR else "OTHER")
        top = z + sd["h"] / 2.0
        PSETS.append((e, "Pset_DCM_Service", {
            "Service": svc, "SegmentIndex": k + 1, "ElevationAFF": float(z),
            "TopElevationAFF": float(top), "BottomElevationAFF": float(z - sd["h"] / 2.0),
            "Width": float(sd["w"]), "Height": float(sd["h"]),
            "Insulation": INSUL if svc == "CHW" else 0.0,
            "OuterDiameter": PIPE_OD if svc == "CHW" else 0.0,
            "Length": L, "Band": band,
            "Location": "UNDERFLOOR" if z < 0 else "OVERHEAD",
            "StartX": float(p0[0]), "StartY": float(p0[1]), "EndX": float(p1[0]), "EndY": float(p1[1]),
            "ServesRows": ",".join(rows_served(svc, p0, p1)),
            "ClearanceToDeflector": float(DEFLECTOR - top) if z > 0 else 0.0,
        }))
        elems.append((e, p0, p1))
        total += L
    f.createIfcRelAssignsToGroup(gid(), OWNER, None, None, [e for e, _, _ in elems], None, system)
    SERVICE_ELEMS[svc] = elems
    service_lengths[svc] = total

# ports + explicit connections at shared centreline nodes
def key(p):
    return tuple(round(c, 1) for c in p)

for svc, elems in SERVICE_ELEMS.items():
    sd = SERVICE_DEF[svc]
    node_ports = {}
    for e, p0, p1 in elems:
        ports = []
        for which, p in (("Start", p0), ("End", p1)):
            # port placement relative to the segment placement: start at 0, end at length
            L = float(np.linalg.norm(np.subtract(p1, p0)))
            loc = (0.0, 0.0, 0.0) if which == "Start" else (0.0, 0.0, L)
            prt = f.createIfcDistributionPort(gid(), OWNER, "%s %s" % (e.Name, which), None, None,
                                              f.createIfcLocalPlacement(e.ObjectPlacement, a2p3(loc)),
                                              None, "SOURCEANDSINK",
                                              "PIPE" if svc == "CHW" else "CABLECARRIER", None)
            ports.append(prt)
            node_ports.setdefault(key(p), []).append((e, prt))
        f.createIfcRelNests(gid(), OWNER, None, None, e, ports)
    for k_, lst in node_ports.items():
        for (ea, pa), (eb, pb) in zip(lst[:-1], lst[1:]):
            f.createIfcRelConnectsPorts(gid(), OWNER, None, None, pa, pb, None)
            f.createIfcRelConnectsElements(gid(), OWNER, None, None, None, ea, eb)

# ----------------------------------------------------------------------------------------
# 6. property sets, containment, write
# ----------------------------------------------------------------------------------------
def val(v):
    if isinstance(v, bool):
        return f.createIfcBoolean(v)
    if isinstance(v, int):
        return f.createIfcInteger(v)
    if isinstance(v, float):
        return f.createIfcReal(v)
    return f.createIfcLabel(str(v))

for e, pname, props in PSETS:
    ps = f.createIfcPropertySet(gid(), OWNER, pname, None,
                                [f.createIfcPropertySingleValue(k, None, val(v), None) for k, v in props.items()])
    f.createIfcRelDefinesByProperties(gid(), OWNER, None, None, [e], ps)

f.createIfcRelContainedInSpatialStructure(gid(), OWNER, "Hall contents", None, CONTAINED, storey)

d = os.path.dirname(OUT)
if d:
    os.makedirs(d, exist_ok=True)
# deterministic header (no wall-clock timestamp)
f.header.file_name.name = os.path.basename(OUT)
f.header.file_name.time_stamp = "2026-12-09T00:00:00"
f.header.file_description.description = ("ViewDefinition [ReferenceView]",)
f.write(OUT)
print("wrote %s: racks=%d, coolers=%d, heads=%d, lengths(m): %s" % (
    OUT, rack_count, len(INROW), len(SPR_MAIN) + len(SPR_CONT),
    ", ".join("%s=%.2f" % (k, v / 1000.0) for k, v in service_lengths.items())))
