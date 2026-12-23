---
title: "Ko Research Group - Deepa Ranabhat"
layout: gridlay
description: "Deepa Ranabhat, graduate student in the Ko Research Group at the University of North Texas."
permalink: /team/deepa_ranabhat
---

### Deepa Ranabhat

{% assign member = site.data.team_members | where: "name", "Deepa Ranabhat" | first %}
{% include member.html person=member heading=false %}
{% if member.bio %}
#### Bio
{{ member.bio }}
{% endif %}
