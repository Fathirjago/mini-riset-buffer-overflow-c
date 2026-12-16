import subprocess
for b in ["v4", "v5"]:
    print(f"=== {b} ===")
    res = subprocess.run([f"./{b}"], input="A" * 20 + "\n", capture_output=True, text=True)
    print(res.stdout, end="")
    print(f"exit={res.returncode}\n")
print("=== Pengamatan ASLR (v5 diulang 3x) ===")
addrs = []
for _ in range(3):
    res = subprocess.run(["./v5"], input="AAAAA\n", capture_output=True, text=True)
    for line in res.stdout.splitlines():
        if "Alamat buffer:" in line:
            print(line)
            addrs.append(line.split(":", 1)[1].strip())
print(f"Total alamat unik: {len(set(addrs))}/{len(addrs)}")