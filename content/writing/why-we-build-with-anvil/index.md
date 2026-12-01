---
title: "Why we build with Anvil"
description: "Why we use Anvil at the moment, what it saves us, and how the application stays yours."
date: 2024-07-06
lastmod: 2026-11-30
author: "Owen"
aliases:
  - /blog/anvil/
  - /en/blog/anvil/
  - /why-we-build-with-anvil/
  - /en/why-we-build-with-anvil/
---
I first came across [Anvil](https://anvil.works/) at PyCon UK in 2017, where they were one of the sponsors. I was one of the organisers that year, and I always make a point of visiting every sponsor's stand and finding out what they do. That's how I met Anvil, and we've been building web applications with it ever since.

Since then we've become fairly involved in the community around it. We thought it was worth explaining why we use it, because the reasons are as much about who owns the finished application as about the technology.

## What Anvil is

Anvil is a platform for building web applications entirely in Python. You write the code that runs in the browser and the code that runs on the server in the same language, in the same project, and Anvil looks after the rest: the web server, the database, user accounts, email and the hosting itself.

It has a visual designer for laying out pages, and these days you can also write the pages as ordinary HTML templates, which is how we tend to work now. Either way you write Python, so the application ends up as ordinary code that a developer can read and change.

## What it saves us

In our experience, a lot of the effort in a typical web project goes on things the client never sees. Someone has to choose a front-end framework, set up a server, configure a database, wire up a build pipeline and keep all of it patched. With Anvil, almost all of that has already been done, so the time goes on the application itself.

Anvil gives us the tools for security, but deciding who can see and change what is still our job, and we check it on the server for every request. A small team can still build something substantial without spending half the budget on plumbing.

When the Python layer gets in the way, we can step outside it. We can write our own JavaScript, HTML or CSS, or wrap a JavaScript library as a component. On a plan with its own dedicated database, we can work with the database directly too. In the years since 2017 we can't think of many times we've been stuck because the platform wouldn't let us do something.

## Who owns the application

This is the part we think matters most.

When we build an application on Anvil, the client owns it. The code lives in their Anvil account and in their own git repository. The client has a contract with Anvil for hosting and support, and that's how the application is kept running and maintained once we've handed it over.

That suits both sides. We aren't on call at three in the morning for a server we don't run, and the client isn't dependent on us to keep their business going. If they want to bring in another developer, or build up their own team, they can. The application is standard Python, so we'd expect another developer to be able to pick it up.

There's also a safety net. Anvil's runtime is [open source](https://github.com/anvil-works/anvil-runtime), so an Anvil application isn't tied to Anvil's hosting. We run Anvil applications on our own machines with the open-source app server, for development and testing, and the same server could host them in production if that were ever needed.

## Our part in the community

Over the years we've put a fair amount back. I co-created [Anvil Extras](https://github.com/anvilistas/anvil-extras) with Stu Cork, as a library of components and tools that many Anvil applications now depend on. Several of the things it introduced, such as routing between pages and a way of storing data in classes, later turned up as part of Anvil itself.

We also speak at the Anvil User Group when we have something worth showing. In 2026 that's included how we give AI coding agents a memory of past projects, a mobile game Thomas built and how we turn a designer's mockup into an Anvil app that matches it pixel for pixel.

## Is it right for you?

Probably not for everything. If your team is already committed to a JavaScript framework, or you need to run in an environment that can't use Anvil's hosting or a self-hosted app server, there may be a better fit, and we'd tell you so.
