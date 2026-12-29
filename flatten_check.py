import gzip, os, sys
color = not bool(os.environ.get("NO_COLOR"))
errs = 0
with gzip.open(sys.argv[1], "rt", encoding="utf-8") as fh:
    for idx, line in enumerate(fh, 1):
        if "&" in line and "*" in line:
            errs += 1
            msg = f"line {idx}: nested anchor\n"
            sys.stderr.write(f"\033[31m{msg}\033[0m" if color else msg)
sys.exit(1 if errs else 0)