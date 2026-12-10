import { describe, expect, it } from 'vitest'
import { weakScoreClass } from './weakScoreClass'

describe('weakScoreClass', () => {
  it('maps legend bands to weak-row mid/bad classes', () => {
    expect(weakScoreClass('medium')).toBe('mid')
    expect(weakScoreClass('weak')).toBe('bad')
    expect(weakScoreClass('mastered')).toBe('bad')
  })
})
