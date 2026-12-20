'use strict'
// No remote scripts, analytics or storage. All search terms stay in the page.
const query = document.querySelector('#query')
if (query) {
  const box = document.querySelector('.searchbox')
  const rows = [...document.querySelectorAll('.topic')]
  const count = document.querySelector('.count')
  const update = () => {
    const words = query.value.toLowerCase().trim().split(/[^a-z0-9]+/).filter(Boolean)
    let n = 0
    for (const row of rows) {
      const text = (row.dataset.keywords + ' ' + row.textContent).toLowerCase()
      row.hidden = !words.every(w => text.includes(w))
      if (!row.hidden) n++
    }
    count.textContent = n ? n + ' of ' + rows.length + ' topics' : 'No matches. Try “retry”, “learning” or “shared evidence”.'
  }
  query.addEventListener('input', update)
  box.querySelector('button').addEventListener('click', () => {
    query.value = ''
    update()
    query.focus()
  })
  update()
  box.hidden = false
}

const route = document.querySelector('#link-mode')
if (route) {
  const group = document.querySelector('.demo')
  const verdict = document.querySelector('.verdict')
  const caption = document.querySelector('.outcome')
  const bar = document.querySelector('.bar')
  const show = () => {
    const choice = route.selectedOptions[0]
    const solved = Number(choice.dataset.score)
    const total = Number(choice.dataset.rows)
    verdict.textContent = solved + ' of ' + total + ' cases'
    caption.textContent = choice.dataset.note
    const bars = Array.from({length: total}, (_,i) => {
      const b = document.createElement('b')
      if (i >= solved) b.className = 'miss'
      return b
    })
    bar.replaceChildren(...bars)
  }
  route.addEventListener('change', show)
  show()
  group.hidden = false
}
