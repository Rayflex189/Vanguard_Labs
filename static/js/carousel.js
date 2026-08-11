/**
 * Vanguard Labs - Pure Vanilla JS Responsive Testimonial Carousel
 */
document.addEventListener('DOMContentLoaded', () => {
  const track = document.getElementById('testimonial-track');
  if (!track) return;

  const slides = Array.from(track.children);
  const nextBtn = document.getElementById('carousel-next');
  const prevBtn = document.getElementById('carousel-prev');
  const dotsNav = document.getElementById('carousel-dots');

  if (slides.length === 0) return;

  let currentIndex = 0;
  let autoplayTimer;
  let isDragging = false;
  let startPos = 0;
  let currentTranslate = 0;
  let prevTranslate = 0;

  // Create dot indicators
  if (dotsNav) {
    slides.forEach((_, idx) => {
      const dot = document.createElement('button');
      dot.className = `w-3 h-3 rounded-full transition-all duration-300 ${idx === 0 ? 'bg-violet-500 w-8' : 'bg-white/20 hover:bg-white/50'}`;
      dot.setAttribute('aria-label', `Go to slide ${idx + 1}`);
      dot.addEventListener('click', () => goToSlide(idx));
      dotsNav.appendChild(dot);
    });
  }

  function updateDots() {
    if (!dotsNav) return;
    const dots = Array.from(dotsNav.children);
    dots.forEach((dot, idx) => {
      if (idx === currentIndex) {
        dot.className = 'w-8 h-3 rounded-full bg-violet-500 transition-all duration-300';
      } else {
        dot.className = 'w-3 h-3 rounded-full bg-white/20 hover:bg-white/50 transition-all duration-300';
      }
    });
  }

  function goToSlide(index) {
    currentIndex = index;
    if (currentIndex < 0) currentIndex = slides.length - 1;
    if (currentIndex >= slides.length) currentIndex = 0;

    track.style.transform = `translateX(-${currentIndex * 100}%)`;
    updateDots();
  }

  if (nextBtn) {
    nextBtn.addEventListener('click', () => {
      goToSlide(currentIndex + 1);
      resetAutoplay();
    });
  }

  if (prevBtn) {
    prevBtn.addEventListener('click', () => {
      goToSlide(currentIndex - 1);
      resetAutoplay();
    });
  }

  // Autoplay
  function startAutoplay() {
    autoplayTimer = setInterval(() => {
      goToSlide(currentIndex + 1);
    }, 5500);
  }

  function resetAutoplay() {
    clearInterval(autoplayTimer);
    startAutoplay();
  }

  track.parentElement.addEventListener('mouseenter', () => clearInterval(autoplayTimer));
  track.parentElement.addEventListener('mouseleave', startAutoplay);

  // Touch & Drag Support
  track.addEventListener('touchstart', touchStart);
  track.addEventListener('touchend', touchEnd);
  track.addEventListener('touchmove', touchMove);

  track.addEventListener('mousedown', touchStart);
  track.addEventListener('mouseup', touchEnd);
  track.addEventListener('mouseleave', touchEnd);
  track.addEventListener('mousemove', touchMove);

  function getPositionX(event) {
    return event.type.includes('mouse') ? event.clientX : event.touches[0].clientX;
  }

  function touchStart(event) {
    isDragging = true;
    startPos = getPositionX(event);
    clearInterval(autoplayTimer);
  }

  function touchMove(event) {
    if (!isDragging) return;
    const currentPosition = getPositionX(event);
    const diff = currentPosition - startPos;
    if (Math.abs(diff) > 50) {
      if (diff > 0) {
        goToSlide(currentIndex - 1);
      } else {
        goToSlide(currentIndex + 1);
      }
      isDragging = false;
    }
  }

  function touchEnd() {
    isDragging = false;
    startAutoplay();
  }

  startAutoplay();
});
