import { describe, expect, it } from 'vitest'
import {
  DEFAULT_THAI_FONT,
  THAI_FONTS,
  applyThaiFont,
  currentThaiFont,
  normalizeThaiFont,
  thaiFontFamily,
  thaiFontLoadEpoch,
} from '@/utils/thaiFonts'
import { getCanvasFontFamily } from '@/utils/mapStyles'

describe('thaiFonts', () => {
  it('ships the Maki launcher face and the popular Thai families, all distinct', () => {
    const ids = THAI_FONTS.map((font) => font.id)

    expect(ids).toEqual([
      'noto-sans-thai', 'prompt', 'kanit', 'sarabun', 'ibm-plex-sans-thai', 'chakra-petch', 'noto-serif-thai',
    ])
    expect(new Set(THAI_FONTS.map((font) => font.family)).size).toBe(ids.length)
  })

  it('normalizes unknown or missing ids to the default face', () => {
    expect(normalizeThaiFont('prompt')).toBe('prompt')
    expect(normalizeThaiFont('not-a-font')).toBe(DEFAULT_THAI_FONT)
    expect(normalizeThaiFont(undefined)).toBe(DEFAULT_THAI_FONT)
    expect(thaiFontFamily('prompt')).toBe('Prompt')
    expect(thaiFontFamily('nope')).toBe('Noto Sans Thai Variable')
  })

  it('applies the face to <html> and bumps the load epoch for canvas text', async () => {
    const before = thaiFontLoadEpoch.value

    await applyThaiFont('kanit')

    expect(currentThaiFont.value).toBe('kanit')
    expect(document.documentElement.dataset.thaiFont).toBe('kanit')
    expect(thaiFontLoadEpoch.value).toBe(before + 1)
    expect(getCanvasFontFamily('th-TH')).toBe('"Kanit", "Noto Sans Thai Variable", "Microsoft YaHei", sans-serif')
    expect(getCanvasFontFamily('zh-CN')).toBe('"Microsoft YaHei", sans-serif')
  })

  it('falls back to the default face for unknown ids', async () => {
    await applyThaiFont('nope')

    expect(currentThaiFont.value).toBe(DEFAULT_THAI_FONT)
    expect(document.documentElement.dataset.thaiFont).toBe(DEFAULT_THAI_FONT)
    expect(getCanvasFontFamily('th-TH')).toBe('"Noto Sans Thai Variable", "Microsoft YaHei", sans-serif')
  })
})
