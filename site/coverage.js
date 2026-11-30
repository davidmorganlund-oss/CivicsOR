/* CivicsOR coverage page: lists the calendars the nightly run reads, from
   data/status.json, grouped by county, plus counties with links only. */
(function () {
  'use strict';
  var $ = function (id) { return document.getElementById(id); };
  function el(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; }
  function day(iso) {
    var d = new Date(iso);
    return isNaN(d) ? '' : d.toLocaleDateString('en-US', { month: 'short', day: 'numeric', timeZone: 'America/Los_Angeles' });
  }
  Promise.all([
    fetch('data/status.json').then(function (r) { return r.json(); }),
    fetch('data/local.json').then(function (r) { return r.json(); }).catch(function () { return {}; })
  ]).then(function (res) {
    var all = res[0].sources || [], local = res[1] || {};
    // Sources whose sites ask automated readers to stay out are listed as
    // links to their own agenda pages, not counted as calendars we read.
    var sources = all.filter(function (s) { return s.state !== 'link'; });
    var by = {};
    all.forEach(function (s) { (by[s.county || 'Statewide'] = by[s.county || 'Statewide'] || []).push(s); });
    var counties = Object.keys(local.counties || {}).sort();
    var withData = counties.filter(function (c) { return (by[c] || []).some(function (s) { return s.state !== 'link'; }); }).length;
    $('cov-summary').textContent = sources.length + ' public calendars read every night, covering ' + withData +
      ' of Oregon’s 36 counties, plus the Oregon Legislature. Last run ' + day(res[0].generated) + '.';
    var list = $('cov-list');
    ['Statewide'].concat(counties).forEach(function (c) {
      var rows = by[c] || [];
      var read = rows.filter(function (s) { return s.state !== 'link'; }).length, linked = rows.length - read;
      var box = el('details', 'card cov');
      var sum = el('summary', null, (c === 'Statewide' ? 'Statewide' : c + ' County') + ' · ' +
        (read ? read + (read === 1 ? ' calendar' : ' calendars') : 'links only') +
        (read && linked ? ', ' + linked + (linked === 1 ? ' link' : ' links') : ''));
      box.appendChild(sum);
      if (!rows.length) {
        var info = (local.counties || {})[c] || {};
        box.appendChild(el('p', null, 'We can’t read this county’s meeting calendars yet.'));
        var href = info.meetings || info.site;
        if (href) { var a = el('a', 'link', c + ' County meetings and agendas'); a.href = href; a.rel = 'noopener'; box.appendChild(a); }
      } else {
        var ul = el('ul', 'cov-rows');
        rows.sort(function (a, b) { return a.name.localeCompare(b.name); }).forEach(function (s) {
          var li = el('li');
          var name = el('a', null, s.name); name.href = s.homepage || '#'; name.rel = 'noopener';
          li.appendChild(name);
          if (s.state === 'link') {
            li.appendChild(el('span', 'cov-state', ' · its site asks automated readers not to copy its meetings, so we link to its own agenda page'));
            ul.appendChild(li);
            return;
          }
          var ok = s.state === 'ok' || s.state === 'quiet';
          li.appendChild(el('span', 'cov-state' + (ok ? '' : ' warn'),
            ok ? ' · read ' + day(s.last_success || s.checked) : ' · couldn’t reach since ' + day(s.failing_since || s.checked) + '; showing what it listed before'));
          ul.appendChild(li);
        });
        box.appendChild(ul);
      }
      list.appendChild(box);
    });
  }).catch(function () { $('cov-summary').textContent = 'Coverage could not be loaded. Please try again later.'; });
})();
