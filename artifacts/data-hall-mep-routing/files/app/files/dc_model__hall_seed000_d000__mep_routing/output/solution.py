#!/usr/bin/env python3
"""Data hall hall_seed000_d000 - coordination model + overhead/under-floor MEP routing.

Builds an IFC4 model (millimetre units) with ifcopenshell 0.8.4 + numpy only.
All values below were read off the seven drawing sheets (A-101, A-301, A-601,
A-602, M-101, E-101, F-101) and are baked in as literals; the PNGs are not read.

Usage:  python3 solution.py [output.ifc]      (default output/model.ifc)
"""
import sys
import os
import math
import ifcopenshell
import ifcopenshell.guid

OUT_PATH = sys.argv[1] if len(sys.argv) > 1 else os.path.join("output", "model.ifc")

# ----------------------------------------------------------------------------
# 1. DRAWING DATA (literals)
# ----------------------------------------------------------------------------
TILE = 600.0                       # A-101 note: 600 mm access-floor grid
ROOM_X, ROOM_Y = 27000.0, 21000.0  # A-101: 45 x 35 tiles, origin = SW internal corner
FFL = 0.0                          # A-301 / A-602: top of access-floor panel = +0
PANEL_T = 35.0                     # A-602: access floor panel 35 thk
SLAB_TOP = -600.0                  # A-602: top of structural slab -600
SOFFIT = 3600.0                    # A-301 / A-602: ceiling slab soffit +3600
CLEAR_MIN = 2600.0                 # A-602: minimum clear height (nothing below)
DEFLECTOR = SOFFIT - 25.4          # A-602: sprinkler deflector 25.4 below soffit
STANDOFF = 460.0                   # A-602 / A-301: keep 460 clear below deflector
PLENUM_TOP_MAX = FFL - PANEL_T - 20.0   # A-301 note 3 (TIA-942-B 6.2): -55

RACK_DEPTH = 1200.0                # A-601: depth 1200 (all rows)
RACK_H = 2000.0                    # A-601: height 2000
RACK_RU = 42
RACK_KW = 8.0
BAY_W = {"C1": 600.0, "N1": 800.0, "CU": 600.0, "SP": 600.0, "X600": 600.0, "X800": 800.0}
CA_EAST = 11400.0                  # A-101 note 5: cross-aisle east edge common to all rows

# A-601 cabinet schedule (bay sequence west->east, first tile column D = x 1800)
ROWS = {
    #      y_south, facing, sequence
    "A": (2400.0, "SOUTH", [("C1", 4), ("CU", 1), ("C1", 3), ("N1", 1), ("C1", 3), ("CU", 1), ("CA", 1),
                            ("C1", 6), ("SP", 1), ("CU", 1), ("C1", 5)]),
    "B": (5400.0, "NORTH", [("C1", 4), ("CU", 1), ("C1", 5), ("N1", 2), ("CU", 1), ("CA", 1),
                            ("C1", 7), ("SP", 1), ("CU", 1), ("C1", 5)]),
    "C": (7800.0, "SOUTH", [("C1", 3), ("CU", 1), ("C1", 6), ("X600", 2), ("CU", 1), ("CA", 1),
                            ("N1", 1), ("C1", 4), ("CU", 1), ("SP", 1), ("C1", 1), ("X600", 2), ("C1", 3)]),
    "D": (10800.0, "NORTH", [("C1", 4), ("CU", 1), ("C1", 3), ("N1", 2), ("C1", 2), ("CU", 1), ("CA", 1),
                             ("C1", 7), ("SP", 1), ("CU", 1), ("C1", 5)]),
    "E": (13200.0, "SOUTH", [("C1", 4), ("CU", 1), ("C1", 5), ("N1", 1), ("C1", 1), ("CU", 1), ("CA", 1),
                             ("C1", 6), ("SP", 1), ("CU", 1), ("C1", 5)]),
    "F": (16200.0, "NORTH", [("C1", 4), ("CU", 1), ("C1", 5), ("X600", 2), ("CU", 1), ("CA", 1),
                             ("N1", 2), ("C1", 5), ("SP", 1), ("X600", 1), ("CU", 1), ("C1", 4)]),
}
ROW_X0 = 3 * TILE                  # first tile column D
ROW_QTY = {"A": 22, "B": 23, "C": 18, "D": 23, "E": 22, "F": 20}   # A-601 QTY (total 128)

# Structural columns (A-101 / M-101 / E-101 / F-101): 600 x 600 on an 8400 grid
COL_SIZE = 600.0
COLUMNS = [(8400.0, 8400.0), (16800.0, 8400.0), (25200.0, 8400.0),
           (8400.0, 16800.0), (16800.0, 16800.0), (25200.0, 16800.0)]

# A-601 CRAH schedule: perimeter units 1200 x 900, H 2000, facing NORTH, tiles B01 P01 AC01 AQ01
CRAH_PERIM = [("CRAH-01", 1 * TILE, 0.0), ("CRAH-02", 15 * TILE, 0.0),
              ("CRAH-03", 28 * TILE, 0.0), ("CRAH-04", 42 * TILE, 0.0)]
CRAH_W, CRAH_D, CRAH_H = 1200.0, 900.0, 2000.0

# A-601 PDU schedule: 762 x 813, H 1905, 225 kVA, front flush with row front (A-101 note 8)
PDU_W, PDU_D, PDU_H = 762.0, 813.0, 1905.0
PDUS = [("PDU-01", "A", 35), ("PDU-02", "B", 36), ("PDU-03", "C", 35),
        ("PDU-04", "D", 36), ("PDU-05", "E", 35), ("PDU-06", "F", 36)]

# A-602 containment: cold aisles B/C and D/E, roof underside +2000, 55.5 thick
CONT_ROOF_Z, CONT_ROOF_T = 2000.0, 55.5
CONTAINMENTS = [("CAC-BC", 6600.0, 7800.0), ("CAC-DE", 12000.0, 13200.0)]

# F-101 sprinkler heads: 63 ceiling (3000 grid, relocated where structure) + 16 in-aisle
CEIL_HEADS = []
for j in range(7):
    for i in range(9):
        CEIL_HEADS.append([1500.0 + 3000.0 * i, 1500.0 + 3000.0 * j])
# Relocated heads. F-101 red post-issue detail: "COLUMN KEEP-OUT - HEAD RELOCATED CLEAR",
# dimensioned "1500 KEEP-OUT" = 1500 x 1500 square centred on each column (450 beyond each
# 600 face). F-101 note 3: a head interrupted by structure is relocated to the NEAREST CLEAR
# TILE (600 grid, heads at tile centres), not omitted. Direction follows the shift drawn on plan.
COL_KEEPOUT = 1500.0
for h in CEIL_HEADS:
    if h == [16500.0, 16500.0]:      # inside keep-out of COL at 16800,16800 -> one tile west
        h[0] = 15900.0
    if h == [25500.0, 16500.0]:      # inside keep-out of COL at 25200,16800 -> one tile south
        h[1] = 15900.0
for (hx_, hy_) in CEIL_HEADS:        # build-time assertion: every head clear of every keep-out
    for (cx_, cy_) in [(8400.0, 8400.0), (16800.0, 8400.0), (25200.0, 8400.0),
                       (8400.0, 16800.0), (16800.0, 16800.0), (25200.0, 16800.0)]:
        assert abs(hx_ - cx_) > COL_KEEPOUT / 2 or abs(hy_ - cy_) > COL_KEEPOUT / 2
AISLE_HEAD_X = [2300.0, 4770.0, 7250.0, 9725.0, 11900.0, 14380.0, 16860.0, 19335.0]   # F-101 solid heads
AISLE_HEAD_Y = [7200.0, 12600.0]   # cold-aisle centrelines B/C and D/E
AISLE_DEFLECTOR = 1890.0           # A-301 red post-issue callout "IN-AISLE HEAD +1890" (head drops 110 from roof underside +2000, F-101 note 8)

# Service sections (A-602 pathway table / E-101 / M-101)
TRAY_W, TRAY_H = 683.0, 127.0      # T1 ladder tray, 610 nominal
BUS_W, BUS_H = 128.0, 147.0        # P1 busway
PIPE_OD, INSUL = 114.3, 25.4       # CW1 DN100 steel + 25.4 insulation
PIPE_R = PIPE_OD / 2.0
PIPE_R_INS = PIPE_R + INSUL        # 82.55

# Service entries (M-101 CHW supply, E-101 busway feed + telecom entry): west wall, y 9900
ENTRY_Y = 9900.0

# ----------------------------------------------------------------------------
# 2. ROUTE DESIGN
# ----------------------------------------------------------------------------
# One trunk line per hot aisle serves the two rows either side (1500 mm from each row
# centreline < 2500).  Hot aisles: A/B y 3600-5400, C/D 9000-10800, E/F 14400-16200.
HOT = [4500.0, 9900.0, 15300.0]
SPINE_X = 1800.0                   # spine on the west end line of the rows (rows start at tile D, x 1800)
COVER = 0.82                       # each line runs 82 % of its rows (gate: >= 80 %)
# east end of each hot-aisle line = max east end of the two rows it serves
# Tray: overhead, bottom +2700 (>= 2600 headroom), top +2827 (<= deflector-460 = 3114.6)
TRAY_ZC = 2700.0 + TRAY_H / 2.0
# Busway: under-floor plenum, top -60 (<= -55)
BUS_ZC = -60.0 - BUS_H / 2.0
# CHW: under-floor plenum, lower tier, centre -420 (insulated -502.55..-337.45)
PIPE_ZC = -420.0


def row_layout(name):
    y0, facing, seq = ROWS[name]
    x = ROW_X0
    out = []
    for code, n in seq:
        if code == "CA":
            out.append(("CA", x, CA_EAST))
            x = CA_EAST
            continue
        for _ in range(n):
            w = BAY_W[code]
            out.append((code, x, x + w))
            x += w
    return out


def row_extent(name):
    lay = [b for b in row_layout(name) if b[0] in ("C1", "N1", "CU")]
    return lay[0][1], lay[-1][2]


# ----------------------------------------------------------------------------
# 3. IFC helpers
# ----------------------------------------------------------------------------
f = ifcopenshell.file(schema="IFC4")


_GUID_N = [0]


def guid():
    """Deterministic GUIDs (md5 of a running counter) so reruns give identical files."""
    import hashlib
    _GUID_N[0] += 1
    h = hashlib.md5(("hall_seed000_d000-%d" % _GUID_N[0]).encode()).hexdigest()
    return ifcopenshell.guid.compress(h)


owner = None
pt = lambda c: f.createIfcCartesianPoint([float(v) for v in c])
dr = lambda c: f.createIfcDirection([float(v) for v in c])


def axis2p3d(loc, axis=(0, 0, 1), ref=(1, 0, 0)):
    return f.createIfcAxis2Placement3D(pt(loc), dr(axis), dr(ref))


person = f.createIfcPerson(None, "Coordinator", None, None, None, None, None, None)
org = f.createIfcOrganization(None, "MEP Coordination", None, None, None)
pao = f.createIfcPersonAndOrganization(person, org, None)
app = f.createIfcApplication(org, "1.0", "dc_model solution.py", "dcmodel")
owner = f.createIfcOwnerHistory(pao, app, None, "NOTDEFINED", None, None, None, 1796601600)

units = f.createIfcUnitAssignment([
    f.createIfcSIUnit(None, "LENGTHUNIT", "MILLI", "METRE"),
    f.createIfcSIUnit(None, "AREAUNIT", None, "SQUARE_METRE"),
    f.createIfcSIUnit(None, "VOLUMEUNIT", None, "CUBIC_METRE"),
    f.createIfcSIUnit(None, "PLANEANGLEUNIT", None, "RADIAN"),
])
ctx = f.createIfcGeometricRepresentationContext(None, "Model", 3, 1.0e-5, axis2p3d((0, 0, 0)), None)
body_ctx = f.createIfcGeometricRepresentationSubContext("Body", "Model", None, None, None, None,
                                                         ctx, None, "MODEL_VIEW", None)
project = f.createIfcProject(guid(), owner, "DC hall_seed000_d000", "Data hall MEP coordination",
                             None, None, None, [ctx], units)

world_pl = f.createIfcLocalPlacement(None, axis2p3d((0, 0, 0)))
site = f.createIfcSite(guid(), owner, "Site", None, None, world_pl, None, None, "ELEMENT",
                       None, None, None, None, None)
bldg_pl = f.createIfcLocalPlacement(world_pl, axis2p3d((0, 0, 0)))
building = f.createIfcBuilding(guid(), owner, "Data Centre", None, None, bldg_pl, None, None,
                               "ELEMENT", None, None, None)
storey_pl = f.createIfcLocalPlacement(bldg_pl, axis2p3d((0, 0, 0)))
storey = f.createIfcBuildingStorey(guid(), owner, "Data Hall", None, None, storey_pl, None, None,
                                   "ELEMENT", 0.0)
f.createIfcRelAggregates(guid(), owner, None, None, project, [site])
f.createIfcRelAggregates(guid(), owner, None, None, site, [building])
f.createIfcRelAggregates(guid(), owner, None, None, building, [storey])
space = f.createIfcSpace(guid(), owner, "DATA HALL", "Data hall 27000 x 21000, +0 = top of access floor",
                         None, f.createIfcLocalPlacement(storey_pl, axis2p3d((0, 0, 0))), None, "Data Hall",
                         "ELEMENT", "INTERNAL", None)
f.createIfcRelAggregates(guid(), owner, None, None, storey, [space])

ELEMENTS = []


def shape(items):
    rep = f.createIfcShapeRepresentation(body_ctx, "Body", "SweptSolid", items)
    return f.createIfcProductDefinitionShape(None, None, [rep])


def rect_solid(w, d, h):
    """Rectangle w (local x) by d (local y) centred at origin, extruded +Z by h."""
    prof = f.createIfcRectangleProfileDef("AREA", None,
                                          f.createIfcAxis2Placement2D(f.createIfcCartesianPoint([0.0, 0.0]), None),
                                          float(w), float(d))
    return f.createIfcExtrudedAreaSolid(prof, axis2p3d((0, 0, 0)), dr((0, 0, 1)), float(h))


def circ_solid(r, h):
    prof = f.createIfcCircleProfileDef("AREA", None,
                                       f.createIfcAxis2Placement2D(f.createIfcCartesianPoint([0.0, 0.0]), None),
                                       float(r))
    return f.createIfcExtrudedAreaSolid(prof, axis2p3d((0, 0, 0)), dr((0, 0, 1)), float(h))


def add_pset(el, name, props):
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
    ps = f.createIfcPropertySet(guid(), owner, name, None, vals)
    f.createIfcRelDefinesByProperties(guid(), owner, None, None, [el], ps)


def place_box(cls, name, x0, y0, z0, w, d, h, rot180=False, **attrs):
    """Axis-aligned box occupying [x0,x0+w] x [y0,y0+d] x [z0,z0+h]. Placement at the
    footprint centre; a 180 deg facing rotation is applied about that centre."""
    cx, cy = x0 + w / 2.0, y0 + d / 2.0
    ref = (-1, 0, 0) if rot180 else (1, 0, 0)
    pl = f.createIfcLocalPlacement(storey_pl, axis2p3d((cx, cy, z0), (0, 0, 1), ref))
    el = f.create_entity(cls, GlobalId=guid(), OwnerHistory=owner, Name=name,
                         ObjectPlacement=pl, Representation=shape([rect_solid(w, d, h)]), **attrs)
    ELEMENTS.append(el)
    return el


# ----------------------------------------------------------------------------
# 4. BACKGROUND MODEL
# ----------------------------------------------------------------------------
# Access floor (35 mm panel following the room outline, top at +0)
af = place_box("IfcCovering", "Access floor", 0, 0, FFL - PANEL_T, ROOM_X, ROOM_Y, PANEL_T,
               PredefinedType="FLOORING")
add_pset(af, "Pset_DCM_AccessFloor", {"PanelThickness_mm": PANEL_T, "TopElevation_mm": FFL,
                                       "TileGrid_mm": TILE, "Source": "A-301 note 6 / A-602 datum table"})

# Columns: +0 to soffit
for i, (cx, cy) in enumerate(COLUMNS):
    c = place_box("IfcColumn", "COL-%02d" % (i + 1), cx - COL_SIZE / 2, cy - COL_SIZE / 2, FFL,
                  COL_SIZE, COL_SIZE, SOFFIT - FFL, PredefinedType="COLUMN")
    add_pset(c, "Pset_DCM_Column", {"Size_mm": "600x600", "BaseElevation_mm": FFL,
                                     "TopElevation_mm": SOFFIT, "HardObstruction": True})

# Racks, in-row CRAHs
rack_count = 0
inrow = []
for rname, (y0, facing, seq) in ROWS.items():
    n = 0
    cu = 0
    for code, xa, xb in row_layout(rname):
        rot = (facing == "SOUTH")
        if code in ("C1", "N1"):
            n += 1
            tag = "RACK-%s%02d" % (rname, n)
            col = int(round(xa // TILE))
            tile = (chr(65 + col) if col < 26 else "A" + chr(65 + col - 26)) + "%02d" % (int(y0 // TILE) + 1)
            r = place_box("IfcFurniture", tag, xa, y0, FFL, xb - xa, RACK_DEPTH, RACK_H, rot180=rot,
                          PredefinedType="USERDEFINED", ObjectType="Rack")
            add_pset(r, "Pset_DCM_Rack", {"Tag": tag, "Row": rname, "CabinetType": code, "Tile": tile,
                                           "Facing": facing, "Width_mm": float(xb - xa),
                                           "Depth_mm": RACK_DEPTH, "Height_mm": RACK_H, "RU": RACK_RU,
                                           "DesignLoad_kW": RACK_KW})
            rack_count += 1
        elif code == "CU":
            cu += 1
            tag = "CRAH-%s%d" % (rname, cu)
            u = place_box("IfcUnitaryEquipment", tag, xa, y0, FFL, xb - xa, RACK_DEPTH, CRAH_H, rot180=rot,
                          PredefinedType="USERDEFINED", ObjectType="CRAH")
            add_pset(u, "Pset_DCM_CRAH", {"Tag": tag, "Type": "IN-ROW", "Row": rname, "Facing": facing,
                                           "Width_mm": 600.0, "Depth_mm": RACK_DEPTH, "Height_mm": CRAH_H,
                                           "ChilledWater": "DN50"})
            inrow.append((tag, xa, y0, xb, y0 + RACK_DEPTH))
    assert n == ROW_QTY[rname], (rname, n)
assert rack_count == 128

# Perimeter CRAHs
for tag, x0, y0 in CRAH_PERIM:
    u = place_box("IfcUnitaryEquipment", tag, x0, y0, FFL, CRAH_W, CRAH_D, CRAH_H,
                  PredefinedType="USERDEFINED", ObjectType="CRAH")
    add_pset(u, "Pset_DCM_CRAH", {"Tag": tag, "Type": "PERIMETER", "Facing": "NORTH",
                                   "Width_mm": CRAH_W, "Depth_mm": CRAH_D, "Height_mm": CRAH_H,
                                   "ChilledWater": "DN100"})

# PDUs
for tag, rname, colidx in PDUS:
    y0, facing, _ = ROWS[rname]
    x0 = colidx * TILE
    if facing == "SOUTH":
        py0 = y0                       # front (south) flush with row front line
    else:
        py0 = y0 + RACK_DEPTH - PDU_D  # front (north) flush with row front line
    p = place_box("IfcElectricDistributionBoard", tag, x0, py0, FFL, PDU_W, PDU_D, PDU_H,
                  rot180=(facing == "SOUTH"), PredefinedType="USERDEFINED", ObjectType="PDU")
    add_pset(p, "Pset_DCM_PDU", {"Tag": tag, "Row": rname, "Facing": facing, "Rating_kVA": 225.0,
                                  "Height_mm": PDU_H, "DedicatedSpaceAbove_mm": 1800.0,
                                  "WorkingSpaceFront_mm": 900.0})

# Containment (cold-aisle roofs, broken at the cross aisle)
for tag, ya, yb in CONTAINMENTS:
    rows_here = [k for k, v in ROWS.items() if v[0] + RACK_DEPTH == ya or v[0] == yb]
    east = max(row_extent(k)[1] for k in rows_here)
    ca_west = max(b[1] for k in rows_here for b in row_layout(k) if b[0] == "CA")
    for part, (xa, xb) in enumerate([(ROW_X0, ca_west), (CA_EAST, east)]):
        c = place_box("IfcBuildingElementProxy", "%s-%d" % (tag, part + 1), xa, ya, CONT_ROOF_Z,
                      xb - xa, yb - ya, CONT_ROOF_T, PredefinedType="USERDEFINED", ObjectType="Containment")
        add_pset(c, "Pset_DCM_Containment", {"Tag": tag, "Rows": "/".join(rows_here),
                                              "RoofUnderside_mm": CONT_ROOF_Z,
                                              "RoofTop_mm": CONT_ROOF_Z + CONT_ROOF_T, "Doors": 4})

# Sprinkler heads (pendent; small body from deflector up to soffit / roof)
HEAD_R = 25.0
heads = []
for k, (hx, hy) in enumerate(CEIL_HEADS):
    s = f.createIfcFireSuppressionTerminal(guid(), owner, "SPK-C%02d" % (k + 1), None, None,
                                           f.createIfcLocalPlacement(storey_pl, axis2p3d((hx, hy, DEFLECTOR))),
                                           shape([circ_solid(HEAD_R, SOFFIT - DEFLECTOR)]), None, "SPRINKLER")
    ELEMENTS.append(s)
    add_pset(s, "Pset_DCM_Sprinkler", {"Type": "CEILING", "DeflectorElevation_mm": DEFLECTOR,
                                        "KeepClearBelow_mm": STANDOFF,
                                        "KeepClearBottom_mm": DEFLECTOR - STANDOFF})
    heads.append((hx, hy, DEFLECTOR))
k = 0
for hy in AISLE_HEAD_Y:
    for hx in AISLE_HEAD_X:
        k += 1
        dz = AISLE_DEFLECTOR          # A-301 red markup: IN-AISLE HEAD +1890
        s = f.createIfcFireSuppressionTerminal(guid(), owner, "SPK-A%02d" % k, None, None,
                                               f.createIfcLocalPlacement(storey_pl, axis2p3d((hx, hy, dz))),
                                               shape([circ_solid(HEAD_R, CONT_ROOF_Z - AISLE_DEFLECTOR)]), None, "SPRINKLER")
        ELEMENTS.append(s)
        add_pset(s, "Pset_DCM_Sprinkler", {"Type": "IN-AISLE", "DeflectorElevation_mm": dz,
                                            "KeepClearBelow_mm": STANDOFF})
        heads.append((hx, hy, dz))

# ----------------------------------------------------------------------------
# 5. SERVICES
# ----------------------------------------------------------------------------
SEGMENTS = []   # (service, p0, p1) for self-check


def seg(service, cls, ptype, name, p0, p1, objtype=None):
    p0 = [float(v) for v in p0]
    p1 = [float(v) for v in p1]
    d = [b - a for a, b in zip(p0, p1)]
    nz = [i for i in range(3) if abs(d[i]) > 1e-6]
    assert len(nz) == 1, (name, p0, p1)
    ax = nz[0]
    if d[ax] < 0:
        p0, p1 = p1, p0
    L = abs(d[ax])
    if ax == 0:
        axis, ref = (1, 0, 0), (0, 1, 0)
    elif ax == 1:
        axis, ref = (0, 1, 0), (-1, 0, 0)
    else:
        axis, ref = (0, 0, 1), (1, 0, 0)
    if service == "CHW":
        solid = circ_solid(PIPE_R, L)
    elif service == "TRAY":
        solid = rect_solid(TRAY_W, TRAY_H, L) if ax != 2 else rect_solid(TRAY_W, TRAY_H, L)
    else:
        solid = rect_solid(BUS_W, BUS_H, L)
    pl = f.createIfcLocalPlacement(storey_pl, axis2p3d(p0, axis, ref))
    el = f.create_entity(cls, GlobalId=guid(), OwnerHistory=owner, Name=name, ObjectPlacement=pl,
                         Representation=shape([solid]), PredefinedType=ptype,
                         ObjectType=objtype)
    ELEMENTS.append(el)
    zc = p0[2]
    if service == "CHW":
        half_h = PIPE_R_INS
        size = "DN100 OD114.3 + 25.4 insulation"
    elif service == "TRAY":
        half_h = TRAY_H / 2
        size = "683W x 127H ladder"
    else:
        half_h = BUS_H / 2
        size = "128W x 147H busway"
    zone = "UNDERFLOOR" if zc + half_h <= FFL else ("CLEAR_HEIGHT_BAND" if zc - half_h >= CLEAR_MIN else "OCCUPIED")
    add_pset(el, "Pset_DCM_Service", {
        "Service": service, "Size": size, "Length_mm": float(L),
        "CentrelineElevation_mm": float(zc), "BottomElevation_mm": float(zc - half_h),
        "TopElevation_mm": float(zc + half_h), "Zone": zone,
        "StartX_mm": p0[0], "StartY_mm": p0[1], "EndX_mm": p1[0], "EndY_mm": p1[1]})
    if service == "CHW":
        add_pset(el, "Pset_DCM_Insulation", {"InsulationThickness_mm": INSUL, "OuterDiameter_mm": 165.1})
    SEGMENTS.append((service, p0, p1, name))
    return el


def run_network(service, cls, ptype, prefix, z, trunk_y, drops=(), crah04=None):
    """Entry (x=0, ENTRY_Y) -> spine at SPINE_X -> one trunk per row pair.
    trunk_y: 3 trunk elevations in plan (row pairs A/B, C/D, E/F).
    drops: list of (x, y_end) taps off trunk 0 (spine itself when x == SPINE_X).
    crah04: (x_end, x_drop, y_drop_end) extension of trunk 0 to the far perimeter CRAH."""
    n = [0]

    def S(p0, p1, ot=None):
        n[0] += 1
        return seg(service, cls, ptype, "%s-%02d" % (prefix, n[0]), p0, p1, ot)

    S((0, ENTRY_Y, z), (SPINE_X, ENTRY_Y, z), "%s Entry" % service)
    lo = min([trunk_y[0]] + [y for x, y in drops if x == SPINE_X])
    S((SPINE_X, ENTRY_Y, z), (SPINE_X, trunk_y[0], z))
    if lo < trunk_y[0]:
        S((SPINE_X, trunk_y[0], z), (SPINE_X, lo, z), "%s Drop to CRAH-01" % service)
    S((SPINE_X, ENTRY_Y, z), (SPINE_X, trunk_y[2], z))
    pairs = [("A", "B"), ("C", "D"), ("E", "F")]
    for k, (hy, pr) in enumerate(zip(trunk_y, pairs)):
        east = max(row_extent(r)[0] + COVER * (row_extent(r)[1] - row_extent(r)[0]) for r in pr)
        east = math.ceil(east / 100.0) * 100.0
        if k == 0 and (drops or crah04):
            nodes = [x for x, y in drops if x != SPINE_X]
            if crah04:
                east = max(east, crah04[0])
                nodes.append(crah04[1])
            xs = sorted(set([SPINE_X, east] + nodes))
            for xa, xb in zip(xs[:-1], xs[1:]):
                S((xa, hy, z), (xb, hy, z))
            for x, y in drops:
                if x != SPINE_X:
                    S((x, hy, z), (x, y, z), "%s Drop to perimeter CRAH" % service)
            if crah04:
                S((crah04[1], hy, z), (crah04[1], crah04[2], z), "%s Drop to CRAH-04" % service)
        else:
            S((SPINE_X, hy, z), (east, hy, z))


# Trunk positions: each trunk lies within REACH of both row centrelines it serves.
ROW_CL = {k: v[0] + RACK_DEPTH / 2.0 for k, v in ROWS.items()}      # A 3000 ... F 16800
REACH = 2300.0                     # design value (gate 2500, 200 mm margin)
T_ELEC = [ROW_CL["A"] + REACH, ENTRY_Y, ROW_CL["F"] - REACH]          # 5300, 9900, 14500
T_CHW = [ROW_CL["B"] - REACH, ENTRY_Y, ROW_CL["F"] - REACH]           # 3700, 9900, 14500
CR_REACH = 2300.0                  # design reach to CRAH centre (gate 2500)
c01 = CRAH_PERIM[0][1] + CRAH_W / 2.0
y01 = CRAH_D / 2.0 + math.sqrt(CR_REACH ** 2 - (SPINE_X - c01) ** 2)
y01 = math.floor(y01 / 10.0) * 10.0
CHW_DROPS = [(SPINE_X, y01)] + [(x + CRAH_W / 2.0, math.floor((CRAH_D / 2.0 + CR_REACH) / 10.0) * 10.0)
                                for _, x, _ in CRAH_PERIM[1:3]]
c04 = CRAH_PERIM[3][1] + CRAH_W / 2.0
dx04 = CR_REACH / math.sqrt(2.0)
x04 = math.ceil((c04 - dx04) / 10.0) * 10.0
y04 = math.floor((CRAH_D / 2.0 + math.sqrt(CR_REACH ** 2 - (c04 - x04) ** 2)) / 10.0) * 10.0

# Telecom cable tray - overhead tier
run_network("TRAY", "IfcCableCarrierSegment", "CABLETRAYSEGMENT", "TRAY", TRAY_ZC, T_ELEC)
# Busway - under-floor upper tier
run_network("BUSWAY", "IfcCableSegment", "BUSBARSEGMENT", "BUS", BUS_ZC, T_ELEC)
# Chilled water - under-floor lower tier, drops to the perimeter CRAHs
run_network("CHW", "IfcPipeSegment", "RIGIDSEGMENT", "CHW", PIPE_ZC, T_CHW,
            drops=CHW_DROPS, crah04=(x04, x04, y04))

# Busway supports (E-101 / A-602: supports at 1500 max, NFPA 70 Art. 368): a 41 mm strut
# channel directly under the busway at every segment end and at <= 1500 centres.
SUP_SPACING = 1500.0
SUP_T = 41.0
nsup = 0
sup_seen = set()
for service, p0, p1, name in [x for x in SEGMENTS if x[0] == "BUSWAY"]:
    ax = 0 if abs(p1[0] - p0[0]) > 1e-6 else 1
    L = abs(p1[ax] - p0[ax])
    nseg = max(1, int(math.ceil(L / SUP_SPACING)))
    for i in range(nseg + 1):
        t = min(p0[ax], p1[ax]) + L * i / nseg
        x, y = (t, p0[1]) if ax == 0 else (p0[0], t)
        key = (round(x), round(y))
        if key in sup_seen:
            continue
        sup_seen.add(key)
        if x <= 0.0:
            continue   # wall line - supported by the wall sleeve
        w, d = (40.0, BUS_W + 60.0) if ax == 0 else (BUS_W + 60.0, 40.0)
        nsup += 1
        zb = BUS_ZC - BUS_H / 2.0 - SUP_T
        sp = place_box("IfcBuildingElementProxy", "BUS-SUP-%03d" % nsup, x - w / 2, y - d / 2, zb, w, d, SUP_T,
                       PredefinedType="USERDEFINED", ObjectType="Busway Support")
        add_pset(sp, "Pset_DCM_Support", {"Service": "BUSWAY", "Spacing_max_mm": SUP_SPACING,
                                           "ActualSpacing_mm": float(L / nseg), "Segment": name,
                                           "TopElevation_mm": float(zb + SUP_T)})

# Spatial containment
f.createIfcRelContainedInSpatialStructure(guid(), owner, None, None, ELEMENTS, storey)

f.write(OUT_PATH)
print("wrote", OUT_PATH, "elements:", len(ELEMENTS), "segments:", len(SEGMENTS))
