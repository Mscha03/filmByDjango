async function loadMovies() {
    const container = document.getElementById('movie-list');
    const errorBox = document.getElementById('error-box');

    try {
        const movies = await apiFetch('/movies/');
        if (!movies.length) {
            container.innerHTML = '<p>هنوز فیلمی از پنل ادمین اضافه نشده.</p>';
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
    loadMovies();
});
