---
title: "Ko Research Group - Home"
layout: homelay
extra_section: earlier-work.html
description: "The Ko Research Group at the University of North Texas develops first-principles theory, algorithms and machine-learning models for condensed-phase chemistry."
wide: true
permalink: /
---

### Computational Condensed-Phase Chemistry

We develop first-principles theory and computation for exploring **condensed-phase chemistry** relevant to <span style="color:#00853E;">**energy**</span> and <span style="color:#00853E;">**materials sciences**</span>.
Our group also aims to provide **Digital Twins** to augment experiments via machine-learning force fields trained from first-principles electronic-structure theory.

<div markdown="0" id="carousel" class="carousel slide" data-ride="carousel" data-interval="10000" data-pause="hover" >
    <!-- Menu -->
    <ol class="carousel-indicators">
        <li data-target="#carousel" data-slide-to="0" class="active"></li>
        <li data-target="#carousel" data-slide-to="1"></li>
    </ol>

    <!-- Items -->
    <!-- TODO: theme, development, application -->
    <div class="carousel-inner" markdown="0">
        <div class="item active">
            <img src="{{ site.baseurl }}/images/slider/slide1.webp" alt="Condensed-Phase Chemistry: water structure, molecular crystal structures and proton transfer in water" />
        </div>
        <div class="item">
            <img src="{{ site.baseurl }}/images/slider/slide2.webp" alt="Theory and Algorithm Development: Quantum ESPRESSO, deep potential molecular dynamics and high-throughput hybrid DFT with SeA" />
        </div>
    </div>
  <a class="left carousel-control" href="#carousel" role="button" data-slide="prev">
    <span class="glyphicon glyphicon-chevron-left" aria-hidden="true"></span>
    <span class="sr-only">Previous</span>
  </a>
  <a class="right carousel-control" href="#carousel" role="button" data-slide="next">
    <span class="glyphicon glyphicon-chevron-right" aria-hidden="true"></span>
    <span class="sr-only">Next</span>
  </a>
</div>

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
<pubtit>{{ work.title }}</pubtit>
<a href="{{ work.url }}"><img src="{{ site.baseurl }}/images/pubpic/{{ extra.image }}" alt="{{ extra.image_alt | escape }}" class="img-responsive" loading="lazy" /></a>
<p>{{ extra.description }}</p>
<p>{{ work.authors }}, <strong><a href="{{ work.url }}">{{ work.display }}</a></strong></p>
</div>
{% endif %}
{% endfor %}
{% endfor %}
</div>
