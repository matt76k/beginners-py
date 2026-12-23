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
100の鍛
=======

表示や計算から始め、条件分岐、反復、リスト、探索、辞書へと進む100問です。
第1章で基本を学んでから取り組みましょう。途中で忘れた書き方は、第1章に戻って確認してかまいません。
各節では、前の問題で使った考え方に少しずつ処理を足していきます。
まず自分で書いて実行し、難しい場合はヒント（一部の問題のみ）、最後に解答例を確認しましょう。
1〜61問目は基礎の反復練習、62問目以降は複数の考え方を組み合わせる応用です。
応用で行き詰まったら、関連する基礎問題に戻り、小さな処理から組み立ててみましょう。

## 表示・計算・変数

まずは値を表示し、変数を使って計算しましょう。

````{exercise}
自分の名前を表示しましょう。
````

````{dropdown} 解答例

```python
print("鳳凰院 龍聖")
```
````

````{exercise}
自分の名前と星座を表示しましょう。
````

````{dropdown} 解答例

```python
print("鳳凰院 龍聖")
print("蟹座")
```
````

````{exercise}
変数 `x = 10` と `y = 20` の和を表示しましょう。
````

````{dropdown} 解答例

```python
x = 10
y = 20
print(x + y)
```
````

````{exercise}
`price`と`tax`という変数にそれぞれ値を代入し、消費税込みの価格を計算して表示しましょう。小数点以下は切り捨て、`int(値)`で整数にします。

計算式は `価格 * (1 + 税率 / 100)` です。
````

````{dropdown} 解答例

```python
price = 1200
tax = 10
print(int(price * (1 + tax / 100)))
```

````

````{exercise}
2つの変数 `a` と `b` の値を交換するプログラムを書きましょう。
例えば `a=5, b=10` なら `a=10, b=5` とします。
````

````{dropdown} 解答例

```python
a = 5
b = 10
print(f"交換前: a={a}, b={b}")
a, b = b, a
print(f"交換後: a={a}, b={b}")
```

````

## 条件によって処理を分ける

2通りの分岐から始め、分岐の数を増やし、複数の条件を組み合わせます。

````{exercise}
`score`という変数に整数値を代入し、その値が60以上なら合格、そうでない場合は不合格と表示しましょう。
````

````{dropdown} 解答例

```python
score = 60
if score >= 60:
    print("合格")
else:
    print("不合格")
```
````

````{exercise}
変数 `num = 7` が奇数か偶数かを判定して表示しましょう。
````

````{dropdown} 解答例

```python
num = 7
if num % 2 == 0:
    print("偶数")
else:
    print("奇数")
```
````

````{exercise}
`num`という変数に整数値を代入し、その数が正数、負数、ゼロのどれかを判定して表示しましょう。
````

````{dropdown} 解答例

```python
num = -5
if num > 0:
    print("正数")
elif num < 0:
    print("負数")
else:
    print("ゼロ")
```
````

````{exercise}
変数 `temperature = 25` に対して、30度以上なら「暑い」、20度以上30度未満なら「快適」、20度未満なら「寒い」と表示しましょう。
````

````{dropdown} 解答例

```python
temperature = 25
if temperature >= 30:
    print("暑い")
elif temperature >= 20:
    print("快適")
else:
    print("寒い")
```
````

````{exercise}
変数`age`に0以上の整数値を代入し、18歳未満なら「未成年」、18歳以上65歳未満なら「成人」、65歳以上なら「高齢者」と表示しましょう。
````

````{dropdown} 解答例

```python
age = 18
if age < 18:
    print("未成年")
elif age < 65:
    print("成人")
else:
    print("高齢者")
```
````

````{exercise}
`score`という変数に0から100までの整数値を代入し、不可、可、良、優、秀という評価を表示しましょう。
不可は60点未満、可は60点から69点、良は70点から79点、優は80点から89点、秀は90点から100点とします。
````

````{dropdown} 解答例

```python
score = 80
if score < 60:
    print("不可")
elif score < 70:
    print("可")
elif score < 80:
    print("良")
elif score < 90:
    print("優")
else:
    print("秀")
```

````

````{exercise}
3つの数値 `a = 5`, `b = 3`, `c = 8` の中で最大値を見つけて表示しましょう。
````

````{dropdown} 解答例

```python
a = 5
b = 3
c = 8
max_value = a
if b > max_value:
    max_value = b
if c > max_value:
    max_value = c
print(max_value)
```
````

````{exercise}
変数`num`に整数値を代入し、3の倍数ならFizz、5の倍数ならBuzz、3と5の公倍数ならFizzBuzzと表示しましょう。
どちらの倍数でもない場合は、その数を表示しましょう。
````

````{dropdown} 解答例

```python
num = 15
if num % 3 == 0 and num % 5 == 0:
    print("FizzBuzz")
elif num % 3 == 0:
    print("Fizz")
elif num % 5 == 0:
    print("Buzz")
else:
    print(num)
```

````

````{exercise}
`year`という変数に整数値を代入し、その年がうるう年かどうかを表示しましょう。
うるう年は、4で割り切れる年ですが、100で割り切れる年はうるう年ではありません。ただし、400で割り切れる年はうるう年です。
````

````{dropdown} 解答例

```python
year = 2024
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("うるう年")
else:
    print("平年")
``` 
````

## for文で繰り返す

決まった回数の繰り返しを練習します。表示から、合計・個数・積の計算へ進みましょう。
同じ形の問題では、前の解答を見ずに書けるか確かめてください。

`print(value, end="")`と書くと、表示後に改行しません。
`end`に指定した文字が改行の代わりに出力されるため、`end=" "`なら値の後に空白が入ります。
また、`total += value`は`total = total + value`、`result *= value`は`result = result * value`の省略形です。

````{exercise}
5回「Hello」と表示しましょう。
````

````{dropdown} 解答例

```python
for i in range(5):
    print("Hello")
```
````

````{exercise}
1から5までの数を表示しましょう。
````

````{dropdown} 解答例

```python
for i in range(1, 6):
    print(i)
```
````

````{exercise}
`num`という変数に0以上の整数値を代入し、その数だけ`#`を表示しましょう。
````

````{dropdown} 解答例

```python
num = 5
for i in range(num):
    print("#", end="")
```

これも同じ結果になります。
```python
num = 5
print("#" * num, end="")
```
````

````{exercise}
九九の3の段（3×1から3×9まで）を表示しましょう。

例：
```
3
6
9
...
27
```
````

````{dropdown} 解答例

```python
for i in range(1, 10):
    print(3 * i)
```

````

````{exercise}
`kuku`という変数に整数値（1から9のいずれか）を代入し、その値の段の九九表を表示しましょう。

```
3 * 1 = 3
3 * 2 = 6
3 * 3 = 9
3 * 4 = 12
3 * 5 = 15
3 * 6 = 18
3 * 7 = 21
3 * 8 = 24
3 * 9 = 27
```
````

````{dropdown} 解答例

```python
kuku = 3
for i in range(9):
    print(f"{kuku} * {i + 1} = {kuku * (i + 1)}")
```

````

````{exercise}
1から10までの数の合計を計算して表示しましょう。
````

````{dropdown} 解答例

```python
total = 0
for i in range(1, 11):
    total += i
print(total)
```
````

````{exercise}
1から20までの整数のうち、偶数のみを表示しましょう。
````

````{dropdown} 解答例

```python
for i in range(1, 21):
    if i % 2 == 0:
        print(i)
```

````

````{exercise}
1から20までの整数のうち、奇数のみを表示しましょう。
````

````{dropdown} 解答例

```python
for i in range(1, 21):
    if i % 2 != 0:
        print(i)
```

````

````{exercise}
1から20までの整数で、3の倍数のときだけその数を表示するプログラムを書きましょう。
````

````{dropdown} 解答例

```python
for i in range(1, 21):
    if i % 3 == 0:
        print(i)
```

````

````{exercise}
1から15までの数で、3の倍数でも5の倍数でもない数を表示しましょう。
````

````{dropdown} 解答例

```python
for i in range(1, 16):
    if i % 3 != 0 and i % 5 != 0:
        print(i)
```
````

````{exercise}
1から50までの数で、6または8で割り切れる数を表示しましょう。
````

````{dropdown} 解答例

```python
for i in range(1, 51):
    if i % 6 == 0 or i % 8 == 0:
        print(i)
```
````

````{exercise}
1から100までの数で、7の倍数の個数を数えて表示しましょう。
````

````{dropdown} 解答例

```python
count = 0
for i in range(1, 101):
    if i % 7 == 0:
        count += 1
print(count)
```
````

````{exercise}
`num`という変数に0以上の整数値を代入し、その値の階乗を計算して表示しましょう。
例えば5の階乗は `5 * 4 * 3 * 2 * 1 = 120` です。0の階乗は1とします。
````

````{dropdown} 解答例

```python
num = 5
factorial = 1
for i in range(1, num + 1):
    factorial *= i
print(factorial)
```

````

````{exercise}
`base = 3, exponent = 4` のとき、$3^4$ を、`**`を使わずに`for`文で計算して表示しましょう。
````

````{dropdown} 解答例

```python
base = 3
exponent = 4
result = 1
for _ in range(exponent):
    result *= base
print(result)
```

````

````{exercise}
底辺の文字数を正の整数として`base`という変数に代入し、三角形を表示しましょう。

例えば、baseが3なら以下のような三角形を表示します。

```
^
^^
^^^
```
````

````{dropdown} 解答例

```python
base = 3
for i in range(base):
    print("^" * (i + 1))
```

````

## while文で終了条件を考える

次は、条件を満たしている間、処理を繰り返します。
「何を更新すれば、いつか終了するか」を考えながら書きましょう。
`n -= 1`は`n = n - 1`、`num //= 10`は`num = num // 10`の省略形です。

````{exercise}
`while`文を使って、5から1までの整数を大きい順に表示しましょう。
最後に「スタート！」と表示してください。
````

````{dropdown} 解答例

```python
n = 5
while n > 0:
    print(n)
    n -= 1
print("スタート！")
```

`n`を1ずつ減らし、0になったら繰り返しを終了します。
`n -= 1`を忘れると条件が変わらず、繰り返しが終わりません。

````

````{exercise}
1から順に整数を足し、合計が初めて100を超えたところで止めましょう。
`while`文を使い、最後に足した整数と、その時点の合計を表示してください。
````

````{dropdown} 解答例

```python
n = 0
total = 0
while total <= 100:
    n += 1
    total += n
print(f"最後に足した整数: {n}")
print(f"合計: {total}")
```

13までの合計は91、14までの合計は105です。
「100を超えるまで」なので、合計が100以下の間は足し続けます。

````

````{exercise}
変数`num`に0以上の整数を代入し、各桁の数字の合計を`while`文で求めて表示しましょう。
例えば、`num = 123`なら、`1 + 2 + 3`の結果である6を表示します。

ヒント：`num % 10`で一の位を取り出し、`num // 10`で一の位を取り除けます。
````

````{dropdown} 解答例

```python
num = 123
total = 0
while num > 0:
    total += num % 10
    num //= 10
print(total)
```

取り出す数字は3、2、1の順です。`num`が0になったら終了します。
最初から`num`が0の場合は、繰り返さずに0を表示します。

````

## リストを読み取り、集計する

要素の取り出し方を確認してから、条件に合う要素の表示、合計、最大値・最小値、検索へ進みます。

````{exercise}
リスト `numbers = [1, 2, 3, 4, 5]` の最初の要素と最後の要素を表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [1, 2, 3, 4, 5]
print(f"最初の要素: {numbers[0]}")
print(f"最後の要素: {numbers[-1]}")
```

````

````{exercise}
リスト `numbers = [1, 2, 3, 4, 5]` の要素数を表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [1, 2, 3, 4, 5]
print(len(numbers))
```

````

````{exercise}
リスト `numbers = [1, 2, 3, 4, 5]` のすべての要素を表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [1, 2, 3, 4, 5]
for num in numbers:
    print(num)
```

````

````{exercise}
リスト `numbers = [1, 2, 3, 4, 5]` の各要素にそのインデックス番号を付けて表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [1, 2, 3, 4, 5]
for i, num in enumerate(numbers):
    print(f"インデックス{i}: {num}")
```

````

````{exercise}
リスト `numbers = [10, 25, 3, 17, 8]` の中で15より大きい要素を表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [10, 25, 3, 17, 8]
for num in numbers:
    if num > 15:
        print(num)
```
````

````{exercise}
リスト `numbers = [3, 7, 2, 9, 1]` の中で5より小さい要素の個数を数えて表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [3, 7, 2, 9, 1]
count = 0
for num in numbers:
    if num < 5:
        count += 1
print(count)
```
````

````{exercise}
リスト `numbers = [2, 4, 6, 8, 10]` のすべての要素の合計を計算して表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [2, 4, 6, 8, 10]
total = 0
for num in numbers:
    total += num
print(total)
```
````

````{exercise}
`numbers = [-2, 0, 5, -8, 10]` があります。
正の数だけを合計した値を表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [-2, 0, 5, -8, 10]
sum_positives = 0
for num in numbers:
    if num > 0:
        sum_positives += num
print(sum_positives)
```

````

````{exercise}
リスト `numbers = [12, 7, 23, 8, 15]` の平均値を計算して表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [12, 7, 23, 8, 15]
total = 0
for num in numbers:
    total += num
average = total / len(numbers)
print(average)
```
````

````{exercise}
`numbers = [5, 2, 8, 1, 9]` というリストの最大値を、ループで見つけて表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [5, 2, 8, 1, 9]
max_num = numbers[0]
for num in numbers:
    if num > max_num:
        max_num = num
print(max_num)
```

````

````{exercise}
`numbers = [5, 2, 8, 1, 9]` というリストの最小値を、ループで見つけて表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [5, 2, 8, 1, 9]
min_num = numbers[0]
for num in numbers:
    if num < min_num:
        min_num = num
print(min_num)
```

````

````{exercise}
リスト `numbers = [4, 7, 2, 9, 1]` の中で最大値と最小値の差を計算して表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [4, 7, 2, 9, 1]
max_num = numbers[0]
min_num = numbers[0]
for num in numbers:
    if num > max_num:
        max_num = num
    if num < min_num:
        min_num = num
print(max_num - min_num)
```
````

````{exercise}
`numbers = [10, 20, 30, 40, 50]` というリストがあります。
変数`target`に値を代入し、その値がこのリストに含まれているかどうかを判定し、含まれていればそのインデックスを、含まれていなければ-1を表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [10, 20, 30, 40, 50]
target = 30
result = -1
for i in range(len(numbers)):
    if numbers[i] == target:
        result = i
        break
print(result)
```

````

## リストを変更し、新しいリストを作る

元のリストを変更する操作と、新しいリストを作る操作を意識しましょう。
`value in items`は値がリストに含まれるかを、`value not in items`は含まれないかを調べます。
`items.insert(index, value)`は指定した位置の直前に値を挿入します。

````{exercise}
リスト `numbers = [3, 1, 4]` があります。
インデックス`0`の要素とインデックス`1`の要素を交換して `[1, 3, 4]` となるようにし、表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [3, 1, 4]
print(f"交換前: {numbers}")
numbers[0], numbers[1] = numbers[1], numbers[0]
print(f"交換後: {numbers}")
```

````

````{exercise}
リスト `my_list = [1, 2, 3, 4, 5]` があります。
`my_list2 = my_list`という代入をし、`my_list2`の先頭の値を`99`に変更して、`my_list`を表示してみましょう。
````

````{dropdown} 解答例

```python
my_list = [1, 2, 3, 4, 5]
my_list2 = my_list
my_list2[0] = 99
print(my_list)
```

このように、リストを別の変数に代入すると、2つの変数が同じリストを参照します。

````

````{exercise}
リスト `my_list = [1, 2, 3, 4, 5]` があります。
リストのコピーを作成し、コピーしたリストの最初の要素を`99`に変更し、
`my_list`と`copied_list`を表示してみましょう。
コピーには`copy()`メソッドを使いましょう。
````

````{dropdown} 解答例

```python
my_list = [1, 2, 3, 4, 5]
copied_list = my_list.copy()

copied_list[0] = 99

print(f"元のリスト: {my_list}")
print(f"コピーしたリスト: {copied_list}")
```

````

````{exercise}
リスト `a = [1, 2, 3]` と `b = [4, 5, 6]` を連結して、`[1, 2, 3, 4, 5, 6]` という新しいリストを作成して表示しましょう。
````

````{dropdown} 解答例

```python
a = [1, 2, 3]
b = [4, 5, 6]
combined = a + b
print(combined)
```

````

````{exercise}
`numbers = [1, 2, 3, 4, 5]` の各要素を2倍にした新しいリスト `doubled_numbers` を作成して表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [1, 2, 3, 4, 5]
doubled_numbers = []
for num in numbers:
    doubled_numbers.append(num * 2)
print(doubled_numbers)
```

````

````{exercise}
リスト `prices = [100, 250, 80, 300, 150]` があります。
すべての価格に消費税10%を加えた新しいリストを作って表示しましょう。小数点以下は`int(値)`で切り捨てます。
````

````{dropdown} 解答例

```python
prices = [100, 250, 80, 300, 150]
tax_included = []
for price in prices:
    new_price = int(price * 1.1)
    tax_included.append(new_price)
print(tax_included)
```
````

````{exercise}
リスト `numbers = [5, 12, 3, 8, 15]` があります。
このリストの中で10以上の数値だけを集めて新しいリストを作り、表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [5, 12, 3, 8, 15]
big_numbers = []
for num in numbers:
    if num >= 10:
        big_numbers.append(num)
print(big_numbers)
```
````

````{exercise}
`numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]` があります。
奇数だけを取り出した新しいリストを作成しましょう。
````

````{dropdown} 解答例

```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
odd_numbers = []
for num in numbers:
    if num % 2 != 0:
        odd_numbers.append(num)
print(odd_numbers)
```

````

````{exercise}
リスト `[8, 3, 1, 5, 6]` の各要素に、そのインデックス番号を加えた新しいリストを作成しましょう。
結果は `[8, 4, 3, 8, 10]` になります。
````

````{dropdown} 解答例

```python
original = [8, 3, 1, 5, 6]
result = []
for i, n in enumerate(original):
    result.append(n + i)
print(result)
```

````

````{exercise}
`numbers = [1, 2, 3, 4, 5]` の要素を逆順にした新しいリスト `reversed_numbers` を作成して表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [1, 2, 3, 4, 5]
reversed_numbers = []
for i in numbers:
    reversed_numbers.insert(0, i)
print(reversed_numbers)
```

````

````{exercise}
`a`というリストに[1, 2, 3, 4, 5]が入っています。
要素を1つずつ右にずらす操作を5回繰り返し、毎回リストを表示しましょう。
一番最後の値は一番最初に移動します。

例えば、以下のような結果になります。
```
[5, 1, 2, 3, 4]
[4, 5, 1, 2, 3]
[3, 4, 5, 1, 2]
[2, 3, 4, 5, 1]
[1, 2, 3, 4, 5]
```

<details>
<summary>💡 ヒント1（考え方）</summary>

右に1つずらすとは、リストの最後の要素を取り出して、それをリストの先頭に挿入することです。
これをリストの要素数だけ繰り返します。

例：`[1, 2, 3, 4, 5]`
- 1回目：5を取り出して先頭に → `[5, 1, 2, 3, 4]`
- 2回目：4を取り出して先頭に → `[4, 5, 1, 2, 3]`
- 3回目：3を取り出して先頭に → `[3, 4, 5, 1, 2]`

...
</details>

<details>
<summary>💡 ヒント2（アルゴリズム）</summary>

```
1. リストの長さ分だけループ
2. 各反復で：
   - リストの最後の要素を取り出す（pop メソッド）
   - それをリストの先頭（インデックス0）に挿入（insert メソッド）
   - リストを表示
```

Pythonのリストメソッド：
- `pop()`: 最後の要素を取り出して返す
- `insert(0, value)`: インデックス0に要素を挿入

リスト`a`に対して、これらを組み合わせて`a.insert(0, a.pop())`と書けます。
</details>

<details>
<summary>💡 ヒント3（コード構造）</summary>

```text
a = [1, 2, 3, 4, 5]
for i in range(len(a)):
    a.insert(?, a.?)  # ?を埋めてください
    print(a)
```
</details>
````

````{dropdown} 解答例

```python
a = [1, 2, 3, 4, 5]
for i in range(len(a)):
    a.insert(0, a.pop())
    print(a)
```

````

````{exercise}
リスト `numbers = [5, 3, 8, 4, 2, 7, 1, 6]` があります。
このリストから、偶数が前半、奇数が後半になるように並べ替えて表示しましょう。偶数どうし、奇数どうしは元の順序のままにします。
````

````{dropdown} 解答例

```python
numbers = [5, 3, 8, 4, 2, 7, 1, 6]
evens = []
odds = []

for num in numbers:
    if num % 2 == 0:
        evens.append(num)
    else:
        odds.append(num)

result = evens + odds
print(result)
```

````

````{exercise}
`numbers = [1, 2, 2, 3, 4, 4, 5]` というリストから重複する値を取り除いた新しいリストを作成して表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = []
for i in numbers:
    if i not in unique_numbers:
        unique_numbers.append(i)
print(unique_numbers)
```

````

````{exercise}
`a = [1, 2, 3, 4]` と `b = [3, 4, 5, 6]` という2つのリストがあります。
これらの積集合（intersection）を求めて表示しましょう。
````

````{dropdown} 解答例

```python
a = [1, 2, 3, 4]
b = [3, 4, 5, 6]
intersection = []

for i in a:
    if i in b:
        intersection.append(i)

print(intersection)
```

````

````{exercise}
1から100までの整数のうち、偶数のみを要素とするリストを作成しましょう。
リスト内包表記を使うと1行で書けます。
````

````{dropdown} 解答例

```python
even_numbers = [i for i in range(1, 101) if i % 2 == 0]
print(even_numbers)
```

````

````{exercise}
`numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]` があります。
奇数だけを取り出した新しいリストをリスト内包表記で作成しましょう。
````

````{dropdown} 解答例

```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
odd_numbers = [num for num in numbers if num % 2 != 0]
print(odd_numbers)
```

````

## 二重ループで表や図形を作る

外側のループが1回進む間に、内側のループが何をするかを考えましょう。
`print()`だけを呼び出すと改行できます。表や図形では、改行する位置も大切です。

````{exercise}
リスト `[1, 2, 3]` と `[4, 5, 6]` のすべての組み合わせの積を表示しましょう。

例：
```
1 × 4 = 4
1 × 5 = 5
1 × 6 = 6
2 × 4 = 8
...
```
````

````{dropdown} 解答例

```python
list1 = [1, 2, 3]
list2 = [4, 5, 6]
for i in list1:
    for j in list2:
        print(f"{i} × {j} = {i * j}")
```

これは**二重ループ**と呼ばれる構造です。
外側のループが1回実行されるごとに、内側のループがすべて実行されます。

````

````{exercise}
`n`という変数に正の整数値を代入し、`n`行の三角形を`*`で表示しましょう。
各行の`*`の間にはスペースを入れてください。

`n = 4` なら以下のように表示します。

```
*
* *
* * *
* * * *
```
````

````{dropdown} 解答例

```python
n = 4
for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    print()
```

````

````{exercise}
`height`という変数に正の整数値を代入し、その高さのピラミッド（二等辺三角形）を表示しましょう。

`height`が3なら以下のように表示します。

```
  *
 ***
*****
```
````

````{dropdown} 解答例

```python
height = 3
for i in range(height):
    spaces = " " * (height - i - 1)
    stars = "*" * (2 * i + 1)
    print(spaces + stars)
```

````

````{exercise}
5×5の数字の正方形を表示しましょう。各位置に行番号×列番号の値を表示してください。

```
1 2 3 4 5
2 4 6 8 10
3 6 9 12 15
4 8 12 16 20
5 10 15 20 25
```
````

````{dropdown} 解答例

```python
for i in range(1, 6):
    for j in range(1, 6):
        print(i * j, end=" ")
    print()
```
````

````{exercise}
九九の表（1の段から9の段まで）をすべて表示しましょう。
`f"{値:4}"`と書くと、値を4文字分の幅で右寄せにして表示できます。

例えば、以下のような結果になります。
```
      1   2   3   4   5   6   7   8   9
1:    1   2   3   4   5   6   7   8   9
2:    2   4   6   8  10  12  14  16  18
3:    3   6   9  12  15  18  21  24  27
4:    4   8  12  16  20  24  28  32  36
5:    5  10  15  20  25  30  35  40  45
6:    6  12  18  24  30  36  42  48  54
7:    7  14  21  28  35  42  49  56  63
8:    8  16  24  32  40  48  56  64  72
9:    9  18  27  36  45  54  63  72  81
```
````

````{dropdown} 解答例

```python
print("   ", end="")
for j in range(1, 10):
    print(f"{j:4}", end="")
print()

for i in range(1, 10):
    print(f"{i}: ", end="")
    for j in range(1, 10):
        print(f"{i * j:4}", end="")
    print()
```

````

## 数の性質をプログラムで調べる

ここまでの反復と条件分岐を使い、数の性質を調べます。
数式を一度にコードにせず、小さな値で計算手順を確かめましょう。
`a ** b`は`a`の`b`乗を表し、`items.reverse()`はリストの要素を逆順に並べ替えます。

````{exercise}
1から20までの数で、平方数（1, 4, 9, 16...）を表示しましょう。

<details>
<summary>💡 ヒント1（考え方）</summary>

平方数とは、ある整数を2乗した数です。
1×1=1, 2×2=4, 3×3=9...

各数について、それがある整数の2乗かどうかを調べます。
</details>

<details>
<summary>💡 ヒント2（アルゴリズム）</summary>

1から20までの各数iについて：
- 1からiまでの各数jについて
- もし j × j == i なら、iは平方数
</details>
````

````{dropdown} 解答例

```python
for i in range(1, 21):
    for j in range(1, i + 1):
        if j * j == i:
            print(i)
            break
```
````

````{exercise}
`num`という変数に整数値を代入し、その数が素数かどうかを判定して表示しましょう。
（素数：2以上の整数で、正の約数が1とその数自身だけであるもの）
````

````{dropdown} 解答例

```python
num = 13
is_prime = True

if num <= 1:
    is_prime = False
else:
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

if is_prime:
    print(f"{num}は素数です")
else:
    print(f"{num}は素数ではありません")
```

````

````{exercise}
1から20までの数で、完全数を見つけて表示しましょう。
完全数とは、自分自身を除く正の約数の和が自分自身と等しい正の整数です。

例：6は完全数です。6自身を除く正の約数は1, 2, 3で、1+2+3=6となります。

<details>
<summary>💡 ヒント1（考え方）</summary>

各数について：
1. 自分自身を除く約数をすべて見つける
2. 約数の合計を計算する
3. 合計が元の数と等しいか確認する
</details>

<details>
<summary>💡 ヒント2（約数の見つけ方）</summary>

ある正の整数`num`について、その数自身を除く約数を見つけるには：
```text
for i in range(1, num):  # 1からnum-1まで
    if num % i == 0:     # 割り切れたら約数
        # iは約数
```
</details>

<details>
<summary>💡 ヒント3（構造）</summary>

```text
for num in range(1, 21):
    divisor_sum = 0
    # ここで約数を見つけて合計する
    for i in range(1, num):
        # 約数かどうか判定して加算
    # 合計が元の数と等しいか確認
```
</details>
````

````{dropdown} 解答例

```python
for num in range(1, 21):
    divisor_sum = 0
    for i in range(1, num):
        if num % i == 0:
            divisor_sum += i
    if divisor_sum == num:
        print(num)
```
````

````{exercise}
フィボナッチ数列の最初の10項を表示するプログラムを作成しましょう。
フィボナッチ数列は、`F(0)=0`, `F(1)=1`, `F(n)=F(n-1)+F(n-2)`（`n >= 2`）で定義されます。
````

````{dropdown} 解答例

```python
a, b = 0, 1
for _ in range(10):
    print(a)
    a, b = b, a + b
```

````

````{exercise}
`base2`というリストに0か1の値が入っています。
これを2進数と考え、その値を10進数に変換して表示しましょう。

例えば、`base2 = [1, 0, 1, 1]`なら、10進数の11を表示します。

計算式は、以下のとおりです。

$
1011_2 = 1 \times 2^3 + 0 \times 2^2 + 1 \times 2^1 + 1 \times 2^0 = 11_{10}
$
````

````{dropdown} 解答例

```python
base2 = [1, 0, 1, 1]
base10 = 0
for i in range(len(base2)):
    power = len(base2) - i - 1
    base10 += base2[i] * (2 ** power)
print(base10)
```

````

````{exercise}
`base10`という変数に0以上の整数値を代入し、それを2進数を表すリストに変換して表示しましょう。

例えば、`base10 = 11`なら、`[1, 0, 1, 1]`を表示します。
````

````{dropdown} 解答例

```python
base10 = 11
base2 = []
if base10 == 0:
    base2.append(0)
while base10 > 0:
    base2.append(base10 % 2)
    base10 //= 2
base2.reverse()
print(base2)
```

````

## 乱数で試行を繰り返す

乱数を作り、結果を判定し、その試行を繰り返すプログラムへ発展させます。
乱数を使うため、実行するたびに結果が変わることがあります。
`import random`は、乱数を扱う機能を使えるようにする記述です。

````{exercise}
1から6までの整数値をランダムに生成し、その値を表示するには以下のプログラムを実行します。

```python
import random
print(random.randint(1, 6))
```

1から6までの整数値をランダムに10回生成し、その平均値を表示しましょう。
````

````{dropdown} 解答例

```python
import random
total = 0
for i in range(10):
    total += random.randint(1, 6)
print(total / 10)
```

````

````{exercise}
1から10までの整数値を3つランダムに生成し、その値を表示しましょう。

例えば、以下のような結果になります。
```
[4, 5, 1]
```
````

````{dropdown} 解答例

```python
import random
slots = []
for _ in range(3):
    slots.append(random.randint(1, 10))
print(slots)
```
````

````{exercise}
1から10までの整数値を3つランダムに生成し、すべての値が同じなら「当たり」と表示しましょう。
````

````{dropdown} 解答例

```python
import random
slots = []
for _ in range(3):
    slots.append(random.randint(1, 10))
if slots[0] == slots[1] and slots[1] == slots[2]:
    print("当たり")
```
````

````{exercise}
1から10までの整数値を3つランダムに生成し、
すべての値が同じになるまで繰り返し、同じになったら繰り返した回数とその値を表示しましょう。
ただし、繰り返す回数は最大10000回とします。揃わなければ何も表示せずに終了します。
````

````{dropdown} 解答例

```python
import random
for i in range(10000):
    slots = []
    for _ in range(3):
        slots.append(random.randint(1, 10))
    if slots[0] == slots[1] and slots[1] == slots[2]:
        print(f"{i + 1} {slots}")
        break
```

````

````{exercise}
0から9までの数字がランダムな順序で入ったリストを作成して表示しましょう。
`list(range(10))`で`[0, 1, ..., 9]`のリストを作れます。`random.shuffle(リスト)`は、リストの要素をランダムな順序に並べ替えます。
````

````{dropdown} 解答例

```python
import random
numbers = list(range(10))
random.shuffle(numbers)
print(numbers)
```

````

## 比較・探索・並べ替えを組み合わせる

隣り合う要素の比較から、位置の交換、組み合わせの探索へ進みます。
`abs(a - b)`は差の絶対値を求めます。
ペアをまとめる`(a, b)`は**タプル**という型で、ここでは2つの値の組として使います。

````{exercise}
リスト `numbers = [10, 5, 8, 3, 7]` の中で、隣接する要素の差の絶対値が2以下のペアを見つけて表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [10, 5, 8, 3, 7]
for i in range(len(numbers) - 1):
    diff = abs(numbers[i] - numbers[i + 1])
    if diff <= 2:
        print(f"{numbers[i]} と {numbers[i + 1]}")
```
````

````{exercise}
リスト `numbers = [1, 4, 2, 8, 5, 7]` があります。
隣接する要素の差の絶対値が最小となるペアを見つけて表示しましょう。
同じ最小差のペアが複数ある場合は、先に見つかったペアを表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [1, 4, 2, 8, 5, 7]
min_diff = abs(numbers[1] - numbers[0])
best_pair = (numbers[0], numbers[1])

for i in range(len(numbers) - 1):
    diff = abs(numbers[i] - numbers[i + 1])
    if diff < min_diff:
        min_diff = diff
        best_pair = (numbers[i], numbers[i + 1])

print(f"最小差のペア: {best_pair[0]}と{best_pair[1]}, 差: {min_diff}")
```
````

````{exercise}
`numbers`という変数にリストを代入し、このリストが昇順（小さい順）にソートされているかどうかを判定し、結果を真偽値で表示しましょう。
例えば、`[1, 10, 5, 8, 2, 9]` を代入した場合、`False`が表示されます。
````

````{dropdown} 解答例

```python
numbers = [1, 10, 5, 8, 2, 9]
is_sorted = True
for i in range(len(numbers) - 1):
    if numbers[i] > numbers[i+1]:
        is_sorted = False
        break
print(is_sorted)
```

````

````{exercise}
リスト `numbers = [5, 2, 8, 1, 9]` があります。
このリストから**最小値を見つけ**、その値と**リストの最初の要素を交換**するプログラムを書きましょう。

<details>
<summary>💡 ヒント1（考え方）</summary>

この問題は2つのステップに分けて考えます：
1. リストの中から最小値を見つける（値とそのインデックスの両方が必要）
2. 最小値とリストの最初の要素を交換する

最小値を見つけるには、リストの最初の要素を「現在の最小値」として保存し、
残りの要素と比較していきます。
</details>

<details>
<summary>💡 ヒント2（アルゴリズム）</summary>

```
1. 最小値として、最初の要素 numbers[0] を保存
2. 最小値のインデックスとして 0 を保存
3. リストを2番目（インデックス1）から最後までループ：
   - もし現在の要素が最小値より小さければ：
     - 最小値を更新
     - 最小値のインデックスを更新
4. numbers[0]とnumbers[最小値のインデックス]を交換
```

Pythonでは、`a, b = b, a` という構文で簡単に2つの値を交換できます。
</details>

<details>
<summary>💡 ヒント3（コード構造）</summary>

```text
numbers = [5, 2, 8, 1, 9]

# ステップ1: 最小値とそのインデックスを見つける
min_val = numbers[0]
min_idx = 0

for i in range(1, len(numbers)):
    if numbers[i] < ?:  # ?を埋めてください
        min_val = ?
        min_idx = ?

# ステップ2: 交換
numbers[0], numbers[?] = numbers[?], numbers[0]

print(numbers)
```
</details>
````

````{dropdown} 解答例

```python
numbers = [5, 2, 8, 1, 9]
min_val = numbers[0]
min_idx = 0

for i in range(1, len(numbers)):
    if numbers[i] < min_val:
        min_val = numbers[i]
        min_idx = i

numbers[0], numbers[min_idx] = numbers[min_idx], numbers[0]

print(numbers)
```

````

````{exercise}
リスト `numbers = [3, 5, 1, 2, 4]` があります。
隣り合う要素を比較し、もし左が右より大きければ交換するという処理を、リストの先頭から末尾まで一度だけ行い、その結果を表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [3, 5, 1, 2, 4]
for i in range(len(numbers) - 1):
    if numbers[i] > numbers[i+1]:
        numbers[i], numbers[i+1] = numbers[i+1], numbers[i]
print(numbers)
```

````

````{exercise}
`sorted_list = [1, 3, 5, 7]` と `new_value = 4` があります。
`sorted_list` のソートされた順序を保ったまま `new_value` を挿入し、結果を表示しましょう。

<details>
<summary>💡 ヒント1（考え方）</summary>

ソート済みリストに値を挿入するには、新しい値を入れるべき「正しい位置」を見つける必要があります。
正しい位置とは、挿入後もリストが昇順のままになる位置です。

例：`[1, 3, 5, 7]` に `4` を挿入する場合、
`4` は `3` より大きく `5` より小さいので、インデックス2の位置に挿入します。
結果：`[1, 3, 4, 5, 7]`
</details>

<details>
<summary>💡 ヒント2（アルゴリズム）</summary>

```
1. リストの先頭から順番に要素を見ていく
2. もし new_value が現在の要素より小さければ：
   - その位置に new_value を挿入（insert メソッドを使用）
   - 処理を終了
3. リストの最後まで見ても挿入されなければ：
   - リストの最後に new_value を追加（append メソッドを使用）
```

フラグ変数を使って、挿入が完了したかどうかを追跡すると便利です。
</details>

<details>
<summary>💡 ヒント3（コード構造）</summary>

```text
sorted_list = [1, 3, 5, 7]
new_value = 4

inserted = False
for i in range(len(sorted_list)):
    if new_value < sorted_list[i]:
        sorted_list.insert(?, new_value)  # ?を埋めてください
        inserted = True
        break

if not inserted:
    sorted_list.?  # 最後に追加

print(sorted_list)
```
</details>
````

````{dropdown} 解答例

```python
sorted_list = [1, 3, 5, 7]
new_value = 4

inserted = False
for i in range(len(sorted_list)):
    if new_value < sorted_list[i]:
        sorted_list.insert(i, new_value)
        inserted = True
        break
if not inserted:
    sorted_list.append(new_value)

print(sorted_list)
```

````

````{exercise}
リスト `numbers = [5, 2, 8, 1, 9]` があります。
リストを2つに分割して、各部分で最小値を見つけ、それらを表示しましょう。
分割位置は中央（`len(numbers) // 2`）とします。
````

````{dropdown} 解答例

```python
numbers = [5, 2, 8, 1, 9]
mid = len(numbers) // 2
left_half = numbers[:mid]
right_half = numbers[mid:]

left_min = left_half[0]
for num in left_half:
    if num < left_min:
        left_min = num

right_min = right_half[0]
for num in right_half:
    if num < right_min:
        right_min = num

print(f"左半分の最小値: {left_min}")
print(f"右半分の最小値: {right_min}")
```

````

````{exercise}
リスト `numbers = [3, 8, 1, 6, 2]` があります。
このリストの中で2番目に大きい値を見つけて表示しましょう。
同じ値は1種類として数えます。リストには異なる値が2種類以上あるものとします。

<details>
<summary>💡 ヒント1（考え方）</summary>

2番目に大きい値を見つけるには、最大値と2番目の最大値の両方を追跡する必要があります。

リストの要素を1つずつ見ていき：
1. 現在の要素が最大値より大きい場合：
   - 今までの最大値を2番目に降格させる
   - 現在の要素を新しい最大値にする
2. 現在の要素が最大値より小さく、かつ「2番目の値が未設定」または「現在の要素が2番目の値より大きい」のどちらかを満たす場合：
   - 現在の要素を新しい2番目の最大値にする
</details>

<details>
<summary>💡 ヒント2（アルゴリズム）</summary>

```
1. max_val を最初の要素で、second_max を None（未設定）で初期化
2. リストの各要素について：
   もし 要素 > max_val なら：
     second_max = max_val
     max_val = 要素
   そうでなくて、もし 要素 < max_val かつ（second_max が未設定 または 要素 > second_max）なら：
     second_max = 要素
3. second_max を表示
```

`要素 < max_val`という条件で、最大値と同じ値を除きます。
`None`は「まだ値がない」ことを表す特別な値で、`x is None`で`x`が`None`かどうかを調べられます。
`second_max`を`None`で初期化することで、先頭の要素が最大値の場合にも対応できます。
</details>

<details>
<summary>💡 ヒント3（コード構造）</summary>

```text
numbers = [3, 8, 1, 6, 2]
max_val = numbers[0]
second_max = None

for num in numbers:
    if num > max_val:
        second_max = ?  # ?を埋めてください
        max_val = ?
    elif num < max_val and (second_max is None or num > second_max):
        second_max = ?

print(second_max)
```
</details>
````

````{dropdown} 解答例

```python
numbers = [3, 8, 1, 6, 2]
max_val = numbers[0]
second_max = None

for num in numbers:
    if num > max_val:
        second_max = max_val
        max_val = num
    elif num < max_val and (second_max is None or num > second_max):
        second_max = num

print(second_max)
```
````

````{exercise}
リスト `numbers = [1, 2, 3, 2, 4, 3, 5]` があります。
重複する要素のペアを見つけて、その値とインデックスを表示しましょう。
ペアは前のインデックスが小さい順に調べ、同じ場合は後ろのインデックスが小さい順に調べます。最初に見つかったペアだけを表示してください。

以下のような結果になるでしょう。
```
重複: 値2, インデックス1と3
```
````

````{dropdown} 解答例

```python
numbers = [1, 2, 3, 2, 4, 3, 5]
found = False

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] == numbers[j]:
            print(f"重複: 値{numbers[i]}, インデックス{i}と{j}")
            found = True
            break
    if found:
        break
```

````

````{exercise}
リスト `numbers = [1, 2, 3, 4, 5]` があります。
異なる位置にある2つの要素を選び、各ペアの積と、それらの合計を表示しましょう。
同じ要素を2回選ばず、順序を入れ替えただけのペアは重複して数えません。

計算は、以下のようになり、
```
1 * 2 = 2
1 * 3 = 3
1 * 4 = 4
1 * 5 = 5
2 * 3 = 6
2 * 4 = 8
2 * 5 = 10
3 * 4 = 12
3 * 5 = 15
4 * 5 = 20
```
合計は、$2 + 3 + 4 + 5 + 6 + 8 + 10 + 12 + 15 + 20 = 85$ になります。
````

````{dropdown} 解答例

```python
numbers = [1, 2, 3, 4, 5]
total = 0

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        product = numbers[i] * numbers[j]
        total += product
        print(f"{numbers[i]} * {numbers[j]} = {product}")

print(f"合計: {total}")
```

````

````{exercise}
リスト `numbers = [2, 7, 11, 15]` と `target = 9` があります。
2つの数の和が`target`になる組み合わせのインデックスを見つけて表示しましょう。
````

````{dropdown} 解答例

```python
numbers = [2, 7, 11, 15]
target = 9
found = False

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            print(f"インデックス {i} と {j}: {numbers[i]} + {numbers[j]} = {target}")
            found = True
            break
    if found:
        break

if not found:
    print("組み合わせが見つかりませんでした")
```

````

````{exercise}
リスト `numbers = [1, 2, 3, 4]` があります。
このリストから3つの要素を選ぶすべての組み合わせを生成しましょう。

<details>
<summary>💡 ヒント1（考え方）</summary>

ここでは、三重ループを使って3つの要素の組み合わせを生成します。
[1, 2, 3, 4] から3つ選ぶ組み合わせは：
```
[1, 2, 3]
[1, 2, 4]
[1, 3, 4]
[2, 3, 4]
```

重要：組み合わせなので、[1, 2, 3]と[2, 1, 3]は同じとみなします。
そのため、選ぶ要素のインデックスは常に増加する順序にします。
</details>

<details>
<summary>💡 ヒント2（アルゴリズム）</summary>

```
1. 最初のループ（i）：0 から len(numbers) - 3 まで
   - 1つ目の要素を選ぶ
2. 2番目のループ（j）：i + 1 から len(numbers) - 2 まで
   - 2つ目の要素を選ぶ（1つ目より後ろから）
3. 3番目のループ（k）：j + 1 から len(numbers) - 1 まで
   - 3つ目の要素を選ぶ（2つ目より後ろから）
```

各ループの範囲が重要です。後のループは常に前のループより大きいインデックスから始まります。
</details>

<details>
<summary>💡 ヒント3（コード構造）</summary>

```text
numbers = [1, 2, 3, 4]
combinations = []

for i in range(len(numbers) - 2):
    for j in range(?, len(numbers) - 1):  # ?を埋めてください
        for k in range(?, len(numbers)):  # ?を埋めてください
            combinations.append([numbers[i], numbers[j], numbers[k]])

for combo in combinations:
    print(combo)
```
</details>
````

````{dropdown} 解答例

```python
numbers = [1, 2, 3, 4]
combinations = []

for i in range(len(numbers) - 2):
    for j in range(i + 1, len(numbers) - 1):
        for k in range(j + 1, len(numbers)):
            combinations.append([numbers[i], numbers[j], numbers[k]])

for combo in combinations:
    print(combo)
```

````

````{exercise}
リスト `numbers = [12, 7, 23, 8, 15, 9]` があります。
各要素がこのリストの中で何番目に大きいかを表示しましょう。

以下のような結果になるでしょう。
```
12は3番目に大きい
7は6番目に大きい
23は1番目に大きい
8は5番目に大きい
15は2番目に大きい
9は4番目に大きい
```

<details>
<summary>💡 ヒント1（考え方）</summary>

各数値の順位は、その数値より大きい数値が何個あるかを数えることで求められます。

例：数値12の順位を求める場合、
- 12より大きい数値は23と15の2個
- よって12は3番目に大きい（2 + 1 = 3）

各要素について、リスト全体を走査して「自分より大きい数値」を数えます。
</details>

<details>
<summary>💡 ヒント2（アルゴリズム）</summary>

```
1. リストの各要素について（外側のループ）：
   a. その要素の順位を1で初期化
   b. リストのすべての要素について（内側のループ）：
      - もし比較対象の要素が現在の要素より大きければ：
        - 順位を +1
   c. 「要素は順位番目に大きい」と表示
```

ネストしたループを使用します：
- 外側：順位を求めたい要素
- 内側：その要素と比較するすべての要素
</details>

<details>
<summary>💡 ヒント3（コード構造）</summary>

```text
numbers = [12, 7, 23, 8, 15, 9]
for num in numbers:
    rank = 1
    for other_num in numbers:
        if other_num > ?:  # ?を埋めてください
            rank += ?
    print(f"{num}は{rank}番目に大きい")
```
</details>
````

````{dropdown} 解答例

```python
numbers = [12, 7, 23, 8, 15, 9]
for num in numbers:
    rank = 1
    for other_num in numbers:
        if other_num > num:
            rank += 1
    print(f"{num}は{rank}番目に大きい")
```
````

## 2次元リストで行と列を扱う

リストの中にリストを入れると、表のようなデータを表現できます。
`matrix[i][j]`では、まずインデックス`i`の行を取り出し、その行のインデックス`j`の要素を取り出します。
読み取りから、作成・集計・転置へ進みましょう。

````{exercise}
`matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]` という2次元リスト（行列）があります。
この行列のすべての要素を表示しましょう。
````

````{dropdown} 解答例

```python
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for row in matrix:
    for element in row:
        print(element, end=" ")
    print()
```

````

````{exercise}
`matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]` という2次元リスト（行列）があります。
この行列の対角成分（左上から右下への要素）を表示しましょう。
````

````{dropdown} 解答例

```python
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for i in range(len(matrix)):
    print(matrix[i][i])
```

````

````{exercise}
`n`という変数に正の整数値を代入し、`n × n` の単位行列（対角成分が1で、他は0）を2次元リストで作成しましょう。

<details>
<summary>💡 ヒント1（単位行列とは）</summary>

単位行列は、左上から右下への対角線上の要素がすべて1で、それ以外がすべて0の正方行列です。
例えば、3×3の単位行列は以下のようになります：
```
[[1, 0, 0],
 [0, 1, 0],
 [0, 0, 1]]
```
</details>

<details>
<summary>💡 ヒント2（アルゴリズム）</summary>

1. まず、すべての要素が0の n×n の2次元リストを作成します
2. 次に、対角成分（`matrix[i][i]`）だけを1に変更します
   - 対角成分とは、行番号と列番号が同じ要素のことです

例：3×3の場合、`matrix[0][0]`, `matrix[1][1]`, `matrix[2][2]`を1にします
</details>

<details>
<summary>💡 ヒント3（コード構造）</summary>

```text
n = 5
# ステップ1: すべて0の2次元リストを作成
matrix = [[0 for _ in range(n)] for _ in range(n)]

# ステップ2: 対角成分を1に変更
for i in range(n):
    matrix[?][?] = 1  # ?を埋めてください

# 表示
for row in matrix:
    print(row)
```
</details>
````

````{dropdown} 解答例

```python
n = 5
identity_matrix = [[0 for _ in range(n)] for _ in range(n)]
for i in range(n):
    identity_matrix[i][i] = 1

for row in identity_matrix:
    print(row)
```

````

````{exercise}
リスト `matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]` があります。
この行列の各行の合計と各列の合計を表示しましょう。
````

````{dropdown} 解答例

```python
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# 各行の合計
print("各行の合計:")
for i, row in enumerate(matrix):
    row_sum = 0
    for element in row:
        row_sum += element
    print(f"行{i + 1}: {row_sum}")

# 各列の合計
print("各列の合計:")
for j in range(len(matrix[0])):
    col_sum = 0
    for i in range(len(matrix)):
        col_sum += matrix[i][j]
    print(f"列{j + 1}: {col_sum}")
```
````

````{exercise}
リスト `matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]` があります。
この行列を転置（行と列の入れ替え）して表示しましょう。

<details>
<summary>💡 ヒント1（転置とは）</summary>

行列の転置とは、行と列を入れ替える操作です。
元の行列の i行j列の要素が、転置後は j行i列になります。

例：
```
元の行列:        転置後:
[[1, 2, 3],     [[1, 4, 7],
 [4, 5, 6],  →   [2, 5, 8],
 [7, 8, 9]]      [3, 6, 9]]
```

元の行列が3行×3列なら、転置後も3行×3列になります。
</details>

<details>
<summary>💡 ヒント2（アルゴリズム）</summary>

```
1. 転置後の行列を格納する新しい2次元リストを作成
   - 元が rows行×cols列なら、転置後は cols行×rows列
2. 元の行列の全要素をループで走査：
   - 元の i行j列の要素を、転置後の j行i列にコピー
```

ネストしたループを使います：
- 外側のループで行（i）を走査
- 内側のループで列（j）を走査
- `transposed[j][i] = matrix[i][j]` で転置
</details>

<details>
<summary>💡 ヒント3（コード構造）</summary>

```text
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
rows = len(matrix)      # 行数
cols = len(matrix[0])   # 列数

# ステップ1: 転置後の行列を作成（すべて0で初期化）
transposed = [[0 for _ in range(rows)] for _ in range(cols)]

# ステップ2: 要素をコピー
for i in range(rows):
    for j in range(cols):
        transposed[?][?] = matrix[?][?]  # ?を埋めてください

# 表示
for row in transposed:
    print(row)
```
</details>
````

````{dropdown} 解答例

```python
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
rows = len(matrix)
cols = len(matrix[0])

transposed = [[0 for _ in range(rows)] for _ in range(cols)]

for i in range(rows):
    for j in range(cols):
        transposed[j][i] = matrix[i][j]

for row in transposed:
    print(row)
```

````

## 辞書で名前と値を対応させる

**辞書**は、キーと値を対応させて保存する型です。
`{"田中": 85}`のように`{キー: 値}`で書き、空の辞書は`{}`で作ります。
`キー in 辞書`で、そのキーが辞書にあるかを調べられます。
`for キー, 値 in 辞書.items():`と書くと、キーと値を組にして順番に取り出せます。
値の読み書きから始め、出現回数の集計へ進みましょう。

````{exercise}
辞書`scores = {"田中": 85, "佐藤": 92}`があります。
田中さんの点数を表示した後、田中さんの点数を90に変更し、辞書全体を表示しましょう。
````

````{dropdown} 解答例

```python
scores = {"田中": 85, "佐藤": 92}
print(scores["田中"])
scores["田中"] = 90
print(scores)
```

辞書では、リストのインデックスの代わりにキーを指定して値を読み書きします。
ここでは名前がキー、点数が値です。

````

````{exercise}
辞書`scores = {"田中": 90, "佐藤": 92}`に、鈴木さんの点数78を追加しましょう。
続いて、変数`name`に名前を代入し、辞書にその名前があれば点数を、なければ「登録されていません」と表示してください。
最後に、すべての名前と点数を1人ずつ表示しましょう。
`name`を「鈴木」と「高橋」に変えて、それぞれ確かめてください。
````

````{dropdown} 解答例

```python
scores = {"田中": 90, "佐藤": 92}
scores["鈴木"] = 78

name = "鈴木"
if name in scores:
    print(scores[name])
else:
    print("登録されていません")

for student_name, score in scores.items():
    print(f"{student_name}: {score}点")
```

`name in scores`は、その名前が辞書のキーに含まれるかを調べます。
`scores.items()`を使うと、キーと値を組にして順番に取り出せます。

````

````{exercise}
リスト `numbers = [4, 2, 2, 8, 3, 3, 1]` があります。
各数値が何回現れるかをカウントして表示しましょう。

以下のような結果になるでしょう。
```
4: 1回
2: 2回
8: 1回
3: 2回
1: 1回
```

<details>
<summary>💡 ヒント1（考え方）</summary>

出現回数をカウントするには、辞書（dictionary）を使うのが効率的です。
辞書のキーに数値を、値にその出現回数を格納します。

例：`{4: 1, 2: 2, 8: 1, 3: 2, 1: 1}`

リストの要素を1つずつ見ていき、辞書にその数値があれば回数を+1、
なければ新しくキーを追加して回数を1にします。
</details>

<details>
<summary>💡 ヒント2（アルゴリズム）</summary>

```
1. 空の辞書 counts を作成
2. リストの各要素について：
   もし その数値が辞書にすでに存在するなら：
     counts[数値] を +1
   そうでなければ：
     counts[数値] = 1
3. 辞書の各キーと値のペアについて：
   「数値: 回数回」と表示
```

辞書に要素が存在するかは `if num in counts:` で確認できます。
辞書を走査するには `for num, count in counts.items():` を使います。
</details>

<details>
<summary>💡 ヒント3（コード構造）</summary>

```text
numbers = [4, 2, 2, 8, 3, 3, 1]
counts = {}

for num in numbers:
    if num in counts:
        counts[num] = counts[num] + ?  # ?を埋めてください
    else:
        counts[num] = ?

for num, count in counts.items():
    print(f"{num}: {count}回")
```
</details>
````

````{dropdown} 解答例

```python
numbers = [4, 2, 2, 8, 3, 3, 1]
counts = {}

for num in numbers:
    if num in counts:
        counts[num] += 1
    else:
        counts[num] = 1

for num, count in counts.items():
    print(f"{num}: {count}回")
```

````

````{exercise}
リスト `numbers = [5, 3, 8, 3, 1, 8, 5]` があります。
最も頻繁に出現する数値とその出現回数を表示しましょう。
同じ出現回数の値が複数ある場合は、元のリストで最初に現れる値を表示しましょう。

<details>
<summary>💡 ヒント1（考え方）</summary>

この問題は2つのステップに分けられます：
1. 各数値の出現回数を辞書でカウント（前の問題と同じ）
2. 辞書の中から最大の出現回数を持つ数値を見つける

例：`[5, 3, 8, 3, 1, 8, 5]` の場合、
カウント結果は `{5: 2, 3: 2, 8: 2, 1: 1}` となり、
最大出現回数は2回です（複数ある場合は最初に見つかったものを表示）。
</details>

<details>
<summary>💡 ヒント2（アルゴリズム）</summary>

```
1. 空の辞書 counts を作成
2. リストの各要素について出現回数をカウント
3. 最大出現回数と最頻出の数値を追跡する変数を用意：
   - max_count = 0
   - most_frequent = None
4. 辞書の各キーと値について：
   もし count > max_count なら：
     max_count = count
     most_frequent = num
5. 結果を表示
```
</details>

<details>
<summary>💡 ヒント3（コード構造）</summary>

```text
numbers = [5, 3, 8, 3, 1, 8, 5]
counts = {}

# ステップ1: 出現回数をカウント
for num in numbers:
    if num in counts:
        counts[num] += 1
    else:
        counts[num] = 1

# ステップ2: 最大を見つける
max_count = 0
most_frequent = None
for num, count in counts.items():
    if count > ?:  # ?を埋めてください
        max_count = ?
        most_frequent = ?

print(f"最頻出の数値: {most_frequent}, 出現回数: {max_count}")
```
</details>
````

````{dropdown} 解答例

```python
numbers = [5, 3, 8, 3, 1, 8, 5]
counts = {}

for num in numbers:
    if num in counts:
        counts[num] += 1
    else:
        counts[num] = 1

max_count = 0
most_frequent = None
for num, count in counts.items():
    if count > max_count:
        max_count = count
        most_frequent = num

print(f"最頻出の数値: {most_frequent}, 出現回数: {max_count}")
```
````

## 総合演習：点数管理

最後に、表示・条件分岐・反復・集計を組み合わせます。
まずは3つの処理を別々に書き、動作を確かめてから1つのプログラムにまとめましょう。

````{exercise}
クラスの点数管理をしましょう。
学生のリスト `students = [["田中", 85], ["佐藤", 92], ["鈴木", 78]]` があります。
以下を実装してください。

1. 全学生の点数を表示
2. 80点以上の学生の名前を表示
3. 全体の平均点を計算して表示
````

````{dropdown} 解答例

```python
students = [["田中", 85], ["佐藤", 92], ["鈴木", 78]]

# 1. 全学生の点数を表示
print("=== 全学生の点数 ===")
for student in students:
    name = student[0]
    score = student[1]
    print(f"{name}: {score}点")

# 2. 80点以上の学生の名前を表示
print("\n=== 80点以上の学生 ===")  # \nは改行を表す
for student in students:
    name = student[0]
    score = student[1]
    if score >= 80:
        print(name)

# 3. 全体の平均点を計算
print("\n=== 平均点 ===")
total = 0
count = 0
for student in students:
    total += student[1]
    count += 1
average = total / count
print(f"平均点: {average:.1f}点")  # :.1fは小数第1位まで表示する指定
```

````
