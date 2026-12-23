---
title: "Ko Research Group - Alumni"
layout: gridlay
description: "Former members of the Ko Research Group."
permalink: /team/alumni
---

### KRG Alumni

{% for member in site.data.team_members %}
  {% if member.level == -1 %}
- {% include alumnus.html person=member %}
 {% endif %}
{% endfor %}
