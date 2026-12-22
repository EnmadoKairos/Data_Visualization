'use strict'
const $ = id => document.getElementById(id)
const all = selector => document.querySelectorAll(selector)
const fmt = x => x.toLocaleString('en-US')
const share = (n, d) => n && n / d < .0005 ? '<0.1%' :
  n < d && n / d >= .9995 ? '>99.9%' : (100 * n / d).toFixed(1) + '%'
const band = (lo, hi) => fmt(lo) + '–' + fmt(hi) + ' km'
const types = ['payload', 'debris']
const names = {payload:'Payloads', debris:'Debris', rocket_body:'Rocket bodies', unknown:'Unknown'}
const labels = {payload:'STARLINK-', debris:'1999-025'}
const state = {lo:700, hi:900, probe:8, payload:false, debris:false}
let data
const profile = k => binsFor(data[k], data.step)
const both = (id, make) => { $(id).innerHTML = types.map(make).join('') }
const controls = document.querySelectorAll('[data-range]')

function table(caption, cols, rows, scroll = false) {
  const values = rows.map(row => '<tr>' + row.map((v, i) =>
    i ? `<td>${v}</td>` : `<th scope="row">${v}</th>`).join('') + '</tr>')
  const text = `<table>${caption ? '<caption>'+caption+'</caption>' : ''}
    <thead><tr>${cols.map(c => `<th scope="col">${c}</th>`).join('')}</tr></thead>
    <tbody>${values.join('')}</tbody></table>`
  return scroll ? `<div class="scroll" tabindex="0" role="region" aria-label="${caption}">${text}</div>` : text
}

const line = (x,y,X,Y,cls='guide') => `<line class="${cls}" x1="${x}" y1="${y}" x2="${X}" y2="${Y}"/>`
const text = (x,y,t,align='middle',cls='') =>
  `<text x="${x}" y="${y}" class="${cls}" text-anchor="${align}">${t}</text>`
const rect = (x,y,w,h,attrs='') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" ${attrs}/>`
const strip = h => rect(0,0,0,h,'class="strip"')
const left = 43
const axisWidth = el => el.clientWidth - left - 20
const altitude = (w,y) => [0,500,1000,1500,2000].map(h =>
  text(left + h*w/2000,y,fmt(h))).join('') + text(left+w/2,y+22,'Altitude (km)')

function shell(k, id, type, alt) {
  const slider = type === 'profile'
  const role = slider ? 'role="slider" tabindex="0" aria-valuemin="0" aria-valuemax="19"' : 'role="img"'
  return `<div class="${k}"><div class="charthead"><h3>${names[k]}</h3>
    <small id="${id}-size">${fmt(data[k].n)} objects</small></div>
    ${type === 'omit' ? `<button aria-pressed="false" id="toggle-${k}">Omit ${labels[k]}</button>` : ''}
    ${type === 'rank' ? `<div class="rankhead"><span>Rank ↓</span><strong id="band-${k}"></strong></div>` : ''}
    <svg id="${id}" class="plot ${type}" ${role} aria-label="${names[k]} · ${alt}"></svg>
    ${type === 'omit' ? `<div class="legend" id="legend-${k}" hidden></div><p aria-live="polite" id="summary-${k}"></p>` : ''}</div>`
}

function drawProfile(k, omit = false) {
  const id = (omit ? 'omit-' : 'profile-') + k
  const el = $(id), w = axisWidth(el), dx = w / 20
  const excluded = omit && state[k]
  const bins = binsFor(data[k], data.step, excluded), n = sum(bins)
  const peak = bins.indexOf(Math.max(...bins))
  const base = omit ? 163 : 198, scale = (base-28)/.61
  const height = count => count / n * scale
  const x = i => left + i * dx
  const y = base - height(bins[peak])
  const peakLabel = share(bins[peak], n) + ' · ' + band(100*peak, 100*peak+100)
  $(id + '-size').textContent = fmt(n) + ' objects'
  el.setAttribute('height',base+50)
  el.innerHTML = (omit ? '' : strip(base)) +
    [0,20,40,60].map(j => {
      const row = base - j/100 * scale
      return line(left,row,left+w,row,j ? 'guide' : 'zero') + text(left-7,row+4,j+'%','end')
    }).join('') +
    bins.map((b,i) => rect(x(i)+1,base-height(b),dx-2,height(b),'fill="currentColor"')).join('') +
    (excluded ? profile(k).map((b,i) => {
      const h = b / data[k].n * scale
      return h ? rect(x(i)+1,base-h,dx-2,h,'fill="none" stroke="#132d35" stroke-width="1.5"') : ''
    }).join('') : '') +
    text(excluded ? left+w : Math.max(110,x(peak+.5)),excluded ? 17 : y-11,
      peakLabel,excluded ? 'end' : 'middle','peak') +
    altitude(w,base+20) +
    (omit ? '' : rect(x(state.probe),0,dx,base,'class="cursor" fill="none" stroke="#142f37" stroke-dasharray="3 3"'))
  if (!omit) {
    // Keep annotations above the moving cursor.
    el.append(el.querySelector('.peak'))
    return
  }
  const lo = k === 'payload' ? 400 : 700, hi = k === 'payload' ? 500 : 900
  const count = sum(bins.slice(lo/100,hi/100))
  const prefix = excluded ? fmt(data[k].n-n) + ' omitted. ' : 'Full group. '
  const read = `${prefix}${fmt(count)} of ${fmt(n)} (${share(count,n)}) at ${band(lo,hi)}. Peak at ${band(peak*100,peak*100+100).replace(' km','\u00a0km')}.`
  const key = $('legend-'+k)
  key.hidden = !excluded
  key.innerHTML = `<span><i></i>Original · ${fmt(data[k].n)}</span><span><i></i>Remaining · ${fmt(n)}</span>`
  $('summary-'+k).textContent = read
  el.setAttribute('aria-label',names[k] + ' midpoint shares. ' + read)
}

function probe(i) {
  state.probe = Math.min(19,Math.max(0,i))
  const label = band(state.probe*100,state.probe*100+100)
  const values = types.map(k => {
    const plot = $('profile-'+k)
    const n = profile(k)[state.probe]
    const value = `${names[k]} ${fmt(n)} (${share(n,data[k].n)})`
    plot.querySelector('.cursor').setAttribute('x',left + state.probe * axisWidth(plot)/20)
    plot.setAttribute('aria-valuenow',state.probe)
    plot.setAttribute('aria-valuetext',label+', '+value)
    return `<span class="${k}">${value}</span>`
  })
  $('probe').innerHTML = `<strong>Preview · ${label}</strong>` + values.join('')
}

function drawRank(k) {
  const el = $('rank-'+k), w = axisWidth(el), h = innerWidth <= 740 ? 180 : 240
  const x = n => left + w * n / 2000
  el.setAttribute('height',h+55)
  el.innerHTML = strip(h+6) +
    [0,500,1000,1500,2000].map(n => line(x(n),4,x(n),h+4)).join('') +
    [1,25,50,75,100].map(n => text(left-8,8+(n-.5)*h/100,n,'end')).join('') +
    data[k].rows.map(([p,m,a],i) => {
      const y = 4+(i+.5)*h/100
      return `<line class="interval" x1="${x(p)}" x2="${x(a)}" y1="${y}" y2="${y}"
        style="transform-origin:${x(m)}px 0" stroke="currentColor" stroke-width="1.45"/>
        <circle cx="${x(m)}" cy="${y}" r="1.55" fill="#11242b"/>`
    }).join('') + altitude(w,h+25)
}

function updateBand(lo,hi) {
  Object.assign(state,{lo,hi})
  $('take').textContent = 'Explore '+band(lo,hi)+' ↓'
  for (const id of ['lo','hi']) {
    $(id).value = state[id]
    for (const o of $(id).options) o.disabled = id === 'lo' ? +o.value >= hi : +o.value <= lo
  }
  for (const b of controls) b.setAttribute('aria-pressed', b.dataset.range === [lo,hi].join(','))
  for (const s of all('.strip')) {
    const w = axisWidth(s.ownerSVGElement)
    s.setAttribute('x',left + w*lo/2000)
    s.setAttribute('width',w*(hi-lo)/2000)
  }
  for (const k of types) $('band-'+k).textContent = band(lo,hi)
  const numbers = types.map(k => bandCounts(data[k],lo,hi,data.step))
  const columns = ['Counting rule', ...types.map(k => `${names[k]} <small>of ${fmt(data[k].n)}</small>`)]
  // Three illustrative extents against one fixed, hypothetical band.
  function example(i) {
    const [p,a] = [[37,61],[19,79],[4,38]][i]
    return `<svg aria-hidden="true" width="100" height="25" viewBox="0 0 100 25">
      ${rect(30,0,38,25,'fill="#eed58d"')}
      <line x1="${p}" x2="${a}" y1="12" y2="12" stroke="currentColor" stroke-width="2"/>
      <circle cx="${(p+a)/2}" cy="12" r="4" fill="currentColor"/></svg>`
  }
  const rows = ['Stays inside','Midpoint inside','Reaches band'].map((rule,i) => [example(i)+rule, ...types.map((k,j) => {
    const v = numbers[j][i], n = data[k].n
    return `<span class="${k}">${fmt(v)} <small>${share(v,n)}</small><i style="width:${100*v/n}%"></i></span>`
  })])
  const more = numbers.map((r,j) => (j ? 'debris' : 'payloads') + ' +' + fmt(r[2]-r[1]))
  const insight = !numbers.some(r => r[2]) ? 'No selected paths reach this band. Try a wider interval.' :
    numbers.every(r => r[2] === r[0]) ? 'All three rules give the same counts for this band.' :
    lo === 700 && hi === 900 ?
      `The midpoint count misses ${fmt(numbers[1][2]-numbers[1][1])} pieces of debris that reach the band. It also includes ${fmt(numbers[1][1]-numbers[1][0])} whose paths extend outside it.` :
      'Change from midpoint to reach · ' + more.join(' · ')
  $('answer').innerHTML = '<h3>'+band(lo,hi)+'</h3>'+table('',columns,rows)+'<p>'+insight+'</p>'
}

function wire(k) {
  const plot = $('profile-'+k)
  function pos(e) {
    return (e.clientX-e.currentTarget.getBoundingClientRect().left-left) / axisWidth(e.currentTarget)
  }
  const selectProbe = () => updateBand(state.probe*100,state.probe*100+100)
  plot.onpointermove = e => probe(Math.floor(pos(e)*20))
  plot.onclick = e => {
    probe(Math.floor(pos(e)*20))
    selectProbe()
  }
  plot.onkeydown = e => {
    const next = {Home:0,End:19,ArrowRight:state.probe+1,ArrowUp:state.probe+1,
      ArrowLeft:state.probe-1,ArrowDown:state.probe-1}
    if (e.key in next) {
      e.preventDefault()
      probe(next[e.key])
      selectProbe()
    }
    if (e.key === 'Enter') {
      selectProbe()
      $('take').click()
    }
  }

  const rank = $('rank-'+k)
  const edge = e => Math.min(2000,Math.max(0,Math.round(pos(e)*2000/data.step)*data.step))
  let start
  rank.onpointerdown = e => {
    if (!e.isPrimary || e.button !== 0) return
    start = edge(e)
    rank.setPointerCapture(e.pointerId)
  }
  rank.onpointermove = rank.onpointerup = e => {
    if (rank.hasPointerCapture(e.pointerId) && start !== edge(e)) {
      updateBand(Math.min(start,edge(e)),Math.max(start,edge(e)))
    }
  }
  $('toggle-'+k).onclick = e => {
    state[k] = !state[k]
    e.currentTarget.setAttribute('aria-pressed',state[k])
    drawProfile(k,true)
  }
}

function setup() {
  both('profiles', k => shell(k,'profile-'+k,'profile','inspect 100 km midpoint bands with arrow keys'))
  both('ranks', k => shell(k,'rank-'+k,'rank','group rank 1 to 100, lowest midpoint first. Median span '+
    (k === 'payload' ? '2' : '98')+' km across individual records. See grouped table below.'))
  both('comparisons', k => shell(k,'omit-'+k,'omit','midpoint shares'))
  const [, mid, , size] = data.debris.rows[49]
  $('rank-example').textContent = `Debris row 50, for example, summarises ${fmt(size)} objects with a median midpoint of ${fmt(mid)} km.`
  types.forEach(wire)
  for (const id of ['lo','hi']) {
    for (let h=0; h<=2000; h+=data.step) $(id).add(new Option(fmt(h),h))
    $(id).onchange = () => updateBand(+$('lo').value,+$('hi').value)
  }
  for (const b of controls) b.onclick = () => updateBand(...b.dataset.range.split(',').map(Number))
  for (const id of ['points','lines']) $(id).onclick = () => {
    $('ranks').classList.toggle('collapsed',id === 'points')
    $('points').setAttribute('aria-pressed',id === 'points')
    $('lines').setAttribute('aria-pressed',id === 'lines')
  }
  const ranges = profile('payload').map((_,i) => fmt(i*100)+'–'+fmt(i*100+100))
  $('bins').innerHTML = table('Midpoint records by altitude', ['km','Payloads','Debris'],
    ranges.map((b,i) => [b,...types.map(k => fmt(profile(k)[i]))]),true)
  both('rows',k => table(names[k]+' · medians in km',['Rank','Low','Mid','High','Objects'],
    data[k].rows.map((r,i) => [i+1,...r.map(fmt)]),true))
  both('omissions', k => table(names[k]+' · midpoint records',['km','All','Omit '+labels[k]],
    ranges.map((b,i) => [b,fmt(profile(k)[i]),fmt(data[k].kept[i])]),true))

  const boundary = Object.keys(names).map(k => {
    const {contained:n,crossing:c} = data.boundary[k]
    return [names[k],fmt(n),fmt(c),fmt(n+c),`+${share(c,n)}<i style="width:${100*c/n}%"></i>`]
  })
  $('crossing').innerHTML = table('Object counts · increase relative to those entirely below',
    ['Type','Below','Crossing','Total','Increase'],boundary)
  $('time-data').innerHTML = table('Share of a period below 2,000 km. Last bin includes 100%.',
    ['Modelled fraction','Rocket bodies'],data.fractions.map((v,i) => [i*5+'–'+(i+1)*5+'%',v]),true)
  $('annual').innerHTML = '<h3>Payloads by launch year</h3>' + table('Annual payload records · all destinations',
    ['Year','Records'],data.years.map((n,i) => [2016+i,`<div class="year"><i style="width:${n/65}%"></i>${fmt(n)}</div>`]))
}

function timeChart() {
  const w = $('fractions').clientWidth, dx = (w-left-20)/20
  $('fractions').innerHTML = `<svg class="plot" role="img" aria-label="Rocket bodies by modelled time below the line. 284 under 5%, 189 from 5% up to 10%." height="242">
    ${[0,100,200,300].map(v => line(left,190-v*.52,w-20,190-v*.52)+text(left-6,194-v*.52,v,'end')).join('')}
    ${data.fractions.map((n,i) => rect(left+i*dx+1,190-n*.52,dx-2,n*.52,'fill="#142f37"')).join('')}
    ${[0,25,50,75,100].map(n => text(left+n/5*dx,210,n+'%')).join('')}
    ${text(w/2,234,'Share of a period below 2,000 km')+text(left,18,'Crossing rocket bodies','start')}</svg>`
}

function draw() {
  for (const k of types) {
    drawProfile(k)
    drawProfile(k,true)
    drawRank(k)
  }
  probe(state.probe)
  updateBand(state.lo,state.hi)
  if ($('model').open) timeChart()
}

try {
  data = JSON.parse($('evidence').textContent)
  setup()
  draw()
  $('model').ontoggle = () => { if ($('model').open) timeChart() }
  document.querySelector('a[href="#model"]').onclick = () => { $('model').open = true }
  let width = innerWidth
  window.onresize = () => {
    if (width !== innerWidth) {
      width = innerWidth
      draw()
    }
  }
} catch (error) {
  $('error').hidden = false
  throw error
}
