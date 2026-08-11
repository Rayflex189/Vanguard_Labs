/**
 * Vanguard Labs - Animated Statistic Counters
 */
document.addEventListener('DOMContentLoaded', () => {
  const counterElements = document.querySelectorAll('.stat-counter');
  if (counterElements.length === 0) return;

  const observerOptions = {
    threshold: 0.5,
  };

  const counterObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        const counter = entry.target;
        const targetValue = parseInt(counter.getAttribute('data-target') || '0', 10);
        const duration = 2000; // ms
        const stepTime = 30; // ms
        const steps = duration / stepTime;
        const increment = targetValue / steps;
        let currentValue = 0;

        const timer = setInterval(() => {
          currentValue += increment;
          if (currentValue >= targetValue) {
            counter.textContent = targetValue;
            clearInterval(timer);
          } else {
            counter.textContent = Math.floor(currentValue);
          }
        }, stepTime);

        observer.unobserve(counter);
      }
    });
  }, observerOptions);

  counterElements.forEach((el) => counterObserver.observe(el));
});
