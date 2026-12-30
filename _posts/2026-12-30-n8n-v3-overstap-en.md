---
layout: post
title: "n8n v3 is now stable: when and how do you switch?"
description: "n8n v3 is now the stable version and version 2 only gets security updates. Find out when to switch and how to do it safely and without stress."
date: 2026-12-30
category: "AI & Automation"
lang: en
post_id: "n8n-v3-overstap"
permalink: /blog/en/2026/12/n8n-v3-overstap-en/
redirect_from:
  - /blog/2026/12/n8n-v3-overstap-en/
image: /images/n8n-v3-overstap-header-en.webp
---

Maybe a few automatic steps are already running in the background of your business: a form that comes in, a confirmation that goes out, or customer details landing in the right place. If you use n8n for that, there is news worth knowing about. The newest major version, n8n v3, is now the stable version. That sounds technical, but for you as an entrepreneur it mostly comes down to one question: when do you make the switch, and how do you do it without hassle?

## What has changed in n8n?

According to the n8n blog, version 3.4.1 is the first stable release of n8n v3. Since 1 December, v3 has been the default version on n8n Cloud, Docker Hub and GitHub. That doesn't mean everything suddenly changes, but it does make the direction clear.

Version 2 now only gets security updates and fixes for critical bugs, until at least 1 December 2027. New features only appear in version 3. If you are still using version 1, it is good to know that support for it ends on 31 January 2027. You also cannot go directly from version 1 to version 3; you move to version 2 first.

## What does this mean in practice for you?

If you use n8n via the cloud, nothing happens automatically. You choose when to switch by changing your n8n version yourself. That gives you peace of mind: you can plan it at a moment that suits you.

If you run n8n on your own server, there is one important point. The labels “latest” and “stable” now point to version 3. If you work with automatic updates, pin version 2 for now until you are sure your workflows are ready for the move.

What do you notice in the longer term? New possibilities only arrive on version 3. Think of handy improvements in the editor and in how n8n handles calculations in workflows. For example, the editor now uses QuickJS by default to evaluate expressions, in a sandboxed environment. That is mainly a technical change, but it does make using it safer.

The most important practical point: version 2 remains safe to use for a while thanks to the security updates, but putting off the switch until the last moment often makes it unnecessarily stressful later.

## How to approach the switch calmly

You don't have to rush anything today. A good first step is small and gives you immediate insight.

- **Open the migration report.** You can find this in n8n under Settings > Migration report, on version 2.39 or newer. So update to the latest version 2 first, because that has the most up-to-date version of the report. Admins see all workflows; other users see the workflows they are allowed to edit.
- **Resolve the points of attention.** The report shows what needs attention. You can adjust things or deliberately mark them as “do not resolve”. You can also handle multiple workflows at once and filter by project, owner or when a workflow last ran, for example. Each item includes an explanation and an estimate of the impact.
- **Make a full backup.** Do this before you actually switch.
- **Test first, then go live.** Upgrade a test or staging environment first, and only then your production environment.
- **Know that going back is not straightforward.** The switch to version 3 is one-way traffic. Going back to version 2 is only possible by restoring your backup.

A few things to pay extra attention to, because the report does not solve them all for you:

- Old “legacy” components have been removed, such as Function, Function Item, Item Lists, Cron, Interval and older AI Agent versions. There is usually a direct replacement.
- Slack data now requires a signing secret.
- If you run n8n yourself, installation via npm or npx no longer works. n8n runs via Docker; the “one-line setup” in the documentation is the fastest way to switch.
- A stricter Content Security Policy is active by default. This is mainly relevant if your reverse proxy adds its own scripts or sets its own header for that.
- AI Transform components are not converted automatically. Convert them to Code components via the migration report before the upgrade.
- Some published workflows do not start automatically after the upgrade, for example if they still use a removed component or if a Slack Trigger has no signing secret. Check those extra carefully.
- Older AI Agent versions (lower than version 2) and old agent modes are not migrated automatically. After adjusting them, check carefully whether the workflow still does what you expect.

Tip: in the migration report you can also turn on AI help. The n8n MCP server can read the report and help migrate workflows from an MCP client such as Claude or ChatGPT. You do need to enable MCP access per workflow.

## Security: updating is worth it

On 23 December 2026, n8n published a security update with seven advisories, including several rated high severity. These included situations where someone with certain permissions could execute code on the host, or where data could be exposed from memory. There were also issues around installing or loading community packages while that was turned off, a SQL injection in the MySQL node under a specific setting, and a case where project restrictions for external secrets were not properly enforced when testing or connecting credentials.

Fixes have been released for these issues in patched versions, including an updated version 2 and an updated stable version 3. If you use n8n in the cloud, your environment is updated automatically. If you manage n8n yourself and are running a version below the mentioned fixes, it is wise to update as soon as reasonably possible. If you are already on the latest patch of your version, you don't need to do anything.

## My advice

Don't see this update as a big IT project, but as ordinary maintenance on something your business relies on. Start with the migration report so you know where you stand. Plan the switch for a quiet moment, make a backup and test first. And take the security update seriously, especially if you self-host. That way you keep your automations reliable, without surprises on a busy working day.

Want to look together at what n8n v3 means for your workflows and how to switch safely? [Feel free to get in touch](https://boomkamponline.nl/#contact), and I'll be happy to think it through with you.

## Sources

- [n8n Blog: n8n v3 is here - what you need to know (2 December 2026)](https://blog.n8n.io/n8n-v3-is-here)
- [n8n Docs: Release notes](https://docs.n8n.io/release-notes.md)
- [n8n Community: Security update — 23 December 2026](https://community.n8n.io/t/security-update-23-december-2026/339735)
