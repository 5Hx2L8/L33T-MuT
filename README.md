# L33T-MuT
Custom L33T Style wordlist generator (leet mutation tool).


# Mutator
A simple wordlist mutation tool that generates leetspeak variations of an input word.

## Description

A base word is entered into the tool, and a mapping table is defined for the character substitution. This application helps against password attacks, CTF and OSCP style wordlist expansion.


## Usage
Run the script:
python3 Fl33T-MuT.py

Enter a word when prompted.  
The tool will generate all combinations and save them into:

<WORD>.txt

## Limit
To avoid memory issues, the tool has a maximum combination limit defined inside the script (`MAX_COMBOS`).

python3 Fl33T-MuT.py
Enter a word: xyz
[+] Saved 432 variants to xyz.txt


## Notes
- Modify the `LETTER_MAP` dictionary in the script to customize character substitutions.
- This tool generates strong wordlist variants but should be used responsibly.
