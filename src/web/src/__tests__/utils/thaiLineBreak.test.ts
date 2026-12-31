import { readFileSync } from 'node:fs'
import { createRequire } from 'node:module'
import { afterEach, beforeEach, describe, expect, it } from 'vitest'
import {
  ZWSP,
  createThaiBreaker,
  startThaiLineBreaker,
} from '@/utils/thaiLineBreak'

const require = createRequire(import.meta.url)
// copy into this realm's ArrayBuffer (jsdom's Uint8Array differs from Node's Buffer)
const dictionary: ArrayBuffer = new Uint8Array(readFileSync(require.resolve('thai-break/dist/data/words.dawg'))).buffer

const strip = (text: string) => text.split(ZWSP).join('')
const SENTENCE = 'จำนวนสำนักควรน้อยกว่าครึ่งหนึ่งของผู้บำเพ็ญเริ่มต้น'

describe('thaiLineBreak', () => {
  let breaker: (text: string) => string
  let root: HTMLElement

  beforeEach(() => {
    breaker = createThaiBreaker(dictionary)
    root = document.createElement('div')
    document.body.appendChild(root)
  })

  afterEach(() => {
    root.remove()
  })

  describe('createThaiBreaker', () => {
    it('adds break opportunities at word boundaries and nothing else', () => {
      const result = breaker(SENTENCE)

      expect(result).toContain(ZWSP)
      expect(strip(result)).toBe(SENTENCE)
    })

    it('keeps compound words whole where the browser dictionary cuts them', () => {
      expect(breaker(SENTENCE).split(ZWSP)).toEqual(
        expect.arrayContaining(['เริ่มต้น', 'ครึ่ง', 'หนึ่ง', 'สำนัก']),
      )
      expect(breaker('โอกาสเกิดความสามารถพิเศษตั้งแต่กำเนิด').split(ZWSP)).toEqual(
        expect.arrayContaining(['ตั้งแต่', 'กำเนิด']),
      )
    })

    it('keeps the xianxia domain terms in one piece', () => {
      const result = breaker('ผู้บำเพ็ญกลั่นลมปราณในถ้ำบำเพ็ญเพียรเพื่อทะลวงขั้น')

      expect(result.split(ZWSP)).toEqual(
        expect.arrayContaining(['ผู้บำเพ็ญ', 'กลั่นลมปราณ', 'ถ้ำบำเพ็ญเพียร', 'ทะลวงขั้น']),
      )
    })

    it('keeps transliterated names and sect names whole, breakable after the prefix', () => {
      expect(breaker('ซ่งหลิงแห่งสำนักฌานสุเมรุ').split(ZWSP)).toEqual(
        ['ซ่ง', 'หลิง', 'แห่ง', 'สำนัก', 'ฌานสุเมรุ'],
      )
    })

    it('never changes the visible text of mixed content', () => {
      const mixed = 'Base URL: http://127.0.0.1:8080/v1 — โมเดล qwen4-35b (ทดสอบ)'

      expect(strip(breaker(mixed))).toBe(mixed)
    })
  })

  describe('startThaiLineBreaker', () => {
    it('segments Thai text already in the subtree', () => {
      root.innerHTML = '<p>จำนวนสำนักควรน้อยกว่าครึ่งหนึ่ง</p><p>Plain English 123</p>'

      const stop = startThaiLineBreaker(root, breaker)

      const [thai, english] = root.querySelectorAll('p')
      expect(thai.firstChild!.data).toContain(ZWSP)
      expect(strip(thai.firstChild!.data)).toBe('จำนวนสำนักควรน้อยกว่าครึ่งหนึ่ง')
      expect(english.textContent).toBe('Plain English 123')
      stop()
    })

    it('leaves editable, mirrored and opted-out text alone', () => {
      root.innerHTML = [
        '<textarea>จำนวนสำนักควรน้อยกว่า</textarea>',
        '<div class="n-input__textarea-mirror">จำนวนสำนักควรน้อยกว่า</div>',
        '<pre><code>จำนวนสำนักควรน้อยกว่า</code></pre>',
        '<div contenteditable="true"><span>จำนวนสำนักควรน้อยกว่า</span></div>',
        '<div data-thai-break="off"><span>จำนวนสำนักควรน้อยกว่า</span></div>',
      ].join('')

      const stop = startThaiLineBreaker(root, breaker)

      for (const el of root.querySelectorAll('textarea, div, code, span')) {
        expect(el.textContent).not.toContain(ZWSP)
      }
      stop()
    })

    it('segments nodes added later and text rewritten by the framework', async () => {
      const stop = startThaiLineBreaker(root, breaker)

      const late = document.createElement('span')
      late.textContent = 'โอกาสเกิดความสามารถพิเศษตั้งแต่กำเนิด'
      root.appendChild(late)
      await Promise.resolve()
      expect(late.firstChild!.data).toContain(ZWSP)

      // Vue writes the new raw string on update; the observer re-segments it
      late.textContent = 'การตั้งค่าโมเดลภาษาที่ใช้ในการจำลองโลก'
      await Promise.resolve()
      expect(late.firstChild!.data).toContain(ZWSP)
      expect(strip(late.firstChild!.data)).toBe('การตั้งค่าโมเดลภาษาที่ใช้ในการจำลองโลก')

      stop()
      late.textContent = 'บันทึกเกมหลังจากทุกรอบ'
      await Promise.resolve()
      expect(late.firstChild!.data).toBe('บันทึกเกมหลังจากทุกรอบ')
    })
  })
})
