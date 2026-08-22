document.addEventListener('DOMContentLoaded', () => {
    const root = document.getElementById('movie-detail-root');
    if (!root) return;
    const movieId = root.dataset.movieId;

    const likeBtn = document.getElementById('like-btn');
    const dislikeBtn = document.getElementById('dislike-btn');
    const favBtn = document.getElementById('fav-btn');
    const favLabel = document.getElementById('fav-label');
    const likesCountEl = document.getElementById('likes-count');
    const dislikesCountEl = document.getElementById('dislikes-count');
    const commentForm = document.getElementById('comment-form');
    const commentText = document.getElementById('comment-text');
    const commentSubmitBtn = document.getElementById('comment-submit-btn');
    const commentsList = document.getElementById('comments-list');
    const commentsCountEl = document.getElementById('comments-count');

    const authModalEl = document.getElementById('auth-required-modal');
    const authModal = authModalEl ? new bootstrap.Modal(authModalEl) : null;
    const modalGoLogin = document.getElementById('modal-go-login');
    if (modalGoLogin) {
        modalGoLogin.href = '/login/?next=' + encodeURIComponent(window.location.pathname);
    }

    function requireAuth() {
        if (CINE.isLoggedIn()) return true;
        if (authModal) authModal.show();
        return false;
    }

    function bump(el) {
        el.classList.remove('bump');
        // فورس ری‌فلو برای اجرای دوباره‌ی انیمیشن
        void el.offsetWidth;
        el.classList.add('bump');
    }

    // ---------- همگام‌سازی وضعیت با سرور (برای کاربر لاگین‌کرده با توکن) ----------
    async function syncStateFromApi() {
        if (!CINE.isLoggedIn()) return;
        try {
            const data = await CINE.api(`/api/movies/${movieId}/`);
            likesCountEl.textContent = data.likes_count;
            dislikesCountEl.textContent = data.dislikes_count;
            likeBtn.classList.toggle('active', data.user_reaction === 'like');
            dislikeBtn.classList.toggle('active', data.user_reaction === 'dislike');
            favBtn.classList.toggle('active', !!data.is_favorited);
            favLabel.textContent = data.is_favorited ? 'در علاقه‌مندی‌ها' : 'افزودن به علاقه‌مندی‌ها';
        } catch (err) {
            // اگه توکن نامعتبر شده باشه، بی‌سروصدا نادیده می‌گیریم
        }
    }
    syncStateFromApi();

    // ---------- لایک / دیسلایک ----------
    async function react(type) {
        if (!requireAuth()) return;
        likeBtn.disabled = true;
        dislikeBtn.disabled = true;
        try {
            const data = await CINE.api(`/api/movies/${movieId}/reactions/`, {
                method: 'POST',
                body: JSON.stringify({ reaction_type: type }),
            });
            likesCountEl.textContent = data.likes_count;
            dislikesCountEl.textContent = data.dislikes_count;
            likeBtn.classList.toggle('active', data.user_reaction === 'like');
            dislikeBtn.classList.toggle('active', data.user_reaction === 'dislike');
            bump(type === 'like' ? likeBtn : dislikeBtn);
        } catch (err) {
            CINE.toast(err.message || 'ثبت واکنش با خطا مواجه شد.', 'danger');
        } finally {
            likeBtn.disabled = false;
            dislikeBtn.disabled = false;
        }
    }

    likeBtn.addEventListener('click', () => react('like'));
    dislikeBtn.addEventListener('click', () => react('dislike'));

    // ---------- علاقه‌مندی ----------
    favBtn.addEventListener('click', async () => {
        if (!requireAuth()) return;
        favBtn.disabled = true;
        try {
            const data = await CINE.api(`/api/movies/${movieId}/favorite/`, { method: 'POST' });
            favBtn.classList.toggle('active', data.is_favorited);
            favLabel.textContent = data.is_favorited ? 'در علاقه‌مندی‌ها' : 'افزودن به علاقه‌مندی‌ها';
            bump(favBtn);
            CINE.toast(data.is_favorited ? 'به علاقه‌مندی‌ها اضافه شد.' : 'از علاقه‌مندی‌ها حذف شد.', 'success');
        } catch (err) {
            CINE.toast(err.message || 'عملیات با خطا مواجه شد.', 'danger');
        } finally {
            favBtn.disabled = false;
        }
    });

    // ---------- کامنت ----------
    commentForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        if (!requireAuth()) return;

        const text = commentText.value.trim();
        if (!text) return;

        commentSubmitBtn.disabled = true;
        try {
            const comment = await CINE.api(`/api/movies/${movieId}/comments/`, {
                method: 'POST',
                body: JSON.stringify({ text }),
            });

            const emptyState = document.getElementById('no-comments-state');
            if (emptyState) emptyState.remove();

            const item = document.createElement('div');
            item.className = 'comment-item d-flex gap-3 fade-in-up';
            const initial = CINE.escapeHtml((comment.username || '?').charAt(0).toUpperCase());
            const created = new Date(comment.created_at);
            const formatted = isNaN(created) ? '' : created.toLocaleString('fa-IR');
            item.innerHTML = `
                <div class="comment-avatar">${initial}</div>
                <div class="flex-grow-1">
                    <div class="d-flex align-items-center justify-content-between">
                        <span class="fw-semibold">${CINE.escapeHtml(comment.username)}</span>
                        <span class="text-muted-cine small">${formatted}</span>
                    </div>
                    <p class="mb-0 mt-1 text-muted-cine">${CINE.escapeHtml(comment.text)}</p>
                </div>`;
            commentsList.prepend(item);

            if (commentsCountEl) {
                const current = parseInt((commentsCountEl.textContent.match(/\d+/) || [0])[0], 10) || 0;
                commentsCountEl.textContent = `(${current + 1})`;
            }

            commentText.value = '';
            CINE.toast('نظر شما ثبت شد.', 'success');
        } catch (err) {
            CINE.toast(err.message || 'ثبت نظر با خطا مواجه شد.', 'danger');
        } finally {
            commentSubmitBtn.disabled = false;
        }
    });
});
