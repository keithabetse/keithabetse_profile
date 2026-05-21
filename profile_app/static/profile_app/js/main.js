/* ─── Nav scroll state ─── */
const nav = document.getElementById('nav');
window.addEventListener('scroll', () => {
  nav.classList.toggle('scrolled', window.scrollY > 40);
});

/* ─── Mobile burger ─── */
const burger = document.getElementById('burger');
const navLinks = document.querySelector('.nav-links');
burger?.addEventListener('click', () => {
  navLinks.style.display = navLinks.style.display === 'flex' ? 'none' : 'flex';
  if (navLinks.style.display === 'flex') {
    navLinks.style.flexDirection = 'column';
    navLinks.style.position = 'absolute';
    navLinks.style.top = '64px';
    navLinks.style.left = '0'; navLinks.style.right = '0';
    navLinks.style.background = 'rgba(10,10,10,.97)';
    navLinks.style.padding = '1.5rem 2rem';
    navLinks.style.borderBottom = '1px solid #1e1e1e';
  }
});

/* ─── Scroll reveal ─── */
const revealEls = document.querySelectorAll(
  '.skill-card, .timeline-item, .project-card, .education-block, .contact-info, .contact-form'
);
revealEls.forEach(el => el.classList.add('reveal'));

const observer = new IntersectionObserver((entries) => {
  entries.forEach((entry, i) => {
    if (entry.isIntersecting) {
      setTimeout(() => entry.target.classList.add('visible'), i * 80);
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.12 });

revealEls.forEach(el => observer.observe(el));

/* ─── AJAX Contact Form ─── */
const form = document.getElementById('contactForm');
const feedback = document.getElementById('form-feedback');

form?.addEventListener('submit', async (e) => {
  e.preventDefault();
  const btn = form.querySelector('.btn-submit');
  btn.textContent = 'Sending…';
  btn.disabled = true;

  const data = new FormData(form);

  try {
    const res = await fetch(form.action, {
      method: 'POST',
      headers: { 'X-Requested-With': 'XMLHttpRequest' },
      body: data,
    });
    const json = await res.json();

    feedback.style.display = 'block';
    if (json.success) {
      feedback.className = 'form-feedback success';
      feedback.textContent = '✓ Message sent! I\'ll get back to you soon.';
      form.reset();
    } else {
      feedback.className = 'form-feedback error';
      const errs = Object.values(json.errors || {}).flat().join(' ');
      feedback.textContent = '✗ ' + (errs || 'Something went wrong. Please try again.');
    }
  } catch {
    feedback.style.display = 'block';
    feedback.className = 'form-feedback error';
    feedback.textContent = '✗ Network error. Please try again.';
  } finally {
    btn.textContent = 'Send Message →';
    btn.disabled = false;
  }
});

/* ─── Auto-dismiss toasts ─── */
document.querySelectorAll('.toast').forEach(t => {
  setTimeout(() => t.remove(), 4000);
});

/* ─── Smooth active nav link highlight ─── */
const sections = document.querySelectorAll('section[id], header[id]');
const links = document.querySelectorAll('.nav-links a');

const sectionObserver = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      links.forEach(l => l.style.color = '');
      const active = document.querySelector(`.nav-links a[href="#${entry.target.id}"]`);
      if (active && !active.classList.contains('nav-cta')) {
        active.style.color = 'var(--accent)';
      }
    }
  });
}, { threshold: 0.5 });

sections.forEach(s => sectionObserver.observe(s));
