/* Paginate PSC topic MCQs while keeping answer toggles and topic navigation intact. */
(function () {
  'use strict';

  var PAGE_SIZE = 10;

  function initMcqPagination() {
    var cards = Array.prototype.slice.call(document.querySelectorAll('.card')).filter(function (card) {
      return card.querySelector('.answer') && card.querySelector('.nav-btn, .show-answer, button.answer-toggle');
    });

    if (cards.length <= PAGE_SIZE) return;

    var pageCount = Math.ceil(cards.length / PAGE_SIZE);
    var currentPage = 0;
    var control = document.createElement('nav');
    control.className = 'mcq-pagination';
    control.setAttribute('aria-label', 'MCQ question pages');
    control.innerHTML = '<button type="button" class="mcq-page-button mcq-page-previous">← Previous page</button>' +
      '<span class="mcq-page-status" aria-live="polite"></span>' +
      '<button type="button" class="mcq-page-button mcq-page-next">Next page →</button>';

    var topicNavigation = document.querySelector('.topic-navigation');
    if (topicNavigation && topicNavigation.parentNode) {
      topicNavigation.parentNode.insertBefore(control, topicNavigation);
    } else {
      var lastCard = cards[cards.length - 1];
      lastCard.parentNode.insertBefore(control, lastCard.nextSibling);
    }

    var previousButton = control.querySelector('.mcq-page-previous');
    var nextButton = control.querySelector('.mcq-page-next');
    var status = control.querySelector('.mcq-page-status');

    function updatePage(nextPage, shouldScroll) {
      currentPage = Math.max(0, Math.min(pageCount - 1, nextPage));
      var firstIndex = currentPage * PAGE_SIZE;
      var lastIndex = Math.min(firstIndex + PAGE_SIZE, cards.length);

      cards.forEach(function (card, index) {
        card.hidden = index < firstIndex || index >= lastIndex;
      });

      // Hide otherwise-empty additional question sections so pagination does not
      // leave large blank gaps between groups of cards.
      Array.prototype.forEach.call(document.querySelectorAll('section[aria-label="Additional questions"]'), function (section) {
        var sectionCards = section.querySelectorAll('.card');
        if (sectionCards.length) {
          section.hidden = Array.prototype.every.call(sectionCards, function (card) { return card.hidden; });
        }
      });

      status.textContent = 'Page ' + (currentPage + 1) + ' of ' + pageCount + ' · Showing ' +
        (firstIndex + 1) + '–' + lastIndex + ' of ' + cards.length + ' questions';
      previousButton.disabled = currentPage === 0;
      nextButton.disabled = currentPage === pageCount - 1;

      if (shouldScroll) {
        var firstCard = cards[firstIndex];
        if (firstCard) firstCard.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    }

    previousButton.addEventListener('click', function () { updatePage(currentPage - 1, true); });
    nextButton.addEventListener('click', function () { updatePage(currentPage + 1, true); });
    updatePage(0, false);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initMcqPagination);
  } else {
    initMcqPagination();
  }
})();
