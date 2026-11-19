# Editing the computer catalogue

- Keep declarations in `working_populate_charge.py`, `working_populate_network.py`, or the corresponding module for a new family. Register each new family in `working_populate.py`.
- Use verbose multiline dictionaries with one named field per line. Give each device its own editable dictionary and append it explicitly to the family’s options list.
- Use `def main(**kwargs)` and the same `**kwargs` style for build routines. Read defaults into named variables at the top of the routine. Copy a settings dictionary before making changes for a particular part or backend.
- Keep the manufacturer slug at `taxonomy_14` and the part-number slug at `taxonomy_15`. Preserve existing part IDs when refining display names or recording manufacturer model numbers.
- Record the exact hardware revision, source URLs, units and measurement assumptions alongside the declaration. Rebuild from populate through OOMP before changing diagrams or exporting models.
