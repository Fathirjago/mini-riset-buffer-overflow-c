import csv
import subprocess

binaries = ["v0", "v1", "v2", "v3", "v4", "v5"]
lengths = [5, 9, 10, 11, 12, 15, 20, 30, 60, 120]
repeats = 10

rows = []
for b in binaries:
    print(f"Menguji {b}...")
    for L in lengths:
        payload = ("A" * L) + "\n"
        for i in range(1, repeats + 1):
            try:
                p = subprocess.run(
                    [f"./{b}"],
                    input=payload,
                    text=True,
                    capture_output=True,
                    timeout=5,
                )
                out = p.stdout.strip().replace("\n", " | ")
                err = p.stderr.strip().replace("\n", " | ")
                rc = p.returncode

                if rc == 0 and "Linux" in p.stdout:
                    status = "Aman"
                elif rc == -6 or "stack smashing" in p.stderr or "buffer overflow detected" in p.stderr:
                    status = "Dicegah Proteksi"
                elif rc == -11 or rc < 0:
                    status = "Crash Memori"
                else:
                    status = "Gagal Lainnya"
            except subprocess.TimeoutExpired:
                rc = "TIMEOUT"
                status = "Gagal Lainnya"
                out = ""
                err = "TimeoutExpired (5s)"

            rows.append([b, L, i, rc, status, out, err])

with open("hasil_uji_600.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["biner", "panjang_input", "pengulangan", "exit_code", "status", "stdout", "stderr"])
    writer.writerows(rows)

print(f"Selesai! {len(rows)} baris disimpan ke hasil_uji_600.csv")
