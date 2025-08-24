def count_words_with_k_vowels(words, k):
    def max_vowels(word):
        vowels = "aeiouAEIOU"
        max_count, count = 0, 0
        for char in word:
            if char in vowels:
                count += 1
                max_count = max(max_count, count)
            else:
                count = 0
        return max_count
    return sum(1 for word in words if max_vowels(word) >= k)

if __name__ == "__main__":
    words = ["see", "queue", "book", "boot"]
    print(count_words_with_k_vowels(words, 2))
