/**
 * Vanguard Labs - Portfolio Instant Search & Category Filtering
 */
document.addEventListener('DOMContentLoaded', () => {
  const filterBtns = document.querySelectorAll('.portfolio-filter-btn');
  const projectCards = document.querySelectorAll('.project-card');
  const searchInput = document.getElementById('portfolio-search-input');
  const projectGrid = document.getElementById('portfolio-grid');

  let activeCategory = 'all';

  function filterProjects() {
    const query = searchInput ? searchInput.value.toLowerCase().trim() : '';

    projectCards.forEach((card) => {
      const cardCategory = card.getAttribute('data-category');
      const cardTitle = (card.getAttribute('data-title') || '').toLowerCase();
      const cardClient = (card.getAttribute('data-client') || '').toLowerCase();
      const cardTech = (card.getAttribute('data-tech') || '').toLowerCase();

      const matchesCategory = activeCategory === 'all' || cardCategory === activeCategory;
      const matchesSearch = !query || cardTitle.includes(query) || cardClient.includes(query) || cardTech.includes(query);

      if (matchesCategory && matchesSearch) {
        card.style.display = 'block';
        card.classList.add('animate-fadeIn');
      } else {
        card.style.display = 'none';
      }
    });
  }

  filterBtns.forEach((btn) => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      filterBtns.forEach((b) => b.classList.remove('filter-active'));
      btn.classList.add('filter-active');

      activeCategory = btn.getAttribute('data-filter') || 'all';
      filterProjects();
    });
  });

  if (searchInput) {
    searchInput.addEventListener('input', () => {
      filterProjects();
    });
  }

  // Navbar Instant Search Suggestion Box
  const navSearchInput = document.getElementById('nav-search-input');
  const navSearchDropdown = document.getElementById('nav-search-dropdown');

  if (navSearchInput && navSearchDropdown) {
    let debounceTimer;

    navSearchInput.addEventListener('input', (e) => {
      clearTimeout(debounceTimer);
      const query = e.target.value.trim();

      if (query.length < 2) {
        navSearchDropdown.classList.add('hidden');
        return;
      }

      debounceTimer = setTimeout(() => {
        fetch(`/search/?q=${encodeURIComponent(query)}&format=json`, {
          headers: { 'X-Requested-With': 'XMLHttpRequest' }
        })
          .then((res) => res.json())
          .then((data) => {
            let html = '';
            if (data.projects.length > 0) {
              html += '<div class="px-4 py-2 text-xs font-semibold text-violet-400 uppercase tracking-wider">Projects</div>';
              data.projects.forEach((p) => {
                html += `<a href="${p.url}" class="block px-4 py-2 text-sm text-slate-200 hover:bg-violet-600/20 hover:text-white transition-colors">${p.title} <span class="text-xs text-slate-400">(${p.category})</span></a>`;
              });
            }

            if (data.services.length > 0) {
              html += '<div class="px-4 py-2 text-xs font-semibold text-blue-400 uppercase tracking-wider">Services</div>';
              data.services.forEach((s) => {
                html += `<a href="${s.url}" class="block px-4 py-2 text-sm text-slate-200 hover:bg-blue-600/20 hover:text-white transition-colors">${s.title}</a>`;
              });
            }

            if (data.posts.length > 0) {
              html += '<div class="px-4 py-2 text-xs font-semibold text-emerald-400 uppercase tracking-wider">Blog Articles</div>';
              data.posts.forEach((post) => {
                html += `<a href="${post.url}" class="block px-4 py-2 text-sm text-slate-200 hover:bg-emerald-600/20 hover:text-white transition-colors">${post.title}</a>`;
              });
            }

            if (!html) {
              html = '<div class="px-4 py-3 text-sm text-slate-400">No matching results found</div>';
            }

            navSearchDropdown.innerHTML = html;
            navSearchDropdown.classList.remove('hidden');
          })
          .catch((err) => console.error(err));
      }, 250);
    });

    document.addEventListener('click', (e) => {
      if (!navSearchInput.contains(e.target) && !navSearchDropdown.contains(e.target)) {
        navSearchDropdown.classList.add('hidden');
      }
    });
  }
});
