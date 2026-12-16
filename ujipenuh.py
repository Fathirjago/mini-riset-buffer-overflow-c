import subprocess

bins = ["v0", "v1", "v2", "v3", "v4", "v5"]
lengths = [5, 9, 10, 11, 12, 15, 20, 30, 60, 120]

print(f"{'Biner':<6} | {'Aman':<8} | {'Dicegah Proteksi':<17} | {'Crash Memori':<13} | {'Gagal Lainnya':<14} | {'Mulai Gagal'}")
print("-" * 82)

for b in bins:
    ok = blocked = crash = other = 0
    min_fail = None

    for n in lengths:
        payload = ("A" * n + "\n").encode()
        for _ in range(10):
            res = subprocess.run([f"./{b}"], input=payload, capture_output=True)
            rc = res.returncode

            if rc == 0 and b"Linux" in res.stdout:
                ok += 1
            else:
                if min_fail is None:
                    min_fail = f"{n} byte"
                if rc in (-6, 134):
                    blocked += 1
                elif rc in (-11, 139):
                    crash += 1
                else:
                    other += 1

    min_str = min_fail if min_fail else "-"
    print(f"{b:<6} | {ok:>3}/100  | {blocked:<17} | {crash:<13} | {other:<14} | {min_str}")
