// Refresh the leaderboard every 30 seconds without reloading the page.
(function () {
  const table = document.getElementById('leaderboard-table');
  if (!table) return;
  const medals = ['🥇', '🥈', '🥉'];
  async function refresh() {
    try {
      const rows = await (await fetch('/api/leaderboard')).json();
      const body = table.querySelector('tbody');
      body.innerHTML = '';
      rows.forEach(function (p) {
        const tr = document.createElement('tr');
        [medals[p.rank - 1] || p.rank, p.avatar + ' ' + p.username, p.games, p.points].forEach(function (v) {
          const td = document.createElement('td'); td.textContent = v; tr.appendChild(td);
        });
        body.appendChild(tr);
      });
    } catch (e) {}
  }
  setInterval(refresh, 30000);
})();
