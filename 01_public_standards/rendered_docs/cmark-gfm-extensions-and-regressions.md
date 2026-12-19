# GitHub Flavored Markdown (cmark-gfm) Extensions & Regressions Suite

> 自动提取自 `github/cmark-gfm` 官方 `spec.txt`（扩展部分）、`extensions.txt` 与 `regression.txt`。
> 覆盖表格、删除线、任务列表、扩展自动链接、TagFilter HTML 过滤、脚注以及真实线上回归 Bug。

## GFM Spec Extension Cases (`cmark-gfm-spec.txt`)

### Case 1 — Tables (extension) `table`

| foo | bar |
| --- | --- |
| baz | bim |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| foo | bar |
| --- | --- |
| baz | bim |
```

```html
<table>
<thead>
<tr>
<th>foo</th>
<th>bar</th>
</tr>
</thead>
<tbody>
<tr>
<td>baz</td>
<td>bim</td>
</tr>
</tbody>
</table>
```

</details>

---

### Case 2 — Tables (extension) `table`

| abc | defghi |
:-: | -----------:
bar | baz

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| abc | defghi |
:-: | -----------:
bar | baz
```

```html
<table>
<thead>
<tr>
<th align="center">abc</th>
<th align="right">defghi</th>
</tr>
</thead>
<tbody>
<tr>
<td align="center">bar</td>
<td align="right">baz</td>
</tr>
</tbody>
</table>
```

</details>

---

### Case 3 — Tables (extension) `table`

| f\|oo  |
| ------ |
| b `\|` az |
| b **\|** im |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| f\|oo  |
| ------ |
| b `\|` az |
| b **\|** im |
```

```html
<table>
<thead>
<tr>
<th>f|oo</th>
</tr>
</thead>
<tbody>
<tr>
<td>b <code>|</code> az</td>
</tr>
<tr>
<td>b <strong>|</strong> im</td>
</tr>
</tbody>
</table>
```

</details>

---

### Case 4 — Tables (extension) `table`

| abc | def |
| --- | --- |
| bar | baz |
> bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| abc | def |
| --- | --- |
| bar | baz |
> bar
```

```html
<table>
<thead>
<tr>
<th>abc</th>
<th>def</th>
</tr>
</thead>
<tbody>
<tr>
<td>bar</td>
<td>baz</td>
</tr>
</tbody>
</table>
<blockquote>
<p>bar</p>
</blockquote>
```

</details>

---

### Case 5 — Tables (extension) `table`

| abc | def |
| --- | --- |
| bar | baz |
bar

bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| abc | def |
| --- | --- |
| bar | baz |
bar

bar
```

```html
<table>
<thead>
<tr>
<th>abc</th>
<th>def</th>
</tr>
</thead>
<tbody>
<tr>
<td>bar</td>
<td>baz</td>
</tr>
<tr>
<td>bar</td>
<td></td>
</tr>
</tbody>
</table>
<p>bar</p>
```

</details>

---

### Case 6 — Tables (extension) `table`

| abc | def |
| --- |
| bar |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| abc | def |
| --- |
| bar |
```

```html
<p>| abc | def |
| --- |
| bar |</p>
```

</details>

---

### Case 7 — Tables (extension) `table`

| abc | def |
| --- | --- |
| bar |
| bar | baz | boo |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| abc | def |
| --- | --- |
| bar |
| bar | baz | boo |
```

```html
<table>
<thead>
<tr>
<th>abc</th>
<th>def</th>
</tr>
</thead>
<tbody>
<tr>
<td>bar</td>
<td></td>
</tr>
<tr>
<td>bar</td>
<td>baz</td>
</tr>
</tbody>
</table>
```

</details>

---

### Case 8 — Tables (extension) `table`

| abc | def |
| --- | --- |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| abc | def |
| --- | --- |
```

```html
<table>
<thead>
<tr>
<th>abc</th>
<th>def</th>
</tr>
</thead>
</table>
```

</details>

---

### Case 9 — Task list items (extension) `disabled`

- [ ] foo
- [x] bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
- [ ] foo
- [x] bar
```

```html
<ul>
<li><input disabled="" type="checkbox"> foo</li>
<li><input checked="" disabled="" type="checkbox"> bar</li>
</ul>
```

</details>

---

### Case 10 — Task list items (extension) `disabled`

- [x] foo
  - [ ] bar
  - [x] baz
- [ ] bim

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
- [x] foo
  - [ ] bar
  - [x] baz
- [ ] bim
```

```html
<ul>
<li><input checked="" disabled="" type="checkbox"> foo
<ul>
<li><input disabled="" type="checkbox"> bar</li>
<li><input checked="" disabled="" type="checkbox"> baz</li>
</ul>
</li>
<li><input disabled="" type="checkbox"> bim</li>
</ul>
```

</details>

---

### Case 11 — Strikethrough (extension) `strikethrough`

~~Hi~~ Hello, world!

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
~~Hi~~ Hello, world!
```

```html
<p><del>Hi</del> Hello, world!</p>
```

</details>

---

### Case 12 — Strikethrough (extension) `strikethrough`

This ~~has a

new paragraph~~.

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
This ~~has a

new paragraph~~.
```

```html
<p>This ~~has a</p>
<p>new paragraph~~.</p>
```

</details>

---

### Case 13 — Autolinks (extension) `autolink`

www.commonmark.org

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
www.commonmark.org
```

```html
<p><a href="http://www.commonmark.org">www.commonmark.org</a></p>
```

</details>

---

### Case 14 — Autolinks (extension) `autolink`

Visit www.commonmark.org/help for more information.

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
Visit www.commonmark.org/help for more information.
```

```html
<p>Visit <a href="http://www.commonmark.org/help">www.commonmark.org/help</a> for more information.</p>
```

</details>

---

### Case 15 — Autolinks (extension) `autolink`

Visit www.commonmark.org.

Visit www.commonmark.org/a.b.

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
Visit www.commonmark.org.

Visit www.commonmark.org/a.b.
```

```html
<p>Visit <a href="http://www.commonmark.org">www.commonmark.org</a>.</p>
<p>Visit <a href="http://www.commonmark.org/a.b">www.commonmark.org/a.b</a>.</p>
```

</details>

---

### Case 16 — Autolinks (extension) `autolink`

www.google.com/search?q=Markup+(business)

www.google.com/search?q=Markup+(business)))

(www.google.com/search?q=Markup+(business))

(www.google.com/search?q=Markup+(business)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
www.google.com/search?q=Markup+(business)

www.google.com/search?q=Markup+(business)))

(www.google.com/search?q=Markup+(business))

(www.google.com/search?q=Markup+(business)
```

```html
<p><a href="http://www.google.com/search?q=Markup+(business)">www.google.com/search?q=Markup+(business)</a></p>
<p><a href="http://www.google.com/search?q=Markup+(business)">www.google.com/search?q=Markup+(business)</a>))</p>
<p>(<a href="http://www.google.com/search?q=Markup+(business)">www.google.com/search?q=Markup+(business)</a>)</p>
<p>(<a href="http://www.google.com/search?q=Markup+(business)">www.google.com/search?q=Markup+(business)</a></p>
```

</details>

---

### Case 17 — Autolinks (extension) `autolink`

www.google.com/search?q=(business))+ok

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
www.google.com/search?q=(business))+ok
```

```html
<p><a href="http://www.google.com/search?q=(business))+ok">www.google.com/search?q=(business))+ok</a></p>
```

</details>

---

### Case 18 — Autolinks (extension) `autolink`

www.google.com/search?q=commonmark&hl=en

www.google.com/search?q=commonmark&hl;

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
www.google.com/search?q=commonmark&hl=en

www.google.com/search?q=commonmark&hl;
```

```html
<p><a href="http://www.google.com/search?q=commonmark&amp;hl=en">www.google.com/search?q=commonmark&amp;hl=en</a></p>
<p><a href="http://www.google.com/search?q=commonmark">www.google.com/search?q=commonmark</a>&amp;hl;</p>
```

</details>

---

### Case 19 — Autolinks (extension) `autolink`

www.commonmark.org/he<lp

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
www.commonmark.org/he<lp
```

```html
<p><a href="http://www.commonmark.org/he">www.commonmark.org/he</a>&lt;lp</p>
```

</details>

---

### Case 20 — Autolinks (extension) `autolink`

http://commonmark.org

(Visit https://encrypted.google.com/search?q=Markup+(business))

Anonymous FTP is available at ftp://foo.bar.baz.

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
http://commonmark.org

(Visit https://encrypted.google.com/search?q=Markup+(business))

Anonymous FTP is available at ftp://foo.bar.baz.
```

```html
<p><a href="http://commonmark.org">http://commonmark.org</a></p>
<p>(Visit <a href="https://encrypted.google.com/search?q=Markup+(business)">https://encrypted.google.com/search?q=Markup+(business)</a>)</p>
<p>Anonymous FTP is available at <a href="ftp://foo.bar.baz">ftp://foo.bar.baz</a>.</p>
```

</details>

---

### Case 21 — Autolinks (extension) `autolink`

foo@bar.baz

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
foo@bar.baz
```

```html
<p><a href="mailto:foo@bar.baz">foo@bar.baz</a></p>
```

</details>

---

### Case 22 — Autolinks (extension) `autolink`

hello@mail+xyz.example isn't valid, but hello+xyz@mail.example is.

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
hello@mail+xyz.example isn't valid, but hello+xyz@mail.example is.
```

```html
<p>hello@mail+xyz.example isn't valid, but <a href="mailto:hello+xyz@mail.example">hello+xyz@mail.example</a> is.</p>
```

</details>

---

### Case 23 — Autolinks (extension) `autolink`

a.b-c_d@a.b

a.b-c_d@a.b.

a.b-c_d@a.b-

a.b-c_d@a.b_

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
a.b-c_d@a.b

a.b-c_d@a.b.

a.b-c_d@a.b-

a.b-c_d@a.b_
```

```html
<p><a href="mailto:a.b-c_d@a.b">a.b-c_d@a.b</a></p>
<p><a href="mailto:a.b-c_d@a.b">a.b-c_d@a.b</a>.</p>
<p>a.b-c_d@a.b-</p>
<p>a.b-c_d@a.b_</p>
```

</details>

---

### Case 24 — Disallowed Raw HTML (extension) `tagfilter`

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/gfm_024.md`](./isolated_spec_cases/gfm_024.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
<strong> <title> <style> <em>

<blockquote>
  <xmp> is disallowed.  <XMP> is also disallowed.
</blockquote>
```

```html
<p><strong> &lt;title> &lt;style> <em></p>
<blockquote>
  &lt;xmp> is disallowed.  &lt;XMP> is also disallowed.
</blockquote>
```

</details>

---

## GFM Extension Suite (`cmark-gfm-extensions.txt`)

### Case 1 — Tables

| abc | def |
| --- | --- |
| ghi | jkl |
| mno | pqr |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| abc | def |
| --- | --- |
| ghi | jkl |
| mno | pqr |
```

```html
<table>
<thead>
<tr>
<th>abc</th>
<th>def</th>
</tr>
</thead>
<tbody>
<tr>
<td>ghi</td>
<td>jkl</td>
</tr>
<tr>
<td>mno</td>
<td>pqr</td>
</tr>
</tbody>
</table>
```

</details>

---

### Case 2 — Tables

Hello!

| _abc_ | セン |
| ----- | ---- |
| 1. Block elements inside cells don't work. | |
| But _**inline elements do**_. | x |

Hi!

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
Hello!

| _abc_ | セン |
| ----- | ---- |
| 1. Block elements inside cells don't work. | |
| But _**inline elements do**_. | x |

Hi!
```

```html
<p>Hello!</p>
<table>
<thead>
<tr>
<th><em>abc</em></th>
<th>セン</th>
</tr>
</thead>
<tbody>
<tr>
<td>1. Block elements inside cells don't work.</td>
<td></td>
</tr>
<tr>
<td>But <em><strong>inline elements do</strong></em>.</td>
<td>x</td>
</tr>
</tbody>
</table>
<p>Hi!</p>
```

</details>

---

### Case 3 — Tables

| Not enough table | to be considered table |

| Not enough table | to be considered table |
| Not enough table | to be considered table |

| Just enough table | to be considered table |
| ----------------- | ---------------------- |

| ---- | --- |

|x|
|-|

| xyz |
| --- |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| Not enough table | to be considered table |

| Not enough table | to be considered table |
| Not enough table | to be considered table |

| Just enough table | to be considered table |
| ----------------- | ---------------------- |

| ---- | --- |

|x|
|-|

| xyz |
| --- |
```

```html
<p>| Not enough table | to be considered table |</p>
<p>| Not enough table | to be considered table |
| Not enough table | to be considered table |</p>
<table>
<thead>
<tr>
<th>Just enough table</th>
<th>to be considered table</th>
</tr>
</thead>
</table>
<p>| ---- | --- |</p>
<table>
<thead>
<tr>
<th>x</th>
</tr>
</thead>
</table>
<table>
<thead>
<tr>
<th>xyz</th>
</tr>
</thead>
</table>
```

</details>

---

### Case 4 — Tables

abc | def
--- | ---
xyz | ghi

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
abc | def
--- | ---
xyz | ghi
```

```html
<table>
<thead>
<tr>
<th>abc</th>
<th>def</th>
</tr>
</thead>
<tbody>
<tr>
<td>xyz</td>
<td>ghi</td>
</tr>
</tbody>
</table>
```

</details>

---

### Case 5 — Tables

Hello!

| _abc_ | セン |
| ----- | ---- |
| this row has a space at the end | | 
| But _**inline elements do**_. | x |

Hi!

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
Hello!

| _abc_ | セン |
| ----- | ---- |
| this row has a space at the end | | 
| But _**inline elements do**_. | x |

Hi!
```

```html
<p>Hello!</p>
<table>
<thead>
<tr>
<th><em>abc</em></th>
<th>セン</th>
</tr>
</thead>
<tbody>
<tr>
<td>this row has a space at the end</td>
<td></td>
</tr>
<tr>
<td>But <em><strong>inline elements do</strong></em>.</td>
<td>x</td>
</tr>
</tbody>
</table>
<p>Hi!</p>
```

</details>

---

### Case 6 — Tables

aaa | bbb | ccc | ddd | eee
:-- | --- | :-: | --- | --:
fff | ggg | hhh | iii | jjj

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
aaa | bbb | ccc | ddd | eee
:-- | --- | :-: | --- | --:
fff | ggg | hhh | iii | jjj
```

```html
<table>
<thead>
<tr>
<th align="left">aaa</th>
<th>bbb</th>
<th align="center">ccc</th>
<th>ddd</th>
<th align="right">eee</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left">fff</td>
<td>ggg</td>
<td align="center">hhh</td>
<td>iii</td>
<td align="right">jjj</td>
</tr>
</tbody>
</table>
```

</details>

---

### Case 7 — Table cell count mismatches

| a | b | c |
| --- | --- |
| this | isn't | okay |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| a | b | c |
| --- | --- |
| this | isn't | okay |
```

```html
<p>| a | b | c |
| --- | --- |
| this | isn't | okay |</p>
```

</details>

---

### Case 8 — Table cell count mismatches

| a | b | c |
| --- | --- | ---
| x
| a | b
| 1 | 2 | 3 | 4 | 5 |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| a | b | c |
| --- | --- | ---
| x
| a | b
| 1 | 2 | 3 | 4 | 5 |
```

```html
<table>
<thead>
<tr>
<th>a</th>
<th>b</th>
<th>c</th>
</tr>
</thead>
<tbody>
<tr>
<td>x</td>
<td></td>
<td></td>
</tr>
<tr>
<td>a</td>
<td>b</td>
<td></td>
</tr>
<tr>
<td>1</td>
<td>2</td>
<td>3</td>
</tr>
</tbody>
</table>
```

</details>

---

### Case 9 — Embedded pipes

| a | b |
| --- | --- |
| Escaped pipes are \|okay\|. | Like \| this. |
| Within `\|code\| is okay` too. |
| _**`c\|`**_ \| complex
| don't **\_reparse\_**

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| a | b |
| --- | --- |
| Escaped pipes are \|okay\|. | Like \| this. |
| Within `\|code\| is okay` too. |
| _**`c\|`**_ \| complex
| don't **\_reparse\_**
```

```html
<table>
<thead>
<tr>
<th>a</th>
<th>b</th>
</tr>
</thead>
<tbody>
<tr>
<td>Escaped pipes are |okay|.</td>
<td>Like | this.</td>
</tr>
<tr>
<td>Within <code>|code| is okay</code> too.</td>
<td></td>
</tr>
<tr>
<td><em><strong><code>c|</code></strong></em> | complex</td>
<td></td>
</tr>
<tr>
<td>don't <strong>_reparse_</strong></td>
<td></td>
</tr>
</tbody>
</table>
```

</details>

---

### Case 10 — Oddly-formatted markers

| a |
--- |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| a |
--- |
```

```html
<table>
<thead>
<tr>
<th>a</th>
</tr>
</thead>
</table>
```

</details>

---

### Case 11 — Escaping

| a | b |
| --- | --- |
| \\ | `\\` |
| \\\\ | `\\\\` |
| \_ | `\_` |
| \| | `\|` |
| \a | `\a` |

\\ `\\`

\\\\ `\\\\`

\_ `\_`

\| `\|`

\a `\a`

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| a | b |
| --- | --- |
| \\ | `\\` |
| \\\\ | `\\\\` |
| \_ | `\_` |
| \| | `\|` |
| \a | `\a` |

\\ `\\`

\\\\ `\\\\`

\_ `\_`

\| `\|`

\a `\a`
```

```html
<table>
<thead>
<tr>
<th>a</th>
<th>b</th>
</tr>
</thead>
<tbody>
<tr>
<td>\</td>
<td><code>\\</code></td>
</tr>
<tr>
<td>\\</td>
<td><code>\\\\</code></td>
</tr>
<tr>
<td>_</td>
<td><code>\_</code></td>
</tr>
<tr>
<td>|</td>
<td><code>|</code></td>
</tr>
<tr>
<td>\a</td>
<td><code>\a</code></td>
</tr>
</tbody>
</table>
<p>\ <code>\\</code></p>
<p>\\ <code>\\\\</code></p>
<p>_ <code>\_</code></p>
<p>| <code>\|</code></p>
<p>\a <code>\a</code></p>
```

</details>

---

### Case 12 — Embedded HTML

| a |
| --- |
| <strong>hello</strong> |
| ok <br> sure |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| a |
| --- |
| <strong>hello</strong> |
| ok <br> sure |
```

```html
<table>
<thead>
<tr>
<th>a</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>hello</strong></td>
</tr>
<tr>
<td>ok <br> sure</td>
</tr>
</tbody>
</table>
```

</details>

---

### Case 13 — Reference-style links

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/gfm_037.md`](./isolated_spec_cases/gfm_037.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
Here's a link to [Freedom Planet 2][].

| Here's a link to [Freedom Planet 2][] in a table header. |
| --- |
| Here's a link to [Freedom Planet 2][] in a table row. |

[Freedom Planet 2]: http://www.freedomplanet2.com/
```

```html
<p>Here's a link to <a href="http://www.freedomplanet2.com/">Freedom Planet 2</a>.</p>
<table>
<thead>
<tr>
<th>Here's a link to <a href="http://www.freedomplanet2.com/">Freedom Planet 2</a> in a table header.</th>
</tr>
</thead>
<tbody>
<tr>
<td>Here's a link to <a href="http://www.freedomplanet2.com/">Freedom Planet 2</a> in a table row.</td>
</tr>
</tbody>
</table>
```

</details>

---

### Case 14 — Sequential cells

| a | b | c |
| --- | --- | --- |
| d || e |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| a | b | c |
| --- | --- | --- |
| d || e |
```

```html
<table>
<thead>
<tr>
<th>a</th>
<th>b</th>
<th>c</th>
</tr>
</thead>
<tbody>
<tr>
<td>d</td>
<td></td>
<td>e</td>
</tr>
</tbody>
</table>
```

</details>

---

### Case 15 — Interaction with emphasis

| a | b |
| --- | --- |
|***(a)***|

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| a | b |
| --- | --- |
|***(a)***|
```

```html
<table>
<thead>
<tr>
<th>a</th>
<th>b</th>
</tr>
</thead>
<tbody>
<tr>
<td><em><strong>(a)</strong></em></td>
<td></td>
</tr>
</tbody>
</table>
```

</details>

---

### Case 16 — a table can be recognised when separated from a paragraph of text without an empty line

123
456
| a | b |
| ---| --- |
d | e

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
123
456
| a | b |
| ---| --- |
d | e
```

```html
<p>123
456</p>
<table>
<thead>
<tr>
<th>a</th>
<th>b</th>
</tr>
</thead>
<tbody>
<tr>
<td>d</td>
<td>e</td>
</tr>
</tbody>
</table>
```

</details>

---

### Case 17 — Strikethroughs

A proper ~strikethrough~.

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
A proper ~strikethrough~.
```

```html
<p>A proper <del>strikethrough</del>.</p>
```

</details>

---

### Case 18 — Strikethroughs

These are ~not strikethroughs.

No, they are not~

This ~is ~ legit~ isn't ~ legit.

This is not ~~~~~one~~~~~ huge strikethrough.

~one~ ~~two~~ ~~~three~~~

No ~mismatch~~

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
These are ~not strikethroughs.

No, they are not~

This ~is ~ legit~ isn't ~ legit.

This is not ~~~~~one~~~~~ huge strikethrough.

~one~ ~~two~~ ~~~three~~~

No ~mismatch~~
```

```html
<p>These are ~not strikethroughs.</p>
<p>No, they are not~</p>
<p>This <del>is ~ legit</del> isn't ~ legit.</p>
<p>This is not ~~~~~one~~~~~ huge strikethrough.</p>
<p><del>one</del> <del>two</del> ~~~three~~~</p>
<p>No ~mismatch~~</p>
```

</details>

---

### Case 19 — Autolinks

: http://google.com https://google.com

<http://google.com/å> http://google.com/å

scyther@pokemon.com

scy.the_rbe-edr+ill@pokemon.com

scyther@pokemon.com.

scyther@pokemon.com/

scyther@pokemon.com/beedrill@pokemon.com

mailto:scyther@pokemon.com

This is a mailto:scyther@pokemon.com

mailto:scyther@pokemon.com.

mmmmailto:scyther@pokemon.com

mailto:scyther@pokemon.com/

mailto:scyther@pokemon.com/message

mailto:scyther@pokemon.com/mailto:beedrill@pokemon.com

xmpp:scyther@pokemon.com

xmpp:scyther@pokemon.com.

xmpp:scyther@pokemon.com/message

xmpp:scyther@pokemon.com/message.

Email me at:scyther@pokemon.com

www.github.com www.github.com/á

www.google.com/a_b

Underscores not allowed in host name www.xxx.yyy._zzz

Underscores not allowed in host name www.xxx._yyy.zzz

Underscores allowed in domain name www._xxx.yyy.zzz

**Autolink and http://inlines**

![http://inline.com/image](http://inline.com/image)

a.w@b.c

Full stop outside parens shouldn't be included http://google.com/ok.

(Full stop inside parens shouldn't be included http://google.com/ok.)

"http://google.com"

'http://google.com'

http://🍄.ga/ http://x🍄.ga/

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
: http://google.com https://google.com

<http://google.com/å> http://google.com/å

scyther@pokemon.com

scy.the_rbe-edr+ill@pokemon.com

scyther@pokemon.com.

scyther@pokemon.com/

scyther@pokemon.com/beedrill@pokemon.com

mailto:scyther@pokemon.com

This is a mailto:scyther@pokemon.com

mailto:scyther@pokemon.com.

mmmmailto:scyther@pokemon.com

mailto:scyther@pokemon.com/

mailto:scyther@pokemon.com/message

mailto:scyther@pokemon.com/mailto:beedrill@pokemon.com

xmpp:scyther@pokemon.com

xmpp:scyther@pokemon.com.

xmpp:scyther@pokemon.com/message

xmpp:scyther@pokemon.com/message.

Email me at:scyther@pokemon.com

www.github.com www.github.com/á

www.google.com/a_b

Underscores not allowed in host name www.xxx.yyy._zzz

Underscores not allowed in host name www.xxx._yyy.zzz

Underscores allowed in domain name www._xxx.yyy.zzz

**Autolink and http://inlines**

![http://inline.com/image](http://inline.com/image)

a.w@b.c

Full stop outside parens shouldn't be included http://google.com/ok.

(Full stop inside parens shouldn't be included http://google.com/ok.)

"http://google.com"

'http://google.com'

http://🍄.ga/ http://x🍄.ga/
```

```html
<p>: <a href="http://google.com">http://google.com</a> <a href="https://google.com">https://google.com</a></p>
<p><a href="http://google.com/%C3%A5">http://google.com/å</a> <a href="http://google.com/%C3%A5">http://google.com/å</a></p>
<p><a href="mailto:scyther@pokemon.com">scyther@pokemon.com</a></p>
<p><a href="mailto:scy.the_rbe-edr+ill@pokemon.com">scy.the_rbe-edr+ill@pokemon.com</a></p>
<p><a href="mailto:scyther@pokemon.com">scyther@pokemon.com</a>.</p>
<p><a href="mailto:scyther@pokemon.com">scyther@pokemon.com</a>/</p>
<p><a href="mailto:scyther@pokemon.com">scyther@pokemon.com</a>/<a href="mailto:beedrill@pokemon.com">beedrill@pokemon.com</a></p>
<p><a href="mailto:scyther@pokemon.com">mailto:scyther@pokemon.com</a></p>
<p>This is a <a href="mailto:scyther@pokemon.com">mailto:scyther@pokemon.com</a></p>
<p><a href="mailto:scyther@pokemon.com">mailto:scyther@pokemon.com</a>.</p>
<p>mmmmailto:<a href="mailto:scyther@pokemon.com">scyther@pokemon.com</a></p>
<p><a href="mailto:scyther@pokemon.com">mailto:scyther@pokemon.com</a>/</p>
<p><a href="mailto:scyther@pokemon.com">mailto:scyther@pokemon.com</a>/message</p>
<p><a href="mailto:scyther@pokemon.com">mailto:scyther@pokemon.com</a>/<a href="mailto:beedrill@pokemon.com">mailto:beedrill@pokemon.com</a></p>
<p><a href="xmpp:scyther@pokemon.com">xmpp:scyther@pokemon.com</a></p>
<p><a href="xmpp:scyther@pokemon.com">xmpp:scyther@pokemon.com</a>.</p>
<p><a href="xmpp:scyther@pokemon.com/message">xmpp:scyther@pokemon.com/message</a></p>
<p><a href="xmpp:scyther@pokemon.com/message">xmpp:scyther@pokemon.com/message</a>.</p>
<p>Email me at:<a href="mailto:scyther@pokemon.com">scyther@pokemon.com</a></p>
<p><a href="http://www.github.com">www.github.com</a> <a href="http://www.github.com/%C3%A1">www.github.com/á</a></p>
<p><a href="http://www.google.com/a_b">www.google.com/a_b</a></p>
<p>Underscores not allowed in host name www.xxx.yyy._zzz</p>
<p>Underscores not allowed in host name www.xxx._yyy.zzz</p>
<p>Underscores allowed in domain name <a href="http://www._xxx.yyy.zzz">www._xxx.yyy.zzz</a></p>
<p><strong>Autolink and <a href="http://inlines">http://inlines</a></strong></p>
<p><img src="http://inline.com/image" alt="http://inline.com/image" /></p>
<p><a href="mailto:a.w@b.c">a.w@b.c</a></p>
<p>Full stop outside parens shouldn't be included <a href="http://google.com/ok">http://google.com/ok</a>.</p>
<p>(Full stop inside parens shouldn't be included <a href="http://google.com/ok">http://google.com/ok</a>.)</p>
<p>&quot;<a href="http://google.com">http://google.com</a>&quot;</p>
<p>'<a href="http://google.com">http://google.com</a>'</p>
<p><a href="http://%F0%9F%8D%84.ga/">http://🍄.ga/</a> <a href="http://x%F0%9F%8D%84.ga/">http://x🍄.ga/</a></p>
```

</details>

---

### Case 20 — Autolinks

This shouldn't crash everything: (_A_@_.A

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
This shouldn't crash everything: (_A_@_.A
```

```html
<IGNORE>
```

</details>

---

### Case 21 — Autolinks

These should not link:

* @a.b.c@. x
* n@.  b

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
These should not link:

* @a.b.c@. x
* n@.  b
```

```html
<p>These should not link:</p>
<ul>
<li>@a.b.c@. x</li>
<li>n@.  b</li>
</ul>
```

</details>

---

### Case 22 — HTML tag filter

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/gfm_046.md`](./isolated_spec_cases/gfm_046.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
This is <xmp> not okay, but **this** <strong>is</strong>.

<p>This is <xmp> not okay, but **this** <strong>is</strong>.</p>

Nope, I won't have <textarea>.

<p>No <textarea> here either.</p>

<p>This <random /> <thing> is okay</thing> though.</p>

Yep, <totally>okay</totally>.

<!-- HTML comments are okay, though. -->
<!- But we're strict. ->
<! No nonsense. >
<!-- Leave multiline comments the heck alone, though, okay?
Even with {"x":"y"} or 1 > 2 or whatever. Even **markdown**.
-->
<!--- Support everything CommonMark's parser does. -->
<!---->
<!--thistoo-->
```

```html
<p>This is &lt;xmp> not okay, but <strong>this</strong> <strong>is</strong>.</p>
<p>This is &lt;xmp> not okay, but **this** <strong>is</strong>.</p>
<p>Nope, I won't have &lt;textarea>.</p>
<p>No &lt;textarea> here either.</p>
<p>This <random /> <thing> is okay</thing> though.</p>
<p>Yep, <totally>okay</totally>.</p>
<!-- HTML comments are okay, though. -->
<p>&lt;!- But we're strict. -&gt;
&lt;! No nonsense. &gt;</p>
<!-- Leave multiline comments the heck alone, though, okay?
Even with {"x":"y"} or 1 > 2 or whatever. Even **markdown**.
-->
<!--- Support everything CommonMark's parser does. -->
<!---->
<!--thistoo-->
```

</details>

---

### Case 23 — Footnotes

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/gfm_047.md`](./isolated_spec_cases/gfm_047.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
This is some text![^1]. Other text.[^footnote].

Here's a thing[^other-note].

And another thing[^codeblock-note].

This doesn't have a referent[^nope].


[^other-note]:       no code block here (spaces are stripped away)

[^codeblock-note]:
        this is now a code block (8 spaces indentation)

[^1]: Some *bolded* footnote definition.

Hi!

[^footnote]:
    > Blockquotes can be in a footnote.

        as well as code blocks

    or, naturally, simple paragraphs.

[^unused]: This is unused.
```

```html
<p>This is some text!<sup class="footnote-ref"><a href="#fn-1" id="fnref-1" data-footnote-ref>1</a></sup>. Other text.<sup class="footnote-ref"><a href="#fn-footnote" id="fnref-footnote" data-footnote-ref>2</a></sup>.</p>
<p>Here's a thing<sup class="footnote-ref"><a href="#fn-other-note" id="fnref-other-note" data-footnote-ref>3</a></sup>.</p>
<p>And another thing<sup class="footnote-ref"><a href="#fn-codeblock-note" id="fnref-codeblock-note" data-footnote-ref>4</a></sup>.</p>
<p>This doesn't have a referent[^nope].</p>
<p>Hi!</p>
<section class="footnotes" data-footnotes>
<ol>
<li id="fn-1">
<p>Some <em>bolded</em> footnote definition. <a href="#fnref-1" class="footnote-backref" data-footnote-backref data-footnote-backref-idx="1" aria-label="Back to reference 1">↩</a></p>
</li>
<li id="fn-footnote">
<blockquote>
<p>Blockquotes can be in a footnote.</p>
</blockquote>
<pre><code>as well as code blocks
</code></pre>
<p>or, naturally, simple paragraphs. <a href="#fnref-footnote" class="footnote-backref" data-footnote-backref data-footnote-backref-idx="2" aria-label="Back to reference 2">↩</a></p>
</li>
<li id="fn-other-note">
<p>no code block here (spaces are stripped away) <a href="#fnref-other-note" class="footnote-backref" data-footnote-backref data-footnote-backref-idx="3" aria-label="Back to reference 3">↩</a></p>
</li>
<li id="fn-codeblock-note">
<pre><code>this is now a code block (8 spaces indentation)
</code></pre>
<a href="#fnref-codeblock-note" class="footnote-backref" data-footnote-backref data-footnote-backref-idx="4" aria-label="Back to reference 4">↩</a>
</li>
</ol>
</section>
```

</details>

---

### Case 24 — When a footnote is used multiple times, we insert multiple backrefs.

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/gfm_048.md`](./isolated_spec_cases/gfm_048.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
This is some text. It has a footnote[^a-footnote].

This footnote is referenced[^a-footnote] multiple times, in lots of different places.[^a-footnote]

[^a-footnote]: This footnote definition should have three backrefs.
```

```html
<p>This is some text. It has a footnote<sup class="footnote-ref"><a href="#fn-a-footnote" id="fnref-a-footnote" data-footnote-ref>1</a></sup>.</p>
<p>This footnote is referenced<sup class="footnote-ref"><a href="#fn-a-footnote" id="fnref-a-footnote-2" data-footnote-ref>1</a></sup> multiple times, in lots of different places.<sup class="footnote-ref"><a href="#fn-a-footnote" id="fnref-a-footnote-3" data-footnote-ref>1</a></sup></p>
<section class="footnotes" data-footnotes>
<ol>
<li id="fn-a-footnote">
<p>This footnote definition should have three backrefs. <a href="#fnref-a-footnote" class="footnote-backref" data-footnote-backref data-footnote-backref-idx="1" aria-label="Back to reference 1">↩</a> <a href="#fnref-a-footnote-2" class="footnote-backref" data-footnote-backref data-footnote-backref-idx="1-2" aria-label="Back to reference 1-2">↩<sup class="footnote-ref">2</sup></a> <a href="#fnref-a-footnote-3" class="footnote-backref" data-footnote-backref data-footnote-backref-idx="1-3" aria-label="Back to reference 1-3">↩<sup class="footnote-ref">3</sup></a></p>
</li>
</ol>
</section>
```

</details>

---

### Case 25 — Footnote reference labels are href escaped

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/gfm_049.md`](./isolated_spec_cases/gfm_049.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
Hello[^"><script>alert(1)</script>]

[^"><script>alert(1)</script>]: pwned
```

```html
<p>Hello<sup class="footnote-ref"><a href="#fn-%22%3E%3Cscript%3Ealert(1)%3C/script%3E" id="fnref-%22%3E%3Cscript%3Ealert(1)%3C/script%3E" data-footnote-ref>1</a></sup></p>
<section class="footnotes" data-footnotes>
<ol>
<li id="fn-%22%3E%3Cscript%3Ealert(1)%3C/script%3E">
<p>pwned <a href="#fnref-%22%3E%3Cscript%3Ealert(1)%3C/script%3E" class="footnote-backref" data-footnote-backref data-footnote-backref-idx="1" aria-label="Back to reference 1">↩</a></p>
</li>
</ol>
</section>
```

</details>

---

### Case 26 — Interop

~~www.google.com~~

~~http://google.com~~

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
~~www.google.com~~

~~http://google.com~~
```

```html
<p><del><a href="http://www.google.com">www.google.com</a></del></p>
<p><del><a href="http://google.com">http://google.com</a></del></p>
```

</details>

---

### Case 27 — Interop

| a | b |
| --- | --- |
| https://github.com www.github.com | http://pokemon.com |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| a | b |
| --- | --- |
| https://github.com www.github.com | http://pokemon.com |
```

```html
<table>
<thead>
<tr>
<th>a</th>
<th>b</th>
</tr>
</thead>
<tbody>
<tr>
<td><a href="https://github.com">https://github.com</a> <a href="http://www.github.com">www.github.com</a></td>
<td><a href="http://pokemon.com">http://pokemon.com</a></td>
</tr>
</tbody>
</table>
```

</details>

---

### Case 28 — Task lists

- [ ] foo
- [x] bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
- [ ] foo
- [x] bar
```

```html
<ul>
<li><input type="checkbox" disabled="" /> foo</li>
<li><input type="checkbox" checked="" disabled="" /> bar</li>
</ul>
```

</details>

---

### Case 29 — Task lists

- [x] foo
  - [ ] bar
  - [x] baz
- [ ] bim

Show a regular (non task) list to show that it has the same structure
- [@] foo
  - [@] bar
  - [@] baz
- [@] bim

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
- [x] foo
  - [ ] bar
  - [x] baz
- [ ] bim

Show a regular (non task) list to show that it has the same structure
- [@] foo
  - [@] bar
  - [@] baz
- [@] bim
```

```html
<ul>
<li><input type="checkbox" checked="" disabled="" /> foo
<ul>
<li><input type="checkbox" disabled="" /> bar</li>
<li><input type="checkbox" checked="" disabled="" /> baz</li>
</ul>
</li>
<li><input type="checkbox" disabled="" /> bim</li>
</ul>
<p>Show a regular (non task) list to show that it has the same structure</p>
<ul>
<li>[@] foo
<ul>
<li>[@] bar</li>
<li>[@] baz</li>
</ul>
</li>
<li>[@] bim</li>
</ul>
```

</details>

---

### Case 30 — Task lists

- [x] foo
    - [ ] bar
    - [x] baz
- [ ] bim

Show a regular (non task) list to show that it has the same structure
- [@] foo
    - [@] bar
    - [@] baz
- [@] bim

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
- [x] foo
    - [ ] bar
    - [x] baz
- [ ] bim

Show a regular (non task) list to show that it has the same structure
- [@] foo
    - [@] bar
    - [@] baz
- [@] bim
```

```html
<ul>
<li><input type="checkbox" checked="" disabled="" /> foo
<ul>
<li><input type="checkbox" disabled="" /> bar</li>
<li><input type="checkbox" checked="" disabled="" /> baz</li>
</ul>
</li>
<li><input type="checkbox" disabled="" /> bim</li>
</ul>
<p>Show a regular (non task) list to show that it has the same structure</p>
<ul>
<li>[@] foo
<ul>
<li>[@] bar</li>
<li>[@] baz</li>
</ul>
</li>
<li>[@] bim</li>
</ul>
```

</details>

---

## GFM Production Regressions (`cmark-gfm-regression.txt`)

### Case 1 — Regression tests

line1

line2

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
line1

line2
```

```html
<p>line1</p>
<p>line2</p>
```

</details>

---

### Case 2 — Regression tests

By taking it apart

- alternative solutions
	
Repeatedly solving
	
- how techniques

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
By taking it apart

- alternative solutions
	
Repeatedly solving
	
- how techniques
```

```html
<p>By taking it apart</p>
<ul>
<li>alternative solutions</li>
</ul>
<p>Repeatedly solving</p>
<ul>
<li>how techniques</li>
</ul>
```

</details>

---

### Case 3 — Regression tests

<h1>lorem</h1>

<h2>lorem</h2>

<h3>lorem</h3>

<h4>lorem</h4>

<h5>lorem</h5>

<h6>lorem</h6>

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
<h1>lorem</h1>

<h2>lorem</h2>

<h3>lorem</h3>

<h4>lorem</h4>

<h5>lorem</h5>

<h6>lorem</h6>
```

```html
<h1>lorem</h1>
<h2>lorem</h2>
<h3>lorem</h3>
<h4>lorem</h4>
<h5>lorem</h5>
<h6>lorem</h6>
```

</details>

---

### Case 4 — Regression tests

hi
--	

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
hi
--	
```

```html
<h2>hi</h2>
```

</details>

---

### Case 5 — Regression tests

a***b* c*

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
a***b* c*
```

```html
<p>a*<em><em>b</em> c</em></p>
```

</details>

---

### Case 6 — Regression tests

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/gfm_060.md`](./isolated_spec_cases/gfm_060.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[a]

[a]: <te<st>
```

```html
<p>[a]</p>
<p>[a]: &lt;te<st></p>
```

</details>

---

### Case 7 — Regression tests

[a](te\ st)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[a](te\ st)
```

```html
<p>[a](te\ st)</p>
```

</details>

---

### Case 8 — Regression tests `strikethrough`

~~**_`this`_**~~  
~~***`this`***~~  
~~___`this`___~~

**_`this`_**  
***`this`***  
___`this`___

~~**_this_**~~  
~~***this***~~  
~~___this___~~

**_this_**  
***this***  
___this___

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
~~**_`this`_**~~  
~~***`this`***~~  
~~___`this`___~~

**_`this`_**  
***`this`***  
___`this`___

~~**_this_**~~  
~~***this***~~  
~~___this___~~

**_this_**  
***this***  
___this___
```

```html
<p><del><strong><em><code>this</code></em></strong></del><br />
<del><em><strong><code>this</code></strong></em></del><br />
<del><em><strong><code>this</code></strong></em></del></p>
<p><strong><em><code>this</code></em></strong><br />
<em><strong><code>this</code></strong></em><br />
<em><strong><code>this</code></strong></em></p>
<p><del><strong><em>this</em></strong></del><br />
<del><em><strong>this</strong></em></del><br />
<del><em><strong>this</strong></em></del></p>
<p><strong><em>this</em></strong><br />
<em><strong>this</strong></em><br />
<em><strong>this</strong></em></p>
```

</details>

---

### Case 9 — Regression tests

City:
<span itemprop="contentLocation" itemscope itemtype="https://schema.org/City">
  <meta itemprop="name" content="Springfield">
</span>

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
City:
<span itemprop="contentLocation" itemscope itemtype="https://schema.org/City">
  <meta itemprop="name" content="Springfield">
</span>
```

```html
<p>City:
<span itemprop="contentLocation" itemscope itemtype="https://schema.org/City">
<meta itemprop="name" content="Springfield">
</span></p>
```

</details>

---

### Case 10 — Regression tests `strikethrough`

~Hi~ Hello, world!

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
~Hi~ Hello, world!
```

```html
<p><del>Hi</del> Hello, world!</p>
```

</details>

---

### Case 11 — Regression tests `strikethrough`

This ~text~ ~~is~~ ~~~curious~~~.

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
This ~text~ ~~is~~ ~~~curious~~~.
```

```html
<p>This <del>text</del> <del>is</del> ~~~curious~~~.</p>
```

</details>

---

### Case 12 — Regression tests

[x](http://members.aon.at/~nkehrer/ibm_5110/emu5110.html)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[x](http://members.aon.at/~nkehrer/ibm_5110/emu5110.html)
```

```html
<p><a href="http://members.aon.at/~nkehrer/ibm_5110/emu5110.html">x</a></p>
```

</details>

---

### Case 13 — Regression tests `table footnotes`

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/gfm_067.md`](./isolated_spec_cases/gfm_067.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
A footnote in a paragraph[^1]

| Column1   | Column2 |
| --------- | ------- |
| foot [^1] | note    |

[^1]: a footnote
```

```html
<p>A footnote in a paragraph<sup class="footnote-ref"><a href="#fn-1" id="fnref-1" data-footnote-ref>1</a></sup></p>
<table>
<thead>
<tr>
<th>Column1</th>
<th>Column2</th>
</tr>
</thead>
<tbody>
<tr>
<td>foot <sup class="footnote-ref"><a href="#fn-1" id="fnref-1-2" data-footnote-ref>1</a></sup></td>
<td>note</td>
</tr>
</tbody>
</table>
<section class="footnotes" data-footnotes>
<ol>
<li id="fn-1">
<p>a footnote <a href="#fnref-1" class="footnote-backref" data-footnote-backref data-footnote-backref-idx="1" aria-label="Back to reference 1">↩</a> <a href="#fnref-1-2" class="footnote-backref" data-footnote-backref data-footnote-backref-idx="1-2" aria-label="Back to reference 1-2">↩<sup class="footnote-ref">2</sup></a></p>
</li>
</ol>
</section>
```

</details>

---

### Case 14 — Regression tests

City:
<span itemprop="contentLocation" itemscope itemtype="https://schema.org/City">
  <meta itemprop="name" content="Springfield">
</span>

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
City:
<span itemprop="contentLocation" itemscope itemtype="https://schema.org/City">
  <meta itemprop="name" content="Springfield">
</span>
```

```html
<p>City:
<span itemprop="contentLocation" itemscope itemtype="https://schema.org/City">
<meta itemprop="name" content="Springfield">
</span></p>
```

</details>

---

### Case 15 — Regression tests

[a](\ b)

[a](<<b)

[a](<b
)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[a](\ b)

[a](<<b)

[a](<b
)
```

```html
<p>[a](\ b)</p>
<p>[a](&lt;&lt;b)</p>
<p>[a](&lt;b
)</p>
```

</details>

---

### Case 16 — Regression tests

[link](url ((title))

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[link](url ((title))
```

```html
<p>[link](url ((title))</p>
```

</details>

---

### Case 17 — Regression tests

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/gfm_071.md`](./isolated_spec_cases/gfm_071.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
</script>

</pre>

</style>
```

```html
</script>
</pre>
</style>
```

</details>

---

### Case 18 — Regression tests

[a](<b) c>

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[a](<b) c>
```

```html
<p>[a](&lt;b) c&gt;</p>
```

</details>

---

### Case 19 — Regression tests `table`

|
-|

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
|
-|
```

```html
<p>|
-|</p>
```

</details>

---

### Case 20 — Regression tests `footnotes`

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/gfm_074.md`](./isolated_spec_cases/gfm_074.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
This is some text. It has a citation.[^citation]

[^another-citation]: My second citation.

[^citation]: This is a long winded parapgraph that also has another citation.[^another-citation]
```

```html
<p>This is some text. It has a citation.<sup class="footnote-ref"><a href="#fn-citation" id="fnref-citation" data-footnote-ref>1</a></sup></p>
<section class="footnotes" data-footnotes>
<ol>
<li id="fn-citation">
<p>This is a long winded parapgraph that also has another citation.<sup class="footnote-ref"><a href="#fn-another-citation" id="fnref-another-citation" data-footnote-ref>2</a></sup> <a href="#fnref-citation" class="footnote-backref" data-footnote-backref data-footnote-backref-idx="1" aria-label="Back to reference 1">↩</a></p>
</li>
<li id="fn-another-citation">
<p>My second citation. <a href="#fnref-another-citation" class="footnote-backref" data-footnote-backref data-footnote-backref-idx="2" aria-label="Back to reference 2">↩</a></p>
</li>
</ol>
</section>
```

</details>

---

### Case 21 — Regression tests `footnotes`

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/gfm_075.md`](./isolated_spec_cases/gfm_075.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
This is some text. It has two footnotes references, side-by-side without any spaces,[^footnote1][^footnote2] which are definitely not link references.

[^footnote1]: Hello.

[^footnote2]: Goodbye.
```

```html
<p>This is some text. It has two footnotes references, side-by-side without any spaces,<sup class="footnote-ref"><a href="#fn-footnote1" id="fnref-footnote1" data-footnote-ref>1</a></sup><sup class="footnote-ref"><a href="#fn-footnote2" id="fnref-footnote2" data-footnote-ref>2</a></sup> which are definitely not link references.</p>
<section class="footnotes" data-footnotes>
<ol>
<li id="fn-footnote1">
<p>Hello. <a href="#fnref-footnote1" class="footnote-backref" data-footnote-backref data-footnote-backref-idx="1" aria-label="Back to reference 1">↩</a></p>
</li>
<li id="fn-footnote2">
<p>Goodbye. <a href="#fnref-footnote2" class="footnote-backref" data-footnote-backref data-footnote-backref-idx="2" aria-label="Back to reference 2">↩</a></p>
</li>
</ol>
</section>
```

</details>

---

### Case 22 — Regression tests `footnotes autolink`

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/gfm_076.md`](./isolated_spec_cases/gfm_076.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
This is some text. Sometimes the autolinker splits up text into multiple nodes, hoping it will find a hyperlink, so this text has a footnote whose reference label begins with a `w`.[^widely-cited]

It has another footnote that contains many different characters (the autolinker was also breaking on `_`).[^sphinx-of-black-quartz_judge-my-vow-0123456789]

[^sphinx-of-black-quartz_judge-my-vow-0123456789]: so does this.

[^widely-cited]: this renders properly.
```

```html
<p>This is some text. Sometimes the autolinker splits up text into multiple nodes, hoping it will find a hyperlink, so this text has a footnote whose reference label begins with a <code>w</code>.<sup class="footnote-ref"><a href="#fn-widely-cited" id="fnref-widely-cited" data-footnote-ref>1</a></sup></p>
<p>It has another footnote that contains many different characters (the autolinker was also breaking on <code>_</code>).<sup class="footnote-ref"><a href="#fn-sphinx-of-black-quartz_judge-my-vow-0123456789" id="fnref-sphinx-of-black-quartz_judge-my-vow-0123456789" data-footnote-ref>2</a></sup></p>
<section class="footnotes" data-footnotes>
<ol>
<li id="fn-widely-cited">
<p>this renders properly. <a href="#fnref-widely-cited" class="footnote-backref" data-footnote-backref data-footnote-backref-idx="1" aria-label="Back to reference 1">↩</a></p>
</li>
<li id="fn-sphinx-of-black-quartz_judge-my-vow-0123456789">
<p>so does this. <a href="#fnref-sphinx-of-black-quartz_judge-my-vow-0123456789" class="footnote-backref" data-footnote-backref data-footnote-backref-idx="2" aria-label="Back to reference 2">↩</a></p>
</li>
</ol>
</section>
```

</details>

---

### Case 23 — Regression tests `footnotes autolink strikethrough table`

|Tot.....[^_a_]|

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
|Tot.....[^_a_]|
```

```html
<p>|Tot.....[^_a_]|</p>
```

</details>

---

### Case 24 — Regression tests `footnotes autolink strikethrough table`

[^~~is~~1]

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[^~~is~~1]
```

```html
<p>[^~~is~~1]</p>
```

</details>

---

### Case 25 — Regression tests `footnotes autolink strikethrough table`

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/gfm_079.md`](./isolated_spec_cases/gfm_079.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
Hello world


[^a]:[^b]:
```

```html
<p>Hello world</p>
```

</details>

---

### Case 26 — Regression tests

*text* [link](#section)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
*text* [link](#section)
```

```html
<p><em>text</em> <a href="#section">link</a></p>
```

</details>

---
