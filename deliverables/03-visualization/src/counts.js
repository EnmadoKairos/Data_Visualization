// Only multiples of step are selectable. The midpoint has its own marginal
// because averaging two binned endpoints would lose information.
function sum(values) {
  return values.reduce((total, n) => total + n, 0)
}

function bandCounts({pairs, mid}, lower, upper, step) {
  const lo = lower / step, hi = upper / step
  if (!(step > 0 && Number.isInteger(lo) && Number.isInteger(hi)
    && lo >= 0 && lo < hi && hi <= mid.length)) throw RangeError('Invalid band')
  let stay = 0, reach = 0
  for (const [p, a, n] of pairs) {
    if (p >= lo && a < hi) stay += n
    if (p < hi && a >= lo) reach += n
  }
  return [stay, sum(mid.slice(lo, hi)), reach]
}

function binsFor(pop, step, exclude = false) {
  if (exclude) return pop.kept
  const size = 100 / step
  return Array.from({length: 20}, (_, i) => sum(pop.mid.slice(i * size, (i + 1) * size)))
}

if (typeof module !== 'undefined') module.exports = {bandCounts, binsFor, sum}
