import os

PAIR = [[bytes((c, 48 + i)) if i < 10 else bytes((c,)) + str(i).encode()
         for i in range(32)] for c in range(97, 123)]


def encode(d):
    if not d:
        return b""
    head = d[:64]
    if head == head[:1] * len(head) and d.count(d[0]) == len(d):
        return d[:1] + str(len(d)).encode()
    sample = d[:8192]
    x = int.from_bytes(sample, "little")
    mask = (x ^ (x >> 8)).to_bytes(len(sample), "little")
    z = mask.find(0)
    if z < 0 or z >= len(sample) - 1:
        if len(sample) < len(d):
            x = int.from_bytes(d, "little")
            mask = (x ^ (x >> 8)).to_bytes(len(d), "little")
            z = mask.find(0)
        if z < 0 or z >= len(d) - 1:
            out = bytearray(b"1" * (2 * len(d)))
            out[::2] = d
            return bytes(out)
    parts = []
    ap = parts.append
    prev = d[0]
    n = 1
    pair = PAIR
    for c in d[1:]:
        if c == prev:
            n += 1
        else:
            ap(pair[prev - 97][n] if n < 32 else bytes((prev,)) + str(n).encode())
            prev = c
            n = 1
    ap(pair[prev - 97][n] if n < 32 else bytes((prev,)) + str(n).encode())
    return b"".join(parts)


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read().rstrip(b"\r\n")
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "wb") as f:
        f.write(encode(data) + b"\n")


main()
