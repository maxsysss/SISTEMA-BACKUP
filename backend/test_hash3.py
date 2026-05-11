import bcrypt

# Este é o NOVO hash gerado para "tec123" (você vai substituir)
hash_armazenado = bcrypt.hashpw("tec123".encode('utf-8'), bcrypt.gensalt())
senha_teste = "tec123"

print(f"Hash armazenado (novo): {hash_armazenado.decode('utf-8')}")
print(f"Senha: {senha_teste}")

# Verificar se funciona
resultado = bcrypt.checkpw(senha_teste.encode('utf-8'), hash_armazenado)
print(f"Verificação: {resultado}")