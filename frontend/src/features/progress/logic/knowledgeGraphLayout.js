const LAYOUT = [
  { x: 120, y: 150 },
  { x: 280, y: 80 },
  { x: 280, y: 220 },
  { x: 440, y: 60 },
  { x: 440, y: 150 },
  { x: 440, y: 240 },
  { x: 440, y: 300 },
]

const EDGE_PAIRS = [
  [0, 1],
  [0, 2],
  [1, 3],
  [1, 4],
  [2, 5],
  [2, 6],
]

export function bandFill(band) {
  if (band === 'mastered') return '#2a9b6a'
  if (band === 'medium') return '#c9852a'
  return '#ef4444'
}

export function placeTopicNodes(nodes) {
  return nodes.slice(0, LAYOUT.length).map((node, index) => ({
    ...node,
    ...LAYOUT[index],
  }))
}

export function decorativeEdges(count) {
  if (count < 2) return []
  return EDGE_PAIRS.filter(([a, b]) => a < count && b < count)
}
