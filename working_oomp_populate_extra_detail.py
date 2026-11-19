"""Optional per-ID annotations applied before generation of the source records."""
from oomp_populate_helper import build_oomp_id


def main(**kwargs):
    extras = kwargs.get("extras", [])
    details_by_id = kwargs.get("details_by_id", {})

    for option in extras:
        details = details_by_id.get(build_oomp_id(option), {})
        option.update(details)
