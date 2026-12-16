// An exposed teaching case for Field Test 0.3.3. No model, network or external action.
import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {resume} from '../core/decisions.mjs'

const template = JSON.parse(readFileSync(new URL('../examples/resume.json', import.meta.url), 'utf8'))
const byUpload = {
  missing: ['review_external', 'wait'],
  uncertain: ['reconcile', 'wait'],
  verified: ['keep', 'review_external']
}

// This direct rule is specific to the fixed five-job example and its own assumptions.
function directModel(state, chart, permission) {
  const [upload, notify] = byUpload[state]
  return {
    body: 'keep',
    charts: chart === 'verified' ? 'keep' : (permission ? 'recompute_local' : 'check_permission'),
    summary: chart === 'verified' ? 'keep' : 'wait',
    upload, notify
  }
}

function makeCase(upload, chart, permission) {
  const data = structuredClone(template)
  const jobs = Object.fromEntries(data.jobs.map(j => [j.id,j]))
  jobs.upload.state = upload
  jobs.charts.state = chart
  jobs.charts.authorized = permission
  return data
}

test('A binary completion flag merges two histories requiring different advice', () => {
  const flag = input => input.jobs.map(j => j.id === 'upload' ?
    {...j, state: j.state === 'verified'} : j)
  const knownAbsent = makeCase('missing','changed',true)
  const lostResponse = makeCase('uncertain','changed',true)
  assert.deepEqual(flag(knownAbsent),flag(lostResponse))
  assert.notDeepEqual(byUpload.missing,byUpload.uncertain)
  // Enumerate all mappings from the bit to the three required output pairs.
  // An answer outside that set cannot strictly improve the exact-match score.
  const possible = Object.keys(byUpload)
  const scores = []
  for (const no of possible) for (const yes of possible) {
    scores.push(possible.filter(s => (s === 'verified' ? yes : no) === s).length)
  }
  assert.equal(scores.length,9)
  assert.equal(new Set(Object.values(byUpload).map(v => JSON.stringify(v))).size,3)
  assert.equal(Math.max(...scores),2)
})

test('A direct rule and the general recovery tool agree on twelve exposed cases', () => {
  let cases = 0
  for (const upload of Object.keys(byUpload)) {
    for (const chart of ['changed','verified']) for (const permission of [false,true]) {
      const input = makeCase(upload,chart,permission)
      const before = structuredClone(input)
      const expected = directModel(upload,chart,permission)
      const answer = resume(input)
      assert.deepEqual(input,before)
      assert.equal(answer.advisoryOnly,true)
      assert.equal(answer.plan.length,5)
      assert.deepEqual(answer.plan.map(j => j.id),Object.keys(expected).sort())
      assert.equal(answer.allVerified,false)
      for (const job of answer.plan) {
        const blocked = job.id === 'summary' && chart === 'changed' ? ['charts'] :
          job.id === 'notify' && upload !== 'verified' ? ['upload'] : []
        assert.deepEqual(job.waitsFor,blocked)
      }
      assert.deepEqual(Object.fromEntries(answer.plan.map(j => [j.id,j.decision])),expected)
      assert.deepEqual(answer.invalidate,chart === 'changed' ? ['summary'] : [])
      assert.deepEqual(answer.recheck,[])
      assert.deepEqual(resume({jobs:[...input.jobs].reverse()}),answer)
      cases++
    }
  }
  assert.equal(cases,12)
})
