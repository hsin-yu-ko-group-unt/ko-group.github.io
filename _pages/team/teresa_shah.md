---
title: "Ko Research Group - Teresa Shah"
layout: gridlay
description: "Teresa Shah, graduate student in the Ko Research Group at the University of North Texas."
permalink: /team/teresa_shah
---

### Teresa Shah

{% assign member = site.data.team_members | where: "name", "Teresa Shah" | first %}
{% include member.html person=member heading=false %}
{% if member.bio %}
#### Bio
{{ member.bio }}
{% endif %}
