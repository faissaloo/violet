"""Rest poses in degrees. The studio looks along -Z. Y is the physical vertical."""
from math import radians

# Elevation above the shelf, yaw around the upright, lower padding at 76 px.
poses = {
    'dolphin': (11, -15, 10.5), 'konsole': (10, -14, 5),
    'spectacle': (9, -16, 10), 'sound': (10, -16, 9),
    'ghostty': (7, -12, 6), 'thunderbird': (7, -12, 10),
    'trash': (14, -10, 6), 'trashfull': (14, -10, 6),
}

def group(names, elevation, yaw=-14, margin=6):
    for name in names.split():
        if name in poses:
            raise ValueError(name)
        poses[name] = (elevation, yaw, margin)

group('waydroid virtual java-editor java-select java-emu java-remove java-update', 6, -16)
group('igdm transmission-qt software update sparrowwallet-Sparrow discover store vim help', 10, -15)
group('audacity discord_discord gsconnect', 7, -10)

group('base startcenter nautilus', 16, -17)
group('calc draw impress math writer tex info kate textedit kwrite pdf logs clipboard', 7, -12)
group('monitor gnome-monitor htop terminal xterm uxterm phoenix praat kdenlive screen python', 9, -14)
# Built-in pins have individual foot offsets in violet/src/pins.rs.
group('kmail', 7, -12, 11.7)
group('kmix', 12, -15, 8.9)
group('kclock', 9, -14, 15.2)
group('kcalc', 7, -10, 3.2)
group('printer network disk wallet mpv vlc', 12, -15)
group('folder dock menu', 8, -13)

# Freestanding equipment. Leave the designed diagonals of handheld tools,
# paper planes, compasses and similar silhouettes alone.
group('heatpipes nightconsole spoolconsole dualshell tileconsole shadeconsole dosstation', 9, -14)
group('conferenceeye fieldradio greenplayer berryamp radiotuner multitrack stepbank', 10, -13)
group('gradingdesk rawback streamturret darklamp archivepress', 12, -15)
group('hifi dac broadcast audioassist', 11, -16)
group('officetray shelfbooks keycabinet piecebank cargoqueue rewindunit packetlens', 12, -15)
group('arcadestick champions portableflask gamepocket', 12, -15)
group('mobilelab ffmonitor slicebench violetcontrols swfprojector', 12, -15)
group('volumeup notificationssetup voicecheck', 10, -14)

def position(name, root, scene, context):
    if name not in poses:
        return
    import numpy as np

    elevation, yaw, margin = poses[name]
    # Turn on the shelf before applying the camera elevation. This keeps
    # verticals parallel even on a deep cabinet seen from the side.
    root.rotation_mode = 'YXZ'
    root.rotation_euler = (radians(elevation), radians(yaw), 0)
    root.scale = (1, 1, 1)
    root.location = (0, 0, 0)
    context.view_layer.update()
    deps = context.evaluated_depsgraph_get()
    low, high = np.full(2, np.inf), np.full(2, -np.inf)
    for obj in root.children_recursive:
        if obj.hide_render or obj.type not in ('MESH', 'CURVE', 'SURFACE', 'FONT'):
            continue
        evaluated = obj.evaluated_get(deps)
        mesh = evaluated.to_mesh()
        try:
            if not mesh.vertices:
                continue
            points = np.empty((len(mesh.vertices), 3), dtype=np.float32)
            mesh.vertices.foreach_get('co', points.ravel())
            mat = np.asarray(evaluated.matrix_world)
            xy = points @ mat[:2, :3].T + mat[:2, 3]
            low = np.minimum(low, xy.min(axis=0))
            high = np.maximum(high, xy.max(axis=0))
        finally:
            evaluated.to_mesh_clear()

    width, height = high - low
    if not (width > 0 and height > 0):
        raise ValueError(f'No projected area for {name}')
    side = scene.camera.data.ortho_scale
    foot = margin / 76
    scale = side * min(.89 / width, (1 - foot - .055) / height, .89 / height)
    root.scale = (scale,) * 3
    root.location = (-scale * (low[0] + high[0]) * .5, side * (foot - .5) - low[1] * scale, 0)
    context.view_layer.update()
