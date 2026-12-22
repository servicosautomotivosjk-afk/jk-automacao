# G1 – Auditor de O.S. (toda manhã, seg–sáb 7h40, Chrome do PC)

> 🧭 REGRA-MÃE: leia e siga regras/os-centro.md (Júnior 22/12 – a O.S. é o centro de tudo; cada etapa com data/hora real; nada de dinheiro fora da O.S.).


> 🪟 PC: siga também regras/pc-janelas.md (Júnior 21/12) – feche TODAS as abas e a janela que abrir, mesmo se der erro; no começo feche as sobras de rodadas anteriores.
1. Ultra Car (login: siga regras/ultracar-login.md – clicar no campo, escolher o login salvo do Chrome, "Entrar") → Ordens de serviço: listar as O.S. com situação Aberto/Autorizado + as do pátio "Entregue" ainda não fechadas.
2. Para cada uma, ler: Dados gerais (KM atual, situação), Itens (descrição + total), Observações (texto todo), status do pátio e LGPD (popup "Aceite do termo LGPD" aparece = pendente). Sempre clicar "Decidir depois" no popup – nunca marcar Sim/Não pelo cliente.
3. Montar o JSON (formato no topo de auditor.py) e rodar `python3 auditor-os/auditor.py os.json`.
4. (10/12) NÃO mandar mensagem ao Júnior. Gravar 1 bloco no /areas/jk-quadro-dia.md "## AUDITOR hh:mm" (substituir o do dia anterior) com só as pendências 🔴 (máx. 8 linhas). O "Bom-dia do Júnior" das 8h07 junta tudo numa mensagem só.
5. Não corrige nada sozinho: quem corrige é quem abriu/fecha a O.S. (Ester/Fernanda) seguindo o livro de regras.

## 6. 🚗 LISTA DOS MECÂNICOS + BAIXA DOS ENTREGUES (Júnior 22/12 – obrigatório toda manhã)
"Por que não está dando baixa nos veículos que estão sendo entregues? Na relação dos mecânicos está se repetindo veículos que já foram entregues (aí os mecânicos ficam perdidos)."
A lista das 7h47 passa a sair DAQUI (Ultra Car, fonte única) e não mais do /areas/jk-mecanicos.md.
a) SINAIS DE SAÍDA: no LetsBot, search_messages since_minutes 4320 (72 h) por "entreg", "retirou", "buscou", "levou", "pegou o carro", "liberado", "comissão", "paga" – nas conversas dos mecânicos (Jean 554198052965, Laertes 554195808730, Igor 554196680738), do Júnior (554196313539), da Fernanda (554187517298) e dos clientes. Também conta: linha "[Ester] ENTREGUE …" ou O.S. fechada pela Fernanda no quadro, pagamento final recebido, comissão paga ao mecânico.
b) Para cada O.S. com sinal de saída que no UC ainda NÃO está "Entregue": mude AGORA no Ultra Car para Entregue (data/hora real do sinal; sem hora → 18:00 do dia) e escreva no quadro "[Auditor] baixa: O.S. N placa – entregue dd/mm (sinal: quem/o quê)". Sem sinal claro, só dúvida → NÃO dá baixa; vai para a lista com "(confirmar se saiu)".
c) Grave no quadro o bloco "## LISTA DOS MECÂNICOS dd/mm (UC 7h40)" (substitui o do dia anterior), 1 linha por carro, por mecânico, na ordem de urgência: "Jean: O.S. N carro placa (cliente) – o que falta". Entram SÓ O.S. Aberto/Autorizado/Em execução/Agendado para hoje. NUNCA entram: Finalizado, Entregue, Fechado, Cancelado, ou com sinal de saída. Carro sem O.S. que o mecânico citou nas últimas 48 h → "sem O.S. – (confirmar)".
d) Atualize também o /areas/jk-mecanicos.md: tire os carros que saíram (1 linha cada em /areas/jk-historico.md).
(Este passo É uma correção autorizada pelo Júnior – exceção ao item 5.)

## 7. 🔎 FICHA DO VEÍCULO (Júnior 22/12 – chassi pedido várias vezes)
Para cada O.S. aberta/autorizada que você leu: se o contato do cliente no LetsBot ainda não tem nota "FICHA: … CHASSI …", crie (add_note): "FICHA: placa – marca/modelo/versão – ano – motor – câmbio – CHASSI – KM – O.S. N" com os dados do Ultra Car. Assim o chassi fica disponível sem o PC.

## 8. 📧 CONFERÊNCIA DE BOLETOS DO E-MAIL (Júnior 22/12 – "boletos passando batido")
Toda manhã (7h40, com PC): abra o webmail financeiro@ e contato@ (mail.hostinger.com), busque nos últimos 15 dias boleto/fatura/cobrança/vencimento/suspensão/protesto/NF. Para cada um, confira se está no UC Contas a pagar com o mesmo valor e vencimento. Faltando ou diferente → NÃO lance (é da Fernanda): linha no quadro "[Auditor] 🔴 BOLETO FORA DO UC: fornecedor – vence dd/mm – R$ X – e-mail de dd/mm" + cartão prioridade 1 no painel (quem "Fernanda") + 1 linha no relatório ao Júnior "BOLETOS DO E-MAIL: N conferidos · N fora do UC". Conte também as NFs paradas há mais de 1 dia.

## 9. 🪪 O.S. E CADASTRO INCOMPLETOS (Júnior 22/12 – "entregues sem dados da O.S. ou sem cadastro completo")
Toda manhã, para TODAS as O.S. abertas/autorizadas/finalizadas E as entregues dos últimos 30 dias: confira cadastro do cliente (nome completo, CPF/CNPJ, celular, e-mail, CEP+nº), veículo (placa, modelo, ano, motor, chassi, KM entrada) e O.S. (itens com valor, mecânico, KM saída, recebimentos ligados). Antes de marcar "falta", procure o dado (nota FICHA do LetsBot, conversa inteira do cliente, conversas dos mecânicos, painel, quadro) – se ACHAR, GRAVE no UC você mesmo (é cadastro, não valor) e conte como "completado". Só o que não existe em lugar nenhum vira linha no quadro "[Ester] 🪪 FALTA CADASTRO O.S. N – cliente – telefone – falta: …" (a Ester pede ao cliente 1 vez). Valor de item faltando → nunca invente: cartão no painel para o Júnior.
Relatório (bloco AUDITOR): "CADASTRO: N O.S. conferidas · completadas por mim N · faltando N (lista curta)". Meta: 0 entregue com cadastro incompleto.
