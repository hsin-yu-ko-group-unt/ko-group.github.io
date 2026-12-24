---
title: "Ko Research Group - Home"
layout: homelay
extra_section: earlier-work.html
description: "The Ko Research Group at the University of North Texas develops first-principles theory, algorithms and machine-learning models for condensed-phase chemistry."
wide: true
permalink: /
---

### Computational Condensed-Phase Chemistry

We develop first-principles theory and computation for exploring **condensed-phase chemistry** relevant to **energy** and **materials sciences**.
Our current focus is on **polymer chemistry** and **first-principles reaction discovery**.
Our group also aims to provide **Digital Twins** to augment experiments via machine-learning force fields trained from first-principles electronic-structure theory.

### Research

Based on quantum and statistical mechanics, we develop computational algorithms and software using high-performance computing and machine-learning techniques.

#### Condensed-Phase Chemistry
We study the structure, dynamics, and reactivity of liquids, interfaces, molecular crystals, and polymers from first principles. Examples include proton transfer in water and at oxide surfaces, the thermal properties of molecular crystals, and the atomistic structure of amorphous polymers.

#### Theory and Algorithm Development
We develop methods that bring accurate electronic-structure theory to large and complex systems, including hybrid density functional theory for systems with more than 1,000 atoms and contributions to the open-source Quantum ESPRESSO package. We also train machine-learning force fields on first-principles data to reach longer times and larger length scales.

#### Energy and Materials
Our applications, often alongside experiments, include:

- understanding structures and reactive processes of polymers
- revealing how catalysts work, from polyolefin hydrogenolysis to urea electrosynthesis
- designing next-generation fuel cells.

### Recent Work

<div class="card-grid" markdown="0">
{% for position in (1..6) %}
{% for work in site.data.publications %}
{% assign extra = site.data.publication_extras[work.doi] %}
{% if extra.recent == position %}
<div class="well paper-card">
<a class="paper-figure" href="{{ work.url }}"><img src="{{ site.baseurl }}/images/pubpic/{{ extra.image }}" alt="{{ extra.image_alt | escape }}" loading="lazy" /></a>
<pubtit>{{ work.title }}</pubtit>
<p>{{ extra.description }}</p>
<p class="citation">{{ work.authors }}, <strong><a href="{{ work.url }}">{{ work.display }}</a></strong></p>
</div>
{% endif %}
{% endfor %}
{% endfor %}
</div>
