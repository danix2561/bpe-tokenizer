from bpe import train, encode, decode

with open("sample.txt", encoding="utf-8") as f:
    text = f.read()

merges = train(text, 400)

ids = encode(text, merges)

n_bytes = len(text.encode("utf-8"))
n_tokens = len(ids)

print("Bytes: " + str(n_bytes))
print ("Tokens: " + str(n_tokens))
print(f"Compression ratio: {n_bytes / n_tokens:.2f}")
print(f"Round trip OK: {decode(ids, merges) == text}")