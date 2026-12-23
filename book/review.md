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
numbering: false
---
総復習
======

本書で学んだ内容を、8つのテーマに分けて1枚ずつのシートにまとめました。
各シートの後に、確認問題が3問ずつあります。まず解答を見ずに解いてみましょう。
シートの文字が小さいときは、画像を拡大して読んでください。Web版では、画像をクリックすると原寸で開きます。
難しいと感じたら、シートの上に書いてある章に戻って確認しましょう。

## Pythonの基礎

::::{div}
:class: review-sheet

[![Pythonの基礎のまとめシート。データには型がある。/の結果はfloat、//は商、%は余り。=は代入。str()、int()で型を変換する。値の埋め込みにはf文字列。エラーは最後の行から読む。](review/basics.png)](review/basics.png)
::::

### 書いて確かめよう

````{exercise}
何が表示される？

```python
x = 17
print(x // 5, x % 5)
```
````

````{dropdown} 解答

```text
3 2
```

17÷5は、商が3、余りが2です。

````

````{exercise}
どんなエラーになる？

```python
print("合計は" + 100)
```
````

````{dropdown} 解答

`TypeError`。文字列と整数は`+`でつなげません。`str(100)`にするか、f文字列を使います。

````

````{exercise}
`price = 1200`、`tax = 10`のとき、税込価格を整数で表示しよう。
````

````{dropdown} 解答例

```python
price = 1200
tax = 10
print(int(price * (1 + tax / 100)))
```

出力：

```text
1320
```

````

## リスト

::::{div}
:class: review-sheet

[![リストのまとめシート。インデックスは0から始まる。a\[-1\]は最後の要素。スライスはendを含まない。追加はappend、削除はpop。b = aではコピーされない。文字列は一部を書き換えられない。](review/lists.png)](review/lists.png)
::::

### 書いて確かめよう

````{exercise}
何が表示される？

```python
x = [1, 2, 3]
y = x
y.append(4)
print(len(x))
```
````

````{dropdown} 解答

```text
4
```

`x`と`y`は同じリストを指しています。

````

````{exercise}
何が表示される？

```python
data = [1, 2, 3, 4, 5]
print(data[1:4])
```
````

````{dropdown} 解答

```text
[2, 3, 4]
```

インデックス1から、4の直前までです。

````

````{exercise}
`[5, 12, 3, 8, 15]`から10以上の数だけを集めたリストを作ろう。
````

````{dropdown} 解答例

```python
numbers = [5, 12, 3, 8, 15]
big = [n for n in numbers if n >= 10]
print(big)
```

出力：

```text
[12, 15]
```

````

## 条件分岐

::::{div}
:class: review-sheet

[![条件分岐のまとめシート。if、elif、elseで分ける。行末に:、処理はインデント。条件は上から順に調べる。等しいかは==。andは両方、orは少なくとも一方。偶数はn % 2 == 0。](review/branch.png)](review/branch.png)
::::

### 書いて確かめよう

````{exercise}
何が表示される？

```python
n = 42
if n % 2 == 0:
    print("偶数")
elif n == 42:
    print("究極の答え")
```
````

````{dropdown} 解答

```text
偶数
```

最初の条件が`True`なので、`elif`は調べません。

````

````{exercise}
何が表示される？

```python
x = 8
print(x > 10 or x < 5)
```
````

````{dropdown} 解答

```text
False
```

どちらの条件も`False`です。

````

````{exercise}
`year = 2024`がうるう年かどうかを表示しよう。
````

````{dropdown} 解答例

```python
year = 2024
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("うるう年")
else:
    print("平年")
```

出力：

```text
うるう年
```

````

## 反復（ループ）

::::{div}
:class: review-sheet

[![反復（ループ）のまとめシート。range(n)は0からn - 1まで。番号も欲しいときはenumerate。whileは値の更新を忘れない。breakは終了、continueは次へ。二重ループは変数名を変える。ループ変数は後にも残る。](review/loop.png)](review/loop.png)
::::

### 書いて確かめよう

````{exercise}
何が表示される？

```python
x = 0
for i in range(5):
    if i == 2:
        continue
    x += i
print(x)
```
````

````{dropdown} 解答

```text
8
```

2だけを飛ばすので、0 + 1 + 3 + 4です。

````

````{exercise}
何が表示される？

```python
total = 0
i = 1
while i <= 4:
    total += i
    i += 2
print(total)
```
````

````{dropdown} 解答

```text
4
```

`i`は1、3と進み、5で終了します。

````

````{exercise}
1から順に足し、合計が初めて100を超えたときの、最後に足した数と合計を表示しよう。
````

````{dropdown} 解答例

```python
n = 0
total = 0
while total <= 100:
    n += 1
    total += n
print(n, total)
```

出力：

```text
14 105
```

````

## 定番の書き方

::::{div}
:class: review-sheet

[![定番の書き方のまとめシート。合計は0、積は1から始める。最大値は先頭の要素から始める。集めるときは空リストにappend。見つかったらbreak。隣との比較はlen(a) - 1まで。ペアはjをi + 1から。](review/patterns.png)](review/patterns.png)
::::

### 書いて確かめよう

````{exercise}
`[3, 7, 2, 9, 1]`の最大値と最小値の差を、ループで求めよう。
````

````{dropdown} 解答例

```python
numbers = [3, 7, 2, 9, 1]
max_num = numbers[0]
min_num = numbers[0]
for n in numbers:
    if n > max_num:
        max_num = n
    if n < min_num:
        min_num = n
print(max_num - min_num)
```

出力：

```text
8
```

````

````{exercise}
`[1, 2, 2, 3, 3]`から重複を除いたリストを作ろう。
````

````{dropdown} 解答例

```python
numbers = [1, 2, 2, 3, 3]
unique = []
for n in numbers:
    if n not in unique:
        unique.append(n)
print(unique)
```

出力：

```text
[1, 2, 3]
```

````

````{exercise}
`num = 13`が素数かどうかを判定しよう（2以上の整数とする）。
````

````{dropdown} 解答例

```python
num = 13
is_prime = True
for i in range(2, num):
    if num % i == 0:
        is_prime = False
        break
print(is_prime)
```

出力：

```text
True
```

````

## 辞書とタプル

::::{div}
:class: review-sheet

[![辞書とタプルのまとめシート。辞書は{キー: 値}。d\[キー\] = 値で追加と変更。キー in 辞書で確認。items()で両方を取り出す。出現回数は辞書で数える。タプルは値の組。](review/dicts.png)](review/dicts.png)
::::

### 書いて確かめよう

````{exercise}
何が表示される？

```python
d = {"a": 1}
d["a"] = 5
d["b"] = 2
print(len(d))
```
````

````{dropdown} 解答

```text
2
```

`"a"`は変更、`"b"`は追加なので、キーは2つです。

````

````{exercise}
何が表示される？

```python
d = {"a": 1}
print(1 in d)
```
````

````{dropdown} 解答

```text
False
```

`in`が調べるのはキーです。`1`は値なので`False`になります。

````

````{exercise}
`"apple"`の各文字が何回現れるかを数えよう。
````

````{dropdown} 解答例

```python
counts = {}
for char in "apple":
    if char in counts:
        counts[char] += 1
    else:
        counts[char] = 1
print(counts)
```

出力：

```text
{'a': 1, 'p': 2, 'l': 1, 'e': 1}
```

````

## 関数

::::{div}
:class: review-sheet

[![関数のまとめシート。def 名前(引数):で定義する。呼び出したときに実行される。returnで値を返す。printは表示するだけ。関数内の変数は外で使えない。内側の関数から先に実行される。](review/functions.png)](review/functions.png)
::::

### 書いて確かめよう

````{exercise}
何が表示される？

```python
def double(n):
    print(n * 2)

x = double(3)
print(x)
```
````

````{dropdown} 解答

```text
6
None
```

`return`がないので、返り値は`None`です。

````

````{exercise}
名前を受け取り、挨拶文を返す関数`greet`を作ろう。
````

````{dropdown} 解答例

```python
def greet(name):
    return f"こんにちは、{name}さん！"

print(greet("太郎"))
```

出力：

```text
こんにちは、太郎さん！
```

````

````{exercise}
リストの最大値を返す関数`max_value`を、`max`を使わずに作ろう。
````

````{dropdown} 解答例

```python
def max_value(numbers):
    max_num = numbers[0]
    for n in numbers:
        if n > max_num:
            max_num = n
    return max_num

print(max_value([8, 5, 10, 3]))
```

出力：

```text
10
```

````

## 再帰関数

::::{div}
:class: review-sheet

[![再帰関数のまとめシート。自分自身を呼び出す関数。終了条件を必ず書く。呼ぶたびに終了条件へ近づける。結果はreturnで返す。値は内側から順に戻る。迷ったら紙に書いて追う。](review/recursion.png)](review/recursion.png)
::::

### 書いて確かめよう

````{exercise}
何が表示される？

```python
def f(n):
    if n == 0:
        return ""
    return str(n) + f(n - 1)

print(f(3))
```
````

````{dropdown} 解答

```text
321
```

3、2、1の順につながり、最後に空文字列が加わります。

````

````{exercise}
`x`の`n`乗を求める再帰関数`power`を作ろう（`n`は0以上の整数）。
````

````{dropdown} 解答例

```python
def power(x, n):
    if n == 0:
        return 1
    return x * power(x, n - 1)

print(power(2, 5))
```

出力：

```text
32
```

````

````{exercise}
回文かどうかを判定する再帰関数`is_palindrome`を作ろう。
````

````{dropdown} 解答例

```python
def is_palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])

print(is_palindrome("しんぶんし"))
```

出力：

```text
True
```

````
