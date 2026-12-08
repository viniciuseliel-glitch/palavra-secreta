> **Este jogo mudou:** agora faz parte do [Jogos ao Vivo](https://github.com/viniciuseliel-glitch/jogos) (site e servidor únicos). O site antigo só redireciona para https://viniciuseliel-glitch.github.io/jogos/palavra-secreta/

# Palavra Secreta

Jogo multiplayer de adivinhar a palavra secreta, feito para celular. As letras vão aparecendo até alguém acertar (a rodada não tem tempo limite); depois do 1º acerto os outros têm 15 s. Uma única partida para todo mundo, com ranking da sessão, pódio a cada 10 rodadas, confete, fogos, sons e música gerados no navegador.

- `docs/` → a página (publicar no **GitHub Pages**: Settings → Pages → Branch `main`, pasta `/docs`).
- `server/` → o servidor do jogo (Node.js), roda no mini PC como serviço `palavra-secreta`.

## Regras
- Uma única partida para todo mundo. Letras aparecem até alguém acertar; depois do 1º acerto os outros têm 15 s.
- A cada 10 rodadas: pódio e os pontos zeram (quem está offline sai da lista).
- Quem fica 3 min sem chutar nem reagir é desconectado (aviso 30 s antes, botão para voltar).
- Ao reabrir a página, entra sozinho com o mesmo nome; o “?” do topo sai para trocar nome/bichinho.

## Como funciona a conexão
O servidor no mini PC entra no PeerJS público (0.peerjs.com) com o ID fixo `palavra-secreta-srv-q7x2k9`.
A página conecta nesse ID por WebRTC. Não precisa abrir porta no roteador nem HTTPS no mini PC.
As palavras ficam só no servidor (ninguém consegue “colar” olhando o código da página).

Ao mudar CSS/JS, aumente o `?v=N` no `docs/index.html` (evita cache misturando versões).

## Banco de palavras
Edite `server/palavras.txt` (`# Categoria|emoji` e palavras separadas por vírgula), rode `npm run palavras`
e copie `palavras.json` para o mini PC.

## Mini PC
```
ssh root@<ip-do-mini-pc>
systemctl status palavra-secreta
journalctl -u palavra-secreta -f
```
Atualizar: copiar os arquivos de `server/` para `/opt/palavra-secreta/` e `systemctl restart palavra-secreta`.

## Testes locais
`DEBUG=1 PEER_ID=meu-teste RODADAS=1 node server.js` e abrir a página com `?srv=meu-teste`.
`&perfil=2` permite dois jogadores no mesmo navegador.
