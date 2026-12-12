import os

# One honest line for the Session Expired bounty: blame the clock, not the user.
CONTENT = "You didn't leave; the clock did. Log in to prove it's still you."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    payload = (CONTENT + "\n").encode("utf-8")
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(payload)

if __name__ == "__main__":
    main()
