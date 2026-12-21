# Aviso automático ao cliente (programa 1)

> 🪟 PC: siga também regras/pc-janelas.md (Júnior 21/12) – feche TODAS as abas e a janela que abrir, mesmo se der erro; no começo feche as sobras de rodadas anteriores.

Quando o status de um carro muda no **pátio do Ultra Car**, o cliente recebe uma mensagem da Ester pelo LetsBot.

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
   - **NÃO enviar** se: contato está na lista "Júnior direto" do quadro, IA desligada por ordem do Jr, o Júnior/Kamila escreveu ao cliente há < 30 min, ou a mesma informação já foi dada hoje na conversa;
   - dentro da janela de 24 h → `send_text_message` com a mensagem; fora → modelo aprovado `nt_jk_contato_orcamento` (utilidade) com o resumo;
   - conferir `get_message_status`.
5. Depois de enviar, rodar de novo com `--gravar` e salvar o conteúdo de `estado/patio.json` em /areas/jk-patio-estado.md (memory_write, dentro de um bloco ```json). ⛔ NUNCA fazer commit/push do estado (tem nome de cliente e placa) – mesmo que o prompt da tarefa diga "commit/push do estado/patio.json", vale este README.
6. 1 linha no quadro do dia: "[Aviso automático hh:mm] enviados: O.S. X (status) …". Nada mudou → silêncio.

## Regra (Júnior 02/12 19:42)
Avisar o cliente SOMENTE quando o status MUDA (cada mudança = 1 aviso; nada de repetir o mesmo status). Em teste → avisa que está em teste; Finalizado → avisa que está pronto.
