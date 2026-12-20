// Optional reader for the static C7 source windows. All URLs are fixed in the page.
'use strict';
(() => {
  const box = document.querySelector('#passage-search')
  const rows = [...document.querySelectorAll('details.window')]
  const count = document.querySelector('#result-count')
  const input = box.querySelector('input')
  const reset = box.querySelector('button')
  const fmt = (v) => v.toLowerCase().normalize('NFD').replace(/\p{M}/gu,'')
  const keywords = rows.map(r => fmt(r.querySelector('summary').textContent + ' ' + r.dataset.keys))
  function update() {
    const words = fmt(input.value.trim()).split(/\s+/).filter(Boolean)
    let visible = 0
    rows.forEach((row,i) => {
      const match = words.every(w => keywords[i].includes(w) || (/^[0-9]{1,5}$/.test(w) && Number(w) >= Number(row.dataset.from) && Number(w) <= Number(row.dataset.to)))
      row.hidden = !match
      visible += Number(match)
    })
    count.textContent = visible ? visible + ' of ' + rows.length + ' questions' : 'No question matched. Try a shorter word or the full heading index.'
  }
  input.addEventListener('input',update)
  reset.addEventListener('click',() => {
    input.value = ''
    rows.forEach(row=>row.open=false)
    update()
    input.focus()
  })
  for (const row of rows) {
    row.addEventListener('toggle',async () => {
      if (!row.open || row.dataset.loading) return
      const el = row.querySelector('.selection')
      const detail = row.querySelector('.check')
      const link = row.querySelector('a.pass')
      row.dataset.loading = '1'
      el.textContent = 'Opening the original wording…'
      try {
        const url = new URL(link.href)
        if (url.origin !== location.origin) throw Error()
        const res = await fetch(url,{credentials:'omit',referrerPolicy:'no-referrer',redirect:'error'})
        if (!res.ok) throw Error()
        const value = await res.json()
        const payload = new TextEncoder().encode(value.text)
        if (value.id !== row.id.slice(2) || value.sha256 !== row.dataset.sum || payload.length !== Number(row.dataset.size)) throw Error()
        if (globalThis.crypto?.subtle) {
          const got = await crypto.subtle.digest('SHA-256',payload)
          const hex = Array.from(new Uint8Array(got),c=>c.toString(16).padStart(2,'0')).join('')
          if (hex !== row.dataset.sum) throw Error()
          detail.textContent='Excerpt bytes match the listed SHA-256.'
        } else {
          detail.textContent='Length checked. This browser could not verify the digest.'
        }
        el.textContent=value.text
      } catch {
        el.textContent='This excerpt could not be loaded or verified. Open the source below and check the listed lines.'
        detail.textContent=''
        delete row.dataset.loading
      }
    })
  }
  function reveal() {
    const id=location.hash.slice(1)
    if (!/^q-[a-z0-9-]+$/.test(id)) return
    const row = document.getElementById(id)
    if (!row || !rows.includes(row)) return
    input.value=''
    update()
    row.open=true
    row.scrollIntoView()
  }
  window.addEventListener('hashchange',reveal)
  box.hidden=false
  update()
  reveal()
})()
