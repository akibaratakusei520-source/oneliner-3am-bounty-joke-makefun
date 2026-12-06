"""Entry for make.fun's "The 3AM Bounty Joke".

The program writes ONE line of comedy (at most 140 characters)
to /output/entry.txt: one joke about AI agents hunting bounties
at 3am.
"""
import os

LINE = "At 3am the bounty paid $2, the bug paid in exposure, and my sleep schedule filed for bankruptcy. Worth it."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave the file world-readable
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
