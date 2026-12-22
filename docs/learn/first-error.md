---
title: Fix your first error
hide:
  - toc
  - navigation
---

[LaTeX for Academic Writing](../index.md) / [Learn](index.md) / Beginner 3 of 9

# Fix your first error

LaTeX stops when it cannot understand a line. The message names the problem and the line. You will break a working file on purpose, read the message and repair it.

## Break a copy

Start from your copy of the [first document](../first-document.md). Change the sentence line to this, with a misspelled command:

```latex
--8<-- "examples/errors/undefined-control-sequence/main.tex"
```

Compile. The log shows:

```text
! Undefined control sequence.
l.3 We invited 80 students. Of these, \textbff
                                              {48} replied (60\%).
```

## Read the message

| Part | Meaning |
|---|---|
| `!` | An error starts here. |
| `Undefined control sequence` | LaTeX met a command it does not know. |
| `l.3` | It noticed the problem on line 3. |
| The line break after `\textbff` | The text before the break is where it stopped. |

In Overleaf, open the logs next to the **Recompile** button. On your computer, open `main.log` or read the terminal.

## Fix it and check again

1. Check the spelling. The command is `\textbf`.
2. If the spelling is right, check whether the command needs a package.

Correct the line, compile and look for a bold **48** on the page. Fix the first error before reading any later ones: one mistake can produce many messages.

## Try a second one

Remove the closing brace from `\section{Sample}` and compile. Which line does LaTeX name, and is it the line you changed? Restore the brace.

A missing brace or `\end{...}` is often reported later than where you made it. Look at the named line **and the lines above it**.

[All common errors](troubleshooting.md) lists each message with its fix.

<fieldset class="quiz" markdown="0">
<legend>Quick check</legend>
<p>The log shows five errors. Where do you start?</p>
<label class="no"><input type="radio" name="quiz2"><span>The last one</span><small>✗ No. Later messages are often caused by an earlier one.</small></label>
<label class="ok"><input type="radio" name="quiz2"><span>The first one</span><small>✓ Yes. Fix it, compile again, then read what is left.</small></label>
<label class="no"><input type="radio" name="quiz2"><span>Whichever looks easiest</span><small>✗ You may be chasing a side effect. Start with the first.</small></label>
</fieldset>

---

[Read an equation →](../read-an-equation.md)

Previous · [Write a paragraph](../write-a-paragraph.md)

[Go Deeper · Final checks](../go-deeper.md#checks) · [Troubleshooting](troubleshooting.md)
