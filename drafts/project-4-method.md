# Step 4. Explain the method

*Draft for review. Not published.* · [Project overview](project-0-overview.md)

**In short:** write the equation, then explain **every** symbol in it. Tell readers how to read the coefficient.

**Start with:** [step-4-start.zip](files/project/step-4-start.zip), or your own files from step 3.

Everything in this step goes into `sections/method.tex`, below the heading.

## Do it

**1. Write the model.**

```latex
We estimate
\begin{equation}
  y_{it} = \beta x_{it} + \mu_i + \lambda_t + \varepsilon_{it},
  \label{eq:model}
\end{equation}
```

The formula is part of the sentence. That is why it ends with a comma, and why the next line starts with *where*.

**2. Explain the symbols,** in the order in which they appear:

```latex
where $y_{it}$ is life expectancy in country $i$ and year $t$, and
$x_{it}$ is the natural logarithm of GDP per person. The country
effect $\mu_i$ stands for everything about a country that does not
change over time, such as its location. The year effect $\lambda_t$
stands for changes that all countries share, such as new medicines.
The error term is $\varepsilon_{it}$.
```

**3. Say what you do with the equation.**

```latex
We estimate equation~\eqref{eq:model} in three steps. First, we use
one constant instead of the two effects. Then we add $\mu_i$, and
finally $\lambda_t$.
```

These are the three columns of the table in step 5.

**4. Make the coefficient easy to read.** Few people can picture one unit of a logarithm. Everybody can picture twice the income:

```latex
\begin{equation}
  \beta \ln(2x) - \beta \ln(x) = \beta \ln 2
  \approx 0.69\,\beta .
  \label{eq:double}
\end{equation}
```

**5. Name the standard errors, and say why.**

```latex
Observations from the same country are not independent of each other.
We therefore cluster the standard errors by country.
```

## You should see

![The method section with equations (1) and (2) and an explanation of each symbol.](images/project-4.png)

## Check

- [ ] Every symbol is explained: $y$, $x$, $\beta$, $\mu$, $\lambda$, $\varepsilon$, $i$, $t$.
- [ ] The same thing has the same symbol everywhere.
- [ ] You refer to equations by name, with `\eqref`.
- [ ] The text says which standard errors you use.
- [ ] The words fit the method. Without a design that shows causes, avoid *effect of income*. The names *country effects* and *year effects* are fine: they are technical terms.

## If something goes wrong

| What you see | Fix |
| --- | --- |
| `Missing $ inserted.` | A symbol in the text has no `$`. Or there is an empty line inside `equation` |
| Only the *i* is lowered, not the *t* | `y_{it}` |
| `Undefined control sequence.` at `\eqref` | `amsmath` is missing in `main.tex` |
| "where" starts a new paragraph | Delete the empty line after `\end{equation}` |

**Next:** [Step 5. Show the results](project-5-results.md)
