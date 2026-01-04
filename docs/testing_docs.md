# Statistické testy v KMA-PAS

Tento dokument obsahuje přehled všech statistických testů dostupných v modulu `testing.py` s tabulkami pro interpretaci výsledků.

---

## Obsah

1. [Testy normality](#testy-normality)
   - [Shapiro-Wilk test](#shapiro-wilk-test-shapiro_test)
   - [Lilliefors test](#lilliefors-test-lillie_test)
   - [Anderson-Darling test](#anderson-darling-test-anderson_test)
   - [Kolmogorov-Smirnov test](#kolmogorov-smirnov-test-ks_test)
   - [Porovnání testů normality](#porovnání-testů-normality)
2. [Testy porovnání průměrů](#testy-porovnání-průměrů)
   - [t-test](#t-test-t_test)
   - [Wilcoxon test](#wilcoxon-test-wilcox_test)
3. [Test shody rozptylů](#test-shody-rozptylů)
   - [F-test](#f-test-var_test)
4. [Testy nezávislosti](#testy-nezávislosti)
   - [Chi-kvadrát test](#chi-kvadrát-test-chi2_test)
   - [Cramérovo V](#cramérovo-v-cramers_v)

---

## Testy normality

### Shapiro-Wilk test (`shapiro_test`)

> Nejsilnější test normality. Testuje $H_0$: data pocházejí z normálního rozdělení.

**Statistika:** $W$ (blíže k 1 = více normální)

| P-hodnota ($P$) | Výsledek testu  | Závěr          | Interpretace                                    |
|-----------------|-----------------|----------------|-------------------------------------------------|
| $P > 0.05$      | Nevýznamný      | Normalita      | Nelze zamítnout $H_0$. Data mohou být normální. |
| $P < 0.05$      | Významný        | Nenormalita    | Zamítáme $H_0$. Data nejsou normálně rozdělena. |
| $P < 0.01$      | Vysoce významný | Silná evidence | Velmi vysoká jistota, že data nejsou normální.  |

**Použití:**
```python
stat, p = shapiro_test(data)
```

**Omezení:**
- Vyžaduje $3 \leq n \leq 5000$
- Pro malé vzorky ($n < 50$) může mít nízkou sílu
- Pro velké vzorky ($n > 5000$) je příliš citlivý

---

### Lilliefors test (`lillie_test`)

> Modifikovaný Kolmogorov-Smirnov test. Parametry odhaduje z dat.

**Statistika:** $D$ (maximální vzdálenost od normálního CDF)

| P-hodnota ($P$) | Výsledek testu  | Závěr          | Interpretace                                    |
|-----------------|-----------------|----------------|-------------------------------------------------|
| $P > 0.05$      | Nevýznamný      | Normalita      | Nelze zamítnout $H_0$. Data mohou být normální. |
| $P < 0.05$      | Významný        | Nenormalita    | Zamítáme $H_0$. Data nejsou normálně rozdělena. |
| $P < 0.01$      | Vysoce významný | Silná evidence | Velmi vysoká jistota, že data nejsou normální.  |

**Použití:**
```python
stat, p = lillie_test(data)
```

**Omezení:**
- Vyžaduje $n \geq 5$
- Silnější než klasický KS test pro normalitu

---

### Anderson-Darling test (`anderson_test`)

> Klade větší důraz na chvosty rozdělení. Používá kritické hodnoty místo p-hodnoty.

**Statistika:** $A^2$ (menší = lepší shoda)

| Hladina $\alpha$ | Kritická hodnota | Rozhodnutí                            |
|------------------|------------------|---------------------------------------|
| 15%              | $cv_{15}$        | Zamítáme $H_0$ pokud $A^2 > cv_{15}$  |
| 10%              | $cv_{10}$        | Zamítáme $H_0$ pokud $A^2 > cv_{10}$  |
| **5%**           | $cv_{5}$         | **Zamítáme $H_0$ pokud $A^2 > cv_{5}$**   |
| 2.5%             | $cv_{2.5}$       | Zamítáme $H_0$ pokud $A^2 > cv_{2.5}$ |
| 1%               | $cv_{1}$         | Zamítáme $H_0$ pokud $A^2 > cv_{1}$   |

**Interpretace výsledku:**

| Výsledek         | Závěr       | Interpretace                                        |
|------------------|-------------|-----------------------------------------------------|
| $A^2 < cv_{5}$   | Normalita   | Data odpovídají normálnímu rozdělení na 5% hladině. |
| $A^2 > cv_{5}$   | Nenormalita | Data neodpovídají normálnímu rozdělení.             |

**Použití:**
```python
result = anderson_test(data, "pnorm")
# nebo s explicitními parametry
result = anderson_test(data, "pnorm", mean=mean(data), sd=sd(data))
```

**Omezení:**
- Vyžaduje $n \geq 8$
- Citlivější na odchylky v chvostech než Shapiro-Wilk

---

### Kolmogorov-Smirnov test (`ks_test`)

> Testuje shodu s teoretickým rozdělením nebo shodu dvou vzorků.

**Statistika:** $D$ (maximální vzdálenost mezi CDF)

#### Jednovýběrový test (vs. teoretické rozdělení)

| P-hodnota ($P$) | Výsledek testu  | Závěr          | Interpretace                                      |
|-----------------|-----------------|----------------|---------------------------------------------------|
| $P > 0.05$      | Nevýznamný      | Shoda          | Nelze zamítnout $H_0$. Data odpovídají rozdělení. |
| $P < 0.05$      | Významný        | Neshoda        | Zamítáme $H_0$. Data neodpovídají rozdělení.      |
| $P < 0.01$      | Vysoce významný | Silná evidence | Velmi vysoká jistota, že data neodpovídají.       |

#### Dvouvýběrový test (porovnání dvou vzorků)

| P-hodnota ($P$) | Výsledek testu | Závěr            | Interpretace                                                   |
|-----------------|----------------|------------------|----------------------------------------------------------------|
| $P > 0.05$      | Nevýznamný     | Stejné rozdělení | Nelze zamítnout $H_0$. Vzorky mohou být ze stejného rozdělení. |
| $P < 0.05$      | Významný       | Různé rozdělení  | Zamítáme $H_0$. Vzorky pocházejí z různých rozdělení.          |

**Použití:**
```python
# Test normality
stat, p = ks_test(data, "norm")

# Porovnání dvou vzorků
stat, p = ks_test(sample1, sample2)
```

**Omezení:**
- Méně silný než Shapiro-Wilk pro normalitu
- Pro normalitu preferuj **Lilliefors** (upravená verze KS)
- Vhodný pro porovnání dvou empirických rozdělení

---

### Porovnání testů normality

| Test               | Statistika | Síla testu | Citlivost na chvosty | Doporučený rozsah $n$ |
|--------------------|------------|------------|----------------------|-----------------------|
| **Shapiro-Wilk**   | $W$        | Nejvyšší   | Střední              | $3 - 5000$            |
| **Lilliefors**     | $D$        | Střední    | Nízká                | $\geq 5$              |
| **Anderson-Darling** | $A^2$    | Vysoká     | Nejvyšší             | $\geq 8$              |
| **Kolmogorov-Smirnov** | $D$    | Nižší      | Nízká                | libovolný             |

**Doporučení:**
- Pro běžné použití: **Shapiro-Wilk** (nejspolehlivější)
- Pro velké vzorky: **Lilliefors** nebo **Anderson-Darling**
- Při podezření na problémy v chvostech: **Anderson-Darling**

---

## Testy porovnání průměrů

### t-test (`t_test`)

> Testuje rozdíl průměrů. Předpokládá normalitu dat.

**Statistika:** $t$

#### Typy t-testu

| Typ            | Použití                    | Příklad                              |
|----------------|----------------------------|--------------------------------------|
| Jednovýběrový  | Průměr vs. známá hodnota   | "Je průměr = 100?"                   |
| Dvouvýběrový   | Dva nezávislé vzorky       | "Liší se skupiny A a B?"             |
| Párový         | Párová měření              | "Změnila se váha před/po dietě?"     |

#### Interpretace výsledků

| P-hodnota ($P$) | Výsledek testu  | Závěr                | Interpretace                                     |
|-----------------|-----------------|----------------------|--------------------------------------------------|
| $P > 0.05$      | Nevýznamný      | Shoda průměrů        | Nelze zamítnout $H_0$. Průměry se neliší.        |
| $P < 0.05$      | Významný        | Rozdíl průměrů       | Zamítáme $H_0$. Průměry se statisticky liší.     |
| $P < 0.01$      | Vysoce významný | Silná evidence       | Velmi vysoká jistota, že průměry se liší.        |

**Použití:**
```python
# Jednovýběrový - je průměr roven 50?
result = t_test(data, mu=50)

# Dvouvýběrový - liší se skupiny?
result = t_test(skupina1, skupina2)

# Párový
result = t_test(pred, po, paired=True)

# Welchův t-test (nerovné rozptyly)
result = t_test(skupina1, skupina2, var_equal=False)
```

**Předpoklady:**
- Normalita dat (ověř pomocí `shapiro_test`)
- Pro dvouvýběrový: shodné rozptyly (ověř pomocí `var_test`) nebo použij `var_equal=False`

**Pokud data nejsou normální:** použij `wilcox_test`

---

### Wilcoxon test (`wilcox_test`)

> Neparametrická alternativa k t-testu. Nepředpokládá normalitu.

**Statistika:** $W$ (signed rank) nebo $U$ (rank sum / Mann-Whitney)

#### Typy Wilcoxon testu

| Typ                    | Použití                    | Ekvivalent           |
|------------------------|----------------------------|----------------------|
| Signed rank (1 vzorek) | Medián vs. známá hodnota   | Jednovýběrový t-test |
| Rank sum (2 vzorky)    | Dva nezávislé vzorky       | Dvouvýběrový t-test  |
| Párový signed rank     | Párová měření              | Párový t-test        |

#### Interpretace výsledků

| P-hodnota ($P$) | Výsledek testu  | Závěr                | Interpretace                                     |
|-----------------|-----------------|----------------------|--------------------------------------------------|
| $P > 0.05$      | Nevýznamný      | Shoda                | Nelze zamítnout $H_0$. Skupiny se neliší.        |
| $P < 0.05$      | Významný        | Rozdíl               | Zamítáme $H_0$. Skupiny se statisticky liší.     |
| $P < 0.01$      | Vysoce významný | Silná evidence       | Velmi vysoká jistota, že skupiny se liší.        |

**Použití:**
```python
# Jednovýběrový
result = wilcox_test(data, mu=20)

# Dvouvýběrový (Mann-Whitney U)
result = wilcox_test(skupina1, skupina2)

# Párový
result = wilcox_test(pred, po, paired=True)
```

**Kdy použít:**
- Data nejsou normálně rozdělena
- Ordinální data
- Malé vzorky kde nelze ověřit normalitu

---

### Porovnání t-test vs. Wilcoxon

| Kritérium        | t-test              | Wilcoxon test       |
|------------------|---------------------|---------------------|
| Typ              | Parametrický        | Neparametrický      |
| Předpoklad       | Normalita           | Žádný               |
| Testuje          | Průměr              | Medián / pořadí     |
| Síla testu       | Vyšší (při normalitě) | Nižší             |
| Robustnost       | Nižší               | Vyšší               |

**Rozhodovací pravidlo:**
1. Otestuj normalitu (`shapiro_test`)
2. Pokud $P > 0.05$ → data mohou být normální → použij `t_test`
3. Pokud $P < 0.05$ → data nejsou normální → použij `wilcox_test`

---

## Test shody rozptylů

### F-test (`var_test`)

> Testuje rovnost rozptylů dvou vzorků. Důležitý pro volbu typu t-testu.

**Statistika:** $F$ (poměr rozptylů)

| P-hodnota ($P$) | Výsledek testu  | Závěr              | Interpretace                                      |
|-----------------|-----------------|--------------------|-------------------------------------------------|
| $P > 0.05$      | Nevýznamný      | Shodné rozptyly    | Použij `t_test(..., var_equal=True)`             |
| $P < 0.05$      | Významný        | Různé rozptyly     | Použij `t_test(..., var_equal=False)` (Welch)    |

**Použití:**
```python
result = var_test(skupina1, skupina2)

if result['p_value'] > 0.05:
    # Shodné rozptyly - klasický t-test
    t_test(skupina1, skupina2, var_equal=True)
else:
    # Různé rozptyly - Welchův t-test
    t_test(skupina1, skupina2, var_equal=False)
```

**Předpoklady:**
- Normalita obou vzorků

---

## Testy nezávislosti

### Chi-kvadrát test (`chi2_test`)

> Testuje nezávislost dvou kategoriálních proměnných.

**Statistika:** $\chi^2$

| P-hodnota ($P$) | Výsledek testu  | Závěr          | Interpretace                                           |
|-----------------|-----------------|----------------|--------------------------------------------------------|
| $P > 0.05$      | Nevýznamný      | Nezávislost    | Nelze zamítnout $H_0$. Proměnné spolu nesouvisí.       |
| $P < 0.05$      | Významný        | Závislost      | Zamítáme $H_0$. Existuje statisticky významný vztah.   |
| $P < 0.01$      | Vysoce významný | Silná evidence | Velmi vysoká jistota, že vztah není náhodný.           |

**Použití:**
```python
# Vytvoř kontingenční tabulku
t = table(promenna1, promenna2)

# Chi-kvadrát test
result = chi2_test(t)
```

**Předpoklady:**
- Očekávané četnosti $\geq 5$ v každé buňce
- Nezávislá pozorování

---

### Cramérovo V (`cramers_v`)

> Měří sílu vztahu mezi kategoriálními proměnnými (po zjištění závislosti chi-kvadrát testem).

**Statistika:** $V$ (0 až 1)

| Hodnota $V$   | Síla vztahu   | Interpretace                    |
|---------------|---------------|---------------------------------|
| $< 0.1$       | Zanedbatelná  | Prakticky žádný vztah           |
| $0.1 - 0.3$   | Slabá         | Slabý vztah                     |
| $0.3 - 0.5$   | Střední       | Středně silný vztah             |
| $> 0.5$       | Silná         | Silný vztah                     |

**Použití:**
```python
t = table(promenna1, promenna2)

# Nejdřív otestuj závislost
result = chi2_test(t)

# Pokud je závislost významná, změř sílu vztahu
if result['p_value'] < 0.05:
    v = cramers_v(t)
```

---

## Shrnutí - Který test použít?

### Pro testování normality

```
Data → shapiro_test() → P > 0.05? → Data mohou být normální
                      → P < 0.05? → Data NEJSOU normální
```

### Pro porovnání dvou skupin

```
                           ┌─ Ano → t_test()
Data normální? (shapiro) ──┤
                           └─ Ne  → wilcox_test()
```

### Pro porovnání průměrů s t-testem

```
                              ┌─ Ano → t_test(..., var_equal=True)
Shodné rozptyly? (var_test) ──┤
                              └─ Ne  → t_test(..., var_equal=False)
```

### Pro kategoriální proměnné

```
Nezávislost? → chi2_test() → P < 0.05? → Ano → cramers_v() → Síla vztahu
                           → P > 0.05? → Proměnné jsou nezávislé
```

---

## Obecná interpretace p-hodnoty

| P-hodnota       | Hvězdičky | Význam              | Rozhodnutí           |
|-----------------|-----------|---------------------|----------------------|
| $P > 0.05$      |           | Nevýznamný          | Nezamítáme $H_0$     |
| $P < 0.05$      | *         | Významný            | Zamítáme $H_0$       |
| $P < 0.01$      | **        | Vysoce významný     | Zamítáme $H_0$       |
| $P < 0.001$     | ***       | Velmi vysoce význ.  | Zamítáme $H_0$       |

**Pamatuj:**
- $P > 0.05$ **neznamená**, že $H_0$ je pravdivá
- Znamená to pouze, že nemáme dostatek důkazů k jejímu zamítnutí
- Vždy kombinuj s věcnou významností (effect size)
