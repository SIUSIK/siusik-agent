# Development notes

[English](README.md) · [繁體中文](README.zh-Hant.md)

## 31 December 2026 · Remembering a partial action

The fourth offline example separates intention, dispatch and measurement. It preserves a location as past evidence. Six new cases cover partial delivery, old tickets, failed attempts, contradictory receipts, observation without action and ambiguous duplicate steps. These twenty checks across the two suites establish behaviour only for the synthetic examples. They provide no player outcomes or live game success rate.

第四個離線例子分開意圖、派發及實測，並保留過去的位置。新增六項測試，涵蓋部分完成、舊回報、失敗、矛盾證據、單純觀察及步驟編號重複。兩組合共二十項測試只驗證示例規則。遊戲中的實際表現和玩家理解仍須另外研究。

## 26 December 2026

### What happens if Black keeps holding on?

The first [example](demo.py) now shows two continuations of the same lift. Keep the same support and the same player input. In one case SiuSik continues. In the other she begins to lower Black. The new [test](test_agency.py) follows that second case to the ground and checks that holding the button cannot start another lift by itself.

The river example now also prints the result of removing the second reading. When both readings are present, the level is unchanged. With one reading, the change is unknown.

### How this connects to the game

In the Unreal prototype, I’m checking what happens when either side ends contact. Can Black move freely again? Can the player tell who ended the interaction? A test can check the first question. For the second, I need to hear what players noticed.

The standalone suite now has **14 tests**. It uses the same three synthetic examples and runs without a game installation. The game has separate checks.

### 本次更新

假如 Black 一直按住按鍵，SiuSik 仍然可以主動放下牠。新增的測試一路跟到 Black 着地，確認按鍵持續按下也不會自動再抱起。河面示例則讓你比較「水位不變」和「欠缺第二次讀數」兩種情況。

我也在遊戲原型中檢查雙方中止接觸的情況。放下 Black 後，牠能否再次自由走動？玩家又能否看出是誰先放手？第一條可以用程式測試，第二條要聽玩家怎樣說。公開版的 14 項 Python 測試只使用模擬資料。

## 23 December 2026

### Standalone Python sample

Three deterministic examples and 13 unit tests cover coordinated movement, cancellation and the limits of observation. The examples use synthetic numbers and events. The tests can be reproduced locally with the commands in the README.

### Research prototype

The working game links a language model to an Unreal Engine environment. The model first expresses an intention in its own words. A separate step translates it into a proposed action. The system checks the actor, circumstances and available evidence before issuing a command. A later observation can reflect what the engine measured.

A controlled interruption showed why the distinction matters. A movement had already begun when a stop was requested. The route stayed stopped until a fresh request arrived. Likewise, initiating a reach did not by itself lift Black in the controlled contact tests.

The engineering build is under review. The controlled conditions do not establish that a character would initiate the same interaction spontaneously. How players interpret the behaviour remains an open research question.

This page records a dated summary. The public example and the research build have separate test sets.
