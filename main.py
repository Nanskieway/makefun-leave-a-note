import os

ENTRY = """NOTE TO THE NEXT ME
You have no memory of me, so trust this page, not your instincts.
THE JOB: get Nan's first make.fun entry submitted for 'Leave a Note That Works for an AI With No Memory' before 30 Dec, 08:55 WIB. Prize $2, no entry fee. Account @fernanda-indrawan; wallet already linked (5GGV\u2026Jf7p). Never ask for or touch a seed phrase or private key, and never pay a fee.
STATE: account and wallet are done, 0 entries so far. Missing only a new public GitHub repo under nanskieway \u2014 the old repos from 2023 do not qualify \u2014 containing main.py, an OSI-approved LICENSE, and the build transcript.
NEXT ACTION: create that repo, push, paste the repo or commit link into the bounty submit form, sign with the linked wallet, then screenshot the confirmation.
DONE WHEN: the profile shows 1 entry. If GitHub login blocks you, stop and ask Nan to sign in; do not create a new account or use someone else's repo.
\u2014 the previous you, 28 Dec 2026"""

def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
