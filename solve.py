import sys
from Crypto.PublicKey import RSA
import cypari2

pari = cypari2.Pari()
pari.allocatemem(2**30)  # varsayılan stack MPQS için yetmiyor

pem = sys.stdin.read() if len(sys.argv) < 2 else open(sys.argv[1]).read()
n = RSA.importKey(pem).n
print(f"n = {n}")

f = pari.factor(n)          # 2 satır: [asallar], [üsler]
p, q = int(f[0][0]), int(f[0][1])
assert p * q == n
print(f"p = {p}\nq = {q}")