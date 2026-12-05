/* Shared game UI + solo mode. Multiplayer logic lives in multiplayer.js */
(function () {
  const root = document.getElementById('game-root');
  if (!root) return;
  const $ = function (s) { return document.querySelector(s); };
  const SECONDS = 15;
  let timerId = null, deadline = 0, total = SECONDS;

  const G = {
    mode: root.dataset.mode,
    code: root.dataset.code,
    show: function (id) {
      document.querySelectorAll('.screen').forEach(function (s) { s.hidden = s.id !== id; });
    },
    startTimer: function (seconds, onEnd) {
      G.stopTimer();
      total = seconds; deadline = Date.now() + seconds * 1000;
      const bar = $('#timer-bar'), txt = $('#timer-text');
      function tick() {
        const left = Math.max(0, (deadline - Date.now()) / 1000);
        bar.style.width = (left / total * 100) + '%';
        txt.textContent = Math.ceil(left);
        if (left <= 0) { G.stopTimer(); if (onEnd) onEnd(); }
      }
      tick(); timerId = setInterval(tick, 100);
    },
    timeLeft: function () { return Math.max(0, (deadline - Date.now()) / 1000); },
    stopTimer: function () { clearInterval(timerId); },
    showQuestion: function (q, index, count, onPick) {
      $('#q-progress').textContent = 'Question ' + (index + 1) + ' / ' + count;
      $('#q-category').textContent = q.category;
      $('#q-text').textContent = q.text;
      $('#feedback').textContent = '';
      const box = $('#options'); box.innerHTML = '';
      q.options.forEach(function (opt, i) {
        const b = document.createElement('button');
        b.className = 'option'; b.dataset.i = i;
        const l = document.createElement('span'); l.className = 'letter'; l.textContent = 'ABCD'[i];
        const t = document.createElement('span'); t.textContent = opt;
        b.appendChild(l); b.appendChild(t);
        b.onclick = function () { onPick(i); };
        box.appendChild(b);
      });
    },
    markPicked: function (i) {
      document.querySelectorAll('.option').forEach(function (b) {
        b.disabled = true;
        if (+b.dataset.i === i) b.classList.add('picked');
      });
    },
    reveal: function (correctIndex, chosen, message) {
      document.querySelectorAll('.option').forEach(function (b) {
        b.disabled = true; b.classList.remove('picked');
        const i = +b.dataset.i;
        if (i === correctIndex) b.classList.add('correct');
        else if (i === chosen) b.classList.add('wrong');
      });
      $('#feedback').textContent = message || '';
    },
    setScore: function (n) { $('#score').textContent = n; }
  };
  window.VBBGame = G;

  if (G.mode === 'solo') solo();

  async function post(url, body) {
    const r = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
    return r.json();
  }

  async function solo() {
    G.show('screen-play');
    const questions = await (await fetch('/api/questions?count=10')).json();
    let i = 0, score = 0, correct = 0;

    async function finish() {
      await post('/api/finish', { points: score, correct: correct, total: questions.length });
      window.location = '/result?points=' + score + '&correct=' + correct + '&total=' + questions.length;
    }

    function next() {
      if (i >= questions.length) return finish();
      const q = questions[i];
      let answered = false;
      G.setScore(score);

      async function submit(choice, timeLeft) {
        if (answered) return; answered = true;
        G.stopTimer(); G.markPicked(choice);
        const r = await post('/api/answer', { question_id: q.id, choice: choice, time_left: timeLeft });
        score += r.points; if (r.correct) correct++;
        G.setScore(score);
        G.reveal(r.correct_index, choice, r.correct ? '✅ Correct! +' + r.points : (choice === -1 ? "⏰ Time's up!" : '❌ Not quite'));
        i++; setTimeout(next, 1800);
      }

      G.showQuestion(q, i, questions.length, function (c) { submit(c, G.timeLeft()); });
      G.startTimer(SECONDS, function () { submit(-1, 0); });
    }
    next();
  }
})();
