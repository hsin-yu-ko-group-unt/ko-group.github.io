---
title: "Ko Research Group - Bharatha K. Gunawardana"
layout: gridlay
description: "Bharatha K. Gunawardana, graduate student in the Ko Research Group at the University of North Texas."
permalink: /team/bharatha_k_gunawardana
---

### Bharatha K. Gunawardana

{% assign member = site.data.team_members | where: "name", "Bharatha K. Gunawardana" | first %}
{% include member.html person=member heading=false %}
{% if member.bio %}
#### Bio
{{ member.bio }}
{% endif %}
