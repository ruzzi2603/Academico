/* ========== SISTEMA ACADÊMICO - main.js ========== */

document.addEventListener('DOMContentLoaded', () => {
  initNavHighlight();
  initTableSearch();
  initTableSort();
  initCountUp();
  initRowAnimations();
  initTooltips();
  initNavScroll();
  initGlowCursor();
});

/* ---- Active Nav Link ---- */
function initNavHighlight() {
  const path = window.location.pathname;
  document.querySelectorAll('.nav-link').forEach(link => {
    if (link.getAttribute('href') === path) {
      link.classList.add('active');
    }
  });
}

/* ---- Navbar scroll effect ---- */
function initNavScroll() {
  const nav = document.querySelector('.navbar');
  if (!nav) return;
  window.addEventListener('scroll', () => {
    if (window.scrollY > 20) {
      nav.style.borderBottomColor = 'rgba(0,212,255,0.15)';
    } else {
      nav.style.borderBottomColor = '';
    }
  }, { passive: true });
}

/* ---- Live Table Search ---- */
function initTableSearch() {
  const input = document.getElementById('table-search');
  if (!input) return;
  const table = document.querySelector('tbody');
  if (!table) return;

  input.addEventListener('input', () => {
    const q = input.value.toLowerCase().trim();
    const rows = table.querySelectorAll('tr');
    let visible = 0;

    rows.forEach((row, i) => {
      const text = row.textContent.toLowerCase();
      const match = !q || text.includes(q);
      row.style.display = match ? '' : 'none';
      if (match) {
        row.style.animationDelay = `${visible * 0.03}s`;
        visible++;
      }
    });

    // Show/hide empty state
    const emptyEl = document.getElementById('empty-search');
    if (emptyEl) {
      emptyEl.style.display = visible === 0 ? 'block' : 'none';
    }

    // Update count badge
    const badge = document.getElementById('row-count');
    if (badge) badge.textContent = visible + ' registro' + (visible !== 1 ? 's' : '');
  });
}

/* ---- Table Sort ---- */
function initTableSort() {
  const ths = document.querySelectorAll('thead th[data-sort]');
  ths.forEach(th => {
    th.addEventListener('click', () => {
      const table = th.closest('table');
      const tbody = table.querySelector('tbody');
      const col = parseInt(th.dataset.sort);
      const dir = th.dataset.dir === 'asc' ? -1 : 1;

      ths.forEach(t => { t.dataset.dir = ''; t.querySelector('.sort-icon').textContent = '↕'; });
      th.dataset.dir = dir === 1 ? 'asc' : 'desc';
      th.querySelector('.sort-icon').textContent = dir === 1 ? '↑' : '↓';

      const rows = Array.from(tbody.querySelectorAll('tr'));
      rows.sort((a, b) => {
        const aText = a.cells[col]?.textContent.trim().toLowerCase() || '';
        const bText = b.cells[col]?.textContent.trim().toLowerCase() || '';
        return aText.localeCompare(bText, 'pt', { numeric: true }) * dir;
      });

      rows.forEach((row, i) => {
        row.style.animationDelay = `${i * 0.02}s`;
        row.style.animation = 'none';
        row.offsetHeight; // reflow
        row.style.animation = '';
        tbody.appendChild(row);
      });
    });
  });
}

/* ---- Count-up animation for stat numbers ---- */
function initCountUp() {
  const els = document.querySelectorAll('.stat-number[data-count]');
  if (!els.length) return;

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (!entry.isIntersecting) return;
      const el = entry.target;
      const target = parseInt(el.dataset.count) || 0;
      let current = 0;
      const duration = 800;
      const step = target / (duration / 16);

      const timer = setInterval(() => {
        current = Math.min(current + step, target);
        el.textContent = Math.floor(current).toLocaleString('pt-BR');
        if (current >= target) clearInterval(timer);
      }, 16);

      observer.unobserve(el);
    });
  }, { threshold: 0.5 });

  els.forEach(el => observer.observe(el));
}

/* ---- Staggered row reveal on load ---- */
function initRowAnimations() {
  const rows = document.querySelectorAll('tbody tr');
  rows.forEach((row, i) => {
    row.style.animationDelay = `${Math.min(i * 0.04, 0.6)}s`;
  });
}

/* ---- Simple tooltip via title attr ---- */
function initTooltips() {
  // enhance native title tooltips with custom ones later if needed
}

/* ---- Subtle glow cursor on hero ---- */
function initGlowCursor() {
  const hero = document.querySelector('.hero');
  if (!hero) return;

  let glow = document.createElement('div');
  glow.style.cssText = `
    position: absolute;
    width: 400px;
    height: 400px;
    border-radius: 50%;
    background: radial-gradient(circle, rgba(0,212,255,0.06) 0%, transparent 70%);
    pointer-events: none;
    transform: translate(-50%, -50%);
    transition: left 0.1s ease, top 0.1s ease;
    z-index: 0;
  `;
  hero.style.position = 'relative';
  hero.style.overflow = 'hidden';
  hero.appendChild(glow);

  hero.addEventListener('mousemove', (e) => {
    const rect = hero.getBoundingClientRect();
    glow.style.left = (e.clientX - rect.left) + 'px';
    glow.style.top = (e.clientY - rect.top) + 'px';
    glow.style.opacity = '1';
  });

  hero.addEventListener('mouseleave', () => {
    glow.style.opacity = '0';
  });
}

/* ---- Keyboard shortcut: / focuses search ---- */
document.addEventListener('keydown', (e) => {
  if (e.key === '/' && document.activeElement.tagName !== 'INPUT') {
    e.preventDefault();
    const input = document.getElementById('table-search');
    if (input) input.focus();
  }
});
