/**
 * Vanguard Labs - Interactive Drag & Drop Kanban Board
 */
document.addEventListener('DOMContentLoaded', () => {
  const taskCards = document.querySelectorAll('.kanban-card');
  const columns = document.querySelectorAll('.kanban-column');

  let draggedCard = null;

  taskCards.forEach((card) => {
    card.addEventListener('dragstart', (e) => {
      draggedCard = card;
      card.classList.add('opacity-50', 'scale-95');
      e.dataTransfer.setData('text/plain', card.getAttribute('data-task-id'));
    });

    card.addEventListener('dragend', () => {
      if (draggedCard) {
        draggedCard.classList.remove('opacity-50', 'scale-95');
        draggedCard = null;
      }
    });
  });

  columns.forEach((col) => {
    col.addEventListener('dragover', (e) => {
      e.preventDefault();
      col.classList.add('bg-violet-950/20', 'border-violet-500/40');
    });

    col.addEventListener('dragleave', () => {
      col.classList.remove('bg-violet-950/20', 'border-violet-500/40');
    });

    col.addEventListener('drop', (e) => {
      e.preventDefault();
      col.classList.remove('bg-violet-950/20', 'border-violet-500/40');

      const taskId = e.dataTransfer.getData('text/plain');
      const targetStatus = col.getAttribute('data-status');
      const card = document.querySelector(`.kanban-card[data-task-id="${taskId}"]`);

      if (card && targetStatus) {
        col.querySelector('.kanban-tasks-container').appendChild(card);

        // Send AJAX update to backend
        const formData = new FormData();
        formData.append('status', targetStatus);

        fetch(`/projects/task/${taskId}/update-status/`, {
          method: 'POST',
          body: formData,
          headers: {
            'X-Requested-With': 'XMLHttpRequest',
            'X-CSRFToken': getCsrfToken(),
          },
        })
          .then((res) => res.json())
          .then((data) => {
            if (data.status === 'success') {
              if (window.showToast) window.showToast(`Task status updated to ${targetStatus}`, 'success');
            }
          })
          .catch((err) => console.error(err));
      }
    });
  });

  function getCsrfToken() {
    const cookieValue = document.cookie
      .split('; ')
      .find((row) => row.startsWith('csrftoken='))
      ?.split('=')[1];
    return cookieValue || '';
  }
});
