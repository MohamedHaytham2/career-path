const chipsEl = document.getElementById('chips');
const rolesEl = document.getElementById('roles');
const p1 = document.getElementById('p1');
const picked = new Set(['python', 'sql', 'docker']);
const labels = {};
const labelsEn = {};
let lang = 'en';
const T = {
  en: { pick_one: 'Pick at least one skill', missing: 'Still missing: ',
        none_shared: 'No skill in common with this path', all_core: 'Every core skill is already there',
        mark: 'Masar', sub: 'Your skills → the roles they fit · 14 paths', score_lbl: 'top-1 accuracy over 24 hand-written profiles',
        pick_h: 'Pick your skills', res_h: 'Roles that fit' },
  ar: { pick_one: 'اختار مهارة واحدة على الأقل', missing: 'اللي ناقصك: ',
        none_shared: 'مفيش مهارة مشتركة بينك وبين المسار ده', all_core: 'كل المهارات الأساسية موجودة',
        mark: 'مسار', sub: 'مهاراتك ← المسار اللي يناسبها · ١٤ مسار', score_lbl: 'دقة الترشيح الأول على ٢٤ بروفايل مكتوب بإيد',
        pick_h: 'اختار مهاراتك', res_h: 'المسارات المرشحة' },
};
const t = (k) => T[lang][k];

function el(tag, cls, text) { const n = document.createElement(tag); if (cls) n.className = cls; if (text !== undefined) n.textContent = text; return n; }

async function loadSkills() {
  const res = await fetch('/api/skills');
  const body = await res.json();
  chipsEl.textContent = '';
  body.skills.forEach((s) => {
    labels[s.key] = s.label;
    labelsEn[s.key] = s.label_en || s.label;
    const b = el('button', 'chip' + (picked.has(s.key) ? ' on' : ''), lang === 'en' ? (s.label_en || s.label) : s.label);
    b.addEventListener('click', () => {
      if (picked.has(s.key)) picked.delete(s.key); else picked.add(s.key);
      b.classList.toggle('on');
      rank();
    });
    chipsEl.append(b);
  });
}

async function rank() {
  const res = await fetch(`/api/rank?skills=${[...picked].join(',')}`);
  const body = await res.json();
  rolesEl.textContent = '';
  if (!body.roles.length || body.roles[0].score === 0) {
    rolesEl.append(el('li', 'empty', t('pick_one')));
    return;
  }
  body.roles.slice(0, 6).forEach((role, i) => {
    const li = el('li', i === 0 ? 'top1' : '');
    const mid = el('div');
    mid.append(el('h3', '', lang === 'en' ? (role.label_en || role.label) : role.label));
    const miss = el('p', 'miss');
    if (role.missing.length) {
      miss.append(document.createTextNode(t('missing')));
      role.missing.forEach((m, idx) => {
        const span = el('b', '', lang === 'en' ? (labelsEn[m] || labels[m] || m) : (labels[m] || m));
        miss.append(span);
        if (idx < role.missing.length - 1) miss.append(document.createTextNode(' · '));
      });
    } else {
      miss.append(document.createTextNode(role.score === 0 ? t('none_shared') : t('all_core')));
    }
    mid.append(miss);
    const bar = el('div', 'bar'); const fill = el('i');
    bar.append(fill);
    const right = el('div');
    right.append(el('div', 'pct', `${role.score}%`));
    right.append(bar);
    li.append(mid, right);
    rolesEl.append(li);
    requestAnimationFrame(() => { fill.style.width = `${Math.min(100, role.score)}%`; });
  });
}

async function results() {
  const res = await fetch('/api/results');
  const b = await res.json();
  p1.textContent = `${b.top1_pct}%`;
}

async function applyLang(next) {
  lang = next;
  const html = document.documentElement;
  html.lang = lang;
  html.dir = lang === 'ar' ? 'rtl' : 'ltr';
  document.querySelectorAll('.langs button').forEach((b) => b.classList.toggle('on', b.dataset.lang === lang));
  document.querySelectorAll('[data-i18n]').forEach((node) => {
    const key = node.dataset.i18n;
    if (typeof T[lang][key] === 'string') node.innerHTML = T[lang][key];
  });
  await loadSkills();
  rank();
}

document.querySelectorAll('.langs button').forEach((b) => b.addEventListener('click', () => { applyLang(b.dataset.lang); }));

applyLang('en');
results();
