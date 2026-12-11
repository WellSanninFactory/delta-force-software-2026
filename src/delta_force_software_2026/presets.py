"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Extraction Radar': 'Extraction Radar for Delta Force.',
    'Aimbot': 'Delta Force entry called Aimbot.',
    'ESP': 'ESP for Delta Force.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# rvv2-6b40
