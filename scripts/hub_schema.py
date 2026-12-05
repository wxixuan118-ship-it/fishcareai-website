"""Builder for species entries used by the hubdata_*.py files (see disease_hub_data.py for fields)."""


def sp(sci, group, temp, ph, gh, tank, size, social, salt, copper, note, *, sg=None, diseases=None, **extra) -> dict:
    return {"sci": sci, "group": group, "temp": temp, "ph": ph, "gh": gh, "sg": sg, "tank": tank, "size": size,
            "social": social, "salt": salt, "copper": copper, "note": note, "diseases": diseases or [], **extra}
