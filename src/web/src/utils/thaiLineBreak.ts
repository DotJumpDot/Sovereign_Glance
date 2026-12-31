/**
 * Thai line breaking for the whole UI.
 *
 * Browsers wrap Thai text with a small built-in dictionary that often cuts
 * inside a word (เริ่ม|ต้น, ครึ่|ง). Here every Thai text node gets zero-width
 * break opportunities (U+200B) at real word boundaries, computed by
 * `thai-break` (Viterbi over a 25k-word DAWG, Apache-2.0). The ZWSPs are
 * invisible and width-less; they only tell the browser where it *may* break.
 *
 * The dictionary is fetched once (175 KB) and only when the UI language is
 * Thai. A MutationObserver keeps late-rendered and updated text covered.
 */
import { LineBreaker } from 'thai-break/dist/linebreaker.js'
import { Tokenizer } from 'thai-break/dist/tokenizer.js'
import { ThaiTrie } from 'thai-break/dist/trie.js'
import dictUrl from 'thai-break/dist/data/words.dawg?url'
import weightsTsv from 'thai-break/dist/data/word-weights.tsv?raw'
import { logWarn } from './appError'
import { DOMAIN_WORD_LIST } from '../data/thaiDomainWords'

export const ZWSP = '\u200B'

const THAI_RE = /[\u0E01-\u0E5B]/

/** Weight of an average dictionary word (median of word-weights.tsv). */
const DOMAIN_WORD_WEIGHT = 2

/**
 * Game terms the generic dictionary does not know. Together with the generated
 * name/term list they keep xianxia compounds and transliterated names whole
 * (ซ่ง|หลิง instead of ซ่ง|ห|ลิง).
 */
export const DOMAIN_WORDS: readonly string[] = [
  'ผู้บำเพ็ญ', 'กลั่นลมปราณ', 'ทะลวงขั้น', 'สายธรรม', 'ถ้ำบำเพ็ญเพียร',
  'จิตมาร', 'สัตว์อสูร', 'คู่บำเพ็ญ', 'โชควาสนา', 'เต๋าสวรรค์',
  'รากวิญญาณ', 'หินวิญญาณ', 'เคล็ดวิชา', 'ค่ายกล', 'ผู้อาวุโส',
]

const ALL_DOMAIN_WORDS: readonly string[] = [...DOMAIN_WORDS, ...DOMAIN_WORD_LIST]

/** Never touch text the user edits or copies verbatim. */
const SKIP_SELECTOR = [
  'textarea', 'input', 'select', 'option', 'pre', 'code', 'kbd', 'samp',
  'script', 'style', 'noscript', 'template',
  '[contenteditable]:not([contenteditable="false"])',
  '.n-input__textarea-mirror', '[data-thai-break="off"]',
].join(',')

export type ThaiBreaker = (text: string) => string

export function createThaiBreaker(
  dict: ArrayBuffer | Uint8Array,
  weights: string | null = weightsTsv,
  extraWords: readonly string[] = ALL_DOMAIN_WORDS,
): ThaiBreaker {
  const trie = ThaiTrie.fromBinary(dict)
  if (weights) {
    trie.applyWeights(weights)
  }
  for (const word of extraWords) {
    if (!trie.has(word)) {
      trie.add(word, DOMAIN_WORD_WEIGHT)
    }
  }
  const lineBreaker = new LineBreaker(new Tokenizer(trie))
  return (text) => lineBreaker.insertLineBreaks(text)
}

const CACHE_MAX = 4000
const cache = new Map<string, string>()

function segment(text: string, breaker: ThaiBreaker): string {
  let result = cache.get(text)
  if (result === undefined) {
    result = breaker(text)
    if (cache.size >= CACHE_MAX) {
      cache.delete(cache.keys().next().value as string)
    }
    cache.set(text, result)
  }
  return result
}

function isSkipped(node: Node): boolean {
  const parent = node.parentElement
  return !parent || parent.closest(SKIP_SELECTOR) !== null
}

function processTextNode(node: Text, breaker: ThaiBreaker): boolean {
  const data = node.data
  if (data.length < 2 || data.includes(ZWSP) || !THAI_RE.test(data)) {
    return false
  }
  const result = segment(data, breaker)
  if (result === data) {
    return false
  }
  node.data = result
  return true
}

function walk(node: Node, breaker: ThaiBreaker): void {
  if (node.nodeType === Node.TEXT_NODE) {
    if (!isSkipped(node)) {
      processTextNode(node as Text, breaker)
    }
    return
  }
  if (node.nodeType !== Node.ELEMENT_NODE && node.nodeType !== Node.DOCUMENT_FRAGMENT_NODE && node.nodeType !== Node.DOCUMENT_NODE) {
    return
  }
  if (node.nodeType === Node.ELEMENT_NODE && (node as Element).matches(SKIP_SELECTOR)) {
    return
  }
  const walker = document.createTreeWalker(node, NodeFilter.SHOW_TEXT, {
    acceptNode: (text: Node) =>
      isSkipped(text) || !THAI_RE.test((text as Text).data) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT,
  })
  let text = walker.nextNode()
  while (text) {
    processTextNode(text as Text, breaker)
    text = walker.nextNode()
  }
}

/**
 * Insert break opportunities in every Thai text node under `root` and keep
 * doing so as the DOM changes. Returns a stop function.
 */
export function startThaiLineBreaker(root: ParentNode, breaker: ThaiBreaker): () => void {
  walk(root, breaker)
  const observer = new MutationObserver((records) => {
    for (const record of records) {
      if (record.type === 'characterData') {
        if (!isSkipped(record.target)) {
          processTextNode(record.target as Text, breaker)
        }
      } else {
        for (const node of record.addedNodes) {
          walk(node, breaker)
        }
      }
    }
  })
  observer.observe(root, { childList: true, subtree: true, characterData: true })
  return () => observer.disconnect()
}

let stopCurrent: (() => void) | null = null
let pending: Promise<void> | null = null
let loadedBreaker: ThaiBreaker | null = null
let wanted = false

function startLive(breaker: ThaiBreaker): void {
  if (!stopCurrent) {
    stopCurrent = startThaiLineBreaker(document.body, breaker)
  }
}

export function stopThaiLineBreaks(): void {
  wanted = false
  if (stopCurrent) {
    stopCurrent()
    stopCurrent = null
  }
}

/**
 * Enable line breaking for the live document (idempotent). Does nothing
 * outside the browser and in unit tests, where the dictionary is not served.
 */
export function ensureThaiLineBreaks(): Promise<void> {
  if (typeof document === 'undefined' || import.meta.env.MODE === 'test') {
    return Promise.resolve()
  }
  wanted = true
  if (stopCurrent) {
    return Promise.resolve()
  }
  if (loadedBreaker) {
    startLive(loadedBreaker)
    return Promise.resolve()
  }
  if (!pending) {
    pending = fetch(dictUrl)
      .then((res) => {
        if (!res.ok) {
          throw new Error(`HTTP ${res.status}`)
        }
        return res.arrayBuffer()
      })
      .then((dict) => {
        loadedBreaker = createThaiBreaker(dict)
        if (wanted) {
          startLive(loadedBreaker)
        }
      })
      .catch((e) => {
        logWarn('Thai line-break dictionary load', e)
      })
      .finally(() => {
        pending = null
      })
  }
  return pending
}

/** Test hook: forget the live breaker so a new one can be started. */
export function resetThaiLineBreaksForTests(): void {
  stopThaiLineBreaks()
  loadedBreaker = null
  cache.clear()
}
