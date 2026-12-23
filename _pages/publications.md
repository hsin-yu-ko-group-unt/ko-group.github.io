---
title: "Ko Research Group - Publications"
layout: gridlay
description: "Publications of the Ko Research Group in theoretical and computational condensed-phase chemistry."
permalink: /publications/
---


<div class="row">
<div class="col-sm-4">
### Publications
[Google Scholar Citations](https://scholar.google.com/citations?user=XIkT2kwAAAAJ&hl=en)
</div>

<div class="col-sm-8">
<img src="{{ site.baseurl }}/images/themepic/publications_banner/publications_banner.webp" alt="" width="100%" align="right"/>
</div>
</div>

<p><small><strong>HY Ko</strong> is shown in bold, and <span class="group-member">group members</span> (current and former) are underlined.</small></p>

{% assign years = site.data.publications | group_by: "year" %}
{% for year in years %}
<h4>{{ year.name }}</h4>
<ul>
{% for work in year.items %}
  <li> {{ work.authors }}, <em>"{{ work.title }},"</em> <strong><a href="{{ work.url }}">{{ work.display }}</a></strong>{% for resource in work.resources %} [<a href="{{ resource.url }}">{{ resource.label }}</a>]{% endfor %} </li>
{% endfor %}
</ul>
{% endfor %}
