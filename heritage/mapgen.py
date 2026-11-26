"""
Turns map data (TopoJSON or GeoJSON) of India's states into one clickable SVG.

Pure Python (no extra packages) so it runs on any computer. It is used by
    python manage.py fetch_heritage_assets
which downloads the boundary data and saves the result as
    templates/includes/india_map_svg.html

How it works (short version):
  1. Read every shape and find which state / UT it belongs to (heritage/india.py).
  2. Project longitude/latitude to screen x/y with the Mercator projection.
  3. Simplify the outlines (Douglas-Peucker) so the file stays small.
  4. Write one <path> per state/UT. With TopoJSON, borders that are shared
     by two districts of the SAME state are hidden, so district data still
     gives clean state outlines.
  5. Add small round markers for tiny UTs (Chandigarh, Delhi, Lakshadweep...)
     so that they are easy to tap on a phone.
"""
import math
from html import escape

from .india import BY_SLUG, slug_for_name

NAME_KEYS = ('st_nm', 'state', 'state_name', 'st_name', 'statename', 'stname',
             'name_1', 'state_ut', 'st_name1', 'name')
ALWAYS_MARKER = {'chandigarh', 'delhi', 'puducherry', 'lakshadweep',
                 'dadra-and-nagar-haveli-and-daman-and-diu', 'goa', 'sikkim', 'tripura'}


# ---------------------------------------------------------------- reading
def state_slug_from_properties(props):
    """Find the state/UT slug in a feature's properties (or None)."""
    props = props or {}
    lowered = {str(k).lower(): v for k, v in props.items()}
    for key in NAME_KEYS:
        value = lowered.get(key)
        if isinstance(value, str) and slug_for_name(value):
            return slug_for_name(value)
    for value in props.values():          # last resort: any text value
        if isinstance(value, str) and slug_for_name(value):
            return slug_for_name(value)
    return None


def _decode_topojson(topo):
    """Return (arcs as lists of (lon, lat), list of (properties, polygons))."""
    transform = topo.get('transform')
    arcs = []
    for arc in topo['arcs']:
        points, x, y = [], 0, 0
        for point in arc:
            if transform:                 # quantised, delta-encoded coordinates
                x += point[0]
                y += point[1]
                sx, sy = transform['scale']
                tx, ty = transform['translate']
                points.append((x * sx + tx, y * sy + ty))
            else:
                points.append((point[0], point[1]))
        arcs.append(points)

    shapes = []

    def walk(geometry):
        gtype = geometry.get('type')
        if gtype == 'GeometryCollection':
            for child in geometry.get('geometries', []):
                walk(child)
        elif gtype == 'Polygon':
            shapes.append((geometry.get('properties', {}), [geometry['arcs']]))
        elif gtype == 'MultiPolygon':
            shapes.append((geometry.get('properties', {}), geometry['arcs']))

    for obj in topo['objects'].values():
        walk(obj)
    return arcs, shapes


def _geojson_to_topology(geo):
    """Turn GeoJSON into the same shape as TopoJSON (each ring = its own arc)."""
    arcs, shapes = [], []
    features = geo['features'] if geo.get('type') == 'FeatureCollection' else [geo]
    for feature in features:
        geometry = feature.get('geometry') or {}
        if geometry.get('type') == 'Polygon':
            polygons = [geometry['coordinates']]
        elif geometry.get('type') == 'MultiPolygon':
            polygons = geometry['coordinates']
        else:
            continue
        refs = []
        for polygon in polygons:
            ring_refs = []
            for ring in polygon:
                arcs.append([(p[0], p[1]) for p in ring])
                ring_refs.append([len(arcs) - 1])
            refs.append(ring_refs)
        shapes.append((feature.get('properties', {}), refs))
    return arcs, shapes


# ---------------------------------------------------------------- geometry
def _mercator(lon, lat):
    lat = max(min(lat, 85.0), -85.0)
    return math.radians(lon), math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))


def _simplify(points, tolerance):
    """Douglas-Peucker line simplification (keeps the first and last point)."""
    if len(points) < 3:
        return list(points)
    keep = [False] * len(points)
    keep[0] = keep[-1] = True
    stack = [(0, len(points) - 1)]
    while stack:
        start, end = stack.pop()
        ax, ay = points[start]
        bx, by = points[end]
        dx, dy = bx - ax, by - ay
        length_sq = dx * dx + dy * dy
        best, best_i = -1.0, None
        for i in range(start + 1, end):
            px, py = points[i]
            if length_sq == 0:
                dist = math.hypot(px - ax, py - ay)
            else:
                t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / length_sq))
                dist = math.hypot(px - (ax + t * dx), py - (ay + t * dy))
            if dist > best:
                best, best_i = dist, i
        if best_i is not None and best > tolerance:
            keep[best_i] = True
            stack.append((start, best_i))
            stack.append((best_i, end))
    return [p for p, k in zip(points, keep) if k]


def _ring_points(ring_refs, arcs):
    points = []
    for ref in ring_refs:
        arc = arcs[ref] if ref >= 0 else list(reversed(arcs[~ref]))
        points.extend(arc if not points else arc[1:])
    return points


def _area_and_centroid(points):
    area = cx = cy = 0.0
    for (x1, y1), (x2, y2) in zip(points, points[1:] + points[:1]):
        cross = x1 * y2 - x2 * y1
        area += cross
        cx += (x1 + x2) * cross
        cy += (y1 + y2) * cross
    area /= 2
    if abs(area) < 1e-9:
        xs, ys = zip(*points)
        return 0.0, (sum(xs) / len(xs), sum(ys) / len(ys))
    return abs(area), (cx / (6 * area), cy / (6 * area))


def _fmt(points, close):
    head = 'M{:.1f},{:.1f}'.format(*points[0])
    body = ''.join('L{:.1f},{:.1f}'.format(x, y) for x, y in points[1:])
    return head + body + ('Z' if close else '')


# ---------------------------------------------------------------- main entry
def build_svg(data, width=800, tolerance=0.6, source_note=''):
    """
    data: parsed JSON (TopoJSON "Topology" or GeoJSON).
    Returns (svg_markup, report) where report = {'found': [...], 'missing': [...], 'unmatched': [...]}.
    """
    if data.get('type') == 'Topology':
        arcs, shapes = _decode_topojson(data)
        shared_borders = True
    else:
        arcs, shapes = _geojson_to_topology(data)
        shared_borders = False
    if not shapes:
        raise ValueError('The map file contains no polygons.')

    # 1. project and fit into the SVG box
    projected = [[_mercator(lon, lat) for lon, lat in arc] for arc in arcs]
    xs = [x for arc in projected for x, _ in arc]
    ys = [y for arc in projected for _, y in arc]
    min_x, max_x, min_y, max_y = min(xs), max(xs), min(ys), max(ys)
    pad = 10
    scale = (width - 2 * pad) / (max_x - min_x)
    height = round((max_y - min_y) * scale + 2 * pad)
    screen = [[((x - min_x) * scale + pad, (max_y - y) * scale + pad) for x, y in arc] for arc in projected]

    # 2. simplify every arc once (shared arcs stay identical -> no gaps)
    simple = [_simplify(arc, tolerance) for arc in screen]

    # 3. group shapes by state and record which states use each arc
    by_slug, unmatched, arc_users = {}, set(), {}
    for props, polygons in shapes:
        slug = state_slug_from_properties(props)
        if slug is None:
            label = next((v for v in (props or {}).values() if isinstance(v, str)), '?')
            unmatched.add(label)
            slug = '_other'
        by_slug.setdefault(slug, []).extend(polygons)
        for polygon in polygons:
            for ring in polygon:
                for ref in ring:
                    index = ref if ref >= 0 else ~ref
                    arc_users.setdefault(index, []).append(slug)

    # 4. state paths + marker positions
    state_paths, markers = [], []
    for slug in sorted(by_slug, key=lambda s: (s == '_other', s)):
        parts, best = [], (0.0, None)
        bbox = [math.inf, math.inf, -math.inf, -math.inf]
        for polygon in by_slug[slug]:
            for ring_index, ring in enumerate(polygon):
                points = _ring_points(ring, simple)
                if len(points) > 1 and points[0] == points[-1]:
                    points = points[:-1]
                if len(set(points)) < 3:
                    continue
                parts.append(_fmt(points, close=True))
                for x, y in points:
                    bbox = [min(bbox[0], x), min(bbox[1], y), max(bbox[2], x), max(bbox[3], y)]
                if ring_index == 0:
                    area, centre = _area_and_centroid(points)
                    if area >= best[0]:
                        best = (area, centre)
        if not parts:
            continue
        d = ''.join(parts)
        if slug == '_other':
            state_paths.append(f'<path class="map-other" d="{d}"/>')
            continue
        _s, name, state_type, code, _a = BY_SLUG[slug]
        kind = 'is-ut' if state_type == 'UT' else 'is-state'
        label = escape(f'{name} ({"Union Territory" if state_type == "UT" else "State"})')
        state_paths.append(
            f'<path id="map-{slug}" class="map-state {kind}" data-slug="{slug}" data-name="{escape(name)}" '
            f'tabindex="0" role="button" aria-label="{label}" d="{d}"><title>{escape(name)}</title></path>'
        )
        bbox_area = (bbox[2] - bbox[0]) * (bbox[3] - bbox[1])
        if (slug in ALWAYS_MARKER or bbox_area < 600) and best[1]:
            cx, cy = best[1]
            markers.append(
                f'<circle class="map-marker {kind}" data-slug="{slug}" data-name="{escape(name)}" '
                f'cx="{cx:.1f}" cy="{cy:.1f}" r="6" tabindex="0" role="button" aria-label="{label}">'
                f'<title>{escape(name)}</title></circle>'
            )

    # 5. border lines: hide borders shared by two parts of the same state
    border_parts = []
    for index, users in arc_users.items():
        if shared_borders and len(users) >= 2 and len(set(users)) == 1:
            continue
        points = simple[index]
        if len(points) >= 2:
            border_parts.append(_fmt(points, close=False))

    found = sorted(s for s in by_slug if s != '_other')
    report = {
        'found': found,
        'missing': sorted(set(BY_SLUG) - set(found)),
        'unmatched': sorted(unmatched),
    }
    comment = escape(source_note).replace('--', '-')
    svg = (
        f'<!-- Generated by heritage/mapgen.py. {comment} -->\n'
        f'<svg class="india-map" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" '
        f'role="group" aria-label="Interactive map of India. Select a state or union territory.">\n'
        f'<g class="map-states">\n' + '\n'.join(state_paths) + '\n</g>\n'
        f'<path class="map-borders" d="{"".join(border_parts)}"/>\n'
        f'<g class="map-markers">\n' + '\n'.join(markers) + '\n</g>\n</svg>\n'
    )
    return svg, report
