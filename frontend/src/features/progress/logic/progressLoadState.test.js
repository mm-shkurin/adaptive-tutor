import { describe, expect, it } from 'vitest'
import { progressLoadResolved, progressLoadStarted } from './progressLoadState'

describe('progressLoadState', () => {
  it('starts in loading and maps outcomes for ready error and expired', () => {
    expect(progressLoadStarted()).toBe('loading')
    expect(progressLoadResolved({ aborted: false, expired: false, failed: false })).toBe('ready')
    expect(progressLoadResolved({ aborted: false, expired: false, failed: true })).toBe('error')
    expect(progressLoadResolved({ aborted: false, expired: true, failed: true })).toBe('expired')
    expect(progressLoadResolved({ aborted: true, expired: false, failed: true })).toBeNull()
  })
})
