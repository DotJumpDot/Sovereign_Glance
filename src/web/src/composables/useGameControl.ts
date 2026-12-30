import { watch, type Ref } from 'vue'
import { useUiStore } from '@/stores/ui'
import { useSystemStore } from '@/stores/system'
import { useSocketStore } from '@/stores/socket'
import { logError } from '@/utils/appError'
import { storeToRefs } from 'pinia'

interface UseGameControlOptions {
  gameInitialized: Ref<boolean>
  showMenu: Ref<boolean>
  canCloseMenu: Ref<boolean>
  openGameMenu: () => void
  closeMenu: () => void
}

export function useGameControl(options: UseGameControlOptions) {
  const uiStore = useUiStore()
  const systemStore = useSystemStore()
  const socketStore = useSocketStore()
  
  const { isManualPaused } = storeToRefs(systemStore)
  const { isConnected } = storeToRefs(socketStore)

  // 统一的暂停控制逻辑：
  // - 菜单打开时：暂停后端（不影响 isManualPaused）
  // - 菜单关闭时：如果没有手动暂停，恢复后端
  watch(options.showMenu, (menuVisible) => {
    if (!options.gameInitialized.value) return
    
    if (menuVisible) {
      systemStore.pause().catch((e) => logError('GameControl pause', e))
    } else {
      if (!isManualPaused.value) {
        systemStore.resume().catch((e) => logError('GameControl resume', e))
      }
    }
  })

  watch(isConnected, (connected, wasConnected) => {
    if (!connected || wasConnected !== false) return
    if (!options.gameInitialized.value) return
    if (options.showMenu.value || isManualPaused.value) return

    systemStore.resume().catch((e) => logError('GameControl resume after reconnect', e))
  })

  // Inputs/buttons keep their own Space/Enter semantics — never hijack them.
  function isFocusableControlTarget(target: EventTarget | null): boolean {
    if (!(target instanceof HTMLElement)) return false
    if (target.isContentEditable) return true
    const tag = target.tagName
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return true
    return target.closest('button, a, [role="button"], [role="textbox"], [role="combobox"]') !== null
  }

  // 快捷键处理
  function handleKeydown(e: KeyboardEvent) {
    if (e.key === 'Escape') {
      if (uiStore.selectedTarget) {
        uiStore.clearSelection()
      } else {
        if (options.showMenu.value) {
          if (options.canCloseMenu.value) {
            options.closeMenu()
          }
        } else {
          options.openGameMenu()
        }
      }
      return
    }

    // Space: pause/resume while the world is running (not in menu, not typing).
    if (e.key === ' ' || e.code === 'Space') {
      if (e.repeat || e.ctrlKey || e.metaKey || e.altKey) return
      if (!options.gameInitialized.value || options.showMenu.value) return
      if (isFocusableControlTarget(e.target)) return
      e.preventDefault()
      toggleManualPause()
    }
  }

  function toggleManualPause() {
    systemStore.togglePause()
  }

  return {
    isManualPaused,
    handleKeydown,
    toggleManualPause,
  }
}
