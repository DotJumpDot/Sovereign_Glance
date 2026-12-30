import { describe, it, expect, beforeEach, afterEach, vi } from 'vitest'
import { effectScope, nextTick, ref } from 'vue'
import { useTweenedNumber } from '@/composables/useTweenedNumber'

const originalMatchMedia = (window as any).matchMedia

function mockReducedMotion(matches: boolean) {
  ;(window as any).matchMedia = vi.fn().mockReturnValue({ matches })
}

describe('useTweenedNumber', () => {
  beforeEach(() => {
    // setup.ts installs fake timers before jsdom's rAF/performance are faked;
    // reinstall so animation frames and performance.now() follow the fake clock.
    vi.useRealTimers()
    vi.useFakeTimers({
      toFake: [
        'setTimeout',
        'clearTimeout',
        'setInterval',
        'clearInterval',
        'Date',
        'performance',
        'requestAnimationFrame',
        'cancelAnimationFrame',
      ],
    })
  })

  afterEach(() => {
    if (originalMatchMedia === undefined) {
      delete (window as any).matchMedia
    } else {
      ;(window as any).matchMedia = originalMatchMedia
    }
  })

  it('returns the initial source value immediately without animating', () => {
    const source = ref(42)
    const scope = effectScope()
    const value = scope.run(() => useTweenedNumber(() => source.value))!

    expect(value.value).toBe(42)
    scope.stop()
  })

  it('sets the target synchronously when reduced motion is preferred', async () => {
    mockReducedMotion(true)
    const source = ref(10)
    const scope = effectScope()
    const value = scope.run(() => useTweenedNumber(() => source.value))!

    expect(value.value).toBe(10)

    source.value = 250
    await nextTick()

    expect(value.value).toBe(250)
    scope.stop()
  })

  it('sets the target synchronously for non-finite values', async () => {
    const source = ref(10)
    const scope = effectScope()
    const value = scope.run(() => useTweenedNumber(() => source.value))!

    source.value = Number.NaN
    await nextTick()

    expect(Number.isNaN(value.value)).toBe(true)
    scope.stop()
  })

  it('cancels the pending frame when the scope is disposed', async () => {
    const source = ref(0)
    const scope = effectScope()
    const value = scope.run(() => useTweenedNumber(() => source.value, { duration: 320 }))!

    source.value = 1000
    await nextTick()
    await vi.advanceTimersByTimeAsync(48)

    const midValue = value.value
    expect(midValue).toBeGreaterThan(0)
    expect(midValue).toBeLessThan(1000)

    scope.stop()
    await vi.advanceTimersByTimeAsync(1000)

    expect(value.value).toBe(midValue)
  })

  it('animates to the target over the duration when timers drive rAF/perf', async () => {
    const source = ref(0)
    const scope = effectScope()
    const value = scope.run(() => useTweenedNumber(() => source.value, { duration: 320 }))!

    source.value = 1000
    await nextTick()

    // Watcher has flushed; animation starts from the currently displayed value.
    expect(value.value).toBe(0)

    await vi.advanceTimersByTimeAsync(400)

    expect(value.value).toBe(1000)
    scope.stop()
  })

  it('starts a new change from the currently displayed value mid-animation', async () => {
    const source = ref(0)
    const scope = effectScope()
    const value = scope.run(() => useTweenedNumber(() => source.value, { duration: 320 }))!

    source.value = 1000
    await nextTick()
    await vi.advanceTimersByTimeAsync(64)

    const midValue = value.value
    expect(midValue).toBeGreaterThan(0)
    expect(midValue).toBeLessThan(1000)

    source.value = -1000
    await nextTick()
    // Reset to the displayed mid value, not to the old source (0).
    expect(value.value).toBe(midValue)

    await vi.advanceTimersByTimeAsync(400)

    expect(value.value).toBe(-1000)
    scope.stop()
  })
})
