---
title: "Ko Research Group - Research"
layout: gridlay
description: "Research themes and highlighted papers of the Ko Research Group: condensed-phase chemistry, electronic-structure algorithms, and energy, materials and environment."
permalink: /research/
---

### Research

Based on quantum and statistical mechanics, we develop computational algorithms and software using high-performance computing and machine-learning techniques.

#### Condensed-Phase Chemistry
We study the structure, dynamics, and reactivity of liquids, interfaces, molecular crystals, and polymers from first principles. Examples include proton transfer in water and at oxide surfaces, the thermal properties of molecular crystals, and the atomistic structure of amorphous polymers.

#### Theory and Algorithm Development
We develop methods that bring accurate electronic-structure theory to large and complex systems, including hybrid density functional theory for systems with more than 1,000 atoms and contributions to the open-source Quantum ESPRESSO package. We also train machine-learning force fields on first-principles data to reach longer times and larger length scales.

#### Energy, Materials, and Environment
We apply these tools, often alongside experiments, to:

- designing next-generation fuel cells
- developing protocols to treat aqueous forever chemicals
- understanding structures and reactive processes of polymers.

### Research Highlights

{% assign highlights = "" | split: "" %}
{% for work in site.data.publications %}
{% if site.data.publication_extras[work.doi].highlight %}
{% assign highlights = highlights | push: work %}
{% endif %}
{% endfor %}

{% for work in highlights %}
{% assign extra = site.data.publication_extras[work.doi] %}
{% cycle '<div class="row">', '' %}
<div class="col-sm-6 clearfix">
 <div class="well">
  <pubtit>{{ work.title }}</pubtit>
{% if extra.image %}  <img src="{{ site.baseurl }}/images/pubpic/{{ extra.image }}" alt="Graphic for {{ work.title | strip_html }}" class="img-responsive" width="33%" style="float: left" loading="lazy" />{% endif %}
  <p>{{ extra.description }}</p>
  <p>{{ work.authors }}, <strong><a href="{{ work.url }}">{{ work.display }}</a></strong></p>
  <p> {{ extra.news }}</p>
 </div>
</div>
{% assign odd = forloop.index | modulo: 2 %}
{% if odd == 0 or forloop.last %}
</div>
{% endif %}
{% endfor %}

<p> &nbsp; </p>
