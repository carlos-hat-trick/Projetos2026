# Minimundo — Arena Manager

O Arena Manager centraliza a organização de campeonatos esportivos. Organizadores cadastram competições, modalidades, equipes e atletas, realizam inscrições, organizam rodadas e partidas, registram resultados e acompanham a classificação.

A plataforma possui administradores, organizadores e visitantes. Administradores gerenciam a plataforma; organizadores administram seus campeonatos; visitantes consultam competições publicadas.

O fluxo principal começa com a criação de um campeonato, sua modalidade, período, local e regras de pontuação. Em seguida, equipes são cadastradas e inscritas. O organizador cria rodadas e partidas entre equipes aprovadas. Após cada partida, registra os placares. O sistema recalcula a classificação com base nas partidas finalizadas.

Regras principais:
- Cada campeonato possui um organizador e uma modalidade.
- Uma equipe não pode se inscrever duas vezes no mesmo campeonato.
- Uma partida relaciona duas equipes diferentes, ambas inscritas.
- Placar não pode ser negativo.
- Apenas partidas finalizadas entram na classificação.
- A pontuação por vitória, empate e derrota é configurável.
- Somente o organizador responsável ou administrador pode alterar o campeonato.
- Campeonatos publicados podem ser consultados publicamente.

A primeira versão contempla autenticação, cadastros, inscrições, partidas, resultados, classificação e dados demonstrativos. Pagamentos, transmissão ao vivo e aplicativo nativo não fazem parte do escopo inicial.
