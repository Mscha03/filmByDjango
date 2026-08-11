/*
 * لایه‌ی ارتباط با API (کاملاً جدا از بک‌اند - این فایل فقط با fetch با
 * جنگو صحبت می‌کنه). آدرس بک‌اند رو اگه لازم شد از اینجا عوض کن.
 */
const API_BASE = 'http://127.0.0.1:8000/api';

function getToken() {
    return localStorage.getItem('token');
}

function getUsername() {
    return localStorage.getItem('username');
}

function isLoggedIn() {
    return !!getToken();
}

function saveSession(username, token) {
    localStorage.setItem('token', token);
    localStorage.setItem('username', username);
}

function clearSession() {
    localStorage.removeItem('token');
    localStorage.removeItem('username');
}

function logout() {
    clearSession();
    window.location.href = 'index.html';
}

/**
 * @param {string} path مسیر بعد از API_BASE، مثلاً '/movies/'
 * @param {object} options {method, body}
 */
async function apiFetch(path, options = {}) {
    const headers = { 'Content-Type': 'application/json' };
    const token = getToken();
    if (token) {
        headers['Authorization'] = `Token ${token}`;
    }

    const response = await fetch(`${API_BASE}${path}`, {
        method: options.method || 'GET',
        headers,
        body: options.body ? JSON.stringify(options.body) : undefined,
    });

    let data = null;
    try {
        data = await response.json();
    } catch (e) {
        data = null;
    }

    if (!response.ok) {
        const message = (data && (data.detail || firstErrorMessage(data))) || 'خطای ناشناخته از سرور';
        throw new Error(message);
    }

    return data;
}

/** پیام خطای اولین فیلد رو از پاسخ اعتبارسنجی DRF استخراج می‌کنه. */
function firstErrorMessage(data) {
    for (const key in data) {
        if (Array.isArray(data[key]) && data[key].length) {
            return data[key][0];
        }
    }
    return null;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

/** یک کارت فیلم رو برای صفحات لیست/علاقه‌مندی‌ها رندر می‌کنه (کد مشترک). */
function renderMovieCard(movie) {
    const poster = movie.poster_url
        ? `<img class="poster-thumb" src="${movie.poster_url}" alt="${escapeHtml(movie.title)}" loading="lazy">`
        : `<div class="poster-fallback">🎬</div>`;

    return `
        <div class="card" id="movie-card-${movie.id}">
            ${poster}
            <a class="title-link" href="movie.html?id=${movie.id}">${escapeHtml(movie.title)}</a>
            <div class="meta">${movie.release_year} · ${escapeHtml(movie.genre)}</div>
            <div class="reactions" data-movie-id="${movie.id}">
                <button class="like-btn ${movie.user_reaction === 'like' ? 'active-like' : ''}">
                    👍 <span class="likes-count">${movie.likes_count}</span>
                </button>
                <button class="dislike-btn ${movie.user_reaction === 'dislike' ? 'active-dislike' : ''}">
                    👎 <span class="dislikes-count">${movie.dislikes_count}</span>
                </button>
            </div>
        </div>
    `;
}

function attachReactionHandlers(movieId) {
    const card = document.getElementById(`movie-card-${movieId}`);
    const likeBtn = card.querySelector('.like-btn');
    const dislikeBtn = card.querySelector('.dislike-btn');

    likeBtn.addEventListener('click', () => sendCardReaction(movieId, 'like'));
    dislikeBtn.addEventListener('click', () => sendCardReaction(movieId, 'dislike'));
}

async function sendCardReaction(movieId, reactionType) {
    if (!isLoggedIn()) {
        window.location.href = 'login.html';
        return;
    }
    try {
        const result = await apiFetch(`/movies/${movieId}/reactions/`, {
            method: 'POST',
            body: { reaction_type: reactionType },
        });
        updateCardReactionUI(movieId, result);
    } catch (err) {
        alert(err.message);
    }
}

/** بدون رفرش صفحه، شمارش‌ها و وضعیت دکمه‌ها رو آنی به‌روز می‌کنه. */
function updateCardReactionUI(movieId, result) {
    const card = document.getElementById(`movie-card-${movieId}`);
    if (!card) return;
    const likeBtn = card.querySelector('.like-btn');
    const dislikeBtn = card.querySelector('.dislike-btn');

    card.querySelector('.likes-count').textContent = result.likes_count;
    card.querySelector('.dislikes-count').textContent = result.dislikes_count;

    likeBtn.classList.toggle('active-like', result.user_reaction === 'like');
    dislikeBtn.classList.toggle('active-dislike', result.user_reaction === 'dislike');
}

/** ناوبری بالای صفحه رو بر اساس وضعیت لاگین رندر می‌کنه. */
function renderNav() {
    const nav = document.getElementById('nav');
    if (!nav) return;

    if (isLoggedIn()) {
        nav.innerHTML = `
            <a href="favorites.html">☆ علاقه‌مندی‌های من</a>
            <span class="hello">سلام ${escapeHtml(getUsername())}</span>
            <a href="#" id="logout-link">خروج</a>
        `;
        document.getElementById('logout-link').addEventListener('click', (e) => {
            e.preventDefault();
            logout();
        });
    } else {
        nav.innerHTML = `
            <a href="login.html">ورود</a>
            <a href="register.html">ثبت‌نام</a>
        `;
    }
}
