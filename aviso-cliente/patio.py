"""Aviso automático ao cliente – JK Oficina Automotiva.

Uso (pela rodada do Claude):
  1. Copiar o texto da página do pátio do Ultra Car (/app/parking/list, já com "Carregar mais" até o fim)
     para um arquivo, ex.: /tmp/patio.txt
  2. python3 patio.py /tmp/patio.txt            -> mostra os avisos a enviar (não grava nada)
     python3 patio.py /tmp/patio.txt --gravar   -> mostra os avisos e grava o novo estado
  3. Para cada aviso, a rodada manda a mensagem pelo LetsBot seguindo as regras do README.

Primeira execução (sem estado salvo) só grava a base – não gera aviso para ninguém.
"""
import json, re, sys, os
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
ESTADO = os.path.join(BASE, "..", "estado", "patio.json")

STATUS = ["Em teste", "Não Autorizado", "Errado/Teste/cancelado", "Finalizado sem diagnóstico", "Peça/Serviço terceiro", "Agendado", "Diagnóstico", "Em cotação", "Aprovação", "Aguardando peças",
          "aguardando peças", "Em execução", "Finalizado", "Entregue"]

# Mensagens por status NOVO (sem valores – valor só vai com o ok do Júnior)
MENSAGENS = {
    "Diagnóstico": "*Ester – Atendimento JK:* Olá, {nome}! Seu {carro} (placa {placa}) já está com a nossa equipe técnica em *diagnóstico*. Assim que terminarmos, te mandamos o orçamento detalhado para sua aprovação. Qualquer dúvida, é só chamar por aqui.",
    "Aguardando peças": "*Ester – Atendimento JK:* Olá, {nome}! Atualização do seu {carro} (placa {placa}): o serviço está aprovado e estamos *aguardando a chegada das peças*. Assim que chegarem, nossa equipe já começa e te avisamos.",
    "Em execução": "*Ester – Atendimento JK:* Olá, {nome}! Boa notícia: o serviço do seu {carro} (placa {placa}) já está *em execução* pela nossa equipe. Te avisamos assim que estiver pronto.",
    "Finalizado": "*Ester – Atendimento JK:* Olá, {nome}! Seu {carro} (placa {placa}) está *pronto*! ✅ Pode vir retirar de segunda a sexta, das 8h às 12h e das 13h30 às 18h, na Rua Domingos Fernandes Maia, 204 – Bairro Alto. Qual horário fica melhor para você?",
}
MENSAGENS["Em teste"] = "*Ester – Atendimento JK:* Olá, {nome}! O serviço do seu {carro} (placa {placa}) foi concluído e agora o carro está *em teste* com a nossa equipe, para garantir que ficou tudo certo. Assim que liberarmos, te avisamos para a retirada."
MENSAGENS["aguardando peças"] = MENSAGENS["Aguardando peças"]


def ler_patio(texto: str):
    # Formato compacto (snippet JS do README): "OS | PLACA - CARRO | CLIENTE | STATUS" por linha
    if " | " in texto:
        carros = []
        for l in texto.splitlines():
            p = [x.strip() for x in l.split(" | ")]
            if len(p) != 4 or not re.match(r"\d{7}/\d{2}", p[0]):
                continue
            pm = re.match(r"([A-Z]{3}\d[A-Z0-9]\d{2})\s*-\s*(.+)", p[1])
            placa, carro = (pm.group(1), " ".join(pm.group(2).title().split()[:2])) if pm else ("", p[1])
            carros.append({"os": p[0], "placa": placa, "carro": carro, "cliente": p[2], "status": p[3]})
        return carros
    linhas = [l.strip() for l in texto.splitlines() if l.strip()]
    carros = []
    for i, l in enumerate(linhas):
        m = re.match(r"Ordem de serviço (\d{7}/\d{2})", l)
        if not m:
            continue
        os_num = m.group(1)
        # acima: "PLACA - CARRO" e cliente; abaixo: status
        cliente = linhas[i - 1] if i >= 1 else ""
        placa_carro = linhas[i - 2] if i >= 2 else ""
        pm = re.match(r"([A-Z]{3}\d[A-Z0-9]\d{2})\s*-\s*(.+)", placa_carro)
        placa, carro = (pm.group(1), " ".join(pm.group(2).title().split()[:2])) if pm else ("", placa_carro)
        status = linhas[i + 1] if i + 1 < len(linhas) else ""
        if status not in STATUS:
            continue
        carros.append({"os": os_num, "placa": placa, "carro": carro, "cliente": cliente, "status": status})
    return carros


def primeiro_nome(cliente: str):
    n = re.split(r"[\s–(-]", cliente.strip())[0]
    if not n or n.isupper() and len(n) > 3 and any(p in cliente for p in ("LTDA", "ME", "EIRELI", "S/A")):
        return "tudo bem"
    return n.capitalize()


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    texto = open(sys.argv[1], encoding="utf-8").read()
    atual = ler_patio(texto)
    if not atual:
        print("ERRO: nenhum carro lido – conferir se o texto é da página do pátio."); sys.exit(2)

    antes = {}
    primeira = not os.path.exists(ESTADO)
    if not primeira:
        antes = {c["os"]: c for c in json.load(open(ESTADO, encoding="utf-8"))["carros"]}

    avisos = []
    for c in atual:
        ant = antes.get(c["os"])
        mudou = ant is not None and ant["status"] != c["status"]
        if not primeira and mudou and c["status"] in MENSAGENS:
            avisos.append({**c, "status_anterior": ant["status"],
                           "mensagem": MENSAGENS[c["status"]].format(
                               nome=primeiro_nome(c["cliente"]), carro=c["carro"], placa=c["placa"])})

    print(json.dumps({"primeira_execucao": primeira, "carros_lidos": len(atual), "avisos": avisos},
                     ensure_ascii=False, indent=2))

    if "--gravar" in sys.argv:
        os.makedirs(os.path.dirname(ESTADO), exist_ok=True)
        json.dump({"atualizado": datetime.now().isoformat(timespec="minutes"), "carros": atual},
                  open(ESTADO, "w", encoding="utf-8"), ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
