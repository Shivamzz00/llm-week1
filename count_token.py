import tiktoken
enc = tiktoken.get_encoding("cl100k_base")
for s in ["unbelievability", "Supercalifragilisticexpialidocious", "customer_lifetime_value_v2_final", "Zxqvbnm"]:
    ids = enc.encode(s)
    print(s, "->", len(ids), "tokens:", [enc.decode([i]) for i in ids])