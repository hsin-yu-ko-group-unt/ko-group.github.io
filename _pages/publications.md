---
title: "Ko Research Group - Publications"
layout: gridlay
description: "Publications of the Ko Research Group in theoretical and computational condensed-phase chemistry."
wide: true
permalink: /publications/
---


### Publications
[Google Scholar Citations](https://scholar.google.com/citations?user=XIkT2kwAAAAJ&hl=en)

<p><small><span class="group-member">Members of our group</span> (current and former) are shown in bold green.</small></p>

{% assign years = site.data.publications | group_by: "year" %}
{% for year in years %}
<h4>{{ year.name }}</h4>
<ul>
{% for work in year.items %}
  <li class="citation"> {{ work.authors }}, <em>"{{ work.title }},"</em> <strong><a href="{{ work.url }}">{{ work.display }}</a></strong>{% for resource in work.resources %} [<a href="{{ resource.url }}">{{ resource.label }}</a>]{% endfor %} </li>
{% endfor %}
</ul>
{% endfor %}
