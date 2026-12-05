/* Multiplayer client (Socket.IO). Depends on game.js (window.VBBGame). */
(function () {
  const G = window.VBBGame;
  if (!G || G.mode !== 'multi') return;
  const $ = function (s) { return document.querySelector(s); };
  const socket = io();
  let me = null, isHost = false, answered = false;

  function renderPlayers(list, el, showDone) {
    el.innerHTML = '';
    list.forEach(function (p) {
      const li = document.createElement('li');
      if (showDone && p.answered) li.className = 'done';
      const av = document.createElement('span'); av.className = 'avatar'; av.textContent = p.avatar;
      const nm = document.createElement('span'); nm.textContent = p.name + (p.connected ? '' : ' (left)') + (p.id === me ? ' (you)' : '');
      const pts = document.createElement('span'); pts.className = 'pts'; pts.textContent = showDone ? p.score : (p.id === me ? '⭐' : '');
      li.appendChild(av); li.appendChild(nm); li.appendChild(pts);
      el.appendChild(li);
    });
  }

  socket.on('connect', function () { socket.emit('join_game', { code: G.code }); });

  socket.on('joined', function (d) {
    me = d.me; isHost = d.is_host;
    G.show('screen-wait');
    $('#start-btn').hidden = !isHost;
    $('#wait-msg').hidden = isHost;
  });

  socket.on('room_update', function (d) {
    renderPlayers(d.players, $('#wait-players'), false);
    renderPlayers(d.players, $('#scoreboard'), true);
    const mine = d.players.find(function (p) { return p.id === me; });
    if (mine) G.setScore(mine.score);
  });

  $('#start-btn').onclick = function () { socket.emit('start_game', { code: G.code }); };

  socket.on('game_started', function () {
    G.show('screen-play'); $('#side-board').hidden = false;
  });

  socket.on('new_question', function (d) {
    answered = false;
    G.show('screen-play'); $('#side-board').hidden = false;
    G.showQuestion(d.question, d.index, d.total, function (choice) {
      if (answered) return; answered = true;
      G.markPicked(choice);
      socket.emit('submit_answer', { code: G.code, choice: choice, time_left: G.timeLeft() });
    });
    G.startTimer(d.time, function () {
      if (answered) return; answered = true;
      G.markPicked(-1);
      socket.emit('submit_answer', { code: G.code, choice: -1, time_left: 0 });
    });
  });

  socket.on('answer_result', function (r) {
    G.stopTimer();
    const pickedBtn = document.querySelector('.option.picked');
    const chosen = pickedBtn ? +pickedBtn.dataset.i : -1;
    G.reveal(r.correct_index, chosen, r.correct ? '✅ Correct! +' + r.points : '❌ Not quite');
  });

  socket.on('game_over', function (d) {
    G.stopTimer(); G.show('screen-over');
    const box = $('#podium'); box.innerHTML = '';
    const medals = ['🥇', '🥈', '🥉'];
    d.standings.forEach(function (p) {
      const div = document.createElement('div'); div.className = 'place';
      div.textContent = (medals[p.rank - 1] || p.rank + '.') + ' ' + p.avatar + ' ' + p.name + ' — ' + p.score + ' pts';
      box.appendChild(div);
    });
  });

  socket.on('error_msg', function (d) { alert(d.message); window.location = '/lobby'; });
})();
