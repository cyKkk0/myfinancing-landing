const search = document.querySelector('input[type=search]');
search?.addEventListener('input', () => {
  const query = search.value.trim().toLowerCase();
  for (const card of document.querySelectorAll('.card')) {
    card.hidden = !card.textContent.toLowerCase().includes(query);
  }
  document.querySelector('#empty').hidden = !!document.querySelector('.card:not([hidden])');
});

for (const code of document.querySelectorAll('pre code')) {
  const button = document.createElement('button');
  button.textContent = '复制';
  button.onclick = async () => {
    try {
      await navigator.clipboard.writeText(code.textContent.trimEnd());
      button.textContent = '已复制';
    } catch {
      button.textContent = '请手动复制';
    }
    setTimeout(() => button.textContent = '复制', 1800);
  };
  code.before(button);
}
