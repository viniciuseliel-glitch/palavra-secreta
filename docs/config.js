// ID PeerJS do servidor que roda no mini PC (precisa ser igual ao PEER_ID do servidor).
// Para testar com outro servidor: abra a página com ?srv=outro-id
window.PS_CONFIG = {
  servidor: 'palavra-secreta-srv-q7x2k9',
  iceServers: [
    { urls: 'stun:stun.l.google.com:19302' },
    { urls: 'stun:stun1.l.google.com:19302' },
    { urls: 'turn:eu-0.turn.peerjs.com:3478', username: 'peerjs', credential: 'peerjsp' },
    { urls: 'turn:us-0.turn.peerjs.com:3478', username: 'peerjs', credential: 'peerjsp' },
  ],
};
