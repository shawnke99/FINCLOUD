from solution import stopWords

def test_stopWords():
    """測試 stopWords 函數的各種情況"""
    
    # 測試案例 1: 基本範例
    text1 = "a mouse is smaller than a dog but a dog is stronger"
    k1 = 2
    result1 = stopWords(text1, k1)
    expected1 = ['a', 'is', 'dog']
    print(f"測試 1: {'✓ 通過' if result1 == expected1 else '✗ 失敗'}")
    print(f"  輸入: text = \"{text1}\", k = {k1}")
    print(f"  輸出: {result1}")
    print(f"  期望: {expected1}\n")
    
    # 測試案例 2: 單詞出現超過 k 次
    text2 = "the cat and the dog and the mouse"
    k2 = 2
    result2 = stopWords(text2, k2)
    expected2 = ['the', 'and']  # 'the' 出現 3 次, 'and' 出現 2 次
    print(f"測試 2: {'✓ 通過' if result2 == expected2 else '✗ 失敗'}")
    print(f"  輸入: text = \"{text2}\", k = {k2}")
    print(f"  輸出: {result2}")
    print(f"  期望: {expected2}")
    print(f"  說明: 'the' 出現 3 次 (>= 2), 'and' 出現 2 次 (>= 2)\n")
    
    # 測試案例 3: k = 1 (所有單詞都符合)
    text3 = "hello world hello"
    k3 = 1
    result3 = stopWords(text3, k3)
    expected3 = ['hello', 'world']
    print(f"測試 3: {'✓ 通過' if result3 == expected3 else '✗ 失敗'}")
    print(f"  輸入: text = \"{text3}\", k = {k3}")
    print(f"  輸出: {result3}")
    print(f"  期望: {expected3}\n")
    
    # 測試案例 4: 高 k 值
    text4 = "a a a b b c"
    k4 = 3
    result4 = stopWords(text4, k4)
    expected4 = ['a']  # 只有 'a' 出現 3 次
    print(f"測試 4: {'✓ 通過' if result4 == expected4 else '✗ 失敗'}")
    print(f"  輸入: text = \"{text4}\", k = {k4}")
    print(f"  輸出: {result4}")
    print(f"  期望: {expected4}\n")
    
    # 測試案例 5: 沒有單詞符合條件
    text5 = "one two three four five"
    k5 = 2
    result5 = stopWords(text5, k5)
    expected5 = []
    print(f"測試 5: {'✓ 通過' if result5 == expected5 else '✗ 失敗'}")
    print(f"  輸入: text = \"{text5}\", k = {k5}")
    print(f"  輸出: {result5}")
    print(f"  期望: {expected5}\n")
    
    # 測試案例 6: 保持第一次出現順序
    text6 = "z a b a z b z"
    k6 = 2
    result6 = stopWords(text6, k6)
    expected6 = ['z', 'a', 'b']  # 按 z, a, b 的順序第一次出現
    print(f"測試 6: {'✓ 通過' if result6 == expected6 else '✗ 失敗'}")
    print(f"  輸入: text = \"{text6}\", k = {k6}")
    print(f"  輸出: {result6}")
    print(f"  期望: {expected6}")
    print(f"  說明: z 第一次出現在位置 0, a 在位置 1, b 在位置 2\n")

if __name__ == '__main__':
    test_stopWords()
