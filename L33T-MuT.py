#!/usr/bin/env python3
#Custom L33T wordlist generator (leet mutation tool) V 1.0 
#Created by 5Hx2L8




import itertools

# ==== 1) MANUAL TABLE: EDIT THIS PART ====
# For each letter, define a list of allowed replacements.
# You can use upper or lower in the key; we convert input to upper for lookup.
# Include the original letter too if you want it as an option.

LETTER_MAP = {
    "A": ["a", "A", "4", "@"],
    "B": ["b", "B", "8", "I3", "13"],
    "C": ["c", "C", "(", "[", "<"],
    "D": ["D", "d", ")", "|)"],
    "E": ["e", "3", "E"],
    "F": ["F", "f"],
    "G": ["G", "g", "6", "&", "9"],
    "H": ["H", "h", r"#", r"|-|", r"1-1"],
    "I": ["i", "1", "!", "I", "|"],
    "J": ["J", "j", "_|", "]"],
    "K": ["K", "k", "|<", "|c", "1<"],
    "L": ["L", "l", "1", "|", "|_"],
    "M": ["M", "m", r"111", r"|\/|", r"[\/]"],
    "N": ["N", "n", r"/\/"],
    "O": ["o", "0", "O"],
    "P": ["P", "p", "|*", r"9"],
    "Q": ["Q", "q", "2", "9"],
    "R": ["R", "12", "r", "I2", "|2"],   
    "S": ["s", "5", "$", "S"],
    "T": ["T", "t", "7"],
    "U": ["U", "u", "(_)"],   
    "V": ["V", "v", r"\/"],
    "W": [r"W", r"w", r"\/\/", r"vv", r"|/\|"],
    "X": ["X", "x", "><", "×"],
    "Y": ["y", "Y", "`/"],
    "Z": ["Z", "z", "2", "7_"],
     
    
}

# If a character is NOT in LETTER_MAP, we leave it as-is.
# =========================================

def build_options(word: str):
    """Build a list of options for each character in the word."""
    all_options = []
    for ch in word:
        key = ch.upper()
        if key in LETTER_MAP:
            all_options.append(LETTER_MAP[key])
        else:
            all_options.append([ch])  # only the original character
    return all_options



def main():
    word = input("Enter a word: ").strip().upper()
    if not word:
        print("No input provided.")
        return

    # Build per-character options
    all_options = build_options(word)

    # Estimate total combinations
    total = 1
    for opts in all_options:
        total *= len(opts)

    # Safety limit to avoid killing your machine
    MAX_COMBOS = 1_000_000
    if total > MAX_COMBOS:
        print(f"[!] Too many combinations: {total} (limit is {MAX_COMBOS}).")
        print("[!] Reduce word length or number of alternatives per letter.")
        return

    filename = f"{word}.txt"
    count = 0

    with open(filename, "w", encoding="utf-8") as f:
        for combo in itertools.product(*all_options):
            variant = "".join(combo)
            f.write(variant + "\n")
            count += 1

    print(f"[+] Saved {count} variants to {filename}")

        
        



if __name__ == "__main__":
    main()
