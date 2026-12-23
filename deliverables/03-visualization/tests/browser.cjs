// Run from a local checkout. Only the single generated file is served.
const { chromium, firefox } = require('playwright')
const { createServer } = require('node:http')
const { readFileSync, mkdirSync, existsSync } = require('node:fs')
const { resolve } = require('node:path')
const { pathToFileURL } = require('node:url')
const assert = require('node:assert/strict')
const {bandCounts,binsFor} = require('../src/counts.js')
const gecko = process.env.ENGINE === 'firefox'
const out = resolve(__dirname, '../.test-output', gecko ? 'firefox' : '.')
mkdirSync(out,{recursive:true})
const file = process.argv[2] ? resolve(process.argv[2]) : resolve(__dirname,'../index.html')
const html = readFileSync(file)
const server = createServer((req,res) => {
  if(req.url !== '/') return res.writeHead(404).end()
  res.writeHead(200,{'Content-Type':'text/html; charset=utf-8'}).end(html)
})

async function run() {
  const chrome = 'C:/Program Files/Google/Chrome/Application/chrome.exe'
  const executablePath = process.env.BROWSER_PATH || (existsSync(chrome) ? chrome : undefined)
  const browser = gecko ? await firefox.launch() : await chromium.launch({executablePath})
  try {
    console.log(gecko ? 'Firefox' : 'Chromium', browser.version())
    const page = await browser.newPage({viewport:{width:1366,height:960}})
    const errors = [], requests = []
    page.on('pageerror',e=>errors.push(e.message))
    page.on('console',m=>{ if(m.type()==='error') errors.push(m.text()) })
    page.on('request',req=>requests.push(req.url()))
    const url = 'http://127.0.0.1:'+server.address().port+'/'
    await page.goto(url)
    const el = selector => page.locator(selector)
    const snap = name => page.screenshot({path:resolve(out,name+'.png')})
    const chapter = async id => {await page.evaluate(id=>document.getElementById(id).scrollIntoView(),id)}
    const view = (width,height) => page.setViewportSize({width,height})
    const audit = async () => {
      const result = await page.evaluate(async () => (await axe.run()).violations.map(v=>[v.id,v.nodes.slice(0,3).map(n=>n.target)]))
      console.log('axe violations', JSON.stringify(result))
      return result
    }
    const d = JSON.parse(await el('#evidence').textContent())
    const formatted = n => n.toLocaleString('en-US')
    const check = async (lo,hi) => {
      assert.equal(await el('#lo').inputValue(),String(lo))
      assert.equal(await el('#hi').inputValue(),String(hi))
      for (const k of ['payload','debris']) {
        const actual = await el('#answer .'+k).evaluateAll(cells=>cells.map(c=>c.firstChild.textContent.trim()))
        assert.deepEqual(actual,bandCounts(d[k],lo,hi,d.step).map(formatted))
      }
      const strips = await el('.strip').evaluateAll(list=>list.map(r=>Math.round(
        Number(r.getAttribute('width'))*2000/(r.ownerSVGElement.clientWidth-63))))
      assert.deepEqual(strips,[hi-lo,hi-lo,hi-lo,hi-lo])
    }
    const layout = async () => {
      const bad = await page.evaluate(()=>[...document.querySelectorAll('svg.plot,table,nav,.controls,header')].filter(e=>{
        const r=e.getBoundingClientRect()
        return r.left < -1 || r.right > innerWidth+1 || e.scrollWidth > e.clientWidth+1
      }).map(e=>[e.id || e.tagName,e.scrollWidth,e.clientWidth]))
      assert.deepEqual(bad,[])
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth),true)
    }
    await check(700,900)
    assert.match(await el('#methods').textContent(), /Neither counts annual entry events/)
    await layout()
    await snap('desktop')
    await chapter('peaks')
    await snap('peaks')
    await chapter('band')
    await snap('band')
    assert.match(await el('#rank-example').innerText(), /98 objects with a median midpoint of 844\.75 km/)
    assert.equal(await el('.lesson svg circle').count(),3)
    assert.match(await el('.lesson figcaption').innerText(), /Three hypothetical orbits/)
    assert.match(await el('.lesson figcaption').innerText(), /stays at 700–900 km when you change/)
    assert.deepEqual(await el('#rows thead tr th:last-child').allTextContents(), ['Objects', 'Objects'])
    assert.equal(await el('.legend:visible').count(),0)
    await el('.tools').evaluate(e=>e.scrollIntoView())
    await snap('selection')
    await chapter('groups')
    await el('#toggle-payload').click()
    await el('#toggle-debris').click()
    await snap('groups')
    assert.match(await el('#legend-payload').innerText(), /Original · 17,470[\s\S]*Remaining · 6,322/)
    assert.match(await el('#legend-debris').innerText(), /Original · 9,825[\s\S]*Remaining · 7,519/)
    await page.addScriptTag({path:require.resolve('axe-core/axe.min.js')})
    const issues = await audit()
    assert.match(await el('#summary-payload').innerText(),/875 of 6,322 .*500–600/)
    assert.match(await el('#summary-debris').innerText(),/3,089 of 7,519 .*700–800/)
    await el('#toggle-payload').press('Space')
    assert.match(await el('#summary-payload').innerText(),/10,511 of 17,470/)
    assert.equal(await el('#toggle-debris').getAttribute('aria-pressed'),'true')
    await el('#toggle-debris').click()
    await check(700,900)

    await chapter('edge')
    await snap('edge')
    await el('#model summary').first().press('Enter')
    await el('#fractions svg').waitFor()
    await chapter('model')
    await snap('model')
    assert.equal(await el('#time-data tbody tr').count(),20)
    const bars = await el('#fractions rect').evaluateAll(rs=>rs.map(r=>Math.round(r.height.baseVal.value/.52)))
    assert.deepEqual(bars,d.fractions)
    const crossing = await el('#crossing tbody tr').allInnerTexts()
    for (const [i,k] of ['payload','debris','rocket_body','unknown'].entries()) {
      const {contained:n,crossing:c} = d.boundary[k]
      assert.deepEqual(crossing[i].split('\t').slice(1,4),[n,c,n+c].map(formatted))
    }
    await chapter('history')
    await snap('history')
    assert.deepEqual(await el('#annual td').allInnerTexts(),d.years.map(formatted))
    await chapter('peaks')
    const plot=el('#profile-payload')
    const box=await plot.boundingBox()
    await plot.hover({position:{x:43+(box.width-63)*.225,y:82}})
    assert.match(await el('#probe').innerText(),/10,511/)
    await plot.click({position:{x:43+(box.width-63)*.225,y:82}})
    await plot.hover({position:{x:43+(box.width-63)*.325,y:82}})
    await check(400,500)
    assert.match(await el('#take').innerText(),/400–500/)
    for (const k of ['payload','debris']) {
      const slider=el('#profile-'+k)
      const bins=binsFor(d[k],10)
      await slider.press('Home')
      for (let i=0;i<20;i++) {
        if(i) await slider.press('ArrowRight')
        assert.equal(await slider.getAttribute('aria-valuenow'),String(i))
        assert.ok((await slider.getAttribute('aria-valuetext')).includes(' '+formatted(bins[i])+' ('))
      }
    }
    await el('#take').click()
    await check(1900,2000)
    await el('#points').press('Space')
    await page.waitForFunction(()=>getComputedStyle(document.querySelector('.interval')).transform.startsWith('matrix(0,'))
    await el('#lines').click()
    await page.waitForFunction(()=>getComputedStyle(document.querySelector('.interval')).transform==='none')
    for (const preset of [[400,500],[700,900],[0,2000]]) {
      await el('[data-range="'+preset+'"]').click()
      await check(...preset)
    }
    await el('#hi').selectOption('1950')
    await check(0,1950)
    assert.equal(await el('#answer .payload small').first().textContent(),'>99.9%')
    await el('#hi').selectOption('100')
    await check(0,100)
    assert.match(await el('#answer p').innerText(),/No selected paths/)
    await el('#hi').selectOption('1310')
    await el('#lo').selectOption('370')
    await el('#lo').press('ArrowDown')
    await check(380,1310)
    assert.ok(await el('#hi option[value="380"]').isDisabled())
    assert.ok(await el('#lo option[value="1310"]').isDisabled())
    for(const k of ['payload','debris']) {
      await chapter('band')
      const r=await el('#rank-'+k).boundingBox()
      const x=n=>r.x+43+(r.width-63)*n/2000
      const [a,b]=k==='payload'?[1200,530]:[700,900]
      await page.mouse.move(x(a),r.y+40)
      await page.mouse.down()
      await page.mouse.move(x(b),r.y+60,{steps:6})
      await page.mouse.up()
      await check(Math.min(a,b),Math.max(a,b))
    }
    for(const summary of await el('summary').all()) {
      if(!await summary.evaluate(s=>s.parentElement.open)) await summary.click()
    }
    assert.equal(await el('details:not([open])').count(),0)
    assert.equal(await el('#rows tbody tr').count(),200)
    assert.equal(await el('#bins tbody tr').count(),20)
    assert.equal(await el('#omissions tbody tr').count(),40)
    for (const w of [1366,1024,768,741,600,390,320]) {
      await view(w,844)
      await page.waitForFunction(()=>document.querySelector('#rank-debris').getAttribute('height')===(innerWidth<=740?'235':'295'))
      await layout()
    }
    issues.push(...await audit())
    await view(390,844)
    await page.goto(pathToFileURL(file).href)
    await check(700,900)
    await snap('phone')
    await chapter('band')
    await snap('phone-band')
    await el('#rank-debris').evaluate(e=>e.scrollIntoView())
    await snap('phone-selection')
    await chapter('edge')
    await snap('phone-edge')
    // Firefox can load file: without emitting a network request.
    assert.equal(page.url(),pathToFileURL(file).href)
    assert.deepEqual(requests.filter(r=>r!==page.url()),[url])
    const mobile=await browser.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:gecko ? undefined : true,reducedMotion:'reduce'})
    mobile.on('pageerror',e=>errors.push(e.message))
    await mobile.goto(url)
    await mobile.locator('.skip').press('Enter')
    assert.ok(mobile.url().endsWith('#band'))
    await mobile.locator('#points').tap()
    assert.equal(await mobile.locator('.interval').first().evaluate(e=>getComputedStyle(e).transitionDuration),'0s')
    await mobile.locator('[data-range="400,500"]').tap()
    assert.match(await mobile.locator('#answer').innerText(),/10,336/)
    await mobile.locator('#toggle-debris').tap()
    assert.match(await mobile.locator('#summary-debris').innerText(),/3,089/)
    await mobile.locator('#profile-debris').tap({position:{x:170,y:100}})
    await mobile.locator('#take').tap()
    assert.equal(await mobile.locator('#lo').inputValue(),'800')
    const noJS = await browser.newPage({javaScriptEnabled:false})
    await noJS.goto(url)
    assert.ok(await noJS.locator('noscript .notice').isVisible())
    const broken = await browser.newPage()
    await broken.setContent(html.toString().replace('id="evidence">','id="evidence">!'))
    assert.ok(await broken.locator('#error').isVisible())
    assert.deepEqual(errors,[])
    assert.deepEqual(issues,[])
    console.log('Passed HTTP, file, counts, filters, keyboard, touch, reduced motion, layouts, disclosures and console checks')
  } finally {await browser.close()}
}
server.listen(0,'127.0.0.1',()=>run().catch(e=>{ console.error(e);process.exitCode=1 }).finally(()=>server.close()))
