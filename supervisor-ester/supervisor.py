"""Ester – Supervisor do atendimento (programa 8, aprovado pelo Júnior em 02/12/2026).

Entrada: um arquivo JSON com as conversas recentes, montado pela rodada a partir do LetsBot:
  [{"contato": "Nina", "telefone": "5541...", "mensagens": [
      {"de_mim": false, "texto": "...", "data": "2026-12-02 22:25:20"}, ...  (mais recente primeiro ou não – tanto faz)
  ]}, ...]
Datas como o LetsBot devolve: horário do servidor = UTC+3 (= Curitiba + 6 h). Uso:
  python3 supervisor.py conversas.json [--agora "2026-12-02 22:40:00"]
Saída: JSON com os alertas por conversa. A rodada decide o que fazer (ver README).
"""
import json, re, sys
from datetime import datetime, timedelta, timezone

FMT = "%Y-%m-%d %H:%M:%S"
ASSINATURAS = ("*Ester – Atendimento JK:*", "*Carla – Compras JK:*", "*Fernanda – Financeiro JK:*", "*Marina – Marketing JK:*")
PROIBIDAS = ["pessoal responsável", "recebeu seu pedido", "vai entrar em contato", "vão entrar em contato",
             "reforcei seu recado", "vou encaminhar", "encaminhei", "setor responsável", "vão falar com você",
             "equipe responsável", "a equipe vai", "equipe recebeu", "vai verificar"]  # Ester sup. 18/12 (João Henrique)
SEM_RESPOSTA_MIN = 5       # cliente esperando há mais que isso (horário comercial) – Jr 02/12: 20 min é muito
DUPLICADA_MIN = 3          # duas respostas da IA/Ester em menos de 3 min
POR_CIMA_MIN = 60          # IA respondeu até 60 min depois do Júnior/Kamila


def quem(m):
    if not m["de_mim"]:
        return "cliente"
    t = (m.get("texto") or "").strip()
    if t.startswith(ASSINATURAS):
        return "ester"          # IA do LetsBot ou rodadas (assinam igual)
    if t.startswith("Olá, ") and "JK Oficina Automotiva" in t:
        return "modelo"
    return "junior"             # mensagem manual sem assinatura = Júnior/Kamila no celular


def horario_comercial(dt_local):
    if dt_local.weekday() > 4:
        return False
    h = dt_local.hour + dt_local.minute / 60
    return 8 <= h < 12 or 13.5 <= h < 18


def analisar(conv, agora):
    msgs = sorted(conv["mensagens"], key=lambda m: m["data"])
    for m in msgs:
        m["_dt"] = datetime.strptime(m["data"], FMT)
        m["_quem"] = quem(m)
    alertas = []

    # 1) frase de robô
    for m in msgs:
        if m["_quem"] == "ester":
            low = m["texto"].lower()
            achou = [p for p in PROIBIDAS if p in low]
            if achou:
                alertas.append({"tipo": "frase_robo", "quando": m["data"], "frases": achou, "texto": m["texto"][:160]})

    # 2) respostas duplicadas da Ester em sequência
    for a, b in zip(msgs, msgs[1:]):
        if a["_quem"] == b["_quem"] == "ester" and (b["_dt"] - a["_dt"]) <= timedelta(minutes=DUPLICADA_MIN):
            alertas.append({"tipo": "duplicada", "quando": b["data"], "texto": b["texto"][:160]})

    # 3) Ester falando por cima do Júnior/Kamila
    ult_jr = None
    for m in msgs:
        if m["_quem"] == "junior":
            ult_jr = m["_dt"]
        elif m["_quem"] == "ester" and ult_jr and timedelta(0) <= (m["_dt"] - ult_jr) <= timedelta(minutes=POR_CIMA_MIN):
            alertas.append({"tipo": "por_cima_do_junior", "quando": m["data"], "texto": m["texto"][:160]})
    # também: Ester e Júnior no mesmo minuto (Ester antes)
    for a, b in zip(msgs, msgs[1:]):
        if a["_quem"] == "ester" and b["_quem"] == "junior" and (b["_dt"] - a["_dt"]) <= timedelta(minutes=1):
            alertas.append({"tipo": "por_cima_do_junior", "quando": a["data"], "texto": a["texto"][:160]})

    # 4) cliente sem resposta
    if msgs and msgs[-1]["_quem"] == "cliente":
        espera = agora - msgs[-1]["_dt"]
        local = msgs[-1]["_dt"] - timedelta(hours=6)   # LetsBot -> Curitiba
        if espera > timedelta(minutes=SEM_RESPOSTA_MIN) and horario_comercial(local):
            alertas.append({"tipo": "cliente_sem_resposta", "minutos": int(espera.total_seconds() // 60),
                            "ultima": msgs[-1]["texto"][:160]})
    ult = msgs[-1]["_quem"] if msgs else None
    return {"contato": conv.get("contato"), "telefone": conv.get("telefone"),
            "ultima_fala": ult, "alertas": alertas}


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    convs = json.load(open(sys.argv[1], encoding="utf-8"))
    agora = datetime.now(timezone.utc).replace(tzinfo=None) + timedelta(hours=3)   # relógio do LetsBot
    if "--agora" in sys.argv:
        agora = datetime.strptime(sys.argv[sys.argv.index("--agora") + 1], FMT)
    res = [r for r in (analisar(c, agora) for c in convs) if r["alertas"]]
    print(json.dumps({"conversas_com_alerta": len(res), "resultado": res}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
