---
title: "Ko Research Group - News Archive"
layout: textlay
description: "News from the Ko Research Group at the University of North Texas."
permalink: /newsarchive.html
---

### News Archive

{% for article in site.data.news %}
{{ article.date }}
{{ article.headline | markdownify}}
<center>
{% if article.picture != nil  %}
    <img src="{{ site.baseurl }}/images/newspic/{{ article.picture }}" alt="{{ article.headline | markdownify | strip_html | strip | escape }}" loading="lazy" width="50%"/>
{% endif %}
{% if article.web_picture != nil  %}
    <img src="{{ article.web_picture }}" alt="{{ article.headline | markdownify | strip_html | strip | escape }}" loading="lazy" width="50%"/>
{% endif %}
</center>
<br>
{% endfor %}
