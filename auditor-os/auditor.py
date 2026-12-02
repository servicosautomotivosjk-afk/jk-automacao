"""G1 – Auditor de O.S. (aprovado pelo Júnior em 02/12/2026).

Entrada: JSON com as O.S. abertas que a rodada leu no Ultra Car (Chrome do PC):
[{"os": "0000774/00", "placa": "HGX0F50", "cliente": "Vanderson", "patio": "Em execução",
  "situacao": "Autorizado",            # Aberto / Autorizado / Fechado (badge da O.S.)
  "observacoes": "texto de todas as observações",
  "km": "152.098" ou "",             # campo KM atual (Dados gerais)
  "lgpd": "sim" | "nao" | "pendente",
  "itens": [{"descricao": "...", "total": 175.0}, ...],
  "entrada": "02/12/2026"}]
Uso: python3 auditor.py os.json   → lista do que falta em cada O.S. (ordem de gravidade)
"""
import json, re, sys

def faltas(o):
    f = []
    obs = (o.get("observacoes") or "").upper()
    if "TERMOS DO SERVI" not in obs:
        f.append(("🔴", "sem TERMOS DO SERVIÇO na observação"))
    if not re.search(r"MEC[ÂA]NICO\s*[:=]?\s*(JEAN|LAERTES|IGOR|J[ÚU]NIOR)", obs):
        f.append(("🟡", "mecânico não registrado"))
    if not (o.get("km") or "").strip():
        f.append(("🟡", "sem KM de entrada"))
    if (o.get("lgpd") or "").lower() != "sim":
        f.append(("⚪", "LGPD pendente"))
    itens = o.get("itens") or []
    st = (o.get("patio") or "")
    if st in ("Em execução", "Em teste", "Finalizado", "Entregue", "aguardando peças", "Aguardando peças") and not itens:
        f.append(("🔴", f"pátio '{st}' mas O.S. SEM ITENS"))
    zerados = [i["descricao"] for i in itens if not i.get("total")]
    if zerados:
        f.append(("🔴", "item sem valor: " + ", ".join(zerados[:3])))
    if st in ("Em execução", "aguardando peças", "Aguardando peças", "Em teste", "Finalizado") and o.get("situacao") == "Aberto":
        f.append(("🔴", f"pátio '{st}' mas O.S. NÃO AUTORIZADA"))
    if st == "Entregue" and o.get("situacao") != "Fechado":
        f.append(("🔴", "ENTREGUE e ainda não FECHADA (Fernanda)"))
    ordem = {"🔴": 0, "🟡": 1, "⚪": 2}
    return sorted(f, key=lambda x: ordem[x[0]])

def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    lista = json.load(open(sys.argv[1], encoding="utf-8"))
    linhas, total = [], 0
    for o in lista:
        fs = faltas(o)
        if fs:
            total += len(fs)
            linhas.append(f"O.S. {o['os'][3:7]} {o.get('placa','')} ({o.get('patio','')}): " + " · ".join(f"{a} {b}" for a, b in fs))
    print(f"AUDITOR DE O.S. – {len(lista)} O.S. abertas · {total} pendências\n" + ("\n".join(linhas) if linhas else "✅ Tudo em ordem."))

if __name__ == "__main__":
    main()
