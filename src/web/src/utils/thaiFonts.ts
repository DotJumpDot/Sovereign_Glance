/**
 * Selectable Thai typefaces (Settings → Thai font). Every family is bundled
 * (OFL) via `fonts.css`; `--thai-font` on <html> picks the active one.
 */
import { ref } from 'vue'

export interface ThaiFontOption {
  id: string
  /** CSS font-family name. */
  family: string
  label: string
}

export const DEFAULT_THAI_FONT = 'noto-sans-thai'

export const THAI_FONTS: readonly ThaiFontOption[] = [
  { id: 'noto-sans-thai', family: 'Noto Sans Thai Variable', label: 'Noto Sans Thai' },
  { id: 'prompt', family: 'Prompt', label: 'Prompt' },
  { id: 'kanit', family: 'Kanit', label: 'Kanit' },
  { id: 'sarabun', family: 'Sarabun', label: 'Sarabun' },
  { id: 'ibm-plex-sans-thai', family: 'IBM Plex Sans Thai', label: 'IBM Plex Sans Thai' },
  { id: 'chakra-petch', family: 'Chakra Petch', label: 'Chakra Petch' },
  { id: 'noto-serif-thai', family: 'Noto Serif Thai Variable', label: 'Noto Serif Thai' },
]

export function normalizeThaiFont(id: string | null | undefined): string {
  return THAI_FONTS.some((font) => font.id === id) ? (id as string) : DEFAULT_THAI_FONT
}

export function thaiFontFamily(id: string): string {
  const font = THAI_FONTS.find((option) => option.id === id)
  return font ? font.family : THAI_FONTS[0].family
}

/** Active face; canvas text (Pixi) reads it reactively. */
export const currentThaiFont = ref(DEFAULT_THAI_FONT)

/** Bumped once the active face finished loading, so canvas text redraws with it. */
export const thaiFontLoadEpoch = ref(0)

export async function applyThaiFont(id: string | null | undefined): Promise<void> {
  const next = normalizeThaiFont(id)
  currentThaiFont.value = next
  if (typeof document === 'undefined') {
    return
  }
  document.documentElement.dataset.thaiFont = next
  const fonts = document.fonts
  if (!fonts) {
    thaiFontLoadEpoch.value += 1
    return
  }
  const family = thaiFontFamily(next)
  try {
    // canvas text (Pixi) does not trigger @font-face loading itself
    await Promise.all([
      fonts.load(`400 16px "${family}"`),
      fonts.load(`700 16px "${family}"`),
    ])
  } catch {
    // face unavailable: the stack falls through to Noto Sans Thai
  }
  thaiFontLoadEpoch.value += 1
}
