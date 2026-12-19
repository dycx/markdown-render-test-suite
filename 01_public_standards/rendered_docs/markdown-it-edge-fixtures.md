# markdown-it Official Edge-Case Fixtures

> 自动转换自 `markdown-it/markdown-it` 的 `test/fixtures/markdown-it/` 用例集。

## Tables (38 cases)

### Tables #1: Simple:

| Heading 1 | Heading 2
| --------- | ---------
| Cell 1    | Cell 2
| Cell 3    | Cell 4

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| Heading 1 | Heading 2
| --------- | ---------
| Cell 1    | Cell 2
| Cell 3    | Cell 4
```

```html
<table>
<thead>
<tr>
<th>Heading 1</th>
<th>Heading 2</th>
</tr>
</thead>
<tbody>
<tr>
<td>Cell 1</td>
<td>Cell 2</td>
</tr>
<tr>
<td>Cell 3</td>
<td>Cell 4</td>
</tr>
</tbody>
</table>
```

</details>

---

### Tables #2: Column alignment:

| Header 1 | Header 2 | Header 3 | Header 4 |
| :------: | -------: | :------- | -------- |
| Cell 1   | Cell 2   | Cell 3   | Cell 4   |
| Cell 5   | Cell 6   | Cell 7   | Cell 8   |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| Header 1 | Header 2 | Header 3 | Header 4 |
| :------: | -------: | :------- | -------- |
| Cell 1   | Cell 2   | Cell 3   | Cell 4   |
| Cell 5   | Cell 6   | Cell 7   | Cell 8   |
```

```html
<table>
<thead>
<tr>
<th style="text-align:center">Header 1</th>
<th style="text-align:right">Header 2</th>
<th style="text-align:left">Header 3</th>
<th>Header 4</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align:center">Cell 1</td>
<td style="text-align:right">Cell 2</td>
<td style="text-align:left">Cell 3</td>
<td>Cell 4</td>
</tr>
<tr>
<td style="text-align:center">Cell 5</td>
<td style="text-align:right">Cell 6</td>
<td style="text-align:left">Cell 7</td>
<td>Cell 8</td>
</tr>
</tbody>
</table>
```

</details>

---

### Tables #3: Nested emphases:

Header 1|Header 2|Header 3|Header 4
:-------|:------:|-------:|--------
Cell 1  |Cell 2  |Cell 3  |Cell 4
*Cell 5*|Cell 6  |Cell 7  |Cell 8

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
Header 1|Header 2|Header 3|Header 4
:-------|:------:|-------:|--------
Cell 1  |Cell 2  |Cell 3  |Cell 4
*Cell 5*|Cell 6  |Cell 7  |Cell 8
```

```html
<table>
<thead>
<tr>
<th style="text-align:left">Header 1</th>
<th style="text-align:center">Header 2</th>
<th style="text-align:right">Header 3</th>
<th>Header 4</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align:left">Cell 1</td>
<td style="text-align:center">Cell 2</td>
<td style="text-align:right">Cell 3</td>
<td>Cell 4</td>
</tr>
<tr>
<td style="text-align:left"><em>Cell 5</em></td>
<td style="text-align:center">Cell 6</td>
<td style="text-align:right">Cell 7</td>
<td>Cell 8</td>
</tr>
</tbody>
</table>
```

</details>

---

### Tables #4: Nested tables inside blockquotes:

> foo|foo
> ---|---
> bar|bar
baz|baz

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
> foo|foo
> ---|---
> bar|bar
baz|baz
```

```html
<blockquote>
<table>
<thead>
<tr>
<th>foo</th>
<th>foo</th>
</tr>
</thead>
<tbody>
<tr>
<td>bar</td>
<td>bar</td>
</tr>
</tbody>
</table>
</blockquote>
<p>baz|baz</p>
```

</details>

---

### Tables #5: Minimal one-column:

| foo
|----
| test2

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| foo
|----
| test2
```

```html
<table>
<thead>
<tr>
<th>foo</th>
</tr>
</thead>
<tbody>
<tr>
<td>test2</td>
</tr>
</tbody>
</table>
```

</details>

---

### Tables #6: This is parsed as one big table:

-   foo|foo
---|---
bar|bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
-   foo|foo
---|---
bar|bar
```

```html
<table>
<thead>
<tr>
<th>-   foo</th>
<th>foo</th>
</tr>
</thead>
<tbody>
<tr>
<td>bar</td>
<td>bar</td>
</tr>
</tbody>
</table>
```

</details>

---

### Tables #7: Second line should not contain symbols except "-", ":", "|" and " ":

foo|foo
-----|-----s
bar|bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
foo|foo
-----|-----s
bar|bar
```

```html
<p>foo|foo
-----|-----s
bar|bar</p>
```

</details>

---

### Tables #8: Second line should contain "|" symbol:

foo|foo
-----:-----
bar|bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
foo|foo
-----:-----
bar|bar
```

```html
<p>foo|foo
-----:-----
bar|bar</p>
```

</details>

---

### Tables #9: Second line should not have empty columns in the middle:

foo|foo
-----||-----
bar|bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
foo|foo
-----||-----
bar|bar
```

```html
<p>foo|foo
-----||-----
bar|bar</p>
```

</details>

---

### Tables #10: Wrong alignment symbol position:

foo|foo
-----|-::-
bar|bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
foo|foo
-----|-::-
bar|bar
```

```html
<p>foo|foo
-----|-::-
bar|bar</p>
```

</details>

---

### Tables #11: Title line should contain "|" symbol:

foo
-----|-----
bar|bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
foo
-----|-----
bar|bar
```

```html
<p>foo
-----|-----
bar|bar</p>
```

</details>

---

### Tables #12: Allow tabs as a separator on 2nd line

|	foo	|	bar	|
|	---	|	---	|
|	baz	|	quux	|

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
|	foo	|	bar	|
|	---	|	---	|
|	baz	|	quux	|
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
<td>quux</td>
</tr>
</tbody>
</table>
```

</details>

---

### Tables #13: Should terminate paragraph:

paragraph
foo|foo
---|---
bar|bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
paragraph
foo|foo
---|---
bar|bar
```

```html
<p>paragraph</p>
<table>
<thead>
<tr>
<th>foo</th>
<th>foo</th>
</tr>
</thead>
<tbody>
<tr>
<td>bar</td>
<td>bar</td>
</tr>
</tbody>
</table>
```

</details>

---

### Tables #14: Another complicated backticks case

| Heading 1 | Heading 2
| --------- | ---------
| Cell 1 | Cell 2
| \\\`|\\\`

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| Heading 1 | Heading 2
| --------- | ---------
| Cell 1 | Cell 2
| \\\`|\\\`
```

```html
<table>
<thead>
<tr>
<th>Heading 1</th>
<th>Heading 2</th>
</tr>
</thead>
<tbody>
<tr>
<td>Cell 1</td>
<td>Cell 2</td>
</tr>
<tr>
<td>\`</td>
<td>\`</td>
</tr>
</tbody>
</table>
```

</details>

---

### Tables #15: `\` in tables should not count as escaped backtick

# | 1 | 2
--|--|--
x | `\` | `x`

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
# | 1 | 2
--|--|--
x | `\` | `x`
```

```html
<table>
<thead>
<tr>
<th>#</th>
<th>1</th>
<th>2</th>
</tr>
</thead>
<tbody>
<tr>
<td>x</td>
<td><code>\</code></td>
<td><code>x</code></td>
</tr>
</tbody>
</table>
```

</details>

---

### Tables #16: Tables should handle escaped backticks

# | 1 | 2
--|--|--
x | \`\` | `x`

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
# | 1 | 2
--|--|--
x | \`\` | `x`
```

```html
<table>
<thead>
<tr>
<th>#</th>
<th>1</th>
<th>2</th>
</tr>
</thead>
<tbody>
<tr>
<td>x</td>
<td>``</td>
<td><code>x</code></td>
</tr>
</tbody>
</table>
```

</details>

---

### Tables #17: An amount of rows might be different across the table (issue #171):

| 1 | 2 |
| :-----: |  :-----: |
| 3 | 4 | 5 | 6 |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| 1 | 2 |
| :-----: |  :-----: |
| 3 | 4 | 5 | 6 |
```

```html
<table>
<thead>
<tr>
<th style="text-align:center">1</th>
<th style="text-align:center">2</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align:center">3</td>
<td style="text-align:center">4</td>
</tr>
</tbody>
</table>
```

</details>

---

### Tables #18: An amount of rows might be different across the table #2:

| 1 | 2 | 3 | 4 |
| :-----: |  :-----: |  :-----: |  :-----: |
| 5 | 6 |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| 1 | 2 | 3 | 4 |
| :-----: |  :-----: |  :-----: |  :-----: |
| 5 | 6 |
```

```html
<table>
<thead>
<tr>
<th style="text-align:center">1</th>
<th style="text-align:center">2</th>
<th style="text-align:center">3</th>
<th style="text-align:center">4</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align:center">5</td>
<td style="text-align:center">6</td>
<td style="text-align:center"></td>
<td style="text-align:center"></td>
</tr>
</tbody>
</table>
```

</details>

---

### Tables #19: Allow one-column tables (issue #171):

| foo |
:-----:
| bar |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| foo |
:-----:
| bar |
```

```html
<table>
<thead>
<tr>
<th style="text-align:center">foo</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align:center">bar</td>
</tr>
</tbody>
</table>
```

</details>

---

### Tables #20: Allow indented tables (issue #325):

  | Col1a | Col2a |
  | ----- | ----- |
  | Col1b | Col2b |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
  | Col1a | Col2a |
  | ----- | ----- |
  | Col1b | Col2b |
```

```html
<table>
<thead>
<tr>
<th>Col1a</th>
<th>Col2a</th>
</tr>
</thead>
<tbody>
<tr>
<td>Col1b</td>
<td>Col2b</td>
</tr>
</tbody>
</table>
```

</details>

---

### Tables #21: Tables should not be indented more than 4 spaces (1st line):

    | Col1a | Col2a |
  | ----- | ----- |
  | Col1b | Col2b |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
    | Col1a | Col2a |
  | ----- | ----- |
  | Col1b | Col2b |
```

```html
<pre><code>| Col1a | Col2a |
</code></pre>
<p>| ----- | ----- |
| Col1b | Col2b |</p>
```

</details>

---

### Tables #22: Tables should not be indented more than 4 spaces (2nd line):

  | Col1a | Col2a |
    | ----- | ----- |
  | Col1b | Col2b |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
  | Col1a | Col2a |
    | ----- | ----- |
  | Col1b | Col2b |
```

```html
<p>| Col1a | Col2a |
| ----- | ----- |
| Col1b | Col2b |</p>
```

</details>

---

### Tables #23: Tables should not be indented more than 4 spaces (3rd line):

  | Col1a | Col2a |
  | ----- | ----- |
    | Col1b | Col2b |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
  | Col1a | Col2a |
  | ----- | ----- |
    | Col1b | Col2b |
```

```html
<table>
<thead>
<tr>
<th>Col1a</th>
<th>Col2a</th>
</tr>
</thead>
</table>
<pre><code>| Col1b | Col2b |
</code></pre>
```

</details>

---

### Tables #24: Allow tables with empty body:

  | Col1a | Col2a |
  | ----- | ----- |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
  | Col1a | Col2a |
  | ----- | ----- |
```

```html
<table>
<thead>
<tr>
<th>Col1a</th>
<th>Col2a</th>
</tr>
</thead>
</table>
```

</details>

---

### Tables #25: Align row should be at least as large as any actual rows:

Col1a | Col1b | Col1c
----- | -----
Col2a | Col2b | Col2c

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
Col1a | Col1b | Col1c
----- | -----
Col2a | Col2b | Col2c
```

```html
<p>Col1a | Col1b | Col1c
----- | -----
Col2a | Col2b | Col2c</p>
```

</details>

---

### Tables #26: Escaped pipes inside backticks don't split cells:

| Heading 1 | Heading 2
| --------- | ---------
| Cell 1 | Cell 2
| `Cell 3\|` | Cell 4

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| Heading 1 | Heading 2
| --------- | ---------
| Cell 1 | Cell 2
| `Cell 3\|` | Cell 4
```

```html
<table>
<thead>
<tr>
<th>Heading 1</th>
<th>Heading 2</th>
</tr>
</thead>
<tbody>
<tr>
<td>Cell 1</td>
<td>Cell 2</td>
</tr>
<tr>
<td><code>Cell 3|</code></td>
<td>Cell 4</td>
</tr>
</tbody>
</table>
```

</details>

---

### Tables #27: Escape before escaped Pipes inside backticks don't split cells:

| Heading 1 | Heading 2
| --------- | ---------
| Cell 1 | Cell 2
| `Cell 3\\|` | Cell 4

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
| Heading 1 | Heading 2
| --------- | ---------
| Cell 1 | Cell 2
| `Cell 3\\|` | Cell 4
```

```html
<table>
<thead>
<tr>
<th>Heading 1</th>
<th>Heading 2</th>
</tr>
</thead>
<tbody>
<tr>
<td>Cell 1</td>
<td>Cell 2</td>
</tr>
<tr>
<td><code>Cell 3\|</code></td>
<td>Cell 4</td>
</tr>
</tbody>
</table>
```

</details>

---

### Tables #28: Regression test for #721, table in a list indented with tabs:

- Level 1

	- Level 2

		| Column 1 | Column 2 |
		| -------- | -------- |
		| abcdefgh | ijklmnop |

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
- Level 1

	- Level 2

		| Column 1 | Column 2 |
		| -------- | -------- |
		| abcdefgh | ijklmnop |
```

```html
<ul>
<li>
<p>Level 1</p>
<ul>
<li>
<p>Level 2</p>
<table>
<thead>
<tr>
<th>Column 1</th>
<th>Column 2</th>
</tr>
</thead>
<tbody>
<tr>
<td>abcdefgh</td>
<td>ijklmnop</td>
</tr>
</tbody>
</table>
</li>
</ul>
</li>
</ul>
```

</details>

---

### Tables #29: Table without any columns is not a table, #724

|
|
|

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
|
|
|
```

```html
<p>|
|
|</p>
```

</details>

---

### Tables #30: GFM 4.10 Tables (extension), Example 198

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

### Tables #31: GFM 4.10 Tables (extension), Example 199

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
<th style="text-align:center">abc</th>
<th style="text-align:right">defghi</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align:center">bar</td>
<td style="text-align:right">baz</td>
</tr>
</tbody>
</table>
```

</details>

---

### Tables #32: GFM 4.10 Tables (extension), Example 200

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

### Tables #33: GFM 4.10 Tables (extension), Example 201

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

### Tables #34: GFM 4.10 Tables (extension), Example 202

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

### Tables #35: GFM 4.10 Tables (extension), Example 203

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
| — |
| bar |</p>
```

</details>

---

### Tables #36: GFM 4.10 Tables (extension), Example 204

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

### Tables #37: GFM 4.10 Tables (extension), Example 205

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

### Tables #38: A list takes precedence in case of ambiguity

a | b
- | -
1 | 2

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
a | b
- | -
1 | 2
```

```html
<p>a | b</p>
<ul>
<li>| -
1 | 2</li>
</ul>
```

</details>

---

## Strikethrough (15 cases)

### Strikethrough #1: Line 1

~~Strikeout~~

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
~~Strikeout~~
```

```html
<p><s>Strikeout</s></p>
```

</details>

---

### Strikethrough #2: Line 7

x ~~~~foo~~ bar~~

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
x ~~~~foo~~ bar~~
```

```html
<p>x <s><s>foo</s> bar</s></p>
```

</details>

---

### Strikethrough #3: Line 13

x ~~foo ~~bar~~~~

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
x ~~foo ~~bar~~~~
```

```html
<p>x <s>foo <s>bar</s></s></p>
```

</details>

---

### Strikethrough #4: Line 19

x ~~~~foo~~~~

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
x ~~~~foo~~~~
```

```html
<p>x <s><s>foo</s></s></p>
```

</details>

---

### Strikethrough #5: Line 25

x ~~a ~~foo~~~~~~~~~~~bar~~ b~~

x ~~a ~~foo~~~~~~~~~~~~bar~~ b~~

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
x ~~a ~~foo~~~~~~~~~~~bar~~ b~~

x ~~a ~~foo~~~~~~~~~~~~bar~~ b~~
```

```html
<p>x <s>a <s>foo</s></s>~~~<s><s>bar</s> b</s></p>
<p>x <s>a <s>foo</s></s>~~~~<s><s>bar</s> b</s></p>
```

</details>

---

### Strikethrough #6: Strikeouts have the same priority as emphases:

**~~test**~~

~~**test~~**

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
**~~test**~~

~~**test~~**
```

```html
<p><strong>~~test</strong>~~</p>
<p><s>**test</s>**</p>
```

</details>

---

### Strikethrough #7: Strikeouts have the same priority as emphases with respect to links:

[~~link]()~~

~~[link~~]()

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[~~link]()~~

~~[link~~]()
```

```html
<p><a href="">~~link</a>~~</p>
<p>~~<a href="">link~~</a></p>
```

</details>

---

### Strikethrough #8: Strikeouts have the same priority as emphases with respect to backticks:

~~`code~~`

`~~code`~~

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
~~`code~~`

`~~code`~~
```

```html
<p>~~<code>code~~</code></p>
<p><code>~~code</code>~~</p>
```

</details>

---

### Strikethrough #9: Nested strikeouts:

~~foo ~~bar~~ baz~~

~~f **o ~~o b~~ a** r~~

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
~~foo ~~bar~~ baz~~

~~f **o ~~o b~~ a** r~~
```

```html
<p><s>foo <s>bar</s> baz</s></p>
<p><s>f <strong>o <s>o b</s> a</strong> r</s></p>
```

</details>

---

### Strikethrough #10: Should not have a whitespace between text and "~~":

foo ~~ bar ~~ baz

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
foo ~~ bar ~~ baz
```

```html
<p>foo ~~ bar ~~ baz</p>
```

</details>

---

### Strikethrough #11: Should parse strikethrough within link tags:

[~~foo~~]()

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[~~foo~~]()
```

```html
<p><a href=""><s>foo</s></a></p>
```

</details>

---

### Strikethrough #12: Newline should be considered a whitespace:

~~test
~~

~~
test~~

~~
test
~~

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
~~test
~~

~~
test~~

~~
test
~~
```

```html
<p>~~test
~~</p>
<p>~~
test~~</p>
<p>~~
test
~~</p>
```

</details>

---

### Strikethrough #13: From CommonMark test suite, replacing `**` with our marker:

a~~"foo"~~

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
a~~"foo"~~
```

```html
<p>a~~“foo”~~</p>
```

</details>

---

### Strikethrough #14: Coverage: single tilde

~a~

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
~a~
```

```html
<p>~a~</p>
```

</details>

---

### Strikethrough #15: Regression test for #742:

-~~~~;~~~~~~

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
-~~~~;~~~~~~
```

```html
<p>-<s><s>;</s></s>~~</p>
```

</details>

---

## CommonMark Extras (75 cases)

### CommonMark Extras #1: Issue commonmark/cmark#383:

*****Hello*world****

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
*****Hello*world****
```

```html
<p>**<em><strong>Hello<em>world</em></strong></em></p>
```

</details>

---

### CommonMark Extras #2: Issue #246.  Double escaping in ALT

![&](#)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
![&](#)
```

```html
<p><img src="#" alt="&amp;"></p>
```

</details>

---

### CommonMark Extras #3: Strip markdown in ALT tags

![*strip* [markdown __in__ alt](#)](#)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
![*strip* [markdown __in__ alt](#)](#)
```

```html
<p><img src="#" alt="strip markdown in alt"></p>
```

</details>

---

### CommonMark Extras #4: Issue #55:

![test]

![test](foo bar)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
![test]

![test](foo bar)
```

```html
<p>![test]</p>
<p>![test](foo bar)</p>
```

</details>

---

### CommonMark Extras #5: Reference labels: 'i̇θωkå'.toUpperCase() is 'İΘΩKÅ', but these should still be equivalent

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/mdit_058.md`](./isolated_spec_cases/mdit_058.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[İϴΩKÅ]

[i̇θωkå]: /url
```

```html
<p><a href="/url">İϴΩKÅ</a></p>
```

</details>

---

### CommonMark Extras #6: Reference labels: support ligatures (equivalent according to unicode case folding)

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/mdit_059.md`](./isolated_spec_cases/mdit_059.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[ﬀﬁﬂ]

[fffifl]: /url
```

```html
<p><a href="/url">ﬀﬁﬂ</a></p>
```

</details>

---

### CommonMark Extras #7: Reference can be interrupted by other rules

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/mdit_060.md`](./isolated_spec_cases/mdit_060.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[foo]: /url 'title
 - - -
'

[foo]
```

```html
<p>[foo]: /url 'title</p>
<hr>
<p>’</p>
<p>[foo]</p>
```

</details>

---

### CommonMark Extras #8: Escape character in link reference title doesn't escape newlines

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/mdit_061.md`](./isolated_spec_cases/mdit_061.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[foo]: /url "
hello
\
\
\
world
"

[foo]
```

```html
<p><a href="/url" title="
hello
\
\
\
world
">foo</a></p>
```

</details>

---

### CommonMark Extras #9: Issue #35. `<` should work as punctuation

an **(:**<br>

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
an **(:**<br>
```

```html
<p>an <strong>(:</strong><br></p>
```

</details>

---

### CommonMark Extras #10: Should unescape only needed things in link destinations/titles:

[test](<\f\o\o\>\\>)

[test](foo "\\\"\b\a\r")

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[test](<\f\o\o\>\\>)

[test](foo "\\\"\b\a\r")
```

```html
<p><a href="%5Cf%5Co%5Co%3E%5C">test</a></p>
<p><a href="foo" title="\&quot;\b\a\r">test</a></p>
```

</details>

---

### CommonMark Extras #11: Not a closing tag

</ 123>

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
</ 123>
```

```html
<p>&lt;/ 123&gt;</p>
```

</details>

---

### CommonMark Extras #12: Escaping entities in links:

[](<&quot;> "&amp;&ouml;")

[](<\&quot;> "\&amp;\&ouml;")

[](<\\&quot;> "\\&quot;\\&ouml;")

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[](<&quot;> "&amp;&ouml;")

[](<\&quot;> "\&amp;\&ouml;")

[](<\\&quot;> "\\&quot;\\&ouml;")
```

```html
<p><a href="%22" title="&amp;ö"></a></p>
<p><a href="&amp;quot;" title="&amp;amp;&amp;ouml;"></a></p>
<p><a href="%5C%22" title="\&quot;\ö"></a></p>
```

</details>

---

### CommonMark Extras #13: Checking combination of replaceEntities and unescapeMd:

~~~ &amp;&bad;\&amp;\\&amp;
just a funny little fence
~~~

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
~~~ &amp;&bad;\&amp;\\&amp;
just a funny little fence
~~~
```

```html
<pre><code class="&amp;&amp;bad;&amp;amp;\&amp;">just a funny little fence
</code></pre>
```

</details>

---

### CommonMark Extras #14: Underscore between punctuation chars should be able to close emphasis.

_(hai)_.

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
_(hai)_.
```

```html
<p><em>(hai)</em>.</p>
```

</details>

---

### CommonMark Extras #15: Regression test, should not match emphasis markers in different link tags:

[*b]() [c*]()

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[*b]() [c*]()
```

```html
<p><a href="">*b</a> <a href="">c*</a></p>
```

</details>

---

### CommonMark Extras #16: Those are two separate blockquotes:

 - > foo
  > bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
 - > foo
  > bar
```

```html
<ul>
<li>
<blockquote>
<p>foo</p>
</blockquote>
</li>
</ul>
<blockquote>
<p>bar</p>
</blockquote>
```

</details>

---

### CommonMark Extras #17: Blockquote should terminate itself after paragraph continuation

- list
    > blockquote
blockquote continuation
    - next list item

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
- list
    > blockquote
blockquote continuation
    - next list item
```

```html
<ul>
<li>list
<blockquote>
<p>blockquote
blockquote continuation</p>
</blockquote>
<ul>
<li>next list item</li>
</ul>
</li>
</ul>
```

</details>

---

### CommonMark Extras #18: Regression test (code block + regular paragraph)

>     foo
> bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
>     foo
> bar
```

```html
<blockquote>
<pre><code>foo
</code></pre>
<p>bar</p>
</blockquote>
```

</details>

---

### CommonMark Extras #19: Regression test (tabs in lists, #830)

1. asd
    2. asd

---

1. asd
	2. asd

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
1. asd
    2. asd

---

1. asd
	2. asd
```

```html
<ol>
<li>asd
2. asd</li>
</ol>
<hr>
<ol>
<li>asd
2. asd</li>
</ol>
```

</details>

---

### CommonMark Extras #20: Blockquotes inside indented lists should terminate correctly

   - a
     > b
     ```
     c
     ```
   - d

<details>
<summary>Raw Markdown & Expected HTML</summary>

````markdown
   - a
     > b
     ```
     c
     ```
   - d
````

```html
<ul>
<li>a
<blockquote>
<p>b</p>
</blockquote>
<pre><code>c
</code></pre>
</li>
<li>d</li>
</ul>
```

</details>

---

### CommonMark Extras #21: Don't output empty class here:

```&#x20;
test
```

<details>
<summary>Raw Markdown & Expected HTML</summary>

````markdown
```&#x20;
test
```
````

```html
<pre><code>test
</code></pre>
```

</details>

---

### CommonMark Extras #22: Setext header text supports lazy continuations:

 - foo
bar
   ===

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
 - foo
bar
   ===
```

```html
<ul>
<li>
<h1>foo
bar</h1>
</li>
</ul>
```

</details>

---

### CommonMark Extras #23: But setext header underline doesn't:

 - foo
   bar
  ===

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
 - foo
   bar
  ===
```

```html
<ul>
<li>foo
bar
===</li>
</ul>
```

</details>

---

### CommonMark Extras #24: Tabs should be stripped from the beginning of the line

 foo
 bar
	baz

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
 foo
 bar
	baz
```

```html
<p>foo
bar
baz</p>
```

</details>

---

### CommonMark Extras #25: Tabs should not cause hardbreak, EOL tabs aren't stripped in commonmark 0.27

foo1	
foo2    
bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
foo1	
foo2    
bar
```

```html
<p>foo1	
foo2<br>
bar</p>
```

</details>

---

### CommonMark Extras #26: List item terminating quote should not be paragraph continuation

1. foo
   > quote
2. bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
1. foo
   > quote
2. bar
```

```html
<ol>
<li>foo
<blockquote>
<p>quote</p>
</blockquote>
</li>
<li>bar</li>
</ol>
```

</details>

---

### CommonMark Extras #27: Link destination cannot contain '<'

[](<foo<bar>)

[](<foo\<bar>)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[](<foo<bar>)

[](<foo\<bar>)
```

```html
<p>[](&lt;foo<bar>)</p>
<p><a href="foo%3Cbar"></a></p>
```

</details>

---

### CommonMark Extras #28: Link title cannot contain '(' when opened with it

[](url (xxx())

[](url (xxx\())

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[](url (xxx())

[](url (xxx\())
```

```html
<p>[](url (xxx())</p>
<p><a href="url" title="xxx("></a></p>
```

</details>

---

### CommonMark Extras #29: Escaped space is not allowed in link destination, commonmark/CommonMark#493.

[link](a\ b)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[link](a\ b)
```

```html
<p>[link](a\ b)</p>
```

</details>

---

### CommonMark Extras #30: Allow EOL in processing instructions, commonmark/commonmark.js#196.

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/mdit_083.md`](./isolated_spec_cases/mdit_083.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
a <?
?>
```

```html
<p>a <?
?></p>
```

</details>

---

### CommonMark Extras #31: Allow meta tag in an inline context, commonmark/commonmark-spec#527.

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

### CommonMark Extras #32: Coverage. Directive can terminate paragraph.

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/mdit_085.md`](./isolated_spec_cases/mdit_085.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
a
<?php
```

```html
<p>a</p>
<?php
```

</details>

---

### CommonMark Extras #33: Coverage. Nested email autolink (silent mode)

*<foo@bar.com>*

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
*<foo@bar.com>*
```

```html
<p><em><a href="mailto:foo@bar.com">foo@bar.com</a></em></p>
```

</details>

---

### CommonMark Extras #34: Coverage. Unpaired nested backtick (silent mode)

*`foo*

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
*`foo*
```

```html
<p><em>`foo</em></p>
```

</details>

---

### CommonMark Extras #35: Coverage. Should continue scanning after closing "```" despite cache

```aaa``bbb``ccc```ddd``eee``

<details>
<summary>Raw Markdown & Expected HTML</summary>

````markdown
```aaa``bbb``ccc```ddd``eee``
````

```html
<p><code>aaa``bbb``ccc</code>ddd<code>eee</code></p>
```

</details>

---

### CommonMark Extras #36: Coverage. Entities.

*&*

*&#x20;*

*&amp;*

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
*&*

*&#x20;*

*&amp;*
```

```html
<p><em>&amp;</em></p>
<p><em> </em></p>
<p><em>&amp;</em></p>
```

</details>

---

### CommonMark Extras #37: Coverage. Escape.

*\a*

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
*\a*
```

```html
<p><em>\a</em></p>
```

</details>

---

### CommonMark Extras #38: Coverage. parseLinkDestination

[foo](<
bar>)

[foo](<bar)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[foo](<
bar>)

[foo](<bar)
```

```html
<p>[foo](&lt;
bar&gt;)</p>
<p>[foo](&lt;bar)</p>
```

</details>

---

### CommonMark Extras #39: Coverage. parseLinkTitle

[foo](bar "ba)

[foo](bar "ba\
z")

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[foo](bar "ba)

[foo](bar "ba\
z")
```

```html
<p>[foo](bar &quot;ba)</p>
<p><a href="bar" title="ba\
z">foo</a></p>
```

</details>

---

### CommonMark Extras #40: Coverage. Image

![test]( x )

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
![test]( x )
```

```html
<p><img src="x" alt="test"></p>
```

</details>

---

### CommonMark Extras #41: Line 463

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/mdit_094.md`](./isolated_spec_cases/mdit_094.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
![test][foo]

[bar]: 123
```

```html
<p>![test][foo]</p>
```

</details>

---

### CommonMark Extras #42: Line 470

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/mdit_095.md`](./isolated_spec_cases/mdit_095.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
![test][[[

[bar]: 123
```

```html
<p>![test][[[</p>
```

</details>

---

### CommonMark Extras #43: Line 477

![test](

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
![test](
```

```html
<p>![test](</p>
```

</details>

---

### CommonMark Extras #44: Coverage. Link

[test](

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[test](
```

```html
<p>[test](</p>
```

</details>

---

### CommonMark Extras #45: Coverage. Reference

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/mdit_098.md`](./isolated_spec_cases/mdit_098.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[
test\
]: 123
foo
bar
```

```html
<p>foo
bar</p>
```

</details>

---

### CommonMark Extras #46: Line 503

[
test
]

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[
test
]
```

```html
<p>[
test
]</p>
```

</details>

---

### CommonMark Extras #47: Line 512

> [foo]: bar
[foo]

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
> [foo]: bar
[foo]
```

```html
<blockquote></blockquote>
<p><a href="bar">foo</a></p>
```

</details>

---

### CommonMark Extras #48: Coverage. Tabs in blockquotes.

>		test

 >		test

  >		test

> ---
>		test

 > ---
 >		test

  > ---
  >		test

>			test

 >			test

  >			test

> ---
>			test

 > ---
 >			test

  > ---
  >			test

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
>		test

 >		test

  >		test

> ---
>		test

 > ---
 >		test

  > ---
  >		test

>			test

 >			test

  >			test

> ---
>			test

 > ---
 >			test

  > ---
  >			test
```

```html
<blockquote>
<pre><code>  test
</code></pre>
</blockquote>
<blockquote>
<pre><code> test
</code></pre>
</blockquote>
<blockquote>
<pre><code>test
</code></pre>
</blockquote>
<blockquote>
<hr>
<pre><code>  test
</code></pre>
</blockquote>
<blockquote>
<hr>
<pre><code> test
</code></pre>
</blockquote>
<blockquote>
<hr>
<pre><code>test
</code></pre>
</blockquote>
<blockquote>
<pre><code>  	test
</code></pre>
</blockquote>
<blockquote>
<pre><code> 	test
</code></pre>
</blockquote>
<blockquote>
<pre><code>	test
</code></pre>
</blockquote>
<blockquote>
<hr>
<pre><code>  	test
</code></pre>
</blockquote>
<blockquote>
<hr>
<pre><code> 	test
</code></pre>
</blockquote>
<blockquote>
<hr>
<pre><code>	test
</code></pre>
</blockquote>
```

</details>

---

### CommonMark Extras #49: Coverage. Tabs in lists.

1. 	foo

	     bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
1. 	foo

	     bar
```

```html
<ol>
<li>
<p>foo</p>
<pre><code> bar
</code></pre>
</li>
</ol>
```

</details>

---

### CommonMark Extras #50: Coverage. Various tags not interrupting blockquotes because of indentation:

> foo
    - - - -

> foo
    # not a heading

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
> foo
    - - - -

> foo
    # not a heading
```

```html
<blockquote>
<p>foo
- - - -</p>
</blockquote>
<blockquote>
<p>foo
# not a heading</p>
</blockquote>
```

</details>

---

### CommonMark Extras #51: Coverage, entities with code > 10FFFF. Made this way for compatibility with commonmark.js.

&#x110000;

&#x1100000;

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
&#x110000;

&#x1100000;
```

```html
<p>�</p>
<p>&amp;#x1100000;</p>
```

</details>

---

### CommonMark Extras #52: Issue #696. Blockquotes should remember their level.

>>> foo
bar
>>> baz

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
>>> foo
bar
>>> baz
```

```html
<blockquote>
<blockquote>
<blockquote>
<p>foo
bar
baz</p>
</blockquote>
</blockquote>
</blockquote>
```

</details>

---

### CommonMark Extras #53: Issue #696. Blockquotes should stop when outdented from a list.

1. >>> foo
   bar
baz
   >>> foo
  >>> bar
   >>> baz

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
1. >>> foo
   bar
baz
   >>> foo
  >>> bar
   >>> baz
```

```html
<ol>
<li>
<blockquote>
<blockquote>
<blockquote>
<p>foo
bar
baz
foo</p>
</blockquote>
</blockquote>
</blockquote>
</li>
</ol>
<blockquote>
<blockquote>
<blockquote>
<p>bar
baz</p>
</blockquote>
</blockquote>
</blockquote>
```

</details>

---

### CommonMark Extras #54: Issue #772. Header rule should not interfere with html tags.

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/mdit_107.md`](./isolated_spec_cases/mdit_107.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
<!--
==
-->

<pre>
==
</pre>
```

```html
<!--
==
-->
<pre>
==
</pre>
```

</details>

---

### CommonMark Extras #55: Softbreak in image description

There is a newline in this image ![here
it is](https://github.com/executablebooks/)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
There is a newline in this image ![here
it is](https://github.com/executablebooks/)
```

```html
<p>There is a newline in this image <img src="https://github.com/executablebooks/" alt="here
it is"></p>
```

</details>

---

### CommonMark Extras #56: Hardbreak in image description

There is a newline in this image ![here\
it is](https://github.com/executablebooks/)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
There is a newline in this image ![here\
it is](https://github.com/executablebooks/)
```

```html
<p>There is a newline in this image <img src="https://github.com/executablebooks/" alt="here
it is"></p>
```

</details>

---

### CommonMark Extras #57: Html in image description

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/mdit_110.md`](./isolated_spec_cases/mdit_110.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
![text <textarea> text](image.png)
```

```html
<p><img src="image.png" alt="text &lt;textarea&gt; text"></p>
```

</details>

---

### CommonMark Extras #58: Code in image description (#1142)

![foo *bar* `baz` bla](image.png)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
![foo *bar* `baz` bla](image.png)
```

```html
<p><img src="image.png" alt="foo bar baz bla"></p>
```

</details>

---

### CommonMark Extras #59: https://github.com/commonmark/commonmark.js/pull/279

&parag;

&para

&para;

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
&parag;

&para

&para;
```

```html
<p>&amp;parag;</p>
<p>&amp;para</p>
<p>¶</p>
```

</details>

---

### CommonMark Extras #60: Issue #1067. Don't trim non-ASCII whitespaces

# 　U+3000　  

  　U+3000　  
=

  　U+3000　  

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
# 　U+3000　  

  　U+3000　  
=

  　U+3000　  
```

```html
<h1>　U+3000　</h1>
<h1>　U+3000　</h1>
<p>　U+3000　</p>
```

</details>

---

### CommonMark Extras #61: Issue #1071. Recognize non-BMP punctuations and symbols

a*a∇*a

a*∇a*a

a*a𝜵*a

a*𝜵a*a

a*𐬼a*a

a*a𐬼*a

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
a*a∇*a

a*∇a*a

a*a𝜵*a

a*𝜵a*a

a*𐬼a*a

a*a𐬼*a
```

```html
<p>a*a∇*a</p>
<p>a*∇a*a</p>
<p>a*a𝜵*a</p>
<p>a*𝜵a*a</p>
<p>a*𐬼a*a</p>
<p>a*a𐬼*a</p>
```

</details>

---

### CommonMark Extras #62: Issue #1144. Comment HTML block (type 2) must not end on a blank line inside a list

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/mdit_115.md`](./isolated_spec_cases/mdit_115.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
1. item

    <!--
    a

    b
    -->
    c
```

```html
<ol>
<li>
<p>item</p>
 <!--
 a

 b
 -->
<p>c</p>
</li>
</ol>
```

</details>

---

### CommonMark Extras #63: Issue #1144. Comment HTML block spanning a blank line inside a blockquote

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/mdit_116.md`](./isolated_spec_cases/mdit_116.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
> <!--
> a
>
> b
> -->
> c
```

```html
<blockquote>
<!--
a

b
-->
<p>c</p>
</blockquote>
```

</details>

---

### CommonMark Extras #64: Backslash before a space (CommonMark 0.31.2 6.1) keeps the backslash literal and does not consume the space, so two trailing spaces still form a hard line break (6.7)

a\  
b

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
a\  
b
```

```html
<p>a\<br>
b</p>
```

</details>

---

### CommonMark Extras #65: Backslash before a space inside a link destination (CommonMark 0.31.2 6.3) is a literal backslash, and the space ends the destination

[a](/url\ )

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[a](/url\ )
```

```html
<p><a href="/url%5C">a</a></p>
```

</details>

---

### CommonMark Extras #66: Backslash before a space in a link destination, followed by a title

[a](/url\ "title")

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[a](/url\ "title")
```

```html
<p><a href="/url%5C" title="title">a</a></p>
```

</details>

---

### CommonMark Extras #67: HTML block type 4 (declaration) starts with `<!` plus any ASCII letter, not only uppercase (CommonMark 4.6, start condition 4). A lowercase declaration must interrupt a paragraph.

foo
<!bar baz>

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
foo
<!bar baz>
```

```html
<p>foo</p>
<!bar baz>
```

</details>

---

### CommonMark Extras #68: An unclosed link label must not suppress a later code span, #1201. Searching for the label's closing `]` runs the inline rules as a lookahead, which must not disturb code span scanning of the rest of the line.

[foo `bar` baz`

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[foo `bar` baz`
```

```html
<p>[foo <code>bar</code> baz`</p>
```

</details>

---

### CommonMark Extras #69: The same holds for an unclosed image label, which uses the same lookahead.

![alt `code` x`

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
![alt `code` x`
```

```html
<p>![alt <code>code</code> x`</p>
```

</details>

---

### CommonMark Extras #70: A code span must not be assembled across the end of a link label. Here the only run after the opener is ``` `` ```, so the opener stays literal and the link is valid; measuring that run as a shorter one would swallow `](` into a code span.

[`](``)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[`](``)
```

```html
<p><a href="%60%60">`</a></p>
```

</details>

---

### CommonMark Extras #71: Same, with the run left outside the link entirely.

[`a](/x)``b

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[`a](/x)``b
```

```html
<p><a href="/x">`a</a>``b</p>
```

</details>

---

### CommonMark Extras #72: Code spans still bind more tightly than links, so a code span closing outside the label cancels the link (CommonMark 0.31.2 6.1).

[foo `bar](/url)` baz

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[foo `bar](/url)` baz
```

```html
<p>[foo <code>bar](/url)</code> baz</p>
```

</details>

---

### CommonMark Extras #73: No stripping when a code span is all spaces (CommonMark 0.31.2 6.1).

`   `

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
`   `
```

```html
<p><code>   </code></p>
```

</details>

---

### CommonMark Extras #74: Only spaces and tabs (not Unicode spaces) end a tag name or follow a tag in HTML block start conditions (CommonMark 0.31.2 4.6).

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/mdit_127.md`](./isolated_spec_cases/mdit_127.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
<pre x>

<div x>

<b> 
```

```html
<p>&lt;pre x&gt;</p>
<p>&lt;div x&gt;</p>
<p><b> </p>
```

</details>

---

### CommonMark Extras #75: Unicode spaces are not stripped or collapsed when matching reference labels (CommonMark 0.31.2 4.7).

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/mdit_128.md`](./isolated_spec_cases/mdit_128.md)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[foo bar]

[ foo]

[foo bar]: /url
[foo]: /url
```

```html
<p>[foo bar]</p>
<p>[ foo]</p>
```

</details>

---

## SmartQuotes (19 cases)

### SmartQuotes #1: Should parse nested quotes:

"foo 'bar' baz"

'foo 'bar' baz'

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
"foo 'bar' baz"

'foo 'bar' baz'
```

```html
<p>“foo ‘bar’ baz”</p>
<p>‘foo ‘bar’ baz’</p>
```

</details>

---

### SmartQuotes #2: Should not overlap quotes:

'foo "bar' baz"

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
'foo "bar' baz"
```

```html
<p>‘foo &quot;bar’ baz&quot;</p>
```

</details>

---

### SmartQuotes #3: Should match quotes on the same level:

"foo *bar* baz"

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
"foo *bar* baz"
```

```html
<p>“foo <em>bar</em> baz”</p>
```

</details>

---

### SmartQuotes #4: Should handle adjacent nested quotes:

'"double in single"'

"'single in double'"

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
'"double in single"'

"'single in double'"
```

```html
<p>‘“double in single”’</p>
<p>“‘single in double’”</p>
```

</details>

---

### SmartQuotes #5: Should not match quotes on different levels:

*"foo* bar"

"foo *bar"*

*"foo* bar *baz"*

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
*"foo* bar"

"foo *bar"*

*"foo* bar *baz"*
```

```html
<p><em>&quot;foo</em> bar&quot;</p>
<p>&quot;foo <em>bar&quot;</em></p>
<p><em>&quot;foo</em> bar <em>baz&quot;</em></p>
```

</details>

---

### SmartQuotes #6: Smartquotes should not overlap with other tags:

*foo "bar* *baz" quux*

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
*foo "bar* *baz" quux*
```

```html
<p><em>foo &quot;bar</em> <em>baz&quot; quux</em></p>
```

</details>

---

### SmartQuotes #7: Should try and find matching quote in this case:

"foo "bar 'baz"

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
"foo "bar 'baz"
```

```html
<p>&quot;foo “bar 'baz”</p>
```

</details>

---

### SmartQuotes #8: Should not touch 'inches' in quotes:

"Monitor 21"" and "Monitor""

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
"Monitor 21"" and "Monitor""
```

```html
<p>“Monitor 21&quot;” and “Monitor”&quot;</p>
```

</details>

---

### SmartQuotes #9: Should render an apostrophe as a rsquo:

This isn't and can't be the best approach to implement this...

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
This isn't and can't be the best approach to implement this...
```

```html
<p>This isn’t and can’t be the best approach to implement this…</p>
```

</details>

---

### SmartQuotes #10: Apostrophe could end the word, that's why original smartypants replaces all of them as rsquo:

users' stuff

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
users' stuff
```

```html
<p>users’ stuff</p>
```

</details>

---

### SmartQuotes #11: Quotes between punctuation chars:

"(hai)".

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
"(hai)".
```

```html
<p>“(hai)”.</p>
```

</details>

---

### SmartQuotes #12: Quotes at the start/end of the tokens:

"*foo* bar"

"foo *bar*"

"*foo bar*"

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
"*foo* bar"

"foo *bar*"

"*foo bar*"
```

```html
<p>“<em>foo</em> bar”</p>
<p>“foo <em>bar</em>”</p>
<p>“<em>foo bar</em>”</p>
```

</details>

---

### SmartQuotes #13: Should treat softbreak as a space:

"this"
and "that".

"this" and
"that".

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
"this"
and "that".

"this" and
"that".
```

```html
<p>“this”
and “that”.</p>
<p>“this” and
“that”.</p>
```

</details>

---

### SmartQuotes #14: Should treat hardbreak as a space:

"this"\
and "that".

"this" and\
"that".

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
"this"\
and "that".

"this" and\
"that".
```

```html
<p>“this”<br>
and “that”.</p>
<p>“this” and<br>
“that”.</p>
```

</details>

---

### SmartQuotes #15: Should allow quotes adjacent to other punctuation characters, #643:

The dog---"'man's' best friend"

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
The dog---"'man's' best friend"
```

```html
<p>The dog—“‘man’s’ best friend”</p>
```

</details>

---

### SmartQuotes #16: Should parse quotes adjacent to code block, #677:

"test `code`"

"`code` test"

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
"test `code`"

"`code` test"
```

```html
<p>“test <code>code</code>”</p>
<p>“<code>code</code> test”</p>
```

</details>

---

### SmartQuotes #17: Should parse quotes adjacent to inline html, #677:

"test <br>"

"<br> test"

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
"test <br>"

"<br> test"
```

```html
<p>“test <br>”</p>
<p>“<br> test”</p>
```

</details>

---

### SmartQuotes #18: Should be escapable:

"foo"

\"foo"

"foo\"

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
"foo"

\"foo"

"foo\"
```

```html
<p>“foo”</p>
<p>&quot;foo&quot;</p>
<p>&quot;foo&quot;</p>
```

</details>

---

### SmartQuotes #19: Should not replace entities:

&quot;foo&quot;

&quot;foo"

"foo&quot;

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
&quot;foo&quot;

&quot;foo"

"foo&quot;
```

```html
<p>&quot;foo&quot;</p>
<p>&quot;foo&quot;</p>
<p>&quot;foo&quot;</p>
```

</details>

---

## Linkify / Autolinks (19 cases)

### Linkify / Autolinks #1: linkify

url http://www.youtube.com/watch?v=5Jt5GEr4AYg.

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
url http://www.youtube.com/watch?v=5Jt5GEr4AYg.
```

```html
<p>url <a href="http://www.youtube.com/watch?v=5Jt5GEr4AYg">http://www.youtube.com/watch?v=5Jt5GEr4AYg</a>.</p>
```

</details>

---

### Linkify / Autolinks #2: don't touch text in links

[https://example.com](https://example.com)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[https://example.com](https://example.com)
```

```html
<p><a href="https://example.com">https://example.com</a></p>
```

</details>

---

### Linkify / Autolinks #3: don't touch text in autolinks

<https://example.com>

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
<https://example.com>
```

```html
<p><a href="https://example.com">https://example.com</a></p>
```

</details>

---

### Linkify / Autolinks #4: don't touch text in html <a> tags

<a href="https://example.com">https://example.com</a>

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
<a href="https://example.com">https://example.com</a>
```

```html
<p><a href="https://example.com">https://example.com</a></p>
```

</details>

---

### Linkify / Autolinks #5: entities inside raw links

https://example.com/foo&amp;bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
https://example.com/foo&amp;bar
```

```html
<p><a href="https://example.com/foo&amp;amp;bar">https://example.com/foo&amp;amp;bar</a></p>
```

</details>

---

### Linkify / Autolinks #6: emphasis inside raw links (asterisk, can happen in links with params)

https://example.com/foo*bar*baz

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
https://example.com/foo*bar*baz
```

```html
<p><a href="https://example.com/foo*bar*baz">https://example.com/foo*bar*baz</a></p>
```

</details>

---

### Linkify / Autolinks #7: emphasis inside raw links (underscore)

http://example.org/foo._bar_-_baz

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
http://example.org/foo._bar_-_baz
```

```html
<p><a href="http://example.org/foo._bar_-_baz">http://example.org/foo._bar_-_baz</a></p>
```

</details>

---

### Linkify / Autolinks #8: backticks inside raw links

https://example.com/foo`bar`baz

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
https://example.com/foo`bar`baz
```

```html
<p><a href="https://example.com/foo%60bar%60baz">https://example.com/foo`bar`baz</a></p>
```

</details>

---

### Linkify / Autolinks #9: links inside raw links

https://example.com/foo[123](456)bar

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
https://example.com/foo[123](456)bar
```

```html
<p><a href="https://example.com/foo%5B123%5D(456)bar">https://example.com/foo[123](456)bar</a></p>
```

</details>

---

### Linkify / Autolinks #10: escapes not allowed at the start

\https://example.com

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
\https://example.com
```

```html
<p>\https://example.com</p>
```

</details>

---

### Linkify / Autolinks #11: escapes not allowed at comma

https\://example.com

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
https\://example.com
```

```html
<p>https://example.com</p>
```

</details>

---

### Linkify / Autolinks #12: escapes not allowed at slashes

https:\//aa.org https://bb.org

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
https:\//aa.org https://bb.org
```

```html
<p>https://aa.org <a href="https://bb.org">https://bb.org</a></p>
```

</details>

---

### Linkify / Autolinks #13: bold links (exclude markup of pairs from link tail)

**http://example.com/foobar**

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
**http://example.com/foobar**
```

```html
<p><strong><a href="http://example.com/foobar">http://example.com/foobar</a></strong></p>
```

</details>

---

### Linkify / Autolinks #14: emails

test@example.com

mailto:test@example.com

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
test@example.com

mailto:test@example.com
```

```html
<p><a href="mailto:test@example.com">test@example.com</a></p>
<p><a href="mailto:test@example.com">mailto:test@example.com</a></p>
```

</details>

---

### Linkify / Autolinks #15: typorgapher should not break href

http://example.com/(c)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
http://example.com/(c)
```

```html
<p><a href="http://example.com/(c)">http://example.com/(c)</a></p>
```

</details>

---

### Linkify / Autolinks #16: coverage, prefix not valid

http:/example.com/

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
http:/example.com/
```

```html
<p>http:/example.com/</p>
```

</details>

---

### Linkify / Autolinks #17: coverage, negative link level

</a>[https://example.com](https://example.com)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
</a>[https://example.com](https://example.com)
```

```html
<p></a><a href="https://example.com"><a href="https://example.com">https://example.com</a></a></p>
```

</details>

---

### Linkify / Autolinks #18: emphasis with '*', real link:

http://cdecl.ridiculousfish.com/?q=int+%28*f%29+%28float+*%29%3B

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
http://cdecl.ridiculousfish.com/?q=int+%28*f%29+%28float+*%29%3B
```

```html
<p><a href="http://cdecl.ridiculousfish.com/?q=int+%28*f%29+%28float+*%29%3B">http://cdecl.ridiculousfish.com/?q=int+(*f)+(float+*)%3B</a></p>
```

</details>

---

### Linkify / Autolinks #19: emphasis with '_', real link:

https://www.sell.fi/sites/default/files/elainlaakarilehti/tieteelliset_artikkelit/kahkonen_t._et_al.canine_pancreatitis-_review.pdf

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
https://www.sell.fi/sites/default/files/elainlaakarilehti/tieteelliset_artikkelit/kahkonen_t._et_al.canine_pancreatitis-_review.pdf
```

```html
<p><a href="https://www.sell.fi/sites/default/files/elainlaakarilehti/tieteelliset_artikkelit/kahkonen_t._et_al.canine_pancreatitis-_review.pdf">https://www.sell.fi/sites/default/files/elainlaakarilehti/tieteelliset_artikkelit/kahkonen_t._et_al.canine_pancreatitis-_review.pdf</a></p>
```

</details>

---

## Normalization (16 cases)

### Normalization #1: Encode link destination, decode text inside it:

<http://example.com/α%CE%B2γ%CE%B4>

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
<http://example.com/α%CE%B2γ%CE%B4>
```

```html
<p><a href="http://example.com/%CE%B1%CE%B2%CE%B3%CE%B4">http://example.com/αβγδ</a></p>
```

</details>

---

### Normalization #2: Line 10

[foo](http://example.com/α%CE%B2γ%CE%B4)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[foo](http://example.com/α%CE%B2γ%CE%B4)
```

```html
<p><a href="http://example.com/%CE%B1%CE%B2%CE%B3%CE%B4">foo</a></p>
```

</details>

---

### Normalization #3: Keep %25 as is because decoding it may break urls, #720

<https://www.google.com/search?q=hello%2E%252Ehello>

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
<https://www.google.com/search?q=hello%2E%252Ehello>
```

```html
<p><a href="https://www.google.com/search?q=hello%2E%252Ehello">https://www.google.com/search?q=hello.%252Ehello</a></p>
```

</details>

---

### Normalization #4: Should decode punycode:

<http://xn--n3h.net/>

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
<http://xn--n3h.net/>
```

```html
<p><a href="http://xn--n3h.net/">http://☃.net/</a></p>
```

</details>

---

### Normalization #5: Line 33

<http://☃.net/>

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
<http://☃.net/>
```

```html
<p><a href="http://xn--n3h.net/">http://☃.net/</a></p>
```

</details>

---

### Normalization #6: Invalid punycode:

<http://xn--xn.com/>

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
<http://xn--xn.com/>
```

```html
<p><a href="http://xn--xn.com/">http://xn--xn.com/</a></p>
```

</details>

---

### Normalization #7: Invalid punycode (non-ascii):

<http://xn--γ.com/>

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
<http://xn--γ.com/>
```

```html
<p><a href="http://xn--xn---emd.com/">http://xn--γ.com/</a></p>
```

</details>

---

### Normalization #8: Two slashes should start a domain:

[](//☃.net/)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[](//☃.net/)
```

```html
<p><a href="//xn--n3h.net/"></a></p>
```

</details>

---

### Normalization #9: IPv6 address literals should preserve brackets while encoding other components:

[foo](http://[2001:db8::1]:1896/a[b]?x=[y])

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[foo](http://[2001:db8::1]:1896/a[b]?x=[y])
```

```html
<p><a href="http://[2001:db8::1]:1896/a%5Bb%5D?x=%5By%5D">foo</a></p>
```

</details>

---

### Normalization #10: Line 71

[foo](//[::ffff:192.0.2.1]/)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[foo](//[::ffff:192.0.2.1]/)
```

```html
<p><a href="//[::ffff:192.0.2.1]/">foo</a></p>
```

</details>

---

### Normalization #11: Line 77

[foo](http://user:password@[2001:db8:0:0:0:0:0:1]:1926/)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[foo](http://user:password@[2001:db8:0:0:0:0:0:1]:1926/)
```

```html
<p><a href="http://user:password@[2001:db8:0:0:0:0:0:1]:1926/">foo</a></p>
```

</details>

---

### Normalization #12: Don't encode domains in unknown schemas:

[](skype:γγγ)

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
[](skype:γγγ)
```

```html
<p><a href="skype:%CE%B3%CE%B3%CE%B3"></a></p>
```

</details>

---

### Normalization #13: Should support IDN in autolinks:

test http://xn--n3h.net/ foo

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
test http://xn--n3h.net/ foo
```

```html
<p>test <a href="http://xn--n3h.net/">http://☃.net/</a> foo</p>
```

</details>

---

### Normalization #14: Line 99

test http://☃.net/ foo

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
test http://☃.net/ foo
```

```html
<p>test <a href="http://xn--n3h.net/">http://☃.net/</a> foo</p>
```

</details>

---

### Normalization #15: Line 105

test //xn--n3h.net/ foo

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
test //xn--n3h.net/ foo
```

```html
<p>test <a href="//xn--n3h.net/">//☃.net/</a> foo</p>
```

</details>

---

### Normalization #16: Line 111

test xn--n3h@xn--n3h.net foo

<details>
<summary>Raw Markdown & Expected HTML</summary>

```markdown
test xn--n3h@xn--n3h.net foo
```

```html
<p>test <a href="mailto:xn--n3h@xn--n3h.net">xn--n3h@☃.net</a> foo</p>
```

</details>

---
