(function () {
  'use strict';
  const cards = Array.from(document.querySelectorAll('.question-card'));
  const search = document.getElementById('search');
  const topic = document.getElementById('topic');
  const count = document.getElementById('result-count');
  const empty = document.getElementById('empty');
  const progress = document.getElementById('progress');
  const score = document.getElementById('score');
  const attempts = new Map();

  function updateProgress() {
    const correct = Array.from(attempts.values()).filter(Boolean).length;
    progress.replaceChildren(document.createTextNode(attempts.size + ' '));
    const small = document.createElement('small');
    small.textContent = '/ ' + cards.length + ' answered';
    progress.appendChild(small);
    score.textContent = correct + ' correct on first attempt';
  }
  function applyFilters() {
    const query = search.value.trim().toLowerCase();
    let shown = 0;
    cards.forEach(card => {
      const match = (topic.value === 'all' || card.dataset.topic === topic.value) && card.textContent.toLowerCase().includes(query);
      card.hidden = !match;
      if (match) shown++;
    });
    count.textContent = 'Showing ' + shown + ' of ' + cards.length + ' questions';
    empty.hidden = shown !== 0;
  }
  cards.forEach((card, index) => {
    card.addEventListener('change', event => {
      if (!event.target.matches('input[type="radio"]')) return;
      const isCorrect = event.target.value === card.dataset.answer;
      if (!attempts.has(index)) attempts.set(index, isCorrect);
      const feedback = card.querySelector('.feedback');
      feedback.textContent = isCorrect ? 'Correct! Open the answer to review.' : 'Not quite. Try another option or reveal the answer.';
      feedback.className = 'feedback ' + (isCorrect ? 'correct' : 'incorrect');
      updateProgress();
    });
  });
  search.addEventListener('input', applyFilters);
  topic.addEventListener('change', applyFilters);
  document.getElementById('reset').addEventListener('click', () => {
    attempts.clear();
    cards.forEach(card => {
      card.querySelectorAll('input').forEach(input => { input.checked = false; });
      const feedback = card.querySelector('.feedback');
      feedback.textContent = '';
      feedback.className = 'feedback';
      card.querySelector('details').open = false;
    });
    updateProgress();
  });
})();
