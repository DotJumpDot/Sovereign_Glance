import { getCurrentScope, onScopeDispose, ref, watch, type Ref } from 'vue'

export interface TweenedNumberOptions {
  duration?: number
}

const DEFAULT_DURATION_MS = 320
const REDUCED_MOTION_QUERY = '(prefers-reduced-motion: reduce)'

type RafFn = (callback: FrameRequestCallback) => number
type CancelRafFn = (handle: number) => void

function getRaf(): RafFn | null {
  if (typeof window !== 'undefined' && typeof window.requestAnimationFrame === 'function') {
    return window.requestAnimationFrame.bind(window)
  }
  if (typeof requestAnimationFrame === 'function') {
    return requestAnimationFrame
  }
  return null
}

function getCancelRaf(): CancelRafFn | null {
  if (typeof window !== 'undefined' && typeof window.cancelAnimationFrame === 'function') {
    return window.cancelAnimationFrame.bind(window)
  }
  if (typeof cancelAnimationFrame === 'function') {
    return cancelAnimationFrame
  }
  return null
}

function prefersReducedMotion(): boolean {
  if (typeof window === 'undefined' || typeof window.matchMedia !== 'function') {
    return false
  }
  try {
    return window.matchMedia(REDUCED_MOTION_QUERY).matches
  } catch {
    return false
  }
}

/**
 * Mirrors a reactive numeric source with an ease-out cubic tween whenever the
 * source changes. The first call uses the source value as-is (no animation).
 */
export function useTweenedNumber(
  source: () => number,
  options: TweenedNumberOptions = {},
): Ref<number> {
  const duration = options.duration ?? DEFAULT_DURATION_MS
  const displayed = ref<number>(source())

  let frameId: number | null = null
  let disposed = false

  const cancelFrame = () => {
    if (frameId !== null) {
      getCancelRaf()?.(frameId)
      frameId = null
    }
  }

  const setImmediately = (value: number) => {
    cancelFrame()
    displayed.value = value
  }

  watch(source, (to) => {
    const from = displayed.value
    const raf = getRaf()

    if (
      raf === null ||
      !Number.isFinite(to) ||
      !Number.isFinite(from) ||
      prefersReducedMotion() ||
      duration <= 0
    ) {
      setImmediately(to)
      return
    }

    cancelFrame()

    const delta = to - from
    if (delta === 0) {
      displayed.value = to
      return
    }

    const startTime = performance.now()

    const step = (timestamp?: number) => {
      if (disposed) {
        frameId = null
        return
      }

      const currentTime = typeof timestamp === 'number' ? timestamp : performance.now()
      const elapsed = (currentTime - startTime) / duration

      if (elapsed >= 1) {
        frameId = null
        displayed.value = to
        return
      }

      if (elapsed > 0) {
        const eased = 1 - Math.pow(1 - elapsed, 3)
        displayed.value = from + delta * eased
      }

      frameId = raf(step)
    }

    frameId = raf(step)
  })

  if (getCurrentScope()) {
    onScopeDispose(() => {
      disposed = true
      cancelFrame()
    })
  }

  return displayed
}
