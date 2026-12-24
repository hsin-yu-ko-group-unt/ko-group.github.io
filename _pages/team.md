---
title: "Ko Research Group - Team"
layout: gridlay
description: "Members of the Ko Research Group in the Department of Chemistry, University of North Texas."
wide: true
permalink: /team/
---


<!-- ### Gallery -->

{% include gallery.html %}



<h3>Team Members</h3>

{% assign pi_page = site.baseurl | append: "/team/hsin-yu_ko" %}
{% assign pi = site.data.pi.about | first %}

<div class="team-grid" markdown="0">
{% include member.html person=pi link=pi_page %}
{% assign levels = "3,2,1" | split: "," %}
{% for level in levels %}
{% for member in site.data.team_members %}
{% assign member_level = member.level | append: "" %}
{% if member_level == level %}
{% assign profile = site.pages | where: "member", member.name | first %}
{% if profile and member.level != 1 %}{% assign profile_link = site.baseurl | append: profile.url %}{% else %}{% assign profile_link = nil %}{% endif %}
{% include member.html person=member link=profile_link %}
{% endif %}
{% endfor %}
{% endfor %}
</div>

<h3><a href="{{ site.baseurl }}/team/alumni">KRG Alumni</a></h3>
<ul class="alumni-list">
{% for member in site.data.team_members %}{% if member.level == -1 %}<li>{% include alumnus.html person=member %}</li>
{% endif %}{% endfor %}</ul>
