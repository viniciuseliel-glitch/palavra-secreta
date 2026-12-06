// Servidor do jogo Palavra Secreta: roda no mini PC e recebe os jogadores via PeerJS.
import fs from 'node:fs';
import { ServidorPeer } from './rede.js';
import { Sala } from './jogo.js';

const PEER_ID = process.env.PEER_ID || 'palavra-secreta-srv-q7x2k9';
const banco = JSON.parse(fs.readFileSync(new URL('./palavras.json', import.meta.url), 'utf8'));
const salas = new Map();
const log = (...a) => console.log(new Date().toISOString().slice(11, 19), ...a);
log(`${banco.palavras.length} palavras em ${Object.keys(banco.categorias).length} categorias`);

const nomeSala = (s) => String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9-]/g, '').slice(0, 20) || 'geral';

function pegarSala(nome) {
  let s = salas.get(nome);
  if (!s) {
    if (salas.size >= 60) return null;
    s = new Sala(nome, banco, (sala) => { salas.delete(sala.nome); log(`sala "${sala.nome}" encerrada`); });
    salas.set(nome, s);
    log(`sala "${nome}" criada`);
  }
  return s;
}

new ServidorPeer(PEER_ID, {
  onConexao(cliente) {
    let sala = null;
    let visto = Date.now();
    const vigia = setInterval(() => { if (Date.now() - visto > 20000) cliente.fechar(); }, 5000);
    cliente.onMensagem = (msg) => {
      visto = Date.now();
      if (!msg || typeof msg.t !== 'string') return;
      if (msg.t === 'ping') return cliente.enviar({ t: 'pong', c: msg.c });
      if (msg.t === 'entrar') {
        if (sala) return;
        sala = pegarSala(nomeSala(msg.sala));
        if (!sala) { cliente.enviar({ t: 'erro', texto: 'Servidor lotado, tente mais tarde.' }); return cliente.fechar(); }
        sala.entrar(cliente, msg);
        log(`+ ${cliente.jogador.nome} em "${sala.nome}" (${sala.online().length} online)`);
        return;
      }
      sala?.receber(cliente, msg);
    };
    cliente.onFechar = () => {
      clearInterval(vigia);
      if (sala) { sala.sair(cliente); log(`- ${cliente.jogador?.nome} saiu de "${sala.nome}"`); }
    };
  },
});

process.on('uncaughtException', (e) => log('erro não tratado:', e));
process.on('SIGTERM', () => process.exit(0));
