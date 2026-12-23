---
jupytext:
  formats: md:myst
  text_representation:
    extension: .md
    format_name: myst
    format_version: 0.13
    jupytext_version: 1.11.5
kernelspec:
  display_name: Python 3
  language: python
  name: python3
---
42の錬
======
以下の問題について、

- プログラムが何をしているか
- 何が出力されるか

を考え、言葉で説明しましょう。

````{exercise}
```python
x = 5
y = 10
z = x + y * 2
print(z)
```
````

````{dropdown} 解答例

出力：

```
25
```

このプログラムは、変数に値を代入し、四則演算の結果を表示しています。

`x`に5を、`y`に10を代入しています。
そのあと、`y`を2倍した結果と`x`を足した結果を`z`に代入しています。
最後に`z`の値（25）を出力しています。

````

````{exercise}
```python
a = 10
b = 3
print(a // b)
print(a % b)
```
````

````{dropdown} 解答例

出力：

```
3
1
```

このプログラムは、整数の割り算の商と余りを求めています。

`a`に10を、`b`に3を代入しています。
そのあと、`a`を`b`で割った商を`//`で、`a`を`b`で割った余りを`%`で求めて表示しています。

````

````{exercise}
```python
name = "Python"
age = 18
print(f"私は{age}歳で、{name}を学んでいます。")
```
````

````{dropdown} 解答例

出力：

```
私は18歳で、Pythonを学んでいます。
```

`name`に"Python"を、`age`に18を代入しています。
そのあと、**f文字列**を使って変数の値を文字列に埋め込んで出力しています。

````

````{exercise}
```python
numbers = [10, 5, 8, 3, 7]
print(numbers[0])
print(numbers[-1])
```
````

````{dropdown} 解答例

出力：

```
10
7
```

このプログラムは、リストの最初の要素と最後の要素を表示しています。

`numbers`に[10, 5, 8, 3, 7]というリストを代入しています。
そのあと、`numbers`の最初の要素を`numbers[0]`で、最後の要素を`numbers[-1]`で表示しています。

````

````{exercise}
```python
numbers = [10, 20, 30, 40, 50]
numbers[2] = 99
print(numbers)
```
````

````{dropdown} 解答例

出力：

```
[10, 20, 99, 40, 50]
```

このプログラムは、リストの特定の位置の要素を変更して表示しています。

`numbers`に[10, 20, 30, 40, 50]というリストを代入しています。
そのあと、`numbers`の3番目の要素（インデックス2）を99に変更しています。
最後に`numbers`の値を出力しています。

````

````{exercise}
```python
numbers = [1, 2, 3, 4, 5]
print(len(numbers))
print(sum(numbers))
```
````

````{dropdown} 解答例

出力：

```
5
15
```

このプログラムは、リストの要素数と合計を表示しています。

`numbers`に[1, 2, 3, 4, 5]というリストを代入しています。
そのあと、`numbers`の要素数を`len()`で、合計を`sum()`で求めて表示しています。

````

````{exercise}
```python
numbers = [5, 2, 8, 1, 9]
print(min(numbers))
print(max(numbers))
```
````

````{dropdown} 解答例

出力：

```
1
9
```

このプログラムは、リストの最小値と最大値を表示しています。

`numbers`に[5, 2, 8, 1, 9]というリストを代入しています。
そのあと、`numbers`の最小値を`min()`で、最大値を`max()`で求めて表示しています。

````

````{exercise}
```python
numbers = [3, 1, 4, 1, 5]
print(3 in numbers)
print(2 in numbers)
```
````

````{dropdown} 解答例

出力：

```
True
False
```

このプログラムは、リストに特定の値が含まれているかを確認しています。

`numbers`に[3, 1, 4, 1, 5]というリストを代入しています。
そのあと、`3`と`2`のそれぞれが`numbers`に含まれているかを`in`で確認しています。
最後に、それぞれの結果を出力しています。

````

````{exercise}
```python
temperature = 25
if temperature > 30:
    message = "暑いです"
elif temperature > 20:
    message = "快適です"
else:
    message = "寒いです"
print(message)
```
````

````{dropdown} 解答例

出力：

```
快適です
```

`temperature`に25を代入しています。
そのあと`temperature`の値によって条件分岐しています。
`temperature`が30より大きい場合は「暑いです」、20より大きく30以下の場合は「快適です」、
それ以外の場合は「寒いです」を変数`message`に代入しています。
最後に`message`の値を出力しています。

````

````{exercise}
```python
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "D"
print(grade)
```
````

````{dropdown} 解答例

出力：

```
B
```

このプログラムは、点数に応じて成績を表示しています。

`score`に85を代入しています。
そのあと、`score`の値によって条件分岐しています。
`score`が90以上の場合は「A」、80以上90未満の場合は「B」、70以上80未満の場合は「C」、それ以外の場合は「D」を変数`grade`に代入しています。
最後に`grade`の値を出力しています。

````

````{exercise}
```python
x = 15
y = 4
print(x > 10 and y < 5)
print(x > 20 or y < 5)
```
````

````{dropdown} 解答例

出力：

```
True
True
```

このプログラムは、論理演算子`and`と`or`を使った条件式を評価しています。

`x`に15を、`y`に4を代入しています。
そのあと、`x`が10より大きいかつ`y`が5より小さいかを`and`で、`x`が20より大きいか`y`が5より小さいかを`or`で評価しています。
最後に、それぞれの結果を出力しています。

````

````{exercise}
```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(numbers[2:5])
print(numbers[5:])
```
````

````{dropdown} 解答例

出力：

```
[3, 4, 5]
[6, 7, 8, 9, 10]
```

このプログラムは、リストの3番目から5番目の要素と、6番目以降の要素を表示しています。

`numbers`に[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]というリストを代入しています。
そのあと、`numbers`の3番目から5番目の要素を`numbers[2:5]`で、6番目以降の要素を`numbers[5:]`で表示しています。

````

````{exercise}
```python
data = [10, 20, 30, 40, 50]
print(data[1:4])
print(data[::2])
```
````

````{dropdown} 解答例

出力：

```
[20, 30, 40]
[10, 30, 50]
```

このプログラムは、リストのスライス記法で部分リストと飛び飛びの要素を取得して表示しています。

`data`に[10, 20, 30, 40, 50]というリストを代入しています。
そのあと、`data`の2番目から4番目の要素を`data[1:4]`で、
先頭から1つおきの要素を`data[::2]`で取得して表示しています。

````

````{exercise}
```python
original = [1, 2, 3]
multiplied = original * 3
print(multiplied)
print(len(multiplied))
```
````

````{dropdown} 解答例

出力：

```
[1, 2, 3, 1, 2, 3, 1, 2, 3]
9
```

このプログラムは、リストを3回繰り返した新しいリストを作成し、その内容と長さを表示しています。

`original`に[1, 2, 3]というリストを代入しています。
`multiplied`に`original`を3回繰り返したリストを代入しています。
そのあと、`multiplied`の値とその長さを出力しています。

````

````{exercise}
```python
numbers = [2, 4, 6, 8]
total = 0
for num in numbers:
    total += num
print(total)
```
````

````{dropdown} 解答例

出力：

```
20
```

`numbers`に[2, 4, 6, 8]というリストを、`total`に0を代入しています。
そのあと、`numbers`の要素を順番に取り出して、それぞれを`total`に足しています。
最後に`total`の値を出力しています。

````

````{exercise}
```python
count = 0
for i in range(1, 11):
    if i % 3 == 0:
        count += 1
print(count)
```
````

````{dropdown} 解答例

出力：

```
3
```

このプログラムは、1から10までの中で3の倍数の個数を数えています。

`count`に0を代入しています。
そのあと、`i`に1から10までの数を順番に代入しています。
`i`が3の倍数の場合は`count`に1を足しています。
最後に`count`の値を出力しています。

````

````{exercise}
```python
text = "apple"
count = 0
for char in text:
    if char == 'p':
        count += 1
print(count)
```
````

````{dropdown} 解答例

出力：

```
2
```

このプログラムは、文字列の中に'p'が何個あるかを数えて表示しています。

`text`に"apple"という文字列を代入しています。
`count`に0を代入しています。
そのあと、`text`の要素を順番に取り出して、`char`に代入しています。
`char`が'p'の場合は`count`に1を足しています。
最後に`count`の値を出力しています。

````

````{exercise}
```python
text = "programming"
vowels = "aeiou"
count = 0
for char in text:
    if char in vowels:
        count += 1
print(count)
```
````

````{dropdown} 解答例

出力：

```
3
```

このプログラムは、文字列の中の母音の個数を数えています。

`text`に"programming"という文字列を、`vowels`に"aeiou"という文字列を代入しています。
`count`に0を代入しています。
そのあと、`text`の要素を順番に取り出して、`char`に代入しています。
`char`が`vowels`に含まれている場合は`count`に1を足しています。
最後に`count`の値を出力しています。

````

````{exercise}
```python
data = [1, 5, 3, 9, 2, 8]
count = 0
for num in data:
    if 3 <= num <= 7:
        count += 1
print(count)
```
````

````{dropdown} 解答例

出力：

```
2
```

このプログラムは、リストの中から3以上7以下の数の個数を数えて表示しています。

`data`に[1, 5, 3, 9, 2, 8]というリストを代入しています。
`count`に0を代入しています。
そのあと、`data`の要素を順番に取り出して、`num`に代入しています。
`3 <= num <= 7`は`3 <= num and num <= 7`と同じ意味で、`num`が3以上7以下の場合は`count`に1を足しています。
最後に`count`の値を出力しています。

````

````{exercise}
```python
numbers = [10, 5, 15, 3, 12]
count = 0
for num in numbers:
    if num > 8:
        count += 1
print(count)
```
````

````{dropdown} 解答例

出力：

```
3
```

このプログラムは、リストの中から8より大きい数の個数を数えて表示しています。

`numbers`に[10, 5, 15, 3, 12]というリストを代入しています。
`count`に0を代入しています。
そのあと、`numbers`の要素を順番に取り出して、`num`に代入しています。
`num`が8より大きい場合は`count`に1を足しています。
最後に`count`の値を出力しています。

````

````{exercise}
```python
result = ""
for i in range(5):
    result += str(i)
print(result)
```
````

````{dropdown} 解答例

出力：

```
01234
```

このプログラムは、0から4までの数値を文字列に変換し、連結して表示しています。

`result`に空の文字列を代入しています。
そのあと、`i`に0,1,2,3,4を順番に代入しています。
`i`を文字列に変換して`result`に連結しています。
最後に`result`の値を出力しています。

````

````{exercise}
```python
total = 0
for i in range(1, 6):
    total += i * i
print(total)
```
````

````{dropdown} 解答例

出力：

```
55
```

このプログラムは、1から5までの数の2乗の合計を求めて表示しています。

`total`に0を代入しています。
そのあと、`i`に1,2,3,4,5を順番に代入しています。
`total`に`i`の2乗を足しています。
最後に`total`の値を出力しています。

````

````{exercise}
```python
numbers = [1, 2, 3, 4, 5]
even_numbers = []
for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)
print(even_numbers)
```
````

````{dropdown} 解答例

出力：

```
[2, 4]
```

このプログラムは、リストの中から偶数だけを取り出して新しいリストを作成し、表示しています。

`numbers`に[1, 2, 3, 4, 5]というリストを代入しています。
`even_numbers`に空のリストを代入しています。
そのあと、`numbers`の要素を順番に取り出して、`num`に代入しています。
`num`が偶数の場合は`even_numbers`に`num`を追加しています。
最後に`even_numbers`の値を出力しています。

````

````{exercise}
```python
numbers = [1, 2, 3]
doubled = []
for num in numbers:
    doubled.append(num * 2)
print(doubled)
```
````

````{dropdown} 解答例

出力：

```
[2, 4, 6]
```

このプログラムは、リストの各要素を2倍にした新しいリストを作成し、表示しています。

`numbers`に[1, 2, 3]というリストを代入しています。
`doubled`に空のリストを代入しています。
そのあと、`numbers`の要素を順番に取り出して、`num`に代入しています。
`num`を2倍にして`doubled`に追加しています。
最後に`doubled`の値を出力しています。

````

````{exercise}
```python
numbers = [5, 2, 8, 1, 9]
max_num = numbers[0]
for num in numbers:
    if num > max_num:
        max_num = num
print(max_num)
```
````

````{dropdown} 解答例

出力：

```
9
```

このプログラムは、リストの中から最大値を見つけて表示しています。

`numbers`に[5, 2, 8, 1, 9]というリストを代入しています。
`max_num`に`numbers`の最初の要素を代入しています。
そのあと、`numbers`の要素を順番に取り出して、`num`に代入しています。
`num`が`max_num`より大きい場合は`max_num`に`num`を代入しています。
最後に`max_num`の値を出力しています。

````

````{exercise}
```python
base = 2
exponent = 4
result = 1
for i in range(exponent):
    result *= base
print(result)
```
````

````{dropdown} 解答例

出力：

```
16
```

このプログラムは、2の4乗を計算して表示しています。

`base`に2を、`exponent`に4を代入しています。
`result`に1を代入しています。
そのあと、`i`に0,1,2,3を順番に代入しています。
`result`に`base`を掛けています。
最後に`result`の値を出力しています。

````

````{exercise}
```python
numbers = [2, 4, 6, 8, 10]
product = 1
for num in numbers:
    product *= num
print(product)
```
````

````{dropdown} 解答例

出力：

```
3840
```

このプログラムは、リストの全要素の積を計算して表示しています。

`numbers`に[2, 4, 6, 8, 10]というリストを代入しています。
`product`に1を代入しています。
そのあと、`numbers`の要素を順番に取り出して、`num`に代入しています。
`product`に`num`を掛けています。
最後に`product`の値を出力しています。

````

````{exercise}
```python
words = ["cat", "elephant", "dog", "tiger"]
longest = words[0]
for word in words:
    if len(word) > len(longest):
        longest = word
print(longest)
```
````

````{dropdown} 解答例

出力：

```
elephant
```

このプログラムは、リストの中から最も長い文字列を見つけて表示しています。

`words`に["cat", "elephant", "dog", "tiger"]というリストを代入しています。
`longest`に`words`の最初の要素を代入しています。
そのあと、`words`の要素を順番に取り出して、`word`に代入しています。
`word`の長さが`longest`の長さより長い場合は`longest`に`word`を代入しています。
最後に`longest`の値を出力しています。

````

````{exercise}
```python
numbers = [1, 2, 2, 3, 3, 3, 4]
unique = []
for num in numbers:
    if num not in unique:
        unique.append(num)
print(unique)
```
````

````{dropdown} 解答例

出力：

```
[1, 2, 3, 4]
```

このプログラムは、リストから重複を除いた新しいリストを作成し、表示しています。

`numbers`に[1, 2, 2, 3, 3, 3, 4]というリストを代入しています。
`unique`に空のリストを代入しています。
そのあと、`numbers`の要素を順番に取り出して、`num`に代入しています。
`num`が`unique`に含まれていない場合は`unique`に`num`を追加しています。
最後に`unique`の値を出力しています。

````

````{exercise}
```python
numbers = [15, 25, 35, 45, 55]
target = 35
index = -1
for i in range(len(numbers)):
    if numbers[i] == target:
        index = i
        break
print(index)
```
````

````{dropdown} 解答例

出力：

```
2
```

このプログラムは、リストの中から特定の値を検索し、そのインデックスを見つけて表示しています。

`numbers`に[15, 25, 35, 45, 55]というリストを代入しています。
`target`に35を代入しています。
`index`に-1を代入しています。
そのあと、`i`に0,1,2,3,4を順番に代入しています。
`numbers[i]`が`target`と等しい場合は`index`に`i`を代入してループを抜けています。
この例では`i`が2のときに見つかるため、3と4は代入されません。
最後に`index`の値を出力しています。

````

````{exercise}
```python
data = [1, 2, 3, 4, 5]
result = [x * 2 for x in data if x % 2 == 1]
print(result)
```
````

````{dropdown} 解答例

出力：

```
[2, 6, 10]
```

このプログラムは、リストの中から奇数だけを取り出して2倍にした新しいリストを作成し、表示しています。

`data`に[1, 2, 3, 4, 5]というリストを代入しています。
そのあと、**リスト内包表記**を使って、`data`の要素を順番に取り出し、奇数（`x % 2 == 1`）の場合だけ2倍にして`result`に追加しています。
最後に`result`の値を出力しています。

リスト内包表記は `[式 for 変数 in リスト if 条件]` という書き方で、`for`文と`if`文を1行にまとめたものです。

````

````{exercise}
```python
for i in range(3):
    for j in range(2):
        print(f"{i}-{j}")
```
````

````{dropdown} 解答例

出力：

```
0-0
0-1
1-0
1-1
2-0
2-1
```

このプログラムは、二重ループで、外側の`i`が0,1,2、内側の`j`が0,1を取り、それぞれの組み合わせを表示しています。

`i`に0,1,2を順番に代入しています。
`j`に0,1を順番に代入しています。
そのあと、`i`と`j`を表示しています。

外側のループが1回進むごとに、内側のループが最後まで実行されることを確認しましょう。

````

````{exercise}
```python
matrix = [[1, 2], [3, 4], [5, 6]]
for row in matrix:
    print(row[1])
```
````

````{dropdown} 解答例

出力：

```
2
4
6
```

このプログラムは、2次元リストの各行の2番目の要素（インデックス1）を表示しています。

`matrix`に[[1, 2], [3, 4], [5, 6]]という2次元リストを代入しています。
そのあと、`matrix`の要素を順番に取り出して、`row`に代入しています。
`row`の2番目の要素を表示しています。

````

````{exercise}
```python
matrix = [[1, 2, 3], [4, 5, 6]]
for row in matrix:
    for element in row:
        print(element, end=" ")
    print()
```
````

````{dropdown} 解答例

出力：

```
1 2 3 
4 5 6 
```

このプログラムは、2次元リストの全要素を行ごとに表示しています。

`matrix`に[[1, 2, 3], [4, 5, 6]]という2次元リストを代入しています。
そのあと、`matrix`の要素を順番に取り出して、`row`に代入しています。
`row`の要素を順番に取り出して、`element`に代入しています。
`element`を表示しています。

````

````{exercise}
```python
matrix = [[2, 4], [6, 8], [10, 12]]
column_sum = 0
for row in matrix:
    column_sum += row[0]
print(column_sum)
```
````

````{dropdown} 解答例

出力：

```
18
```

このプログラムは、2次元リストの最初の列（インデックス0）の合計を計算して表示しています。

`matrix`に[[2, 4], [6, 8], [10, 12]]という2次元リストを代入しています。
`column_sum`に0を代入しています。
そのあと、`matrix`の要素を順番に取り出して、`row`に代入しています。
`column_sum`に`row`の最初の要素を足しています。
最後に`column_sum`の値を出力しています。

````

````{exercise}
```python
words = ["apple", "banana", "cherry"]
for i, word in enumerate(words):
    print(f"{i}: {word}")
```
````

````{dropdown} 解答例

出力：

```
0: apple
1: banana
2: cherry
```

このプログラムは、リストの要素とインデックスを表示しています。

`words`に["apple", "banana", "cherry"]というリストを代入しています。
そのあと、`words`のインデックスと要素を順番に取り出して、`i`と`word`に代入しています。
`i`と`word`を表示しています。

`enumerate()`でインデックスと値を同時に取得しています。

````

````{exercise}
```python
numbers = [1, 2, 3, 4, 5]
sum_odd = 0
sum_even = 0
for num in numbers:
    if num % 2 == 0:
        sum_even += num
    else:
        sum_odd += num
print(sum_odd)
print(sum_even)
```
````

````{dropdown} 解答例

出力：

```
9
6
```

このプログラムは、リストの中から奇数の合計と偶数の合計を別々に計算して表示しています。

`numbers`に[1, 2, 3, 4, 5]というリストを代入しています。
`sum_odd`に0を代入しています。
`sum_even`に0を代入しています。
そのあと、`numbers`の要素を順番に取り出して、`num`に代入しています。
`num`が偶数の場合は`sum_even`に`num`を足し、奇数の場合は`sum_odd`に`num`を足しています。
最後に`sum_odd`と`sum_even`の値を出力しています。

````

````{exercise}
```python
grades = [85, 92, 78, 96, 88]
above_90 = []
below_80 = []
for grade in grades:
    if grade >= 90:
        above_90.append(grade)
    elif grade < 80:
        below_80.append(grade)
print(above_90)
print(below_80)
```
````

````{dropdown} 解答例

出力：

```
[92, 96]
[78]
```

このプログラムは、点数のリストから90点以上の点数と80点未満の点数を取り出し、別々のリストに入れて表示しています。

`grades`に[85, 92, 78, 96, 88]というリストを代入しています。
`above_90`と`below_80`に空のリストを代入しています。
そのあと、`grades`の要素を順番に取り出して、`grade`に代入しています。
`grade`が90以上の場合は`above_90`に、80未満の場合は`below_80`に追加しています。
最後に両方のリストの値を出力しています。

````

````{exercise}
```python
text = "Python"
vowels = "aeiou"
consonants = ""
for char in text.lower():
    if char not in vowels:
        consonants += char
print(consonants)
```
````

````{dropdown} 解答例

出力：

```
pythn
```

このプログラムは、文字列の中から母音以外の文字（子音）だけを取り出して表示しています。

`text`に"Python"という文字列を代入しています。
`vowels`に"aeiou"という文字列を代入しています。
`consonants`に空の文字列を代入しています。
そのあと、`text.lower()`で小文字にした文字列から1文字ずつ取り出して、`char`に代入しています。
`char`が`vowels`に含まれていない場合は`consonants`に`char`を追加しています。
最後に`consonants`の値を出力しています。

````

````{exercise}
```python
numbers = [1, 3, 5, 7, 9]
total = 0
for i in range(len(numbers)):
    total += numbers[i] * (i + 1)
print(total)
```
````

````{dropdown} 解答例

出力：

```
95
```

このプログラムは、リストの各要素に（インデックス+1）を掛け、その合計を表示しています。

`numbers`に[1, 3, 5, 7, 9]というリストを代入しています。
`total`に0を代入しています。
そのあと、`i`に0,1,2,3,4を順番に代入しています。
`numbers[i]`に`(i + 1)`を掛けた値を`total`に足しています。
最後に`total`の値を出力しています。

````

````{exercise}
```python
numbers = [3, 7, 2, 9, 1, 5]
differences = []
for i in range(len(numbers) - 1):
    diff = numbers[i + 1] - numbers[i]
    differences.append(diff)
print(differences)
```
````

````{dropdown} 解答例

出力：

```
[4, -5, 7, -8, 4]
```

このプログラムは、リストの隣り合う要素の差を計算した新しいリストを作成して表示しています。

`numbers`に[3, 7, 2, 9, 1, 5]というリストを代入しています。
`differences`に空のリストを代入しています。
そのあと、`i`に0,1,2,3,4を順番に代入しています。
`diff`に`numbers[i + 1]`から`numbers[i]`を引いた値を代入しています。
`differences`に`diff`を追加しています。
最後に`differences`の値を出力しています。

````

````{exercise}
```python
numbers = [5, 3, 8, 1, 9, 2]
pairs = []
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == 10:
            pairs.append((numbers[i], numbers[j]))
print(pairs)
```
````

````{dropdown} 解答例

出力：

```
[(8, 2), (1, 9)]
```

このプログラムは、リストの中から2つの数の和が10になるペアを見つけて表示しています。

`numbers`に[5, 3, 8, 1, 9, 2]というリストを代入しています。
`pairs`に空のリストを代入しています。
そのあと、`i`に0,1,2,3,4,5を順番に代入しています。
各`i`に対して、`j`に`i + 1`から5までの整数を順番に代入しています。
`i`が5のときは、その後ろに要素がないため内側のループは実行されません。
`numbers[i]`と`numbers[j]`の和が10になる場合は`pairs`に`(numbers[i], numbers[j])`を追加しています。
最後に`pairs`の値を出力しています。

````
