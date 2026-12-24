---
title: "Ko Research Group - News Archive"
layout: textlay
description: "News from the Ko Research Group at the University of North Texas."
permalink: /newsarchive.html
---

### News Archive

<div markdown="0">
{% for article in site.data.news %}
<div class="news-entry">
<div class="news-text">
<p>{{ article.date }}</p>
{{ article.headline | markdownify }}
</div>
{% if article.picture or article.web_picture %}
<div class="news-photo">
{% if article.picture %}<img src="{{ site.baseurl }}/images/newspic/{{ article.picture }}" alt="{{ article.headline | markdownify | strip_html | strip | escape }}" loading="lazy">{% endif %}
{% if article.web_picture %}<img src="{{ article.web_picture }}" alt="{{ article.headline | markdownify | strip_html | strip | escape }}" loading="lazy">{% endif %}
</div>
{% endif %}
</div>
{% endfor %}
</div>
