def stopWords(text, k):
    """
    找出文本中出現至少 k 次的單詞
    
    參數:
        text: 輸入的字串
        k: 最少出現次數
    
    返回:
        按第一次出現順序排列的單詞列表
    """
    counts = {}
    result = []
    
    # 將文本分割成單詞（以空格分隔）
    words = text.split()
    
    # 計算每個單詞出現的次數
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    
    # 按照第一次出現的順序，找出出現至少 k 次的單詞
    seen = set()
    for word in words:
        if word not in seen and counts[word] >= k:
            result.append(word)
            seen.add(word)
    
    return result


if __name__ == '__main__':
    # 測試範例
    text = "a mouse is smaller than a dog but a dog is stronger"
    k = 2
    print(f"Input: text = \"{text}\", k = {k}")
    print(f"Output: {stopWords(text, k)}")
    print(f"Expected: ['a', 'is', 'dog']")
