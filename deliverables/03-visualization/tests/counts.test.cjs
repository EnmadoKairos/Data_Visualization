const test = require('node:test')
const assert = require('node:assert/strict')
const { createHash } = require('node:crypto')
const { readFileSync } = require('node:fs')
const { join } = require('node:path')
const { bandCounts, binsFor, sum } = require('../src/counts.js')
const oracle = require('./oracle.json')
const html = readFileSync(join(__dirname,'../index.html'),'utf8')
const data = JSON.parse(html.match(/id="evidence">([^<]+)<\/script>/)[1])
const count = (k,l,h) => bandCounts(data[k], l, h, data.step)

for (const k of ['payload','debris']) {
  test(k + ' · 20,100 ranges match direct comparisons of individual heights', () => {
    const hash = createHash('sha256')
    for (let l=0;l<2000;l+=10) {
      for (let h=l+10;h<=2000;h+=10) {
        const [a,b,c] = count(k,l,h)
        assert.ok(0<=a && a<=b && b<=c && c<=data[k].n)
        hash.update([a,b,c].join(',')+'\n')
      }
    }
    assert.equal(hash.digest('hex'), oracle[k])
    assert.deepEqual(count(k,0,2000),Array(3).fill(data[k].n))
    assert.deepEqual(count(k,0,100),[0,0,0])
    assert.equal(sum(binsFor(data[k],data.step)),data[k].n)
  })
}

test('published examples and independent exclusions', () => {
  assert.deepEqual(count('debris',700,900),[2662,4669,6688])
  assert.deepEqual(count('payload',400,500),[10336,10511,10746])
  const p = binsFor(data.payload,data.step,true)
  const d = binsFor(data.debris,data.step,true)
  assert.deepEqual([p[4],sum(p),p.indexOf(Math.max(...p))],[875,6322,5])
  assert.deepEqual([d[7]+d[8],sum(d),d.indexOf(Math.max(...d))],[3089,7519,7])
})

test('contact, upper edge, invalid ranges', () => {
  const x = {pairs:[[0,1,1],[1,1,1],[1,3,1],[2,2,1]],mid:[1,1,2,0]}
  assert.deepEqual(bandCounts(x,10,20,10),[1,1,3])
  for (const [a,b] of [[-10,20],[0,21],[100,100],[100,20],[500,2010]]) {
    assert.throws(()=>count('debris',a,b),RangeError)
  }
})
