async function loadFavorites() {
    const container = document.getElementById('movie-list');
    const errorBox = document.getElementById('error-box');

    if (!isLoggedIn()) {
        window.location.href = 'login.html';
        return;
    }

    try {
        const movies = await apiFetch('/movies/favorites/mine/');
        if (!movies.length) {
            container.innerHTML = '<p>هنوز هیچ فیلمی رو به علاقه‌مندی‌ها اضافه نکردی.</p>';
            return;
        }
        container.innerHTML = movies.map(renderMovieCard).join('');
        movies.forEach((movie) => attachReactionHandlers(movie.id));
    } catch (err) {
        errorBox.textContent = err.message;
        errorBox.style.display = 'block';
    }
}

document.addEventListener('DOMContentLoaded', () => {
    renderNav();
    loadFavorites();
});
