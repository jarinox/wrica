import os
import shutil
import subprocess
import sys

from src.config import Config


def compile(module, config: Config):
    topModule = config.top_module
    if(module):
        topModule = module

    if not(topModule):
        print("No top module provided")
        sys.exit(1)

    if shutil.which(config.iverilog_executable) is None:
        print(f"FATAL: iverilog ({config.iverilog_executable}) is not installed")
        sys.exit(1)

    command = [config.iverilog_executable, f"-g{config.iverilog_verilog_standard}", "-s", topModule, "-o", ".wrica/sim"]
    command += config.include_paths

    result = subprocess.run(command, check=False)
    return result.returncode == 0

def run(config: Config):
    if shutil.which(config.vvp_executable) is None:
        print(f"FATAL: vvp ({config.vvp_executable}) is not installed")
        sys.exit(1)

    if not os.path.exists(".wrica/sim"):
        print("FATAL: vvp simulation file not found")
        sys.exit(1)

    cmd = [config.vvp_executable]

    if config.vvp_verbose:
        cmd.append("-v")

    cmd.append(".wrica/sim")

    result = subprocess.run(cmd, check=False)
    return result.returncode == 0
