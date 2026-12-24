---
title: "Ko Research Group - Publications"
layout: gridlay
description: "Publications of the Ko Research Group in theoretical and computational condensed-phase chemistry."
wide: true
permalink: /publications/
---


<div class="page-banner" markdown="0">
<div>
<h3>Publications</h3>
<p><a href="https://scholar.google.com/citations?user=XIkT2kwAAAAJ&amp;hl=en">Google Scholar Citations</a></p>
</div>
<img src="{{ site.baseurl }}/images/themepic/publications_banner/publications_banner.webp" alt="">
</div>

<p><small><span class="group-member">Members of our group</span> (current and former) are shown in bold green.</small></p>

{% assign years = site.data.publications | group_by: "year" %}
{% for year in years %}
<h4>{{ year.name }}</h4>
<ul>
{% for work in year.items %}
  <li> {{ work.authors }}, <em>"{{ work.title }},"</em> <strong><a href="{{ work.url }}">{{ work.display }}</a></strong>{% for resource in work.resources %} [<a href="{{ resource.url }}">{{ resource.label }}</a>]{% endfor %} </li>
{% endfor %}
</ul>
{% endfor %}
