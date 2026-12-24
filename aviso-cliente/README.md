# Aviso automático ao cliente (programa 1)

> ⚡ ORDENS DO JÚNIOR: siga regras/ordens-junior.md (24/12) – espera de 5 MIN depois da mensagem dele e depois EXECUTA (O.S., fornecedor, cliente). Onde abaixo estiver "30 min" para o Júnior/Kamila, vale 5 MIN.

> 🧭 REGRA-MÃE: leia e siga regras/os-centro.md (Júnior 22/12 – a O.S. é o centro de tudo; cada etapa com data/hora real; nada de dinheiro fora da O.S.).


> 🪟 PC: siga também regras/pc-janelas.md (Júnior 21/12) – feche TODAS as abas e a janela que abrir, mesmo se der erro; no começo feche as sobras de rodadas anteriores.

Quando o status de um carro muda no **pátio do Ultra Car**, o cliente recebe uma mensagem da Ester pelo LetsBot.

## 🛑 STATUS DO CARRO AO CLIENTE = SÓ O QUE É VERDADE (Júnior 22/12: "certifique que não aconteça mais de forma alguma")
(Regra preventiva 22/12. Obs.: no caso Mauro/Gol 813 o aviso "finalizando" foi ORDEM do Júnior – correto.)
1. Mensagem de andamento ao cliente ("finalizando", "quase pronto", "pronto", "em teste", "liberado", "pode buscar", prazo/horário de entrega) SÓ se houver confirmação HOJE do mecânico do carro ("pronto"/foto do KM) OU ORDEM DO JÚNIOR (por qualquer canal: WhatsApp, áudio, painel, chat do Claude, pedido no fim do prompt). ★ ORDEM DO JÚNIOR VALE ACIMA DOS ITENS 2–4: ele mandou avisar → avise do jeito que ele mandou, mesmo na conversa dele e mesmo com o carro aguardando peça (caso Mauro 22/12: foi o Júnior que mandou avisar "finalizando" – estava CERTO). Sem mecânico e sem ordem do Júnior → NÃO ENVIE nada de andamento.
2. Status do pátio do UC sozinho NÃO basta. Antes de enviar, confira o mecânico (conversa dele de hoje) e o quadro: se aparecer "aguarda peça", "aguardando", "sem retorno", "não confirmou" → proibido falar em finalizar/pronto.
3. Palavras PROIBIDAS sem confirmação do item 1: "boa notícia", "já estamos finalizando", "quase pronto", "fica pronto hoje", "pode vir buscar".
4. Conversa do JÚNIOR (ele escreveu ou mandou áudio ao cliente HOJE, ou ele está na lista "Júnior direto"): a Ester NÃO manda andamento/status nenhum – só avisa o Júnior no WhatsApp dele. Vale para Ester, Aviso automático e rodada dos mecânicos.
5. Se mesmo assim sair um status errado: avise o Júnior NA HORA (1 linha: cliente, o que foi dito, situação real) e escreva no quadro "[Ester] 🔴 STATUS ERRADO: …". Não mande correção ao cliente sem o ok do Júnior.

## Status que geram aviso
| Novo status | Mensagem |
|---|---|
| Diagnóstico | carro com a equipe técnica, orçamento vem em seguida |
| Aguardando peças | aprovado, esperando peças |
| Em execução | serviço em andamento |
| Em teste | serviço concluído, carro em teste (sem prazo/valor) |
| Finalizado | pronto para retirada (horário + endereço, **sem valor**) |

Agendado, Em cotação, Aprovação, Entregue e Não autorizado **não** geram aviso (já são tratados pela Ester/Júnior).

## Como a rodada roda (a cada 1 h, seg–sex 8h–18h, Chrome do PC da oficina)
1. Abrir `https://sistema3.ultracar.com.br/app/parking/list` (login salvo → siga regras/ultracar-login.md: clicar no campo, escolher o login salvo do Chrome, "Entrar").
2. No console da página (javascript_tool), rodar:
   ```js
   for(let k=0;k<12;k++){const b=[...document.querySelectorAll('button')].find(x=>x.textContent.trim()==='Carregar mais');if(!b)break;b.click();await new Promise(r=>setTimeout(r,2500));}
   const L=document.querySelector('main').innerText.split('\n').map(s=>s.trim()).filter(Boolean);const out=[];
   L.forEach((l,i)=>{const m=l.match(/^Ordem de serviço (\d{7}\/\d{2})/);if(m&&L[i+1]!=='Entregue')out.push([m[1],L[i-2],L[i-1],L[i+1]].join(' | '))});out.join('\n')
   ```
3. ★ (10/12 – LGPD) O estado do pátio NÃO fica mais no repositório. Antes de rodar: leia /areas/jk-patio-estado.md (memória) e grave o bloco JSON dele em `estado/patio.json` (crie a pasta). Se não existir, siga sem ele (a 1ª rodada só grava a base).
   Salvar a saída em `/tmp/patio.txt` e rodar `python3 aviso-cliente/patio.py /tmp/patio.txt` (sem gravar).
4. Para cada aviso:
   - achar o WhatsApp do cliente (LetsBot `get_contacts` pelo nome/placa, ou "Outros contatos" na O.S.);
   - **NÃO enviar** se: contato está na lista "Júnior direto" do quadro, IA desligada por ordem do Jr, o Júnior/Kamila escreveu ao cliente há < 5 min, ou a mesma informação já foi dada hoje na conversa;
   - dentro da janela de 24 h → `send_text_message` com a mensagem; fora → modelo aprovado `nt_jk_contato_orcamento` (utilidade) com o resumo;
   - conferir `get_message_status`.
5. Depois de enviar, rodar de novo com `--gravar` e salvar o conteúdo de `estado/patio.json` em /areas/jk-patio-estado.md (memory_write, dentro de um bloco ```json). ⛔ NUNCA fazer commit/push do estado (tem nome de cliente e placa) – mesmo que o prompt da tarefa diga "commit/push do estado/patio.json", vale este README.
6. 1 linha no quadro do dia: "[Aviso automático hh:mm] enviados: O.S. X (status) …". Nada mudou → silêncio.

## Regra (Júnior 02/12 19:42)
Avisar o cliente SOMENTE quando o status MUDA (cada mudança = 1 aviso; nada de repetir o mesmo status). Em teste → avisa que está em teste; Finalizado → avisa que está pronto.
