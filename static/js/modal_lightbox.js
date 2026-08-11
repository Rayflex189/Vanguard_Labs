/**
 * Vanguard Labs - Image Gallery Lightbox Modal
 */
document.addEventListener('DOMContentLoaded', () => {
  const modal = document.getElementById('lightbox-modal');
  const modalImg = document.getElementById('lightbox-img');
  const modalCaption = document.getElementById('lightbox-caption');
  const modalClose = document.getElementById('lightbox-close');

  if (!modal || !modalImg) return;

  const galleryItems = document.querySelectorAll('.lightbox-trigger');

  galleryItems.forEach((item) => {
    item.addEventListener('click', (e) => {
      e.preventDefault();
      const src = item.getAttribute('data-full-src') || item.getAttribute('src');
      const caption = item.getAttribute('data-caption') || item.getAttribute('alt') || '';

      modalImg.src = src;
      if (modalCaption) modalCaption.textContent = caption;

      modal.classList.remove('hidden');
      modal.classList.add('flex');
      document.body.style.overflow = 'hidden';
    });
  });

  function closeModal() {
    modal.classList.add('hidden');
    modal.classList.remove('flex');
    document.body.style.overflow = '';
  }

  if (modalClose) {
    modalClose.addEventListener('click', closeModal);
  }

  modal.addEventListener('click', (e) => {
    if (e.target === modal) {
      closeModal();
    }
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && !modal.classList.contains('hidden')) {
      closeModal();
    }
  });
});
