# Mono Color 2.1｜意象導向色彩選擇

設計目標是讓傳播目的、受眾、意象、品牌與辨識需求共同決定油墨。原有單色或雙色印刷限制、網點、留白及主輔色比例保留。

![選色決策圖](color-decision.svg)

選色時同步採用[通用設計與無障礙規範](accessibility.md)。色票通過只是初步篩選，作品實際前景／背景色對及使用情境仍須檢核。

## 使用方式

1. 有指定色碼或品牌色時優先保留。如三色以上，先確認必要油墨。
2. 無指定色時，擷取 2–5 個與目的及意象相符的英文標籤，使用目錄中的 intent_tags。
3. 比較符合油墨數的候選，匹配一個標籤加 3 分。一般文字以底紙對比 4.5:1 為目標。
4. 同分按 palette ID 排序，保留相同 Brief 的決策及替代方案。缺少匹配時應修正標籤。
5. 印刷物應校樣；HSL 與 sRGB 比值均為數位近似值，非實際墨色量測。

```bash
python scripts/select_palette.py --tags quiet reflective natural
python scripts/select_palette.py --tags botanical ecology --family green
python scripts/select_palette.py --ink '#2148B8' --ink '#C65F38'
python scripts/test_palette_selection.py
```

## 意象示例

| Brief 意象 | 主色 | 輔色 |
|---|---|---|
| 夜間、電影、沉靜 | 茄紫 | 粉藍 |
| 電子、科技、活力 | 電光藍 | 碳黑 |
| 自然、民謠、溫暖 | 森林綠 | 陶土橙 |
| 爵士、成熟、觸感 | 酒紅 | 陶土橙 |
| 活動、城市、速度 | 群青 | 安全橙 |
| 研究、中性、資訊 | 炭黑 | 粉藍 |

色彩意象是設計假設，後續可透過 SD 評價或受眾研究驗證。測試涵蓋結構化意象輸入、明確色碼、色相家族、文字對比及重現性；尚非實際圖像生成品質測試。

## 工具分工

Mono Color 負責印刷風格主視覺，流程與研究架構交由 diagram-design 保存 SVG 文字及連線，網頁設計交由 gemini-frontend-design。參考原有圖例仍須依授權及來源聲明使用。

## 參考資料

- [W3C WCAG Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- [W3C CSS Color 4 — HSL](https://www.w3.org/TR/css-color-4/#the-hsl-notation)
