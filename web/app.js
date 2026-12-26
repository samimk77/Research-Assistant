const form = document.querySelector('#research-form');
const topicInput = document.querySelector('#topic');
const submitButton = document.querySelector('#submit-button');
const progress = document.querySelector('#progress');
const errorBox = document.querySelector('#error');
const results = document.querySelector('#results');
const stages = [...document.querySelectorAll('.stage')];

function renderMarkdown(value) {
  const escapeHtml = (text) => text.replace(/[&<>"']/g, (char) => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
  })[char]);
  const inline = (text) => escapeHtml(text.replace(/<br\s*\/?\s*>/gi, '\n'))
    .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
    .replace(/(^|[\s(])\*([^*\n]+)\*(?=[\s).,!?:;]|$)/g, '$1<em>$2</em>')
    .replace(/`([^`]+)`/g, '<code>$1</code>');

  const lines = String(value || '').replace(/\r/g, '').split('\n');
  const html = [];
  let paragraph = [];
  let listType = null;
  const flushParagraph = () => {
    if (paragraph.length) html.push(`<p>${inline(paragraph.join(' '))}</p>`);
    paragraph = [];
  };
  const closeList = () => {
    if (listType) html.push(`</${listType}>`);
    listType = null;
  };
  const isTableDivider = (line) => /^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$/.test(line);
  const tableCells = (line) => line.trim().replace(/^\||\|$/g, '').split('|').map((cell) => cell.trim());

  for (let i = 0; i < lines.length; i += 1) {
    const line = lines[i].trim();
    if (!line) { flushParagraph(); closeList(); continue; }
    if (/^\s*---+\s*$/.test(line)) { flushParagraph(); closeList(); html.push('<hr>'); continue; }
    const heading = line.match(/^(#{1,6})\s+(.+)$/);
    if (heading) {
      flushParagraph(); closeList();
      const level = Math.min(heading[1].length, 4) + 1;
      html.push(`<h${level}>${inline(heading[2])}</h${level}>`);
      continue;
    }
    if (line.includes('|') && i + 1 < lines.length && isTableDivider(lines[i + 1])) {
      flushParagraph(); closeList();
      const headers = tableCells(line);
      i += 2;
      const rows = [];
      while (i < lines.length && lines[i].trim().includes('|')) {
        rows.push(tableCells(lines[i]));
        i += 1;
      }
      i -= 1;
      html.push(`<div class="table-scroll"><table><thead><tr>${headers.map((cell) => `<th>${inline(cell)}</th>`).join('')}</tr></thead><tbody>${rows.map((row) => `<tr>${headers.map((_, index) => `<td>${inline(row[index] || '')}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`);
      continue;
    }
    const item = line.match(/^\s*(?:[-*+]\s+|(\d+)\.\s+)(.*)$/);
    if (item) {
      flushParagraph();
      const type = item[1] ? 'ol' : 'ul';
      if (listType !== type) { closeList(); html.push(`<${type}>`); listType = type; }
      html.push(`<li>${inline(item[2])}</li>`);
      continue;
    }
    closeList();
    paragraph.push(line);
  }
  flushParagraph(); closeList();
  return html.join('');
}

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const topic = topicInput.value.trim();
  if (!topic) return;

  errorBox.classList.add('hidden');
  results.classList.add('hidden');
  progress.classList.remove('hidden');
  submitButton.disabled = true;
  stages.forEach((stage, index) => {
    stage.classList.toggle('active', index === 0);
    stage.classList.remove('done');
  });

  let stageIndex = 0;
  const stageTimer = setInterval(() => {
    if (stageIndex < stages.length - 1) {
      stages[stageIndex].classList.remove('active');
      stages[stageIndex].classList.add('done');
      stageIndex += 1;
      stages[stageIndex].classList.add('active');
    }
  }, 12000);

  try {
    const response = await fetch('/api/research', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ topic })
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || 'Research could not be completed.');

    document.querySelector('#report').innerHTML = renderMarkdown(data.report);
    document.querySelector('#feedback').innerHTML = renderMarkdown(data.feedback);
    document.querySelector('#search-results').textContent = data.search_results || '';
    document.querySelector('#scraped-content').textContent = data.scraped_content || '';
    stages.forEach((stage) => { stage.classList.remove('active'); stage.classList.add('done'); });
    results.classList.remove('hidden');
    results.scrollIntoView({ behavior: 'smooth', block: 'start' });
  } catch (error) {
    errorBox.textContent = error.message;
    errorBox.classList.remove('hidden');
  } finally {
    clearInterval(stageTimer);
    progress.classList.add('hidden');
    submitButton.disabled = false;
  }
});

document.querySelector('#new-search').addEventListener('click', () => {
  results.classList.add('hidden');
  topicInput.focus();
  window.scrollTo({ top: 0, behavior: 'smooth' });
});
