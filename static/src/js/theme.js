/**
 * Church Homepage — accessible scroll-snap carousels.
 *
 * The markup is a native horizontal scroller (touch, trackpad and keyboard
 * wheel all work without JavaScript); this script only adds the arrow
 * buttons, the progress dots and arrow-key support.
 */
(function () {
    'use strict';

    var reduceMotion = window.matchMedia
        ? window.matchMedia('(prefers-reduced-motion: reduce)')
        : { matches: false };

    function scrollBehavior() {
        return reduceMotion.matches ? 'auto' : 'smooth';
    }

    function initCarousel(root) {
        if (!root || root.dataset.chReady === '1') {
            return;
        }
        var viewport = root.querySelector('.ch-carousel__viewport');
        var track = root.querySelector('.ch-carousel__track');
        if (!viewport || !track) {
            return;
        }
        root.dataset.chReady = '1';

        var cards = Array.prototype.slice.call(track.children).filter(function (node) {
            return node.nodeType === 1;
        });
        var prev = root.querySelector('[data-ch-prev]');
        var next = root.querySelector('[data-ch-next]');
        var dotsWrap = root.querySelector('.ch-carousel__dots');
        var controls = root.querySelector('.ch-carousel__controls');
        if (!cards.length) {
            if (controls) {
                controls.style.display = 'none';
            }
            return;
        }
        if (cards.length < 2 && controls) {
            controls.style.display = 'none';
            return;
        }

        function gap() {
            var styles = window.getComputedStyle(track);
            var value = parseFloat(styles.columnGap || styles.gap);
            return isNaN(value) ? 0 : value;
        }

        function step() {
            if (!cards.length) {
                return viewport.clientWidth || 1;
            }
            return cards[0].getBoundingClientRect().width + gap();
        }

        function maxScroll() {
            return Math.max(0, viewport.scrollWidth - viewport.clientWidth);
        }

        function currentIndex() {
            var size = step();
            if (!size) {
                return 0;
            }
            return Math.max(0, Math.min(cards.length - 1, Math.round(viewport.scrollLeft / size)));
        }

        function buildDots() {
            if (!dotsWrap) {
                return;
            }
            dotsWrap.textContent = '';
            cards.forEach(function (card, index) {
                var dot = document.createElement('button');
                dot.type = 'button';
                dot.className = 'ch-carousel__dot';
                dot.setAttribute('aria-label', 'Go to item ' + (index + 1));
                dot.addEventListener('click', function () {
                    var left = index * step();
                    viewport.scrollTo({ left: left, behavior: scrollBehavior() });
                });
                dotsWrap.appendChild(dot);
            });
        }

        var frame = null;

        function sync() {
            frame = null;
            var index = currentIndex();
            if (dotsWrap) {
                Array.prototype.forEach.call(dotsWrap.children, function (dot, i) {
                    var active = i === index;
                    dot.classList.toggle('is-active', active);
                    if (active) {
                        dot.setAttribute('aria-current', 'true');
                    } else {
                        dot.removeAttribute('aria-current');
                    }
                });
            }
            if (prev) {
                prev.disabled = viewport.scrollLeft <= 2;
            }
            if (next) {
                next.disabled = viewport.scrollLeft >= maxScroll() - 2;
            }
        }

        function onScroll() {
            if (frame !== null) {
                return;
            }
            frame = window.requestAnimationFrame(sync);
        }

        function move(direction) {
            viewport.scrollBy({ left: direction * step(), behavior: scrollBehavior() });
        }

        if (prev) {
            prev.addEventListener('click', function () { move(-1); });
        }
        if (next) {
            next.addEventListener('click', function () { move(1); });
        }

        viewport.addEventListener('scroll', onScroll, { passive: true });
        viewport.addEventListener('keydown', function (event) {
            if (event.key === 'ArrowLeft') {
                event.preventDefault();
                move(-1);
            } else if (event.key === 'ArrowRight') {
                event.preventDefault();
                move(1);
            }
        });
        window.addEventListener('resize', onScroll);

        // Touch swipe: the native scroller already handles it; only make sure
        // the dots follow it (the scroll listener above does that).

        buildDots();
        sync();
    }

    // Click-to-play video facade: keeps YouTube/Instagram requests (and their
    // cookies) out of the first page load.
    document.addEventListener('click', function (event) {
        var trigger = event.target.closest ? event.target.closest('[data-ch-embed]') : null;
        if (!trigger) {
            return;
        }
        event.preventDefault();
        var src = trigger.getAttribute('data-ch-embed');
        if (!src) {
            return;
        }
        var iframe = document.createElement('iframe');
        iframe.setAttribute('src', src + (src.indexOf('?') === -1 ? '?' : '&') + 'autoplay=1');
        iframe.setAttribute('title', trigger.getAttribute('data-ch-title') || 'Video');
        iframe.setAttribute('allow', 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share');
        iframe.setAttribute('allowfullscreen', 'allowfullscreen');
        iframe.setAttribute('referrerpolicy', 'strict-origin-when-cross-origin');
        iframe.setAttribute('loading', 'lazy');
        trigger.replaceWith(iframe);
    });

    // Mobile menu.
    document.addEventListener('click', function (event) {
        var toggle = event.target.closest ? event.target.closest('[data-ch-menu-toggle]') : null;
        if (!toggle) {
            return;
        }
        var panel = document.getElementById(toggle.getAttribute('aria-controls'));
        if (!panel) {
            return;
        }
        var open = panel.hasAttribute('hidden');
        if (open) {
            panel.removeAttribute('hidden');
        } else {
            panel.setAttribute('hidden', '');
        }
        toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
        toggle.setAttribute('aria-label', open ? 'Close the menu' : 'Open the menu');
    });

    function initAll(scope) {
        var roots = (scope || document).querySelectorAll('[data-ch-carousel]');
        Array.prototype.forEach.call(roots, initCarousel);
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', function () { initAll(); });
    } else {
        initAll();
    }

    // The Website Builder re-inserts snippets after a drop; make sure a newly
    // added carousel still gets its controls.
    window.addEventListener('load', function () { initAll(); });
})();
