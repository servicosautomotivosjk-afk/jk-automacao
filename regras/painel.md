# PAINEL DO JÚNIOR – onde a equipe pede decisões (Júnior 14/12/2026)

> Vale para Carla, Fernanda, Ester, Marina e o Claude. O livro /areas/jk-regras.md vale sobre tudo.

Link: https://claude.ai/artifact/EEsvUW64R4HCygbi2EdjTa
Ferramenta: ArtifactData (carregue com ToolSearch "select:ArtifactData"), url acima, collection "pedidos".
Se a ferramenta não existir nesta rodada → use o WhatsApp como antes e escreva no quadro "[Nome] ⚠ sem acesso ao painel".

## 1) PEDIR uma decisão (em vez de "Fecho qual? Responda 1 ou não" no WhatsApp)
ArtifactData action "set", doc_id = "<quem>-<assunto>-<AAAAMMDD-hhmm>" (só letras, números e hífen), data:
{ "quem": "Carla"|"Fernanda"|"Ester"|"Marina"|"Claude",
  "tipo": "orcamento"|"compra"|"conta"|"duvida"|"arte"|"agenda",
  "prioridade": 1 (hoje, cliente/dinheiro parado) | 2 (hoje) | 3 (pode esperar),
  "status": "pendente",
  "titulo": "curto, com carro/O.S./cliente – ex.: Jetta 786 (Mauricio) – peças da suspensão",
  "valor": número em reais quando houver (ex.: 2271.62) – exatamente do documento/cotação,
  "detalhe": "2–4 linhas: o que já foi feito e o que destrava com a resposta",
  "opcoes": ["1) …", "2) …"]  (só quando há escolha; sem opções aparece o botão OK),
  "criado_em": data/hora ISO com -03:00 }
- UMA pergunta por cartão. Nunca repita um pedido que já está pendente (procure antes com action "query" where status == "pendente" e o mesmo assunto) – se mudou algo, use "update" no MESMO doc.
- Prioridade 1 → mande TAMBÉM 1 linha no WhatsApp do Júnior: "📋 Painel: <titulo> – precisa de você hoje". Prioridade 2/3 → só o painel (o bom-dia das 8h07 conta quantos estão esperando).

## 2) LER as respostas (início de TODA rodada, antes da rotina)
ArtifactData action "query", where status == "respondido" e quem == <você>, e que ainda não tenham "executado_em".
Campos da resposta: "resposta" = "ok" | "nao" | "resolvido" | "opcao_1"/"opcao_2"… | "texto"; "resposta_texto" = o que o Júnior escolheu/escreveu; "respondido_em".
- Execute o que ele decidiu NESTA rodada (comprar a opção escolhida, mandar o orçamento ao cliente, lançar, publicar…), respeitando o resto das regras (compra: carro NA oficina + cliente aprovou + este OK do Júnior).
- Depois: action "update" no doc com { "executado_em": ISO, "executado": "1 linha do que foi feito" } (passe o if_version que você leu).
- Resposta "nao" → não faça; "resolvido" → só marque executado. Resposta escrita que você não entendeu → NÃO adivinhe: crie um NOVO cartão curto perguntando.
- Toda resposta sobre financeiro também vai para /areas/jk-respostas-junior.md (Fernanda).

## 3) Bom-dia 8h07 (Claude)
Primeira linha do bom-dia: "📋 Painel: N decisões esperando você (M urgentes) – https://claude.ai/artifact/EEsvUW64R4HCygbi2EdjTa". Os itens 🔴 que já estão no painel NÃO se repetem por extenso na mensagem.
