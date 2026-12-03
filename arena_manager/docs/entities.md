# Entidades e classes

O domínio possui dez classes:

1. **Usuario:** nome, e-mail, hash da senha, papel e estado da conta. Um organizador administra vários campeonatos.
2. **Modalidade:** nome, descrição, indicação de empate e estado. Uma modalidade possui vários campeonatos.
3. **Campeonato:** nome, descrição, regulamento, datas, local, status, pontuação, publicação, modalidade e organizador.
4. **Equipe:** nome, sigla, cidade, escudo e estado. Possui atletas e inscrições.
5. **Atleta:** nome, número, posição, data de nascimento e equipe.
6. **Inscricao:** associação entre campeonato e equipe, data e status. A combinação campeonato/equipe é única.
7. **Rodada:** campeonato, número, nome e período. Agrupa partidas.
8. **Partida:** campeonato, rodada, equipes, data, local, placar e status.
9. **Classificacao:** campeonato, equipe, jogos, vitórias, empates, derrotas, pontos pró/contra, saldo e pontos.
10. **Estatistica:** campeonato, equipe ou atleta, tipo e quantidade.

Relacionamentos principais: Usuario 1:N Campeonato; Modalidade 1:N Campeonato; Campeonato 1:N Inscricao; Equipe 1:N Inscricao; Equipe 1:N Atleta; Campeonato 1:N Rodada; Rodada 1:N Partida; Campeonato 1:N Partida; Campeonato 1:N Classificacao; Campeonato 1:N Estatistica.
