// Both scripts are deferred. Configure Globe before the CDN script runs.
const wrapper = document.querySelector('.gtranslate_wrapper');
const { preferred, protectedPattern } = wrapper.dataset;
const source = document.documentElement.lang;
const compact = window.matchMedia('(max-width: 760px)').matches;
window.gtranslateSettings = {
    default_language: source,
    native_language_names: true,
    detect_browser_language: !preferred,
    languages: [...new Set([
        source, 'en', 'pl', 'de', 'fr', 'it', 'es', 'pt', 'nl', 'el', 'ro',
        'uk', 'sk', 'cs', 'hu', 'tr', 'ja', 'ko', 'zh-CN', 'zh-TW'
    ])],
    globe_color: getComputedStyle(document.documentElement).getPropertyValue('--accent').trim() || '#408b6b',
    globe_size: compact ? 30 : 40,
    flag_size: compact ? 24 : 32,
    horizontal_position: 'inline',
    wrapper_selector: '.gtranslate_wrapper'
};

document.querySelectorAll('pre, code').forEach(element => {
    element.translate = false;
    element.classList.add('notranslate');
});

if (protectedPattern) {
    const names = new RegExp(protectedPattern, 'g');
    const walker = document.createTreeWalker(document.querySelector('main'), NodeFilter.SHOW_TEXT);
    const matches = [];
    while (walker.nextNode()) {
        const node = walker.currentNode;
        if (!node.parentElement.closest('code, pre, [translate="no"]') && node.data.search(names) >= 0) {
            matches.push(node);
        }
    }
    for (const node of matches) {
        const pieces = [];
        let start = 0;
        for (const match of node.data.matchAll(names)) {
            const name = document.createElement('span');
            name.translate = false;
            name.className = 'notranslate';
            name.textContent = match[0];
            pieces.push(node.data.slice(start, match.index), name);
            start = match.index + match[0].length;
        }
        node.replaceWith(...pieces, node.data.slice(start));
    }
}

// Globe's preload handler treats a second focus or pointer event as a callback.
for (const type of ['focusin', 'pointerenter']) {
    wrapper.addEventListener(type, event => {
        if (window.gt_translate_script) event.stopImmediatePropagation();
    });
}

window.addEventListener('error', event => {
    if (event.target === window.gt_translate_script) wrapper.classList.add('unavailable');
}, true);

document.addEventListener('DOMContentLoaded', () => {
    const globe = wrapper.querySelector('.gglobe');
    if (!globe) return;

    // Globe inserts a clickable span after the language links.
    wrapper.prepend(globe);
    globe.tabIndex = 0;
    globe.setAttribute('role', 'button');
    globe.setAttribute('aria-label', wrapper.dataset.label || 'Translate page');
    globe.setAttribute('aria-expanded', 'false');
    wrapper.querySelectorAll('a[data-gt-lang]').forEach(link => {
        link.setAttribute('aria-label', link.title);
        link.lang = link.dataset.gtLang;
        link.querySelector('img')?.setAttribute('alt', '');
    });
    globe.addEventListener('click', () => {
        globe.setAttribute('aria-expanded', globe.getAttribute('aria-expanded') !== 'true');
    });
    document.addEventListener('click', () => globe.setAttribute('aria-expanded', 'false'));
    wrapper.addEventListener('keydown', event => {
        if (event.target === globe && ['Enter', ' '].includes(event.key)) {
            event.preventDefault();
            globe.click();
        } else if (event.key === 'Escape' && globe.getAttribute('aria-expanded') === 'true') {
            event.preventDefault();
            globe.click();
            globe.focus();
        }
    });
    wrapper.addEventListener('click', event => {
        const choice = event.target.closest('a[data-gt-lang]');
        if (!choice || !window.gt_translate_script || window.__GT?.translator) return;
        event.preventDefault();
        event.stopImmediatePropagation();
        window.gt_translate_script.addEventListener('load', () => choice.click(), { once: true });
    }, true);

    const choice = [...wrapper.querySelectorAll('a[data-gt-lang]')]
        .find(link => link.dataset.gtLang === preferred);
    if (choice && !choice.classList.contains('gt-current-lang')) choice.click();
});
