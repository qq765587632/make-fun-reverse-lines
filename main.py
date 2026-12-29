import sys

def main():
    with open(sys.argv[1], "rb") as f:
        data = f.read()
    if not data:
        return
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    lines.reverse()
    sys.stdout.buffer.write(b"\n".join(lines) + b"\n")

if __name__ == "__main__":
    main()
