    // Progressive enhancement only: without JS the page is a complete, crawlable list.
    (function () {
      var input = document.getElementById('dirSearch');
      var list = document.getElementById('dirList');
      var count = document.getElementById('dirCount');
      if (!input || !list || !count) return;
      var items = Array.prototype.slice.call(list.querySelectorAll('li'));
      var base = count.textContent;
      input.addEventListener('input', function () {
        var q = input.value.trim().toLowerCase();
        var shown = 0;
        for (var i = 0; i < items.length; i++) {
          var match = !q || items[i].textContent.toLowerCase().indexOf(q) !== -1;
          items[i].style.display = match ? '' : 'none';
          if (match) shown++;
        }
        count.textContent = q ? (shown + ' of ' + items.length + ' on this page') : base;
      });
    })();
  