<script setup lang="ts">
import { computed } from 'vue'
import type { ComposerTranslation } from 'vue-i18n'
import type { AvatarDetail, EffectEntity } from '@/types/core'
import StatItem from '../components/StatItem.vue'
import { formatHp } from '@/utils/formatters/number'
import { formatCultivationText } from '@/utils/cultivationText'
import { useTweenedNumber } from '@/composables/useTweenedNumber'

const props = defineProps<{
  data: AvatarDetail
  formattedRanking: string | null
  formatGenderLabel: (gender: string) => string
  t: ComposerTranslation
}>()

const tweenedLuck = useTweenedNumber(() => props.data.luck)
const tweenedMagicStone = useTweenedNumber(() => props.data.magic_stone)
const tweenedSectContribution = useTweenedNumber(() => props.data.sect_contribution ?? 0)
const tweenedBattleStrength = useTweenedNumber(() => props.data.base_battle_strength)

// Keep fractional source values intact on first render; snapped while tweening.
const toDisplayNumber = (value: number) => (Number.isInteger(value) ? value : Math.round(value))

const displayLuck = computed(() => toDisplayNumber(tweenedLuck.value))
const displayMagicStone = computed(() => toDisplayNumber(tweenedMagicStone.value))
const displaySectContribution = computed(() => toDisplayNumber(tweenedSectContribution.value))
const displayBattleStrength = computed(() => toDisplayNumber(tweenedBattleStrength.value))

const emit = defineEmits<{
  (e: 'show-detail', item: EffectEntity | undefined): void
  (e: 'jump-sect', id: string): void
}>()
</script>

<template>
  <div class="stats-grid">
    <StatItem
      :label="t('game.info_panel.avatar.stats.realm')"
      :value="data.cultivation?.display_full_name || formatCultivationText(data.realm, t)"
      :sub-value="data.cultivation && data.cultivation.canonical_full_name !== data.cultivation.display_full_name ? data.cultivation.canonical_full_name : undefined"
    />
    <StatItem :label="t('game.info_panel.avatar.stats.age')" :value="`${data.age} / ${data.lifespan}`" />
    <StatItem
      v-if="data.cultivation_start_age !== undefined"
      :label="t('game.info_panel.avatar.stats.awakened_age')"
      :value="`${data.cultivation_start_age}`"
    />
    <StatItem :label="t('game.info_panel.avatar.stats.origin')" :value="data.origin" />

    <StatItem :label="t('game.info_panel.avatar.stats.hp')" :value="formatHp(data.hp.cur, data.hp.max)" />
    <StatItem :label="t('game.info_panel.avatar.stats.gender')" :value="formatGenderLabel(data.gender)" />
    <StatItem
      :label="t('game.info_panel.avatar.stats.race')"
      :value="data.race?.name || t('game.info_panel.avatar.stats.unknown_race')"
      :on-click="() => emit('show-detail', data.race)"
    />

    <StatItem
      :label="t('game.info_panel.avatar.stats.alignment')"
      :value="data.alignment"
      :on-click="() => emit('show-detail', data.alignment_detail)"
    />
    <StatItem
      :label="t('game.info_panel.avatar.stats.sect')"
      :value="data.sect?.name || t('game.info_panel.avatar.stats.rogue')"
      :sub-value="data.sect?.rank"
      :on-click="data.sect ? () => emit('jump-sect', data.sect!.id) : (data.orthodoxy ? () => emit('show-detail', data.orthodoxy) : undefined)"
    />
    <StatItem
      :label="t('game.info_panel.avatar.stats.official_rank')"
      :value="data.official_rank || t('common.none')"
      :sub-value="data.court_reputation !== undefined ? `${t('game.info_panel.avatar.stats.court_reputation')} ${data.court_reputation}` : undefined"
    />

    <StatItem
      :label="t('game.info_panel.avatar.stats.root')"
      :value="data.root"
      :on-click="() => emit('show-detail', data.root_detail)"
    />
    <StatItem :label="t('game.info_panel.avatar.stats.luck')" :value="displayLuck" />
    <StatItem :label="t('game.info_panel.avatar.stats.magic_stone')" :value="displayMagicStone" />
    <StatItem :label="t('game.info_panel.avatar.stats.sect_contribution')" :value="displaySectContribution" />
    <StatItem :label="t('game.info_panel.avatar.stats.appearance')" :value="data.appearance" />
    <StatItem :label="t('game.info_panel.avatar.stats.battle_strength')" :value="displayBattleStrength" />
    <StatItem
      v-if="formattedRanking"
      :label="t('game.info_panel.avatar.stats.ranking')"
      :value="formattedRanking"
    />
    <StatItem
      :label="t('game.info_panel.avatar.stats.emotion')"
      :value="data.emotion.emoji"
      :sub-value="data.emotion.name"
    />
  </div>
</template>

<style scoped>
.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(90px, 1fr));
  gap: 8px;
}

/* Thai labels and realm names are much longer: two roomy columns beat three cramped ones */
.stats-grid:lang(th) {
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
}

.stats-grid :deep(.stat-item > span) {
  font-variant-numeric: tabular-nums;
}
</style>
