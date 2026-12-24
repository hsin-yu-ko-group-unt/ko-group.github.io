---
title: "Ko Research Group - Home"
layout: homelay
description: "The Ko Research Group at the University of North Texas develops first-principles theory, algorithms and machine-learning models for condensed-phase chemistry."
wide: true
permalink: /
---

### Computational Condensed-Phase Chemistry

We develop first-principles theory and computation for exploring **condensed-phase chemistry** relevant to **energy** and **materials sciences**.
Our current focus is on **polymer chemistry** and **first-principles reaction discovery**.
Our group also aims to provide **Digital Twins** to augment experiments via machine-learning force fields trained from first-principles electronic-structure theory.

[More about our research]({{ site.baseurl }}/research)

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
