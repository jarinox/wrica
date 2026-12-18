import sys
from dataclasses import dataclass
from pathlib import Path

import yaml


@dataclass()
class Config:
    iverilog_executable: str = "iverilog"
    iverilog_verilog_standard: str = "2012"

    vvp_executable: str = "vvp"
    vvp_verbose: bool = False

    include_paths = [str(p) for p in Path(".").rglob("*.sv")]
    include_paths += [str(p) for p in Path(".").rglob("*.svh")]
    include_paths += [str(p) for p in Path(".").rglob("*.v")]
    include_paths += [str(p) for p in Path(".").rglob("*.vh")]

    top_module: str|None = None

    @classmethod
    def from_yaml(cls, path: str):
        with open(path, "r", encoding="utf-8") as file:
            config = yaml.safe_load(file) or {}

        c = cls()
        if "iverilog" in config:
            if "path" in config["iverilog"]:
                c.iverilog_executable = config["iverilog"]["path"]
            if "verilog_standard" in config["iverilog"]:
                if str(config["iverilog"]["verilog_standard"]) in ["1995", "2001", "2005", "2009", "2012", "2017", "2023"]:
                    c.iverilog_verilog_standard = str(config["iverilog"]["verilog_standard"])
                else:
                    print(f"Invalid Verilog Standard: {config["iverilog"]["verilog_standard"]}")
                    sys.exit(1)

        if "include" in config:
            c.include_paths.clear()
            for includePath in config["include"]:
                if not isinstance(config["include"], list):
                    print("The include property must be a list")
                    sys.exit(1)

                if includePath.endswith((".sv", ".v", ".svh", ".vh")):
                    if "**" in includePath:
                        c.include_paths += [str(p) for p in Path(".").rglob(includePath.replace("**", "*"))]
                    else:
                        c.include_paths += [str(p) for p in Path(".").glob(includePath)]
                else:
                    print("Only Verilog (.v, .vh) and SystemVerilog (.sv, .svh) files can be included")
                    sys.exit(1)

        if "top_module" in config:
            c.top_module = config["top_module"]

        if "vvp" in config:
            if "path" in config["vvp"]:
                c.vvp_executable = config["vvp"]["path"]

            if "verbose" in config["vvp"]:
                c.vvp_verbose = config["vvp"]["verbose"]

        return c

    def to_yaml(self):
        json = {
            "iverilog": {
                "verilog_standard": self.iverilog_verilog_standard,
                "path": self.iverilog_executable
            },
            "vvp": {
                "path": self.vvp_executable,
                "verbose": self.vvp_verbose
            },
            "include": self.include_paths,
            "top_module": self.top_module,
        }

        return yaml.safe_dump(json)
