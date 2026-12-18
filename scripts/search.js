'use strict';

const FILTERS = {
    type: 'type', objective: 'objective', constant: 'constants', family: 'family',
    radix: 'radix', evidence: 'evidence', subject: 'group', asserts: 'quantifiers',
};
const STOP_WORDS = new Set(['a', 'an', 'of', 'the', 'in', 'and', 'for']);

function normalize(value) {
    return value.toLowerCase().replace(/d⁻/gu, ' liminfdiscrepancy ').normalize('NFKC')
        .replace(/[‐‑‒–—−]/gu, '-')
        .replace(/\bd\s*\^?\s*\+/gu, ' limsupdiscrepancy ')
        .replace(/\bd\s*\^\s*-/gu, ' liminfdiscrepancy ')
        .replace(/\b(?:log|ln)\s*\(?\s*2\s*\)?(?!\d)/gu, ' logtwo ')
        .replace(/(?:√\s*2|\bsqrt\s*\(?\s*2\s*\)?)(?!\d)|\bsquare root of 2\b/gu, ' sqrttwo ')
        .replace(/π|\bcircle constant\b/gu, ' pi ')
        .replace(/[φϕ]|\bgolden ratio\b/gu, ' phi ')
        .replace(/\b(?:exp\s*\(\s*1\s*\)|euler['’]s number)/gu, ' e ')
        .replace(/\be\s*\*\s*\(\s*(\d+)\s*\)/gu, ' estar$1 ')
        .replace(/\be\s*\(\s*(\d+)\s*\)/gu, ' eproduct$1 ')
        .replace(/\b(st|ls|mw|cr|ds|ac|cc|sy|op|gf|bc|bf|ba|eop)[ -]?(\d+)\b/gu, '$1$2')
        .replace(/[^\p{L}\p{N}_.]+/gu, ' ').trim();
}

function tokens(value) {
    return value.split(/[\s._]+/u).filter(Boolean);
}

function prepare(records) {
    return records.map(record => {
        const names = [record.id, record.title].map(normalize);
        const aliases = record.aliases.map(normalize);
        const headings = [...names, ...aliases];
        return {record, names, aliases, headings, headingTokens: new Set(headings.flatMap(tokens)),
            summaryTokens: new Set(tokens(normalize(record.summary)))};
    });
}

function matchesFilters(record, filters) {
    return Object.entries(FILTERS).every(([key, field]) => {
        const wanted = filters[key];
        const recorded = record[field];
        if (!wanted) return true;
        if (!Array.isArray(recorded)) return recorded === wanted;
        return recorded.includes(wanted) || (key === 'radix' && recorded.includes('all'));
    });
}

function rank(prepared, query, filters = {}, text = {}) {
    const needle = normalize(query);
    const words = [...new Set(tokens(needle).filter(word => !STOP_WORDS.has(word)))];
    if (query.trim() && !needle) return [];
    const found = [];
    for (const item of prepared) {
        const {record, names, aliases, headings, headingTokens, summaryTokens} = item;
        if (!matchesFilters(record, filters)) continue;

        let score = 0;
        let bodyMatch = false;
        if (record.type === 'constant' && aliases.includes(needle)) score = 1050;
        else if (needle && names.includes(needle)) score = 1000;
        else if (needle && aliases.includes(needle)) score = 850;
        else if (needle.length === 1) continue;
        else if (needle && headings.some(heading => heading.startsWith(needle + ' '))) score = 600;
        else if (words.length && words.every(word => headingTokens.has(word))) score = 400;
        else if (words.length && words.every(word => headingTokens.has(word) || summaryTokens.has(word))) score = 250;
        else if (words.length && text[record.key]) {
            const bodyTokens = new Set(tokens(normalize(text[record.key])));
            if (words.every(word => headingTokens.has(word) || summaryTokens.has(word) || bodyTokens.has(word))) {
                score = 100;
                bodyMatch = true;
            }
        }
        if (!needle || score) found.push({record, score, bodyMatch});
    }
    return found.sort((a, b) => b.score - a.score || Number(b.record.type === 'declaration') - Number(a.record.type === 'declaration')
        || a.record.title.localeCompare(b.record.title) || a.record.id.localeCompare(b.record.id, undefined, {numeric: true}));
}

function excerpt(source, query) {
    const words = new Set(tokens(normalize(query)).filter(word => word.length > 1 && !STOP_WORDS.has(word)));
    const parts = source.split(/(?<=[.?!])\s+/u);
    const match = parts.find(part => tokens(normalize(part)).some(token => words.has(token))) || parts[0];
    const terms = match.split(/\s+/u);
    const index = terms.findIndex(term => tokens(normalize(term)).some(token => words.has(token)));
    const start = Math.max(0, index - 7);
    const snippet = terms.slice(start).join(' ');
    return (start ? '…' : '') + snippet.slice(0, 300) + (snippet.length > 300 ? '…' : '');
}

function searchHref(url) {
    if (/^https:\/\/github\.com\/eldernos\/MathematicsResearch\/blob\/[\w./-]+$/u.test(url)) return url;
    if (/^[a-z0-9-]+\/(?:[a-z0-9.-]+\/)*index\.html(?:#[\p{L}\p{N}._'⁺⁻-]+)?$/iu.test(url)
        && !url.split('/').includes('..')) return '../' + url;
    return null;
}

function mount() {
    const form = document.getElementById('site-search');
    if (!form) return;
    const status = document.getElementById('search-status');
    const list = document.getElementById('search-results');
    const more = document.getElementById('search-more');
    const inputs = [...form.querySelectorAll('[name]')];
    const pageSize = 35;
    let light, full, revision = 0, shown = 0, hits = [], query = '', dictionary;

    async function indexFile(name, required) {
        const url = new URL('../assets/' + name, document.location.href);
        const response = await fetch(url, {credentials: 'same-origin', redirect: 'error'});
        if (!response.ok) throw new Error(`Could not read ${name}`);
        const data = await response.json();
        if (data.schema !== 1 || !data[required] || !Object.keys(data[required]).length) {
            throw new Error(`Invalid index in ${name}`);
        }
        return data;
    }

    function appendResults(autofocus = false) {
        const next = hits.slice(shown, shown + pageSize);
        let first;
        for (const {record, bodyMatch} of next) {
            const row = document.createElement('li');
            const anchor = document.createElement('a');
            const href = searchHref(record.url);
            anchor.textContent = record.id !== record.title && record.type !== 'concept'
                ? `${record.id} · ${record.title}` : record.title;
            if (href) anchor.href = href;
            if (!first) first = anchor;
            const label = document.createElement('small');
            const evidence = dictionary.evidence[record.evidence];
            label.textContent = dictionary.kinds[record.type] + (evidence ? ' · ' + evidence : '');
            row.append(anchor, document.createElement('br'), label);
            const summary = bodyMatch && dictionary.text[record.key]
                ? excerpt(dictionary.text[record.key], query) : record.summary;
            if (summary) {
                const description = document.createElement('p');
                description.textContent = summary;
                row.append(description);
            }
            for (const rid of record.related || []) {
                const related = document.createElement('a');
                const destination = /^([A-Z]{2})-\d+$/u.test(rid) && searchHref(`results/${rid.toLowerCase()}/index.html`);
                if (destination) {
                    related.href = destination;
                    related.textContent = rid;
                    row.append(document.createTextNode(' · '), related);
                }
            }
            list.append(row);
        }
        shown += next.length;
        more.hidden = shown >= hits.length;
        if (autofocus && first) first.focus();
    }

    async function restore() {
        const request = ++revision;
        const params = new URLSearchParams(document.location.search);
        const filters = {};
        for (const input of inputs) {
            const value = params.get(input.name) || '';
            input.value = input.name === 'q' ? value.slice(0, 240) : value;
            if (input.name !== 'q') filters[input.name] = input.value;
        }
        document.getElementById('narrow').open = Object.values(filters).some(Boolean);
        query = form.elements.q.value.trim();
        const currentQuery = query;
        list.replaceChildren();
        more.hidden = true;
        shown = 0;
        if (!query && !Object.values(filters).some(Boolean)) {
            status.textContent = 'Enter a query or choose a filter to search.';
            return;
        }
        if (document.location.protocol === 'file:') {
            status.textContent = 'The indexes require HTTP or HTTPS. Use the complete directories below to browse this local copy.';
            return;
        }
        status.textContent = 'Loading the search index…';
        let unavailable = false;
        try {
            light ??= indexFile('search-v1.json', 'records').then(data => ({...data, prepared: prepare(data.records)}))
                .catch(error => { light = undefined; throw error; });
            const index = await light;
            if (request !== revision) return;
            let text = {};
            // Exact identifiers are complete in the name index. Other searches
            // show heading matches while the statement index is in flight.
            const direct = rank(index.prepared, currentQuery, filters);
            const exact = direct.some(({record,score}) => score >= 850 &&
                (record.type === 'declaration' || normalize(record.id) === normalize(currentQuery)));
            if (currentQuery && !exact) {
                dictionary = {...index, text};
                hits = direct;
                appendResults();
                status.textContent = 'Searching titles, declarations and statements…';
                try {
                    full ??= indexFile('search-text-v1.json', 'text')
                        .catch(error => { full = undefined; throw error; });
                    text = (await full).text;
                } catch {
                    unavailable = true;
                }
            }
            if (request !== revision) return;
            dictionary = {...index, text};
            if (exact || !currentQuery || unavailable) hits = direct;
            else hits = rank(index.prepared, currentQuery, filters, text);
            if (unavailable) {
                status.textContent = (hits.length ? `${hits.length} indexed matches. ` : '')
                    + 'Statement search is unavailable. Browse the complete directories below.';
            } else {
                status.textContent = hits.length
                    ? `${hits.length} ${hits.length === 1 ? 'result' : 'results'}.`
                    : 'No matches. Try an exact ID, a shorter term, or fewer filters.';
            }
            if (!shown) appendResults();
            else more.hidden = shown >= hits.length;
        } catch {
            if (request === revision) status.textContent = 'Search is unavailable. Browse the complete directories below.';
        }
    }

    form.hidden = false;
    form.addEventListener('submit', event => {
        event.preventDefault();
        const url = new URL(document.location.href);
        url.search = '';
        for (const input of inputs) if (input.value.trim()) url.searchParams.set(input.name, input.value.trim());
        if (url.href !== document.location.href) history.pushState(null, '', url);
        restore();
    });
    document.getElementById('search-reset').addEventListener('click', event => {
        if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        const url = new URL('index.html', document.location.href);
        if (url.href !== document.location.href) history.pushState(null, '', url);
        restore();
        form.elements.q.focus();
    });
    window.addEventListener('popstate', restore);
    more.addEventListener('click', () => appendResults(true));
    restore();
}

if (typeof document !== 'undefined') mount();
if (typeof module !== 'undefined') module.exports = {normalize, prepare, rank, excerpt, searchHref};
