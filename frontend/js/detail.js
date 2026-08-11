function getMovieIdFromUrl() {
    const params = new URLSearchParams(window.location.search);
    return params.get('id');
}

async function loadMovieDetail() {
    const movieId = getMovieIdFromUrl();
    const errorBox = document.getElementById('error-box');
    const content = document.getElementById('movie-detail');

    if (!movieId) {
        errorBox.textContent = 'شناسه‌ی فیلم مشخص نیست.';
        errorBox.style.display = 'block';
        return;
    }

    try {
        const movie = await apiFetch(`/movies/${movieId}/`);
        renderMovieDetail(movie);
        setupReactionButtons(movie);
        setupFavoriteButton(movie);
        setupCommentForm(movie.id);
    } catch (err) {
        errorBox.textContent = err.message;
        errorBox.style.display = 'block';
        content.style.display = 'none';
    }
}

function renderMovieDetail(movie) {
    document.title = movie.title;
    document.getElementById('movie-title').textContent = movie.title;
    document.getElementById('movie-meta').textContent =
        `${movie.release_year} · ${movie.genre} · کارگردان: ${movie.director}`;
    document.getElementById('movie-description').textContent = movie.description;

    if (movie.poster_url) {
        const img = document.getElementById('movie-poster');
        img.src = movie.poster_url;
        img.style.display = 'block';
    }

    document.getElementById('likes-count').textContent = movie.likes_count;
    document.getElementById('dislikes-count').textContent = movie.dislikes_count;
    document.getElementById('like-btn').classList.toggle('active-like', movie.user_reaction === 'like');
    document.getElementById('dislike-btn').classList.toggle('active-dislike', movie.user_reaction === 'dislike');

    renderComments(movie.comments);
}

function renderComments(comments) {
    const list = document.getElementById('comments-list');
    if (!comments.length) {
        list.innerHTML = '<p>هنوز کامنتی ثبت نشده. اولین نفر باش!</p>';
        return;
    }
    list.innerHTML = comments
        .map(
            (c) => `
        <div class="comment">
            <div><strong>${escapeHtml(c.username)}</strong></div>
            <div>${escapeHtml(c.text)}</div>
            <div class="comment-meta">${new Date(c.created_at).toLocaleString('fa-IR')}</div>
        </div>
    `
        )
        .join('');
}

function setupReactionButtons(movie) {
    const likeBtn = document.getElementById('like-btn');
    const dislikeBtn = document.getElementById('dislike-btn');

    likeBtn.addEventListener('click', () => sendReaction(movie.id, 'like'));
    dislikeBtn.addEventListener('click', () => sendReaction(movie.id, 'dislike'));
}

async function sendReaction(movieId, reactionType) {
    if (!isLoggedIn()) {
        window.location.href = 'login.html';
        return;
    }
    try {
        const result = await apiFetch(`/movies/${movieId}/reactions/`, {
            method: 'POST',
            body: { reaction_type: reactionType },
        });
        document.getElementById('likes-count').textContent = result.likes_count;
        document.getElementById('dislikes-count').textContent = result.dislikes_count;
        document.getElementById('like-btn').classList.toggle('active-like', result.user_reaction === 'like');
        document.getElementById('dislike-btn').classList.toggle('active-dislike', result.user_reaction === 'dislike');
    } catch (err) {
        alert(err.message);
    }
}

function setupFavoriteButton(movie) {
    const btn = document.getElementById('favorite-btn');
    btn.classList.toggle('active', movie.is_favorited);
    btn.textContent = movie.is_favorited ? '★ در علاقه‌مندی‌ها' : '☆ افزودن به علاقه‌مندی‌ها';

    btn.addEventListener('click', async () => {
        if (!isLoggedIn()) {
            window.location.href = 'login.html';
            return;
        }
        try {
            const result = await apiFetch(`/movies/${movie.id}/favorite/`, { method: 'POST' });
            btn.classList.toggle('active', result.is_favorited);
            btn.textContent = result.is_favorited ? '★ در علاقه‌مندی‌ها' : '☆ افزودن به علاقه‌مندی‌ها';
        } catch (err) {
            alert(err.message);
        }
    });
}

function setupCommentForm(movieId) {
    const form = document.getElementById('comment-form');
    const errorBox = document.getElementById('comment-error');

    if (!isLoggedIn()) {
        form.style.display = 'none';
        document.getElementById('comment-login-notice').style.display = 'block';
        return;
    }

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        errorBox.style.display = 'none';
        const textInput = document.getElementById('comment-text');
        const text = textInput.value.trim();
        if (!text) return;

        try {
            const comment = await apiFetch(`/movies/${movieId}/comments/`, {
                method: 'POST',
                body: { text },
            });
            textInput.value = '';
            const list = document.getElementById('comments-list');
            const emptyMsg = list.querySelector('p');
            if (emptyMsg) list.innerHTML = '';
            const el = document.createElement('div');
            el.className = 'comment';
            el.innerHTML = `
                <div><strong>${escapeHtml(comment.username)}</strong></div>
                <div>${escapeHtml(comment.text)}</div>
                <div class="comment-meta">${new Date(comment.created_at).toLocaleString('fa-IR')}</div>
            `;
            list.prepend(el);
        } catch (err) {
            errorBox.textContent = err.message;
            errorBox.style.display = 'block';
        }
    });
}

document.addEventListener('DOMContentLoaded', () => {
    renderNav();
    loadMovieDetail();
});
