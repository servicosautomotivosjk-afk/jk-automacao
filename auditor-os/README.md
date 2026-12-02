# G1 – Auditor de O.S. (toda manhã, seg–sáb 7h40, Chrome do PC)
1. Ultra Car → Ordens de serviço: listar as O.S. com situação Aberto/Autorizado + as do pátio "Entregue" ainda não fechadas.
2. Para cada uma, ler: Dados gerais (KM atual, situação), Itens (descrição + total), Observações (texto todo), status do pátio e LGPD (popup "Aceite do termo LGPD" aparece = pendente). Sempre clicar "Decidir depois" no popup – nunca marcar Sim/Não pelo cliente.
3. Montar o JSON (formato no topo de auditor.py) e rodar `python3 auditor-os/auditor.py os.json`.
4. Mandar o resultado ao Júnior (554196313539) em texto (fora de 24 h → modelo nt_jk_contato_orcamento só avisando que o auditor está no quadro) e gravar 1 bloco no /areas/jk-quadro-dia.md "## AUDITOR hh:mm" (substituir o do dia anterior).
5. Não corrige nada sozinho: quem corrige é quem abriu/fecha a O.S. (Ester/Fernanda) seguindo o livro de regras.
