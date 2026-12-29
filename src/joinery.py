"""Section profiles for turned hardware and two-piece cases, in part coordinates."""
from math import cos, sin, tau


def profile(part, name, loops, materials):
    # Each band joins corresponding samples around two cross-sections.
    import bpy
    count = len(loops[0])
    faces = []
    for band in range(len(materials)):
        for i in range(count):
            a = band * count + i
            b = band * count + (i + 1) % count
            faces.append((a, b, b + count, a + count))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([point for loop in loops for point in loop], [], faces)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    obj.parent = part
    for index, material in enumerate(materials):
        mesh.materials.append(material)
        for i in range(count):
            mesh.polygons[index * count + i].material_index = index


def case_joint(part, width, height, depth, bevel, gasket):
    """A shallow parting line behind the face with a folded return on each half."""
    finish = part.data.materials[0]
    if min(width, height) < 1.1 or depth < .32 or bevel == 0:
        return
    if finish.get('finish') in ('glass', 'paper', 'linen', 'oak'):
        return
    half = min(.037, (depth / 2 - bevel) * .26)
    if half < .014:
        return
    loops = []
    for offset, step in [(-1, -.006), (-.47, .014), (.47, .014), (1, -.006)]:
        x, y = width / 2 + step, height / 2 + step
        c = bevel + step * .58
        z = depth * .18 + half * offset
        loops.append([(u, v, z) for u, v in (
            (x-c, y), (-x+c, y), (-x, y-c), (-x, -y+c),
            (-x+c, -y), (x-c, -y), (x, -y+c), (x, y-c))])
    profile(part, 'Case joint', loops, [finish, gasket, finish])


def turned_lip(part, radius, depth, bevel, samples, groove):
    """Cut a stepped annular land just inside the chamfer of a metal part."""
    finish = part.data.materials[0]
    if radius < .29 or depth < .094 or not bevel:
        return
    if finish.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value < .42:
        return
    width = min(.032, radius * .043)
    circle = [(cos(tau*i/samples), sin(tau*i/samples)) for i in range(samples)]
    loops = []
    for offset, rise in [(0, -.003), (1, .016), (1.65, .016), (2.55, -.003)]:
        r = radius - bevel - offset * width
        loops.append([(r*x, r*y, depth/2 + rise) for x, y in circle])
    profile(part, 'Turned lip', loops, [finish, groove, finish])
