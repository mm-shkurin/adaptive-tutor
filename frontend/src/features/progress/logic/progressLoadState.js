export function progressLoadStarted() {
  return 'loading'
}

export function progressLoadResolved({ aborted, expired, failed }) {
  if (aborted) return null
  if (expired) return 'expired'
  if (failed) return 'error'
  return 'ready'
}
