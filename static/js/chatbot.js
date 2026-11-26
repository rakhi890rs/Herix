/* =========================================================
   Heritage Assistant chatbot window (plain JavaScript)
   Sends the question to Django (POST /chatbot/, protected by CSRF)
   and shows the answer that the server builds from the database.
   ========================================================= */
(function () {
    'use strict';

    var STORAGE_KEY = 'heritage-chat-history';
    var WELCOME = 'Namaste! I am the Heritage Assistant, your Indian culture guide. ' +
        'Ask me about states, monuments, festivals, food, dance or art.';

    function el(tag, className, text) {
        var node = document.createElement(tag);
        if (className) node.className = className;
        if (text !== undefined && text !== null) node.textContent = text;
        return node;
    }

    document.addEventListener('DOMContentLoaded', function () {
        var widget = document.getElementById('chatbot');
        if (!widget) return;
        var toggle = document.getElementById('chatbot-toggle');
        var windowBox = document.getElementById('chatbot-window');
        var closeButton = document.getElementById('chatbot-close');
        var clearButton = document.getElementById('chatbot-clear');
        var form = document.getElementById('chatbot-form');
        var input = document.getElementById('chatbot-input');
        var sendButton = form.querySelector('button[type="submit"]');
        var list = document.getElementById('chatbot-messages');
        var endpoint = widget.getAttribute('data-endpoint');
        var csrfInput = widget.querySelector('input[name="csrfmiddlewaretoken"]');
        var suggestions = JSON.parse(widget.getAttribute('data-suggestions') || '[]');
        var history = [];
        var busy = false;

        /* ----- remembering the conversation while the tab is open ----- */
        function save() {
            try { window.sessionStorage.setItem(STORAGE_KEY, JSON.stringify(history.slice(-40))); } catch (e) { /* storage may be blocked */ }
        }
        function load() {
            try { return JSON.parse(window.sessionStorage.getItem(STORAGE_KEY) || '[]'); } catch (e) { return []; }
        }

        /* ----- drawing messages ----- */
        function scrollDown() { list.scrollTop = list.scrollHeight; }

        function addMessage(entry, remember) {
            var bubble = el('div', 'chat-msg ' + entry.from, entry.text);
            if (entry.links && entry.links.length) {
                var links = el('div', 'chat-links');
                entry.links.forEach(function (link) {
                    var a = el('a', null, link.label);
                    a.href = link.url;
                    links.appendChild(a);
                });
                bubble.appendChild(links);
            }
            list.appendChild(bubble);
            if (entry.suggestions && entry.suggestions.length) addSuggestions(entry.suggestions);
            if (remember !== false) { history.push(entry); save(); }
            scrollDown();
        }

        function addSuggestions(items) {
            list.querySelectorAll('.chat-suggestions').forEach(function (old) { old.remove(); });
            var wrap = el('div', 'chat-suggestions');
            items.forEach(function (question) {
                var button = el('button', null, question);
                button.type = 'button';
                button.addEventListener('click', function () { ask(question); });
                wrap.appendChild(button);
            });
            list.appendChild(wrap);
        }

        function showTyping() {
            var bubble = el('div', 'chat-msg bot typing-bubble');
            var dots = el('span', 'typing');
            dots.setAttribute('aria-label', 'Heritage Assistant is typing');
            dots.appendChild(el('span')); dots.appendChild(el('span')); dots.appendChild(el('span'));
            bubble.appendChild(dots);
            list.appendChild(bubble);
            scrollDown();
            return bubble;
        }

        function welcome() {
            addMessage({ from: 'bot', text: WELCOME, suggestions: suggestions });
        }

        /* ----- talking to Django ----- */
        function ask(question) {
            question = (question || '').trim();
            if (!question || busy) return;
            busy = true;
            sendButton.disabled = true;
            list.querySelectorAll('.chat-suggestions').forEach(function (old) { old.remove(); });
            addMessage({ from: 'user', text: question });
            input.value = '';
            var typing = showTyping();
            var started = Date.now();

            fetch(endpoint, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': csrfInput ? csrfInput.value : '',
                    'Accept': 'application/json'
                },
                credentials: 'same-origin',
                body: JSON.stringify({ message: question })
            })
                .then(function (response) {
                    if (!response.ok) throw new Error('Server error ' + response.status);
                    return response.json();
                })
                .then(function (data) {
                    // keep the typing dots visible for a moment so the reply feels natural
                    var wait = Math.max(0, 450 - (Date.now() - started));
                    return new Promise(function (resolve) { window.setTimeout(function () { resolve(data); }, wait); });
                })
                .then(function (data) {
                    typing.remove();
                    addMessage({ from: 'bot', text: data.reply, links: data.links || [], suggestions: data.suggestions || [] });
                })
                .catch(function () {
                    typing.remove();
                    addMessage({ from: 'bot', text: 'Sorry, I could not reach the server. Please check that the website is running and try again.' });
                })
                .then(function () {
                    busy = false;
                    sendButton.disabled = false;
                    input.focus();
                });
        }

        /* ----- opening and closing ----- */
        function open() {
            document.body.classList.add('chatbot-open');
            windowBox.setAttribute('aria-hidden', 'false');
            toggle.setAttribute('aria-expanded', 'true');
            if (!list.children.length) welcome();
            window.setTimeout(function () { input.focus(); }, 150);
        }
        function close() {
            document.body.classList.remove('chatbot-open');
            windowBox.setAttribute('aria-hidden', 'true');
            toggle.setAttribute('aria-expanded', 'false');
            toggle.focus();
        }

        toggle.addEventListener('click', function () {
            if (document.body.classList.contains('chatbot-open')) close(); else open();
        });
        closeButton.addEventListener('click', close);
        document.addEventListener('keydown', function (event) {
            if (event.key === 'Escape' && document.body.classList.contains('chatbot-open')) close();
        });
        clearButton.addEventListener('click', function () {
            history = [];
            save();
            list.innerHTML = '';
            welcome();
            input.focus();
        });
        form.addEventListener('submit', function (event) {
            event.preventDefault();            // Enter key or Send button
            ask(input.value);
        });

        // restore an earlier conversation from this browser tab
        load().forEach(function (entry) { addMessage(entry, false); history.push(entry); });
        if (history.length) {
            list.querySelectorAll('.chat-suggestions').forEach(function (old, index, all) {
                if (index < all.length - 1) old.remove();
            });
        }
    });
})();
