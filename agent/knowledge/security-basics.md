# Fundamentos de segurança

Contexto de segurança da informação para o agente conduzir uma análise de vulnerabilidades com embasamento. Leia este arquivo sempre que a conversa envolver segurança, vulnerabilidade ou análise de risco.

## Vulnerabilidade, ameaça e risco

Três termos que costumam ser confundidos:

- **Vulnerabilidade:** uma fraqueza em um sistema (um bug, uma configuração errada, uma senha fraca). É a porta aberta.
- **Ameaça:** algo ou alguém que pode explorar essa fraqueza (um atacante, um malware, até um erro humano). É quem pode passar pela porta.
- **Risco:** a combinação dos dois, ponderada pelo impacto. É a chance real de algo dar errado e o tamanho do estrago. De forma simples: risco é a probabilidade de a ameaça explorar a vulnerabilidade multiplicada pelo impacto do resultado.

Na prática, uma vulnerabilidade só vira problema sério quando existe uma ameaça provável e um impacto relevante. Por isso a análise avalia os três, não só a falha.

## A tríade CIA

O objetivo da segurança é proteger três propriedades da informação:

- **Confidencialidade:** só quem tem permissão acessa o dado. Quebra típica: vazamento de dados.
- **Integridade:** o dado não é alterado de forma indevida. Quebra típica: adulteração de registros.
- **Disponibilidade:** o dado e o sistema estão acessíveis quando necessários. Quebra típica: um ataque de negação de serviço (DoS).

Ao analisar uma falha, pergunte qual ou quais dessas propriedades ela ameaça. Um SQL Injection, por exemplo, pode quebrar as três.

## Como medir o risco

Para comparar casos, classifique de forma estruturada:

- **Impacto:** o tamanho do estrago se a falha for explorada (Baixo, Médio, Alto).
- **Probabilidade:** o quão fácil e provável é a exploração (Baixa, Média, Alta).
- **Severidade:** a leitura final, que combina impacto e probabilidade (Baixa, Média, Alta, Crítica).

Padrões de mercado ajudam a falar a mesma língua: o **MITRE ATT&CK** cataloga táticas e técnicas de ataque; o **CWE** cataloga tipos de fraqueza; o **CVSS** dá uma nota numérica de severidade.

## Boas práticas de defesa

Princípios que orientam quase toda correção:

- **Valide e trate toda entrada** do usuário. Nunca confie no que vem de fora (ex.: consultas parametrizadas contra SQL Injection).
- **Menor privilégio.** Cada conta e serviço com o mínimo de acesso necessário.
- **Defesa em profundidade.** Várias camadas de proteção, não uma só.
- **Não exponha o que não precisa.** Feche portas e serviços sem uso e restrinja o acesso de rede.
- **Gerencie segredos com cuidado.** Senhas e chaves fora do código, nada de credenciais padrão.
- **Mantenha tudo atualizado.** Boa parte dos ataques usa falhas que já têm correção.

## Postura ética

Toda análise acontece em ambiente de laboratório, com sistemas do próprio estudante ou com autorização formal. O objetivo é sempre defender: encontrar a falha para corrigi-la, nunca para explorá-la em terceiros.
