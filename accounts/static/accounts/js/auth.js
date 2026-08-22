document.addEventListener('DOMContentLoaded', () => {

    function getNextUrl() {
        const params = new URLSearchParams(window.location.search);
        return params.get('next') || '/';
    }

    function showAlert(el, message) {
        if (!el) return;
        el.textContent = message;
        el.classList.remove('d-none');
    }

    function hideAlert(el) {
        if (!el) return;
        el.classList.add('d-none');
    }

    function setLoading(btn, loading, loadingText) {
        if (!btn) return;
        btn.disabled = loading;
        const span = btn.querySelector('.btn-text');
        if (!span) return;
        if (loading) {
            btn.dataset.originalText = span.textContent;
            span.innerHTML = `<span class="spinner-border spinner-border-sm ms-2" role="status"></span>${loadingText}`;
        } else {
            span.textContent = btn.dataset.originalText || span.textContent;
        }
    }

    // ---------- فرم ورود ----------
    const loginForm = document.getElementById('login-form');
    if (loginForm) {
        const alertEl = document.getElementById('login-alert');
        const submitBtn = document.getElementById('login-submit-btn');

        loginForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            hideAlert(alertEl);

            const username = document.getElementById('username').value.trim();
            const password = document.getElementById('password').value;

            if (!username || !password) {
                showAlert(alertEl, 'لطفاً نام کاربری و رمز عبور را وارد کن.');
                return;
            }

            setLoading(submitBtn, true, 'در حال ورود...');
            try {
                const data = await CINE.api('/api/auth/login/', {
                    method: 'POST',
                    body: JSON.stringify({ username, password }),
                });
                CINE.setAuth(data.token, data.username);
                CINE.toast(`خوش اومدی ${data.username} 👋`, 'success');
                setTimeout(() => (window.location.href = getNextUrl()), 500);
            } catch (err) {
                showAlert(alertEl, err.message || 'ورود ناموفق بود.');
                setLoading(submitBtn, false);
            }
        });
    }

    // ---------- فرم ثبت‌نام ----------
    const registerForm = document.getElementById('register-form');
    if (registerForm) {
        const alertEl = document.getElementById('register-alert');
        const submitBtn = document.getElementById('register-submit-btn');

        registerForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            hideAlert(alertEl);

            const username = document.getElementById('username').value.trim();
            const email = document.getElementById('email').value.trim();
            const password = document.getElementById('password').value;
            const password2 = document.getElementById('password2').value;

            if (username.length < 3) {
                showAlert(alertEl, 'نام کاربری باید حداقل ۳ کاراکتر باشه.');
                return;
            }
            if (password.length < 6) {
                showAlert(alertEl, 'رمز عبور باید حداقل ۶ کاراکتر باشه.');
                return;
            }
            if (password !== password2) {
                showAlert(alertEl, 'رمز عبور و تکرار آن یکسان نیستند.');
                return;
            }

            setLoading(submitBtn, true, 'در حال ساخت حساب...');
            try {
                const data = await CINE.api('/api/auth/register/', {
                    method: 'POST',
                    body: JSON.stringify({ username, email, password }),
                });
                CINE.setAuth(data.token, data.username);
                CINE.toast(`حساب با موفقیت ساخته شد. خوش اومدی ${data.username}!`, 'success');
                setTimeout(() => (window.location.href = '/'), 500);
            } catch (err) {
                showAlert(alertEl, err.message || 'ثبت‌نام ناموفق بود.');
                setLoading(submitBtn, false);
            }
        });
    }
});
