# Stop Words 問題分析

## 您原始程式碼的問題

```python
def stopWords(text, k):
    counts = {}
    result = []
    
    for n in words:  # ❌ 問題1: words 變數未定義
        counts[n] = counts.get(n,0)+1
    
    if counts[n] == k:  # ❌ 問題2: 應該是 >= k（至少k次）
        result.append(n)  # ❌ 問題3: 這行在迴圈外，只會檢查最後一個單詞
    
    return result
```

## 主要問題：

### 1. **變數未定義**
- `words` 變數從未被定義
- 需要先將 `text` 用 `split()` 分割成單詞列表

### 2. **條件判斷錯誤**
- 題目要求：「出現**至少 k 次**」（at least k times）
- 您的程式碼：`== k`（恰好 k 次）
- 應該改為：`>= k`

### 3. **邏輯結構錯誤**
- `if counts[n] == k:` 這行在 for 迴圈外面
- 這樣只會檢查最後一個單詞 `n`
- 需要遍歷所有單詞來檢查哪些符合條件

### 4. **順序保持**
- 題目要求按「第一次出現」的順序返回
- 需要追蹤已經加入的單詞，避免重複

## 正確的解決方案

```python
def stopWords(text, k):
    counts = {}
    result = []
    
    # 步驟1: 將文本分割成單詞
    words = text.split()
    
    # 步驟2: 計算每個單詞的出現次數
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    
    # 步驟3: 按第一次出現順序，找出出現至少 k 次的單詞
    seen = set()
    for word in words:
        if word not in seen and counts[word] >= k:  # >= k，不是 == k
            result.append(word)
            seen.add(word)
    
    return result
```

## 為什麼有些測試通過，有些不通過？

- **通過的測試**：可能剛好測試案例中單詞出現**恰好 k 次**
- **失敗的測試**：測試案例中單詞出現**超過 k 次**，但您的程式用 `== k` 所以漏掉了這些單詞

## 範例說明

假設 text = "a mouse is smaller than a dog but a dog is stronger", k = 2

單詞出現次數：
- "a": 3 次 ✓ (>= 2)
- "is": 2 次 ✓ (>= 2)
- "dog": 2 次 ✓ (>= 2)
- 其他單詞: 1 次 ✗ (< 2)

正確輸出：['a', 'is', 'dog']
