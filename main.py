import csv
import sys
from pathlib import Path

def main():
    input_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])

    out_buf = []

    with open(input_path, newline="") as f, open(output_path, "w", buffering=1 << 15) as o: # 15 is a guess
        f.readline() # skip header
        
        c = 1
        i = 0
        for i, row in enumerate(f, start=1):
            parts = row.strip().split(",", 3)
            fen, san, site, = parts[0], parts[1], parts[2]
            dots = "..." if fen[fen.index(" ") + 1] == "b" else "."
            # print(fen)
            out_buf.append(f'[Event "{i}"]\n[Site "{site}"]\n[Date "????.??.??"]\n[Round "?"]\n[White "?"]\n[Black "?"]\n[Result "*"][SetUp "1"]\n[FEN "{fen}"]\n\n1{dots} {san} *\n\n')
            if len(out_buf) >= 20000:
                o.write("".join(out_buf))
                out_buf.clear()

                if c == 5: # loop every 100k rows
                    print(f" {i} games converted")
                    c = 1
                else:
                    c += 1
        o.write("".join(out_buf))
        print(f"Total of {i} games converted")


if __name__ == "__main__":
    main()
