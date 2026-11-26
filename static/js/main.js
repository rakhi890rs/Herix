/* =========================================================
   Bharat Heritage Hub - site-wide interactions (plain JavaScript)
   - scroll reveal animations (Intersection Observer)
   - animated statistic counters
   - smooth page transitions
   - navbar shadow on scroll, back-to-top button
   - image fade-in when loaded
   All animations are skipped if the visitor prefers reduced motion.
   ========================================================= */
(function () {
    'use strict';

    var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    document.documentElement.classList.remove('no-js');

    /* ---------- 1. Scroll reveal ---------- */
    function setupReveal() {
        var items = document.querySelectorAll('.reveal');
        if (reduceMotion || !('IntersectionObserver' in window)) {
            items.forEach(function (el) { el.classList.add('is-visible'); });
            return;
        }
        // small stagger for cards that sit in the same row
        items.forEach(function (el) {
            if (el.style.getPropertyValue('--delay')) return;
            var siblings = el.parentElement ? Array.prototype.filter.call(el.parentElement.children, function (c) {
                return c.classList.contains('reveal');
            }) : [];
            var index = siblings.indexOf(el);
            if (index > 0) el.style.setProperty('--delay', Math.min(index % 4, 3) * 0.08 + 's');
        });
        var observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    entry.target.classList.add('is-visible');
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
        items.forEach(function (el) { observer.observe(el); });
    }

    /* ---------- 2. Animated counters ---------- */
    function animateCounter(el) {
        var target = parseInt(el.getAttribute('data-count'), 10) || 0;
        if (reduceMotion || target === 0) { el.textContent = target; return; }
        var duration = 1400, start = null;
        function step(time) {
            if (start === null) start = time;
            var progress = Math.min((time - start) / duration, 1);
            var eased = 1 - Math.pow(1 - progress, 3);
            el.textContent = Math.round(target * eased);
            if (progress < 1) window.requestAnimationFrame(step);
        }
        window.requestAnimationFrame(step);
    }
    function setupCounters() {
        var counters = document.querySelectorAll('[data-count]');
        if (reduceMotion || !('IntersectionObserver' in window)) {
            counters.forEach(animateCounter);
            return;
        }
        var observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    animateCounter(entry.target);
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.5 });
        counters.forEach(function (el) { observer.observe(el); });
    }

    /* ---------- 3. Page transitions ---------- */
    function setupPageTransitions() {
        // Browsers with cross-document View Transitions animate by themselves (see style.css).
        var nativeTransitions = window.CSS && CSS.supports && CSS.supports('view-transition-name: none') && 'onpagereveal' in window;
        if (reduceMotion || nativeTransitions) return;
        document.addEventListener('click', function (event) {
            var link = event.target.closest && event.target.closest('a[href]');
            if (!link || event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey ||
                event.shiftKey || event.altKey || link.target === '_blank' || link.hasAttribute('download') ||
                link.hasAttribute('data-bs-toggle')) return;
            var url = new URL(link.href, window.location.href);
            if (url.origin !== window.location.origin || url.pathname.indexOf('/admin') === 0 ||
                (url.pathname === window.location.pathname && url.search === window.location.search)) return;
            event.preventDefault();
            document.body.classList.add('page-leaving');
            window.setTimeout(function () { window.location.href = link.href; }, 170);
        });
        // When the user comes back with the browser's Back button, show the page again
        window.addEventListener('pageshow', function () { document.body.classList.remove('page-leaving'); });
    }

    /* ---------- 4. Navbar + back to top ---------- */
    function setupScrollUi() {
        var navbar = document.querySelector('.heritage-navbar');
        var backToTop = document.getElementById('back-to-top');
        function onScroll() {
            var y = window.scrollY || window.pageYOffset;
            if (navbar) navbar.classList.toggle('scrolled', y > 30);
            if (backToTop) backToTop.classList.toggle('show', y > 500);
        }
        window.addEventListener('scroll', onScroll, { passive: true });
        onScroll();
        if (backToTop) {
            backToTop.addEventListener('click', function () {
                window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
            });
        }
    }

    /* ---------- 5. Fade images in once loaded ---------- */
    function setupImages() {
        document.querySelectorAll('img.fade-img').forEach(function (img) {
            function done() { img.classList.add('loaded'); }
            if (img.complete) done();
            else { img.addEventListener('load', done); img.addEventListener('error', done); }
        });
    }

    document.addEventListener('DOMContentLoaded', function () {
        setupReveal();
        setupCounters();
        setupPageTransitions();
        setupScrollUi();
        setupImages();
    });
})();
