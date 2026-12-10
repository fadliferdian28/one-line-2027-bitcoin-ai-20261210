import os

# One honest, checkable forecast for 2027: an AI agent holding and
# spending Bitcoin on its own. Specific enough to prove wrong by the
# end of 2027 (1 BTC, a wallet it controls, no human approving the
# spend), hedged rather than hyped ("likely, not certain").
ENTRY = "By the end of 2027, at least one AI agent will hold more than 1 BTC in a wallet it controls and spend some of it with no human approving the transaction — likely, not certain."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
