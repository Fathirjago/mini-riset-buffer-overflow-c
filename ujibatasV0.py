import subprocess

for n in [9, 10, 11, 12]:
    print(f"=== v0 ({n} byte) ===")
    res = subprocess.run(["./v0"], input="A" * n + "\n", capture_output=True, text=True)
    print(res.stdout, end="")
    if res.stderr:
        print(res.stderr, end="")
    print(f"exit={res.returncode}")