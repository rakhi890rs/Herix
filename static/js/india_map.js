/* =========================================================
   Interactive India map (plain JavaScript)
   - hover highlight + tooltip, click / Enter to select
   - search box, reset button, list of all 36 states and UTs
   - loads the selected state's details from Django:  /api/states/<slug>/
   Everything shown in the panel comes from the database.
   ========================================================= */
(function () {
    'use strict';

    function el(tag, className, text) {
        var node = document.createElement(tag);
        if (className) node.className = className;
        if (text !== undefined && text !== null) node.textContent = text;
        return node;
    }

    function initMap(root) {
        var apiTemplate = root.getAttribute('data-api');           // e.g. /api/states/__slug__/
        var panel = root.querySelector('[data-map-panel]');
        var search = root.querySelector('[data-map-search]');
        var resetButton = root.querySelector('[data-map-reset]');
        var tooltip = root.querySelector('.map-tooltip');
        var canvas = root.querySelector('.map-canvas');
        var shapes = root.querySelectorAll('.map-state, .map-marker');
        var picks = root.querySelectorAll('.state-pick');
        var emptyPanel = panel ? panel.innerHTML : '';
        var cache = {};
        var current = null;
        var requestId = 0;

        /* ----- highlighting ----- */
        function highlight(slug) {
            root.querySelectorAll('.is-selected').forEach(function (node) {
                node.classList.remove('is-selected');
                node.setAttribute('aria-pressed', 'false');
            });
            if (!slug) return;
            root.querySelectorAll('[data-slug="' + slug + '"]').forEach(function (node) {
                node.classList.add('is-selected');
                node.setAttribute('aria-pressed', 'true');
                // bring the selected shape to the front so its outline is not hidden
                if (node.classList.contains('map-state') && node.parentNode) node.parentNode.appendChild(node);
            });
        }

        /* ----- information panel ----- */
        function listSection(title, items, chipClass) {
            if (!items || !items.length) return null;
            var section = el('div', 'panel-section');
            section.appendChild(el('h6', null, title));
            var wrap = el('div');
            items.forEach(function (item) { wrap.appendChild(el('span', 'chip ' + (chipClass || ''), item)); });
            section.appendChild(wrap);
            return section;
        }
        function textSection(title, text) {
            if (!text) return null;
            var section = el('div', 'panel-section');
            section.appendChild(el('h6', null, title));
            section.appendChild(el('p', null, text));
            return section;
        }
        function linkSection(title, records) {
            if (!records || !records.length) return null;
            var section = el('div', 'panel-section');
            section.appendChild(el('h6', null, title));
            var wrap = el('div');
            records.forEach(function (record) {
                var link = el('a', 'chip', record.name);
                link.href = record.url;
                wrap.appendChild(link);
            });
            section.appendChild(wrap);
            return section;
        }

        function render(data) {
            var content = el('div', 'panel-content');
            content.setAttribute('aria-live', 'polite');

            var hero = el('div', 'panel-hero');
            var img = el('img');
            img.src = data.image;
            img.alt = data.name;
            img.loading = 'lazy';
            hero.appendChild(img);
            var title = el('div', 'panel-title');
            title.appendChild(el('span', 'badge ' + (data.type === 'State' ? 'badge-gold' : 'badge-saffron'), data.type));
            title.appendChild(el('h3', null, data.name));
            hero.appendChild(title);
            content.appendChild(hero);
            if (data.image_credit) content.appendChild(el('small', 'photo-credit mb-2', data.image_credit));

            var facts = el('div', 'panel-facts');
            [['Capital', data.capital], ['Region', data.region]].forEach(function (pair) {
                if (!pair[1]) return;
                var fact = el('div', 'panel-fact');
                fact.appendChild(el('strong', null, pair[0]));
                fact.appendChild(document.createTextNode(pair[1]));
                facts.appendChild(fact);
            });
            content.appendChild(facts);

            [
                textSection('Geographical location', data.location),
                textSection('Introduction & history', data.history || data.description),
                textSection('Cultural identity', data.culture),
                listSection('Famous festivals', data.festivals, 'chip-maroon'),
                listSection('Traditional food', data.food, 'chip-saffron'),
                listSection('Famous places & monuments', data.attractions),
                listSection('Dance forms', data.dance, 'chip-maroon'),
                listSection('Art & handicrafts', data.art, 'chip-saffron'),
                linkSection('Read more on this site', [].concat(
                    data.records.monuments, data.records.festivals, data.records.culture, data.records.foods
                ))
            ].forEach(function (section) { if (section) content.appendChild(section); });

            if (data.photos && data.photos.length) {
                var photoSection = el('div', 'panel-section');
                photoSection.appendChild(el('h6', null, 'Photographs'));
                var grid = el('div', 'panel-photos');
                data.photos.forEach(function (photo) {
                    var link = el('a');
                    link.href = photo.link;
                    link.title = photo.title + (photo.credit ? ' - ' + photo.credit : '');
                    var thumb = el('img');
                    thumb.src = photo.url;
                    thumb.alt = photo.title;
                    thumb.loading = 'lazy';
                    link.appendChild(thumb);
                    grid.appendChild(link);
                });
                photoSection.appendChild(grid);
                content.appendChild(photoSection);
            }

            var explore = el('a', 'btn btn-saffron w-100 mt-2', 'Explore ' + data.name + ' →');
            explore.href = data.url;
            content.appendChild(explore);

            panel.innerHTML = '';
            panel.appendChild(content);
        }

        function showMessage(text) {
            panel.innerHTML = '';
            var box = el('div', 'panel-empty');
            box.appendChild(el('span', 'big-icon', '⚠'));
            box.appendChild(el('p', null, text));
            panel.appendChild(box);
        }

        function showLoading() {
            if (panel.querySelector('.panel-loading')) return;
            var overlay = el('div', 'panel-loading');
            overlay.appendChild(el('span', 'loader'));
            panel.appendChild(overlay);
        }

        /* ----- selecting a state ----- */
        function select(slug, options) {
            options = options || {};
            if (!slug) return;
            current = slug;
            highlight(slug);
            if (!panel) return;
            var thisRequest = ++requestId;
            function done(data) {
                if (thisRequest !== requestId) return;      // a newer click happened meanwhile
                render(data);
                if (!options.silent && window.innerWidth < 992) {
                    panel.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }
            }
            if (cache[slug]) { done(cache[slug]); }
            else {
                showLoading();
                fetch(apiTemplate.replace('__slug__', encodeURIComponent(slug)), { headers: { 'Accept': 'application/json' } })
                    .then(function (response) {
                        return response.json().then(function (data) {
                            if (!response.ok) throw new Error(data.error || 'Could not load this state.');
                            return data;
                        });
                    })
                    .then(function (data) { cache[slug] = data; done(data); })
                    .catch(function (error) {
                        if (thisRequest === requestId) showMessage(error.message || 'Could not load this state.');
                    });
            }
            if (window.history && window.history.replaceState) {
                window.history.replaceState(null, '', '#state=' + slug);
            }
        }

        function reset() {
            current = null;
            requestId++;
            highlight(null);
            if (panel) panel.innerHTML = emptyPanel;
            if (search) { search.value = ''; filterList(''); }
            if (window.history && window.history.replaceState) {
                window.history.replaceState(null, '', window.location.pathname + window.location.search);
            }
        }

        /* ----- search box filters the list ----- */
        function filterList(term) {
            term = term.trim().toLowerCase();
            var first = null;
            picks.forEach(function (button) {
                var match = !term || button.textContent.toLowerCase().indexOf(term) !== -1;
                button.hidden = !match;
                if (match && !first) first = button;
            });
            return first;
        }

        /* ----- events ----- */
        shapes.forEach(function (shape) {
            var slug = shape.getAttribute('data-slug');
            shape.setAttribute('aria-pressed', 'false');
            shape.addEventListener('click', function () { select(slug); });
            shape.addEventListener('keydown', function (event) {
                if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); select(slug); }
            });
            if (tooltip && canvas) {
                shape.addEventListener('mousemove', function (event) {
                    var box = canvas.getBoundingClientRect();
                    tooltip.textContent = shape.getAttribute('data-name');
                    tooltip.style.left = (event.clientX - box.left) + 'px';
                    tooltip.style.top = (event.clientY - box.top) + 'px';
                    tooltip.classList.add('show');
                });
                shape.addEventListener('mouseleave', function () { tooltip.classList.remove('show'); });
            }
        });
        picks.forEach(function (button) {
            button.addEventListener('click', function () { select(button.getAttribute('data-slug')); });
        });
        if (search) {
            search.addEventListener('input', function () { filterList(search.value); });
            search.addEventListener('keydown', function (event) {
                if (event.key === 'Enter') {
                    event.preventDefault();
                    var first = filterList(search.value);
                    if (first) select(first.getAttribute('data-slug'));
                }
            });
        }
        if (resetButton) resetButton.addEventListener('click', reset);

        // open a state from the address bar, e.g. /map/#state=kerala
        function fromHash(silent) {
            var match = /state=([a-z0-9-]+)/.exec(window.location.hash);
            if (match && match[1] !== current) select(match[1], { silent: silent });
        }
        fromHash(true);
        window.addEventListener('hashchange', function () { fromHash(false); });

        root.indianMap = { select: select, reset: reset, current: function () { return current; } };
    }

    document.addEventListener('DOMContentLoaded', function () {
        document.querySelectorAll('[data-india-map]').forEach(initMap);
    });
})();
