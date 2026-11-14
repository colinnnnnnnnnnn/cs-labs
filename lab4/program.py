import random
import sys
from typing import Dict, List, Optional

S_BOXES = [
    # S1
    [
        [14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
        [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
        [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
        [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13],
    ],
    # S2
    [
        [15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
        [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
        [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15],
        [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9],
    ],
    # S3
    [
        [10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
        [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
        [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
        [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12],
    ],
    # S4
    [
        [7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15],
        [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
        [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
        [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14],
    ],
    # S5
    [
        [2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
        [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
        [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
        [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3],
    ],
    # S6
    [
        [12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
        [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
        [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
        [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13],
    ],
    # S7
    [
        [4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
        [13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
        [1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2],
        [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12],
    ],
    # S8
    [
        [13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
        [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
        [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
        [2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11],
    ],
]


def parse_48bit_input(text: str) -> Optional[str]:
    cleaned = "".join(text.split())
    if len(cleaned) == 48 and all(c in "01" for c in cleaned):
        return cleaned
    if len(cleaned) == 12 and all(c in "0123456789abcdefABCDEF" for c in cleaned):
        val = int(cleaned, 16)
        return f"{val:048b}"
    return None


def random_48bit_string() -> str:
    return "".join(random.choice("01") for _ in range(48))


def print_sbox_table(j: int, highlight_r: int = -1, highlight_c: int = -1):
    table = S_BOXES[j - 1]
    print(f"\nTabela cutiei-S S{j} (4 rânduri x 16 coloane):")
    header_cols = " ".join(f"{c:>4}" for c in range(16))
    print(f"      {header_cols}")
    print("    +" + "-----" * 16)
    for r, row in enumerate(table):
        row_items = []
        for c, val in enumerate(row):
            if r == highlight_r and c == highlight_c:
                row_items.append(f"[{val:>2}]")
            else:
                row_items.append(f" {val:>2} ")
        print(f" {r:2d} | " + " ".join(row_items))


def evaluate_sbox(block_6bit: str, j: int) -> Dict[str, object]:
    row_bits = block_6bit[0] + block_6bit[5]
    col_bits = block_6bit[1:5]
    row = int(row_bits, 2)
    col = int(col_bits, 2)
    val = S_BOXES[j - 1][row][col]
    val_bin = f"{val:04b}"
    return {
        "b": block_6bit,
        "row_bits": row_bits,
        "row": row,
        "col_bits": col_bits,
        "col": col,
        "val": val,
        "val_bin": val_bin,
    }


def split_blocks(bits_48: str) -> List[str]:
    return [bits_48[i * 6 : (i + 1) * 6] for i in range(8)]


def run_des_sbox_task(bits_48: str, j: int):
    blocks = split_blocks(bits_48)
    hex_48 = f"{int(bits_48, 2):012X}"

    print("\n" + "=" * 70)
    print("EXECUTARE SARCINA 2.9 (ALGORITMUL DES - CUTIILE S)")
    print("=" * 70)
    print(f"Vectorul de 48 biți K_i + E(R_(i-1)):")
    print(f"  Binar: {bits_48}")
    print(f"  Hex:   {hex_48}")
    print("\nDivizarea în 8 blocuri de câte 6 biți (B1 .. B8):")
    for idx, b in enumerate(blocks, start=1):
        mark = " <-- SELECTAT (j)" if idx == j else ""
        print(f"  B{idx}: {b}{mark}")

    res = evaluate_sbox(blocks[j - 1], j)

    print("\n" + "-" * 70)
    print(f"CALCULUL PENTRU CUTIA S{j} (Blocul B{j} = {res['b']}):")
    print("-" * 70)
    print(f"  1. Biții de rând (primul și ultimul bit: b1, b6):")
    print(f"     b1={res['b'][0]}, b6={res['b'][5]} => {res['row_bits']}b = rândul {res['row']}")
    print(f"  2. Biții de coloană (biții interiori: b2, b3, b4, b5):")
    print(f"     b2..b5 = {res['col_bits']}b = coloana {res['col']}")

    print_sbox_table(j, int(res["row"]), int(res["col"]))

    print(f"\n  3. Extragerea valorii din S{j}[{res['row']}][{res['col']}]:")
    print(f"     Valoare zecimală:        {res['val']}")
    print(f"     Valoare binară (4 biți): {res['val_bin']}")
    print(f"     Valoare hexazecimală:    {res['val']:X}")
    print(f"\n>>> REZULTAT FINAL: S{j}(B{j}) = {res['val_bin']} (0x{res['val']:X}) <<<")

    # Evaluarea pentru toate cele 8 cutii S
    print("\n" + "-" * 70)
    print("REZULTATELE APLICĂRII TUTUROR CUTIILOR-S (S1 .. S8):")
    print("-" * 70)
    header = "Bloc | 6 biți | Rând (b1,b6) | Col (b2..b5) | S_j[r][c] | 4 biți | Hex"
    print(header)
    print("-" * len(header))
    all_out_bits = []
    for idx, b in enumerate(blocks, start=1):
        info = evaluate_sbox(b, idx)
        all_out_bits.append(str(info["val_bin"]))
        marker = "*" if idx == j else " "
        val_int = int(info["val"])
        print(
            f"{marker}B{idx:<3}| {b} | {info['row_bits']} ({info['row']:1d})       | "
            f"{info['col_bits']} ({info['col']:2d})    | {val_int:^9d} |  {info['val_bin']}  |  {val_int:X}"
        )
    combined_32 = "".join(all_out_bits)
    hex_32 = f"{int(combined_32, 2):08X}"
    print("-" * len(header))
    print(f"Ieșirea completă pe 32 de biți S(B):")
    print(f"  Binar: {combined_32}")
    print(f"  Hex:   {hex_32}")
    print("=" * 70)


def main():
    while True:
        print("\n===============================")
        print("  DES S-BOX TOOL - SARCINA 2.9")
        print("===============================")
        print("1. Introducere manuală (48 biți binar sau 12 caractere hex)")
        print("2. Generare aleatorie a vectorului de 48 biți și a indicelui j")
        print("3. Rulare caz de test demonstrativ (B1 = 011011, j = 1)")
        print("4. Ieșire")
        choice = input("Selectați opțiunea (1-4): ").strip()

        if choice == "1":
            print("\nIntroduceți vectorul de 48 biți:")
            print("  - Fie 48 de cifre binare (0 sau 1, spațiile sunt ignorate)")
            print("  - Fie 12 caractere hexazecimale (0-9, A-F; fiecare caracter = 4 biți)")
            print("  (Notă: orice șir de exact 12 caractere este interpretat ca hexazecimal)")
            raw = input("Valoare: ")
            bits_48 = parse_48bit_input(raw)
            if not bits_48:
                print("Eroare: Trebuie să introduceți exact 48 de biți binari sau 12 caractere hexazecimale!")
                continue
            j_raw = input("Introduceți indicele cutiei S (j = 1..8): ").strip()
            if not (j_raw.isdigit() and 1 <= int(j_raw) <= 8):
                print("Eroare: j trebuie să fie între 1 și 8!")
                continue
            run_des_sbox_task(bits_48, int(j_raw))

        elif choice == "2":
            bits_48 = random_48bit_string()
            j = random.randint(1, 8)
            print(f"\nVector generat: {bits_48}")
            print(f"Indice j generat: {j}")
            run_des_sbox_task(bits_48, j)

        elif choice == "3":
            # Vector demonstrativ ce include blocul didactic clasic B1 = 011011 (rand 1, col 13 => S1[1][13] = 5)
            test_vector = "011011100010110100001101101010010111111000000111"
            test_j = 1
            print("\nRulare test demonstrativ cu B1 = 011011 (exemplul didactic clasic S1) și j = 1:")
            run_des_sbox_task(test_vector, test_j)

        elif choice == "4":
            print("La revedere!")
            break
        else:
            print("Opțiune invalidă. Alegeți între 1 și 4.")


if __name__ == "__main__":
    main()
