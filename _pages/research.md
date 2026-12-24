---
title: "Ko Research Group - Research"
layout: gridlay
description: "Research of the Ko Research Group: condensed-phase chemistry, electronic-structure theory and algorithms, and applications to energy and materials."
wide: true
permalink: /research/
---

<div class="prose" markdown="1">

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

</div>

### Recent Work

{% include recent-work.html %}

### Selected Earlier Work

{% assign highlights = "" | split: "" %}
{% for work in site.data.publications %}
{% if site.data.publication_extras[work.doi].highlight %}
{% assign highlights = highlights | push: work %}
{% endif %}
{% endfor %}

<div class="card-grid" markdown="0">
{% for work in highlights %}
{% assign extra = site.data.publication_extras[work.doi] %}
<div class="well paper-card">
{% if extra.image %}  <div class="paper-figure"><img src="{{ site.baseurl }}/images/pubpic/{{ extra.image }}" alt="Graphic for {{ work.title | strip_html }}" loading="lazy" /></div>{% endif %}
  <pubtit>{{ work.title }}</pubtit>
  {{ extra.description | markdownify }}
  {{ extra.news | markdownify }}
  <p class="citation">{{ work.authors }}, <strong><a href="{{ work.url }}">{{ work.display }}</a></strong></p>
</div>
{% endfor %}
</div>
