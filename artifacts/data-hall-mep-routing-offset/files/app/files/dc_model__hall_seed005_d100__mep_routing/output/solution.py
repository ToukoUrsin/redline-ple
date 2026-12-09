#!/usr/bin/env python3
"""Coordinated MEP model, data hall hall_seed005_d100.

Builds the room + fit-out exactly as drawn (A-101/A-301/A-601/A-602/M-101/E-101/F-101,
all values baked in below as literals) and routes the cable tray, busway and
chilled-water pipe as axis-aligned straight segments in the ACCESS-FLOOR PLENUM.

Why under-floor: A-301 puts the sprinkler deflector plane at +2796 (soffit +3050
minus 254 standoff) with 460 mm clear below -> keep-out down to +2336, which is
lower than the 2600 mm minimum clear height.  No legal overhead band exists, and
A-301 note 1 makes the access-floor plenum available for pathways.

Usage: python3 solution.py [out.ifc]   (default output/model.ifc)
Requires ifcopenshell==0.8.4 and numpy only.  Deterministic, no I/O except output.
"""
import sys, os, json, math
import numpy as np
import ifcopenshell
import ifcopenshell.guid

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join("output", "model.ifc")

# --------------------------------------------------------------------------
# Drawing data (mm, origin = SW interior corner, X east, Y north, Z above FF)
# --------------------------------------------------------------------------
ROOM_OUTLINE = [(0, 0), (27000, 0), (27000, 15600), (18600, 15600), (18600, 24000), (0, 24000)]  # A-101/F-101, NE cut-out "no slab"
FF = 0.0
FLOOR_PANEL = 33.0          # A-301: access floor panels, top at +0
STRUCT_SLAB = -600.0        # A-301: top of structural slab
SOFFIT = 3050.0             # A-301: ceiling slab soffit
DEFLECTOR = SOFFIT - 254.0  # A-301: sprinkler standoff 254 -> +2796
SPR_CLEAR = 460.0           # A-301: 460 deep clear below deflector
MIN_CLEAR = 2600.0          # A-301 / ANSI-TIA-942
CONT_ROOF = 2000.0          # A-602: containment roof underside
COL_SIZE = 600.0            # A-101/M-101 column symbol (~0.6 m square)
TRAY_W, TRAY_H = 683.0, 127.0      # A-602 CT-1
BUS_W, BUS_H = 128.0, 147.0        # A-602 BW-1
CHW_OD, CHW_INS = 114.3, 25.4      # A-602 CHW-1 DN100, insulation 25.4
BUS_SUPPORT_MAX = 1500.0           # A-602/E-101 busway support 1500 max
SUPPORT_PITCH = 1400.0

# Structural columns: 7200 grid offset 150 from tile grid (M-101/E-101/F-101 plan symbols)
COLUMNS = [(7050, 21450), (14250, 21450), (7050, 14250), (14250, 14250), (21450, 14250),
           (7050, 7050), (14250, 7050), (21450, 7050)]

# Rack rows: Y extent from plan (row centreline per A-601 note), depth per schedule,
# bay sequence (west->east) from A-601 reconciled bay-by-bay against the plan.
# Bay codes: C=600 cabinet, N=800 distributor, CU=in-row CRAH (600), SP=spare 600,
# Z=600 bay omitted for structure, CA=cross-aisle gap (width given).
ROWS = {
    "A": dict(y0=2400, depth=1200, facing="SOUTH", ctype=("C1", "N1"),
              seq=["C"] * 4 + ["CU"] + ["C"] * 4 + ["N"] + ["C"] * 4 + ["CU"] + [("CA", 1600)] +
                  ["C"] * 7 + ["SP"] + ["CU"] + ["C"] * 6),
    "B": dict(y0=5400, depth=1070, facing="NORTH", ctype=("C2", "N2"),
              seq=["C"] * 4 + ["CU"] + ["C"] * 3 + ["Z", "Z"] + ["C"] * 2 + ["N", "N"] + ["CU"] + [("CA", 1400)] +
                  ["C"] * 2 + ["Z", "Z"] + ["C"] * 3 + ["CU"] + ["SP"] + ["C"] * 5),
    "C": dict(y0=7800, depth=1200, facing="SOUTH", ctype=("C1", "N1"),
              seq=["C"] * 4 + ["CU"] + ["C"] * 3 + ["Z", "Z"] + ["C"] * 2 + ["CU"] + ["C"] * 2 + [("CA", 1800)] +
                  ["N"] + ["Z", "Z"] + ["C"] * 4 + ["SP"] + ["CU"] + ["C"] * 4),
    "D": dict(y0=10800, depth=1070, facing="NORTH", ctype=("C2", "N2"),
              seq=["C"] * 5 + ["CU"] + ["C"] * 3 + ["N", "N"] + ["C"] * 3 + ["CU"] + [("CA", 1400)] +
                  ["C"] * 8 + ["SP"] + ["CU"] + ["C"] * 6),
}
ROW_X0 = 1800  # first tile column D (3 x 600)
RACK_H = 2000

# Perimeter CRAHs (A-601 schedule + M-101 plan): 1200 x 900, h 2000, face NORTH
CRAH_PERIM = [("CRAH-01", 600), ("CRAH-02", 9000), ("CRAH-03", 16800), ("CRAH-04", 25200)]
# PDUs (positions per E-101/A-101 plan, front flush with front face of row served)
PDU_W, PDU_D, PDU_H = 762.0, 813.0, 1839.0
PDUS = [("PDU-01", "A", 23400, "SOUTH"), ("PDU-02", "B", 22800, "NORTH"),
        ("PDU-03", "C", 22400, "SOUTH"), ("PDU-04", "D", 24000, "NORTH")]

# Sprinkler heads (F-101, 104 heads, deflector at +2796)
HEADS = [(1250, 1250), (1250, 3750), (1250, 6250), (1250, 8750), (1250, 11250), (1250, 13750), (1250, 16250), (1250, 18750), (1250, 21250), (1250, 23750), (2320, 7130), (3750, 1250), (3750, 3750), (3750, 6250), (3750, 8750), (3750, 11250), (3750, 13750), (3750, 16250), (3750, 18750), (3750, 21250), (3750, 23750), (4300, 7130), (6250, 1250), (6250, 3750), (6250, 6250), (6250, 7130), (6250, 8750), (6250, 11250), (6250, 13750), (6250, 16250), (6250, 18750), (6250, 21250), (6250, 23750), (7870, 7130), (8750, 1250), (8750, 3750), (8750, 6250), (8750, 8750), (8750, 11250), (8750, 13750), (8750, 16250), (8750, 18750), (8750, 21250), (8750, 23750), (10910, 7130), (11250, 1250), (11250, 3750), (11250, 6250), (11250, 8750), (11250, 11250), (11250, 13750), (11250, 16250), (11250, 18750), (11250, 21250), (11250, 23750), (13290, 7130), (13750, 1250), (13750, 3750), (13750, 6250), (13750, 8750), (13750, 11250), (13750, 13750), (13750, 16250), (13750, 18750), (13750, 21250), (13750, 23750), (15060, 7130), (16250, 1250), (16250, 3750), (16250, 6250), (16250, 8750), (16250, 11250), (16250, 13750), (16860, 7130), (17360, 16250), (17360, 18750), (17360, 21250), (17360, 23750), (18690, 7130), (18750, 1250), (18750, 3750), (18750, 6250), (18750, 8750), (18750, 11250), (18750, 14340), (20490, 7130), (21250, 1250), (21250, 3750), (21250, 6250), (21250, 8750), (21250, 11250), (21250, 13750), (23750, 1250), (23750, 3750), (23750, 6250), (23750, 8750), (23750, 11250), (23750, 14340), (26250, 1250), (26250, 3750), (26250, 6250), (26250, 8750), (26250, 11250), (26250, 14340)]

# Service entries (M-101 / E-101 west-wall markers, Y ~ 12.45 m)
ENTRY_TRAY = (0.0, 12090.0)
ENTRY_BUS = (0.0, 12850.0)
ENTRY_CHW = (0.0, 12470.0)

# Under-floor tiers (Z of top of section).  Tray top 67 mm below panel underside (>=50, TIA-942 8.6.2)
TRAY_TOP = -100.0
BUS_TOP = -253.0
CHW_CL = -500.0                      # insulated OD 165.1 -> -582.6 .. -417.4 (above slab -600)

# --------------------------------------------------------------------------
f = ifcopenshell.file(schema="IFC4")


def guid():
    return ifcopenshell.guid.new()


_gc = [0]


def det_guid():
    # deterministic GUIDs
    _gc[0] += 1
    import hashlib
    h = hashlib.md5(("hall_seed005_d100/%d" % _gc[0]).encode()).hexdigest()
    return ifcopenshell.guid.compress(h)


def P3(x, y, z):
    return f.createIfcCartesianPoint((float(x), float(y), float(z)))


def P2(x, y):
    return f.createIfcCartesianPoint((float(x), float(y)))


def D3(x, y, z):
    return f.createIfcDirection((float(x), float(y), float(z)))


def A3(o=(0, 0, 0), z=(0, 0, 1), x=(1, 0, 0)):
    return f.createIfcAxis2Placement3D(P3(*o), D3(*z), D3(*x))


owner = None
person = f.createIfcPerson(None, "Coordinator", "BIM", None, None, None, None, None)
org = f.createIfcOrganization(None, "MEP Coordination", None, None, None)
pao = f.createIfcPersonAndOrganization(person, org, None)
app = f.createIfcApplication(org, "1.0", "solution.py", "solution.py")
owner = f.createIfcOwnerHistory(pao, app, None, "NOCHANGE", None, None, None, 0)

units = f.createIfcUnitAssignment([
    f.createIfcSIUnit(None, "LENGTHUNIT", "MILLI", "METRE"),
    f.createIfcSIUnit(None, "AREAUNIT", None, "SQUARE_METRE"),
    f.createIfcSIUnit(None, "VOLUMEUNIT", None, "CUBIC_METRE"),
    f.createIfcSIUnit(None, "PLANEANGLEUNIT", None, "RADIAN"),
])
ctx = f.createIfcGeometricRepresentationContext(None, "Model", 3, 1.0e-5, A3(), None)
body_ctx = f.createIfcGeometricRepresentationSubContext("Body", "Model", None, None, None, None, ctx, None, "MODEL_VIEW", None)
project = f.createIfcProject(det_guid(), owner, "hall_seed005_d100", "Data hall MEP coordination", None, None, None, [ctx], units)

site_pl = f.createIfcLocalPlacement(None, A3())
site = f.createIfcSite(det_guid(), owner, "Site", None, None, site_pl, None, None, "ELEMENT", None, None, None, None, None)
bldg_pl = f.createIfcLocalPlacement(site_pl, A3())
bldg = f.createIfcBuilding(det_guid(), owner, "Data Centre", None, None, bldg_pl, None, None, "ELEMENT", None, None, None)
st_pl = f.createIfcLocalPlacement(bldg_pl, A3())
storey = f.createIfcBuildingStorey(det_guid(), owner, "Level 1 - Data Hall", None, None, st_pl, None, None, "ELEMENT", 0.0)
f.createIfcRelAggregates(det_guid(), owner, None, None, project, [site])
f.createIfcRelAggregates(det_guid(), owner, None, None, site, [bldg])
f.createIfcRelAggregates(det_guid(), owner, None, None, bldg, [storey])

# Space (hall volume, FF to soffit)
sp_prof = f.createIfcArbitraryClosedProfileDef("AREA", None,
                                               f.createIfcPolyline([P2(*p) for p in ROOM_OUTLINE + [ROOM_OUTLINE[0]]]))
sp_solid = f.createIfcExtrudedAreaSolid(sp_prof, A3(), D3(0, 0, 1), SOFFIT)
space = f.createIfcSpace(det_guid(), owner, "DH-01", "Data Hall", None, f.createIfcLocalPlacement(st_pl, A3()),
                         f.createIfcProductDefinitionShape(None, None, [f.createIfcShapeRepresentation(body_ctx, "Body", "SweptSolid", [sp_solid])]),
                         "Data Hall", "ELEMENT", "INTERNAL", None)
f.createIfcRelAggregates(det_guid(), owner, None, None, storey, [space])

contained = []
BOXES = []   # (name, kind, xmin,ymin,zmin,xmax,ymax,zmax) for self-check


def shape(items):
    return f.createIfcProductDefinitionShape(None, None, [f.createIfcShapeRepresentation(body_ctx, "Body", "SweptSolid", items)])


def pset(el, name, props):
    vals = []
    for k, v in props.items():
        if isinstance(v, bool):
            nv = f.createIfcBoolean(v)
        elif isinstance(v, int):
            nv = f.createIfcInteger(v)
        elif isinstance(v, float):
            nv = f.createIfcReal(v)
        else:
            nv = f.createIfcLabel(str(v))
        vals.append(f.createIfcPropertySingleValue(k, None, nv, None))
    ps = f.createIfcPropertySet(det_guid(), owner, name, None, vals)
    f.createIfcRelDefinesByProperties(det_guid(), owner, None, None, [el], ps)


ROT = {"NORTH": 0.0, "EAST": -90.0, "SOUTH": 180.0, "WEST": 90.0}


def box_element(cls, name, cx, cy, z0, w, d, h, facing="NORTH", ptype=None, otype=None, kind="EQ", extra=None):
    """Rectangular element placed at its footprint centre, rotated about it (facing)."""
    ang = math.radians(ROT[facing])
    xd = (round(math.cos(ang), 12), round(math.sin(ang), 12), 0.0)
    pl = f.createIfcLocalPlacement(st_pl, A3((cx, cy, z0), (0, 0, 1), xd))
    prof = f.createIfcRectangleProfileDef("AREA", None, f.createIfcAxis2Placement2D(P2(0, 0), None), float(w), float(d))
    solid = f.createIfcExtrudedAreaSolid(prof, A3(), D3(0, 0, 1), float(h))
    args = dict(GlobalId=det_guid(), OwnerHistory=owner, Name=name, ObjectPlacement=pl, Representation=shape([solid]))
    if otype is not None:
        args["ObjectType"] = otype
    el = f.create_entity(cls, **args)
    if ptype is not None:
        el.PredefinedType = ptype
    contained.append(el)
    # world AABB (rotation multiple of 90)
    ww, dd = (w, d) if facing in ("NORTH", "SOUTH") else (d, w)
    BOXES.append((name, kind, cx - ww / 2, cy - dd / 2, z0, cx + ww / 2, cy + dd / 2, z0 + h))
    return el


# ---------------- access floor -----------------
fl_solid = f.createIfcExtrudedAreaSolid(sp_prof, A3((0, 0, -FLOOR_PANEL)), D3(0, 0, 1), FLOOR_PANEL)
floor = f.createIfcSlab(det_guid(), owner, "Access floor", "600x600 raised access floor panels, top +0", "AccessFloor",
                        f.createIfcLocalPlacement(st_pl, A3()), shape([fl_solid]), None, "FLOOR")
contained.append(floor)
pset(floor, "Pset_DCM_AccessFloor", {"TileSize": 600.0, "PanelThickness": FLOOR_PANEL, "TopElevation": 0.0,
                                     "StructuralSlabTop": STRUCT_SLAB, "PlenumUsableForRouting": True, "Source": "A-301 / A-101 note 4"})
BOXES.append(("ACCESS-FLOOR", "FLOOR", 0, 0, -FLOOR_PANEL, 27000, 24000, 0))

# ---------------- columns -----------------
for i, (cx, cy) in enumerate(COLUMNS):
    c = box_element("IfcColumn", "COL-%02d" % (i + 1), cx, cy, FF, COL_SIZE, COL_SIZE, SOFFIT - FF, ptype="COLUMN", kind="COL")
    pset(c, "Pset_DCM_Column", {"GridSpacing": 7200.0, "GridOffsetFromTileGrid": 150.0, "Size": COL_SIZE,
                                "BottomElevation": FF, "TopElevation": SOFFIT, "HardObstruction": True})

# ---------------- racks / in-row CRAHs -----------------
rack_count = 0
row_info = {}
crah_inrow = []
for rn, r in ROWS.items():
    x = ROW_X0
    y0, dep = r["y0"], r["depth"]
    cy = y0 + dep / 2.0
    n = 0
    cu = 0
    for b in r["seq"]:
        if isinstance(b, tuple):
            x += b[1]
            continue
        w = 800.0 if b == "N" else 600.0
        if b in ("C", "N"):
            n += 1
            rack_count += 1
            tag = "RACK-%s%02d" % (rn, n)
            ct = r["ctype"][1] if b == "N" else r["ctype"][0]
            el = box_element("IfcFurniture", tag, x + w / 2, cy, FF, w, dep, RACK_H, facing=r["facing"],
                             ptype="USERDEFINED", otype="Rack", kind="RACK")
            col_idx = int(x // 600)
            pset(el, "Pset_DCM_Rack", {"Tag": tag, "Row": rn, "CabinetType": ct, "Width": w, "Depth": float(dep),
                                       "Height": float(RACK_H), "RackUnits": 42, "Facing": r["facing"], "DesignLoad_kW": 8.0,
                                       "TileX": col_idx, "TileY": int(y0 // 600)})
        elif b == "CU":
            cu += 1
            tag = "CRAH-%s%d" % (rn, cu)
            el = box_element("IfcUnitaryEquipment", tag, x + w / 2, cy, FF, w, dep, RACK_H, facing=r["facing"],
                             ptype="USERDEFINED", otype="CRAH", kind="CRAH")
            pset(el, "Pset_DCM_CRAH", {"Tag": tag, "Type": "IN-ROW", "Row": rn, "Capacity_kW": 30.0, "CHWConnection": "DN50",
                                       "Width": w, "Depth": float(dep), "Height": float(RACK_H), "Facing": r["facing"]})
            crah_inrow.append((tag, x, y0, x + w, y0 + dep))
        x += w
    row_info[rn] = dict(x0=ROW_X0, x1=x, y0=y0, y1=y0 + dep, cy=cy, n=n)

crah_perim = []
for tag, x in CRAH_PERIM:
    el = box_element("IfcUnitaryEquipment", tag, x + 600, 450, FF, 1200, 900, 2000, facing="NORTH",
                     ptype="USERDEFINED", otype="CRAH", kind="CRAH")
    pset(el, "Pset_DCM_CRAH", {"Tag": tag, "Type": "PERIMETER", "CHWConnection": "DN100", "Width": 1200.0, "Depth": 900.0,
                               "Height": 2000.0, "Facing": "NORTH"})
    crah_perim.append((tag, x, 0, x + 1200, 900))

# ---------------- PDUs -----------------
pdu_boxes = []
for tag, rn, x, fac in PDUS:
    ri = row_info[rn]
    if fac == "SOUTH":
        yA = ri["y0"]
    else:
        yA = ri["y1"] - PDU_D
    el = box_element("IfcElectricDistributionBoard", tag, x + PDU_W / 2, yA + PDU_D / 2, FF, PDU_W, PDU_D, PDU_H,
                     facing=fac, ptype="USERDEFINED", otype="PDU", kind="PDU")
    pset(el, "Pset_DCM_PDU", {"Tag": tag, "Row": rn, "Rating_kVA": 22.5, "Width": PDU_W, "Depth": PDU_D, "Height": PDU_H,
                              "Facing": fac, "FrontClearance": 900.0, "DedicatedSpaceAbove": 1800.0})
    pdu_boxes.append((tag, x, yA, x + PDU_W, yA + PDU_D))

# ---------------- containment (CA-01, hot/cold aisle between rows B and C) -----------------
aisle_y0, aisle_y1 = row_info["B"]["y1"], row_info["C"]["y0"]
CONT_SEGS = [(1800, 6600), (7800, 10800), (12600, 13400), (15000, 21000)]
for i, (xa, xb) in enumerate(CONT_SEGS):
    el = box_element("IfcBuildingElementProxy", "CA-01-ROOF-%d" % (i + 1), (xa + xb) / 2, (aisle_y0 + aisle_y1) / 2,
                     CONT_ROOF, xb - xa, aisle_y1 - aisle_y0, 50.0, ptype="USERDEFINED", otype="Containment", kind="CONT")
    pset(el, "Pset_DCM_Containment", {"Tag": "CA-01", "Between": "B/C", "RoofUndersideElevation": CONT_ROOF,
                                      "Segment": i + 1, "BreakReason": "stops/restarts at cross-aisle and column breaks"})

# ---------------- sprinkler heads -----------------
ROOF_STANDOFF = 254.0   # assumed same standoff as ceiling heads (no separate value read for roof heads)
CONT_Y0, CONT_Y1 = aisle_y0, aisle_y1
head_records = []
for i, (hx, hy) in enumerate(HEADS):
    under_roof = (CONT_Y0 < hy < CONT_Y1) and any(xa < hx < xb for xa, xb in CONT_SEGS)
    if under_roof:
        hdef, htop, mount = CONT_ROOF - ROOF_STANDOFF, CONT_ROOF, "CONTAINMENT ROOF SOFFIT"
    else:
        hdef, htop, mount = DEFLECTOR, SOFFIT, "CEILING SLAB SOFFIT"
    pl = f.createIfcLocalPlacement(st_pl, A3((hx, hy, hdef)))
    prof = f.createIfcCircleProfileDef("AREA", None, f.createIfcAxis2Placement2D(P2(0, 0), None), 40.0)
    solid = f.createIfcExtrudedAreaSolid(prof, A3(), D3(0, 0, 1), htop - hdef)
    tag = "SPK-%03d" % (i + 1)
    el = f.createIfcFireSuppressionTerminal(det_guid(), owner, tag, None, None, pl, shape([solid]), None, "SPRINKLER")
    contained.append(el)
    BOXES.append((tag, "SPK", hx - 40, hy - 40, hdef, hx + 40, hy + 40, htop))
    head_records.append((el, tag, hx, hy, hdef, mount))
# ---------------- routing# ---------------- routing -----------------
SEGS = {"TRAY": [], "BUSWAY": [], "CHW": []}


def add_path(svc, pts, z, tag_prefix, drop_last=False):
    for a, b in zip(pts[:-1], pts[1:]):
        SEGS[svc].append(((a[0], a[1], z), (b[0], b[1], z), tag_prefix, False))
    if drop_last:
        a, b, t, _ = SEGS[svc][-1]
        SEGS[svc][-1] = (a, b, t, True)


tz = TRAY_TOP - TRAY_H / 2      # tray centre
bz = BUS_TOP - BUS_H / 2        # busway centre
cz = CHW_CL

TRAY_SPINE_X = 600.0
BUS_SPINE_X = 22800.0
CHW_SPINE_X = 1300.0
tray_y = {k: v["cy"] for k, v in row_info.items()}
bus_y = {k: v["cy"] - 800.0 for k, v in row_info.items()}
chw_y = {k: (1700.0 if k == "A" else v["cy"] + 400.0) for k, v in row_info.items()}

# Tray: entry -> spine (west) -> branches east along each row centreline
add_path("TRAY", [ENTRY_TRAY, (TRAY_SPINE_X, ENTRY_TRAY[1])], tz, "CT-ENTRY")
ys = sorted(tray_y.values(), reverse=True)
prev = ENTRY_TRAY[1]
for y in ys:
    add_path("TRAY", [(TRAY_SPINE_X, prev), (TRAY_SPINE_X, y)], tz, "CT-SPINE")
    prev = y
COVER = 0.85   # >= 80 % row coverage required; 5 % margin
def cov_end_east(rn):
    ri = row_info[rn]
    return round(ri["x0"] + COVER * (ri["x1"] - ri["x0"]))
def cov_end_west(rn):
    ri = row_info[rn]
    return round(ri["x1"] - COVER * (ri["x1"] - ri["x0"]))
for rn, y in tray_y.items():
    add_path("TRAY", [(TRAY_SPINE_X, y), (cov_end_east(rn), y)], tz, "CT-ROW-" + rn)

# Busway: entry -> feeder east (north of rows) -> spine at east end -> branches west along each row
add_path("BUSWAY", [ENTRY_BUS, (BUS_SPINE_X, ENTRY_BUS[1])], bz, "BW-FEEDER")
prev = ENTRY_BUS[1]
for y in sorted(bus_y.values(), reverse=True):
    add_path("BUSWAY", [(BUS_SPINE_X, prev), (BUS_SPINE_X, y)], bz, "BW-SPINE")
    prev = y
for rn, y in bus_y.items():
    add_path("BUSWAY", [(BUS_SPINE_X, y), (cov_end_west(rn), y)], bz, "BW-ROW-" + rn)

# CHW: entry -> spine -> row headers; row-A header extended east to reach all perimeter CRAHs, taps to each
add_path("CHW", [ENTRY_CHW, (CHW_SPINE_X, ENTRY_CHW[1])], cz, "CHW-ENTRY")
prev = ENTRY_CHW[1]
for y in sorted(chw_y.values(), reverse=True):
    add_path("CHW", [(CHW_SPINE_X, prev), (CHW_SPINE_X, y)], cz, "CHW-SPINE")
    prev = y
for rn, y in chw_y.items():
    xend = cov_end_east(rn)
    for (tg, cx0, cy0, cx1, cy1) in crah_inrow:   # header must reach every in-row CRAH of this row
        if cy0 <= row_info[rn]["cy"] <= cy1:
            xend = max(xend, cx0)
    if rn == "A":
        xend = CRAH_PERIM[-1][1] + 600.0
    add_path("CHW", [(CHW_SPINE_X, y), (xend, y)], cz, "CHW-ROW-" + rn)
# perimeter CRAH taps: (row-A header junction) -> under unit centre.  CRAH-01 tap starts on spine.
for tag, x in CRAH_PERIM:
    xc = x + 600.0
    if x <= CHW_SPINE_X <= x + 1200:   # unit already over the spine (CRAH-01)
        continue
    SEGS["CHW"].append(((xc, chw_y["A"], cz), (xc, 450.0, cz), "CHW-TAP-" + tag, True))
# CRAH-01 (x 600-1800) sits on the spine line; extend spine to under unit
SEGS["CHW"].append(((CHW_SPINE_X, chw_y["A"], cz), (CHW_SPINE_X, 450.0, cz), "CHW-TAP-CRAH-01", True))

SECT = {"TRAY": ("rect", TRAY_W, TRAY_H), "BUSWAY": ("rect", BUS_W, BUS_H), "CHW": ("circ", CHW_OD / 2, None)}
CLS = {"TRAY": ("IfcCableCarrierSegment", "CABLETRAYSEGMENT"), "BUSWAY": ("IfcCableSegment", "BUSBARSEGMENT"),
       "CHW": ("IfcPipeSegment", "RIGIDSEGMENT")}

seg_elems = {k: [] for k in SEGS}
lengths = {k: {"underfloor": 0.0, "band_0_2600": 0.0, "overhead": 0.0} for k in SEGS}
systems = {}
for svc in SEGS:
    systems[svc] = f.createIfcDistributionSystem(det_guid(), owner, {"TRAY": "CT-1 Telecom cable tray",
                                                                     "BUSWAY": "BW-1 Power busway",
                                                                     "CHW": "CHW-1 Chilled water"}[svc],
                                                 None, None, None, {"TRAY": "COMMUNICATION", "BUSWAY": "ELECTRICAL", "CHW": "CHILLEDWATER"}[svc])
    f.createIfcRelServicesBuildings(det_guid(), owner, None, None, systems[svc], [bldg])

for svc, segs in SEGS.items():
    kind, s1, s2 = SECT[svc]
    for i, (a, b, tp, is_drop) in enumerate(segs):
        a = np.array(a, float)
        b = np.array(b, float)
        d = b - a
        L = float(np.linalg.norm(d))
        if L < 1e-6:
            continue
        u = d / L
        ax = int(np.argmax(np.abs(u)))
        if ax == 0:
            ref = (0, 1, 0) if u[0] > 0 else (0, -1, 0)
        elif ax == 1:
            ref = (-1, 0, 0) if u[1] > 0 else (1, 0, 0)
        else:
            ref = (1, 0, 0)
        pl = f.createIfcLocalPlacement(st_pl, A3(tuple(a), tuple(u), ref))
        if kind == "rect":
            prof = f.createIfcRectangleProfileDef("AREA", None, f.createIfcAxis2Placement2D(P2(0, 0), None), s1, s2)
            hw, hh = s1 / 2, s2 / 2
        else:
            prof = f.createIfcCircleProfileDef("AREA", None, f.createIfcAxis2Placement2D(P2(0, 0), None), s1)
            hw = hh = s1
        solid = f.createIfcExtrudedAreaSolid(prof, A3(), D3(0, 0, 1), L)
        cls, pt = CLS[svc]
        name = "%s-%03d" % (tp, i + 1)
        otype = None
        if is_drop:
            otype = {"TRAY": "Tray Drop", "BUSWAY": "Busway Tap", "CHW": "CHW Termination/Drop"}[svc]
        el = f.create_entity(cls, GlobalId=det_guid(), OwnerHistory=owner, Name=name, ObjectPlacement=pl,
                             Representation=shape([solid]), PredefinedType=pt)
        if otype:
            el.ObjectType = otype
        contained.append(el)
        seg_elems[svc].append(el)
        lo = np.minimum(a, b)
        hi = np.maximum(a, b)
        ext = np.array([hw, hw, hh]) if ax == 0 else (np.array([hw, hw, hh]) if ax == 1 else np.array([hw, hw, 0]))
        if ax == 0:
            ext = np.array([0, hw, hh])
        elif ax == 1:
            ext = np.array([hw, 0, hh])
        else:
            ext = np.array([hw, hw, 0])
        ins = CHW_INS if svc == "CHW" else 0.0
        e2 = ext + np.where(ext > 0, ins, 0)
        BOXES.append((name, svc, *(lo - e2), *(hi + e2)))
        top = float(max(a[2], b[2]) + hh + ins)
        zone = "UNDERFLOOR" if top <= -FLOOR_PANEL else ("CLEAR_BAND" if top <= MIN_CLEAR else "OVERHEAD")
        lengths[svc]["underfloor" if zone == "UNDERFLOOR" else ("band_0_2600" if zone == "CLEAR_BAND" else "overhead")] += L
        props = {"Service": svc, "SegmentIndex": i + 1, "StartX": float(a[0]), "StartY": float(a[1]), "StartZ": float(a[2]),
                 "EndX": float(b[0]), "EndY": float(b[1]), "EndZ": float(b[2]), "CentrelineLength": L,
                 "TopElevation": top, "BottomElevation": float(min(a[2], b[2]) - hh - ins), "Zone": zone,
                 "ElevationReference": "Finished floor (+0, top of access floor panels)"}
        if svc == "TRAY":
            props.update({"Width": TRAY_W, "Height": TRAY_H, "Designation": "CT-1"})
        elif svc == "BUSWAY":
            props.update({"Width": BUS_W, "Height": BUS_H, "Designation": "BW-1"})
        else:
            props.update({"NominalDiameter": "DN100", "OuterDiameter": CHW_OD, "InsulationThickness": CHW_INS, "Designation": "CHW-1"})
        pset(el, "Pset_DCM_Route", props)
    f.createIfcRelAssignsToGroup(det_guid(), owner, None, None, seg_elems[svc], None, systems[svc])

# Pipe insulation covering (counts in clashes; geometry equals insulated envelope logic above)
# modelled as property on CHW segments (InsulationThickness) - envelope used in self clash check.

# ---------------- supports (no geometry; located at <=1400 c/c) -----------------
max_span = {}
for svc, segs in SEGS.items():
    ms = 0.0
    k = 0
    for (a, b, tp, _) in segs:
        a = np.array(a); b = np.array(b)
        L = float(np.linalg.norm(b - a))
        n = max(1, int(math.ceil(L / SUPPORT_PITCH)))
        span = L / n
        ms = max(ms, span)
        for j in range(n + 1):
            p = a + (b - a) * j / n
            k += 1
            zt = {"TRAY": tz - TRAY_H / 2, "BUSWAY": bz - BUS_H / 2, "CHW": cz - CHW_OD / 2 - CHW_INS}[svc]
            el = f.createIfcBuildingElementProxy(det_guid(), owner, "SUP-%s-%04d" % (svc, k), "Under-floor support (pedestal-mounted)",
                                                 "Support/Hanger " + svc, f.createIfcLocalPlacement(st_pl, A3((p[0], p[1], zt))),
                                                 None, None, "USERDEFINED")
            contained.append(el)
    max_span[svc] = ms

# ---------------- per-head clearance (services passing under each head) -----------------
n_roof_heads = 0
for (el, tag, hx, hy, hdef, mount) in head_records:
    props = {"Tag": tag, "Mounting": mount, "DeflectorElevation": hdef, "ClearZoneDepth": SPR_CLEAR,
             "ClearZoneBottom": hdef - SPR_CLEAR}
    if mount.startswith("CONTAINMENT"):
        n_roof_heads += 1
    for svc in ("TRAY", "BUSWAY", "CHW"):
        tops = [b[7] for b in BOXES if b[1] == svc and b[2] <= hx <= b[5] and b[3] <= hy <= b[6]]
        key = {"TRAY": "Tray", "BUSWAY": "Busway", "CHW": "CHW"}[svc]
        if tops:
            props["PassesUnder_" + key] = True
            props["VerticalClearance_%sTop" % key] = float(hdef - max(tops))
        else:
            props["PassesUnder_" + key] = False
    pset(el, "Pset_DCM_Sprinkler", props)

min_head_clear = min(hdef - SPR_CLEAR - max(b[7] for b in BOXES if b[1] in ("TRAY", "BUSWAY", "CHW")) for (_, _, _, _, hdef, _) in head_records) + SPR_CLEAR
# ---------------- diagnostics -----------------
def gap(b1, b2):
    g = []
    for i in range(3):
        g.append(max(b1[2 + i] - b2[5 + i], b2[2 + i] - b1[5 + i], 0.0) if True else 0)
    return g


trays = [b for b in BOXES if b[1] == "TRAY"]
buses = [b for b in BOXES if b[1] == "BUSWAY"]
min_tb = 1e9
for t in trays:
    for bb in buses:
        g = gap(t, bb)
        min_tb = min(min_tb, max(g))
pdu_chw = 1e9
pdu_chw_each = {}
for (tag, x0, y0, x1, y1), pel in zip(pdu_boxes, [e for e in contained if e.is_a("IfcElectricDistributionBoard")]):
    best = None
    for b in BOXES:
        if b[1] != "CHW":
            continue
        dz = PDU_H - b[7]                       # signed: + means CHW top is below PDU top
        dxy = math.hypot(max(b[2] - x1, x0 - b[5], 0.0), max(b[3] - y1, y0 - b[6], 0.0))
        cand = (dxy, dz)
        if best is None or cand < best:
            best = cand
    pdu_chw_each[tag] = best
    pdu_chw = min(pdu_chw, best[1])
    in_ded = any(b[1] == "CHW" and b[7] > PDU_H and b[2] < x1 and b[5] > x0 and b[3] < y1 and b[6] > y0 and b[4] < PDU_H + 1800
                 for b in BOXES)
    pset(pel, "Pset_DCM_PDUClearance", {"NearestCHW_PlanDistance": float(best[0]), "PDUTopToNearestCHWTop_Vertical": float(best[1]),
                                        "NearestCHWTopElevation": float(PDU_H - best[1]), "CHWInDedicatedSpace": bool(in_ded),
                                        "Note": "CHW is below the access floor; positive value = CHW top below PDU top"})
pset(project, "Pset_DCM_Diagnostics", {
    "TrayBuswayMinSeparation_AnyAxis": float(min_tb),
    "PDUTopToNearestCHW_Vertical": float(pdu_chw),
    "TrayLength_UnderFloor": lengths["TRAY"]["underfloor"], "TrayLength_Overhead": lengths["TRAY"]["overhead"] + lengths["TRAY"]["band_0_2600"],
    "BuswayLength_UnderFloor": lengths["BUSWAY"]["underfloor"], "BuswayLength_Overhead": lengths["BUSWAY"]["overhead"] + lengths["BUSWAY"]["band_0_2600"],
    "CHWLength_UnderFloor": lengths["CHW"]["underfloor"], "CHWLength_Overhead": lengths["CHW"]["overhead"] + lengths["CHW"]["band_0_2600"],
    "MaxUnsupportedSpan_Tray": max_span["TRAY"], "MaxUnsupportedSpan_Busway": max_span["BUSWAY"], "MaxUnsupportedSpan_CHW": max_span["CHW"],
    "MinSprinklerDeflectorToServiceTop": float(min_head_clear),
    "SprinklerHeadsUnderContainmentRoof": int(n_roof_heads),
    "RoutingZone": "Access-floor plenum (-600 to -33); overhead band infeasible (sprinkler clear zone bottom +2336 < 2600 clear height)",
})

f.createIfcRelContainedInSpatialStructure(det_guid(), owner, None, None, contained, storey)

d = os.path.dirname(OUT)
if d:
    os.makedirs(d, exist_ok=True)
try:
    f.header.file_name.time_stamp = "2026-12-09T00:00:00"
except Exception:
    pass
f.write(OUT)

# ---------------- reconciliation log (side file next to IFC) -----------------
SV, SP, PL, BR = 'sheet-verified (glyph-read)', 'sheet-read via OCR, not glyph-verified', 'measured from plan geometry', 'brief-only / not verified on sheet'
recon = {
    "model": "hall_seed005_d100",
    "drawing_set_revision": "Revision as issued - not stated on the sheets read; no revision cloud or later sheet found",
    "toolchain": "ifcopenshell 0.8.4.post1 (installed build; brief specifies 0.8.4 - post1 is a later build of the 0.8.4 release; no 0.8.4-only feature used) + numpy",
    "source_legend": {SV: "value read glyph by glyph off the named sheet", SP: "text found on the sheet by OCR, digits not individually confirmed",
                      PL: "scaled/measured from the plan graphics (26.30 px/m)", BR: "taken from the task brief; not confirmed on any sheet"},
    "notes": [
        {"sheet": "A-301", "source": SV, "note": "Ceiling slab soffit +3050", "applied": "Columns run full clear height FF +0 to +3050; ceiling heads hang from soffit."},
        {"sheet": "A-301/A-602", "source": SV, "note": "Sprinkler standoff 254 mm -> deflector +2796", "applied": "Ceiling heads modelled with deflector at +2796."},
        {"sheet": "A-301/F-101 (brief)", "source": SP, "note": "460 mm clear below every deflector (F-101 note OCR reads 'MAINTAIN 4?0 MM CLEAR BELOW EVERY DEFLECTOR')", "applied": "Keep-out to +2336 under ceiling heads and to +1286 under roof heads; no service above -100 (clearance >= %.0f mm)." % min_head_clear},
        {"sheet": "brief (F-101 note text partly OCR'd)", "source": BR, "note": "NFPA 13 obstruction rule within 450 mm below a deflector", "applied": "No service above floor, so nothing within 450 mm of any deflector."},
        {"sheet": "A-301/brief", "source": SP, "note": "Minimum clear height 2600 mm (ANSI/TIA-942)", "applied": "Enforced as headroom; clear zone bottom +2336 < 2600 so no overhead band exists -> all services under floor."},
        {"sheet": "A-301", "source": SV, "note": "Access floor panels 33 mm, top +0; structural slab -600", "applied": "IfcSlab -33..0; services kept between -583 and -100."},
        {"sheet": "A-301 note / brief", "source": BR, "note": "Access-floor plenum usable for routing", "applied": "Basis for under-floor routing (brief states it explicitly)."},
        {"sheet": "coordinator choice (no drawing note)", "source": "coordinator decision", "note": "Tiers: tray top -100, busway top -253, CHW CL -500", "applied": "Tray/busway separated vertically and in plan."},
        {"sheet": "A-101", "source": SP, "note": "Tile grid 600 mm, origin SW interior corner; tile address = SW corner", "applied": "Racks snapped to tiles; rows start at tile D (X=1800), confirmed by plan geometry."},
        {"sheet": "A-101/M-101", "source": PL, "note": "7200 structural grid offset 150 from tile grid", "applied": "Columns at 7050+7200k; cabinets stay on tiles and skip structural bays (Z600 gaps)."},
        {"sheet": "A-101/M-101", "source": PL, "note": "Cross-aisle (CA) re-registers each row", "applied": "CA gap widths per row from plan: A 1600, B 1400, C 1800, D 1400."},
        {"sheet": "A-601", "source": SP, "note": "Rack schedule A26/B21/C20/D27 = 94 cabinets; 42U, 2000 h, 8 kW; depth 1200 (C1/N1) / 1070 (C2/N2)", "applied": "94 IfcFurniture 'Rack'; bay-by-bay sequence reconciled with plan."},
        {"sheet": "A-601", "source": SP, "note": "In-row CRAH 600 wide, 30 kW, DN50 (12); perimeter CRAH 1200x900, DN100 (4)", "applied": "16 IfcUnitaryEquipment 'CRAH' (perimeter size digits partly unverified)."},
        {"sheet": "A-601/E-101", "source": SP, "note": "PDU 762x813x1839, 22.5 kVA, 900 front clearance (width digits '7??' unverified)", "applied": "4 PDUs, see query Q1 for positions."},
        {"sheet": "A-602", "source": SV, "note": "CT-1 cable tray 683 x 127, zone OVERHEAD PLENUM", "applied": "Section used; zone overridden to access-floor plenum - see query Q3."},
        {"sheet": "A-602 (table) / E-101 (brief)", "source": SP, "note": "BW-1 busway 128 x 147; support spacing 1500 max", "applied": "Supports placed at <=1400 c/c (max busway span %.0f mm)." % max_span["BUSWAY"]},
        {"sheet": "A-602/M-101", "source": SP, "note": "CHW-1 DN100 OD 114.3, insulation 25.4 min", "applied": "Insulated envelope dia. 165.1 used in clash checks."},
        {"sheet": "A-602", "source": SP, "note": "Containment CA-01 between rows B/C, roof underside +2000", "applied": "Roof +2000..+2050 over aisle in 4 segments."},
        {"sheet": "F-101", "source": SP, "note": "Heads under the containment roof hang from the roof soffit, not the ceiling (note OCR)", "applied": "%d heads inside roof footprints modelled at deflector +1746 (assumed same 254 standoff), body to +2000." % n_roof_heads},
        {"sheet": "F-101/brief", "source": BR, "note": "Heads required beneath runs wider than 1200 mm and beneath containment roofs", "applied": "Only service wider than 1200: none (tray 683). Containment roof heads provided (above)."},
        {"sheet": "F-101", "source": PL, "note": "104 sprinkler heads at plan positions", "applied": "All 104 heads extracted automatically and modelled."},
        {"sheet": "E-101/M-101", "source": PL, "note": "Service entry marker on west wall at Y~12.45 m", "applied": "Tray Y 12090, CHW Y 12470, busway Y 12850 - see query Q4."},
        {"sheet": "brief", "source": BR, "note": "Tray/busway 300 mm separation on at least one axis", "applied": "Min achieved separation %.1f mm (any axis)." % min_tb},
        {"sheet": "brief / E-101", "source": BR, "note": "No CHW in 1800 mm dedicated space above PDU", "applied": "CHW all below floor; PDU top to nearest CHW top %.1f mm (per PDU in Pset_DCM_PDUClearance)." % pdu_chw},
        {"sheet": "brief", "source": BR, "note": "Each row served >=80 % within 2500 mm; CHW within 2500 mm of every CRAH", "applied": "Rows covered >=85 %; max CRAH-to-CHW plan distance 617 mm."},
    ],
    "queries": [
        {"id": "Q1", "to": "Architect (A-601/A-101)", "subject": "PDU-02/03/04 schedule tiles AN10/AL14/AD19 disagree with E-101/A-101 plan positions (X 22800/22400/24000)", "interim_basis": "Plan governs per A-601 note (schedule does not locate equipment); PDU-01 agrees."},
        {"id": "Q2", "to": "Architect (A-601)", "subject": "CRAH-04 schedule tile read AO01 (X 24000) vs plan X 25200 (AQ01)", "interim_basis": "Plan position used."},
        {"id": "Q3", "to": "MEP engineer (A-602)", "subject": "A-602 assigns CT-1/BW-1/CHW-1 to the overhead plenum, but the sprinkler clear zone (+2336) is below the 2600 clear height, leaving no legal overhead band", "interim_basis": "All three services routed in the access-floor plenum; confirmation of zone change required."},
        {"id": "Q4", "to": "MEP / electrical engineer (E-101/M-101)", "subject": "Single west-wall entry marker shared by busway feed and telecom riser; exact entry Y per service not dimensioned", "interim_basis": "Entries split at Y 12090/12470/12850 to keep 300 mm tray-busway separation."},
        {"id": "Q5", "to": "Fire protection engineer (F-101)", "subject": "Deflector standoff for heads hung from the containment roof not stated", "interim_basis": "254 mm assumed (deflector +1746)."},
        {"id": "Q6", "to": "Structural engineer (A-101)", "subject": "Column size not dimensioned; scaled ~600 mm from plan symbol", "interim_basis": "600 x 600 modelled."},
    ],
    "unverified_values": ["Column size 600 mm (scaled)", "Entry Y positions (single marker)", "Containment roof break positions",
                          "Roof-head standoff 254 mm", "PDU width 762 and perimeter CRAH size digits",
                          "460/2600/450/1200/2500/1500 mm rule values beyond the OCR text noted above"],
    "lengths_mm": lengths,
    "max_unsupported_span_mm": max_span,
}
try:
    with open(os.path.join(d if d else ".", "reconciliation.json"), "w") as fh:
        json.dump(recon, fh, indent=1)
except Exception:
    pass

if __name__ == "__main__" and os.environ.get("DCM_DEBUG"):
    print("racks", rack_count, {k: (v["x0"], v["x1"], v["n"]) for k, v in row_info.items()})
    print("lengths", lengths, "min_tb", min_tb)
    # self clash check
    bx = BOXES
    bad = 0
    for i in range(len(bx)):
        for j in range(i + 1, len(bx)):
            a, b = bx[i], bx[j]
            if a[1] == b[1] and a[1] in ("TRAY", "BUSWAY", "CHW"):
                continue
            ov = [min(a[5 + k], b[5 + k]) - max(a[2 + k], b[2 + k]) for k in range(3)]
            if min(ov) > 2.0:
                bad += 1
                if bad < 30:
                    print("CLASH", a[0], b[0], ov)
    print("clashes", bad)
    for (cx, cy) in COLUMNS:   # robustness: columns extended to structural slab
        for b in BOXES:
            if b[1] in SEGS:
                ov = [min(b[5], cx + 300) - max(b[2], cx - 300), min(b[6], cy + 300) - max(b[3], cy - 300)]
                if min(ov) > 2: print("COLUMN-FOOTPRINT CROSSING", b[0], cx, cy)
    for rn, ri in row_info.items():
        for svc in SEGS:
            cov = np.zeros(int(ri["x1"] - ri["x0"]), bool)
            for b in BOXES:
                if b[1] != svc: continue
                dy = max(b[3] - ri["y1"], ri["y0"] - b[6], 0)
                if dy <= 2500 and b[5] - b[2] > 2 * 0 and (b[5]-b[2]) > (b[6]-b[3]) :
                    lo = int(max(b[2], ri["x0"]) - ri["x0"]); hi = int(min(b[5], ri["x1"]) - ri["x0"])
                    if hi > lo: cov[lo:hi] = True
            print("cover", rn, svc, round(cov.mean(), 3))
    for (tg, x0, y0, x1, y1) in crah_inrow + crah_perim:
        dmin = 1e9
        for b in BOXES:
            if b[1] != "CHW": continue
            dx = max(b[2] - x1, x0 - b[5], 0); dy = max(b[3] - y1, y0 - b[6], 0)
            dmin = min(dmin, math.hypot(dx, dy))
        print("crah", tg, round(dmin))
