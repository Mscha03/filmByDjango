document.addEventListener('DOMContentLoaded', () => {
    const searchInput = document.getElementById('movie-search');
    const items = Array.from(document.querySelectorAll('.movie-item'));
    const countEl = document.getElementById('movies-count');
    const noResults = document.getElementById('no-results-state');

    if (!searchInput) return;

    searchInput.addEventListener('input', () => {
        const q = searchInput.value.trim().toLowerCase();
        let visibleCount = 0;

        items.forEach((item) => {
            const title = item.getAttribute('data-title') || '';
            const match = title.includes(q);
            item.classList.toggle('d-none', !match);
            if (match) visibleCount += 1;
        });

        if (countEl) countEl.textContent = visibleCount;
        if (noResults) noResults.classList.toggle('d-none', visibleCount !== 0);
    });
});
