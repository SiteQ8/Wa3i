// The search of the glossary, the checklist that remembers, and the quiz. Every page works without it except the quiz.
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  var all = function (selector, from) { return Array.prototype.slice.call((from || document).querySelectorAll(selector)); };
  // 3 مصطلحات and 12 مصطلحا
  function counted(number, few, many) { var rest = number % 100; return number + ' ' + (rest >= 3 && rest <= 10 ? few : many); }

  /* the parts of a guide stay folded on a phone */
  var toc = document.querySelector('.toc');
  if (toc && window.innerWidth <= 1000) toc.open = false;

  /* the glossary: a search that does not care how the hamza or the last letter is written */
  var q = $('q');
  if (q) {
    var plain = function (text) {
      return text.toLowerCase().replace(/[\u064b-\u0652\u0640]/g, '').replace(/[أإآ]/g, 'ا').replace(/ة/g, 'ه').replace(/ى/g, 'ي').replace(/ؤ/g, 'و').replace(/ئ/g, 'ي').trim();
    };
    var terms = all('.term').map(function (el) { return { el: el, text: plain(el.textContent) }; });
    q.addEventListener('input', function () {
      var want = plain(q.value), shown = 0;
      terms.forEach(function (term) {
        var hit = term.text.indexOf(want) !== -1;
        term.el.hidden = !hit;
        if (hit) shown += 1;
      });
      $('found').textContent = !want || !shown ? '' : shown === 1 ? 'مصطلح واحد' : shown === 2 ? 'مصطلحان' : counted(shown, 'مصطلحات', 'مصطلحا');
      $('none').hidden = shown > 0;
    });
  }

  /* the checklist */
  var list = $('list');
  if (list) {
    var KEY = 'wa3i-oct-checklist';
    var boxes = all('input', list);
    try { JSON.parse(localStorage.getItem(KEY) || '[]').forEach(function (on, i) { if (boxes[i]) boxes[i].checked = !!on; }); } catch (e) { /* storage is off */ }
    var tell = function () {
      var done = boxes.filter(function (box) { return box.checked; }).length;
      $('done').textContent = done === boxes.length ? 'أنجزت القائمة كلها' : 'أنجزت ' + done + ' من ' + boxes.length;
    };
    list.addEventListener('change', function () {
      try { localStorage.setItem(KEY, JSON.stringify(boxes.map(function (box) { return box.checked ? 1 : 0; }))); } catch (e) { /* storage is off */ }
      tell();
    });
    $('print').addEventListener('click', function () { window.print(); });
    tell();
  }

  /* the quiz */
  if ($('quiz')) {
    var data = JSON.parse($('quiz-data').textContent);
    var at = 0, right = 0;
    var show = function () {
      $('q-card').hidden = false;
      $('q-end').hidden = true;
      $('q-ask').hidden = false;
      $('q-why').hidden = true;
      $('q-msg').className = '';
      $('q-msg').innerHTML = data[at].m;
      $('q-count').textContent = 'الرسالة ' + (at + 1) + ' من ' + data.length;
      $('q-bar').style.width = at / data.length * 100 + '%';
    };
    all('[data-answer]').forEach(function (button) {
      button.addEventListener('click', function () {
        var item = data[at], hit = (button.getAttribute('data-answer') === 'phishing') === item.p;
        if (hit) right += 1;
        $('q-msg').className = 'told';
        $('q-ask').hidden = true;
        $('q-verdict').textContent = (hit ? 'أصبت، ' : 'لم تصب، ') + (item.p ? 'هذه رسالة احتيال' : 'هذه رسالة سليمة');
        $('q-verdict').className = hit ? 'right' : 'wrong';
        $('q-reason').textContent = item.e;
        $('q-next').textContent = at < data.length - 1 ? 'الرسالة التالية' : 'النتيجة';
        $('q-why').hidden = false;
        $('q-bar').style.width = (at + 1) / data.length * 100 + '%';
        $('q-next').focus({ preventScroll: true });
      });
    });
    $('q-next').addEventListener('click', function () {
      at += 1;
      if (at < data.length) { show(); return; }
      $('q-card').hidden = true;
      $('q-end').hidden = false;
      $('q-count').textContent = 'انتهى الاختبار';
      $('q-score').textContent = 'أصبت ' + right + ' من ' + data.length;
      $('q-word').textContent = right === data.length ? 'لم تفتك واحدة، فأرسل الاختبار إلى من تخاف عليه.'
        : right >= data.length * 0.6 ? 'عرفت أكثرها، فارجع إلى ما فاتك واقرأ سببه.'
          : 'هذه الرسائل كتبت لتخدع، فأعد الاختبار بعد أن قرأت الأسباب.';
    });
    $('q-again').addEventListener('click', function () { at = 0; right = 0; show(); });
    $('q-send').addEventListener('click', function () {
      var text = 'أصبت ' + right + ' من ' + data.length + ' في اختبار رسائل الاحتيال، جربه: https://siteq8.github.io/Wa3i/content/quiz.html';
      if (navigator.share) navigator.share({ text: text }).catch(function () { /* closed without sending */ });
      else window.open('https://wa.me/?text=' + encodeURIComponent(text), '_blank', 'noopener');
    });
    show();
  }
})();
