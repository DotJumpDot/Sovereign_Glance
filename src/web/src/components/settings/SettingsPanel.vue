<script setup lang="ts">
import { NSelect, NSlider, NSwitch, type SelectOption } from 'naive-ui'
import { computed, h, type VNode } from 'vue'
import { useI18n } from 'vue-i18n'
import { localeRegistry } from '@/locales/registry'
import { useSettingStore } from '@/stores/setting'
import { THAI_FONTS } from '@/utils/thaiFonts'
import languagesIcon from '@/assets/icons/ui/lucide/languages.svg'
import typeIcon from '@/assets/icons/ui/lucide/type.svg'
import volumeIcon from '@/assets/icons/ui/lucide/volume-2.svg'
import saveIcon from '@/assets/icons/ui/lucide/save.svg'

const { t } = useI18n()
const settingStore = useSettingStore()

const languageOptions = computed(() =>
  localeRegistry
    .filter((locale) => locale.enabled)
    .map((locale) => ({
      label: locale.label,
      value: locale.code,
    })),
)

// Each option is drawn in its own typeface as a live preview; the selected
// box shows the name only, the menu adds a Thai sample sentence
const FONT_SAMPLE = 'กลั่นลมปราณ ผู้บำเพ็ญเซียน'
const fontOptions = computed(() =>
  THAI_FONTS.map((font) => ({
    label: font.label,
    value: font.id,
    family: font.family,
  })),
)

function optionFont(option: SelectOption): string {
  return `"${option.family}", "Noto Sans Thai Variable", sans-serif`
}

function renderFontLabel(option: SelectOption) {
  return h('span', { class: 'font-option-name', style: { fontFamily: optionFont(option) } }, option.label as string)
}

function renderFontOption(info: { node: VNode; option: SelectOption }) {
  return h('div', { class: 'font-option', style: { fontFamily: optionFont(info.option) } }, [
    info.node,
    h('span', { class: 'font-option-sample' }, FONT_SAMPLE),
  ])
}
</script>

<template>
  <div class="settings-panel-container">
    <div class="panel-header">
      <h3>{{ t('ui.settings') }}</h3>
    </div>

    <div class="settings-form">
      <div class="setting-item">
        <div class="setting-label-group">
          <span class="setting-icon language-badge-icon" :style="{ '--icon-url': `url(${languagesIcon})` }" :aria-label="t('ui.language_accessible_label')"></span>
          <span class="setting-label">{{ t('ui.language') }}</span>
        </div>
        <n-select
          v-model:value="settingStore.locale"
          :options="languageOptions"
          @update:value="settingStore.setLocale"
          style="width: 240px"
        />
      </div>

      <div class="setting-item">
        <div class="setting-label-group">
          <span class="setting-icon" :style="{ '--icon-url': `url(${typeIcon})` }" aria-hidden="true"></span>
          <div class="setting-description">
            <span class="setting-label">{{ t('ui.thai_font') }}</span>
            <span class="setting-subtitle">{{ t('ui.thai_font_desc') }}</span>
          </div>
        </div>
        <n-select
          v-model:value="settingStore.thaiFont"
          :options="fontOptions"
          :render-label="renderFontLabel"
          :render-option="renderFontOption"
          class="font-select"
          @update:value="settingStore.setThaiFont"
        />
      </div>

      <div class="setting-item">
        <div class="setting-label-group">
          <span class="setting-icon" :style="{ '--icon-url': `url(${volumeIcon})` }" aria-hidden="true"></span>
          <span class="setting-label">{{ t('ui.sound') }}</span>
        </div>

        <div class="sound-controls">
          <div class="volume-row">
            <span class="volume-label">{{ t('ui.bgm_volume') }}</span>
            <div class="slider-container">
              <n-slider
                v-model:value="settingStore.bgmVolume"
                :min="0"
                :max="1"
                :step="0.05"
                :tooltip="false"
                @update:value="settingStore.setBgmVolume"
              />
            </div>
            <span class="volume-value">{{ Math.round(settingStore.bgmVolume * 100) }}%</span>
          </div>

          <div class="volume-row">
            <span class="volume-label">{{ t('ui.sfx_volume') }}</span>
            <div class="slider-container">
              <n-slider
                v-model:value="settingStore.sfxVolume"
                :min="0"
                :max="1"
                :step="0.05"
                :tooltip="false"
                @update:value="settingStore.setSfxVolume"
              />
            </div>
            <span class="volume-value">{{ Math.round(settingStore.sfxVolume * 100) }}%</span>
          </div>
        </div>
      </div>

      <div class="setting-item">
        <div class="setting-label-group">
          <span class="setting-icon" :style="{ '--icon-url': `url(${saveIcon})` }" aria-hidden="true"></span>
          <div class="setting-description">
            <span class="setting-label">{{ t('ui.auto_save') }}</span>
            <span class="setting-subtitle">{{ t('ui.auto_save_desc') }}</span>
          </div>
        </div>
        <n-switch
          v-model:value="settingStore.isAutoSave"
          @update:value="settingStore.setAutoSave"
        />
      </div>
    </div>
  </div>
</template>

<style scoped>
<style scoped>
.settings-panel-container {
  max-width: 600px;
  margin: 0 auto;
  padding-top: 2em;
}

/* Thai labels run ~1.6x longer than Chinese: give the rows more room */
.settings-panel-container:lang(th) {
  max-width: 760px;
}

.panel-header {
  margin-bottom: 3em;
  text-align: center;
}

.panel-header h3 {
  margin: 0;
  font-size: 1.5em;
  color: #eee;
}

.settings-form {
  display: flex;
  flex-direction: column;
  gap: 1.25em;
}

.setting-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 24px;
  padding: 1.5em;
  background: rgba(255, 255, 255, 0.05);
  border-radius: 8px;
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.setting-label-group {
  display: flex;
  flex: 0 0 auto;
  align-items: center;
  gap: 12px;
}

.font-select {
  width: 300px;
  flex: 0 0 auto;
}

.setting-icon {
  width: 24px;
  height: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0.9;
  color: #eee;
  background-color: currentColor;
  -webkit-mask-image: var(--icon-url);
  mask-image: var(--icon-url);
  -webkit-mask-repeat: no-repeat;
  mask-repeat: no-repeat;
  -webkit-mask-position: center;
  mask-position: center;
  -webkit-mask-size: contain;
  mask-size: contain;
}

.language-badge-icon {
  opacity: 1;
}

.setting-label {
  font-size: 1.1em;
  color: #eee;
}

.setting-description {
  display: flex;
  flex-direction: column;
}

.setting-subtitle {
  font-size: 0.8em;
  color: #888;
}

.sound-controls {
  display: flex;
  flex: 1 1 280px;
  flex-direction: column;
  gap: 12px;
  max-width: 440px;
  min-width: 0;
}

.volume-row {
  display: flex;
  align-items: center;
  gap: 12px;
}

/* shrink-wraps to the label so no language overlaps the slider */
.volume-label {
  flex: 0 0 auto;
  min-width: 5em;
  color: #aaa;
  font-size: 0.9em;
  text-align: right;
  white-space: nowrap;
}

.slider-container {
  flex: 1 1 auto;
  min-width: 120px;
}

.volume-value {
  flex: 0 0 40px;
  color: #888;
  font-size: 0.8em;
}
</style>
