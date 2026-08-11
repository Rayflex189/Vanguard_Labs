/**
 * Vanguard Labs - Form Validation & Toast Notification System
 */
window.showToast = function (message, type = 'success') {
  const container = document.getElementById('toast-container');
  if (!container) return;

  const toast = document.createElement('div');
  toast.className = `toast-message flex items-center p-4 mb-3 rounded-xl backdrop-blur-md border shadow-xl transition-all duration-300 transform translate-y-2 ${
    type === 'success'
      ? 'bg-emerald-950/80 border-emerald-500/40 text-emerald-200'
      : 'bg-rose-950/80 border-rose-500/40 text-rose-200'
  }`;

  toast.innerHTML = `
    <div class="mr-3 flex-shrink-0">
      ${
        type === 'success'
          ? `<svg class="w-5 h-5 text-emerald-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"/></svg>`
          : `<svg class="w-5 h-5 text-rose-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>`
      }
    </div>
    <div class="text-sm font-medium pr-2">${message}</div>
  `;

  container.appendChild(toast);

  setTimeout(() => {
    toast.classList.add('opacity-0', '-translate-y-2');
    setTimeout(() => toast.remove(), 400);
  }, 4500);
};

document.addEventListener('DOMContentLoaded', () => {
  const contactForm = document.getElementById('contact-inquiry-form');
  if (!contactForm) return;

  // Budget selector pill sync
  const budgetBtns = document.querySelectorAll('.budget-option-btn');
  const budgetSelect = document.getElementById('id_project_budget');

  if (budgetBtns.length > 0 && budgetSelect) {
    budgetBtns.forEach((btn) => {
      btn.addEventListener('click', (e) => {
        e.preventDefault();
        budgetBtns.forEach((b) => b.classList.remove('budget-btn-active'));
        btn.classList.add('budget-btn-active');
        const val = btn.getAttribute('data-value');
        budgetSelect.value = val;
      });
    });
  }

  // Ajax Form submission
  contactForm.addEventListener('submit', (e) => {
    e.preventDefault();

    const submitBtn = contactForm.querySelector('button[type="submit"]');
    const originalText = submitBtn ? submitBtn.innerHTML : 'Submit';
    if (submitBtn) {
      submitBtn.disabled = true;
      submitBtn.innerHTML = `<svg class="animate-spin -ml-1 mr-3 h-5 w-5 text-white inline-block" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path></svg> Transmitting...`;
    }

    const formData = new FormData(contactForm);

    fetch(contactForm.action, {
      method: 'POST',
      body: formData,
      headers: {
        'X-Requested-With': 'XMLHttpRequest',
      },
    })
      .then((res) => res.json())
      .then((data) => {
        if (data.status === 'success') {
          showToast(data.message, 'success');
          contactForm.reset();
        } else {
          showToast(data.message || 'Please fix the errors in the form.', 'error');
        }
      })
      .catch((err) => {
        console.error(err);
        showToast('Connection error. Please try submitting again.', 'error');
      })
      .finally(() => {
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.innerHTML = originalText;
        }
      });
  });
});
