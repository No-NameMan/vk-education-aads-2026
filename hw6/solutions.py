# 1. Наибольшая непрерывная возрастающая последовательность.
# current - длина возрастающего фрагмента, заканчивающегося в текущей позиции.
# Если очередной элемент больше предыдущего, увеличиваем current на 1.
# Иначе начинаем новый фрагмент. best хранит максимум среди всех фрагментов.
# Время O(n), дополнительная память O(1).
def longest_increasing_run(nums):
    if not nums:
        return 0

    current = best = 1

    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            current += 1
        else:
            current = 1

        best = max(best, current)

    return best


# 2. Треугольник Паскаля.
# Крайние элементы каждой строки равны 1. Каждый внутренний элемент
# равен сумме двух соседних элементов предыдущей строки.
# Всего в n строках n*(n+1)/2 элементов.
# Время O(n^2), память O(n^2) на результат и O(1) сверх него.
def pascal_triangle(n):
    triangle = []

    for i in range(n):
        triangle.append([1] * (i + 1))

        for j in range(1, i):
            triangle[i][j] = triangle[i - 1][j - 1] + triangle[i - 1][j]

    return triangle


# 3. Размен монет.
# dp[s] - минимальное количество монет для набора суммы s.
# Для нулевой суммы нужно 0 монет, остальные суммы пока недостижимы.
# Любой размен суммы s заканчивается добавлением монеты номинала coin.
# Перебираем все такие монеты и берем минимум dp[s-coin]+1.
# Суммы обрабатываем по возрастанию, поэтому меньшие состояния уже известны.
# Номиналы положительные целые, amount неотрицателен, монеты не ограничены.
# Время O(A*(k+1)), память O(A+1), где A = amount, k = len(coins).
def coin_change(coins, amount):
    unreachable = amount + 1
    dp = [unreachable] * (amount + 1)
    dp[0] = 0

    for s in range(1, amount + 1):
        for coin in coins:
            if coin <= s:
                dp[s] = min(dp[s], dp[s - coin] + 1)

    return -1 if dp[amount] == unreachable else dp[amount]


# 4. Максимальный палиндром в строке.
# Каждый палиндром имеет центр: символ или промежуток между символами.
# Проверяем оба типа центров и расширяем границы, пока символы совпадают.
# Так для каждого центра находится самый длинный палиндром с этим центром.
# Запоминаем границы самого длинного из найденных палиндромов.
# Время O(n^2), дополнительная память O(1) без учета результата O(n).
def longest_palindrome(s):
    best_start = best_len = 0

    def expand(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1

        return left + 1, right - left - 1

    for i in range(len(s)):
        for start, length in (expand(i, i), expand(i, i + 1)):
            if length > best_len:
                best_start = start
                best_len = length

    return s[best_start:best_start + best_len]
