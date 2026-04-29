with open("file.txt", "r") as f:
    content = f.read()
    print(content)

    # No need to write f.close() because file is already closed by
    # default when using with syntax