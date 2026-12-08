'use strict';
document.documentElement.classList.add('js');
const menu = document.querySelector('.menu-toggle');
const navigation = document.querySelector('#navigation');
const closeMenu = () => { menu.setAttribute('aria-expanded', 'false'); navigation.classList.remove('open'); };
menu.addEventListener('click', () => {
  const open = menu.getAttribute('aria-expanded') === 'true';
  menu.setAttribute('aria-expanded', String(!open)); navigation.classList.toggle('open', !open);
});
navigation.querySelectorAll('a').forEach(a => a.addEventListener('click', closeMenu));
document.addEventListener('keydown', e => { if(e.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true'){closeMenu();menu.focus();} });
const filters = [...document.querySelectorAll('.filter')];
const cards = [...document.querySelectorAll('.product-card')];
filters.forEach(button => button.addEventListener('click', () => {
  filters.forEach(b => {const selected = b === button; b.classList.toggle('active', selected); b.setAttribute('aria-pressed',String(selected));});
  let count = 0;
  cards.forEach(card => {card.hidden = button.dataset.filter !== 'all' && card.dataset.category !== button.dataset.filter; if(!card.hidden) count++;});
  document.querySelector('#filter-status').textContent = `${count.toLocaleString('fa-IR')} محصول نمایش داده شد.`;
}));
const form = document.querySelector('#contact-form');
const fields = document.querySelector('#contact-fields');
const status = document.querySelector('#form-status');
fields.disabled = false;
const submitButton = form.querySelector('button[type="submit"]');
const endpoint = form.dataset.endpoint;
const configured = /^https:\/\/formspree\.io\/f\/[A-Za-z0-9]+$/.test(endpoint);
if (!configured) status.textContent = 'ارسال پیام در نسخه آزمایشی هنوز فعال نشده است.';
const requiredFields = [form.elements.name, form.elements.reply, form.elements.message];
requiredFields.forEach(field => field.addEventListener('input', () => field.setCustomValidity('')));
form.addEventListener('submit', async event => {
  event.preventDefault();
  if (submitButton.disabled) return;
  requiredFields.forEach(field => field.setCustomValidity(field.value.trim() ? '' : 'لطفاً این قسمت را کامل کنید.'));
  if (!form.reportValidity()) return;
  if (!configured) { status.textContent = 'ارسال پیام هنوز فعال نشده است. هیچ اطلاعاتی ارسال نشد.'; return; }
  const payload = new FormData(form);
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 20000);
  submitButton.disabled = true;
  fields.disabled = true;
  form.setAttribute('aria-busy', 'true');
  status.textContent = 'در حال ارسال پیام…';
  try {
    const response = await fetch(endpoint, {method: 'POST', body: payload, headers: {'Accept': 'application/json'}, signal: controller.signal, credentials: 'omit'});
    if (!response.ok) {
      status.textContent = response.status === 429 ? 'تعداد درخواست‌ها بیش از حد مجاز است. لطفاً کمی بعد دوباره تلاش کنید.' : 'ارسال پیام انجام نشد. لطفاً دوباره تلاش کنید.';
      return;
    }
    const result = await response.json();
    if (result.ok !== true) { status.textContent = 'دریافت پیام تأیید نشد. لطفاً بعداً دوباره تلاش کنید.'; return; }
    form.reset();
    status.textContent = 'پیام شما با موفقیت ثبت شد. از همراهی شما سپاسگزاریم.';
  } catch {
    status.textContent = 'دریافت پیام تأیید نشد. لطفاً اتصال اینترنت خود را بررسی کنید.';
  } finally {
    clearTimeout(timeout);
    fields.disabled = false;
    submitButton.disabled = false;
    form.removeAttribute('aria-busy');
  }
});
document.querySelectorAll('[data-contact-topic]').forEach(a => a.addEventListener('click', () => {
  form.elements.topic.value = a.dataset.contactTopic;
  if(a.dataset.product && !form.elements.message.value.trim()) form.elements.message.value = `سلام، لطفاً درباره ${a.dataset.product} اطلاعات بیشتری در اختیارم قرار دهید.\n`;
}));
