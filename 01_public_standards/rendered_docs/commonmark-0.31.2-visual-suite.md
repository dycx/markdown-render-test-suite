# CommonMark 0.31.2 Visual Conformance Test Suite (All 652 Examples)

> 自动生成自官方 `commonmark-0.31.2-spec.json`。
> 绝大多数用例直接内联实时渲染，可点击下方 `<details>` 查看原始 Markdown 输入与规范预期 HTML。
> 少数包含未闭合围栏、全局引用定义或可能污染外层 DOM 的原始 HTML 用例，已自动隔离导出至 `isolated_spec_cases/` 目录，便于单独打开验证。

## Table of Contents

- [Tabs (11 cases)](#tabs)
- [Backslash escapes (13 cases)](#backslash-escapes)
- [Entity and numeric character references (17 cases)](#entity-and-numeric-character-references)
- [Precedence (1 cases)](#precedence)
- [Thematic breaks (19 cases)](#thematic-breaks)
- [ATX headings (18 cases)](#atx-headings)
- [Setext headings (27 cases)](#setext-headings)
- [Indented code blocks (12 cases)](#indented-code-blocks)
- [Fenced code blocks (29 cases)](#fenced-code-blocks)
- [HTML blocks (44 cases)](#html-blocks)
- [Link reference definitions (27 cases)](#link-reference-definitions)
- [Paragraphs (8 cases)](#paragraphs)
- [Blank lines (1 cases)](#blank-lines)
- [Block quotes (25 cases)](#block-quotes)
- [List items (48 cases)](#list-items)
- [Lists (26 cases)](#lists)
- [Inlines (1 cases)](#inlines)
- [Code spans (22 cases)](#code-spans)
- [Emphasis and strong emphasis (132 cases)](#emphasis-and-strong-emphasis)
- [Links (90 cases)](#links)
- [Images (22 cases)](#images)
- [Autolinks (19 cases)](#autolinks)
- [Raw HTML (20 cases)](#raw-html)
- [Hard line breaks (15 cases)](#hard-line-breaks)
- [Soft line breaks (2 cases)](#soft-line-breaks)
- [Textual content (3 cases)](#textual-content)

## Tabs

### Example 1

	foo	baz		bim

<details>
<summary>Example 1 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
	foo	baz		bim
```

**Expected HTML:**

```html
<pre><code>foo	baz		bim
</code></pre>
```

</details>

---

### Example 2

  	foo	baz		bim

<details>
<summary>Example 2 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
  	foo	baz		bim
```

**Expected HTML:**

```html
<pre><code>foo	baz		bim
</code></pre>
```

</details>

---

### Example 3

    a	a
    ὐ	a

<details>
<summary>Example 3 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    a	a
    ὐ	a
```

**Expected HTML:**

```html
<pre><code>a	a
ὐ	a
</code></pre>
```

</details>

---

### Example 4

  - foo

	bar

<details>
<summary>Example 4 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
  - foo

	bar
```

**Expected HTML:**

```html
<ul>
<li>
<p>foo</p>
<p>bar</p>
</li>
</ul>
```

</details>

---

### Example 5

- foo

		bar

<details>
<summary>Example 5 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- foo

		bar
```

**Expected HTML:**

```html
<ul>
<li>
<p>foo</p>
<pre><code>  bar
</code></pre>
</li>
</ul>
```

</details>

---

### Example 6

>		foo

<details>
<summary>Example 6 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
>		foo
```

**Expected HTML:**

```html
<blockquote>
<pre><code>  foo
</code></pre>
</blockquote>
```

</details>

---

### Example 7

-		foo

<details>
<summary>Example 7 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
-		foo
```

**Expected HTML:**

```html
<ul>
<li>
<pre><code>  foo
</code></pre>
</li>
</ul>
```

</details>

---

### Example 8

    foo
	bar

<details>
<summary>Example 8 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    foo
	bar
```

**Expected HTML:**

```html
<pre><code>foo
bar
</code></pre>
```

</details>

---

### Example 9

 - foo
   - bar
	 - baz

<details>
<summary>Example 9 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
 - foo
   - bar
	 - baz
```

**Expected HTML:**

```html
<ul>
<li>foo
<ul>
<li>bar
<ul>
<li>baz</li>
</ul>
</li>
</ul>
</li>
</ul>
```

</details>

---

### Example 10

#	Foo

<details>
<summary>Example 10 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
#	Foo
```

**Expected HTML:**

```html
<h1>Foo</h1>
```

</details>

---

### Example 11

*	*	*	

<details>
<summary>Example 11 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*	*	*	
```

**Expected HTML:**

```html
<hr />
```

</details>

---

## Backslash escapes

### Example 12

\!\"\#\$\%\&\'\(\)\*\+\,\-\.\/\:\;\<\=\>\?\@\[\\\]\^\_\`\{\|\}\~

<details>
<summary>Example 12 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
\!\"\#\$\%\&\'\(\)\*\+\,\-\.\/\:\;\<\=\>\?\@\[\\\]\^\_\`\{\|\}\~
```

**Expected HTML:**

```html
<p>!&quot;#$%&amp;'()*+,-./:;&lt;=&gt;?@[\]^_`{|}~</p>
```

</details>

---

### Example 13

\	\A\a\ \3\φ\«

<details>
<summary>Example 13 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
\	\A\a\ \3\φ\«
```

**Expected HTML:**

```html
<p>\	\A\a\ \3\φ\«</p>
```

</details>

---

### Example 14

\*not emphasized*
\<br/> not a tag
\[not a link](/foo)
\`not code`
1\. not a list
\* not a list
\# not a heading
\[foo]: /url "not a reference"
\&ouml; not a character entity

<details>
<summary>Example 14 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
\*not emphasized*
\<br/> not a tag
\[not a link](/foo)
\`not code`
1\. not a list
\* not a list
\# not a heading
\[foo]: /url "not a reference"
\&ouml; not a character entity
```

**Expected HTML:**

```html
<p>*not emphasized*
&lt;br/&gt; not a tag
[not a link](/foo)
`not code`
1. not a list
* not a list
# not a heading
[foo]: /url &quot;not a reference&quot;
&amp;ouml; not a character entity</p>
```

</details>

---

### Example 15

\\*emphasis*

<details>
<summary>Example 15 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
\\*emphasis*
```

**Expected HTML:**

```html
<p>\<em>emphasis</em></p>
```

</details>

---

### Example 16

foo\
bar

<details>
<summary>Example 16 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo\
bar
```

**Expected HTML:**

```html
<p>foo<br />
bar</p>
```

</details>

---

### Example 17

`` \[\` ``

<details>
<summary>Example 17 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
`` \[\` ``
```

**Expected HTML:**

```html
<p><code>\[\`</code></p>
```

</details>

---

### Example 18

    \[\]

<details>
<summary>Example 18 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    \[\]
```

**Expected HTML:**

```html
<pre><code>\[\]
</code></pre>
```

</details>

---

### Example 19

~~~
\[\]
~~~

<details>
<summary>Example 19 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
~~~
\[\]
~~~
```

**Expected HTML:**

```html
<pre><code>\[\]
</code></pre>
```

</details>

---

### Example 20

<https://example.com?find=\*>

<details>
<summary>Example 20 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<https://example.com?find=\*>
```

**Expected HTML:**

```html
<p><a href="https://example.com?find=%5C*">https://example.com?find=\*</a></p>
```

</details>

---

### Example 21

<a href="/bar\/)">

<details>
<summary>Example 21 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<a href="/bar\/)">
```

**Expected HTML:**

```html
<a href="/bar\/)">
```

</details>

---

### Example 22

[foo](/bar\* "ti\*tle")

<details>
<summary>Example 22 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo](/bar\* "ti\*tle")
```

**Expected HTML:**

```html
<p><a href="/bar*" title="ti*tle">foo</a></p>
```

</details>

---

### Example 23

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_023.md`](./isolated_spec_cases/cm_023.md)

<details>
<summary>Example 23 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]

[foo]: /bar\* "ti\*tle"
```

**Expected HTML:**

```html
<p><a href="/bar*" title="ti*tle">foo</a></p>
```

</details>

---

### Example 24

``` foo\+bar
foo
```

<details>
<summary>Example 24 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
``` foo\+bar
foo
```
````

**Expected HTML:**

```html
<pre><code class="language-foo+bar">foo
</code></pre>
```

</details>

---

## Entity and numeric character references

### Example 25

&nbsp; &amp; &copy; &AElig; &Dcaron;
&frac34; &HilbertSpace; &DifferentialD;
&ClockwiseContourIntegral; &ngE;

<details>
<summary>Example 25 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
&nbsp; &amp; &copy; &AElig; &Dcaron;
&frac34; &HilbertSpace; &DifferentialD;
&ClockwiseContourIntegral; &ngE;
```

**Expected HTML:**

```html
<p>  &amp; © Æ Ď
¾ ℋ ⅆ
∲ ≧̸</p>
```

</details>

---

### Example 26

&#35; &#1234; &#992; &#0;

<details>
<summary>Example 26 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
&#35; &#1234; &#992; &#0;
```

**Expected HTML:**

```html
<p># Ӓ Ϡ �</p>
```

</details>

---

### Example 27

&#X22; &#XD06; &#xcab;

<details>
<summary>Example 27 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
&#X22; &#XD06; &#xcab;
```

**Expected HTML:**

```html
<p>&quot; ആ ಫ</p>
```

</details>

---

### Example 28

&nbsp &x; &#; &#x;
&#87654321;
&#abcdef0;
&ThisIsNotDefined; &hi?;

<details>
<summary>Example 28 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
&nbsp &x; &#; &#x;
&#87654321;
&#abcdef0;
&ThisIsNotDefined; &hi?;
```

**Expected HTML:**

```html
<p>&amp;nbsp &amp;x; &amp;#; &amp;#x;
&amp;#87654321;
&amp;#abcdef0;
&amp;ThisIsNotDefined; &amp;hi?;</p>
```

</details>

---

### Example 29

&copy

<details>
<summary>Example 29 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
&copy
```

**Expected HTML:**

```html
<p>&amp;copy</p>
```

</details>

---

### Example 30

&MadeUpEntity;

<details>
<summary>Example 30 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
&MadeUpEntity;
```

**Expected HTML:**

```html
<p>&amp;MadeUpEntity;</p>
```

</details>

---

### Example 31

<a href="&ouml;&ouml;.html">

<details>
<summary>Example 31 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<a href="&ouml;&ouml;.html">
```

**Expected HTML:**

```html
<a href="&ouml;&ouml;.html">
```

</details>

---

### Example 32

[foo](/f&ouml;&ouml; "f&ouml;&ouml;")

<details>
<summary>Example 32 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo](/f&ouml;&ouml; "f&ouml;&ouml;")
```

**Expected HTML:**

```html
<p><a href="/f%C3%B6%C3%B6" title="föö">foo</a></p>
```

</details>

---

### Example 33

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_033.md`](./isolated_spec_cases/cm_033.md)

<details>
<summary>Example 33 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]

[foo]: /f&ouml;&ouml; "f&ouml;&ouml;"
```

**Expected HTML:**

```html
<p><a href="/f%C3%B6%C3%B6" title="föö">foo</a></p>
```

</details>

---

### Example 34

``` f&ouml;&ouml;
foo
```

<details>
<summary>Example 34 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
``` f&ouml;&ouml;
foo
```
````

**Expected HTML:**

```html
<pre><code class="language-föö">foo
</code></pre>
```

</details>

---

### Example 35

`f&ouml;&ouml;`

<details>
<summary>Example 35 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
`f&ouml;&ouml;`
```

**Expected HTML:**

```html
<p><code>f&amp;ouml;&amp;ouml;</code></p>
```

</details>

---

### Example 36

    f&ouml;f&ouml;

<details>
<summary>Example 36 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    f&ouml;f&ouml;
```

**Expected HTML:**

```html
<pre><code>f&amp;ouml;f&amp;ouml;
</code></pre>
```

</details>

---

### Example 37

&#42;foo&#42;
*foo*

<details>
<summary>Example 37 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
&#42;foo&#42;
*foo*
```

**Expected HTML:**

```html
<p>*foo*
<em>foo</em></p>
```

</details>

---

### Example 38

&#42; foo

* foo

<details>
<summary>Example 38 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
&#42; foo

* foo
```

**Expected HTML:**

```html
<p>* foo</p>
<ul>
<li>foo</li>
</ul>
```

</details>

---

### Example 39

foo&#10;&#10;bar

<details>
<summary>Example 39 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo&#10;&#10;bar
```

**Expected HTML:**

```html
<p>foo

bar</p>
```

</details>

---

### Example 40

&#9;foo

<details>
<summary>Example 40 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
&#9;foo
```

**Expected HTML:**

```html
<p>	foo</p>
```

</details>

---

### Example 41

[a](url &quot;tit&quot;)

<details>
<summary>Example 41 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[a](url &quot;tit&quot;)
```

**Expected HTML:**

```html
<p>[a](url &quot;tit&quot;)</p>
```

</details>

---

## Precedence

### Example 42

- `one
- two`

<details>
<summary>Example 42 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- `one
- two`
```

**Expected HTML:**

```html
<ul>
<li>`one</li>
<li>two`</li>
</ul>
```

</details>

---

## Thematic breaks

### Example 43

***
---
___

<details>
<summary>Example 43 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
***
---
___
```

**Expected HTML:**

```html
<hr />
<hr />
<hr />
```

</details>

---

### Example 44

+++

<details>
<summary>Example 44 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
+++
```

**Expected HTML:**

```html
<p>+++</p>
```

</details>

---

### Example 45

===

<details>
<summary>Example 45 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
===
```

**Expected HTML:**

```html
<p>===</p>
```

</details>

---

### Example 46

--
**
__

<details>
<summary>Example 46 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
--
**
__
```

**Expected HTML:**

```html
<p>--
**
__</p>
```

</details>

---

### Example 47

 ***
  ***
   ***

<details>
<summary>Example 47 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
 ***
  ***
   ***
```

**Expected HTML:**

```html
<hr />
<hr />
<hr />
```

</details>

---

### Example 48

    ***

<details>
<summary>Example 48 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    ***
```

**Expected HTML:**

```html
<pre><code>***
</code></pre>
```

</details>

---

### Example 49

Foo
    ***

<details>
<summary>Example 49 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo
    ***
```

**Expected HTML:**

```html
<p>Foo
***</p>
```

</details>

---

### Example 50

_____________________________________

<details>
<summary>Example 50 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_____________________________________
```

**Expected HTML:**

```html
<hr />
```

</details>

---

### Example 51

 - - -

<details>
<summary>Example 51 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
 - - -
```

**Expected HTML:**

```html
<hr />
```

</details>

---

### Example 52

 **  * ** * ** * **

<details>
<summary>Example 52 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
 **  * ** * ** * **
```

**Expected HTML:**

```html
<hr />
```

</details>

---

### Example 53

-     -      -      -

<details>
<summary>Example 53 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
-     -      -      -
```

**Expected HTML:**

```html
<hr />
```

</details>

---

### Example 54

- - - -    

<details>
<summary>Example 54 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- - - -    
```

**Expected HTML:**

```html
<hr />
```

</details>

---

### Example 55

_ _ _ _ a

a------

---a---

<details>
<summary>Example 55 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_ _ _ _ a

a------

---a---
```

**Expected HTML:**

```html
<p>_ _ _ _ a</p>
<p>a------</p>
<p>---a---</p>
```

</details>

---

### Example 56

 *-*

<details>
<summary>Example 56 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
 *-*
```

**Expected HTML:**

```html
<p><em>-</em></p>
```

</details>

---

### Example 57

- foo
***
- bar

<details>
<summary>Example 57 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- foo
***
- bar
```

**Expected HTML:**

```html
<ul>
<li>foo</li>
</ul>
<hr />
<ul>
<li>bar</li>
</ul>
```

</details>

---

### Example 58

Foo
***
bar

<details>
<summary>Example 58 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo
***
bar
```

**Expected HTML:**

```html
<p>Foo</p>
<hr />
<p>bar</p>
```

</details>

---

### Example 59

Foo
---
bar

<details>
<summary>Example 59 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo
---
bar
```

**Expected HTML:**

```html
<h2>Foo</h2>
<p>bar</p>
```

</details>

---

### Example 60

* Foo
* * *
* Bar

<details>
<summary>Example 60 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
* Foo
* * *
* Bar
```

**Expected HTML:**

```html
<ul>
<li>Foo</li>
</ul>
<hr />
<ul>
<li>Bar</li>
</ul>
```

</details>

---

### Example 61

- Foo
- * * *

<details>
<summary>Example 61 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- Foo
- * * *
```

**Expected HTML:**

```html
<ul>
<li>Foo</li>
<li>
<hr />
</li>
</ul>
```

</details>

---

## ATX headings

### Example 62

# foo
## foo
### foo
#### foo
##### foo
###### foo

<details>
<summary>Example 62 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
# foo
## foo
### foo
#### foo
##### foo
###### foo
```

**Expected HTML:**

```html
<h1>foo</h1>
<h2>foo</h2>
<h3>foo</h3>
<h4>foo</h4>
<h5>foo</h5>
<h6>foo</h6>
```

</details>

---

### Example 63

####### foo

<details>
<summary>Example 63 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
####### foo
```

**Expected HTML:**

```html
<p>####### foo</p>
```

</details>

---

### Example 64

#5 bolt

#hashtag

<details>
<summary>Example 64 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
#5 bolt

#hashtag
```

**Expected HTML:**

```html
<p>#5 bolt</p>
<p>#hashtag</p>
```

</details>

---

### Example 65

\## foo

<details>
<summary>Example 65 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
\## foo
```

**Expected HTML:**

```html
<p>## foo</p>
```

</details>

---

### Example 66

# foo *bar* \*baz\*

<details>
<summary>Example 66 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
# foo *bar* \*baz\*
```

**Expected HTML:**

```html
<h1>foo <em>bar</em> *baz*</h1>
```

</details>

---

### Example 67

#                  foo                     

<details>
<summary>Example 67 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
#                  foo                     
```

**Expected HTML:**

```html
<h1>foo</h1>
```

</details>

---

### Example 68

 ### foo
  ## foo
   # foo

<details>
<summary>Example 68 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
 ### foo
  ## foo
   # foo
```

**Expected HTML:**

```html
<h3>foo</h3>
<h2>foo</h2>
<h1>foo</h1>
```

</details>

---

### Example 69

    # foo

<details>
<summary>Example 69 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    # foo
```

**Expected HTML:**

```html
<pre><code># foo
</code></pre>
```

</details>

---

### Example 70

foo
    # bar

<details>
<summary>Example 70 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo
    # bar
```

**Expected HTML:**

```html
<p>foo
# bar</p>
```

</details>

---

### Example 71

## foo ##
  ###   bar    ###

<details>
<summary>Example 71 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
## foo ##
  ###   bar    ###
```

**Expected HTML:**

```html
<h2>foo</h2>
<h3>bar</h3>
```

</details>

---

### Example 72

# foo ##################################
##### foo ##

<details>
<summary>Example 72 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
# foo ##################################
##### foo ##
```

**Expected HTML:**

```html
<h1>foo</h1>
<h5>foo</h5>
```

</details>

---

### Example 73

### foo ###     

<details>
<summary>Example 73 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
### foo ###     
```

**Expected HTML:**

```html
<h3>foo</h3>
```

</details>

---

### Example 74

### foo ### b

<details>
<summary>Example 74 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
### foo ### b
```

**Expected HTML:**

```html
<h3>foo ### b</h3>
```

</details>

---

### Example 75

# foo#

<details>
<summary>Example 75 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
# foo#
```

**Expected HTML:**

```html
<h1>foo#</h1>
```

</details>

---

### Example 76

### foo \###
## foo #\##
# foo \#

<details>
<summary>Example 76 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
### foo \###
## foo #\##
# foo \#
```

**Expected HTML:**

```html
<h3>foo ###</h3>
<h2>foo ###</h2>
<h1>foo #</h1>
```

</details>

---

### Example 77

****
## foo
****

<details>
<summary>Example 77 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
****
## foo
****
```

**Expected HTML:**

```html
<hr />
<h2>foo</h2>
<hr />
```

</details>

---

### Example 78

Foo bar
# baz
Bar foo

<details>
<summary>Example 78 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo bar
# baz
Bar foo
```

**Expected HTML:**

```html
<p>Foo bar</p>
<h1>baz</h1>
<p>Bar foo</p>
```

</details>

---

### Example 79

## 
#
### ###

<details>
<summary>Example 79 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
## 
#
### ###
```

**Expected HTML:**

```html
<h2></h2>
<h1></h1>
<h3></h3>
```

</details>

---

## Setext headings

### Example 80

Foo *bar*
=========

Foo *bar*
---------

<details>
<summary>Example 80 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo *bar*
=========

Foo *bar*
---------
```

**Expected HTML:**

```html
<h1>Foo <em>bar</em></h1>
<h2>Foo <em>bar</em></h2>
```

</details>

---

### Example 81

Foo *bar
baz*
====

<details>
<summary>Example 81 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo *bar
baz*
====
```

**Expected HTML:**

```html
<h1>Foo <em>bar
baz</em></h1>
```

</details>

---

### Example 82

  Foo *bar
baz*	
====

<details>
<summary>Example 82 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
  Foo *bar
baz*	
====
```

**Expected HTML:**

```html
<h1>Foo <em>bar
baz</em></h1>
```

</details>

---

### Example 83

Foo
-------------------------

Foo
=

<details>
<summary>Example 83 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo
-------------------------

Foo
=
```

**Expected HTML:**

```html
<h2>Foo</h2>
<h1>Foo</h1>
```

</details>

---

### Example 84

   Foo
---

  Foo
-----

  Foo
  ===

<details>
<summary>Example 84 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
   Foo
---

  Foo
-----

  Foo
  ===
```

**Expected HTML:**

```html
<h2>Foo</h2>
<h2>Foo</h2>
<h1>Foo</h1>
```

</details>

---

### Example 85

    Foo
    ---

    Foo
---

<details>
<summary>Example 85 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    Foo
    ---

    Foo
---
```

**Expected HTML:**

```html
<pre><code>Foo
---

Foo
</code></pre>
<hr />
```

</details>

---

### Example 86

Foo
   ----      

<details>
<summary>Example 86 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo
   ----      
```

**Expected HTML:**

```html
<h2>Foo</h2>
```

</details>

---

### Example 87

Foo
    ---

<details>
<summary>Example 87 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo
    ---
```

**Expected HTML:**

```html
<p>Foo
---</p>
```

</details>

---

### Example 88

Foo
= =

Foo
--- -

<details>
<summary>Example 88 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo
= =

Foo
--- -
```

**Expected HTML:**

```html
<p>Foo
= =</p>
<p>Foo</p>
<hr />
```

</details>

---

### Example 89

Foo  
-----

<details>
<summary>Example 89 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo  
-----
```

**Expected HTML:**

```html
<h2>Foo</h2>
```

</details>

---

### Example 90

Foo\
----

<details>
<summary>Example 90 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo\
----
```

**Expected HTML:**

```html
<h2>Foo\</h2>
```

</details>

---

### Example 91

`Foo
----
`

<a title="a lot
---
of dashes"/>

<details>
<summary>Example 91 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
`Foo
----
`

<a title="a lot
---
of dashes"/>
```

**Expected HTML:**

```html
<h2>`Foo</h2>
<p>`</p>
<h2>&lt;a title=&quot;a lot</h2>
<p>of dashes&quot;/&gt;</p>
```

</details>

---

### Example 92

> Foo
---

<details>
<summary>Example 92 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> Foo
---
```

**Expected HTML:**

```html
<blockquote>
<p>Foo</p>
</blockquote>
<hr />
```

</details>

---

### Example 93

> foo
bar
===

<details>
<summary>Example 93 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> foo
bar
===
```

**Expected HTML:**

```html
<blockquote>
<p>foo
bar
===</p>
</blockquote>
```

</details>

---

### Example 94

- Foo
---

<details>
<summary>Example 94 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- Foo
---
```

**Expected HTML:**

```html
<ul>
<li>Foo</li>
</ul>
<hr />
```

</details>

---

### Example 95

Foo
Bar
---

<details>
<summary>Example 95 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo
Bar
---
```

**Expected HTML:**

```html
<h2>Foo
Bar</h2>
```

</details>

---

### Example 96

---
Foo
---
Bar
---
Baz

<details>
<summary>Example 96 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
---
Foo
---
Bar
---
Baz
```

**Expected HTML:**

```html
<hr />
<h2>Foo</h2>
<h2>Bar</h2>
<p>Baz</p>
```

</details>

---

### Example 97


====

<details>
<summary>Example 97 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown

====
```

**Expected HTML:**

```html
<p>====</p>
```

</details>

---

### Example 98

---
---

<details>
<summary>Example 98 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
---
---
```

**Expected HTML:**

```html
<hr />
<hr />
```

</details>

---

### Example 99

- foo
-----

<details>
<summary>Example 99 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- foo
-----
```

**Expected HTML:**

```html
<ul>
<li>foo</li>
</ul>
<hr />
```

</details>

---

### Example 100

    foo
---

<details>
<summary>Example 100 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    foo
---
```

**Expected HTML:**

```html
<pre><code>foo
</code></pre>
<hr />
```

</details>

---

### Example 101

> foo
-----

<details>
<summary>Example 101 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> foo
-----
```

**Expected HTML:**

```html
<blockquote>
<p>foo</p>
</blockquote>
<hr />
```

</details>

---

### Example 102

\> foo
------

<details>
<summary>Example 102 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
\> foo
------
```

**Expected HTML:**

```html
<h2>&gt; foo</h2>
```

</details>

---

### Example 103

Foo

bar
---
baz

<details>
<summary>Example 103 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo

bar
---
baz
```

**Expected HTML:**

```html
<p>Foo</p>
<h2>bar</h2>
<p>baz</p>
```

</details>

---

### Example 104

Foo
bar

---

baz

<details>
<summary>Example 104 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo
bar

---

baz
```

**Expected HTML:**

```html
<p>Foo
bar</p>
<hr />
<p>baz</p>
```

</details>

---

### Example 105

Foo
bar
* * *
baz

<details>
<summary>Example 105 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo
bar
* * *
baz
```

**Expected HTML:**

```html
<p>Foo
bar</p>
<hr />
<p>baz</p>
```

</details>

---

### Example 106

Foo
bar
\---
baz

<details>
<summary>Example 106 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo
bar
\---
baz
```

**Expected HTML:**

```html
<p>Foo
bar
---
baz</p>
```

</details>

---

## Indented code blocks

### Example 107

    a simple
      indented code block

<details>
<summary>Example 107 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    a simple
      indented code block
```

**Expected HTML:**

```html
<pre><code>a simple
  indented code block
</code></pre>
```

</details>

---

### Example 108

  - foo

    bar

<details>
<summary>Example 108 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
  - foo

    bar
```

**Expected HTML:**

```html
<ul>
<li>
<p>foo</p>
<p>bar</p>
</li>
</ul>
```

</details>

---

### Example 109

1.  foo

    - bar

<details>
<summary>Example 109 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
1.  foo

    - bar
```

**Expected HTML:**

```html
<ol>
<li>
<p>foo</p>
<ul>
<li>bar</li>
</ul>
</li>
</ol>
```

</details>

---

### Example 110

    <a/>
    *hi*

    - one

<details>
<summary>Example 110 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    <a/>
    *hi*

    - one
```

**Expected HTML:**

```html
<pre><code>&lt;a/&gt;
*hi*

- one
</code></pre>
```

</details>

---

### Example 111

    chunk1

    chunk2
  
 
 
    chunk3

<details>
<summary>Example 111 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    chunk1

    chunk2
  
 
 
    chunk3
```

**Expected HTML:**

```html
<pre><code>chunk1

chunk2



chunk3
</code></pre>
```

</details>

---

### Example 112

    chunk1
      
      chunk2

<details>
<summary>Example 112 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    chunk1
      
      chunk2
```

**Expected HTML:**

```html
<pre><code>chunk1
  
  chunk2
</code></pre>
```

</details>

---

### Example 113

Foo
    bar

<details>
<summary>Example 113 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo
    bar

```

**Expected HTML:**

```html
<p>Foo
bar</p>
```

</details>

---

### Example 114

    foo
bar

<details>
<summary>Example 114 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    foo
bar
```

**Expected HTML:**

```html
<pre><code>foo
</code></pre>
<p>bar</p>
```

</details>

---

### Example 115

# Heading
    foo
Heading
------
    foo
----

<details>
<summary>Example 115 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
# Heading
    foo
Heading
------
    foo
----
```

**Expected HTML:**

```html
<h1>Heading</h1>
<pre><code>foo
</code></pre>
<h2>Heading</h2>
<pre><code>foo
</code></pre>
<hr />
```

</details>

---

### Example 116

        foo
    bar

<details>
<summary>Example 116 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
        foo
    bar
```

**Expected HTML:**

```html
<pre><code>    foo
bar
</code></pre>
```

</details>

---

### Example 117


    
    foo
    

<details>
<summary>Example 117 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown

    
    foo
    

```

**Expected HTML:**

```html
<pre><code>foo
</code></pre>
```

</details>

---

### Example 118

    foo  

<details>
<summary>Example 118 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    foo  
```

**Expected HTML:**

```html
<pre><code>foo  
</code></pre>
```

</details>

---

## Fenced code blocks

### Example 119

```
<
 >
```

<details>
<summary>Example 119 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
```
<
 >
```
````

**Expected HTML:**

```html
<pre><code>&lt;
 &gt;
</code></pre>
```

</details>

---

### Example 120

~~~
<
 >
~~~

<details>
<summary>Example 120 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
~~~
<
 >
~~~
```

**Expected HTML:**

```html
<pre><code>&lt;
 &gt;
</code></pre>
```

</details>

---

### Example 121

``
foo
``

<details>
<summary>Example 121 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
``
foo
``
```

**Expected HTML:**

```html
<p><code>foo</code></p>
```

</details>

---

### Example 122

```
aaa
~~~
```

<details>
<summary>Example 122 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
```
aaa
~~~
```
````

**Expected HTML:**

```html
<pre><code>aaa
~~~
</code></pre>
```

</details>

---

### Example 123

~~~
aaa
```
~~~

<details>
<summary>Example 123 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
~~~
aaa
```
~~~
````

**Expected HTML:**

````html
<pre><code>aaa
```
</code></pre>
````

</details>

---

### Example 124

````
aaa
```
``````

<details>
<summary>Example 124 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```````markdown
````
aaa
```
``````
```````

**Expected HTML:**

````html
<pre><code>aaa
```
</code></pre>
````

</details>

---

### Example 125

~~~~
aaa
~~~
~~~~

<details>
<summary>Example 125 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
~~~~
aaa
~~~
~~~~
```

**Expected HTML:**

```html
<pre><code>aaa
~~~
</code></pre>
```

</details>

---

### Example 126

> ⚠️ **Isolated case** (unclosed fenced code block) — open standalone file: [`isolated_spec_cases/cm_126.md`](./isolated_spec_cases/cm_126.md)

<details>
<summary>Example 126 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
```
````

**Expected HTML:**

```html
<pre><code></code></pre>
```

</details>

---

### Example 127

> ⚠️ **Isolated case** (unclosed fenced code block) — open standalone file: [`isolated_spec_cases/cm_127.md`](./isolated_spec_cases/cm_127.md)

<details>
<summary>Example 127 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

``````markdown
`````

```
aaa
``````

**Expected HTML:**

````html
<pre><code>
```
aaa
</code></pre>
````

</details>

---

### Example 128

> ```
> aaa

bbb

<details>
<summary>Example 128 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
> ```
> aaa

bbb
````

**Expected HTML:**

```html
<blockquote>
<pre><code>aaa
</code></pre>
</blockquote>
<p>bbb</p>
```

</details>

---

### Example 129

```

  
```

<details>
<summary>Example 129 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
```

  
```
````

**Expected HTML:**

```html
<pre><code>
  
</code></pre>
```

</details>

---

### Example 130

```
```

<details>
<summary>Example 130 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
```
```
````

**Expected HTML:**

```html
<pre><code></code></pre>
```

</details>

---

### Example 131

 ```
 aaa
aaa
```

<details>
<summary>Example 131 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
 ```
 aaa
aaa
```
````

**Expected HTML:**

```html
<pre><code>aaa
aaa
</code></pre>
```

</details>

---

### Example 132

  ```
aaa
  aaa
aaa
  ```

<details>
<summary>Example 132 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
  ```
aaa
  aaa
aaa
  ```
````

**Expected HTML:**

```html
<pre><code>aaa
aaa
aaa
</code></pre>
```

</details>

---

### Example 133

   ```
   aaa
    aaa
  aaa
   ```

<details>
<summary>Example 133 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
   ```
   aaa
    aaa
  aaa
   ```
````

**Expected HTML:**

```html
<pre><code>aaa
 aaa
aaa
</code></pre>
```

</details>

---

### Example 134

    ```
    aaa
    ```

<details>
<summary>Example 134 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
    ```
    aaa
    ```
````

**Expected HTML:**

````html
<pre><code>```
aaa
```
</code></pre>
````

</details>

---

### Example 135

```
aaa
  ```

<details>
<summary>Example 135 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
```
aaa
  ```
````

**Expected HTML:**

```html
<pre><code>aaa
</code></pre>
```

</details>

---

### Example 136

   ```
aaa
  ```

<details>
<summary>Example 136 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
   ```
aaa
  ```
````

**Expected HTML:**

```html
<pre><code>aaa
</code></pre>
```

</details>

---

### Example 137

> ⚠️ **Isolated case** (unclosed fenced code block) — open standalone file: [`isolated_spec_cases/cm_137.md`](./isolated_spec_cases/cm_137.md)

<details>
<summary>Example 137 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
```
aaa
    ```
````

**Expected HTML:**

````html
<pre><code>aaa
    ```
</code></pre>
````

</details>

---

### Example 138

``` ```
aaa

<details>
<summary>Example 138 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
``` ```
aaa
````

**Expected HTML:**

```html
<p><code> </code>
aaa</p>
```

</details>

---

### Example 139

> ⚠️ **Isolated case** (unclosed fenced code block) — open standalone file: [`isolated_spec_cases/cm_139.md`](./isolated_spec_cases/cm_139.md)

<details>
<summary>Example 139 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
~~~~~~
aaa
~~~ ~~
```

**Expected HTML:**

```html
<pre><code>aaa
~~~ ~~
</code></pre>
```

</details>

---

### Example 140

foo
```
bar
```
baz

<details>
<summary>Example 140 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
foo
```
bar
```
baz
````

**Expected HTML:**

```html
<p>foo</p>
<pre><code>bar
</code></pre>
<p>baz</p>
```

</details>

---

### Example 141

foo
---
~~~
bar
~~~
# baz

<details>
<summary>Example 141 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo
---
~~~
bar
~~~
# baz
```

**Expected HTML:**

```html
<h2>foo</h2>
<pre><code>bar
</code></pre>
<h1>baz</h1>
```

</details>

---

### Example 142

```ruby
def foo(x)
  return 3
end
```

<details>
<summary>Example 142 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
```ruby
def foo(x)
  return 3
end
```
````

**Expected HTML:**

```html
<pre><code class="language-ruby">def foo(x)
  return 3
end
</code></pre>
```

</details>

---

### Example 143

~~~~    ruby startline=3 $%@#$
def foo(x)
  return 3
end
~~~~~~~

<details>
<summary>Example 143 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
~~~~    ruby startline=3 $%@#$
def foo(x)
  return 3
end
~~~~~~~
```

**Expected HTML:**

```html
<pre><code class="language-ruby">def foo(x)
  return 3
end
</code></pre>
```

</details>

---

### Example 144

````;
````

<details>
<summary>Example 144 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

`````markdown
````;
````
`````

**Expected HTML:**

```html
<pre><code class="language-;"></code></pre>
```

</details>

---

### Example 145

``` aa ```
foo

<details>
<summary>Example 145 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
``` aa ```
foo
````

**Expected HTML:**

```html
<p><code>aa</code>
foo</p>
```

</details>

---

### Example 146

~~~ aa ``` ~~~
foo
~~~

<details>
<summary>Example 146 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
~~~ aa ``` ~~~
foo
~~~
````

**Expected HTML:**

```html
<pre><code class="language-aa">foo
</code></pre>
```

</details>

---

### Example 147

```
``` aaa
```

<details>
<summary>Example 147 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
```
``` aaa
```
````

**Expected HTML:**

````html
<pre><code>``` aaa
</code></pre>
````

</details>

---

## HTML blocks

### Example 148

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_148.md`](./isolated_spec_cases/cm_148.md)

<details>
<summary>Example 148 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<table><tr><td>
<pre>
**Hello**,

_world_.
</pre>
</td></tr></table>
```

**Expected HTML:**

```html
<table><tr><td>
<pre>
**Hello**,
<p><em>world</em>.
</pre></p>
</td></tr></table>
```

</details>

---

### Example 149

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_149.md`](./isolated_spec_cases/cm_149.md)

<details>
<summary>Example 149 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<table>
  <tr>
    <td>
           hi
    </td>
  </tr>
</table>

okay.
```

**Expected HTML:**

```html
<table>
  <tr>
    <td>
           hi
    </td>
  </tr>
</table>
<p>okay.</p>
```

</details>

---

### Example 150

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_150.md`](./isolated_spec_cases/cm_150.md)

<details>
<summary>Example 150 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
 <div>
  *hello*
         <foo><a>
```

**Expected HTML:**

```html
 <div>
  *hello*
         <foo><a>
```

</details>

---

### Example 151

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_151.md`](./isolated_spec_cases/cm_151.md)

<details>
<summary>Example 151 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
</div>
*foo*
```

**Expected HTML:**

```html
</div>
*foo*
```

</details>

---

### Example 152

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_152.md`](./isolated_spec_cases/cm_152.md)

<details>
<summary>Example 152 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<DIV CLASS="foo">

*Markdown*

</DIV>
```

**Expected HTML:**

```html
<DIV CLASS="foo">
<p><em>Markdown</em></p>
</DIV>
```

</details>

---

### Example 153

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_153.md`](./isolated_spec_cases/cm_153.md)

<details>
<summary>Example 153 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<div id="foo"
  class="bar">
</div>
```

**Expected HTML:**

```html
<div id="foo"
  class="bar">
</div>
```

</details>

---

### Example 154

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_154.md`](./isolated_spec_cases/cm_154.md)

<details>
<summary>Example 154 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<div id="foo" class="bar
  baz">
</div>
```

**Expected HTML:**

```html
<div id="foo" class="bar
  baz">
</div>
```

</details>

---

### Example 155

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_155.md`](./isolated_spec_cases/cm_155.md)

<details>
<summary>Example 155 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<div>
*foo*

*bar*
```

**Expected HTML:**

```html
<div>
*foo*
<p><em>bar</em></p>
```

</details>

---

### Example 156

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_156.md`](./isolated_spec_cases/cm_156.md)

<details>
<summary>Example 156 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<div id="foo"
*hi*
```

**Expected HTML:**

```html
<div id="foo"
*hi*
```

</details>

---

### Example 157

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_157.md`](./isolated_spec_cases/cm_157.md)

<details>
<summary>Example 157 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<div class
foo
```

**Expected HTML:**

```html
<div class
foo
```

</details>

---

### Example 158

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_158.md`](./isolated_spec_cases/cm_158.md)

<details>
<summary>Example 158 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<div *???-&&&-<---
*foo*
```

**Expected HTML:**

```html
<div *???-&&&-<---
*foo*
```

</details>

---

### Example 159

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_159.md`](./isolated_spec_cases/cm_159.md)

<details>
<summary>Example 159 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<div><a href="bar">*foo*</a></div>
```

**Expected HTML:**

```html
<div><a href="bar">*foo*</a></div>
```

</details>

---

### Example 160

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_160.md`](./isolated_spec_cases/cm_160.md)

<details>
<summary>Example 160 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<table><tr><td>
foo
</td></tr></table>
```

**Expected HTML:**

```html
<table><tr><td>
foo
</td></tr></table>
```

</details>

---

### Example 161

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_161.md`](./isolated_spec_cases/cm_161.md)

<details>
<summary>Example 161 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
<div></div>
``` c
int x = 33;
```
````

**Expected HTML:**

````html
<div></div>
``` c
int x = 33;
```
````

</details>

---

### Example 162

> ⚠️ **Isolated case** (section 'HTML blocks' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_162.md`](./isolated_spec_cases/cm_162.md)

<details>
<summary>Example 162 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<a href="foo">
*bar*
</a>
```

**Expected HTML:**

```html
<a href="foo">
*bar*
</a>
```

</details>

---

### Example 163

> ⚠️ **Isolated case** (section 'HTML blocks' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_163.md`](./isolated_spec_cases/cm_163.md)

<details>
<summary>Example 163 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<Warning>
*bar*
</Warning>
```

**Expected HTML:**

```html
<Warning>
*bar*
</Warning>
```

</details>

---

### Example 164

> ⚠️ **Isolated case** (section 'HTML blocks' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_164.md`](./isolated_spec_cases/cm_164.md)

<details>
<summary>Example 164 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<i class="foo">
*bar*
</i>
```

**Expected HTML:**

```html
<i class="foo">
*bar*
</i>
```

</details>

---

### Example 165

> ⚠️ **Isolated case** (section 'HTML blocks' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_165.md`](./isolated_spec_cases/cm_165.md)

<details>
<summary>Example 165 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
</ins>
*bar*
```

**Expected HTML:**

```html
</ins>
*bar*
```

</details>

---

### Example 166

> ⚠️ **Isolated case** (section 'HTML blocks' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_166.md`](./isolated_spec_cases/cm_166.md)

<details>
<summary>Example 166 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<del>
*foo*
</del>
```

**Expected HTML:**

```html
<del>
*foo*
</del>
```

</details>

---

### Example 167

> ⚠️ **Isolated case** (section 'HTML blocks' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_167.md`](./isolated_spec_cases/cm_167.md)

<details>
<summary>Example 167 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<del>

*foo*

</del>
```

**Expected HTML:**

```html
<del>
<p><em>foo</em></p>
</del>
```

</details>

---

### Example 168

> ⚠️ **Isolated case** (section 'HTML blocks' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_168.md`](./isolated_spec_cases/cm_168.md)

<details>
<summary>Example 168 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<del>*foo*</del>
```

**Expected HTML:**

```html
<p><del><em>foo</em></del></p>
```

</details>

---

### Example 169

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_169.md`](./isolated_spec_cases/cm_169.md)

<details>
<summary>Example 169 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<pre language="haskell"><code>
import Text.HTML.TagSoup

main :: IO ()
main = print $ parseTags tags
</code></pre>
okay
```

**Expected HTML:**

```html
<pre language="haskell"><code>
import Text.HTML.TagSoup

main :: IO ()
main = print $ parseTags tags
</code></pre>
<p>okay</p>
```

</details>

---

### Example 170

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_170.md`](./isolated_spec_cases/cm_170.md)

<details>
<summary>Example 170 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<script type="text/javascript">
// JavaScript example

document.getElementById("demo").innerHTML = "Hello JavaScript!";
</script>
okay
```

**Expected HTML:**

```html
<script type="text/javascript">
// JavaScript example

document.getElementById("demo").innerHTML = "Hello JavaScript!";
</script>
<p>okay</p>
```

</details>

---

### Example 171

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_171.md`](./isolated_spec_cases/cm_171.md)

<details>
<summary>Example 171 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<textarea>

*foo*

_bar_

</textarea>
```

**Expected HTML:**

```html
<textarea>

*foo*

_bar_

</textarea>
```

</details>

---

### Example 172

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_172.md`](./isolated_spec_cases/cm_172.md)

<details>
<summary>Example 172 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<style
  type="text/css">
h1 {color:red;}

p {color:blue;}
</style>
okay
```

**Expected HTML:**

```html
<style
  type="text/css">
h1 {color:red;}

p {color:blue;}
</style>
<p>okay</p>
```

</details>

---

### Example 173

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_173.md`](./isolated_spec_cases/cm_173.md)

<details>
<summary>Example 173 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<style
  type="text/css">

foo
```

**Expected HTML:**

```html
<style
  type="text/css">

foo
```

</details>

---

### Example 174

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_174.md`](./isolated_spec_cases/cm_174.md)

<details>
<summary>Example 174 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> <div>
> foo

bar
```

**Expected HTML:**

```html
<blockquote>
<div>
foo
</blockquote>
<p>bar</p>
```

</details>

---

### Example 175

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_175.md`](./isolated_spec_cases/cm_175.md)

<details>
<summary>Example 175 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- <div>
- foo
```

**Expected HTML:**

```html
<ul>
<li>
<div>
</li>
<li>foo</li>
</ul>
```

</details>

---

### Example 176

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_176.md`](./isolated_spec_cases/cm_176.md)

<details>
<summary>Example 176 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<style>p{color:red;}</style>
*foo*
```

**Expected HTML:**

```html
<style>p{color:red;}</style>
<p><em>foo</em></p>
```

</details>

---

### Example 177

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_177.md`](./isolated_spec_cases/cm_177.md)

<details>
<summary>Example 177 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<!-- foo -->*bar*
*baz*
```

**Expected HTML:**

```html
<!-- foo -->*bar*
<p><em>baz</em></p>
```

</details>

---

### Example 178

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_178.md`](./isolated_spec_cases/cm_178.md)

<details>
<summary>Example 178 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<script>
foo
</script>1. *bar*
```

**Expected HTML:**

```html
<script>
foo
</script>1. *bar*
```

</details>

---

### Example 179

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_179.md`](./isolated_spec_cases/cm_179.md)

<details>
<summary>Example 179 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<!-- Foo

bar
   baz -->
okay
```

**Expected HTML:**

```html
<!-- Foo

bar
   baz -->
<p>okay</p>
```

</details>

---

### Example 180

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_180.md`](./isolated_spec_cases/cm_180.md)

<details>
<summary>Example 180 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<?php

  echo '>';

?>
okay
```

**Expected HTML:**

```html
<?php

  echo '>';

?>
<p>okay</p>
```

</details>

---

### Example 181

> ⚠️ **Isolated case** (section 'HTML blocks' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_181.md`](./isolated_spec_cases/cm_181.md)

<details>
<summary>Example 181 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<!DOCTYPE html>
```

**Expected HTML:**

```html
<!DOCTYPE html>
```

</details>

---

### Example 182

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_182.md`](./isolated_spec_cases/cm_182.md)

<details>
<summary>Example 182 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<![CDATA[
function matchwo(a,b)
{
  if (a < b && a < 0) then {
    return 1;

  } else {

    return 0;
  }
}
]]>
okay
```

**Expected HTML:**

```html
<![CDATA[
function matchwo(a,b)
{
  if (a < b && a < 0) then {
    return 1;

  } else {

    return 0;
  }
}
]]>
<p>okay</p>
```

</details>

---

### Example 183

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_183.md`](./isolated_spec_cases/cm_183.md)

<details>
<summary>Example 183 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
  <!-- foo -->

    <!-- foo -->
```

**Expected HTML:**

```html
  <!-- foo -->
<pre><code>&lt;!-- foo --&gt;
</code></pre>
```

</details>

---

### Example 184

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_184.md`](./isolated_spec_cases/cm_184.md)

<details>
<summary>Example 184 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
  <div>

    <div>
```

**Expected HTML:**

```html
  <div>
<pre><code>&lt;div&gt;
</code></pre>
```

</details>

---

### Example 185

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_185.md`](./isolated_spec_cases/cm_185.md)

<details>
<summary>Example 185 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo
<div>
bar
</div>
```

**Expected HTML:**

```html
<p>Foo</p>
<div>
bar
</div>
```

</details>

---

### Example 186

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_186.md`](./isolated_spec_cases/cm_186.md)

<details>
<summary>Example 186 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<div>
bar
</div>
*foo*
```

**Expected HTML:**

```html
<div>
bar
</div>
*foo*
```

</details>

---

### Example 187

> ⚠️ **Isolated case** (section 'HTML blocks' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_187.md`](./isolated_spec_cases/cm_187.md)

<details>
<summary>Example 187 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo
<a href="bar">
baz
```

**Expected HTML:**

```html
<p>Foo
<a href="bar">
baz</p>
```

</details>

---

### Example 188

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_188.md`](./isolated_spec_cases/cm_188.md)

<details>
<summary>Example 188 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<div>

*Emphasized* text.

</div>
```

**Expected HTML:**

```html
<div>
<p><em>Emphasized</em> text.</p>
</div>
```

</details>

---

### Example 189

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_189.md`](./isolated_spec_cases/cm_189.md)

<details>
<summary>Example 189 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<div>
*Emphasized* text.
</div>
```

**Expected HTML:**

```html
<div>
*Emphasized* text.
</div>
```

</details>

---

### Example 190

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_190.md`](./isolated_spec_cases/cm_190.md)

<details>
<summary>Example 190 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<table>

<tr>

<td>
Hi
</td>

</tr>

</table>
```

**Expected HTML:**

```html
<table>
<tr>
<td>
Hi
</td>
</tr>
</table>
```

</details>

---

### Example 191

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_191.md`](./isolated_spec_cases/cm_191.md)

<details>
<summary>Example 191 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<table>

  <tr>

    <td>
      Hi
    </td>

  </tr>

</table>
```

**Expected HTML:**

```html
<table>
  <tr>
<pre><code>&lt;td&gt;
  Hi
&lt;/td&gt;
</code></pre>
  </tr>
</table>
```

</details>

---

## Link reference definitions

### Example 192

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_192.md`](./isolated_spec_cases/cm_192.md)

<details>
<summary>Example 192 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]: /url "title"

[foo]
```

**Expected HTML:**

```html
<p><a href="/url" title="title">foo</a></p>
```

</details>

---

### Example 193

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_193.md`](./isolated_spec_cases/cm_193.md)

<details>
<summary>Example 193 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
   [foo]: 
      /url  
           'the title'  

[foo]
```

**Expected HTML:**

```html
<p><a href="/url" title="the title">foo</a></p>
```

</details>

---

### Example 194

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_194.md`](./isolated_spec_cases/cm_194.md)

<details>
<summary>Example 194 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[Foo*bar\]]:my_(url) 'title (with parens)'

[Foo*bar\]]
```

**Expected HTML:**

```html
<p><a href="my_(url)" title="title (with parens)">Foo*bar]</a></p>
```

</details>

---

### Example 195

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_195.md`](./isolated_spec_cases/cm_195.md)

<details>
<summary>Example 195 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[Foo bar]:
<my url>
'title'

[Foo bar]
```

**Expected HTML:**

```html
<p><a href="my%20url" title="title">Foo bar</a></p>
```

</details>

---

### Example 196

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_196.md`](./isolated_spec_cases/cm_196.md)

<details>
<summary>Example 196 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]: /url '
title
line1
line2
'

[foo]
```

**Expected HTML:**

```html
<p><a href="/url" title="
title
line1
line2
">foo</a></p>
```

</details>

---

### Example 197

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_197.md`](./isolated_spec_cases/cm_197.md)

<details>
<summary>Example 197 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]: /url 'title

with blank line'

[foo]
```

**Expected HTML:**

```html
<p>[foo]: /url 'title</p>
<p>with blank line'</p>
<p>[foo]</p>
```

</details>

---

### Example 198

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_198.md`](./isolated_spec_cases/cm_198.md)

<details>
<summary>Example 198 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]:
/url

[foo]
```

**Expected HTML:**

```html
<p><a href="/url">foo</a></p>
```

</details>

---

### Example 199

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_199.md`](./isolated_spec_cases/cm_199.md)

<details>
<summary>Example 199 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]:

[foo]
```

**Expected HTML:**

```html
<p>[foo]:</p>
<p>[foo]</p>
```

</details>

---

### Example 200

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_200.md`](./isolated_spec_cases/cm_200.md)

<details>
<summary>Example 200 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]: <>

[foo]
```

**Expected HTML:**

```html
<p><a href="">foo</a></p>
```

</details>

---

### Example 201

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_201.md`](./isolated_spec_cases/cm_201.md)

<details>
<summary>Example 201 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]: <bar>(baz)

[foo]
```

**Expected HTML:**

```html
<p>[foo]: <bar>(baz)</p>
<p>[foo]</p>
```

</details>

---

### Example 202

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_202.md`](./isolated_spec_cases/cm_202.md)

<details>
<summary>Example 202 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]: /url\bar\*baz "foo\"bar\baz"

[foo]
```

**Expected HTML:**

```html
<p><a href="/url%5Cbar*baz" title="foo&quot;bar\baz">foo</a></p>
```

</details>

---

### Example 203

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_203.md`](./isolated_spec_cases/cm_203.md)

<details>
<summary>Example 203 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]

[foo]: url
```

**Expected HTML:**

```html
<p><a href="url">foo</a></p>
```

</details>

---

### Example 204

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_204.md`](./isolated_spec_cases/cm_204.md)

<details>
<summary>Example 204 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]

[foo]: first
[foo]: second
```

**Expected HTML:**

```html
<p><a href="first">foo</a></p>
```

</details>

---

### Example 205

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_205.md`](./isolated_spec_cases/cm_205.md)

<details>
<summary>Example 205 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[FOO]: /url

[Foo]
```

**Expected HTML:**

```html
<p><a href="/url">Foo</a></p>
```

</details>

---

### Example 206

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_206.md`](./isolated_spec_cases/cm_206.md)

<details>
<summary>Example 206 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[ΑΓΩ]: /φου

[αγω]
```

**Expected HTML:**

```html
<p><a href="/%CF%86%CE%BF%CF%85">αγω</a></p>
```

</details>

---

### Example 207

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_207.md`](./isolated_spec_cases/cm_207.md)

<details>
<summary>Example 207 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]: /url
```

**Expected HTML:**

```html

```

</details>

---

### Example 208

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_208.md`](./isolated_spec_cases/cm_208.md)

<details>
<summary>Example 208 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[
foo
]: /url
bar
```

**Expected HTML:**

```html
<p>bar</p>
```

</details>

---

### Example 209

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_209.md`](./isolated_spec_cases/cm_209.md)

<details>
<summary>Example 209 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]: /url "title" ok
```

**Expected HTML:**

```html
<p>[foo]: /url &quot;title&quot; ok</p>
```

</details>

---

### Example 210

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_210.md`](./isolated_spec_cases/cm_210.md)

<details>
<summary>Example 210 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]: /url
"title" ok
```

**Expected HTML:**

```html
<p>&quot;title&quot; ok</p>
```

</details>

---

### Example 211

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_211.md`](./isolated_spec_cases/cm_211.md)

<details>
<summary>Example 211 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    [foo]: /url "title"

[foo]
```

**Expected HTML:**

```html
<pre><code>[foo]: /url &quot;title&quot;
</code></pre>
<p>[foo]</p>
```

</details>

---

### Example 212

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_212.md`](./isolated_spec_cases/cm_212.md)

<details>
<summary>Example 212 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
```
[foo]: /url
```

[foo]
````

**Expected HTML:**

```html
<pre><code>[foo]: /url
</code></pre>
<p>[foo]</p>
```

</details>

---

### Example 213

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_213.md`](./isolated_spec_cases/cm_213.md)

<details>
<summary>Example 213 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo
[bar]: /baz

[bar]
```

**Expected HTML:**

```html
<p>Foo
[bar]: /baz</p>
<p>[bar]</p>
```

</details>

---

### Example 214

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_214.md`](./isolated_spec_cases/cm_214.md)

<details>
<summary>Example 214 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
# [Foo]
[foo]: /url
> bar
```

**Expected HTML:**

```html
<h1><a href="/url">Foo</a></h1>
<blockquote>
<p>bar</p>
</blockquote>
```

</details>

---

### Example 215

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_215.md`](./isolated_spec_cases/cm_215.md)

<details>
<summary>Example 215 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]: /url
bar
===
[foo]
```

**Expected HTML:**

```html
<h1>bar</h1>
<p><a href="/url">foo</a></p>
```

</details>

---

### Example 216

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_216.md`](./isolated_spec_cases/cm_216.md)

<details>
<summary>Example 216 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]: /url
===
[foo]
```

**Expected HTML:**

```html
<p>===
<a href="/url">foo</a></p>
```

</details>

---

### Example 217

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_217.md`](./isolated_spec_cases/cm_217.md)

<details>
<summary>Example 217 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]: /foo-url "foo"
[bar]: /bar-url
  "bar"
[baz]: /baz-url

[foo],
[bar],
[baz]
```

**Expected HTML:**

```html
<p><a href="/foo-url" title="foo">foo</a>,
<a href="/bar-url" title="bar">bar</a>,
<a href="/baz-url">baz</a></p>
```

</details>

---

### Example 218

> ⚠️ **Isolated case** (section 'Link reference definitions' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_218.md`](./isolated_spec_cases/cm_218.md)

<details>
<summary>Example 218 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]

> [foo]: /url
```

**Expected HTML:**

```html
<p><a href="/url">foo</a></p>
<blockquote>
</blockquote>
```

</details>

---

## Paragraphs

### Example 219

aaa

bbb

<details>
<summary>Example 219 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
aaa

bbb
```

**Expected HTML:**

```html
<p>aaa</p>
<p>bbb</p>
```

</details>

---

### Example 220

aaa
bbb

ccc
ddd

<details>
<summary>Example 220 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
aaa
bbb

ccc
ddd
```

**Expected HTML:**

```html
<p>aaa
bbb</p>
<p>ccc
ddd</p>
```

</details>

---

### Example 221

aaa


bbb

<details>
<summary>Example 221 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
aaa


bbb
```

**Expected HTML:**

```html
<p>aaa</p>
<p>bbb</p>
```

</details>

---

### Example 222

  aaa
 bbb

<details>
<summary>Example 222 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
  aaa
 bbb
```

**Expected HTML:**

```html
<p>aaa
bbb</p>
```

</details>

---

### Example 223

aaa
             bbb
                                       ccc

<details>
<summary>Example 223 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
aaa
             bbb
                                       ccc
```

**Expected HTML:**

```html
<p>aaa
bbb
ccc</p>
```

</details>

---

### Example 224

   aaa
bbb

<details>
<summary>Example 224 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
   aaa
bbb
```

**Expected HTML:**

```html
<p>aaa
bbb</p>
```

</details>

---

### Example 225

    aaa
bbb

<details>
<summary>Example 225 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    aaa
bbb
```

**Expected HTML:**

```html
<pre><code>aaa
</code></pre>
<p>bbb</p>
```

</details>

---

### Example 226

aaa     
bbb     

<details>
<summary>Example 226 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
aaa     
bbb     
```

**Expected HTML:**

```html
<p>aaa<br />
bbb</p>
```

</details>

---

## Blank lines

### Example 227

  

aaa
  

# aaa

  

<details>
<summary>Example 227 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
  

aaa
  

# aaa

  
```

**Expected HTML:**

```html
<p>aaa</p>
<h1>aaa</h1>
```

</details>

---

## Block quotes

### Example 228

> # Foo
> bar
> baz

<details>
<summary>Example 228 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> # Foo
> bar
> baz
```

**Expected HTML:**

```html
<blockquote>
<h1>Foo</h1>
<p>bar
baz</p>
</blockquote>
```

</details>

---

### Example 229

># Foo
>bar
> baz

<details>
<summary>Example 229 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
># Foo
>bar
> baz
```

**Expected HTML:**

```html
<blockquote>
<h1>Foo</h1>
<p>bar
baz</p>
</blockquote>
```

</details>

---

### Example 230

   > # Foo
   > bar
 > baz

<details>
<summary>Example 230 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
   > # Foo
   > bar
 > baz
```

**Expected HTML:**

```html
<blockquote>
<h1>Foo</h1>
<p>bar
baz</p>
</blockquote>
```

</details>

---

### Example 231

    > # Foo
    > bar
    > baz

<details>
<summary>Example 231 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    > # Foo
    > bar
    > baz
```

**Expected HTML:**

```html
<pre><code>&gt; # Foo
&gt; bar
&gt; baz
</code></pre>
```

</details>

---

### Example 232

> # Foo
> bar
baz

<details>
<summary>Example 232 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> # Foo
> bar
baz
```

**Expected HTML:**

```html
<blockquote>
<h1>Foo</h1>
<p>bar
baz</p>
</blockquote>
```

</details>

---

### Example 233

> bar
baz
> foo

<details>
<summary>Example 233 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> bar
baz
> foo
```

**Expected HTML:**

```html
<blockquote>
<p>bar
baz
foo</p>
</blockquote>
```

</details>

---

### Example 234

> foo
---

<details>
<summary>Example 234 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> foo
---
```

**Expected HTML:**

```html
<blockquote>
<p>foo</p>
</blockquote>
<hr />
```

</details>

---

### Example 235

> - foo
- bar

<details>
<summary>Example 235 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> - foo
- bar
```

**Expected HTML:**

```html
<blockquote>
<ul>
<li>foo</li>
</ul>
</blockquote>
<ul>
<li>bar</li>
</ul>
```

</details>

---

### Example 236

>     foo
    bar

<details>
<summary>Example 236 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
>     foo
    bar
```

**Expected HTML:**

```html
<blockquote>
<pre><code>foo
</code></pre>
</blockquote>
<pre><code>bar
</code></pre>
```

</details>

---

### Example 237

> ⚠️ **Isolated case** (unclosed fenced code block) — open standalone file: [`isolated_spec_cases/cm_237.md`](./isolated_spec_cases/cm_237.md)

<details>
<summary>Example 237 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
> ```
foo
```
````

**Expected HTML:**

```html
<blockquote>
<pre><code></code></pre>
</blockquote>
<p>foo</p>
<pre><code></code></pre>
```

</details>

---

### Example 238

> foo
    - bar

<details>
<summary>Example 238 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> foo
    - bar
```

**Expected HTML:**

```html
<blockquote>
<p>foo
- bar</p>
</blockquote>
```

</details>

---

### Example 239

>

<details>
<summary>Example 239 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
>
```

**Expected HTML:**

```html
<blockquote>
</blockquote>
```

</details>

---

### Example 240

>
>  
> 

<details>
<summary>Example 240 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
>
>  
> 
```

**Expected HTML:**

```html
<blockquote>
</blockquote>
```

</details>

---

### Example 241

>
> foo
>  

<details>
<summary>Example 241 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
>
> foo
>  
```

**Expected HTML:**

```html
<blockquote>
<p>foo</p>
</blockquote>
```

</details>

---

### Example 242

> foo

> bar

<details>
<summary>Example 242 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> foo

> bar
```

**Expected HTML:**

```html
<blockquote>
<p>foo</p>
</blockquote>
<blockquote>
<p>bar</p>
</blockquote>
```

</details>

---

### Example 243

> foo
> bar

<details>
<summary>Example 243 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> foo
> bar
```

**Expected HTML:**

```html
<blockquote>
<p>foo
bar</p>
</blockquote>
```

</details>

---

### Example 244

> foo
>
> bar

<details>
<summary>Example 244 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> foo
>
> bar
```

**Expected HTML:**

```html
<blockquote>
<p>foo</p>
<p>bar</p>
</blockquote>
```

</details>

---

### Example 245

foo
> bar

<details>
<summary>Example 245 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo
> bar
```

**Expected HTML:**

```html
<p>foo</p>
<blockquote>
<p>bar</p>
</blockquote>
```

</details>

---

### Example 246

> aaa
***
> bbb

<details>
<summary>Example 246 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> aaa
***
> bbb
```

**Expected HTML:**

```html
<blockquote>
<p>aaa</p>
</blockquote>
<hr />
<blockquote>
<p>bbb</p>
</blockquote>
```

</details>

---

### Example 247

> bar
baz

<details>
<summary>Example 247 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> bar
baz
```

**Expected HTML:**

```html
<blockquote>
<p>bar
baz</p>
</blockquote>
```

</details>

---

### Example 248

> bar

baz

<details>
<summary>Example 248 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> bar

baz
```

**Expected HTML:**

```html
<blockquote>
<p>bar</p>
</blockquote>
<p>baz</p>
```

</details>

---

### Example 249

> bar
>
baz

<details>
<summary>Example 249 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> bar
>
baz
```

**Expected HTML:**

```html
<blockquote>
<p>bar</p>
</blockquote>
<p>baz</p>
```

</details>

---

### Example 250

> > > foo
bar

<details>
<summary>Example 250 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> > > foo
bar
```

**Expected HTML:**

```html
<blockquote>
<blockquote>
<blockquote>
<p>foo
bar</p>
</blockquote>
</blockquote>
</blockquote>
```

</details>

---

### Example 251

>>> foo
> bar
>>baz

<details>
<summary>Example 251 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
>>> foo
> bar
>>baz
```

**Expected HTML:**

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

### Example 252

>     code

>    not code

<details>
<summary>Example 252 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
>     code

>    not code
```

**Expected HTML:**

```html
<blockquote>
<pre><code>code
</code></pre>
</blockquote>
<blockquote>
<p>not code</p>
</blockquote>
```

</details>

---

## List items

### Example 253

A paragraph
with two lines.

    indented code

> A block quote.

<details>
<summary>Example 253 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
A paragraph
with two lines.

    indented code

> A block quote.
```

**Expected HTML:**

```html
<p>A paragraph
with two lines.</p>
<pre><code>indented code
</code></pre>
<blockquote>
<p>A block quote.</p>
</blockquote>
```

</details>

---

### Example 254

1.  A paragraph
    with two lines.

        indented code

    > A block quote.

<details>
<summary>Example 254 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
1.  A paragraph
    with two lines.

        indented code

    > A block quote.
```

**Expected HTML:**

```html
<ol>
<li>
<p>A paragraph
with two lines.</p>
<pre><code>indented code
</code></pre>
<blockquote>
<p>A block quote.</p>
</blockquote>
</li>
</ol>
```

</details>

---

### Example 255

- one

 two

<details>
<summary>Example 255 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- one

 two
```

**Expected HTML:**

```html
<ul>
<li>one</li>
</ul>
<p>two</p>
```

</details>

---

### Example 256

- one

  two

<details>
<summary>Example 256 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- one

  two
```

**Expected HTML:**

```html
<ul>
<li>
<p>one</p>
<p>two</p>
</li>
</ul>
```

</details>

---

### Example 257

 -    one

     two

<details>
<summary>Example 257 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
 -    one

     two
```

**Expected HTML:**

```html
<ul>
<li>one</li>
</ul>
<pre><code> two
</code></pre>
```

</details>

---

### Example 258

 -    one

      two

<details>
<summary>Example 258 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
 -    one

      two
```

**Expected HTML:**

```html
<ul>
<li>
<p>one</p>
<p>two</p>
</li>
</ul>
```

</details>

---

### Example 259

   > > 1.  one
>>
>>     two

<details>
<summary>Example 259 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
   > > 1.  one
>>
>>     two
```

**Expected HTML:**

```html
<blockquote>
<blockquote>
<ol>
<li>
<p>one</p>
<p>two</p>
</li>
</ol>
</blockquote>
</blockquote>
```

</details>

---

### Example 260

>>- one
>>
  >  > two

<details>
<summary>Example 260 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
>>- one
>>
  >  > two
```

**Expected HTML:**

```html
<blockquote>
<blockquote>
<ul>
<li>one</li>
</ul>
<p>two</p>
</blockquote>
</blockquote>
```

</details>

---

### Example 261

-one

2.two

<details>
<summary>Example 261 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
-one

2.two
```

**Expected HTML:**

```html
<p>-one</p>
<p>2.two</p>
```

</details>

---

### Example 262

- foo


  bar

<details>
<summary>Example 262 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- foo


  bar
```

**Expected HTML:**

```html
<ul>
<li>
<p>foo</p>
<p>bar</p>
</li>
</ul>
```

</details>

---

### Example 263

1.  foo

    ```
    bar
    ```

    baz

    > bam

<details>
<summary>Example 263 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
1.  foo

    ```
    bar
    ```

    baz

    > bam
````

**Expected HTML:**

```html
<ol>
<li>
<p>foo</p>
<pre><code>bar
</code></pre>
<p>baz</p>
<blockquote>
<p>bam</p>
</blockquote>
</li>
</ol>
```

</details>

---

### Example 264

- Foo

      bar


      baz

<details>
<summary>Example 264 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- Foo

      bar


      baz
```

**Expected HTML:**

```html
<ul>
<li>
<p>Foo</p>
<pre><code>bar


baz
</code></pre>
</li>
</ul>
```

</details>

---

### Example 265

123456789. ok

<details>
<summary>Example 265 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
123456789. ok
```

**Expected HTML:**

```html
<ol start="123456789">
<li>ok</li>
</ol>
```

</details>

---

### Example 266

1234567890. not ok

<details>
<summary>Example 266 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
1234567890. not ok
```

**Expected HTML:**

```html
<p>1234567890. not ok</p>
```

</details>

---

### Example 267

0. ok

<details>
<summary>Example 267 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
0. ok
```

**Expected HTML:**

```html
<ol start="0">
<li>ok</li>
</ol>
```

</details>

---

### Example 268

003. ok

<details>
<summary>Example 268 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
003. ok
```

**Expected HTML:**

```html
<ol start="3">
<li>ok</li>
</ol>
```

</details>

---

### Example 269

-1. not ok

<details>
<summary>Example 269 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
-1. not ok
```

**Expected HTML:**

```html
<p>-1. not ok</p>
```

</details>

---

### Example 270

- foo

      bar

<details>
<summary>Example 270 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- foo

      bar
```

**Expected HTML:**

```html
<ul>
<li>
<p>foo</p>
<pre><code>bar
</code></pre>
</li>
</ul>
```

</details>

---

### Example 271

  10.  foo

           bar

<details>
<summary>Example 271 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
  10.  foo

           bar
```

**Expected HTML:**

```html
<ol start="10">
<li>
<p>foo</p>
<pre><code>bar
</code></pre>
</li>
</ol>
```

</details>

---

### Example 272

    indented code

paragraph

    more code

<details>
<summary>Example 272 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    indented code

paragraph

    more code
```

**Expected HTML:**

```html
<pre><code>indented code
</code></pre>
<p>paragraph</p>
<pre><code>more code
</code></pre>
```

</details>

---

### Example 273

1.     indented code

   paragraph

       more code

<details>
<summary>Example 273 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
1.     indented code

   paragraph

       more code
```

**Expected HTML:**

```html
<ol>
<li>
<pre><code>indented code
</code></pre>
<p>paragraph</p>
<pre><code>more code
</code></pre>
</li>
</ol>
```

</details>

---

### Example 274

1.      indented code

   paragraph

       more code

<details>
<summary>Example 274 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
1.      indented code

   paragraph

       more code
```

**Expected HTML:**

```html
<ol>
<li>
<pre><code> indented code
</code></pre>
<p>paragraph</p>
<pre><code>more code
</code></pre>
</li>
</ol>
```

</details>

---

### Example 275

   foo

bar

<details>
<summary>Example 275 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
   foo

bar
```

**Expected HTML:**

```html
<p>foo</p>
<p>bar</p>
```

</details>

---

### Example 276

-    foo

  bar

<details>
<summary>Example 276 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
-    foo

  bar
```

**Expected HTML:**

```html
<ul>
<li>foo</li>
</ul>
<p>bar</p>
```

</details>

---

### Example 277

-  foo

   bar

<details>
<summary>Example 277 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
-  foo

   bar
```

**Expected HTML:**

```html
<ul>
<li>
<p>foo</p>
<p>bar</p>
</li>
</ul>
```

</details>

---

### Example 278

-
  foo
-
  ```
  bar
  ```
-
      baz

<details>
<summary>Example 278 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
-
  foo
-
  ```
  bar
  ```
-
      baz
````

**Expected HTML:**

```html
<ul>
<li>foo</li>
<li>
<pre><code>bar
</code></pre>
</li>
<li>
<pre><code>baz
</code></pre>
</li>
</ul>
```

</details>

---

### Example 279

-   
  foo

<details>
<summary>Example 279 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
-   
  foo
```

**Expected HTML:**

```html
<ul>
<li>foo</li>
</ul>
```

</details>

---

### Example 280

-

  foo

<details>
<summary>Example 280 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
-

  foo
```

**Expected HTML:**

```html
<ul>
<li></li>
</ul>
<p>foo</p>
```

</details>

---

### Example 281

- foo
-
- bar

<details>
<summary>Example 281 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- foo
-
- bar
```

**Expected HTML:**

```html
<ul>
<li>foo</li>
<li></li>
<li>bar</li>
</ul>
```

</details>

---

### Example 282

- foo
-   
- bar

<details>
<summary>Example 282 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- foo
-   
- bar
```

**Expected HTML:**

```html
<ul>
<li>foo</li>
<li></li>
<li>bar</li>
</ul>
```

</details>

---

### Example 283

1. foo
2.
3. bar

<details>
<summary>Example 283 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
1. foo
2.
3. bar
```

**Expected HTML:**

```html
<ol>
<li>foo</li>
<li></li>
<li>bar</li>
</ol>
```

</details>

---

### Example 284

*

<details>
<summary>Example 284 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*
```

**Expected HTML:**

```html
<ul>
<li></li>
</ul>
```

</details>

---

### Example 285

foo
*

foo
1.

<details>
<summary>Example 285 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo
*

foo
1.
```

**Expected HTML:**

```html
<p>foo
*</p>
<p>foo
1.</p>
```

</details>

---

### Example 286

 1.  A paragraph
     with two lines.

         indented code

     > A block quote.

<details>
<summary>Example 286 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
 1.  A paragraph
     with two lines.

         indented code

     > A block quote.
```

**Expected HTML:**

```html
<ol>
<li>
<p>A paragraph
with two lines.</p>
<pre><code>indented code
</code></pre>
<blockquote>
<p>A block quote.</p>
</blockquote>
</li>
</ol>
```

</details>

---

### Example 287

  1.  A paragraph
      with two lines.

          indented code

      > A block quote.

<details>
<summary>Example 287 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
  1.  A paragraph
      with two lines.

          indented code

      > A block quote.
```

**Expected HTML:**

```html
<ol>
<li>
<p>A paragraph
with two lines.</p>
<pre><code>indented code
</code></pre>
<blockquote>
<p>A block quote.</p>
</blockquote>
</li>
</ol>
```

</details>

---

### Example 288

   1.  A paragraph
       with two lines.

           indented code

       > A block quote.

<details>
<summary>Example 288 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
   1.  A paragraph
       with two lines.

           indented code

       > A block quote.
```

**Expected HTML:**

```html
<ol>
<li>
<p>A paragraph
with two lines.</p>
<pre><code>indented code
</code></pre>
<blockquote>
<p>A block quote.</p>
</blockquote>
</li>
</ol>
```

</details>

---

### Example 289

    1.  A paragraph
        with two lines.

            indented code

        > A block quote.

<details>
<summary>Example 289 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
    1.  A paragraph
        with two lines.

            indented code

        > A block quote.
```

**Expected HTML:**

```html
<pre><code>1.  A paragraph
    with two lines.

        indented code

    &gt; A block quote.
</code></pre>
```

</details>

---

### Example 290

  1.  A paragraph
with two lines.

          indented code

      > A block quote.

<details>
<summary>Example 290 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
  1.  A paragraph
with two lines.

          indented code

      > A block quote.
```

**Expected HTML:**

```html
<ol>
<li>
<p>A paragraph
with two lines.</p>
<pre><code>indented code
</code></pre>
<blockquote>
<p>A block quote.</p>
</blockquote>
</li>
</ol>
```

</details>

---

### Example 291

  1.  A paragraph
    with two lines.

<details>
<summary>Example 291 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
  1.  A paragraph
    with two lines.
```

**Expected HTML:**

```html
<ol>
<li>A paragraph
with two lines.</li>
</ol>
```

</details>

---

### Example 292

> 1. > Blockquote
continued here.

<details>
<summary>Example 292 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> 1. > Blockquote
continued here.
```

**Expected HTML:**

```html
<blockquote>
<ol>
<li>
<blockquote>
<p>Blockquote
continued here.</p>
</blockquote>
</li>
</ol>
</blockquote>
```

</details>

---

### Example 293

> 1. > Blockquote
> continued here.

<details>
<summary>Example 293 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
> 1. > Blockquote
> continued here.
```

**Expected HTML:**

```html
<blockquote>
<ol>
<li>
<blockquote>
<p>Blockquote
continued here.</p>
</blockquote>
</li>
</ol>
</blockquote>
```

</details>

---

### Example 294

- foo
  - bar
    - baz
      - boo

<details>
<summary>Example 294 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- foo
  - bar
    - baz
      - boo
```

**Expected HTML:**

```html
<ul>
<li>foo
<ul>
<li>bar
<ul>
<li>baz
<ul>
<li>boo</li>
</ul>
</li>
</ul>
</li>
</ul>
</li>
</ul>
```

</details>

---

### Example 295

- foo
 - bar
  - baz
   - boo

<details>
<summary>Example 295 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- foo
 - bar
  - baz
   - boo
```

**Expected HTML:**

```html
<ul>
<li>foo</li>
<li>bar</li>
<li>baz</li>
<li>boo</li>
</ul>
```

</details>

---

### Example 296

10) foo
    - bar

<details>
<summary>Example 296 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
10) foo
    - bar
```

**Expected HTML:**

```html
<ol start="10">
<li>foo
<ul>
<li>bar</li>
</ul>
</li>
</ol>
```

</details>

---

### Example 297

10) foo
   - bar

<details>
<summary>Example 297 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
10) foo
   - bar
```

**Expected HTML:**

```html
<ol start="10">
<li>foo</li>
</ol>
<ul>
<li>bar</li>
</ul>
```

</details>

---

### Example 298

- - foo

<details>
<summary>Example 298 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- - foo
```

**Expected HTML:**

```html
<ul>
<li>
<ul>
<li>foo</li>
</ul>
</li>
</ul>
```

</details>

---

### Example 299

1. - 2. foo

<details>
<summary>Example 299 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
1. - 2. foo
```

**Expected HTML:**

```html
<ol>
<li>
<ul>
<li>
<ol start="2">
<li>foo</li>
</ol>
</li>
</ul>
</li>
</ol>
```

</details>

---

### Example 300

- # Foo
- Bar
  ---
  baz

<details>
<summary>Example 300 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- # Foo
- Bar
  ---
  baz
```

**Expected HTML:**

```html
<ul>
<li>
<h1>Foo</h1>
</li>
<li>
<h2>Bar</h2>
baz</li>
</ul>
```

</details>

---

## Lists

### Example 301

- foo
- bar
+ baz

<details>
<summary>Example 301 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- foo
- bar
+ baz
```

**Expected HTML:**

```html
<ul>
<li>foo</li>
<li>bar</li>
</ul>
<ul>
<li>baz</li>
</ul>
```

</details>

---

### Example 302

1. foo
2. bar
3) baz

<details>
<summary>Example 302 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
1. foo
2. bar
3) baz
```

**Expected HTML:**

```html
<ol>
<li>foo</li>
<li>bar</li>
</ol>
<ol start="3">
<li>baz</li>
</ol>
```

</details>

---

### Example 303

Foo
- bar
- baz

<details>
<summary>Example 303 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo
- bar
- baz
```

**Expected HTML:**

```html
<p>Foo</p>
<ul>
<li>bar</li>
<li>baz</li>
</ul>
```

</details>

---

### Example 304

The number of windows in my house is
14.  The number of doors is 6.

<details>
<summary>Example 304 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
The number of windows in my house is
14.  The number of doors is 6.
```

**Expected HTML:**

```html
<p>The number of windows in my house is
14.  The number of doors is 6.</p>
```

</details>

---

### Example 305

The number of windows in my house is
1.  The number of doors is 6.

<details>
<summary>Example 305 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
The number of windows in my house is
1.  The number of doors is 6.
```

**Expected HTML:**

```html
<p>The number of windows in my house is</p>
<ol>
<li>The number of doors is 6.</li>
</ol>
```

</details>

---

### Example 306

- foo

- bar


- baz

<details>
<summary>Example 306 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- foo

- bar


- baz
```

**Expected HTML:**

```html
<ul>
<li>
<p>foo</p>
</li>
<li>
<p>bar</p>
</li>
<li>
<p>baz</p>
</li>
</ul>
```

</details>

---

### Example 307

- foo
  - bar
    - baz


      bim

<details>
<summary>Example 307 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- foo
  - bar
    - baz


      bim
```

**Expected HTML:**

```html
<ul>
<li>foo
<ul>
<li>bar
<ul>
<li>
<p>baz</p>
<p>bim</p>
</li>
</ul>
</li>
</ul>
</li>
</ul>
```

</details>

---

### Example 308

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_308.md`](./isolated_spec_cases/cm_308.md)

<details>
<summary>Example 308 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- foo
- bar

<!-- -->

- baz
- bim
```

**Expected HTML:**

```html
<ul>
<li>foo</li>
<li>bar</li>
</ul>
<!-- -->
<ul>
<li>baz</li>
<li>bim</li>
</ul>
```

</details>

---

### Example 309

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_309.md`](./isolated_spec_cases/cm_309.md)

<details>
<summary>Example 309 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
-   foo

    notcode

-   foo

<!-- -->

    code
```

**Expected HTML:**

```html
<ul>
<li>
<p>foo</p>
<p>notcode</p>
</li>
<li>
<p>foo</p>
</li>
</ul>
<!-- -->
<pre><code>code
</code></pre>
```

</details>

---

### Example 310

- a
 - b
  - c
   - d
  - e
 - f
- g

<details>
<summary>Example 310 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- a
 - b
  - c
   - d
  - e
 - f
- g
```

**Expected HTML:**

```html
<ul>
<li>a</li>
<li>b</li>
<li>c</li>
<li>d</li>
<li>e</li>
<li>f</li>
<li>g</li>
</ul>
```

</details>

---

### Example 311

1. a

  2. b

   3. c

<details>
<summary>Example 311 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
1. a

  2. b

   3. c
```

**Expected HTML:**

```html
<ol>
<li>
<p>a</p>
</li>
<li>
<p>b</p>
</li>
<li>
<p>c</p>
</li>
</ol>
```

</details>

---

### Example 312

- a
 - b
  - c
   - d
    - e

<details>
<summary>Example 312 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- a
 - b
  - c
   - d
    - e
```

**Expected HTML:**

```html
<ul>
<li>a</li>
<li>b</li>
<li>c</li>
<li>d
- e</li>
</ul>
```

</details>

---

### Example 313

1. a

  2. b

    3. c

<details>
<summary>Example 313 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
1. a

  2. b

    3. c
```

**Expected HTML:**

```html
<ol>
<li>
<p>a</p>
</li>
<li>
<p>b</p>
</li>
</ol>
<pre><code>3. c
</code></pre>
```

</details>

---

### Example 314

- a
- b

- c

<details>
<summary>Example 314 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- a
- b

- c
```

**Expected HTML:**

```html
<ul>
<li>
<p>a</p>
</li>
<li>
<p>b</p>
</li>
<li>
<p>c</p>
</li>
</ul>
```

</details>

---

### Example 315

* a
*

* c

<details>
<summary>Example 315 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
* a
*

* c
```

**Expected HTML:**

```html
<ul>
<li>
<p>a</p>
</li>
<li></li>
<li>
<p>c</p>
</li>
</ul>
```

</details>

---

### Example 316

- a
- b

  c
- d

<details>
<summary>Example 316 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- a
- b

  c
- d
```

**Expected HTML:**

```html
<ul>
<li>
<p>a</p>
</li>
<li>
<p>b</p>
<p>c</p>
</li>
<li>
<p>d</p>
</li>
</ul>
```

</details>

---

### Example 317

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_317.md`](./isolated_spec_cases/cm_317.md)

<details>
<summary>Example 317 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- a
- b

  [ref]: /url
- d
```

**Expected HTML:**

```html
<ul>
<li>
<p>a</p>
</li>
<li>
<p>b</p>
</li>
<li>
<p>d</p>
</li>
</ul>
```

</details>

---

### Example 318

> ⚠️ **Isolated case** (unclosed fenced code block) — open standalone file: [`isolated_spec_cases/cm_318.md`](./isolated_spec_cases/cm_318.md)

<details>
<summary>Example 318 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
- a
- ```
  b


  ```
- c
````

**Expected HTML:**

```html
<ul>
<li>a</li>
<li>
<pre><code>b


</code></pre>
</li>
<li>c</li>
</ul>
```

</details>

---

### Example 319

- a
  - b

    c
- d

<details>
<summary>Example 319 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- a
  - b

    c
- d
```

**Expected HTML:**

```html
<ul>
<li>a
<ul>
<li>
<p>b</p>
<p>c</p>
</li>
</ul>
</li>
<li>d</li>
</ul>
```

</details>

---

### Example 320

* a
  > b
  >
* c

<details>
<summary>Example 320 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
* a
  > b
  >
* c
```

**Expected HTML:**

```html
<ul>
<li>a
<blockquote>
<p>b</p>
</blockquote>
</li>
<li>c</li>
</ul>
```

</details>

---

### Example 321

- a
  > b
  ```
  c
  ```
- d

<details>
<summary>Example 321 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
- a
  > b
  ```
  c
  ```
- d
````

**Expected HTML:**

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

### Example 322

- a

<details>
<summary>Example 322 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- a
```

**Expected HTML:**

```html
<ul>
<li>a</li>
</ul>
```

</details>

---

### Example 323

- a
  - b

<details>
<summary>Example 323 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- a
  - b
```

**Expected HTML:**

```html
<ul>
<li>a
<ul>
<li>b</li>
</ul>
</li>
</ul>
```

</details>

---

### Example 324

> ⚠️ **Isolated case** (unclosed fenced code block) — open standalone file: [`isolated_spec_cases/cm_324.md`](./isolated_spec_cases/cm_324.md)

<details>
<summary>Example 324 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
1. ```
   foo
   ```

   bar
````

**Expected HTML:**

```html
<ol>
<li>
<pre><code>foo
</code></pre>
<p>bar</p>
</li>
</ol>
```

</details>

---

### Example 325

* foo
  * bar

  baz

<details>
<summary>Example 325 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
* foo
  * bar

  baz
```

**Expected HTML:**

```html
<ul>
<li>
<p>foo</p>
<ul>
<li>bar</li>
</ul>
<p>baz</p>
</li>
</ul>
```

</details>

---

### Example 326

- a
  - b
  - c

- d
  - e
  - f

<details>
<summary>Example 326 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
- a
  - b
  - c

- d
  - e
  - f
```

**Expected HTML:**

```html
<ul>
<li>
<p>a</p>
<ul>
<li>b</li>
<li>c</li>
</ul>
</li>
<li>
<p>d</p>
<ul>
<li>e</li>
<li>f</li>
</ul>
</li>
</ul>
```

</details>

---

## Inlines

### Example 327

`hi`lo`

<details>
<summary>Example 327 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
`hi`lo`
```

**Expected HTML:**

```html
<p><code>hi</code>lo`</p>
```

</details>

---

## Code spans

### Example 328

`foo`

<details>
<summary>Example 328 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
`foo`
```

**Expected HTML:**

```html
<p><code>foo</code></p>
```

</details>

---

### Example 329

`` foo ` bar ``

<details>
<summary>Example 329 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
`` foo ` bar ``
```

**Expected HTML:**

```html
<p><code>foo ` bar</code></p>
```

</details>

---

### Example 330

` `` `

<details>
<summary>Example 330 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
` `` `
```

**Expected HTML:**

```html
<p><code>``</code></p>
```

</details>

---

### Example 331

`  ``  `

<details>
<summary>Example 331 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
`  ``  `
```

**Expected HTML:**

```html
<p><code> `` </code></p>
```

</details>

---

### Example 332

` a`

<details>
<summary>Example 332 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
` a`
```

**Expected HTML:**

```html
<p><code> a</code></p>
```

</details>

---

### Example 333

` b `

<details>
<summary>Example 333 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
` b `
```

**Expected HTML:**

```html
<p><code> b </code></p>
```

</details>

---

### Example 334

` `
`  `

<details>
<summary>Example 334 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
` `
`  `
```

**Expected HTML:**

```html
<p><code> </code>
<code>  </code></p>
```

</details>

---

### Example 335

``
foo
bar  
baz
``

<details>
<summary>Example 335 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
``
foo
bar  
baz
``
```

**Expected HTML:**

```html
<p><code>foo bar   baz</code></p>
```

</details>

---

### Example 336

``
foo 
``

<details>
<summary>Example 336 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
``
foo 
``
```

**Expected HTML:**

```html
<p><code>foo </code></p>
```

</details>

---

### Example 337

`foo   bar 
baz`

<details>
<summary>Example 337 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
`foo   bar 
baz`
```

**Expected HTML:**

```html
<p><code>foo   bar  baz</code></p>
```

</details>

---

### Example 338

`foo\`bar`

<details>
<summary>Example 338 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
`foo\`bar`
```

**Expected HTML:**

```html
<p><code>foo\</code>bar`</p>
```

</details>

---

### Example 339

``foo`bar``

<details>
<summary>Example 339 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
``foo`bar``
```

**Expected HTML:**

```html
<p><code>foo`bar</code></p>
```

</details>

---

### Example 340

` foo `` bar `

<details>
<summary>Example 340 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
` foo `` bar `
```

**Expected HTML:**

```html
<p><code>foo `` bar</code></p>
```

</details>

---

### Example 341

*foo`*`

<details>
<summary>Example 341 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo`*`
```

**Expected HTML:**

```html
<p>*foo<code>*</code></p>
```

</details>

---

### Example 342

[not a `link](/foo`)

<details>
<summary>Example 342 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[not a `link](/foo`)
```

**Expected HTML:**

```html
<p>[not a <code>link](/foo</code>)</p>
```

</details>

---

### Example 343

`<a href="`">`

<details>
<summary>Example 343 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
`<a href="`">`
```

**Expected HTML:**

```html
<p><code>&lt;a href=&quot;</code>&quot;&gt;`</p>
```

</details>

---

### Example 344

<a href="`">`

<details>
<summary>Example 344 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<a href="`">`
```

**Expected HTML:**

```html
<p><a href="`">`</p>
```

</details>

---

### Example 345

`<https://foo.bar.`baz>`

<details>
<summary>Example 345 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
`<https://foo.bar.`baz>`
```

**Expected HTML:**

```html
<p><code>&lt;https://foo.bar.</code>baz&gt;`</p>
```

</details>

---

### Example 346

<https://foo.bar.`baz>`

<details>
<summary>Example 346 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<https://foo.bar.`baz>`
```

**Expected HTML:**

```html
<p><a href="https://foo.bar.%60baz">https://foo.bar.`baz</a>`</p>
```

</details>

---

### Example 347

```foo``

<details>
<summary>Example 347 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

````markdown
```foo``
````

**Expected HTML:**

````html
<p>```foo``</p>
````

</details>

---

### Example 348

`foo

<details>
<summary>Example 348 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
`foo
```

**Expected HTML:**

```html
<p>`foo</p>
```

</details>

---

### Example 349

`foo``bar``

<details>
<summary>Example 349 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
`foo``bar``
```

**Expected HTML:**

```html
<p>`foo<code>bar</code></p>
```

</details>

---

## Emphasis and strong emphasis

### Example 350

*foo bar*

<details>
<summary>Example 350 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo bar*
```

**Expected HTML:**

```html
<p><em>foo bar</em></p>
```

</details>

---

### Example 351

a * foo bar*

<details>
<summary>Example 351 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
a * foo bar*
```

**Expected HTML:**

```html
<p>a * foo bar*</p>
```

</details>

---

### Example 352

a*"foo"*

<details>
<summary>Example 352 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
a*"foo"*
```

**Expected HTML:**

```html
<p>a*&quot;foo&quot;*</p>
```

</details>

---

### Example 353

* a *

<details>
<summary>Example 353 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
* a *
```

**Expected HTML:**

```html
<p>* a *</p>
```

</details>

---

### Example 354

*$*alpha.

*£*bravo.

*€*charlie.

<details>
<summary>Example 354 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*$*alpha.

*£*bravo.

*€*charlie.
```

**Expected HTML:**

```html
<p>*$*alpha.</p>
<p>*£*bravo.</p>
<p>*€*charlie.</p>
```

</details>

---

### Example 355

foo*bar*

<details>
<summary>Example 355 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo*bar*
```

**Expected HTML:**

```html
<p>foo<em>bar</em></p>
```

</details>

---

### Example 356

5*6*78

<details>
<summary>Example 356 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
5*6*78
```

**Expected HTML:**

```html
<p>5<em>6</em>78</p>
```

</details>

---

### Example 357

_foo bar_

<details>
<summary>Example 357 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_foo bar_
```

**Expected HTML:**

```html
<p><em>foo bar</em></p>
```

</details>

---

### Example 358

_ foo bar_

<details>
<summary>Example 358 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_ foo bar_
```

**Expected HTML:**

```html
<p>_ foo bar_</p>
```

</details>

---

### Example 359

a_"foo"_

<details>
<summary>Example 359 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
a_"foo"_
```

**Expected HTML:**

```html
<p>a_&quot;foo&quot;_</p>
```

</details>

---

### Example 360

foo_bar_

<details>
<summary>Example 360 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo_bar_
```

**Expected HTML:**

```html
<p>foo_bar_</p>
```

</details>

---

### Example 361

5_6_78

<details>
<summary>Example 361 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
5_6_78
```

**Expected HTML:**

```html
<p>5_6_78</p>
```

</details>

---

### Example 362

пристаням_стремятся_

<details>
<summary>Example 362 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
пристаням_стремятся_
```

**Expected HTML:**

```html
<p>пристаням_стремятся_</p>
```

</details>

---

### Example 363

aa_"bb"_cc

<details>
<summary>Example 363 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
aa_"bb"_cc
```

**Expected HTML:**

```html
<p>aa_&quot;bb&quot;_cc</p>
```

</details>

---

### Example 364

foo-_(bar)_

<details>
<summary>Example 364 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo-_(bar)_
```

**Expected HTML:**

```html
<p>foo-<em>(bar)</em></p>
```

</details>

---

### Example 365

_foo*

<details>
<summary>Example 365 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_foo*
```

**Expected HTML:**

```html
<p>_foo*</p>
```

</details>

---

### Example 366

*foo bar *

<details>
<summary>Example 366 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo bar *
```

**Expected HTML:**

```html
<p>*foo bar *</p>
```

</details>

---

### Example 367

*foo bar
*

<details>
<summary>Example 367 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo bar
*
```

**Expected HTML:**

```html
<p>*foo bar
*</p>
```

</details>

---

### Example 368

*(*foo)

<details>
<summary>Example 368 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*(*foo)
```

**Expected HTML:**

```html
<p>*(*foo)</p>
```

</details>

---

### Example 369

*(*foo*)*

<details>
<summary>Example 369 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*(*foo*)*
```

**Expected HTML:**

```html
<p><em>(<em>foo</em>)</em></p>
```

</details>

---

### Example 370

*foo*bar

<details>
<summary>Example 370 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo*bar
```

**Expected HTML:**

```html
<p><em>foo</em>bar</p>
```

</details>

---

### Example 371

_foo bar _

<details>
<summary>Example 371 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_foo bar _
```

**Expected HTML:**

```html
<p>_foo bar _</p>
```

</details>

---

### Example 372

_(_foo)

<details>
<summary>Example 372 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_(_foo)
```

**Expected HTML:**

```html
<p>_(_foo)</p>
```

</details>

---

### Example 373

_(_foo_)_

<details>
<summary>Example 373 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_(_foo_)_
```

**Expected HTML:**

```html
<p><em>(<em>foo</em>)</em></p>
```

</details>

---

### Example 374

_foo_bar

<details>
<summary>Example 374 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_foo_bar
```

**Expected HTML:**

```html
<p>_foo_bar</p>
```

</details>

---

### Example 375

_пристаням_стремятся

<details>
<summary>Example 375 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_пристаням_стремятся
```

**Expected HTML:**

```html
<p>_пристаням_стремятся</p>
```

</details>

---

### Example 376

_foo_bar_baz_

<details>
<summary>Example 376 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_foo_bar_baz_
```

**Expected HTML:**

```html
<p><em>foo_bar_baz</em></p>
```

</details>

---

### Example 377

_(bar)_.

<details>
<summary>Example 377 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_(bar)_.
```

**Expected HTML:**

```html
<p><em>(bar)</em>.</p>
```

</details>

---

### Example 378

**foo bar**

<details>
<summary>Example 378 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**foo bar**
```

**Expected HTML:**

```html
<p><strong>foo bar</strong></p>
```

</details>

---

### Example 379

** foo bar**

<details>
<summary>Example 379 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
** foo bar**
```

**Expected HTML:**

```html
<p>** foo bar**</p>
```

</details>

---

### Example 380

a**"foo"**

<details>
<summary>Example 380 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
a**"foo"**
```

**Expected HTML:**

```html
<p>a**&quot;foo&quot;**</p>
```

</details>

---

### Example 381

foo**bar**

<details>
<summary>Example 381 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo**bar**
```

**Expected HTML:**

```html
<p>foo<strong>bar</strong></p>
```

</details>

---

### Example 382

__foo bar__

<details>
<summary>Example 382 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__foo bar__
```

**Expected HTML:**

```html
<p><strong>foo bar</strong></p>
```

</details>

---

### Example 383

__ foo bar__

<details>
<summary>Example 383 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__ foo bar__
```

**Expected HTML:**

```html
<p>__ foo bar__</p>
```

</details>

---

### Example 384

__
foo bar__

<details>
<summary>Example 384 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__
foo bar__
```

**Expected HTML:**

```html
<p>__
foo bar__</p>
```

</details>

---

### Example 385

a__"foo"__

<details>
<summary>Example 385 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
a__"foo"__
```

**Expected HTML:**

```html
<p>a__&quot;foo&quot;__</p>
```

</details>

---

### Example 386

foo__bar__

<details>
<summary>Example 386 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo__bar__
```

**Expected HTML:**

```html
<p>foo__bar__</p>
```

</details>

---

### Example 387

5__6__78

<details>
<summary>Example 387 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
5__6__78
```

**Expected HTML:**

```html
<p>5__6__78</p>
```

</details>

---

### Example 388

пристаням__стремятся__

<details>
<summary>Example 388 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
пристаням__стремятся__
```

**Expected HTML:**

```html
<p>пристаням__стремятся__</p>
```

</details>

---

### Example 389

__foo, __bar__, baz__

<details>
<summary>Example 389 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__foo, __bar__, baz__
```

**Expected HTML:**

```html
<p><strong>foo, <strong>bar</strong>, baz</strong></p>
```

</details>

---

### Example 390

foo-__(bar)__

<details>
<summary>Example 390 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo-__(bar)__
```

**Expected HTML:**

```html
<p>foo-<strong>(bar)</strong></p>
```

</details>

---

### Example 391

**foo bar **

<details>
<summary>Example 391 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**foo bar **
```

**Expected HTML:**

```html
<p>**foo bar **</p>
```

</details>

---

### Example 392

**(**foo)

<details>
<summary>Example 392 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**(**foo)
```

**Expected HTML:**

```html
<p>**(**foo)</p>
```

</details>

---

### Example 393

*(**foo**)*

<details>
<summary>Example 393 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*(**foo**)*
```

**Expected HTML:**

```html
<p><em>(<strong>foo</strong>)</em></p>
```

</details>

---

### Example 394

**Gomphocarpus (*Gomphocarpus physocarpus*, syn.
*Asclepias physocarpa*)**

<details>
<summary>Example 394 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**Gomphocarpus (*Gomphocarpus physocarpus*, syn.
*Asclepias physocarpa*)**
```

**Expected HTML:**

```html
<p><strong>Gomphocarpus (<em>Gomphocarpus physocarpus</em>, syn.
<em>Asclepias physocarpa</em>)</strong></p>
```

</details>

---

### Example 395

**foo "*bar*" foo**

<details>
<summary>Example 395 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**foo "*bar*" foo**
```

**Expected HTML:**

```html
<p><strong>foo &quot;<em>bar</em>&quot; foo</strong></p>
```

</details>

---

### Example 396

**foo**bar

<details>
<summary>Example 396 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**foo**bar
```

**Expected HTML:**

```html
<p><strong>foo</strong>bar</p>
```

</details>

---

### Example 397

__foo bar __

<details>
<summary>Example 397 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__foo bar __
```

**Expected HTML:**

```html
<p>__foo bar __</p>
```

</details>

---

### Example 398

__(__foo)

<details>
<summary>Example 398 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__(__foo)
```

**Expected HTML:**

```html
<p>__(__foo)</p>
```

</details>

---

### Example 399

_(__foo__)_

<details>
<summary>Example 399 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_(__foo__)_
```

**Expected HTML:**

```html
<p><em>(<strong>foo</strong>)</em></p>
```

</details>

---

### Example 400

__foo__bar

<details>
<summary>Example 400 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__foo__bar
```

**Expected HTML:**

```html
<p>__foo__bar</p>
```

</details>

---

### Example 401

__пристаням__стремятся

<details>
<summary>Example 401 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__пристаням__стремятся
```

**Expected HTML:**

```html
<p>__пристаням__стремятся</p>
```

</details>

---

### Example 402

__foo__bar__baz__

<details>
<summary>Example 402 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__foo__bar__baz__
```

**Expected HTML:**

```html
<p><strong>foo__bar__baz</strong></p>
```

</details>

---

### Example 403

__(bar)__.

<details>
<summary>Example 403 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__(bar)__.
```

**Expected HTML:**

```html
<p><strong>(bar)</strong>.</p>
```

</details>

---

### Example 404

*foo [bar](/url)*

<details>
<summary>Example 404 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo [bar](/url)*
```

**Expected HTML:**

```html
<p><em>foo <a href="/url">bar</a></em></p>
```

</details>

---

### Example 405

*foo
bar*

<details>
<summary>Example 405 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo
bar*
```

**Expected HTML:**

```html
<p><em>foo
bar</em></p>
```

</details>

---

### Example 406

_foo __bar__ baz_

<details>
<summary>Example 406 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_foo __bar__ baz_
```

**Expected HTML:**

```html
<p><em>foo <strong>bar</strong> baz</em></p>
```

</details>

---

### Example 407

_foo _bar_ baz_

<details>
<summary>Example 407 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_foo _bar_ baz_
```

**Expected HTML:**

```html
<p><em>foo <em>bar</em> baz</em></p>
```

</details>

---

### Example 408

__foo_ bar_

<details>
<summary>Example 408 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__foo_ bar_
```

**Expected HTML:**

```html
<p><em><em>foo</em> bar</em></p>
```

</details>

---

### Example 409

*foo *bar**

<details>
<summary>Example 409 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo *bar**
```

**Expected HTML:**

```html
<p><em>foo <em>bar</em></em></p>
```

</details>

---

### Example 410

*foo **bar** baz*

<details>
<summary>Example 410 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo **bar** baz*
```

**Expected HTML:**

```html
<p><em>foo <strong>bar</strong> baz</em></p>
```

</details>

---

### Example 411

*foo**bar**baz*

<details>
<summary>Example 411 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo**bar**baz*
```

**Expected HTML:**

```html
<p><em>foo<strong>bar</strong>baz</em></p>
```

</details>

---

### Example 412

*foo**bar*

<details>
<summary>Example 412 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo**bar*
```

**Expected HTML:**

```html
<p><em>foo**bar</em></p>
```

</details>

---

### Example 413

***foo** bar*

<details>
<summary>Example 413 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
***foo** bar*
```

**Expected HTML:**

```html
<p><em><strong>foo</strong> bar</em></p>
```

</details>

---

### Example 414

*foo **bar***

<details>
<summary>Example 414 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo **bar***
```

**Expected HTML:**

```html
<p><em>foo <strong>bar</strong></em></p>
```

</details>

---

### Example 415

*foo**bar***

<details>
<summary>Example 415 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo**bar***
```

**Expected HTML:**

```html
<p><em>foo<strong>bar</strong></em></p>
```

</details>

---

### Example 416

foo***bar***baz

<details>
<summary>Example 416 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo***bar***baz
```

**Expected HTML:**

```html
<p>foo<em><strong>bar</strong></em>baz</p>
```

</details>

---

### Example 417

foo******bar*********baz

<details>
<summary>Example 417 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo******bar*********baz
```

**Expected HTML:**

```html
<p>foo<strong><strong><strong>bar</strong></strong></strong>***baz</p>
```

</details>

---

### Example 418

*foo **bar *baz* bim** bop*

<details>
<summary>Example 418 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo **bar *baz* bim** bop*
```

**Expected HTML:**

```html
<p><em>foo <strong>bar <em>baz</em> bim</strong> bop</em></p>
```

</details>

---

### Example 419

*foo [*bar*](/url)*

<details>
<summary>Example 419 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo [*bar*](/url)*
```

**Expected HTML:**

```html
<p><em>foo <a href="/url"><em>bar</em></a></em></p>
```

</details>

---

### Example 420

** is not an empty emphasis

<details>
<summary>Example 420 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
** is not an empty emphasis
```

**Expected HTML:**

```html
<p>** is not an empty emphasis</p>
```

</details>

---

### Example 421

**** is not an empty strong emphasis

<details>
<summary>Example 421 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**** is not an empty strong emphasis
```

**Expected HTML:**

```html
<p>**** is not an empty strong emphasis</p>
```

</details>

---

### Example 422

**foo [bar](/url)**

<details>
<summary>Example 422 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**foo [bar](/url)**
```

**Expected HTML:**

```html
<p><strong>foo <a href="/url">bar</a></strong></p>
```

</details>

---

### Example 423

**foo
bar**

<details>
<summary>Example 423 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**foo
bar**
```

**Expected HTML:**

```html
<p><strong>foo
bar</strong></p>
```

</details>

---

### Example 424

__foo _bar_ baz__

<details>
<summary>Example 424 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__foo _bar_ baz__
```

**Expected HTML:**

```html
<p><strong>foo <em>bar</em> baz</strong></p>
```

</details>

---

### Example 425

__foo __bar__ baz__

<details>
<summary>Example 425 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__foo __bar__ baz__
```

**Expected HTML:**

```html
<p><strong>foo <strong>bar</strong> baz</strong></p>
```

</details>

---

### Example 426

____foo__ bar__

<details>
<summary>Example 426 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
____foo__ bar__
```

**Expected HTML:**

```html
<p><strong><strong>foo</strong> bar</strong></p>
```

</details>

---

### Example 427

**foo **bar****

<details>
<summary>Example 427 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**foo **bar****
```

**Expected HTML:**

```html
<p><strong>foo <strong>bar</strong></strong></p>
```

</details>

---

### Example 428

**foo *bar* baz**

<details>
<summary>Example 428 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**foo *bar* baz**
```

**Expected HTML:**

```html
<p><strong>foo <em>bar</em> baz</strong></p>
```

</details>

---

### Example 429

**foo*bar*baz**

<details>
<summary>Example 429 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**foo*bar*baz**
```

**Expected HTML:**

```html
<p><strong>foo<em>bar</em>baz</strong></p>
```

</details>

---

### Example 430

***foo* bar**

<details>
<summary>Example 430 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
***foo* bar**
```

**Expected HTML:**

```html
<p><strong><em>foo</em> bar</strong></p>
```

</details>

---

### Example 431

**foo *bar***

<details>
<summary>Example 431 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**foo *bar***
```

**Expected HTML:**

```html
<p><strong>foo <em>bar</em></strong></p>
```

</details>

---

### Example 432

**foo *bar **baz**
bim* bop**

<details>
<summary>Example 432 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**foo *bar **baz**
bim* bop**
```

**Expected HTML:**

```html
<p><strong>foo <em>bar <strong>baz</strong>
bim</em> bop</strong></p>
```

</details>

---

### Example 433

**foo [*bar*](/url)**

<details>
<summary>Example 433 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**foo [*bar*](/url)**
```

**Expected HTML:**

```html
<p><strong>foo <a href="/url"><em>bar</em></a></strong></p>
```

</details>

---

### Example 434

__ is not an empty emphasis

<details>
<summary>Example 434 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__ is not an empty emphasis
```

**Expected HTML:**

```html
<p>__ is not an empty emphasis</p>
```

</details>

---

### Example 435

____ is not an empty strong emphasis

<details>
<summary>Example 435 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
____ is not an empty strong emphasis
```

**Expected HTML:**

```html
<p>____ is not an empty strong emphasis</p>
```

</details>

---

### Example 436

foo ***

<details>
<summary>Example 436 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo ***
```

**Expected HTML:**

```html
<p>foo ***</p>
```

</details>

---

### Example 437

foo *\**

<details>
<summary>Example 437 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo *\**
```

**Expected HTML:**

```html
<p>foo <em>*</em></p>
```

</details>

---

### Example 438

foo *_*

<details>
<summary>Example 438 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo *_*
```

**Expected HTML:**

```html
<p>foo <em>_</em></p>
```

</details>

---

### Example 439

foo *****

<details>
<summary>Example 439 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo *****
```

**Expected HTML:**

```html
<p>foo *****</p>
```

</details>

---

### Example 440

foo **\***

<details>
<summary>Example 440 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo **\***
```

**Expected HTML:**

```html
<p>foo <strong>*</strong></p>
```

</details>

---

### Example 441

foo **_**

<details>
<summary>Example 441 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo **_**
```

**Expected HTML:**

```html
<p>foo <strong>_</strong></p>
```

</details>

---

### Example 442

**foo*

<details>
<summary>Example 442 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**foo*
```

**Expected HTML:**

```html
<p>*<em>foo</em></p>
```

</details>

---

### Example 443

*foo**

<details>
<summary>Example 443 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo**
```

**Expected HTML:**

```html
<p><em>foo</em>*</p>
```

</details>

---

### Example 444

***foo**

<details>
<summary>Example 444 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
***foo**
```

**Expected HTML:**

```html
<p>*<strong>foo</strong></p>
```

</details>

---

### Example 445

****foo*

<details>
<summary>Example 445 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
****foo*
```

**Expected HTML:**

```html
<p>***<em>foo</em></p>
```

</details>

---

### Example 446

**foo***

<details>
<summary>Example 446 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**foo***
```

**Expected HTML:**

```html
<p><strong>foo</strong>*</p>
```

</details>

---

### Example 447

*foo****

<details>
<summary>Example 447 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo****
```

**Expected HTML:**

```html
<p><em>foo</em>***</p>
```

</details>

---

### Example 448

foo ___

<details>
<summary>Example 448 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo ___
```

**Expected HTML:**

```html
<p>foo ___</p>
```

</details>

---

### Example 449

foo _\__

<details>
<summary>Example 449 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo _\__
```

**Expected HTML:**

```html
<p>foo <em>_</em></p>
```

</details>

---

### Example 450

foo _*_

<details>
<summary>Example 450 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo _*_
```

**Expected HTML:**

```html
<p>foo <em>*</em></p>
```

</details>

---

### Example 451

foo _____

<details>
<summary>Example 451 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo _____
```

**Expected HTML:**

```html
<p>foo _____</p>
```

</details>

---

### Example 452

foo __\___

<details>
<summary>Example 452 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo __\___
```

**Expected HTML:**

```html
<p>foo <strong>_</strong></p>
```

</details>

---

### Example 453

foo __*__

<details>
<summary>Example 453 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo __*__
```

**Expected HTML:**

```html
<p>foo <strong>*</strong></p>
```

</details>

---

### Example 454

__foo_

<details>
<summary>Example 454 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__foo_
```

**Expected HTML:**

```html
<p>_<em>foo</em></p>
```

</details>

---

### Example 455

_foo__

<details>
<summary>Example 455 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_foo__
```

**Expected HTML:**

```html
<p><em>foo</em>_</p>
```

</details>

---

### Example 456

___foo__

<details>
<summary>Example 456 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
___foo__
```

**Expected HTML:**

```html
<p>_<strong>foo</strong></p>
```

</details>

---

### Example 457

____foo_

<details>
<summary>Example 457 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
____foo_
```

**Expected HTML:**

```html
<p>___<em>foo</em></p>
```

</details>

---

### Example 458

__foo___

<details>
<summary>Example 458 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__foo___
```

**Expected HTML:**

```html
<p><strong>foo</strong>_</p>
```

</details>

---

### Example 459

_foo____

<details>
<summary>Example 459 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_foo____
```

**Expected HTML:**

```html
<p><em>foo</em>___</p>
```

</details>

---

### Example 460

**foo**

<details>
<summary>Example 460 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**foo**
```

**Expected HTML:**

```html
<p><strong>foo</strong></p>
```

</details>

---

### Example 461

*_foo_*

<details>
<summary>Example 461 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*_foo_*
```

**Expected HTML:**

```html
<p><em><em>foo</em></em></p>
```

</details>

---

### Example 462

__foo__

<details>
<summary>Example 462 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__foo__
```

**Expected HTML:**

```html
<p><strong>foo</strong></p>
```

</details>

---

### Example 463

_*foo*_

<details>
<summary>Example 463 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_*foo*_
```

**Expected HTML:**

```html
<p><em><em>foo</em></em></p>
```

</details>

---

### Example 464

****foo****

<details>
<summary>Example 464 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
****foo****
```

**Expected HTML:**

```html
<p><strong><strong>foo</strong></strong></p>
```

</details>

---

### Example 465

____foo____

<details>
<summary>Example 465 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
____foo____
```

**Expected HTML:**

```html
<p><strong><strong>foo</strong></strong></p>
```

</details>

---

### Example 466

******foo******

<details>
<summary>Example 466 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
******foo******
```

**Expected HTML:**

```html
<p><strong><strong><strong>foo</strong></strong></strong></p>
```

</details>

---

### Example 467

***foo***

<details>
<summary>Example 467 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
***foo***
```

**Expected HTML:**

```html
<p><em><strong>foo</strong></em></p>
```

</details>

---

### Example 468

_____foo_____

<details>
<summary>Example 468 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_____foo_____
```

**Expected HTML:**

```html
<p><em><strong><strong>foo</strong></strong></em></p>
```

</details>

---

### Example 469

*foo _bar* baz_

<details>
<summary>Example 469 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo _bar* baz_
```

**Expected HTML:**

```html
<p><em>foo _bar</em> baz_</p>
```

</details>

---

### Example 470

*foo __bar *baz bim__ bam*

<details>
<summary>Example 470 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo __bar *baz bim__ bam*
```

**Expected HTML:**

```html
<p><em>foo <strong>bar *baz bim</strong> bam</em></p>
```

</details>

---

### Example 471

**foo **bar baz**

<details>
<summary>Example 471 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**foo **bar baz**
```

**Expected HTML:**

```html
<p>**foo <strong>bar baz</strong></p>
```

</details>

---

### Example 472

*foo *bar baz*

<details>
<summary>Example 472 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo *bar baz*
```

**Expected HTML:**

```html
<p>*foo <em>bar baz</em></p>
```

</details>

---

### Example 473

*[bar*](/url)

<details>
<summary>Example 473 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*[bar*](/url)
```

**Expected HTML:**

```html
<p>*<a href="/url">bar*</a></p>
```

</details>

---

### Example 474

_foo [bar_](/url)

<details>
<summary>Example 474 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_foo [bar_](/url)
```

**Expected HTML:**

```html
<p>_foo <a href="/url">bar_</a></p>
```

</details>

---

### Example 475

*<img src="foo" title="*"/>

<details>
<summary>Example 475 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*<img src="foo" title="*"/>
```

**Expected HTML:**

```html
<p>*<img src="foo" title="*"/></p>
```

</details>

---

### Example 476

**<a href="**">

<details>
<summary>Example 476 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**<a href="**">
```

**Expected HTML:**

```html
<p>**<a href="**"></p>
```

</details>

---

### Example 477

__<a href="__">

<details>
<summary>Example 477 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__<a href="__">
```

**Expected HTML:**

```html
<p>__<a href="__"></p>
```

</details>

---

### Example 478

*a `*`*

<details>
<summary>Example 478 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*a `*`*
```

**Expected HTML:**

```html
<p><em>a <code>*</code></em></p>
```

</details>

---

### Example 479

_a `_`_

<details>
<summary>Example 479 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
_a `_`_
```

**Expected HTML:**

```html
<p><em>a <code>_</code></em></p>
```

</details>

---

### Example 480

**a<https://foo.bar/?q=**>

<details>
<summary>Example 480 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
**a<https://foo.bar/?q=**>
```

**Expected HTML:**

```html
<p>**a<a href="https://foo.bar/?q=**">https://foo.bar/?q=**</a></p>
```

</details>

---

### Example 481

__a<https://foo.bar/?q=__>

<details>
<summary>Example 481 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
__a<https://foo.bar/?q=__>
```

**Expected HTML:**

```html
<p>__a<a href="https://foo.bar/?q=__">https://foo.bar/?q=__</a></p>
```

</details>

---

## Links

### Example 482

[link](/uri "title")

<details>
<summary>Example 482 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](/uri "title")
```

**Expected HTML:**

```html
<p><a href="/uri" title="title">link</a></p>
```

</details>

---

### Example 483

[link](/uri)

<details>
<summary>Example 483 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](/uri)
```

**Expected HTML:**

```html
<p><a href="/uri">link</a></p>
```

</details>

---

### Example 484

[](./target.md)

<details>
<summary>Example 484 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[](./target.md)
```

**Expected HTML:**

```html
<p><a href="./target.md"></a></p>
```

</details>

---

### Example 485

[link]()

<details>
<summary>Example 485 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link]()
```

**Expected HTML:**

```html
<p><a href="">link</a></p>
```

</details>

---

### Example 486

[link](<>)

<details>
<summary>Example 486 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](<>)
```

**Expected HTML:**

```html
<p><a href="">link</a></p>
```

</details>

---

### Example 487

[]()

<details>
<summary>Example 487 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[]()
```

**Expected HTML:**

```html
<p><a href=""></a></p>
```

</details>

---

### Example 488

[link](/my uri)

<details>
<summary>Example 488 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](/my uri)
```

**Expected HTML:**

```html
<p>[link](/my uri)</p>
```

</details>

---

### Example 489

[link](</my uri>)

<details>
<summary>Example 489 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](</my uri>)
```

**Expected HTML:**

```html
<p><a href="/my%20uri">link</a></p>
```

</details>

---

### Example 490

[link](foo
bar)

<details>
<summary>Example 490 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](foo
bar)
```

**Expected HTML:**

```html
<p>[link](foo
bar)</p>
```

</details>

---

### Example 491

[link](<foo
bar>)

<details>
<summary>Example 491 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](<foo
bar>)
```

**Expected HTML:**

```html
<p>[link](<foo
bar>)</p>
```

</details>

---

### Example 492

[a](<b)c>)

<details>
<summary>Example 492 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[a](<b)c>)
```

**Expected HTML:**

```html
<p><a href="b)c">a</a></p>
```

</details>

---

### Example 493

[link](<foo\>)

<details>
<summary>Example 493 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](<foo\>)
```

**Expected HTML:**

```html
<p>[link](&lt;foo&gt;)</p>
```

</details>

---

### Example 494

[a](<b)c
[a](<b)c>
[a](<b>c)

<details>
<summary>Example 494 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[a](<b)c
[a](<b)c>
[a](<b>c)
```

**Expected HTML:**

```html
<p>[a](&lt;b)c
[a](&lt;b)c&gt;
[a](<b>c)</p>
```

</details>

---

### Example 495

[link](\(foo\))

<details>
<summary>Example 495 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](\(foo\))
```

**Expected HTML:**

```html
<p><a href="(foo)">link</a></p>
```

</details>

---

### Example 496

[link](foo(and(bar)))

<details>
<summary>Example 496 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](foo(and(bar)))
```

**Expected HTML:**

```html
<p><a href="foo(and(bar))">link</a></p>
```

</details>

---

### Example 497

[link](foo(and(bar))

<details>
<summary>Example 497 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](foo(and(bar))
```

**Expected HTML:**

```html
<p>[link](foo(and(bar))</p>
```

</details>

---

### Example 498

[link](foo\(and\(bar\))

<details>
<summary>Example 498 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](foo\(and\(bar\))
```

**Expected HTML:**

```html
<p><a href="foo(and(bar)">link</a></p>
```

</details>

---

### Example 499

[link](<foo(and(bar)>)

<details>
<summary>Example 499 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](<foo(and(bar)>)
```

**Expected HTML:**

```html
<p><a href="foo(and(bar)">link</a></p>
```

</details>

---

### Example 500

[link](foo\)\:)

<details>
<summary>Example 500 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](foo\)\:)
```

**Expected HTML:**

```html
<p><a href="foo):">link</a></p>
```

</details>

---

### Example 501

[link](#fragment)

[link](https://example.com#fragment)

[link](https://example.com?foo=3#frag)

<details>
<summary>Example 501 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](#fragment)

[link](https://example.com#fragment)

[link](https://example.com?foo=3#frag)
```

**Expected HTML:**

```html
<p><a href="#fragment">link</a></p>
<p><a href="https://example.com#fragment">link</a></p>
<p><a href="https://example.com?foo=3#frag">link</a></p>
```

</details>

---

### Example 502

[link](foo\bar)

<details>
<summary>Example 502 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](foo\bar)
```

**Expected HTML:**

```html
<p><a href="foo%5Cbar">link</a></p>
```

</details>

---

### Example 503

[link](foo%20b&auml;)

<details>
<summary>Example 503 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](foo%20b&auml;)
```

**Expected HTML:**

```html
<p><a href="foo%20b%C3%A4">link</a></p>
```

</details>

---

### Example 504

[link]("title")

<details>
<summary>Example 504 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link]("title")
```

**Expected HTML:**

```html
<p><a href="%22title%22">link</a></p>
```

</details>

---

### Example 505

[link](/url "title")
[link](/url 'title')
[link](/url (title))

<details>
<summary>Example 505 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](/url "title")
[link](/url 'title')
[link](/url (title))
```

**Expected HTML:**

```html
<p><a href="/url" title="title">link</a>
<a href="/url" title="title">link</a>
<a href="/url" title="title">link</a></p>
```

</details>

---

### Example 506

[link](/url "title \"&quot;")

<details>
<summary>Example 506 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](/url "title \"&quot;")
```

**Expected HTML:**

```html
<p><a href="/url" title="title &quot;&quot;">link</a></p>
```

</details>

---

### Example 507

[link](/url "title")

<details>
<summary>Example 507 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](/url "title")
```

**Expected HTML:**

```html
<p><a href="/url%C2%A0%22title%22">link</a></p>
```

</details>

---

### Example 508

[link](/url "title "and" title")

<details>
<summary>Example 508 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](/url "title "and" title")
```

**Expected HTML:**

```html
<p>[link](/url &quot;title &quot;and&quot; title&quot;)</p>
```

</details>

---

### Example 509

[link](/url 'title "and" title')

<details>
<summary>Example 509 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](/url 'title "and" title')
```

**Expected HTML:**

```html
<p><a href="/url" title="title &quot;and&quot; title">link</a></p>
```

</details>

---

### Example 510

[link](   /uri
  "title"  )

<details>
<summary>Example 510 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link](   /uri
  "title"  )
```

**Expected HTML:**

```html
<p><a href="/uri" title="title">link</a></p>
```

</details>

---

### Example 511

[link] (/uri)

<details>
<summary>Example 511 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link] (/uri)
```

**Expected HTML:**

```html
<p>[link] (/uri)</p>
```

</details>

---

### Example 512

[link [foo [bar]]](/uri)

<details>
<summary>Example 512 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link [foo [bar]]](/uri)
```

**Expected HTML:**

```html
<p><a href="/uri">link [foo [bar]]</a></p>
```

</details>

---

### Example 513

[link] bar](/uri)

<details>
<summary>Example 513 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link] bar](/uri)
```

**Expected HTML:**

```html
<p>[link] bar](/uri)</p>
```

</details>

---

### Example 514

[link [bar](/uri)

<details>
<summary>Example 514 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link [bar](/uri)
```

**Expected HTML:**

```html
<p>[link <a href="/uri">bar</a></p>
```

</details>

---

### Example 515

[link \[bar](/uri)

<details>
<summary>Example 515 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link \[bar](/uri)
```

**Expected HTML:**

```html
<p><a href="/uri">link [bar</a></p>
```

</details>

---

### Example 516

[link *foo **bar** `#`*](/uri)

<details>
<summary>Example 516 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link *foo **bar** `#`*](/uri)
```

**Expected HTML:**

```html
<p><a href="/uri">link <em>foo <strong>bar</strong> <code>#</code></em></a></p>
```

</details>

---

### Example 517

[![moon](moon.jpg)](/uri)

<details>
<summary>Example 517 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[![moon](moon.jpg)](/uri)
```

**Expected HTML:**

```html
<p><a href="/uri"><img src="moon.jpg" alt="moon" /></a></p>
```

</details>

---

### Example 518

[foo [bar](/uri)](/uri)

<details>
<summary>Example 518 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo [bar](/uri)](/uri)
```

**Expected HTML:**

```html
<p>[foo <a href="/uri">bar</a>](/uri)</p>
```

</details>

---

### Example 519

[foo *[bar [baz](/uri)](/uri)*](/uri)

<details>
<summary>Example 519 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo *[bar [baz](/uri)](/uri)*](/uri)
```

**Expected HTML:**

```html
<p>[foo <em>[bar <a href="/uri">baz</a>](/uri)</em>](/uri)</p>
```

</details>

---

### Example 520

![[[foo](uri1)](uri2)](uri3)

<details>
<summary>Example 520 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![[[foo](uri1)](uri2)](uri3)
```

**Expected HTML:**

```html
<p><img src="uri3" alt="[foo](uri2)" /></p>
```

</details>

---

### Example 521

*[foo*](/uri)

<details>
<summary>Example 521 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*[foo*](/uri)
```

**Expected HTML:**

```html
<p>*<a href="/uri">foo*</a></p>
```

</details>

---

### Example 522

[foo *bar](baz*)

<details>
<summary>Example 522 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo *bar](baz*)
```

**Expected HTML:**

```html
<p><a href="baz*">foo *bar</a></p>
```

</details>

---

### Example 523

*foo [bar* baz]

<details>
<summary>Example 523 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo [bar* baz]
```

**Expected HTML:**

```html
<p><em>foo [bar</em> baz]</p>
```

</details>

---

### Example 524

[foo <bar attr="](baz)">

<details>
<summary>Example 524 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo <bar attr="](baz)">
```

**Expected HTML:**

```html
<p>[foo <bar attr="](baz)"></p>
```

</details>

---

### Example 525

[foo`](/uri)`

<details>
<summary>Example 525 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo`](/uri)`
```

**Expected HTML:**

```html
<p>[foo<code>](/uri)</code></p>
```

</details>

---

### Example 526

[foo<https://example.com/?search=](uri)>

<details>
<summary>Example 526 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo<https://example.com/?search=](uri)>
```

**Expected HTML:**

```html
<p>[foo<a href="https://example.com/?search=%5D(uri)">https://example.com/?search=](uri)</a></p>
```

</details>

---

### Example 527

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_527.md`](./isolated_spec_cases/cm_527.md)

<details>
<summary>Example 527 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo][bar]

[bar]: /url "title"
```

**Expected HTML:**

```html
<p><a href="/url" title="title">foo</a></p>
```

</details>

---

### Example 528

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_528.md`](./isolated_spec_cases/cm_528.md)

<details>
<summary>Example 528 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link [foo [bar]]][ref]

[ref]: /uri
```

**Expected HTML:**

```html
<p><a href="/uri">link [foo [bar]]</a></p>
```

</details>

---

### Example 529

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_529.md`](./isolated_spec_cases/cm_529.md)

<details>
<summary>Example 529 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link \[bar][ref]

[ref]: /uri
```

**Expected HTML:**

```html
<p><a href="/uri">link [bar</a></p>
```

</details>

---

### Example 530

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_530.md`](./isolated_spec_cases/cm_530.md)

<details>
<summary>Example 530 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[link *foo **bar** `#`*][ref]

[ref]: /uri
```

**Expected HTML:**

```html
<p><a href="/uri">link <em>foo <strong>bar</strong> <code>#</code></em></a></p>
```

</details>

---

### Example 531

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_531.md`](./isolated_spec_cases/cm_531.md)

<details>
<summary>Example 531 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[![moon](moon.jpg)][ref]

[ref]: /uri
```

**Expected HTML:**

```html
<p><a href="/uri"><img src="moon.jpg" alt="moon" /></a></p>
```

</details>

---

### Example 532

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_532.md`](./isolated_spec_cases/cm_532.md)

<details>
<summary>Example 532 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo [bar](/uri)][ref]

[ref]: /uri
```

**Expected HTML:**

```html
<p>[foo <a href="/uri">bar</a>]<a href="/uri">ref</a></p>
```

</details>

---

### Example 533

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_533.md`](./isolated_spec_cases/cm_533.md)

<details>
<summary>Example 533 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo *bar [baz][ref]*][ref]

[ref]: /uri
```

**Expected HTML:**

```html
<p>[foo <em>bar <a href="/uri">baz</a></em>]<a href="/uri">ref</a></p>
```

</details>

---

### Example 534

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_534.md`](./isolated_spec_cases/cm_534.md)

<details>
<summary>Example 534 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*[foo*][ref]

[ref]: /uri
```

**Expected HTML:**

```html
<p>*<a href="/uri">foo*</a></p>
```

</details>

---

### Example 535

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_535.md`](./isolated_spec_cases/cm_535.md)

<details>
<summary>Example 535 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo *bar][ref]*

[ref]: /uri
```

**Expected HTML:**

```html
<p><a href="/uri">foo *bar</a>*</p>
```

</details>

---

### Example 536

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_536.md`](./isolated_spec_cases/cm_536.md)

<details>
<summary>Example 536 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo <bar attr="][ref]">

[ref]: /uri
```

**Expected HTML:**

```html
<p>[foo <bar attr="][ref]"></p>
```

</details>

---

### Example 537

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_537.md`](./isolated_spec_cases/cm_537.md)

<details>
<summary>Example 537 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo`][ref]`

[ref]: /uri
```

**Expected HTML:**

```html
<p>[foo<code>][ref]</code></p>
```

</details>

---

### Example 538

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_538.md`](./isolated_spec_cases/cm_538.md)

<details>
<summary>Example 538 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo<https://example.com/?search=][ref]>

[ref]: /uri
```

**Expected HTML:**

```html
<p>[foo<a href="https://example.com/?search=%5D%5Bref%5D">https://example.com/?search=][ref]</a></p>
```

</details>

---

### Example 539

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_539.md`](./isolated_spec_cases/cm_539.md)

<details>
<summary>Example 539 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo][BaR]

[bar]: /url "title"
```

**Expected HTML:**

```html
<p><a href="/url" title="title">foo</a></p>
```

</details>

---

### Example 540

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_540.md`](./isolated_spec_cases/cm_540.md)

<details>
<summary>Example 540 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[ẞ]

[SS]: /url
```

**Expected HTML:**

```html
<p><a href="/url">ẞ</a></p>
```

</details>

---

### Example 541

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_541.md`](./isolated_spec_cases/cm_541.md)

<details>
<summary>Example 541 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[Foo
  bar]: /url

[Baz][Foo bar]
```

**Expected HTML:**

```html
<p><a href="/url">Baz</a></p>
```

</details>

---

### Example 542

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_542.md`](./isolated_spec_cases/cm_542.md)

<details>
<summary>Example 542 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo] [bar]

[bar]: /url "title"
```

**Expected HTML:**

```html
<p>[foo] <a href="/url" title="title">bar</a></p>
```

</details>

---

### Example 543

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_543.md`](./isolated_spec_cases/cm_543.md)

<details>
<summary>Example 543 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]
[bar]

[bar]: /url "title"
```

**Expected HTML:**

```html
<p>[foo]
<a href="/url" title="title">bar</a></p>
```

</details>

---

### Example 544

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_544.md`](./isolated_spec_cases/cm_544.md)

<details>
<summary>Example 544 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]: /url1

[foo]: /url2

[bar][foo]
```

**Expected HTML:**

```html
<p><a href="/url1">bar</a></p>
```

</details>

---

### Example 545

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_545.md`](./isolated_spec_cases/cm_545.md)

<details>
<summary>Example 545 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[bar][foo\!]

[foo!]: /url
```

**Expected HTML:**

```html
<p>[bar][foo!]</p>
```

</details>

---

### Example 546

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_546.md`](./isolated_spec_cases/cm_546.md)

<details>
<summary>Example 546 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo][ref[]

[ref[]: /uri
```

**Expected HTML:**

```html
<p>[foo][ref[]</p>
<p>[ref[]: /uri</p>
```

</details>

---

### Example 547

[foo][ref[bar]]

[ref[bar]]: /uri

<details>
<summary>Example 547 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo][ref[bar]]

[ref[bar]]: /uri
```

**Expected HTML:**

```html
<p>[foo][ref[bar]]</p>
<p>[ref[bar]]: /uri</p>
```

</details>

---

### Example 548

[[[foo]]]

[[[foo]]]: /url

<details>
<summary>Example 548 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[[[foo]]]

[[[foo]]]: /url
```

**Expected HTML:**

```html
<p>[[[foo]]]</p>
<p>[[[foo]]]: /url</p>
```

</details>

---

### Example 549

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_549.md`](./isolated_spec_cases/cm_549.md)

<details>
<summary>Example 549 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo][ref\[]

[ref\[]: /uri
```

**Expected HTML:**

```html
<p><a href="/uri">foo</a></p>
```

</details>

---

### Example 550

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_550.md`](./isolated_spec_cases/cm_550.md)

<details>
<summary>Example 550 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[bar\\]: /uri

[bar\\]
```

**Expected HTML:**

```html
<p><a href="/uri">bar\</a></p>
```

</details>

---

### Example 551

[]

[]: /uri

<details>
<summary>Example 551 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[]

[]: /uri
```

**Expected HTML:**

```html
<p>[]</p>
<p>[]: /uri</p>
```

</details>

---

### Example 552

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_552.md`](./isolated_spec_cases/cm_552.md)

<details>
<summary>Example 552 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[
 ]

[
 ]: /uri
```

**Expected HTML:**

```html
<p>[
]</p>
<p>[
]: /uri</p>
```

</details>

---

### Example 553

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_553.md`](./isolated_spec_cases/cm_553.md)

<details>
<summary>Example 553 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo][]

[foo]: /url "title"
```

**Expected HTML:**

```html
<p><a href="/url" title="title">foo</a></p>
```

</details>

---

### Example 554

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_554.md`](./isolated_spec_cases/cm_554.md)

<details>
<summary>Example 554 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[*foo* bar][]

[*foo* bar]: /url "title"
```

**Expected HTML:**

```html
<p><a href="/url" title="title"><em>foo</em> bar</a></p>
```

</details>

---

### Example 555

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_555.md`](./isolated_spec_cases/cm_555.md)

<details>
<summary>Example 555 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[Foo][]

[foo]: /url "title"
```

**Expected HTML:**

```html
<p><a href="/url" title="title">Foo</a></p>
```

</details>

---

### Example 556

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_556.md`](./isolated_spec_cases/cm_556.md)

<details>
<summary>Example 556 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo] 
[]

[foo]: /url "title"
```

**Expected HTML:**

```html
<p><a href="/url" title="title">foo</a>
[]</p>
```

</details>

---

### Example 557

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_557.md`](./isolated_spec_cases/cm_557.md)

<details>
<summary>Example 557 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]

[foo]: /url "title"
```

**Expected HTML:**

```html
<p><a href="/url" title="title">foo</a></p>
```

</details>

---

### Example 558

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_558.md`](./isolated_spec_cases/cm_558.md)

<details>
<summary>Example 558 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[*foo* bar]

[*foo* bar]: /url "title"
```

**Expected HTML:**

```html
<p><a href="/url" title="title"><em>foo</em> bar</a></p>
```

</details>

---

### Example 559

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_559.md`](./isolated_spec_cases/cm_559.md)

<details>
<summary>Example 559 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[[*foo* bar]]

[*foo* bar]: /url "title"
```

**Expected HTML:**

```html
<p>[<a href="/url" title="title"><em>foo</em> bar</a>]</p>
```

</details>

---

### Example 560

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_560.md`](./isolated_spec_cases/cm_560.md)

<details>
<summary>Example 560 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[[bar [foo]

[foo]: /url
```

**Expected HTML:**

```html
<p>[[bar <a href="/url">foo</a></p>
```

</details>

---

### Example 561

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_561.md`](./isolated_spec_cases/cm_561.md)

<details>
<summary>Example 561 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[Foo]

[foo]: /url "title"
```

**Expected HTML:**

```html
<p><a href="/url" title="title">Foo</a></p>
```

</details>

---

### Example 562

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_562.md`](./isolated_spec_cases/cm_562.md)

<details>
<summary>Example 562 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo] bar

[foo]: /url
```

**Expected HTML:**

```html
<p><a href="/url">foo</a> bar</p>
```

</details>

---

### Example 563

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_563.md`](./isolated_spec_cases/cm_563.md)

<details>
<summary>Example 563 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
\[foo]

[foo]: /url "title"
```

**Expected HTML:**

```html
<p>[foo]</p>
```

</details>

---

### Example 564

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_564.md`](./isolated_spec_cases/cm_564.md)

<details>
<summary>Example 564 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo*]: /url

*[foo*]
```

**Expected HTML:**

```html
<p>*<a href="/url">foo*</a></p>
```

</details>

---

### Example 565

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_565.md`](./isolated_spec_cases/cm_565.md)

<details>
<summary>Example 565 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo][bar]

[foo]: /url1
[bar]: /url2
```

**Expected HTML:**

```html
<p><a href="/url2">foo</a></p>
```

</details>

---

### Example 566

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_566.md`](./isolated_spec_cases/cm_566.md)

<details>
<summary>Example 566 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo][]

[foo]: /url1
```

**Expected HTML:**

```html
<p><a href="/url1">foo</a></p>
```

</details>

---

### Example 567

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_567.md`](./isolated_spec_cases/cm_567.md)

<details>
<summary>Example 567 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo]()

[foo]: /url1
```

**Expected HTML:**

```html
<p><a href="">foo</a></p>
```

</details>

---

### Example 568

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_568.md`](./isolated_spec_cases/cm_568.md)

<details>
<summary>Example 568 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo](not a link)

[foo]: /url1
```

**Expected HTML:**

```html
<p><a href="/url1">foo</a>(not a link)</p>
```

</details>

---

### Example 569

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_569.md`](./isolated_spec_cases/cm_569.md)

<details>
<summary>Example 569 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo][bar][baz]

[baz]: /url
```

**Expected HTML:**

```html
<p>[foo]<a href="/url">bar</a></p>
```

</details>

---

### Example 570

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_570.md`](./isolated_spec_cases/cm_570.md)

<details>
<summary>Example 570 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo][bar][baz]

[baz]: /url1
[bar]: /url2
```

**Expected HTML:**

```html
<p><a href="/url2">foo</a><a href="/url1">baz</a></p>
```

</details>

---

### Example 571

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_571.md`](./isolated_spec_cases/cm_571.md)

<details>
<summary>Example 571 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
[foo][bar][baz]

[baz]: /url1
[foo]: /url2
```

**Expected HTML:**

```html
<p>[foo]<a href="/url1">bar</a></p>
```

</details>

---

## Images

### Example 572

![foo](/url "title")

<details>
<summary>Example 572 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![foo](/url "title")
```

**Expected HTML:**

```html
<p><img src="/url" alt="foo" title="title" /></p>
```

</details>

---

### Example 573

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_573.md`](./isolated_spec_cases/cm_573.md)

<details>
<summary>Example 573 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![foo *bar*]

[foo *bar*]: train.jpg "train & tracks"
```

**Expected HTML:**

```html
<p><img src="train.jpg" alt="foo bar" title="train &amp; tracks" /></p>
```

</details>

---

### Example 574

![foo ![bar](/url)](/url2)

<details>
<summary>Example 574 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![foo ![bar](/url)](/url2)
```

**Expected HTML:**

```html
<p><img src="/url2" alt="foo bar" /></p>
```

</details>

---

### Example 575

![foo [bar](/url)](/url2)

<details>
<summary>Example 575 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![foo [bar](/url)](/url2)
```

**Expected HTML:**

```html
<p><img src="/url2" alt="foo bar" /></p>
```

</details>

---

### Example 576

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_576.md`](./isolated_spec_cases/cm_576.md)

<details>
<summary>Example 576 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![foo *bar*][]

[foo *bar*]: train.jpg "train & tracks"
```

**Expected HTML:**

```html
<p><img src="train.jpg" alt="foo bar" title="train &amp; tracks" /></p>
```

</details>

---

### Example 577

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_577.md`](./isolated_spec_cases/cm_577.md)

<details>
<summary>Example 577 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![foo *bar*][foobar]

[FOOBAR]: train.jpg "train & tracks"
```

**Expected HTML:**

```html
<p><img src="train.jpg" alt="foo bar" title="train &amp; tracks" /></p>
```

</details>

---

### Example 578

![foo](train.jpg)

<details>
<summary>Example 578 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![foo](train.jpg)
```

**Expected HTML:**

```html
<p><img src="train.jpg" alt="foo" /></p>
```

</details>

---

### Example 579

My ![foo bar](/path/to/train.jpg  "title"   )

<details>
<summary>Example 579 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
My ![foo bar](/path/to/train.jpg  "title"   )
```

**Expected HTML:**

```html
<p>My <img src="/path/to/train.jpg" alt="foo bar" title="title" /></p>
```

</details>

---

### Example 580

![foo](<url>)

<details>
<summary>Example 580 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![foo](<url>)
```

**Expected HTML:**

```html
<p><img src="url" alt="foo" /></p>
```

</details>

---

### Example 581

![](/url)

<details>
<summary>Example 581 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![](/url)
```

**Expected HTML:**

```html
<p><img src="/url" alt="" /></p>
```

</details>

---

### Example 582

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_582.md`](./isolated_spec_cases/cm_582.md)

<details>
<summary>Example 582 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![foo][bar]

[bar]: /url
```

**Expected HTML:**

```html
<p><img src="/url" alt="foo" /></p>
```

</details>

---

### Example 583

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_583.md`](./isolated_spec_cases/cm_583.md)

<details>
<summary>Example 583 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![foo][bar]

[BAR]: /url
```

**Expected HTML:**

```html
<p><img src="/url" alt="foo" /></p>
```

</details>

---

### Example 584

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_584.md`](./isolated_spec_cases/cm_584.md)

<details>
<summary>Example 584 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![foo][]

[foo]: /url "title"
```

**Expected HTML:**

```html
<p><img src="/url" alt="foo" title="title" /></p>
```

</details>

---

### Example 585

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_585.md`](./isolated_spec_cases/cm_585.md)

<details>
<summary>Example 585 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![*foo* bar][]

[*foo* bar]: /url "title"
```

**Expected HTML:**

```html
<p><img src="/url" alt="foo bar" title="title" /></p>
```

</details>

---

### Example 586

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_586.md`](./isolated_spec_cases/cm_586.md)

<details>
<summary>Example 586 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![Foo][]

[foo]: /url "title"
```

**Expected HTML:**

```html
<p><img src="/url" alt="Foo" title="title" /></p>
```

</details>

---

### Example 587

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_587.md`](./isolated_spec_cases/cm_587.md)

<details>
<summary>Example 587 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![foo] 
[]

[foo]: /url "title"
```

**Expected HTML:**

```html
<p><img src="/url" alt="foo" title="title" />
[]</p>
```

</details>

---

### Example 588

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_588.md`](./isolated_spec_cases/cm_588.md)

<details>
<summary>Example 588 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![foo]

[foo]: /url "title"
```

**Expected HTML:**

```html
<p><img src="/url" alt="foo" title="title" /></p>
```

</details>

---

### Example 589

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_589.md`](./isolated_spec_cases/cm_589.md)

<details>
<summary>Example 589 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![*foo* bar]

[*foo* bar]: /url "title"
```

**Expected HTML:**

```html
<p><img src="/url" alt="foo bar" title="title" /></p>
```

</details>

---

### Example 590

![[foo]]

[[foo]]: /url "title"

<details>
<summary>Example 590 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![[foo]]

[[foo]]: /url "title"
```

**Expected HTML:**

```html
<p>![[foo]]</p>
<p>[[foo]]: /url &quot;title&quot;</p>
```

</details>

---

### Example 591

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_591.md`](./isolated_spec_cases/cm_591.md)

<details>
<summary>Example 591 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
![Foo]

[foo]: /url "title"
```

**Expected HTML:**

```html
<p><img src="/url" alt="Foo" title="title" /></p>
```

</details>

---

### Example 592

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_592.md`](./isolated_spec_cases/cm_592.md)

<details>
<summary>Example 592 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
!\[foo]

[foo]: /url "title"
```

**Expected HTML:**

```html
<p>![foo]</p>
```

</details>

---

### Example 593

> ⚠️ **Isolated case** (contains link reference definition) — open standalone file: [`isolated_spec_cases/cm_593.md`](./isolated_spec_cases/cm_593.md)

<details>
<summary>Example 593 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
\![foo]

[foo]: /url "title"
```

**Expected HTML:**

```html
<p>!<a href="/url" title="title">foo</a></p>
```

</details>

---

## Autolinks

### Example 594

<http://foo.bar.baz>

<details>
<summary>Example 594 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<http://foo.bar.baz>
```

**Expected HTML:**

```html
<p><a href="http://foo.bar.baz">http://foo.bar.baz</a></p>
```

</details>

---

### Example 595

<https://foo.bar.baz/test?q=hello&id=22&boolean>

<details>
<summary>Example 595 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<https://foo.bar.baz/test?q=hello&id=22&boolean>
```

**Expected HTML:**

```html
<p><a href="https://foo.bar.baz/test?q=hello&amp;id=22&amp;boolean">https://foo.bar.baz/test?q=hello&amp;id=22&amp;boolean</a></p>
```

</details>

---

### Example 596

<irc://foo.bar:2233/baz>

<details>
<summary>Example 596 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<irc://foo.bar:2233/baz>
```

**Expected HTML:**

```html
<p><a href="irc://foo.bar:2233/baz">irc://foo.bar:2233/baz</a></p>
```

</details>

---

### Example 597

<MAILTO:FOO@BAR.BAZ>

<details>
<summary>Example 597 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<MAILTO:FOO@BAR.BAZ>
```

**Expected HTML:**

```html
<p><a href="MAILTO:FOO@BAR.BAZ">MAILTO:FOO@BAR.BAZ</a></p>
```

</details>

---

### Example 598

<a+b+c:d>

<details>
<summary>Example 598 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<a+b+c:d>
```

**Expected HTML:**

```html
<p><a href="a+b+c:d">a+b+c:d</a></p>
```

</details>

---

### Example 599

<made-up-scheme://foo,bar>

<details>
<summary>Example 599 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<made-up-scheme://foo,bar>
```

**Expected HTML:**

```html
<p><a href="made-up-scheme://foo,bar">made-up-scheme://foo,bar</a></p>
```

</details>

---

### Example 600

<https://../>

<details>
<summary>Example 600 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<https://../>
```

**Expected HTML:**

```html
<p><a href="https://../">https://../</a></p>
```

</details>

---

### Example 601

<localhost:5001/foo>

<details>
<summary>Example 601 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<localhost:5001/foo>
```

**Expected HTML:**

```html
<p><a href="localhost:5001/foo">localhost:5001/foo</a></p>
```

</details>

---

### Example 602

<https://foo.bar/baz bim>

<details>
<summary>Example 602 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<https://foo.bar/baz bim>
```

**Expected HTML:**

```html
<p>&lt;https://foo.bar/baz bim&gt;</p>
```

</details>

---

### Example 603

<https://example.com/\[\>

<details>
<summary>Example 603 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<https://example.com/\[\>
```

**Expected HTML:**

```html
<p><a href="https://example.com/%5C%5B%5C">https://example.com/\[\</a></p>
```

</details>

---

### Example 604

<foo@bar.example.com>

<details>
<summary>Example 604 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<foo@bar.example.com>
```

**Expected HTML:**

```html
<p><a href="mailto:foo@bar.example.com">foo@bar.example.com</a></p>
```

</details>

---

### Example 605

<foo+special@Bar.baz-bar0.com>

<details>
<summary>Example 605 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<foo+special@Bar.baz-bar0.com>
```

**Expected HTML:**

```html
<p><a href="mailto:foo+special@Bar.baz-bar0.com">foo+special@Bar.baz-bar0.com</a></p>
```

</details>

---

### Example 606

<foo\+@bar.example.com>

<details>
<summary>Example 606 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<foo\+@bar.example.com>
```

**Expected HTML:**

```html
<p>&lt;foo+@bar.example.com&gt;</p>
```

</details>

---

### Example 607

<>

<details>
<summary>Example 607 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<>
```

**Expected HTML:**

```html
<p>&lt;&gt;</p>
```

</details>

---

### Example 608

< https://foo.bar >

<details>
<summary>Example 608 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
< https://foo.bar >
```

**Expected HTML:**

```html
<p>&lt; https://foo.bar &gt;</p>
```

</details>

---

### Example 609

<m:abc>

<details>
<summary>Example 609 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<m:abc>
```

**Expected HTML:**

```html
<p>&lt;m:abc&gt;</p>
```

</details>

---

### Example 610

<foo.bar.baz>

<details>
<summary>Example 610 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<foo.bar.baz>
```

**Expected HTML:**

```html
<p>&lt;foo.bar.baz&gt;</p>
```

</details>

---

### Example 611

https://example.com

<details>
<summary>Example 611 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
https://example.com
```

**Expected HTML:**

```html
<p>https://example.com</p>
```

</details>

---

### Example 612

foo@bar.example.com

<details>
<summary>Example 612 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo@bar.example.com
```

**Expected HTML:**

```html
<p>foo@bar.example.com</p>
```

</details>

---

## Raw HTML

### Example 613

> ⚠️ **Isolated case** (section 'Raw HTML' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_613.md`](./isolated_spec_cases/cm_613.md)

<details>
<summary>Example 613 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<a><bab><c2c>
```

**Expected HTML:**

```html
<p><a><bab><c2c></p>
```

</details>

---

### Example 614

> ⚠️ **Isolated case** (section 'Raw HTML' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_614.md`](./isolated_spec_cases/cm_614.md)

<details>
<summary>Example 614 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<a/><b2/>
```

**Expected HTML:**

```html
<p><a/><b2/></p>
```

</details>

---

### Example 615

> ⚠️ **Isolated case** (section 'Raw HTML' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_615.md`](./isolated_spec_cases/cm_615.md)

<details>
<summary>Example 615 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<a  /><b2
data="foo" >
```

**Expected HTML:**

```html
<p><a  /><b2
data="foo" ></p>
```

</details>

---

### Example 616

> ⚠️ **Isolated case** (section 'Raw HTML' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_616.md`](./isolated_spec_cases/cm_616.md)

<details>
<summary>Example 616 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<a foo="bar" bam = 'baz <em>"</em>'
_boolean zoop:33=zoop:33 />
```

**Expected HTML:**

```html
<p><a foo="bar" bam = 'baz <em>"</em>'
_boolean zoop:33=zoop:33 /></p>
```

</details>

---

### Example 617

> ⚠️ **Isolated case** (section 'Raw HTML' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_617.md`](./isolated_spec_cases/cm_617.md)

<details>
<summary>Example 617 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo <responsive-image src="foo.jpg" />
```

**Expected HTML:**

```html
<p>Foo <responsive-image src="foo.jpg" /></p>
```

</details>

---

### Example 618

> ⚠️ **Isolated case** (section 'Raw HTML' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_618.md`](./isolated_spec_cases/cm_618.md)

<details>
<summary>Example 618 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<33> <__>
```

**Expected HTML:**

```html
<p>&lt;33&gt; &lt;__&gt;</p>
```

</details>

---

### Example 619

> ⚠️ **Isolated case** (section 'Raw HTML' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_619.md`](./isolated_spec_cases/cm_619.md)

<details>
<summary>Example 619 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<a h*#ref="hi">
```

**Expected HTML:**

```html
<p>&lt;a h*#ref=&quot;hi&quot;&gt;</p>
```

</details>

---

### Example 620

> ⚠️ **Isolated case** (section 'Raw HTML' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_620.md`](./isolated_spec_cases/cm_620.md)

<details>
<summary>Example 620 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<a href="hi'> <a href=hi'>
```

**Expected HTML:**

```html
<p>&lt;a href=&quot;hi'&gt; &lt;a href=hi'&gt;</p>
```

</details>

---

### Example 621

> ⚠️ **Isolated case** (section 'Raw HTML' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_621.md`](./isolated_spec_cases/cm_621.md)

<details>
<summary>Example 621 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
< a><
foo><bar/ >
<foo bar=baz
bim!bop />
```

**Expected HTML:**

```html
<p>&lt; a&gt;&lt;
foo&gt;&lt;bar/ &gt;
&lt;foo bar=baz
bim!bop /&gt;</p>
```

</details>

---

### Example 622

> ⚠️ **Isolated case** (section 'Raw HTML' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_622.md`](./isolated_spec_cases/cm_622.md)

<details>
<summary>Example 622 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<a href='bar'title=title>
```

**Expected HTML:**

```html
<p>&lt;a href='bar'title=title&gt;</p>
```

</details>

---

### Example 623

> ⚠️ **Isolated case** (section 'Raw HTML' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_623.md`](./isolated_spec_cases/cm_623.md)

<details>
<summary>Example 623 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
</a></foo >
```

**Expected HTML:**

```html
<p></a></foo ></p>
```

</details>

---

### Example 624

> ⚠️ **Isolated case** (section 'Raw HTML' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_624.md`](./isolated_spec_cases/cm_624.md)

<details>
<summary>Example 624 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
</a href="foo">
```

**Expected HTML:**

```html
<p>&lt;/a href=&quot;foo&quot;&gt;</p>
```

</details>

---

### Example 625

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_625.md`](./isolated_spec_cases/cm_625.md)

<details>
<summary>Example 625 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo <!-- this is a --
comment - with hyphens -->
```

**Expected HTML:**

```html
<p>foo <!-- this is a --
comment - with hyphens --></p>
```

</details>

---

### Example 626

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_626.md`](./isolated_spec_cases/cm_626.md)

<details>
<summary>Example 626 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo <!--> foo -->

foo <!---> foo -->
```

**Expected HTML:**

```html
<p>foo <!--> foo --&gt;</p>
<p>foo <!---> foo --&gt;</p>
```

</details>

---

### Example 627

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_627.md`](./isolated_spec_cases/cm_627.md)

<details>
<summary>Example 627 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo <?php echo $a; ?>
```

**Expected HTML:**

```html
<p>foo <?php echo $a; ?></p>
```

</details>

---

### Example 628

> ⚠️ **Isolated case** (section 'Raw HTML' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_628.md`](./isolated_spec_cases/cm_628.md)

<details>
<summary>Example 628 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo <!ELEMENT br EMPTY>
```

**Expected HTML:**

```html
<p>foo <!ELEMENT br EMPTY></p>
```

</details>

---

### Example 629

> ⚠️ **Isolated case** (raw HTML block/comment/script tag) — open standalone file: [`isolated_spec_cases/cm_629.md`](./isolated_spec_cases/cm_629.md)

<details>
<summary>Example 629 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo <![CDATA[>&<]]>
```

**Expected HTML:**

```html
<p>foo <![CDATA[>&<]]></p>
```

</details>

---

### Example 630

> ⚠️ **Isolated case** (section 'Raw HTML' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_630.md`](./isolated_spec_cases/cm_630.md)

<details>
<summary>Example 630 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo <a href="&ouml;">
```

**Expected HTML:**

```html
<p>foo <a href="&ouml;"></p>
```

</details>

---

### Example 631

> ⚠️ **Isolated case** (section 'Raw HTML' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_631.md`](./isolated_spec_cases/cm_631.md)

<details>
<summary>Example 631 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo <a href="\*">
```

**Expected HTML:**

```html
<p>foo <a href="\*"></p>
```

</details>

---

### Example 632

> ⚠️ **Isolated case** (section 'Raw HTML' (global ref/HTML side-effects)) — open standalone file: [`isolated_spec_cases/cm_632.md`](./isolated_spec_cases/cm_632.md)

<details>
<summary>Example 632 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<a href="\"">
```

**Expected HTML:**

```html
<p>&lt;a href=&quot;&quot;&quot;&gt;</p>
```

</details>

---

## Hard line breaks

### Example 633

foo  
baz

<details>
<summary>Example 633 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo  
baz
```

**Expected HTML:**

```html
<p>foo<br />
baz</p>
```

</details>

---

### Example 634

foo\
baz

<details>
<summary>Example 634 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo\
baz
```

**Expected HTML:**

```html
<p>foo<br />
baz</p>
```

</details>

---

### Example 635

foo       
baz

<details>
<summary>Example 635 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo       
baz
```

**Expected HTML:**

```html
<p>foo<br />
baz</p>
```

</details>

---

### Example 636

foo  
     bar

<details>
<summary>Example 636 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo  
     bar
```

**Expected HTML:**

```html
<p>foo<br />
bar</p>
```

</details>

---

### Example 637

foo\
     bar

<details>
<summary>Example 637 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo\
     bar
```

**Expected HTML:**

```html
<p>foo<br />
bar</p>
```

</details>

---

### Example 638

*foo  
bar*

<details>
<summary>Example 638 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo  
bar*
```

**Expected HTML:**

```html
<p><em>foo<br />
bar</em></p>
```

</details>

---

### Example 639

*foo\
bar*

<details>
<summary>Example 639 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
*foo\
bar*
```

**Expected HTML:**

```html
<p><em>foo<br />
bar</em></p>
```

</details>

---

### Example 640

`code  
span`

<details>
<summary>Example 640 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
`code  
span`
```

**Expected HTML:**

```html
<p><code>code   span</code></p>
```

</details>

---

### Example 641

`code\
span`

<details>
<summary>Example 641 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
`code\
span`
```

**Expected HTML:**

```html
<p><code>code\ span</code></p>
```

</details>

---

### Example 642

<a href="foo  
bar">

<details>
<summary>Example 642 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<a href="foo  
bar">
```

**Expected HTML:**

```html
<p><a href="foo  
bar"></p>
```

</details>

---

### Example 643

<a href="foo\
bar">

<details>
<summary>Example 643 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
<a href="foo\
bar">
```

**Expected HTML:**

```html
<p><a href="foo\
bar"></p>
```

</details>

---

### Example 644

foo\

<details>
<summary>Example 644 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo\
```

**Expected HTML:**

```html
<p>foo\</p>
```

</details>

---

### Example 645

foo  

<details>
<summary>Example 645 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo  
```

**Expected HTML:**

```html
<p>foo</p>
```

</details>

---

### Example 646

### foo\

<details>
<summary>Example 646 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
### foo\
```

**Expected HTML:**

```html
<h3>foo\</h3>
```

</details>

---

### Example 647

### foo  

<details>
<summary>Example 647 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
### foo  
```

**Expected HTML:**

```html
<h3>foo</h3>
```

</details>

---

## Soft line breaks

### Example 648

foo
baz

<details>
<summary>Example 648 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo
baz
```

**Expected HTML:**

```html
<p>foo
baz</p>
```

</details>

---

### Example 649

foo 
 baz

<details>
<summary>Example 649 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
foo 
 baz
```

**Expected HTML:**

```html
<p>foo
baz</p>
```

</details>

---

## Textual content

### Example 650

hello $.;'there

<details>
<summary>Example 650 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
hello $.;'there
```

**Expected HTML:**

```html
<p>hello $.;'there</p>
```

</details>

---

### Example 651

Foo χρῆν

<details>
<summary>Example 651 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Foo χρῆν
```

**Expected HTML:**

```html
<p>Foo χρῆν</p>
```

</details>

---

### Example 652

Multiple     spaces

<details>
<summary>Example 652 — Raw Markdown & Expected HTML</summary>

**Input Markdown (tabs shown as `→` in note if present):**

```markdown
Multiple     spaces
```

**Expected HTML:**

```html
<p>Multiple     spaces</p>
```

</details>

---
