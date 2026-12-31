import { describe, expect, it, vi } from 'vitest'
import { mount } from '@vue/test-utils'
import { createI18n } from 'vue-i18n'
import { NSelect } from 'naive-ui'
import { nextTick, reactive } from 'vue'

import SettingsPanel from '@/components/settings/SettingsPanel.vue'
import thMessages from '@/locales/th-TH/ui.json'

const storeState = reactive({
  locale: 'th-TH',
  thaiFont: 'noto-sans-thai',
  bgmVolume: 0.5,
  sfxVolume: 0.5,
  isAutoSave: false,
  setLocale: vi.fn(),
  setThaiFont: vi.fn(),
  setBgmVolume: vi.fn(),
  setSfxVolume: vi.fn(),
  setAutoSave: vi.fn(),
})

vi.mock('@/stores/setting', () => ({
  useSettingStore: () => storeState,
}))

function mountPanel() {
  const i18n = createI18n({ legacy: false, locale: 'th-TH', messages: { 'th-TH': { ui: thMessages } } })
  return mount(SettingsPanel, { global: { plugins: [i18n] } })
}

describe('SettingsPanel — Thai font picker', () => {
  it('shows the Thai font row with the bundled faces and the active one selected', () => {
    const wrapper = mountPanel()

    const labels = wrapper.findAll('.setting-label').map((label) => label.text())
    expect(labels).toContain(thMessages.thai_font)
    expect(wrapper.findAll('.setting-subtitle').map((s) => s.text())).toContain(thMessages.thai_font_desc)
    const fontSelect = wrapper.findComponent('.font-select')
    expect(fontSelect.exists()).toBe(true)
    expect((fontSelect.props('options') as Array<{ value: string }>).map((o) => o.value)).toEqual([
      'noto-sans-thai', 'prompt', 'kanit', 'sarabun', 'ibm-plex-sans-thai', 'chakra-petch', 'noto-serif-thai',
    ])
    expect(fontSelect.props('value')).toBe('noto-sans-thai')
    expect(wrapper.text()).toContain('Noto Sans Thai')
  })

  it('saves the chosen face through the store', async () => {
    const wrapper = mountPanel()
    const fontSelect = wrapper.findAllComponents(NSelect).at(-1)!

    fontSelect.vm.$emit('update:value', 'prompt')
    await nextTick()

    expect(storeState.setThaiFont).toHaveBeenCalledWith('prompt')
  })
})
