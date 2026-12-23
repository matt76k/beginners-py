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
再帰関数
=======

再帰関数は初心者にとっては難しい概念ですが、
順を追って理解すれば、それほど難しくはありません。

まず、関数から関数を呼べることを確認します。

```python
def neko():
    print("ネコ")

def koneko():
    print("コネコ")

def main():
    neko()
    neko()
    koneko()

main()
```

逐次で考えるとプログラムは上から下に実行されます。
`def`文が実行されると関数が定義されます。インデントして書いた関数本体の処理は、その関数が呼び出されたときに実行されます。

制御の流れをしっかり意識しましょう。
プログラムは`def neko()`、`def koneko()`、`def main()`の順番に流れます。
関数定義なので、定義はしますが、何か表示されるわけではありません。

最後の行で`main`関数を呼び出すと、`main`関数の中身が実行されます。
`main`関数の中では、`neko`を2回呼び出して、`koneko`を1回呼び出しています。

`neko`の最初の呼び出しで「ネコ」を表示します。
表示し終わったら、関数は呼び出したところに戻ってくるので、
2番目の`neko`を呼び出します。
これも同様に「ネコ」を表示します。
再び、呼び出したところに戻ってきて、`koneko`を呼び出します。

`main`の中身の実行が終わると、`main`関数を呼び出したところ、つまりプログラムの最後に戻ってきて、プログラムは終了します。

では、`main`から`neko`だけを呼び出して、同じ出力を得るにはどうしたらよいでしょうか。

```python
def main():
    neko() # mainからは`neko`だけを呼び出す

main()
```

````{dropdown} 解答例

```python
def neko():
    print("ネコ")
    print("ネコ")
    koneko()

def koneko():
    print("コネコ")

def main():
    neko()

main()
```

````

解答例は1つの例であり、他にも様々な方法を思いつくでしょう。
ここで学びたいのは、関数から関数を呼べるということです。

次に、1つの関数だけで同じような出力ができるようにしましょう。

```python
def neko_or_koneko(b):
    if b == 0:
        print("コネコ")
    else:
        print("ネコ")

neko_or_koneko(2)
neko_or_koneko(1)
neko_or_koneko(0)
```

この関数は、0を渡したら「コネコ」を、0以外を渡したら「ネコ」を表示します。
このように、与える引数で関数の動作を変えることができます。

これを`for`文で書くとどうなるでしょうか？
前のコードを見て、与えている引数の値がカウントダウンされていることに気づきましたか？

```python
for i in range(2, -1, -1):
    neko_or_koneko(i)
```

前のプログラムがスッキリしましたね。
`range(2, -1, -1)`の3つ目の引数は、値を1ずつ減らす指定です。
終了値の-1は含まれないため、2、1、0の順に処理します。
次の再帰関数でも、0になったら終了するという条件を使います。
引数には0以上の整数を渡すものとします。

さらに`for`文まで無くしてみましょう。
そのためには、`neko_or_koneko`の中で`neko_or_koneko`を呼び出すようにします。
このように、関数の中で自分自身を呼び出すことを再帰呼び出しといい、そのような関数を**再帰関数**といいます。

```python
def neko_or_koneko(b):
    if b == 0:
        print("コネコ")
    else:
        print("ネコ")
        neko_or_koneko(b - 1)

neko_or_koneko(2)
```

制御の流れを意識しましょう。紙に書いて、どのように実行されるかを確認すると良いでしょう。

再帰関数では、終了条件と、終了条件に近づく再帰呼び出しを用意します。
例えば、0以上の整数`n`から0までを表示する関数は、次のように書けます。

```python
def countdown(n):
    print(n)
    if n == 0:  # 終了
        return
    countdown(n - 1)  # 値を1減らして自分自身を呼び出す

countdown(2)
```

再帰関数は値を返すこともできます。
1から`n`までの和を求める関数`sum_to`で、値がどのように戻ってくるかを追ってみましょう。

```python
def sum_to(n):
    if n == 0:
        return 0
    return n + sum_to(n - 1)

print(sum_to(3))
```

`sum_to(3)`では、次の順に呼び出しと戻りが起こります。

```
sum_to(3) = 3 + sum_to(2)
          = 3 + (2 + sum_to(1))
          = 3 + (2 + (1 + sum_to(0)))
          = 3 + (2 + (1 + 0))
          = 6
```

`sum_to(0)`が0を返すと、待っていた`sum_to(1)`が`1 + 0`を計算して返します。
同じように順に戻っていき、最後に`sum_to(3)`が6を返します。

データ構造やアルゴリズムによっては、再帰関数が最も自然な表現方法になります。

たとえば、フィボナッチ数列は以下のような再帰的な定義になっています。

$$
F_0 = 0 \\
F_1 = 1 \\
F_n = F_{n-1} + F_{n-2} \quad (n \geq 2)
$$

まずは`for`文で書いてみましょう。

```python
fib_list = [0, 1]
for i in range(2, 10):
    fib_list.append(fib_list[i - 1] + fib_list[i - 2])
print(fib_list)
```

これを再帰関数で書くと以下のようになります。

```python
def fib(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fib(n - 1) + fib(n - 2)

fib_list = [fib(i) for i in range(10)]
print(fib_list)
```

再帰関数で書いた方が元の定義に近いですね。
このように、再帰関数には、再帰的な定義をそのままプログラムに書けるという利点があります。

では、再帰関数に慣れるために、以下の問題をやってみましょう。

## 階乗を計算する
$n! = n \times (n-1) \times (n-2) \times \cdots \times 1$
を計算する再帰関数`factorial`を作りましょう。
`n`は0以上の整数とし、$0! = 1$とします。

````{dropdown} 解答例

```python
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

print(factorial(5))
```

````

## べき乗を計算する
`x`の`n`乗を再帰的に計算する関数`power`を作りましょう。
`n`は0以上の整数とし、この問題では`n = 0`のときの返り値を1とします。

````{dropdown} 解答例

```python
def power(x, n):
    if n == 0:
        return 1
    else:
        return x * power(x, n - 1)

print(power(2, 5))
print(power(3, 4))
```

````

## リストの要素の合計を求める

数値のリストの全要素の合計を再帰的に計算する関数`list_sum`を作りましょう。

````{dropdown} 解答例

```python
def list_sum(lst):
    if len(lst) == 0:
        return 0
    else:
        return lst[0] + list_sum(lst[1:])

print(list_sum([1, 2, 3, 4, 5]))
```

````

## 数値の各桁の和を求める

0以上の整数の各桁の数字を足し合わせる再帰関数`digit_sum`を作りましょう。
例えば、$123 \rightarrow 1+2+3 = 6$ となります。

````{dropdown} 解答例

```python
def digit_sum(n):
    if n < 10:
        return n
    else:
        return n % 10 + digit_sum(n // 10)

print(digit_sum(123))
print(digit_sum(9876))
```

````

## 文字列を逆順にする

文字列を逆順にして返す再帰関数`reverse_string`を作りましょう。

````{dropdown} 解答例

```python
def reverse_string(s):
    if len(s) <= 1:
        return s
    else:
        return s[-1] + reverse_string(s[:-1])

print(reverse_string("Python"))
```

````

## 回文かどうかを判定する

文字列が回文（前から読んでも後ろから読んでも同じ）かどうかを判定する再帰関数`is_palindrome`を作りましょう。

````{dropdown} 解答例

```python
def is_palindrome(s):
    if len(s) <= 1:
        return True
    elif s[0] != s[-1]:
        return False
    else:
        return is_palindrome(s[1:-1])

print(is_palindrome("hello"))
print(is_palindrome("きんにくぼでぃでぼくにんき"))
```

````

## 最大公約数を求める
ユークリッドの互除法を使って、2つの正の整数の最大公約数を求める再帰関数`gcd`を作りましょう。
ユークリッドの互除法は、「`a`と`b`の最大公約数は、`b`と`a % b`の最大公約数に等しい」という性質を使います。
これを`b`が0になるまで繰り返すと、そのときの`a`が最大公約数です。
例えば、$48$と$18$では、$(48, 18) \rightarrow (18, 12) \rightarrow (12, 6) \rightarrow (6, 0)$となり、最大公約数は6です。

````{dropdown} 解答例

```python
def gcd(a, b):
    if b == 0:
        return a
    else:
        return gcd(b, a % b)

print(gcd(48, 18))
print(gcd(100, 25))
```

````

## 2進数変換を行う

0以上の整数を、2進数を表す文字列に変換する再帰関数`to_binary`を作りましょう。

````{dropdown} 解答例

```python
def to_binary(n):
    if n == 0:
        return "0"
    elif n == 1:
        return "1"
    else:
        return to_binary(n // 2) + str(n % 2)

print(to_binary(10))  # 1010
print(to_binary(7))   # 111
```

````
