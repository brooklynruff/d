while True:
    file = input("file: ")
    out = b""
    with open(file, "rb") as f1:
        out += bytes(a ^ 150 for a in f1.read())

    open(file,"wb").write(out)