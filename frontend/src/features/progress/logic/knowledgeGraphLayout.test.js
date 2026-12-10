import { describe, expect, it } from 'vitest'
import { bandFill, decorativeEdges, placeTopicNodes } from './knowledgeGraphLayout'

describe('knowledgeGraphLayout', () => {
  it('places nodes on the decorative layout and draws edges between them', () => {
    const nodes = [
      { id: 'a', name: 'A', band: 'weak' },
      { id: 'b', name: 'B', band: 'medium' },
      { id: 'c', name: 'C', band: 'mastered' },
    ]
    const placed = placeTopicNodes(nodes)
    expect(placed).toHaveLength(3)
    expect(placed[0]).toMatchObject({ id: 'a', x: 120, y: 150 })
    expect(decorativeEdges(placed.length)).toEqual([
      [0, 1],
      [0, 2],
    ])
    expect(bandFill('mastered')).toBe('#2a9b6a')
    expect(bandFill('medium')).toBe('#c9852a')
    expect(bandFill('weak')).toBe('#ef4444')
  })

  it('returns no edges for a single node', () => {
    expect(decorativeEdges(1)).toEqual([])
  })
})
