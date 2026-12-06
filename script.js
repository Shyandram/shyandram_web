/* Progressive enhancement only: every page is fully readable and navigable without this file. */
document.addEventListener('DOMContentLoaded', () => {
    const $ = (sel, root = document) => root.querySelector(sel);
    const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];

    const hero = $('.home-page .hero');
    if (hero) playHeroOpening(hero);

    $$('[data-sr-comparison]').forEach(comparison => {
        const images = $$('img', comparison);
        const slider = $('input[type="range"]', comparison);
        const update = () => {
            const value = Number(slider.value);
            comparison.style.setProperty('--sr-reveal', `${value}%`);
            comparison.classList.toggle('has-single-image', value === 0 || value === 100);
            slider.setAttribute('aria-valuetext', `${value}% high-resolution image`);
        };
        const settle = () => {
            const failed = images.findIndex(image => image.complete && !image.naturalWidth);
            slider.disabled = failed >= 0 || images.some(image => !image.complete);
            if (failed >= 0) slider.value = failed === 0 ? '100' : '0';
            update();
        };
        for (const image of images) {
            image.addEventListener('load', settle, { once: true });
            image.addEventListener('error', settle, { once: true });
        }
        slider.addEventListener('input', update);
        settle();
    });

    // ---- Scroll spy: marks the link whose in-page target is currently in view ----
    // Used by the main nav (home), the research tabs and the project table of contents.
    const spy = (links) => {
        const pairs = links
            .map(link => [link, document.getElementById((link.getAttribute('href').split('#')[1] || ''))])
            .filter(([, target]) => target);
        if (!pairs.length) return;
        const visible = new Set();
        const io = new IntersectionObserver((entries) => {
            entries.forEach(e => (e.isIntersecting ? visible.add(e.target) : visible.delete(e.target)));
            // the first target (document order) that is in the reading band wins
            const current = pairs.find(([, target]) => visible.has(target));
            pairs.forEach(([link, target]) => {
                if (current && current[1] === target) link.setAttribute('aria-current', 'true');
                else link.removeAttribute('aria-current');
            });
        }, { rootMargin: '-25% 0px -60% 0px', threshold: 0 });
        pairs.forEach(([, target]) => io.observe(target));
    };
    spy($$('.nav-links a[href^="#"]'));
    spy($$('[data-spy] a[href^="#"]'));

    // ---- Header: scrolled state, mobile menu, back-to-top (single passive, rAF-throttled handler) ----
    const nav = $('.site-nav');
    const toggle = $('.nav-toggle');
    const menu = $('.nav-links');
    const topBtn = $('#backToTop');

    let ticking = false;
    const onScroll = () => {
        const y = window.scrollY;
        if (nav) nav.classList.toggle('scrolled', y > 24);
        if (topBtn) topBtn.classList.toggle('visible', y > 400);
        ticking = false;
    };
    window.addEventListener('scroll', () => {
        if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
    }, { passive: true });
    onScroll();

    if (topBtn) topBtn.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'auto' }));

    if (toggle && menu) {
        const setOpen = (open) => {
            menu.classList.toggle('is-open', open);
            toggle.setAttribute('aria-expanded', String(open));
        };
        toggle.addEventListener('click', () => setOpen(toggle.getAttribute('aria-expanded') !== 'true'));
        menu.addEventListener('click', (e) => { if (e.target.closest('a')) setOpen(false); });
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
                setOpen(false);
                toggle.focus();
            }
        });
        document.documentElement.classList.add('js');
    }

    // Keep the archive state in the URL so Back can restore it after a project visit.
    $$('[data-filter-group]').forEach(group => {
        const attr = group.dataset.filterGroup;
        const scope = document.getElementById(group.dataset.target);
        if (!scope) return;
        const items = $$(`[data-${attr}]`, scope);
        const buttons = $$('.filter', group);
        const section = scope.closest('section');
        const counter = $('[data-count]', section);
        const search = $('#paper-search', section);
        const empty = $('.filter-empty', section);
        const reset = $('[data-reset-publications]', section);
        const searchText = items.map(item => ['.pub-title', '.pub-authors', '.pub-venue']
            .map(sel => $(sel, item)?.textContent || '').join(' ').toLowerCase());
        let selected = 'all';

        const apply = (value, save = false) => {
            selected = buttons.some(button => button.dataset.filter === value) ? value : 'all';
            const query = search?.value.trim() || '';
            const terms = query.toLowerCase().split(/\s+/);
            buttons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === selected)));
            let shown = 0;
            items.forEach((item, i) => {
                const typeMatches = selected === 'all' || item.dataset[attr] === selected;
                const textMatches = !search || terms.every(term => searchText[i].includes(term));
                item.hidden = !typeMatches || !textMatches;
                if (!item.hidden) shown++;
            });
            $$('[data-group]', scope).forEach(year => {
                year.hidden = !year.querySelector(`[data-${attr}]:not([hidden])`);
            });
            if (counter) counter.textContent = `${shown} of ${items.length} shown`;
            if (empty) empty.hidden = shown !== 0;
            if (save) {
                const url = new URL(location.href);
                if (selected === 'all') url.searchParams.delete(attr);
                else url.searchParams.set(attr, selected);
                if (search) {
                    if (query) url.searchParams.set('q', query);
                    else url.searchParams.delete('q');
                }
                history.replaceState(history.state, '', url);
            }
        };
        const restore = () => {
            const params = new URLSearchParams(location.search);
            if (search) search.value = params.get('q') || '';
            apply(params.get(attr));
        };
        buttons.forEach(button => button.addEventListener('click', () => apply(button.dataset.filter, true)));
        if (search) {
            search.closest('.publication-search').hidden = false;
            search.addEventListener('input', () => apply(selected, true));
            reset.addEventListener('click', () => {
                search.value = '';
                apply('all', true);
                search.focus();
            });
        }
        group.hidden = false;
        restore();
        window.addEventListener('popstate', restore);
    });

    // Figure links still open the source image when the dialog is unavailable.
    const dialog = $('#lightbox');
    if (dialog && typeof dialog.showModal === 'function') {
        const big = $('img', dialog);
        let opener;
        $$('[data-zoom]').forEach(link => {
            link.addEventListener('click', event => {
                if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
                event.preventDefault();
                opener = link;
                big.src = link.href;
                big.alt = $('img', link).alt;
                dialog.showModal();
            });
        });
        $('.lightbox-close', dialog).addEventListener('click', () => dialog.close());
        $('.lightbox-inner', dialog).addEventListener('click', () => dialog.close());
        dialog.addEventListener('close', () => opener?.focus({ preventScroll: true }));
    }
});

function playHeroOpening(hero) {
    const motion = matchMedia('(prefers-reduced-motion: reduce)');
    const navigation = performance.getEntriesByType('navigation')[0]?.type;
    if (motion.matches || document.hidden || location.hash || window.scrollY ||
        document.referrer.startsWith(`${location.origin}/`) ||
        navigation === 'reload' || navigation === 'back_forward') return;

    const image = hero.querySelector('.hero-background img');
    const controller = new AbortController();
    const { signal } = controller;
    let deadline;

    const finish = () => {
        clearTimeout(deadline);
        controller.abort();
        hero.classList.remove('is-opening');
    };
    const play = () => {
        const firstPaint = performance.getEntriesByName('first-contentful-paint')[0];
        if (!image.naturalWidth || (firstPaint && performance.now() - firstPaint.startTime > 180)) {
            finish();
            return;
        }
        clearTimeout(deadline);
        hero.classList.add('is-opening');
        deadline = setTimeout(finish, 1250);
    };

    for (const event of ['focusin', 'keydown', 'pointerdown', 'visibilitychange']) {
        document.addEventListener(event, finish, { signal, passive: true });
    }
    for (const event of ['scroll', 'wheel', 'hashchange', 'pagehide']) {
        window.addEventListener(event, finish, { signal, passive: true });
    }
    motion.addEventListener('change', finish, { signal });
    image.addEventListener('animationend', finish, { signal });

    if (image.complete) {
        play();
    } else {
        image.addEventListener('load', play, { signal, once: true });
        image.addEventListener('error', finish, { signal, once: true });
        deadline = setTimeout(finish, 320);
    }
}
