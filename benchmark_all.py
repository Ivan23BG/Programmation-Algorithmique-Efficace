import subprocess
import re
import glob
import os
import sys
from datetime import datetime

# ======================
# CONFIGURATION
# ======================

# Build directory (adjust if you use Release or a custom folder)
BUILD_DIR = "cmake-build-debug"

# Optimization levels / executables to test
OPT_LEVELS = ["O0", "O1", "O2", "O3"]

# ======================
# HELPER FUNCTIONS
# ======================

def build_targets():
    print("Building all targets...")
    try:
        subprocess.run(["cmake", "--build", BUILD_DIR, "--parallel"], check=True)
    except subprocess.CalledProcessError:
        print("Build failed.")
        sys.exit(1)
    print("Build complete.\n")

def run_targets():
    print("Running executables...")
    for opt in OPT_LEVELS:
        exe_path = os.path.join(BUILD_DIR, opt)
        if os.name == "nt":
            exe_path += ".exe"
        if not os.path.exists(exe_path):
            print(f"Skipping {opt} (executable not found).")
            continue

        output_file = f"results_{opt}.txt"
        print(f"  Running {opt} ...")
        try:
            result = subprocess.run([exe_path], capture_output=True, text=True, check=True)
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(result.stdout.strip())
            print(f"    Saved output to {output_file}")
        except subprocess.CalledProcessError:
            print(f"{opt} failed to run.")
    print("All runs complete.\n")

def parse_metrics(file_path):
    metrics = {}
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            if ":" not in line:
                continue
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip().replace("\t", "").replace(",", ".")
            try:
                metrics[key] = float(val)
            except ValueError:
                pass
    return metrics

def pct_diff(old, new):
    return ((new - old) / old * 100) if old != 0 else float('inf')

def analyze_results(output_filename):
    files = sorted(glob.glob("results_O*.txt"))

    if not files:
        print("No results_Ox.txt files found. Did you run the executables?")
        return

    # Sort in optimization order
    def level_key(f):
        match = re.search(r"O(\d+|fast)", f)
        if not match:
            return 99
        val = match.group(1)
        return int(val) if val.isdigit() else 10  # Ofast after O3

    files.sort(key=level_key)

    data = {f: parse_metrics(f) for f in files}
    output_lines = [f"=== Performance Comparison ({datetime.now().strftime('%Y-%m-%d %H:%M:%S')}) ===\n"]

    keys = [
        "Cycles",
        "Secondes",
        "Cycles par Instruction",
        "Instructions par Cycle"
    ]

    for i in range(len(files) - 1):
        f1, f2 = files[i], files[i + 1]
        lvl1 = f1.split("_")[-1].replace(".txt", "")
        lvl2 = f2.split("_")[-1].replace(".txt", "")
        output_lines.append(f"\n{lvl1} → {lvl2}")

        d1, d2 = data[f1], data[f2]
        for k in keys:
            if k not in d1 or k not in d2:
                continue
            old, new = d1[k], d2[k]
            diff = pct_diff(old, new)
            sign = "+" if diff > 0 else ""
            output_lines.append(f"  {k}: {old} → {new}  ({sign}{diff:.2f}%)")

    with open(output_filename, "w", encoding="utf-8") as f:
        f.write("\n".join(output_lines))

    print(f"Analysis written to {output_filename}\n")

# ======================
# MAIN EXECUTION
# ======================

def main():
    output_filename = sys.argv[1] if len(sys.argv) > 1 else "analysis_results.txt"

    build_targets()
    run_targets()
    analyze_results(output_filename)

    print("Benchmark complete!")

if __name__ == "__main__":
    main()
