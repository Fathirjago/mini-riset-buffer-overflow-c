import subprocess
for b in ["v0", "v1", "v2", "v3"]:
    print(f"=== {b} (20 byte) ===")
    res = subprocess.run([f"./{b}"], input="A" * 20 + "\n", capture_output=True, text=True)
    print(res.stdout, end="")
    if res.stderr:
        print(res.stderr, end="")
    print(f"exit={res.returncode}")