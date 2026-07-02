// ==========================================================================
// تنظیمات کلی
// ==========================================================================
const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

// ==========================================================================
// افکت تایپ برای نقش‌ها در بخش خانه
// ==========================================================================
const roles = [
  'Python Developer',
  'Machine Learning Learner',
  'Web Designer',
  'Arduino Hobbyist'
];

const typedEl = document.getElementById('typed');

function typeLoop(){
  if (!typedEl) return;

  if (prefersReducedMotion){
    typedEl.textContent = roles[0];
    return;
  }

  let roleIndex = 0;
  let charIndex = 0;
  let deleting = false;

  function tick(){
    const current = roles[roleIndex];

    if (!deleting){
      charIndex++;
      typedEl.textContent = current.slice(0, charIndex);
      if (charIndex === current.length){
        deleting = true;
        setTimeout(tick, 1400);
        return;
      }
    } else {
      charIndex--;
      typedEl.textContent = current.slice(0, charIndex);
      if (charIndex === 0){
        deleting = false;
        roleIndex = (roleIndex + 1) % roles.length;
      }
    }
    setTimeout(tick, deleting ? 40 : 80);
  }
  tick();
}
typeLoop();

// ==========================================================================
// شماره‌گذاری خطوط (گاتر) — صرفاً برای حس ادیتور کد
// ==========================================================================
const gutter = document.getElementById('gutter');
if (gutter){
  const totalLines = 140;
  const frag = document.createDocumentFragment();
  for (let i = 1; i <= totalLines; i++){
    const div = document.createElement('div');
    div.textContent = i;
    frag.appendChild(div);
  }
  gutter.appendChild(frag);
}

// ==========================================================================
// منوی موبایل
// ==========================================================================
const menuToggle = document.getElementById('menuToggle');
const sidebar = document.getElementById('sidebar');
const overlay = document.getElementById('overlay');

function closeMenu(){
  sidebar.classList.remove('open');
  overlay.classList.remove('open');
  menuToggle.setAttribute('aria-expanded', 'false');
}
function openMenu(){
  sidebar.classList.add('open');
  overlay.classList.add('open');
  menuToggle.setAttribute('aria-expanded', 'true');
}

menuToggle?.addEventListener('click', () => {
  sidebar.classList.contains('open') ? closeMenu() : openMenu();
});
overlay?.addEventListener('click', closeMenu);

// ==========================================================================
// هماهنگی ناوبری، تب‌ها و بخش فعال هنگام اسکرول
// ==========================================================================
const sections = document.querySelectorAll('.pane');
const navLinks = document.querySelectorAll('.nav-link');
const tabs = document.querySelectorAll('.tab');

function setActiveSection(id){
  navLinks.forEach(link => {
    link.classList.toggle('active', link.dataset.section === id);
  });
  tabs.forEach(tab => {
    const isActive = tab.dataset.target === id;
    tab.classList.toggle('active', isActive);
    tab.setAttribute('aria-selected', isActive);
  });
}

const revealObserver = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting){
      entry.target.classList.add('in-view');
    }
  });
}, { threshold: 0.15 });

const navObserver = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting){
      setActiveSection(entry.target.id);
    }
  });
}, { threshold: 0.4, rootMargin: '-80px 0px -40% 0px' });

sections.forEach(section => {
  revealObserver.observe(section);
  navObserver.observe(section);
});

// کلیک روی تب‌ها هم اسکرول می‌کند
tabs.forEach(tab => {
  tab.addEventListener('click', () => {
    const target = document.getElementById(tab.dataset.target);
    target?.scrollIntoView({ behavior: prefersReducedMotion ? 'auto' : 'smooth' });
  });
});

// بستن منوی موبایل بعد از کلیک روی یک لینک
navLinks.forEach(link => {
  link.addEventListener('click', () => closeMenu());
});

// ==========================================================================
// ساعت زنده در نوار وضعیت
// ==========================================================================
const clockEl = document.getElementById('clock');
function updateClock(){
  if (!clockEl) return;
  const now = new Date();
  const h = String(now.getHours()).padStart(2, '0');
  const m = String(now.getMinutes()).padStart(2, '0');
  const s = String(now.getSeconds()).padStart(2, '0');
  clockEl.textContent = `${h}:${m}:${s}`;
}
updateClock();
setInterval(updateClock, 1000);

// ==========================================================================
// فرم تماس — چون این یک سایت استاتیک است، پیام از طریق mailto ارسال می‌شود
// ==========================================================================
const contactForm = document.getElementById('contactForm');
const formNote = document.getElementById('formNote');

contactForm?.addEventListener('submit', (e) => {
  e.preventDefault();

  const name = document.getElementById('name').value.trim();
  const email = document.getElementById('email').value.trim();
  const message = document.getElementById('message').value.trim();

  if (!name || !email || !message){
    formNote.textContent = '! لطفاً همه‌ی فیلدها را پر کنید';
    formNote.style.color = 'var(--accent-red)';
    return;
  }

  const subject = encodeURIComponent(`پیام جدید از ${name}`);
  const body = encodeURIComponent(`${message}\n\n— ${name} (${email})`);
  window.location.href = `mailto:aryanikbakht0011@gmail.com?subject=${subject}&body=${body}`;

  formNote.style.color = 'var(--accent-mint)';
  formNote.textContent = '✓ در حال باز کردن نرم‌افزار ایمیل شما...';
  contactForm.reset();
});
