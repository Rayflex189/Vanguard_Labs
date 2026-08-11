/**
 * Vanguard Labs - Hero Typing Animation
 */
document.addEventListener('DOMContentLoaded', () => {
  const typingElement = document.getElementById('typing-text');
  if (!typingElement) return;

  const phrases = [
    "Building Tomorrow's Digital Experiences.",
    "Architecting Enterprise AI & RAG Engines.",
    "Engineering Secure LMS & CBT Systems.",
    "Designing High-Performance Django Applications.",
    "Crafting Category-Defining Digital Products."
  ];

  let phraseIndex = 0;
  let charIndex = 0;
  let isDeleting = false;
  const typeSpeed = 70;
  const deleteSpeed = 40;
  const delayBetweenPhrases = 2200;

  function type() {
    const currentPhrase = phrases[phraseIndex];

    if (isDeleting) {
      typingElement.textContent = currentPhrase.substring(0, charIndex - 1);
      charIndex--;
    } else {
      typingElement.textContent = currentPhrase.substring(0, charIndex + 1);
      charIndex++;
    }

    if (!isDeleting && charIndex === currentPhrase.length) {
      isDeleting = true;
      setTimeout(type, delayBetweenPhrases);
      return;
    }

    if (isDeleting && charIndex === 0) {
      isDeleting = false;
      phraseIndex = (phraseIndex + 1) % phrases.length;
      setTimeout(type, 400);
      return;
    }

    const nextSpeed = isDeleting ? deleteSpeed : typeSpeed;
    setTimeout(type, nextSpeed);
  }

  type();
});
