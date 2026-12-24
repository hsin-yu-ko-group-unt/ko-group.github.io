---
title: "Ko Research Group - Team"
layout: gridlay
description: "Members of the Ko Research Group in the Department of Chemistry, University of North Texas."
wide: true
permalink: /team/
---


<!-- ### Gallery -->

<script src="https://cdn.jsdelivr.net/npm/publicalbum@latest/embed-ui.min.js" async></script>
<div class="pa-gallery-player-widget" style="width:100%; height:300px;"
  data-link="{{ site.data.gallery.url }}"
  data-title="{{ site.data.gallery.title | escape }}"
  data-description="Shared album · Tap to view!">
{% for photo in site.data.gallery.photos %}  <object data="{{ photo }}=w1920-h1080"></object>
{% endfor %}</div>



{% assign pi_page = site.baseurl | append: "/team/hsin-yu_ko" %}
{% assign pi = site.data.pi.about | first %}
{% include member.html person=pi link=pi_page %}

<div class="team-grid" markdown="0">
{% assign levels = "3,2,1" | split: "," %}
{% for level in levels %}
{% for member in site.data.team_members %}
{% assign member_level = member.level | append: "" %}
{% if member_level == level %}
{% include member.html person=member %}
{% endif %}
{% endfor %}
{% endfor %}
</div>

<h3><a href="{{ site.baseurl }}/team/alumni">KRG Alumni</a></h3>
<ul class="alumni-list">
{% for member in site.data.team_members %}{% if member.level == -1 %}<li>{% include alumnus.html person=member %}</li>
{% endif %}{% endfor %}</ul>
