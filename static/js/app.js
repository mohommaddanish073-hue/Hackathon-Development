/* BriefReady client script. Vanilla JavaScript only. */
(function () {
  'use strict';

  var clickActions = {};
  var formHandlers = {};

  // ---------- Small helpers ----------
  function $(selector, root) { return (root || document).querySelector(selector); }
  function $all(selector, root) { return Array.prototype.slice.call((root || document).querySelectorAll(selector)); }

  function csrfToken() {
    var match = document.cookie.match(/(?:^|;\s*)csrftoken=([^;]+)/);
    return match ? decodeURIComponent(match[1]) : '';
  }

  function refreshIcons() {
    if (window.lucide && typeof window.lucide.createIcons === 'function') {
      window.lucide.createIcons();
    }
  }

  function prefersReducedMotion() {
    return window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  }

  function toast(message, type) {
    var region = document.getElementById('toast-region');
    if (!region || !message) return;
    var el = document.createElement('div');
    el.className = 'toast' + (type ? ' toast-' + type : '');
    el.textContent = message;
    region.appendChild(el);
    window.setTimeout(function () {
      el.classList.add('is-leaving');
      window.setTimeout(function () { el.remove(); }, 220);
    }, 2600);
  }

  function flash(message) {
    try { sessionStorage.setItem('br_flash', message); } catch (e) { /* storage can be off */ }
  }

  function consumeFlash() {
    try {
      var message = sessionStorage.getItem('br_flash');
      if (message) {
        sessionStorage.removeItem('br_flash');
        toast(message, 'success');
      }
    } catch (e) { /* ignore */ }
  }

  async function api(url, data, method) {
    var options = {
      method: method || 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'X-CSRFToken': csrfToken()
      },
      credentials: 'same-origin'
    };
    if (options.method !== 'GET') options.body = JSON.stringify(data || {});
    var response;
    try {
      response = await fetch(url, options);
    } catch (networkError) {
      var offline = new Error('Could not reach BriefReady. Check your connection and try again.');
      offline.payload = {};
      throw offline;
    }
    var payload = null;
    try { payload = await response.json(); } catch (e) { payload = null; }
    if (!response.ok || !payload || payload.ok === false) {
      var message = (payload && payload.message) || 'Something went wrong. Try again.';
      var error = new Error(message);
      error.payload = payload || {};
      error.status = response.status;
      throw error;
    }
    return payload;
  }

  function iconButton(action, label, icon) {
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'icon-btn danger';
    btn.dataset.action = action;
    btn.setAttribute('aria-label', label);
    btn.title = label;
    var i = document.createElement('i');
    i.dataset.lucide = icon || 'x';
    btn.appendChild(i);
    return btn;
  }

  // ---------- Clipboard ----------
  function showCopyFallback(text) {
    var modal = document.getElementById('copy-fallback');
    var area = document.getElementById('copy-fallback-text');
    if (!modal || !area) return;
    area.value = text;
    modal.hidden = false;
    area.focus();
    area.select();
  }

  function closeCopyFallback() {
    var modal = document.getElementById('copy-fallback');
    if (modal) modal.hidden = true;
  }

  async function copyToClipboard(text, successMessage) {
    try {
      if (navigator.clipboard && window.isSecureContext) {
        await navigator.clipboard.writeText(text);
      } else {
        var area = document.createElement('textarea');
        area.value = text;
        area.setAttribute('readonly', '');
        area.style.position = 'fixed';
        area.style.opacity = '0';
        document.body.appendChild(area);
        area.select();
        var ok = document.execCommand('copy');
        area.remove();
        if (!ok) throw new Error('copy failed');
      }
      toast(successMessage || 'Copied', 'success');
      return true;
    } catch (err) {
      showCopyFallback(text);
      return false;
    }
  }

  function openQuestionTexts() {
    var node = document.getElementById('question-texts');
    if (!node) return [];
    try {
      var data = JSON.parse(node.textContent);
      return Array.isArray(data) ? data : [];
    } catch (e) {
      return [];
    }
  }

  clickActions['copy-fallback-close'] = closeCopyFallback;
  clickActions['copy-fallback-select'] = function () {
    var area = document.getElementById('copy-fallback-text');
    if (area) { area.focus(); area.select(); }
  };

  clickActions['copy-text'] = function (el) {
    var target = document.getElementById(el.dataset.copyTarget);
    if (target) copyToClipboard(target.textContent.trim(), 'Question copied');
  };

  clickActions['copy-questions'] = function () {
    var texts = openQuestionTexts();
    if (!texts.length) {
      toast('There are no open questions right now.');
      return;
    }
    var body = texts.map(function (text, index) { return (index + 1) + '. ' + text; }).join('\n');
    copyToClipboard(body + '\n\nCould you help me confirm these details?', 'Copied');
  };

  // ---------- Drawer ----------
  function initDrawer() {
    var sidebar = document.getElementById('sidebar');
    var backdrop = $('.drawer-backdrop');
    if (!sidebar) return;
    var openBtn = $('[data-drawer-open]');
    var closers = $all('[data-drawer-close]');

    function onKey(event) {
      if (event.key === 'Escape') close(true);
    }
    function open() {
      sidebar.classList.add('is-open');
      if (backdrop) backdrop.classList.add('is-open');
      if (openBtn) openBtn.setAttribute('aria-expanded', 'true');
      document.addEventListener('keydown', onKey);
      var first = sidebar.querySelector('a, button');
      if (first) first.focus();
    }
    function close(returnFocus) {
      sidebar.classList.remove('is-open');
      if (backdrop) backdrop.classList.remove('is-open');
      if (openBtn) {
        openBtn.setAttribute('aria-expanded', 'false');
        if (returnFocus) openBtn.focus();
      }
      document.removeEventListener('keydown', onKey);
    }
    if (openBtn) openBtn.addEventListener('click', open);
    closers.forEach(function (el) { el.addEventListener('click', function () { close(true); }); });
    window.__brCloseDrawer = function () { close(false); };
  }

  // ---------- PDF ----------
  async function exportPdf(base, sections) {
    try {
      var response = await fetch(base + '/export/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'X-CSRFToken': csrfToken() },
        body: JSON.stringify(sections ? { sections: sections } : {}),
        credentials: 'same-origin'
      });
      if (!response.ok) {
        var message = 'The PDF could not be created. Try again.';
        try {
          var data = await response.json();
          if (data && data.message) message = data.message;
        } catch (e) { /* keep the default message */ }
        throw new Error(message);
      }
      var blob = await response.blob();
      var disposition = response.headers.get('Content-Disposition') || '';
      var match = disposition.match(/filename="?([^";]+)"?/i);
      var filename = match ? match[1] : 'briefready-brief.pdf';
      var url = URL.createObjectURL(blob);
      var link = document.createElement('a');
      link.href = url;
      link.download = filename;
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
      toast('PDF downloaded', 'success');
    } catch (err) {
      toast(err.message || 'The PDF could not be created. Try again.', 'error');
    }
  }

  // ---------- Review page ----------
  function initReview() {
    var briefId = document.body.dataset.briefId;
    var base = '/briefs/' + briefId;
    var leftEl = document.getElementById('review-left');
    var rightEl = document.getElementById('review-right');
    if (!leftEl || !rightEl) return;

    var state = { filter: 'all', selected: null, expanded: new Set() };

    function setSaveState(text) {
      $all('[data-save-state]').forEach(function (el) { el.textContent = text; });
    }

    function applyFilter(filter) {
      state.filter = filter;
      $all('[data-filter]', rightEl).forEach(function (btn) {
        var active = btn.dataset.filter === filter;
        btn.classList.toggle('active', active);
        btn.setAttribute('aria-pressed', active ? 'true' : 'false');
      });
      $all('.point-group', rightEl).forEach(function (group) {
        var show = filter === 'all' ? true : group.dataset.group === filter;
        group.hidden = !show;
      });
    }

    function expandPoint(id, open) {
      var row = rightEl.querySelector('[data-point-row][data-point-id="' + id + '"]');
      if (!row) return;
      var detail = row.querySelector('.point-detail');
      var btn = row.querySelector('[data-action="toggle-point"]');
      if (!detail || !btn) return;
      detail.hidden = !open;
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (open) { state.expanded.add(String(id)); } else { state.expanded.delete(String(id)); }
    }

    function selectPoint(id) {
      $all('.quote-mark', leftEl).forEach(function (mark) { mark.classList.remove('is-active'); });
      state.selected = String(id);
      $all('.point-row', rightEl).forEach(function (row) {
        row.classList.toggle('is-selected', row.dataset.pointId === String(id));
      });
      var marks = $all('.quote-mark', leftEl).filter(function (mark) {
        return (mark.dataset.pids || '').split(' ').indexOf(String(id)) !== -1;
      });
      if (marks.length) {
        marks.forEach(function (mark) { mark.classList.add('is-active'); });
        marks[0].scrollIntoView({ behavior: prefersReducedMotion() ? 'auto' : 'smooth', block: 'center' });
      }
    }

    function applyPayload(payload) {
      var keepOpen = Array.from(state.expanded);
      if (payload.left_html) leftEl.innerHTML = payload.left_html;
      if (payload.right_html) rightEl.innerHTML = payload.right_html;
      refreshIcons();
      state.expanded = new Set();
      keepOpen.forEach(function (id) { expandPoint(id, true); });
      applyFilter(state.filter);
      if (payload.toast) toast(payload.toast, 'success');
      setSaveState('All changes saved');
    }

    async function post(url, data) {
      setSaveState('Saving…');
      try {
        var payload = await api(url, data);
        applyPayload(payload);
        return payload;
      } catch (err) {
        toast(err.message || 'Something went wrong. Try again.', 'error');
        setSaveState('All changes saved');
        return null;
      }
    }

    function startQuestionEdit(el) {
      var item = el.closest('.question-item');
      if (!item || item.querySelector('.question-edit-row')) return;
      var id = item.dataset.questionId;
      var textEl = item.querySelector('.question-text');
      var actions = item.querySelector('.question-actions');
      if (!textEl) return;
      var current = textEl.textContent;

      var row = document.createElement('div');
      row.className = 'question-edit-row';
      var input = document.createElement('input');
      input.className = 'form-control form-control-sm';
      input.type = 'text';
      input.maxLength = 320;
      input.value = current;
      input.setAttribute('aria-label', 'Edit question');
      var save = document.createElement('button');
      save.type = 'button';
      save.className = 'btn btn-primary btn-xs';
      save.textContent = 'Save';
      var cancel = document.createElement('button');
      cancel.type = 'button';
      cancel.className = 'btn btn-soft btn-xs';
      cancel.textContent = 'Cancel';
      row.appendChild(input);
      row.appendChild(save);
      row.appendChild(cancel);
      textEl.replaceWith(row);
      if (actions) actions.classList.add('d-none');
      input.focus();
      input.select();

      function finishCancel() {
        row.replaceWith(textEl);
        if (actions) actions.classList.remove('d-none');
      }
      async function finishSave() {
        var value = input.value.trim();
        if (!value) {
          toast('The question cannot be empty.', 'error');
          input.focus();
          return;
        }
        save.disabled = true;
        try {
          var payload = await api(base + '/questions/', { action: 'update', id: Number(id), text: value });
          applyPayload(payload);
        } catch (err) {
          toast(err.message || 'Could not save the question.', 'error');
          save.disabled = false;
        }
      }
      save.addEventListener('click', finishSave);
      cancel.addEventListener('click', finishCancel);
      input.addEventListener('keydown', function (event) {
        if (event.key === 'Enter') { event.preventDefault(); finishSave(); }
        if (event.key === 'Escape') { event.preventDefault(); finishCancel(); }
      });
    }

    clickActions['toggle-point'] = function (el) {
      var row = el.closest('.point-row');
      if (!row) return;
      var id = row.dataset.pointId;
      var open = el.getAttribute('aria-expanded') !== 'true';
      expandPoint(id, open);
      selectPoint(id);
    };

    clickActions['start-edit-point'] = function (el) {
      var row = el.closest('[data-point-row]');
      if (!row) return;
      var form = row.querySelector('[data-form="edit-point"]');
      if (!form) return;
      form.hidden = false;
      var input = form.querySelector('input[name="category"]');
      if (input) input.focus();
    };

    clickActions['cancel-edit-point'] = function (el) {
      var form = el.closest('form');
      if (form) form.hidden = true;
    };

    clickActions['edit-request'] = function () {
      var view = leftEl.querySelector('[data-view="request"]');
      var form = leftEl.querySelector('[data-form="reanalyze"]');
      if (!view || !form) return;
      view.classList.add('d-none');
      form.classList.remove('d-none');
      var textarea = form.querySelector('textarea');
      if (textarea) textarea.focus();
    };

    clickActions['cancel-request'] = function () {
      var view = leftEl.querySelector('[data-view="request"]');
      var form = leftEl.querySelector('[data-form="reanalyze"]');
      if (view) view.classList.remove('d-none');
      if (form) {
        form.classList.add('d-none');
        var errorEl = form.querySelector('[data-error="request"]');
        if (errorEl) errorEl.hidden = true;
      }
    };

    clickActions['toggle-add-question'] = function () {
      var form = leftEl.querySelector('[data-form="add-question"]');
      if (!form) return;
      form.classList.toggle('d-none');
      if (!form.classList.contains('d-none')) {
        var textarea = form.querySelector('textarea');
        if (textarea) textarea.focus();
      }
    };

    clickActions['cancel-add-question'] = function () {
      var form = leftEl.querySelector('[data-form="add-question"]');
      if (form) form.classList.add('d-none');
    };

    clickActions['question-move'] = function (el) {
      post(base + '/questions/', { action: 'move', id: Number(el.dataset.questionId), direction: el.dataset.direction });
    };

    clickActions['question-delete'] = function (el) {
      if (el.dataset.confirm && !window.confirm(el.dataset.confirm)) return;
      post(base + '/questions/', { action: 'delete', id: Number(el.dataset.questionId) });
    };

    clickActions['question-edit'] = startQuestionEdit;

    clickActions['toggle-add-point'] = function () {
      var form = rightEl.querySelector('[data-form="add-point"]');
      if (!form) return;
      form.hidden = !form.hidden;
      if (!form.hidden) {
        var input = form.querySelector('input[name="category"]');
        if (input) input.focus();
      }
    };

    clickActions['cancel-add-point'] = function () {
      var form = rightEl.querySelector('[data-form="add-point"]');
      if (form) form.hidden = true;
    };

    clickActions['point-na'] = function (el) {
      if (el.dataset.confirm && !window.confirm(el.dataset.confirm)) return;
      post(base + '/points/' + el.dataset.pointId + '/not-applicable/', { action: 'set' });
    };

    clickActions['point-undo-na'] = function (el) {
      post(base + '/points/' + el.dataset.pointId + '/not-applicable/', { action: 'undo' });
    };

    clickActions['point-delete'] = function (el) {
      if (el.dataset.confirm && !window.confirm(el.dataset.confirm)) return;
      post(base + '/points/' + el.dataset.pointId + '/delete/', {});
    };

    clickActions['answer-remove'] = function (el) {
      post(base + '/points/' + el.dataset.pointId + '/answer/', { action: 'remove' });
    };

    clickActions['proposal-agree'] = function (el) {
      post(base + '/points/' + el.dataset.pointId + '/agree/', { action: 'agree', proposal_id: Number(el.dataset.proposalId) });
    };

    clickActions['proposal-reopen'] = function (el) {
      post(base + '/points/' + el.dataset.pointId + '/agree/', { action: 'reopen', proposal_id: Number(el.dataset.proposalId) });
    };

    clickActions['proposal-remove'] = function (el) {
      post(base + '/points/' + el.dataset.pointId + '/propose/', { action: 'remove', proposal_id: Number(el.dataset.proposalId) });
    };

    clickActions['export-pdf'] = function () { exportPdf(base, null); };

    formHandlers['reanalyze'] = async function (form) {
      var textarea = form.querySelector('textarea');
      var errorEl = form.querySelector('[data-error="request"]');
      var submit = form.querySelector('button[type="submit"]');
      var text = textarea ? textarea.value.trim() : '';
      if (errorEl) errorEl.hidden = true;
      if (text.length < 10) {
        if (errorEl) { errorEl.textContent = 'The request needs at least 10 characters. Your old points are kept.'; errorEl.hidden = false; }
        return;
      }
      if (submit) { submit.disabled = true; submit.textContent = 'Analyzing…'; }
      setSaveState('Analyzing…');
      try {
        var payload = await api(base + '/reanalyze/', { request: text });
        applyPayload(payload);
      } catch (err) {
        if (errorEl) { errorEl.textContent = err.message || 'The analysis failed. Your old points are kept.'; errorEl.hidden = false; }
        setSaveState('All changes saved');
      } finally {
        if (submit) { submit.disabled = false; submit.textContent = 'Reanalyze'; }
      }
    };

    formHandlers['add-question'] = async function (form) {
      var textarea = form.querySelector('textarea');
      var errorEl = form.querySelector('[data-error]');
      var text = textarea ? textarea.value.trim() : '';
      if (errorEl) errorEl.hidden = true;
      if (!text) {
        if (errorEl) { errorEl.textContent = 'Type a question first.'; errorEl.hidden = false; }
        return;
      }
      try {
        var payload = await api(base + '/questions/', { action: 'add', text: text });
        applyPayload(payload);
      } catch (err) {
        if (errorEl) { errorEl.textContent = err.message; errorEl.hidden = false; }
      }
    };

    formHandlers['add-point'] = async function (form) {
      var category = form.querySelector('[name="category"]').value.trim();
      var value = form.querySelector('[name="value"]').value.trim();
      var errorEl = form.querySelector('[data-error]');
      if (errorEl) errorEl.hidden = true;
      if (!category) {
        if (errorEl) { errorEl.textContent = 'Add a point name first.'; errorEl.hidden = false; }
        return;
      }
      try {
        var payload = await api(base + '/points/', { category: category, value: value });
        applyPayload(payload);
      } catch (err) {
        if (errorEl) { errorEl.textContent = err.message; errorEl.hidden = false; }
      }
    };

    formHandlers['edit-point'] = async function (form) {
      var id = form.dataset.pointId;
      var category = form.querySelector('[name="category"]').value.trim();
      var value = form.querySelector('[name="value"]').value.trim();
      var confirmed = form.querySelector('[name="confirmed"]').checked;
      var errorEl = form.querySelector('[data-error]');
      if (errorEl) errorEl.hidden = true;
      if (!category) {
        if (errorEl) { errorEl.textContent = 'Add a point name first.'; errorEl.hidden = false; }
        return;
      }
      try {
        state.expanded.add(String(id));
        var payload = await api(base + '/points/' + id + '/update/', { category: category, value: value, confirmed: confirmed });
        applyPayload(payload);
      } catch (err) {
        if (errorEl) { errorEl.textContent = err.message; errorEl.hidden = false; }
      }
    };

    applyFilter('all');
  }

  // ---------- Editor page ----------
  function initEditor() {
    var briefId = document.body.dataset.briefId;
    var base = '/briefs/' + briefId;
    var container = document.getElementById('editor-sections');
    if (!container) return;
    var dirty = false;

    function setDirty(value) {
      dirty = value;
      $all('[data-save-state]').forEach(function (el) {
        el.textContent = value ? 'Unsaved changes' : 'All changes saved';
        el.classList.toggle('is-dirty', value);
      });
    }

    function autoGrow(el) {
      if (!el || el.tagName !== 'TEXTAREA') return;
      el.style.height = 'auto';
      el.style.height = Math.min(el.scrollHeight + 2, 320) + 'px';
    }

    function initTextareas() {
      $all('textarea[data-item-text]', container).forEach(autoGrow);
    }

    function currentStateName() {
      var chip = $('[data-state-chip]');
      return chip && chip.textContent.trim().toLowerCase() === 'saved' ? 'saved' : 'draft';
    }

    function collectSections() {
      return $all('.editor-section', container).map(function (sec) {
        var custom = sec.dataset.custom === '1';
        var titleInput = sec.querySelector('[data-field="title"]');
        var heading = sec.querySelector('.editor-section-title');
        var title = custom
          ? (titleInput ? titleInput.value.trim() : '')
          : (heading ? heading.textContent.trim() : '');
        var items = $all('[data-item]', sec).map(function (row) {
          var textEl = row.querySelector('[data-item-text]');
          var doneEl = row.querySelector('[data-item-done]');
          return {
            text: textEl ? textEl.value : '',
            done_when: doneEl ? doneEl.value : ''
          };
        });
        return { key: sec.dataset.sectionKey, title: title, items: items };
      });
    }

    function buildSectionHTML(key) {
      return '' +
        '<section class="card editor-section" data-section-key="' + key + '" data-custom="1" data-edited="1">' +
          '<div class="editor-section-head">' +
            '<label class="sr-only" for="section-title-' + key + '">Section title</label>' +
            '<input class="section-title-input" id="section-title-' + key + '" data-field="title" value="New section" maxlength="120">' +
            '<button class="icon-btn danger" type="button" data-action="remove-section" aria-label="Remove section" title="Remove section"><i data-lucide="trash-2"></i></button>' +
          '</div>' +
          '<div class="section-items" data-items></div>' +
          '<p class="section-empty" data-empty><i data-lucide="circle-dashed"></i> To be confirmed.</p>' +
          '<button class="btn btn-soft btn-xs" type="button" data-action="add-item"><i data-lucide="plus"></i> Add item</button>' +
        '</section>';
    }

    function buildItemRow(sectionKey, sectionTitle) {
      var row = document.createElement('div');
      row.className = 'item-row';
      row.dataset.item = '';
      var text = document.createElement('textarea');
      text.className = 'form-control form-control-sm';
      text.rows = 1;
      text.dataset.itemText = '';
      text.maxLength = 4000;
      text.setAttribute('aria-label', sectionTitle || 'Item');

      if (sectionKey === 'deliverables') {
        row.classList.add('deliverable-row');
        text.placeholder = 'Deliverable';
        var doneWrap = document.createElement('div');
        doneWrap.className = 'done-when';
        var label = document.createElement('label');
        label.textContent = 'Done when';
        var done = document.createElement('input');
        done.className = 'form-control form-control-sm';
        done.dataset.itemDone = '';
        done.placeholder = 'To be confirmed';
        done.maxLength = 500;
        done.setAttribute('aria-label', 'Done when');
        doneWrap.appendChild(label);
        doneWrap.appendChild(done);
        row.appendChild(text);
        row.appendChild(doneWrap);
        row.appendChild(iconButton('remove-item', 'Remove deliverable', 'x'));
      } else {
        text.placeholder = sectionTitle || 'Item';
        row.appendChild(text);
        row.appendChild(iconButton('remove-item', 'Remove item', 'x'));
      }
      return row;
    }

    function sectionTitleOf(sec) {
      var heading = sec.querySelector('.editor-section-title');
      if (heading) return heading.textContent.trim();
      var input = sec.querySelector('[data-field="title"]');
      return input ? input.value.trim() : 'Item';
    }

    container.addEventListener('input', function (event) {
      var target = event.target;
      if (target.matches('textarea[data-item-text]')) autoGrow(target);
      var sec = target.closest('.editor-section');
      if (sec) {
        var flag = sec.querySelector('[data-edited-flag]');
        if (flag) flag.hidden = false;
      }
      setDirty(true);
    });

    async function saveBrief(stateName, silent) {
      var desired = stateName === 'keep' ? currentStateName() : stateName;
      var payload = { sections: collectSections(), state: desired };
      try {
        var result = await api(base + '/save/', payload);
        setDirty(false);
        $all('[data-state-chip]').forEach(function (el) {
          el.textContent = result.state;
          el.className = 'chip chip-' + desired;
        });
        if (!silent) toast('Saved', 'success');
        return true;
      } catch (err) {
        toast(err.message || 'Could not save. Try again.', 'error');
        return false;
      }
    }

    function buildBriefText() {
      var pageTitle = $('.editor-head .page-title');
      var lines = [pageTitle ? pageTitle.textContent.trim() : 'Brief', ''];
      collectSections().forEach(function (sec) {
        lines.push((sec.title || 'Section').toUpperCase());
        var items = sec.items.filter(function (item) {
          return (item.text || '').trim() || (item.done_when || '').trim();
        });
        if (!items.length) {
          lines.push('To be confirmed');
          lines.push('');
          return;
        }
        if (sec.key === 'deliverables') {
          items.forEach(function (item) {
            lines.push('[ ] ' + (item.text || '').trim());
            lines.push('    Done when: ' + ((item.done_when || '').trim() || 'To be confirmed'));
          });
        } else if (sec.key === 'outstanding_questions') {
          items.forEach(function (item, index) { lines.push((index + 1) + '. ' + (item.text || '').trim()); });
        } else {
          items.forEach(function (item) { lines.push('- ' + (item.text || '').trim()); });
        }
        lines.push('');
      });
      return lines.join('\n').replace(/\n{3,}/g, '\n\n').trim() + '\n';
    }

    clickActions['save-brief'] = function () { saveBrief('saved', false); };

    clickActions['copy-brief'] = function () { copyToClipboard(buildBriefText(), 'Copied'); };

    clickActions['export-pdf'] = function () { exportPdf(base, collectSections()); };

    clickActions['add-item'] = function (el) {
      var sec = el.closest('.editor-section');
      if (!sec) return;
      var items = sec.querySelector('[data-items]');
      var row = buildItemRow(sec.dataset.sectionKey, sectionTitleOf(sec));
      items.appendChild(row);
      var empty = sec.querySelector('[data-empty]');
      if (empty) empty.hidden = true;
      refreshIcons();
      var input = row.querySelector('[data-item-text]');
      if (input) { input.focus(); autoGrow(input); }
      setDirty(true);
    };

    clickActions['remove-item'] = function (el) {
      var row = el.closest('[data-item]');
      var sec = el.closest('.editor-section');
      if (!row || !sec) return;
      row.remove();
      var empty = sec.querySelector('[data-empty]');
      if (empty) empty.hidden = $all('[data-item]', sec).length > 0;
      setDirty(true);
    };

    clickActions['remove-section'] = function (el) {
      var sec = el.closest('.editor-section');
      if (!sec || sec.dataset.custom !== '1') return;
      if (!window.confirm('Remove this section and its items?')) return;
      sec.remove();
      setDirty(true);
    };

    clickActions['add-section'] = function () {
      var key = 'custom_' + Math.random().toString(36).slice(2, 10);
      var holder = document.createElement('div');
      holder.innerHTML = buildSectionHTML(key);
      var sec = holder.firstElementChild;
      container.appendChild(sec);
      var items = sec.querySelector('[data-items]');
      var row = buildItemRow(key, 'New section');
      items.appendChild(row);
      var empty = sec.querySelector('[data-empty]');
      if (empty) empty.hidden = true;
      refreshIcons();
      setDirty(true);
      var title = sec.querySelector('[data-field="title"]');
      if (title) { title.focus(); title.select(); }
    };

    clickActions['use-latest'] = async function (el) {
      var key = el.dataset.key;
      var saved = await saveBrief('keep', true);
      if (!saved) return;
      try {
        var result = await api(base + '/save/', { action: 'use_latest', key: key });
        var sec = container.querySelector('.editor-section[data-section-key="' + key + '"]');
        if (sec && result.section_html) {
          var holder = document.createElement('div');
          holder.innerHTML = result.section_html;
          sec.replaceWith(holder.firstElementChild);
        }
        refreshIcons();
        initTextareas();
        setDirty(false);
        toast(result.message || 'Section updated from the review', 'success');
      } catch (err) {
        toast(err.message || 'Could not update the section.', 'error');
      }
    };

    window.addEventListener('beforeunload', function (event) {
      if (!dirty) return;
      event.preventDefault();
      event.returnValue = '';
    });

    initTextareas();
  }

  // ---------- Clarify page ----------
  function initClarify() {
    var form = document.getElementById('clarify-form');
    if (!form) return;
    var choiceInputs = $all('input[name="choice"]', form);
    var answerArea = form.querySelector('textarea[name="answer_text"]');
    var modeInputs = $all('input[name="mode"]', form);

    choiceInputs.forEach(function (input) {
      input.addEventListener('change', function () {
        if (input.checked && answerArea) answerArea.value = '';
      });
    });
    if (answerArea) {
      answerArea.addEventListener('input', function () {
        if (answerArea.value.trim()) {
          choiceInputs.forEach(function (input) { input.checked = false; });
        }
      });
    }

    form.addEventListener('submit', function (event) {
      var text = answerArea ? answerArea.value.trim() : '';
      var choice = choiceInputs.find(function (input) { return input.checked; });
      var mode = modeInputs.find(function (input) { return input.checked; });
      if (!text && !choice) {
        event.preventDefault();
        toast('Choose a card or type your own answer.', 'error');
        if (answerArea) answerArea.focus();
        return;
      }
      if (!mode) {
        event.preventDefault();
        toast('Tell us who gave this answer: the client or your suggestion.', 'error');
        if (modeInputs[0]) modeInputs[0].focus();
        return;
      }
      var button = form.querySelector('button[type="submit"]');
      if (button) {
        if (button.disabled) { event.preventDefault(); return; }
        button.disabled = true;
        button.textContent = 'Saving…';
      }
    });

    formHandlers['add-link'] = async function (linkForm) {
      var url = linkForm.querySelector('[name="url"]').value.trim();
      var note = linkForm.querySelector('[name="note"]').value.trim();
      var errorEl = linkForm.querySelector('[data-error]');
      if (errorEl) errorEl.hidden = true;
      if (!/^https?:\/\/[^\s.]+\.[^\s]+/i.test(url)) {
        if (errorEl) { errorEl.textContent = 'Add a full link that starts with http:// or https://.'; errorEl.hidden = false; }
        return;
      }
      try {
        var payload = await api('/briefs/' + linkForm.dataset.briefId + '/links/', {
          url: url, note: note, point_id: linkForm.dataset.pointId, from: 'clarify'
        });
        var linksBox = document.getElementById('clarify-links');
        if (linksBox && typeof payload.html === 'string') {
          linksBox.innerHTML = payload.html;
          refreshIcons();
        }
        linkForm.reset();
        toast(payload.message || 'Reference link added', 'success');
      } catch (err) {
        if (errorEl) { errorEl.textContent = err.message; errorEl.hidden = false; }
      }
    };
  }

  // ---------- New brief page ----------
  function initNewBrief() {
    var form = document.getElementById('brief-form');
    if (!form) return;
    var textarea = document.getElementById('id_request_text');
    var counter = document.getElementById('request-counter');

    function updateCounter() {
      if (!textarea || !counter) return;
      var length = textarea.value.trim().length;
      counter.textContent = length.toLocaleString('en-US') + ' / 5,000';
      counter.classList.toggle('is-over', length > 5000);
    }
    if (textarea) textarea.addEventListener('input', updateCounter);
    updateCounter();

    var submitted = false;
    form.addEventListener('submit', function (event) {
      if (submitted) { event.preventDefault(); return; }
      var text = textarea ? textarea.value.trim() : '';
      if (text.length < 10) {
        event.preventDefault();
        toast('Paste the client request. It needs at least 10 characters.', 'error');
        if (textarea) textarea.focus();
        return;
      }
      if (text.length > 5000) {
        event.preventDefault();
        toast('The request is too long. Keep it under 5,000 characters.', 'error');
        if (textarea) textarea.focus();
        return;
      }
      submitted = true;
      var button = document.getElementById('analyze-btn');
      if (button) {
        button.disabled = true;
        button.classList.add('is-loading');
        button.innerHTML = '<span class="spinner-border spinner-border-sm" aria-hidden="true"></span> Analyzing…';
      }
    });

    clickActions['try-example'] = function (el) {
      var sample = el.dataset.sample || '';
      if (!sample || !textarea) return;
      if (textarea.value.trim() && textarea.value.trim() !== sample) {
        if (!window.confirm('Replace the text you typed with the example?')) return;
      }
      textarea.value = sample;
      updateCounter();
      textarea.focus();
      toast('Example added', 'success');
    };

    clickActions['retry-analysis'] = function () {
      var panel = document.getElementById('incomplete-panel');
      if (panel) panel.hidden = true;
      submitted = false;
      form.requestSubmit();
    };

    clickActions['add-link-row'] = function () {
      var rows = document.getElementById('link-rows');
      if (!rows) return;
      var max = Number(rows.dataset.maxLinks || 5);
      if (rows.querySelectorAll('[data-link-row]').length >= max) {
        toast('You can add up to ' + max + ' reference links.');
        return;
      }
      var row = document.createElement('div');
      row.className = 'link-row';
      row.dataset.linkRow = '';
      var url = document.createElement('input');
      url.className = 'form-control form-control-sm';
      url.type = 'url';
      url.name = 'link_url';
      url.placeholder = 'https://example.com/inspo';
      url.maxLength = 500;
      url.setAttribute('aria-label', 'Reference link');
      var note = document.createElement('input');
      note.className = 'form-control form-control-sm';
      note.type = 'text';
      note.name = 'link_note';
      note.placeholder = 'Short note: what do you like about it?';
      note.maxLength = 240;
      note.setAttribute('aria-label', 'Short note');
      row.appendChild(url);
      row.appendChild(note);
      row.appendChild(iconButton('remove-link-row', 'Remove link', 'x'));
      rows.appendChild(row);
      refreshIcons();
      url.focus();
    };

    clickActions['remove-link-row'] = function (el) {
      var rows = document.getElementById('link-rows');
      if (!rows) return;
      var row = el.closest('[data-link-row]');
      var all = rows.querySelectorAll('[data-link-row]');
      if (all.length <= 1 && row) {
        $all('input', row).forEach(function (input) { input.value = ''; });
        return;
      }
      if (row) row.remove();
    };

    clickActions['cancel-new'] = function (el, event) {
      var text = textarea ? textarea.value.trim() : '';
      if (text && !window.confirm('Discard this request? Your typed text will be lost.')) {
        event.preventDefault();
        return;
      }
      event.preventDefault();
      window.location.href = el.getAttribute('href') || '/dashboard/';
    };
  }

  // ---------- My briefs page ----------
  function initMyBriefs() {
    var dialog = document.getElementById('rename-dialog');
    var dialogForm = dialog ? dialog.querySelector('form') : null;
    var input = document.getElementById('rename-input');
    var renameTarget = null;

    clickActions['rename-brief'] = function (el) {
      renameTarget = { id: el.dataset.briefId, row: el.closest('[data-brief-row]') };
      if (!dialog) return;
      if (input) input.value = el.dataset.title || '';
      var errorEl = dialogForm ? dialogForm.querySelector('[data-error]') : null;
      if (errorEl) errorEl.hidden = true;
      if (typeof dialog.showModal === 'function') {
        dialog.showModal();
      } else {
        dialog.setAttribute('open', '');
      }
      if (input) { input.focus(); input.select(); }
    };

    clickActions['dialog-close'] = function () {
      if (!dialog) return;
      if (typeof dialog.close === 'function') { dialog.close(); } else { dialog.removeAttribute('open'); }
    };

    if (dialogForm) {
      dialogForm.addEventListener('submit', async function (event) {
        event.preventDefault();
        if (!renameTarget) return;
        var title = input ? input.value.trim() : '';
        var errorEl = dialogForm.querySelector('[data-error]');
        if (errorEl) errorEl.hidden = true;
        if (!title) {
          if (errorEl) { errorEl.textContent = 'Type a title first.'; errorEl.hidden = false; }
          return;
        }
        try {
          var payload = await api('/briefs/' + renameTarget.id + '/rename/', { title: title });
          var row = renameTarget.row;
          if (row) {
            var titleEl = row.querySelector('.brief-row-title');
            if (titleEl) titleEl.textContent = payload.title;
            var button = row.querySelector('[data-action="rename-brief"]');
            if (button) button.dataset.title = payload.title;
          }
          clickActions['dialog-close']();
          toast('Brief renamed', 'success');
        } catch (err) {
          if (errorEl) { errorEl.textContent = err.message || 'Could not rename the brief.'; errorEl.hidden = false; }
        }
      });
    }

    clickActions['duplicate-brief'] = async function (el) {
      el.disabled = true;
      try {
        var payload = await api('/briefs/' + el.dataset.briefId + '/duplicate/', {});
        flash(payload.message || 'Brief duplicated');
        if (payload.redirect) { window.location.href = payload.redirect; return; }
        el.disabled = false;
      } catch (err) {
        toast(err.message || 'Could not duplicate the brief.', 'error');
        el.disabled = false;
      }
    };

    clickActions['delete-brief'] = async function (el) {
      if (el.dataset.confirm && !window.confirm(el.dataset.confirm)) return;
      el.disabled = true;
      try {
        var payload = await api('/briefs/' + el.dataset.briefId + '/delete/', {});
        flash('Deleted');
        if (payload.redirect) { window.location.href = payload.redirect; return; }
        el.disabled = false;
      } catch (err) {
        toast(err.message || 'Could not delete the brief.', 'error');
        el.disabled = false;
      }
    };
  }

  // ---------- Dashboard hero ----------
  function initDashboardHero() {
    var card = document.querySelector('.hero-card');
    if (!card || prefersReducedMotion()) return;
    var santa = card.querySelector('[data-hero-santa]');
    var santaSvg = santa ? santa.querySelector('svg') : null;
    var canvas = card.querySelector('.hero-snow');
    var pupils = santa ? $all('.santa-pupil', santa) : [];
    var ctx = canvas && canvas.getContext ? canvas.getContext('2d') : null;
    var flakes = [];
    var cw = 0, ch = 0, dpr = 1;
    var pointer = null;
    var last = 0;

    function makeFlake(fromTop) {
      return {
        x: Math.random() * cw,
        y: fromTop ? Math.random() * ch : -6 - Math.random() * 14,
        r: 0.7 + Math.random() * 1.4,
        vy: 9 + Math.random() * 18,
        sway: 5 + Math.random() * 9,
        phase: Math.random() * Math.PI * 2,
        alpha: 0.22 + Math.random() * 0.42
      };
    }

    function sizeSnow() {
      var rect = card.getBoundingClientRect();
      cw = Math.max(1, Math.round(rect.width));
      ch = Math.max(1, Math.round(rect.height));
      if (ctx) {
        dpr = Math.min(window.devicePixelRatio || 1, 2);
        canvas.width = Math.round(cw * dpr);
        canvas.height = Math.round(ch * dpr);
        var count = Math.max(12, Math.min(30, Math.round(cw / 48)));
        if (!flakes.length) {
          for (var i = 0; i < count; i++) flakes.push(makeFlake(true));
        }
      }
      flakes.forEach(function (f) { if (f.x > cw) f.x = Math.random() * cw; });
    }

    document.addEventListener('pointermove', function (event) {
      pointer = { x: event.clientX, y: event.clientY };
    });
    document.addEventListener('mouseleave', function () { pointer = null; });
    window.addEventListener('blur', function () { pointer = null; });

    sizeSnow();
    window.addEventListener('resize', sizeSnow);

    function tick(now) {
      var dt = last ? Math.min(0.05, (now - last) / 1000) : 0;
      last = now;
      if (ctx) {
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        ctx.clearRect(0, 0, cw, ch);
        ctx.fillStyle = '#FFFFFF';
        for (var i = 0; i < flakes.length; i++) {
          var f = flakes[i];
          f.y += f.vy * dt;
          f.phase += dt;
          if (f.y - f.r > ch) {
            var next = makeFlake(false);
            next.x = Math.random() * cw;
            flakes[i] = next;
            f = next;
          }
          ctx.globalAlpha = f.alpha;
          ctx.beginPath();
          ctx.arc(f.x + Math.sin(f.phase) * f.sway, f.y, f.r, 0, Math.PI * 2);
          ctx.fill();
        }
        ctx.globalAlpha = 1;
      }
      if (pupils.length && santaSvg) {
        var ox = 0, oy = 0;
        if (pointer) {
          var rect = santaSvg.getBoundingClientRect();
          var dx = pointer.x - (rect.left + rect.width * 0.5);
          var dy = pointer.y - (rect.top + rect.height * (43 / 112));
          var dist = Math.sqrt(dx * dx + dy * dy) || 1;
          var offset = Math.min(2.8, dist / 24);
          ox = (dx / dist) * offset;
          oy = (dy / dist) * offset;
        }
        var tf = 'translate(' + ox.toFixed(2) + 'px,' + oy.toFixed(2) + 'px)';
        for (var p = 0; p < pupils.length; p++) pupils[p].style.transform = tf;
      }
      window.requestAnimationFrame(tick);
    }
    window.requestAnimationFrame(tick);
  }

  // ---------- Global listeners ----------
  document.addEventListener('click', function (event) {
    var el = event.target.closest('[data-action]');
    if (!el) return;
    var handler = clickActions[el.dataset.action];
    if (handler) handler(el, event);
  });

  document.addEventListener('submit', function (event) {
    var form = event.target.closest('form[data-form]');
    if (!form) return;
    var handler = formHandlers[form.dataset.form];
    if (handler) {
      event.preventDefault();
      handler(form, event);
    }
  });

  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape') {
      var modal = document.getElementById('copy-fallback');
      if (modal && !modal.hidden) closeCopyFallback();
    }
  });

  // ---------- Boot ----------
  document.addEventListener('DOMContentLoaded', function () {
    refreshIcons();
    initDrawer();
    var page = document.body.dataset.page;
    if (page === 'review') initReview();
    if (page === 'editor') initEditor();
    if (page === 'clarify') initClarify();
    if (page === 'new-brief') initNewBrief();
    if (page === 'my-briefs') initMyBriefs();
    if (page === 'dashboard') initDashboardHero();
    consumeFlash();
  });
})();
