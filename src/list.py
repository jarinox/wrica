import re
from pathlib import Path


def find_modules(paths: list[str], only_tb: bool = False, only_non_instantiated: bool = False) -> set[str]:
    module_pattern = re.compile(
        r"(?<!\w)module\s+(?:automatic\s+|static\s+)?([A-Za-z_][A-Za-z0-9_$]*)"
    )

    instantiated_module_pattern = re.compile(
        r"^\s*(?P<module>[A-Za-z_][A-Za-z0-9_$]*)\s*(?:#\s*\([^;]*?\)\s*)?[A-Za-z_][A-Za-z0-9_$]*\s*(?:\([^;]*?\))?\s*;",
        re.MULTILINE | re.DOTALL,
    )

    modules: set[str] = set()
    instantiated: set[str] = set()

    for raw_path in paths:
        file_path = Path(raw_path)
        content = file_path.read_text(encoding="utf-8", errors="replace")

        for match in module_pattern.finditer(content):
            module_name = match.group(1)

            if module_name in modules:
                continue

            if only_tb and not(module_name.startswith("tb_") or module_name.endswith("_tb")):
                continue

            modules.add(module_name)

        if only_non_instantiated:
            for match in instantiated_module_pattern.finditer(content):
                module_name = match.group(1)

                if module_name in instantiated:
                    continue

                instantiated.add(module_name)

    if only_non_instantiated:
        return modules.difference(instantiated)

    return modules
