/* =========================================================
   فیلم‌کده — ابزارهای مشترک جاوااسکریپت
   مدیریت وضعیت ورود (توکن در localStorage)، فراخوانی API، Toast و ناوبار.
   ========================================================= */

const CINE = (() => {
  const TOKEN_KEY = 'cine_token';
  const USERNAME_KEY = 'cine_username';

  function getToken() {
    return localStorage.getItem(TOKEN_KEY);
  }

  function getUsername() {
    return localStorage.getItem(USERNAME_KEY);
  }

  function isLoggedIn() {
    return !!getToken();
  }

  function setAuth(token, username) {
    localStorage.setItem(TOKEN_KEY, token);
    localStorage.setItem(USERNAME_KEY, username);
  }

  function clearAuth() {
    localStorage.removeItem(TOKEN_KEY);
    localStorage.removeItem(USERNAME_KEY);
  }

  async function api(path, options = {}) {
    const headers = Object.assign({ 'Content-Type': 'application/json' }, options.headers || {});
    const token = getToken();
    if (token) {
      headers['Authorization'] = `Token ${token}`;
    }
    const res = await fetch(path, Object.assign({}, options, { headers }));
    let data = null;
    try {
      data = await res.json();
    } catch (e) {
      data = null;
    }
    if (!res.ok) {
      const message = (data && (data.detail || firstErrorMessage(data))) || 'خطایی رخ داد. دوباره تلاش کنید.';
      const err = new Error(message);
      err.status = res.status;
      err.data = data;
      throw err;
    }
    return data;
  }

  function firstErrorMessage(data) {
    if (!data || typeof data !== 'object') return null;
    for (const key of Object.keys(data)) {
      const val = data[key];
      if (Array.isArray(val) && val.length) return val[0];
      if (typeof val === 'string') return val;
    }
    return null;
  }

  function toast(message, variant = 'danger') {
    const container = document.getElementById('cine-toast-container');
    if (!container) {
      alert(message);
      return;
    }
    const id = 'toast-' + Date.now();
    const iconMap = {
      success: 'bi-check-circle-fill',
      danger: 'bi-exclamation-triangle-fill',
      info: 'bi-info-circle-fill',
    };
    const el = document.createElement('div');
    el.id = id;
    el.className = 'toast toast-cine align-items-center border-0 mb-2 fade-in-up';
    el.setAttribute('role', 'alert');
    el.innerHTML = `
      <div class="d-flex">
        <div class="toast-body d-flex align-items-center gap-2">
          <i class="bi ${iconMap[variant] || iconMap.info} ${variant === 'success' ? 'text-success' : variant === 'danger' ? 'text-danger' : 'text-info'}"></i>
          <span>${message}</span>
        </div>
        <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="بستن"></button>
      </div>`;
    container.appendChild(el);
    const toastInstance = new bootstrap.Toast(el, { delay: 3500 });
    toastInstance.show();
    el.addEventListener('hidden.bs.toast', () => el.remove());
  }

  function renderNavbarAuth() {
    const slot = document.getElementById('nav-auth-slot');
    if (!slot) return;
    if (isLoggedIn()) {
      const username = getUsername() || 'کاربر';
      const initial = username.charAt(0).toUpperCase();
      slot.innerHTML = `
        <div class="dropdown">
          <button class="btn btn-ghost dropdown-toggle d-flex align-items-center gap-2" type="button" data-bs-toggle="dropdown" aria-expanded="false">
            <span class="comment-avatar" style="width:30px;height:30px;font-size:0.85rem;">${initial}</span>
            <span class="d-none d-sm-inline">${username}</span>
          </button>
          <ul class="dropdown-menu dropdown-menu-end" style="background:var(--c-surface); border:1px solid var(--c-border);">
            <li><button class="dropdown-item text-danger" id="nav-logout-btn"><i class="bi bi-box-arrow-right ms-2"></i>خروج از حساب</button></li>
          </ul>
        </div>`;
      const logoutBtn = document.getElementById('nav-logout-btn');
      if (logoutBtn) {
        logoutBtn.addEventListener('click', () => {
          clearAuth();
          toast('با موفقیت خارج شدید.', 'info');
          setTimeout(() => (window.location.href = '/'), 500);
        });
      }
    } else {
      slot.innerHTML = `
        <a href="/login/" class="btn btn-outline-cine btn-sm px-3">ورود</a>
        <a href="/register/" class="btn btn-cine btn-sm px-3">ثبت‌نام</a>`;
    }
  }

  function initNavbarScroll() {
    const nav = document.querySelector('.navbar-cine');
    if (!nav) return;
    window.addEventListener('scroll', () => {
      nav.classList.toggle('scrolled', window.scrollY > 8);
    });
  }

  function escapeHtml(str) {
    const div = document.createElement('div');
    div.textContent = str == null ? '' : String(str);
    return div.innerHTML;
  }

  document.addEventListener('DOMContentLoaded', () => {
    renderNavbarAuth();
    initNavbarScroll();
  });

  return { getToken, getUsername, isLoggedIn, setAuth, clearAuth, api, toast, renderNavbarAuth, escapeHtml };
})();
